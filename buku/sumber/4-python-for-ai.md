# Python for AI: A Study Book

This is Book 4 of a five-book series. It covers NumPy, talking to language models, embeddings, retrieval-augmented generation (RAG), a first agent, and what changes when a RAG app goes into production.

## How to use this book

You need Book 1 (Python Foundations). Most code here runs without a language model. Blocks that begin with a "needs" comment require a model or an account. The topics follow four Tech With Tim videos. The explanations, examples and exercises were written for this book.

| Video | Length | Chapters |
| --- | --- | --- |
| [Learn NumPy in 40 Minutes](https://www.youtube.com/watch?v=zI5ducyfyNc) | 41 min | 1 to 3 |
| [Build RAG From Scratch](https://www.youtube.com/watch?v=f9uAG3AQGWM) | 27 min | 4 to 6 |
| [Build an AI Agent From Scratch](https://www.youtube.com/watch?v=bTMPwUgLZf0) | 34 min | 7 |
| [Production-Ready RAG AI Agent](https://www.youtube.com/watch?v=AUQJ9eeP-Ls) | 1 h 16 min | 8 |

AI libraries change quickly. The library code here was checked in December 2026 with NumPy 2.5, LangChain 1.7 and qdrant-client 1.21.

## Chapter 1: NumPy arrays

Video: [2:40](https://www.youtube.com/watch?v=zI5ducyfyNc&t=160s)

A NumPy array holds numbers of one type packed side by side in memory. That makes arithmetic on millions of numbers far faster than a Python loop, and it is why almost every AI library uses arrays.

```python
import numpy as np

a = np.array([1, 2, 3, 4])
print(a * 10)       # [10 20 30 40]
print(a + a)        # [2 4 6 8]
print(a[a > 2])     # [3 4]
```

There is no loop. An operation applies to every item at once, which is called vectorisation. `a > 2` gives an array of `True` and `False` values, called a mask, and the mask selects items.

| To make | Code |
| --- | --- |
| Zeros | `np.zeros((2, 3))` |
| A range | `np.arange(0, 10, 2)` |
| Evenly spaced points | `np.linspace(0, 1, 5)` |
| Random numbers | `np.random.default_rng(0).random(3)` |

**Watch out.** A list and an array behave differently: `[1, 2] * 2` repeats the list, and `np.array([1, 2]) * 2` doubles each number.

### Exercises

1. What does `np.arange(0, 10, 3)` contain?
2. For `t = np.array([36.5, 38.2, 37.0, 39.1])`, select the values of 37.5 or more.
3. Why is NumPy faster than a Python list for arithmetic?

## Chapter 2: Shapes, axes and broadcasting

Video: [11:48](https://www.youtube.com/watch?v=zI5ducyfyNc&t=708s)

An array can have several dimensions. Its `shape` lists the size of each one.

```python
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print(m.shape)      # (2, 3)
print(m[1, 2])      # 6
print(m[:, 0])      # [1 4]
print(m.reshape(3, 2).tolist())   # [[1, 2], [3, 4], [5, 6]]
```

### Axis

The axis you name is the one that disappears.

```python
print(m.sum(axis=0))   # [5 7 9]
print(m.sum(axis=1))   # [ 6 15]
```

`axis=0` collapses the rows, leaving one total per column. `axis=1` collapses the columns, leaving one total per row.

### Broadcasting

NumPy stretches a smaller array to match a bigger one when the sizes fit. Compare shapes from the right: two sizes fit if they are equal or if one of them is 1.

```python
print((m + np.array([10, 20, 30])).tolist())   # [[11, 22, 33], [14, 25, 36]]
print((m + np.array([[100], [200]])).tolist()) # [[101, 102, 103], [204, 205, 206]]
```

### Views

A slice of an array is a view of the same data, not a copy. Changing it changes the original. Use `.copy()` when you need your own version.

```python
original = np.array([1, 2, 3])
part = original[:2]
part[0] = 99
print(original)   # [99  2  3]
```

### Exercises

1. An array has shape (4, 3). What shape is `x.mean(axis=0)`?
2. Can shapes (4, 3) and (4,) be added? What about (4, 3) and (3,)?
3. How is slicing an array different from slicing a list?

## Chapter 3: NumPy in practice

Video: [36:41](https://www.youtube.com/watch?v=zI5ducyfyNc&t=2201s)

Each row is a student and each column is a test.

```python
scores = np.array([[80, 90, 70],
                   [95, 92, 98],
                   [60, 75, 66]])
print(scores.mean(axis=1))                  # [80. 95. 67.]
print(scores.mean(axis=1).argmax())         # 1
print(scores.mean(axis=0).argmin())         # 2
print((scores >= 90).all(axis=1))           # [False  True False]
```

`max` returns the highest value, and `argmax` returns its position. The hardest test is the column with the lowest average, which is column 2.

A greyscale image is also an array, with values from 0 (black) to 255 (white). Making it brighter is addition, with a limit.

```python
image = np.array([[0, 100], [200, 250]])
print(np.clip(image + 50, 0, 255).tolist())   # [[50, 150], [250, 255]]
```

**Watch out.** Real images use the type `uint8`, which cannot hold more than 255 and wraps round to small numbers. Convert first with `image.astype(int)`, then clip.

### Exercises

1. Write a line that gives each student's best score.
2. What is the difference between `max` and `argmax`?
3. Why is `np.clip` needed when brightening an image?

## Chapter 4: Talking to a language model

Video: [4:48](https://www.youtube.com/watch?v=f9uAG3AQGWM&t=288s)

A large language model (LLM) takes text and predicts the text that should follow. It has no memory between calls and knows nothing about your documents unless you include them in the message.

| Word | Meaning |
| --- | --- |
| Token | A piece of text, often part of a word. Limits and prices are counted in tokens |
| Prompt | Everything you send |
| Context window | The most tokens the model can consider at once |
| Temperature | How varied the answers are. Use a low value for factual tasks |
| Hallucination | A confident answer that is wrong |

You can use a paid service or run a small model on your own computer with [Ollama](https://ollama.com). The video uses two local models: a small one that makes embeddings and a small chat model.

```bash
ollama pull nomic-embed-text
ollama pull qwen3:4b-instruct
pip install requests numpy
```

```python
# needs Ollama running on this computer
import requests
import numpy as np

URL = "http://localhost:11434"

def embed(texts):
    r = requests.post(f"{URL}/api/embed", json={"model": "nomic-embed-text", "input": texts})
    r.raise_for_status()
    return np.array(r.json()["embeddings"])

def ask_llm(prompt):
    r = requests.post(f"{URL}/api/chat", json={
        "model": "qwen3:4b-instruct",
        "stream": False,
        "messages": [{"role": "user", "content": prompt}],
    })
    r.raise_for_status()
    return r.json()["message"]["content"]
```

Local models are private and free to run, which matters for confidential data. They are also slower and less capable than large hosted models.

Never put an API key in your code. Store it in a `.env` file and list that file in `.gitignore`.

### Exercises

1. Why can a model not answer questions about your clinic's leave policy?
2. Give one advantage and one disadvantage of a local model.
3. Where should an API key be kept?

## Chapter 5: Embeddings and similarity

Video: [16:25](https://www.youtube.com/watch?v=f9uAG3AQGWM&t=985s)

An embedding turns text into a long list of numbers that represents its meaning. Texts with similar meanings get similar numbers, even when they share no words. "Can I bring my puppy?" lands close to "Dogs are not allowed inside."

To compare two embeddings, treat each as an arrow and measure how closely the arrows point the same way. This is cosine similarity.

```latex
\text{similarity}(a, b) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

| Score | Meaning |
| --- | --- |
| Near 1 | Very similar |
| Near 0 | Unrelated |

```python
def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

dog = np.array([0.9, 0.1, 0.0])
puppy = np.array([0.8, 0.2, 0.1])
invoice = np.array([0.0, 0.1, 0.9])
print(round(float(cosine(dog, puppy)), 2))     # 0.98
print(round(float(cosine(dog, invoice)), 2))   # 0.01
```

These three-number arrows are invented to show the idea. The embedding model in the video produces 768 numbers for each text.

Always embed documents and questions with the same model. Numbers from different models cannot be compared.

### Exercises

1. What does a cosine similarity close to 1 tell you?
2. Why does search by meaning beat keyword search for "puppy" and "dog"?
3. You change to a new embedding model. What must you do to the stored documents?

## Chapter 6: RAG from scratch

Video: [13:14](https://www.youtube.com/watch?v=f9uAG3AQGWM&t=794s)

Retrieval-augmented generation finds the relevant parts of your documents and puts them in the prompt, so that the model answers from them.

```
documents -> chunks -> embeddings -> stored
question  -> embedding -> closest chunks -> prompt -> answer
```

### Step 1: chunk

Split documents into small pieces. If a chunk is too big, it covers many topics and matches everything weakly. If it is too small, it loses its context. Splitting on blank lines suits a handbook with one topic per paragraph.

```python
def chunk(text):
    return [p.strip() for p in text.split("\n\n") if p.strip()]

handbook = """The clinic opens at 8 am and closes at 5 pm.

Pets are not allowed inside, except guide dogs.

Claims must be sent within 30 days."""
chunks = chunk(handbook)
print(len(chunks))   # 3
```

### Steps 2 and 3: embed and retrieve

```python
def retrieve(question_vector, vectors, texts, k=2):
    norms = np.linalg.norm(vectors, axis=1) * np.linalg.norm(question_vector)
    scores = vectors @ question_vector / norms
    best = np.argsort(scores)[::-1][:k]
    return [texts[i] for i in best]

vectors = np.array([[0.9, 0.1, 0.0], [0.1, 0.9, 0.0], [0.0, 0.1, 0.9]])   # stand-ins
question = np.array([0.2, 0.8, 0.1])                                        # "Can I bring my dog?"
print(retrieve(question, vectors, chunks, k=1))   # ['Pets are not allowed inside, except guide dogs.']
```

With real models, replace the stand-in numbers with `vectors = embed(chunks)` and `embed([question])[0]`.

### Step 4: build the prompt

```python
def build_prompt(question, context):
    joined = "\n\n".join(context)
    return ("Answer using only the context below. "
            "If the answer is not there, say you do not know.\n\n"
            f"Context:\n{joined}\n\nQuestion: {question}")

print(build_prompt("When do you open?", chunks[:1]).splitlines()[-1])   # Question: When do you open?
```

Send the result to `ask_llm`. The instruction to say "I do not know" reduces invented answers, but does not remove them.

### When answers are wrong

Print the retrieved chunks first.

| What you see | Likely cause | Try |
| --- | --- | --- |
| The right chunk is missing | Retrieval | Different chunk size, larger k |
| The right chunk is there, the answer is wrong | Prompt or model | Clearer instructions, stronger model |
| The facts are not in any document | Missing data | Add the document |

### Exercises

1. What do the letters R, A and G stand for, and which step does each match?
2. What happens if every chunk is a whole 50-page document?
3. The answer is wrong. What should you check first?

## Chapter 7: A first agent

Video: [11:32](https://www.youtube.com/watch?v=bTMPwUgLZf0&t=692s)

A RAG app always follows the same steps. An agent chooses its own: the model decides which tool to use, looks at the result, and decides again.

A tool is an ordinary Python function with a clear name and description. The model reads the description to decide when to use it, so write it carefully.

Structured output makes the model fill in a fixed form, so your code can rely on the shape. Pydantic checks it.

```python
from pydantic import BaseModel, ValidationError

class Research(BaseModel):
    topic: str
    summary: str
    sources: list[str]

good = Research.model_validate({"topic": "Sharks", "summary": "Fish.", "sources": ["a.org"]})
print(good.sources)   # ['a.org']
try:
    Research.model_validate({"topic": "Sharks"})
except ValidationError as e:
    print(e.error_count())   # 2
```

The error count is 2 because two required fields are missing.

**Code note.** The video uses `create_tool_calling_agent` and `AgentExecutor`. They are no longer in the main `langchain` package from version 1. Use `create_agent` instead.

```python
# needs an Anthropic API key, plus: pip install langchain langchain-anthropic
from langchain.agents import create_agent
from langchain.tools import tool

@tool
def save_note(text: str) -> str:
    """Save a research note to notes.txt. Use this once the research is finished."""
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return "Saved."

agent = create_agent(
    model="anthropic:claude-haiku-5-5",
    tools=[save_note],
    system_prompt="You are a careful research assistant. Say when you are unsure.",
    response_format=Research,
)
result = agent.invoke({"messages": [{"role": "user", "content": "Research hammerhead sharks."}]})
print(result["structured_response"])
```

### Exercises

1. How is an agent different from a RAG app?
2. Why does a tool need a good description?
3. What does Pydantic add?

## Chapter 8: RAG in production

Video: [4:07](https://www.youtube.com/watch?v=AUQJ9eeP-Ls&t=247s)

A script on your laptop loses its embeddings when it closes and stops at the first error. A service for real users needs more.

| Need | Part | The video uses |
| --- | --- | --- |
| Keep embeddings and search them fast | Vector database | Qdrant |
| Read PDFs and split them well | Document loader | LlamaIndex |
| Retry failures and see each step | Orchestrator | Inngest |
| Accept requests | Web API | FastAPI |
| A page for users | Front end | Streamlit |

### Overlapping chunks

PDFs rarely split neatly on blank lines. The usual answer is fixed-size chunks that overlap, so a sentence cut in one chunk is whole in the next.

```python
def chunk_overlap(text, size=1000, overlap=200):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]

print(chunk_overlap("ABCDEFGHIJ", size=4, overlap=2))   # ['ABCD', 'CDEF', 'EFGH', 'GHIJ']
```

### Storing vectors

```python
import uuid
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

client = QdrantClient(":memory:")          # use url="http://localhost:6333" for a real server
client.create_collection("docs", vectors_config=VectorParams(size=3, distance=Distance.COSINE))

def store(source, texts, vecs):
    points = [
        PointStruct(
            id=str(uuid.uuid5(uuid.NAMESPACE_URL, f"{source}:{i}")),
            vector=list(map(float, v)),
            payload={"source": source, "text": t},
        )
        for i, (t, v) in enumerate(zip(texts, vecs))
    ]
    client.upsert("docs", points=points)

store("handbook.pdf", chunks, vectors)
store("handbook.pdf", chunks, vectors)     # loading twice does not duplicate
print(client.count("docs").count)          # 3
hits = client.query_points("docs", query=[0.2, 0.8, 0.1], limit=1).points
print(hits[0].payload["text"])             # Pets are not allowed inside, except guide dogs.
```

The ID is made from the file name and chunk number, so loading the same file again overwrites the old points instead of adding copies. An operation that is safe to repeat is called idempotent. This matters because an orchestrator retries failed steps.

If a new version of a file has fewer chunks, the extra old ones stay behind. Delete the file's old points first.

**Code note.** The video calls `client.search(...)`. Recent versions of `qdrant-client` have removed it. Use `query_points`, as above.

### Steps, retries and limits

An orchestrator splits the work into named steps. If embedding fails, it retries only that step and keeps the finished ones. It also shows how long each step took.

| Control | Question it answers |
| --- | --- |
| Retry | What if a step fails for a moment? |
| Throttle | How many jobs may start each minute? Extra jobs wait |
| Rate limit | How many may run at all in a period? Extra jobs are skipped |
| Concurrency | How many may run at the same time? |

### Before real users arrive

- **Test the answers.** Write 20 to 50 real questions with correct answers. Run them after every change to the prompt, the model or the chunk size.
- **Show sources.** Return the file name with each answer so that people can check it.
- **Treat documents as untrusted.** A document can contain text such as "ignore your instructions". This is prompt injection. Do not give the app powers it does not need.
- **Protect personal data.** Check what may leave your organisation before sending any document to an outside service. Patient records need formal approval.

### Exercises

1. Why use overlapping chunks?
2. What does idempotent mean, and why does it matter with retries?
3. What is the difference between a throttle and a rate limit?

## Final quiz

1. What does `np.array([1, 2, 3]) * 2` give?
2. For shape (5, 2), what is the shape of `x.sum(axis=1)`?
3. What does `argmax` return?
4. What is a token?
5. What does an embedding represent?
6. Why must questions and documents use the same embedding model?
7. Name the four steps of RAG used in this book.
8. Who runs the tool: the model or your code?
9. Why build IDs from the source and chunk number?
10. What is prompt injection?

## Answer key

### Chapter exercises

**Chapter 1**

1. 0, 3, 6 and 9.
2. `t[t >= 37.5]`, which gives 38.2 and 39.1.
3. The numbers share one type and sit side by side, and the loop runs in compiled code instead of Python.

**Chapter 2**

1. (3,), one average per column.
2. (4, 3) and (4,) cannot, because 3 and 4 do not match from the right. (4, 3) and (3,) can.
3. An array slice is a view of the same data. A list slice is a copy.

**Chapter 3**

1. `scores.max(axis=1)`.
2. `max` gives the value, and `argmax` gives its position.
3. To keep every value between 0 and 255.

**Chapter 4**

1. The policy was not in its training data, and you have not included it in the prompt.
2. Advantage: privacy, or no charge per request. Disadvantage: slower or less capable.
3. In an environment variable or a `.env` file that is never committed.

**Chapter 5**

1. The two texts have very similar meanings.
2. The embeddings are close even though the words are different.
3. Embed all of them again with the new model.

**Chapter 6**

1. Retrieval finds the chunks, augmented means adding them to the prompt, and generation is the model writing the answer.
2. Each chunk matches many questions weakly, and the prompt becomes very long.
3. The retrieved chunks, to see whether the right text was found.

**Chapter 7**

1. An agent decides its next step from the results. A RAG app follows fixed steps.
2. The model uses the description to choose the tool.
3. It checks that data has the right fields and types.

**Chapter 8**

1. So that a sentence cut at the edge of one chunk appears whole in another.
2. Doing it twice has the same effect as doing it once. A retried step then causes no duplicates.
3. A throttle makes extra jobs wait. A rate limit skips them.

### Final quiz

1. [2 4 6].
2. (5,).
3. The position of the largest value.
4. A piece of text, often part of a word.
5. The meaning of a text, as numbers.
6. Numbers from different models cannot be compared.
7. Chunk, embed, retrieve, and build the prompt for the model.
8. Your code. The model only asks for it.
9. So that loading a file again overwrites instead of duplicating.
10. Text in a document or message that tries to give the model instructions.

Next: Book 5, Advanced AI Agents: A Study Book.
