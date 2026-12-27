# Advanced AI Agents: A Study Book

This is Book 5 of a five-book series. You will build an agent harness piece by piece, organise larger agents as graphs with LangGraph, and learn to work well with Claude Code.

## How to use this book

You need Books 1 and 4. The agent code uses a pretend model so that you can run and test it without an account. The topics follow three Tech With Tim videos. The explanations, examples and exercises were written for this book.

| Video | Length | Chapters |
| --- | --- | --- |
| [Build Your Own Agentic Harness](https://www.youtube.com/watch?v=H5o1P8RMiMw) | 38 min | 1 to 5 |
| [LangGraph Tutorial](https://www.youtube.com/watch?v=1w5cCXlh7JQ) | 47 min | 6 and 7 |
| [Learn 99% Of Claude Code](https://www.youtube.com/watch?v=3TwbE7gv6qo) | 48 min | 8 to 10 |

This field changes monthly. The library code was checked in December 2026 with LangGraph 1.3 and the MCP Python package 2.3. For Claude Code, the [official documentation](https://code.claude.com/docs/en/settings) is the final word.

## Chapter 1: What a harness is

Video: [3:38](https://www.youtube.com/watch?v=H5o1P8RMiMw&t=218s)

A language model turns text into text. It cannot open a file, browse the web or remember yesterday. A harness is the ordinary code around it that makes those things possible.

Think of an engine and a car. The model is the engine. The harness is the wheels, the steering and the brakes.

| Part | Job |
| --- | --- |
| Messages | Keep the conversation so far |
| Tools | Let the model ask for actions |
| Loop | Keep going until the task is done |
| Memory | Keep facts between sessions |
| Permissions | Decide what is allowed |

### Messages

Each call sends the whole conversation again, because the model keeps nothing itself.

| Role | Who is speaking |
| --- | --- |
| `system` | You, giving standing instructions |
| `user` | The person |
| `assistant` | The model's earlier replies |
| `tool` | The result of an action your code ran |

This has a cost. A long conversation is sent again every time, so it becomes slower and more expensive as it grows.

### Exercises

1. Which part of an agent actually opens a file?
2. Why does a chat become more expensive as it gets longer?
3. Which role carries the result of an action?

## Chapter 2: Tools

Video: [14:44](https://www.youtube.com/watch?v=H5o1P8RMiMw&t=884s)

The model never runs a tool. It replies with a request, such as "call `read_file` with name `plan.txt`". Your code decides whether to do it, does it, and sends back the result.

A tool has two halves: the function, and a schema that describes it to the model.

```python
from pathlib import Path

WORKSPACE = Path("workspace").resolve()
WORKSPACE.mkdir(exist_ok=True)

def safe_path(name):
    path = (WORKSPACE / name).resolve()
    if not path.is_relative_to(WORKSPACE):
        raise ValueError("outside the workspace")
    return path

def list_files():
    return sorted(p.name for p in WORKSPACE.iterdir())

def read_file(name):
    return safe_path(name).read_text(encoding="utf-8")

def write_file(name, content):
    safe_path(name).write_text(content, encoding="utf-8")
    return f"wrote {name}"

TOOLS = {"list_files": list_files, "read_file": read_file, "write_file": write_file}

READ_SCHEMA = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Read a text file from the workspace.",
        "parameters": {
            "type": "object",
            "properties": {"name": {"type": "string", "description": "File name"}},
            "required": ["name"],
        },
    },
}
print(write_file("plan.txt", "Buy milk"))   # wrote plan.txt
print(read_file("plan.txt"))                # Buy milk
```

`safe_path` matters. Without it, a request for `../../secrets.txt` would reach files outside the workspace. Check every argument the model gives you, just as you would check a stranger's input.

### When a tool fails

Return the error as text instead of crashing. The model can often correct itself.

```python
def run_tool(name, arguments):
    if name not in TOOLS:
        return f"Error: there is no tool called {name}"
    try:
        return str(TOOLS[name](**arguments))
    except Exception as e:
        return f"Error: {e}"

print(run_tool("read_file", {"name": "../secret.txt"}))   # Error: outside the workspace
print(run_tool("delete_all", {}))                         # Error: there is no tool called delete_all
```

### Exercises

1. What are the two halves of a tool?
2. What does `safe_path` prevent?
3. Why return an error message instead of stopping the program?

## Chapter 3: The agent loop

Video: [22:56](https://www.youtube.com/watch?v=H5o1P8RMiMw&t=1376s)

One tool call is rarely enough. To summarise a folder, an agent must list the files, read each one, then write the summary. The loop lets it continue:

1. Send the messages to the model.
2. If it asks for tools, run them, add the results to the messages, and go back to step 1.
3. If it asks for nothing, its reply is the answer.

The pretend model below follows a script, so you can see the loop work.

```python
def scripted_model(messages):
    results = [m["content"] for m in messages if m["role"] == "tool"]
    if len(results) == 0:
        return {"content": "", "tool_calls": [("list_files", {})]}
    if len(results) == 1:
        return {"content": "", "tool_calls": [("read_file", {"name": "plan.txt"})]}
    return {"content": f"Your plan says: {results[-1]}", "tool_calls": []}

def run_agent(model, task, max_steps=10):
    messages = [{"role": "system", "content": "You are a careful assistant."},
                {"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        reply = model(messages)
        messages.append({"role": "assistant", **reply})
        if not reply["tool_calls"]:
            return reply["content"], step
        for name, arguments in reply["tool_calls"]:
            messages.append({"role": "tool", "content": run_tool(name, arguments)})
    return "Stopped: too many steps.", max_steps

print(run_agent(scripted_model, "What is in my plan?"))   # ('Your plan says: Buy milk', 3)
```

The video's loop uses `while True`. A step limit is safer, because a confused model can repeat the same call and spend your money.

```python
stuck = lambda messages: {"content": "", "tool_calls": [("list_files", {})]}
print(run_agent(stuck, "Go", max_steps=5))   # ('Stopped: too many steps.', 5)
```

### Using a real model

Only the model function changes. This version works with Ollama on your own computer, or with OpenAI if you remove `base_url` and use your own key.

```python
# needs Ollama running, plus: pip install openai
import json
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

def chat_step(messages, schemas):
    message = client.chat.completions.create(
        model="qwen3.5:4b", messages=messages, tools=schemas
    ).choices[0].message
    messages.append(message)
    for call in message.tool_calls or []:
        result = run_tool(call.function.name, json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    return message
```

Each tool result must carry the `tool_call_id` of the request it answers.

### Exercises

1. How does the loop know the task is finished?
2. Why set a maximum number of steps?
3. In the example, why were three steps needed?

## Chapter 4: Tools from elsewhere with MCP

Video: [25:36](https://www.youtube.com/watch?v=H5o1P8RMiMw&t=1536s)

The Model Context Protocol (MCP) is a standard way to offer tools to any agent. Without it, every agent needs its own code for every service. With it, a service publishes one server, and any MCP-ready agent can use it.

- A **server** offers tools, for example a calendar or a database.
- A **client**, inside the harness, connects, asks which tools exist, and calls them.

To the model, an MCP tool looks the same as a local one.

```python
import asyncio
from mcp import Client
from mcp.server import MCPServer

server = MCPServer("clinic")

@server.tool()
def opening_hours(day: str) -> str:
    """Return the clinic's opening hours for a day of the week."""
    return "Closed" if day.lower() == "sunday" else "8 am to 5 pm"

async def demo():
    async with Client(server) as client:
        tools = await client.list_tools()
        result = await client.call_tool("opening_hours", {"day": "Sunday"})
        return [t.name for t in tools.tools], result.content[0].text

print(asyncio.run(demo()))   # (['opening_hours'], 'Closed')
```

The server and client run in one program here for testing. Normally they are separate, and connect in one of two ways: standard input and output for a program on your computer, or HTTP for a remote service.

MCP calls use `async` because they wait for something outside your program. `await` lets other work continue in the meantime.

**Code note.** The video uses an earlier version of the MCP package with `ClientSession`, which still exists. `Client` and `MCPServer` are simpler.

**Safety.** An MCP server can see what you send it, and its replies go straight to your model. Connect only servers you trust, and give each the least access it needs.

### Exercises

1. What problem does MCP solve?
2. Which side does the harness contain, the client or the server?
3. Name one risk of adding an unknown MCP server.

## Chapter 5: Memory and choosing a model

Video: [30:53](https://www.youtube.com/watch?v=H5o1P8RMiMw&t=1853s)

A model forgets everything when the program ends. The simplest long-term memory is a text file. Load it into the system message at the start, and give the agent a tool for adding to it.

```python
MEMORY = Path("memory.md")
MEMORY.write_text("", encoding="utf-8")

def save_memory(fact):
    known = MEMORY.read_text(encoding="utf-8").splitlines()
    if f"- {fact}" not in known:
        with MEMORY.open("a", encoding="utf-8") as f:
            f.write(f"- {fact}\n")
    return "saved"

def system_prompt():
    return "You are a careful assistant.\n\nKnown facts:\n" + MEMORY.read_text(encoding="utf-8")

save_memory("The user prefers short answers")
save_memory("The user prefers short answers")
print(system_prompt().count("short answers"))   # 1
```

This works while the file is small. When it grows, store the facts as embeddings and load only the relevant ones, which is RAG from Book 4.

Do not save secrets or sensitive personal details in memory. The file is plain text and is sent to the model every time.

### Match the model to the job

| Task | Model size |
| --- | --- |
| Sorting, labelling, short rewrites | Small and cheap |
| Everyday coding and writing | Medium |
| Hard reasoning, long tasks | Large |

Keep model names in one settings dictionary, so changing model is a one-line edit. Then test with your own examples, because a bigger model is not always better for your task.

### Exercises

1. Where is long-term memory placed so that the model can use it?
2. What do you change when the memory file becomes too long?
3. Why should passwords never be saved to memory?

## Chapter 6: LangGraph basics

Video: [8:59](https://www.youtube.com/watch?v=1w5cCXlh7JQ&t=539s)

The loop in Chapter 3 leaves every decision to the model. When a process has fixed stages, draw it as a graph and let the code control the order.

| Term | Meaning |
| --- | --- |
| State | A dictionary that travels through the graph |
| Node | A function that reads the state and returns changes to it |
| Edge | What runs next |
| Conditional edge | A function that chooses what runs next |

```python
from typing import Annotated, TypedDict
import operator
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    name: str
    log: Annotated[list, operator.add]

def greet(state):
    return {"log": [f"Hello {state['name']}"]}

def farewell(state):
    return {"log": ["Goodbye"]}

builder = StateGraph(State)
builder.add_node("greet", greet)
builder.add_node("farewell", farewell)
builder.add_edge(START, "greet")
builder.add_edge("greet", "farewell")
builder.add_edge("farewell", END)
graph = builder.compile()
print(graph.invoke({"name": "Mei", "log": []})["log"])   # ['Hello Mei', 'Goodbye']
```

A node returns only what changed. By default a new value replaces the old one. `Annotated[list, operator.add]` says "add to the list instead". That rule is called a reducer. For chat messages, LangGraph provides one named `add_messages`.

### Exercises

1. What does a node return?
2. What would `log` contain without the reducer?
3. When is a graph better than a free agent loop?

## Chapter 7: Routing, loops and people

Video: [24:25](https://www.youtube.com/watch?v=1w5cCXlh7JQ&t=1465s)

The video builds a chatbot that classifies each message, then sends it to one of two assistants with different instructions. The example below has the same shape, with a simple rule standing in for the model.

```
START -> classify --urgent---> alert --> END
                  \--routine-> reply --> END
```

```python
class Ticket(TypedDict):
    text: str
    kind: str
    answer: str

def classify(state):
    urgent = any(w in state["text"].lower() for w in ["leak", "fire", "no power"])
    return {"kind": "urgent" if urgent else "routine"}

def alert(state):
    return {"answer": "Calling the engineer on duty"}

def reply(state):
    return {"answer": "Logged for tomorrow"}

b = StateGraph(Ticket)
for name, node in [("classify", classify), ("alert", alert), ("reply", reply)]:
    b.add_node(name, node)
b.add_edge(START, "classify")
b.add_conditional_edges("classify", lambda s: s["kind"], {"urgent": "alert", "routine": "reply"})
b.add_edge("alert", END)
b.add_edge("reply", END)
desk = b.compile()
print(desk.invoke({"text": "Water leak in Ward 3"})["answer"])   # Calling the engineer on duty
print(desk.invoke({"text": "New chair please"})["answer"])       # Logged for tomorrow
```

With a real model, make `classify` use structured output limited to the allowed labels, so it cannot invent a third route.

### Loops with a limit

An edge can point backwards. A common pattern is write, check, and rewrite until it passes. Count the attempts in the state, so that it always ends.

```python
class Draft(TypedDict):
    text: str
    tries: int

def write(state):
    return {"text": state["text"] + "!", "tries": state["tries"] + 1}

def check(state):
    return "done" if len(state["text"]) >= 5 or state["tries"] >= 3 else "again"

w = StateGraph(Draft)
w.add_node("write", write)
w.add_edge(START, "write")
w.add_conditional_edges("write", check, {"again": "write", "done": END})
print(w.compile().invoke({"text": "Hey", "tries": 0}))   # {'text': 'Hey!!', 'tries': 2}
```

### Keep a person in charge

For actions that cannot be undone, such as sending, paying or deleting, pause and ask. LangGraph supports this with checkpoints and an `interrupt` function. It saves the state, waits for a person, then continues from the same place.

A model can also be wrong about people. A chatbot that sounds like a therapist, as in the video's demonstration, is a teaching example. It is not safe as a real mental health service.

### Exercises

1. What does a conditional edge function return?
2. Why count the attempts in a loop?
3. Name two actions that should wait for a person's approval.

## Chapter 8: Claude Code essentials

Video: [4:14](https://www.youtube.com/watch?v=3TwbE7gv6qo&t=254s)

Claude Code is a finished harness for software work. It reads your project, edits files and runs commands. Everything in Chapters 1 to 5 is inside it: a loop, tools, MCP and memory.

Always open it in the project's own folder. That folder is where it works, and what it learns about the project is stored against it.

### Permission modes

| Mode | What it does | Good for |
| --- | --- | --- |
| Plan | Reads and plans, changes nothing | Starting any large task |
| Manual | Asks before actions | Learning, sensitive projects |
| Accept edits | Edits files without asking | Work you review afterwards |
| Auto | Runs, and stops for risky actions | Everyday work |
| Bypass permissions | Never asks | Isolated test machines only |

### A good way to work

1. Start in plan mode. Say what you want, which tools to use and what to avoid. Ask it to question you about anything unclear.
2. Read the plan and correct it. Fixing a plan is much cheaper than fixing code.
3. Let it build in small steps, with a Git commit after each one that works.
4. Give it a way to check itself, such as tests to run.
5. Read the changes before you accept them.

| Weak request | Strong request |
| --- | --- |
| Make a booking app | Build a booking page in React. Staff choose a room and time. Reject overlapping bookings. Store data in SQLite. Write tests for the overlap rule. Ask me about anything unclear before you start |

Model and effort settings trade quality against time and usage. Start with the default, and raise the effort only when a result is not good enough.

### Exercises

1. Which mode is best for the start of a large task?
2. Why commit after each working step?
3. Improve this request: "Fix the bug".

## Chapter 9: Teaching Claude Code your project

Video: [16:57](https://www.youtube.com/watch?v=3TwbE7gv6qo&t=1017s)

| You want to | Use | Where it lives |
| --- | --- | --- |
| Give facts and rules for every session | `CLAUDE.md` | Project folder |
| Reuse a set of instructions | Skill | `.claude/skills/<name>/SKILL.md` |
| Hand off a side task with its own context | Subagent | `.claude/agents/<name>.md` |
| Run a command every time something happens | Hook | `.claude/settings.json` |
| Allow or block actions | Permission rules | `.claude/settings.json` |
| Connect an outside service | MCP server | `/mcp` |
| Share several of these together | Plugin | `/plugin` |

Skills, subagents and settings can also be placed in `~/.claude` in your home folder, where they apply to every project.

### CLAUDE.md

Run `/init` to create a first version, then trim it. It is read in every session, so keep only what is always needed.

```markdown
# Booking app
- Run tests with `npm test` before saying a task is done
- Dates are stored in UTC and shown in Malaysian time
- Never edit files in `legacy/`
```

### A skill

When you explain the same steps for the third time, make a skill. The description tells Claude when to use it.

```markdown
---
name: release-notes
description: Write release notes from recent commits. Use when the user asks what changed.
---
1. Read the commits since the last tag.
2. Group them into New, Fixed and Changed.
3. Write one plain sentence for each. Leave out internal refactoring.
```

### Permissions and hooks

`CLAUDE.md` is advice, and the model may miss it. Permissions and hooks are enforced by the harness. If something must never happen, do not rely on advice.

```json
{
  "permissions": {
    "allow": ["Bash(npm test)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)"]
  },
  "hooks": {
    "Stop": [
      { "hooks": [{ "type": "command", "command": "npm test 1>&2 || exit 2" }] }
    ]
  }
}
```

This hook runs the tests whenever Claude finishes. If they fail, exit code 2 sends the output back so that it keeps working.

### Exercises

1. A rule must never be broken. `CLAUDE.md` or a deny rule?
2. When should you make a skill?
3. What is the main benefit of a subagent?

## Chapter 10: Context, mistakes and parallel work

Video: [40:18](https://www.youtube.com/watch?v=3TwbE7gv6qo&t=2418s)

Everything in a session fills the context window: your messages, files read and command output. As it fills, answers cost more and quality tends to drop.

| Command | What it does | Use it when |
| --- | --- | --- |
| `/context` | Shows what is using space | Replies get slower or worse |
| `/clear` | Starts fresh | You change to an unrelated task |
| `/compact` | Replaces the history with a summary | You need to continue a long task |
| `/rewind` | Goes back to an earlier point | It went the wrong way |

A summary loses detail. Before compacting, ask for decisions and next steps to be written to a file.

If Claude makes the same mistake twice, do not keep arguing in the same session. Rewind or clear, then give a better request that includes what you learned.

`/rewind` covers Claude's own file edits. It does not undo everything a command did, such as a deleted database. Git is still your real safety net.

### Working in parallel

Two sessions editing the same files will overwrite each other. A Git worktree gives each session its own copy of the project on its own branch. You merge the branches afterwards, and may still have to settle conflicts.

Start with one session. Add a second only when the tasks are truly separate, because you still have to review everything.

### Checklist before you trust the result

- Did the tests run, and did you see them pass?
- Did you read the changes, especially deletions?
- Are there any keys or personal data in the code?
- Could you explain how it works to someone else?

### Exercises

1. You finish a feature and start an unrelated one. Which command?
2. What does a worktree prevent?
3. Why is Git still needed when `/rewind` exists?

## Final quiz

1. What does the harness do that the model cannot?
2. Who runs a tool?
3. When does an agent loop end?
4. What does MCP stand for?
5. What is the simplest form of long-term memory?
6. In LangGraph, what is a reducer?
7. What does a conditional edge do?
8. What does plan mode never do?
9. Advice or enforced: `CLAUDE.md`? Hooks?
10. When do you use `/compact` and when `/clear`?

## Answer key

### Chapter exercises

**Chapter 1**

1. The harness, which is ordinary code.
2. The whole conversation is sent with every call.
3. `tool`.

**Chapter 2**

1. The function, and the schema that describes it.
2. Reading or writing files outside the workspace.
3. The model can read the error and try something else.

**Chapter 3**

1. The model replies without asking for any tool.
2. To stop a confused model from repeating itself and spending money.
3. One to list the files, one to read the file, and one to answer.

**Chapter 4**

1. It gives every agent and service one common way to connect tools.
2. The client.
3. It may receive private data, or return text that misleads the model.

**Chapter 5**

1. In the system message, at the start of each session.
2. Store the facts as embeddings and load only the relevant ones.
3. The file is plain text and is sent to the model.

**Chapter 6**

1. Only the parts of the state that changed.
2. ['Goodbye'], because the second value would replace the first.
3. When the stages are fixed and must happen in a known order.

**Chapter 7**

1. A label that is matched to the next node.
2. So that the loop always ends.
3. Any two of sending messages, paying and deleting.

**Chapter 8**

1. Plan mode.
2. You can return to the last working version.
3. For example: "Booking twice at 9 am is accepted. Expected: the second is rejected. Write a failing test first, then fix it."

**Chapter 9**

1. A deny rule, because the harness enforces it.
2. When you keep repeating the same instructions.
3. It has its own context window, so side work does not fill the main one.

**Chapter 10**

1. `/clear`.
2. Sessions overwriting each other's files.
3. Rewind does not undo everything commands did, and Git keeps a lasting history.

### Final quiz

1. It takes real actions, such as reading files, and keeps memory.
2. The harness.
3. When the model asks for no more tools, or the step limit is reached.
4. Model Context Protocol.
5. A text file loaded into the system message.
6. The rule for combining a new value with the old one.
7. It chooses the next node from the state.
8. Change files.
9. `CLAUDE.md` is advice. Hooks are enforced.
10. `/compact` to continue a long task, and `/clear` to start an unrelated one.

This is the last book in the series. The best next step is one real project that uses what you have learned.
