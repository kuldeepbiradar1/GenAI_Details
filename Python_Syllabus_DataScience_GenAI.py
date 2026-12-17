"""
Python Syllabus for Data Scientists & GenAI Engineers
======================================================
A structured learning path from Python basics to
production-grade Data Science and Generative AI development.

Duration: ~12-16 weeks (self-paced)
"""

SYLLABUS = {

    # ─────────────────────────────────────────────────────────────
    "Module 1: Python Foundations (Weeks 1-2)": {
        "goal": "Become fluent in core Python syntax and idioms",
        "topics": [
            "1.1 Setup & Environment",
            "    - Python installation, virtual environments (venv, conda)",
            "    - Jupyter Notebooks / JupyterLab",
            "    - VS Code / PyCharm setup",
            "    - pip, conda package management",

            "1.2 Variables, Data Types & Operators",
            "    - int, float, complex, bool, str",
            "    - Type casting, type() and isinstance()",
            "    - Arithmetic, comparison, logical, bitwise operators",
            "    - f-strings and string formatting",

            "1.3 Data Structures",
            "    - list: indexing, slicing, methods",
            "    - tuple: immutability, unpacking",
            "    - dict: CRUD operations, .get(), .items(), .keys()",
            "    - set: union, intersection, difference",
            "    - When to use which structure",

            "1.4 Control Flow",
            "    - if / elif / else",
            "    - for loops, while loops",
            "    - break, continue, pass",
            "    - Nested loops, loop-else",

            "1.5 Functions",
            "    - def, return, default args, *args, **kwargs",
            "    - Lambda functions",
            "    - Scope: local, global, nonlocal",
            "    - Docstrings (Google / NumPy style)",
            "    - First-class functions, higher-order functions",

            "1.6 Comprehensions",
            "    - List, dict, set comprehensions",
            "    - Generator expressions",
            "    - Conditional comprehensions",
        ],
        "exercises": [
            "Build a mini calculator with CLI input",
            "Word frequency counter from a text file",
            "FizzBuzz + variants",
        ],
        "files": ["01_variables_types.py", "02_data_structures.py",
                  "03_control_flow.py", "04_functions.py",
                  "05_comprehensions.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 2: Intermediate Python (Weeks 3-4)": {
        "goal": "Write reusable, Pythonic, production-quality code",
        "topics": [
            "2.1 Object-Oriented Programming",
            "    - Classes, __init__, self",
            "    - Instance vs class attributes/methods",
            "    - Inheritance, super()",
            "    - Dunder/magic methods: __str__, __repr__, __len__",
            "    - @property, @staticmethod, @classmethod",
            "    - Dataclasses",

            "2.2 Error Handling",
            "    - try / except / else / finally",
            "    - Built-in exceptions hierarchy",
            "    - Custom exceptions",
            "    - Context managers: with statement",

            "2.3 File I/O",
            "    - Reading/writing text and binary files",
            "    - CSV, JSON, YAML handling",
            "    - pathlib.Path",
            "    - os and shutil basics",

            "2.4 Modules & Packages",
            "    - import, from X import Y, as alias",
            "    - __init__.py, package structure",
            "    - __name__ == '__main__' pattern",

            "2.5 Functional Python",
            "    - map(), filter(), reduce()",
            "    - itertools and functools",
            "    - Decorators: @functools.wraps",
            "    - Generators and yield",

            "2.6 Typing & Type Hints",
            "    - Basic: int, str, list[int], dict[str, Any]",
            "    - Optional, Union, Callable",
            "    - TypeVar, Generic",
            "    - Pydantic for data validation",
        ],
        "exercises": [
            "Build a JSON-backed To-Do app using OOP",
            "Custom logging decorator",
            "CSV pipeline with error handling",
        ],
        "files": ["06_oop_basics.py", "07_error_handling.py",
                  "08_file_io.py", "09_decorators_generators.py",
                  "10_type_hints.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 3: Data Science Stack (Weeks 5-7)": {
        "goal": "Manipulate, analyze, and visualize data confidently",
        "topics": [
            "3.1 NumPy",
            "    - ndarray creation, dtype, shape",
            "    - Indexing, slicing, fancy indexing",
            "    - Broadcasting rules",
            "    - Universal functions (ufuncs)",
            "    - Linear algebra: dot, matmul, linalg",
            "    - Random module for reproducible experiments",

            "3.2 Pandas",
            "    - Series and DataFrame basics",
            "    - Reading CSV, Excel, JSON, SQL",
            "    - Indexing: .loc, .iloc, boolean masks",
            "    - Data cleaning: dropna, fillna, astype",
            "    - GroupBy, pivot_table, merge, concat",
            "    - Apply, map, applymap",
            "    - Time series: DatetimeIndex, resample",

            "3.3 Data Visualization",
            "    - Matplotlib: Figure, Axes, subplots",
            "    - Seaborn: statistical plots",
            "    - Plotly: interactive charts",
            "    - Plot types: bar, line, scatter, heatmap, histogram, boxplot",

            "3.4 Statistical Foundations for DS",
            "    - Descriptive stats: mean, median, std, IQR",
            "    - Probability distributions (scipy.stats)",
            "    - Hypothesis testing: t-test, chi-square",
            "    - Correlation and covariance",

            "3.5 Data Preprocessing",
            "    - Encoding: LabelEncoder, OneHotEncoder",
            "    - Scaling: StandardScaler, MinMaxScaler",
            "    - Imputation strategies",
            "    - Handling imbalanced data (SMOTE basics)",
            "    - Train/test/validation split",
        ],
        "exercises": [
            "EDA on Titanic/Iris/housing dataset",
            "Sales trend dashboard with Plotly",
            "Feature engineering pipeline",
        ],
        "files": ["11_numpy_basics.py", "12_pandas_basics.py",
                  "13_visualization.py", "14_data_preprocessing.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 4: Machine Learning with Scikit-learn (Weeks 8-9)": {
        "goal": "Train, evaluate, and tune classical ML models",
        "topics": [
            "4.1 ML Workflow",
            "    - Problem framing: regression vs classification vs clustering",
            "    - Scikit-learn API: fit(), predict(), transform()",
            "    - Pipeline: ColumnTransformer + Pipeline",

            "4.2 Supervised Learning",
            "    - Linear/Logistic Regression",
            "    - Decision Trees, Random Forest, Gradient Boosting (XGBoost)",
            "    - SVM, KNN, Naive Bayes",

            "4.3 Unsupervised Learning",
            "    - K-Means clustering",
            "    - PCA for dimensionality reduction",
            "    - t-SNE for visualization",

            "4.4 Model Evaluation",
            "    - Cross-validation: KFold, StratifiedKFold",
            "    - Metrics: accuracy, precision, recall, F1, ROC-AUC, RMSE",
            "    - Confusion matrix",

            "4.5 Hyperparameter Tuning",
            "    - GridSearchCV, RandomizedSearchCV",
            "    - Optuna (intro)",

            "4.6 Feature Importance",
            "    - SHAP values (intro)",
            "    - Permutation importance",
        ],
        "exercises": [
            "End-to-end customer churn prediction",
            "House price regression with Pipeline",
            "Customer segmentation with K-Means + PCA",
        ],
        "files": ["15_sklearn_basics.py", "16_model_evaluation.py",
                  "17_ml_pipeline.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 5: Deep Learning Foundations (Weeks 10-11)": {
        "goal": "Understand and build neural networks",
        "topics": [
            "5.1 Neural Network Basics",
            "    - Perceptron, activation functions (ReLU, sigmoid, softmax)",
            "    - Forward and backpropagation (conceptual)",
            "    - Loss functions, optimizers (SGD, Adam)",

            "5.2 PyTorch / TensorFlow Quickstart",
            "    - Tensors, autograd",
            "    - Dataset, DataLoader",
            "    - nn.Module, training loop",
            "    - GPU usage: .to(device)",

            "5.3 Common Architectures",
            "    - MLP for tabular data",
            "    - CNN for images (Conv2d, MaxPool, Flatten)",
            "    - RNN / LSTM for sequences",

            "5.4 Transformers Architecture",
            "    - Self-attention and multi-head attention",
            "    - Positional encoding",
            "    - Encoder / Decoder stacks",
            "    - BERT, GPT family conceptually",

            "5.5 Transfer Learning",
            "    - Pre-trained models from HuggingFace",
            "    - Fine-tuning vs feature extraction",
            "    - Freezing layers",
        ],
        "exercises": [
            "MNIST digit classifier (PyTorch)",
            "Sentiment analysis with pre-trained BERT",
            "Fine-tune DistilBERT on custom dataset",
        ],
        "files": ["18_pytorch_basics.py", "19_transformers_intro.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 6: Generative AI & LLMs (Weeks 11-13)": {
        "goal": "Build practical GenAI applications with LLMs",
        "topics": [
            "6.1 LLM Fundamentals",
            "    - Tokenization (BPE, WordPiece)",
            "    - Context window, temperature, top-p, top-k",
            "    - Prompt anatomy: system / user / assistant",
            "    - Token counting and cost estimation",

            "6.2 Prompt Engineering",
            "    - Zero-shot, few-shot, chain-of-thought",
            "    - Role prompting, persona",
            "    - ReAct pattern",
            "    - Structured output prompting",

            "6.3 OpenAI / Anthropic / Gemini APIs",
            "    - Authentication, rate limits",
            "    - Chat completions API",
            "    - Streaming responses",
            "    - Function/tool calling",
            "    - Vision API (multimodal)",
            "    - Embeddings API",

            "6.4 LangChain / LlamaIndex",
            "    - Chains: LLMChain, SequentialChain",
            "    - Memory: ConversationBufferMemory",
            "    - Document loaders, text splitters",
            "    - Vector stores: Chroma, FAISS, Pinecone",
            "    - Retrievers and RetrievalQA",

            "6.5 RAG (Retrieval-Augmented Generation)",
            "    - Chunking strategies (fixed, semantic, recursive)",
            "    - Embedding models (text-embedding-3-small, etc.)",
            "    - Similarity search: cosine, dot-product",
            "    - Hybrid search: BM25 + dense",
            "    - Advanced RAG: HyDE, re-ranking",

            "6.6 Agents & Tool Use",
            "    - ReAct agent loop",
            "    - Tool definition and registration",
            "    - LangGraph for stateful multi-agent flows",
            "    - Human-in-the-loop patterns",

            "6.7 Fine-Tuning & PEFT",
            "    - When to fine-tune vs RAG vs prompting",
            "    - LoRA / QLoRA",
            "    - HuggingFace PEFT library",
            "    - Dataset preparation for SFT",
            "    - Evaluation: BLEU, ROUGE, LLM-as-judge",
        ],
        "exercises": [
            "Chatbot with memory using OpenAI API",
            "PDF Q&A system with RAG (LangChain + FAISS)",
            "CSV data analyst agent with tool calling",
            "Fine-tune Mistral-7B with QLoRA",
        ],
        "files": ["20_openai_basics.py", "21_prompt_engineering.py",
                  "22_langchain_basics.py", "23_rag_pipeline.py",
                  "24_agents_tools.py", "25_finetuning_peft.py"],
    },

    # ─────────────────────────────────────────────────────────────
    "Module 7: MLOps & Production (Weeks 14-16)": {
        "goal": "Ship and maintain ML/AI systems in production",
        "topics": [
            "7.1 Experiment Tracking",
            "    - MLflow: log_param, log_metric, log_artifact",
            "    - Weights & Biases (wandb)",
            "    - DVC for data versioning",

            "7.2 API Development",
            "    - FastAPI: endpoints, Pydantic models, async",
            "    - Serving ML models via REST",
            "    - Background tasks, websockets for streaming",

            "7.3 Containerization",
            "    - Docker: Dockerfile, build, run",
            "    - Docker Compose for multi-service stacks",
            "    - Best practices for Python containers",

            "7.4 Evaluation & Testing",
            "    - Unit testing with pytest",
            "    - Testing ML pipelines",
            "    - LLM evaluation frameworks (RAGAS, DeepEval)",
            "    - A/B testing for model comparison",

            "7.5 Observability & Monitoring",
            "    - Logging best practices",
            "    - LLM tracing: LangSmith, Phoenix (Arize)",
            "    - Drift detection",
            "    - Cost monitoring for LLM APIs",

            "7.6 Vector Databases in Production",
            "    - Pinecone, Weaviate, Qdrant",
            "    - Index management, namespaces",
            "    - Scaling and filtering strategies",

            "7.7 Deployment Patterns",
            "    - Serverless (AWS Lambda, Cloud Functions)",
            "    - Kubernetes basics for ML",
            "    - Model registries",
            "    - CI/CD for ML with GitHub Actions",
        ],
        "exercises": [
            "FastAPI-based RAG service with Docker",
            "MLflow experiment tracking for a classifier",
            "GitHub Actions CI for a Python ML project",
        ],
        "files": ["26_fastapi_ml_service.py", "27_mlflow_tracking.py",
                  "28_testing_ml.py"],
    },
}


RECOMMENDED_LIBRARIES = {
    "Core Python":      ["python>=3.10", "jupyter", "ipykernel"],
    "Data":             ["numpy", "pandas", "scipy", "statsmodels"],
    "Visualization":    ["matplotlib", "seaborn", "plotly"],
    "ML":               ["scikit-learn", "xgboost", "lightgbm", "optuna"],
    "Deep Learning":    ["torch", "torchvision", "tensorflow"],
    "NLP / LLMs":       ["transformers", "datasets", "tokenizers",
                         "peft", "trl", "sentence-transformers"],
    "GenAI / Agents":   ["openai", "anthropic", "langchain",
                         "langchain-community", "llama-index",
                         "chromadb", "faiss-cpu"],
    "MLOps":            ["mlflow", "wandb", "dvc", "fastapi",
                         "uvicorn", "docker"],
    "Testing":          ["pytest", "ragas", "deepeval"],
    "Utilities":        ["python-dotenv", "pydantic", "httpx",
                         "tenacity", "rich", "tqdm"],
}


LEARNING_RESOURCES = {
    "Books": [
        "Python Crash Course - Eric Matthes",
        "Hands-On Machine Learning - Aurelien Geron",
        "Deep Learning with Python - Francois Chollet",
        "Building LLMs for Production - Towards AI",
        "Designing Machine Learning Systems - Chip Huyen",
    ],
    "Online": [
        "fast.ai - Practical Deep Learning",
        "HuggingFace Course - NLP / Transformers",
        "DeepLearning.AI Specializations",
        "LangChain Academy",
        "Andrej Karpathy's YouTube (nn.zero to hero)",
    ],
    "Practice": [
        "Kaggle competitions",
        "HuggingFace Spaces (deploy your models)",
        "GitHub - build a portfolio project each module",
    ],
}


if __name__ == "__main__":
    print("=" * 65)
    print("  Python Syllabus -- Data Scientist & GenAI Engineer")
    print("=" * 65)
    for module, content in SYLLABUS.items():
        print(f"\n{'─'*65}")
        print(f"  {module}")
        print(f"  Goal: {content['goal']}")
        print(f"  Topics: {len(content['topics'])} items")
        print(f"  Exercises: {len(content['exercises'])} exercises")
    print(f"\n{'─'*65}")
    print(f"\nTotal modules: {len(SYLLABUS)}")
    print("Estimated duration: 12-16 weeks (self-paced)")
