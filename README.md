
# Word2Vec Custom Tech-Stack Model 🧠💻

A custom Natural Language Processing (NLP) implementation that trains a Word2Vec model from scratch using the `gensim` library in Python. Instead of a generic dataset, this project uses a custom text corpus focused on modern full-stack and AI technologies (Python, FastAPI, React.js, MongoDB) to demonstrate how machine learning algorithms map contextual relationships in vector space.

## 🚀 Features
* **Custom Training Corpus:** Maps semantic relationships between frontend, backend, and AI terminologies.
* **Semantic Similarity:** Identifies contextually similar terms (e.g., discovering concepts related to "Python").
* **High-Dimensional Vector Mapping:** Transforms text keywords into precise 10-dimensional mathematical arrays.

## 🛠️ Tech Stack
* **Language:** Python 3.11+
* **Core Library:** Gensim
* **Package Manager:** uv (for lightning-fast environment setup)

## ⚙️ Installation & Setup

It is highly recommended to use `uv` for setting up the environment.

**1. Clone the repository:**
```bash
git clone [https://github.com/pandeeswaran-08/word2vec-tech.git](https://github.com/pandeeswaran-08/word2vec-tech.git)
cd word2vec-tech

```

**2. Create a virtual environment using `uv`:**

```bash
uv venv --python 3.11.7

```

**3. Activate the environment:**

* **Windows:**
```bash
.venv\Scripts\activate

```


* **Mac/Linux:**
```bash
source .venv/bin/activate

```



**4. Install the required dependencies:**

```bash
uv pip install gensim

```

## 💻 Usage

Run the Python script to train the model and view the outputs:

```bash
python demo.py

```

*(Note: If your file is named `test_word2vec.py`, run `python test_word2vec.py` instead).*

## 📊 Expected Output

Upon successful execution, the console will output:

1. The top words contextually related to **"python"**.
2. The 10-dimensional mathematical vector array representing **"fastapi"**.

---

*This project serves as a hands-on experiment to bridge theoretical machine learning concepts with practical software engineering.*

```

Idha GitHub-la add pannitinga na, unga profile paaka innum professional-ah irukkum bro!

```
