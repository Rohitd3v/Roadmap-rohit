# 🚀 AI Engineer Roadmap V2 — Rohit
### Junior MERN Dev → AI Engineer | 18 Months | BITS WILP Synced
**Job:** 10 AM–7 PM | **Study:** 8–10 PM weekdays + Weekend evenings | **Hardware:** CPU only (Colab/Kaggle for GPU)

---

## ⚠️ BRUTAL TRUTH BEFORE YOU START

You said you've dropped plans before. That's not a personality trait — it's a system failure. You had no daily non-negotiables, no consequences, and no public commitment. This roadmap fixes all three. If you drop THIS one, it's not the plan's fault — it's your decision to stay mediocre.

**The minimum viable commitment is 1 hour/day. Not 2. Not zero. 1.**
On your worst days — sick, tired, stressed — you open Leetcode and do ONE problem. That's it. No excuses accepted.

---

## 📊 Your Exact Numbers

| Factor | Detail |
|---|---|
| Job hours | 10 AM – 7 PM (9 hrs) |
| Commute + dinner | 7–8 PM (assume 1 hr) |
| Study Block | **8:00–10:00 PM daily (2 hrs)** |
| Weekend (Pre-WILP) | **Full Saturday + Sunday = 10 hrs/week potential** |
| Weekend (Post-WILP) | WILP 3–4 hrs AM + **self-study 8–10 PM = 4 hrs/week** |
| GPU access | ❌ None locally → ✅ Google Colab + Kaggle (free tier) |
| Tools already known | Git ✅ Docker ✅ (huge advantage for MLOps phase) |
| Consistency history | Poor → fixed by accountability system below |
| WILP status | Not yet admitted (July 2026 batch likely) |

---

## ⏰ DAILY SCHEDULE — NON-NEGOTIABLE

### Option A: Morning Person (Recommended)
```
08:00–08:05  →  Review yesterday's notes (5 min, no phone)
08:05–09:00  →  Block 1: Primary topic (55 min deep work)
09:00–09:05  →  Break (stand, water, no phone)
09:05–10:00  →  Block 2: DSA practice (55 min)
10:00 AM     →  Leave for job
```

### Option B: Night Person (If mornings are impossible)
```
08:00–08:05  →  Open laptop, close all tabs except study material
08:05–09:00  →  Block 1: DSA (55 min — do hard things first when tired)
09:00–09:05  →  Break
09:05–10:00  →  Block 2: Primary topic (55 min)
10:00 PM     →  Stop. No extending. Sleep matters.
```

### Weekend Schedule (PRE-WILP — Right Now)
```
09:00–12:00  →  Deep study sprint (3 hrs) — primary phase topic
12:00–01:00  →  Lunch break
01:00–03:00  →  Project work / practice (2 hrs)
03:00–05:00  →  Free
05:00–07:00  →  Light reading / video (1–2 hrs)
```

### Weekend Schedule (POST-WILP — After Joining)
```
Morning      →  WILP live sessions (3–4 hrs) — attend fully, take notes
Afternoon    →  WILP assignments + reinforce with implementation (2 hrs)
08:00–10:00 PM →  Self-study Block (2 hrs) — roadmap topic
```

> 🔴 **WILP is theory. You do implementation. Never treat WILP attendance as your "study done for the day."**

---

## 🖥️ HARDWARE SETUP (i3 CPU — No GPU)

Your CPU laptop is fine for learning. It cannot train models locally. Here's your exact setup:

### Local Machine (Code + Version Control)
```
Install: VS Code + Python 3.11 + Git
Extensions: Pylance, Jupyter, GitLens
Work locally: write code, debug logic, small datasets
```

### Google Colab (Free GPU — Training)
```
Access: colab.research.google.com (T4 GPU, ~12 hrs session)
Strategy:
  1. Write code locally in VS Code
  2. Push to GitHub
  3. Open in Colab via GitHub integration
  4. Run training there, save model to Google Drive
  5. Pull results back locally
Session tip: Don't waste session time on setup — pre-install in first cell
```

### Kaggle Notebooks (30 hrs GPU/week — Better than Colab free)
```
Access: kaggle.com/code (P100 GPU, 30 hrs/week free, no timeout pressure)
Use for: All ML projects, competitions, dataset exploration
Strategy: Keep all project notebooks saved on Kaggle
```

### Google Drive (Model Storage)
```
15 GB free — enough for model checkpoints
Mount in Colab: from google.colab import drive
Save: model.save('/content/drive/MyDrive/models/checkpoint.pt')
```

---

## 🔴 ACCOUNTABILITY SYSTEM (No Consequences = No Change)

### Daily Non-Negotiable
- **Minimum**: 1 Leetcode problem OR 1 video + notes. Every single day.
- **Target**: Full 2-hour block as scheduled.
- **Track**: Use a habit tracker app — Habitica (free) or a simple GitHub commit log.

### Weekly Checkpoint (Every Sunday 9 PM — 15 minutes)
Answer these 4 questions honestly:
1. Did I hit my weekly DSA target? (Y/N + how many done)
2. Did I complete my primary phase content? (Y/N + what's pending)
3. Did I push any code to GitHub this week? (Y/N)
4. What did I skip and why?

### Consequences (These are real — enforce them yourself)
| Missed | Consequence |
|---|---|
| Missed 1 day | Add that day's work to the next day |
| Missed 2 days in a row | No entertainment (YouTube/gaming/series) until caught up |
| Missed weekly target | Saturday next week = full 6-hr catch-up session, no outings |
| Missed monthly milestone | Post public LinkedIn update admitting the miss + new commitment date |
| Dropped the plan entirely | You stay at ₹X salary at a 12-person company forever |

### Monthly Milestone Review (Last Sunday of Every Month)
Check the milestone tracker at the bottom of this doc. Green = on track. Red = activate catch-up protocol immediately.

### Public Accountability (Non-Negotiable from Month 2)
- Post on LinkedIn every **2 weeks** — what you built, what you learned.
- Not for likes. For skin in the game. Embarrassment is a feature, not a bug.

---

## 🗺️ ROADMAP OVERVIEW

```
PRE-WILP (Now – July 2026):  FULL WEEKENDS → Accelerate hard
Phase 0  Month 1–2    Foundation Repair (Math + Python + DSA start)
Phase 1  Month 3–5    CS Core + DSA Grind + Python for ML
─────────────────────────────────────────────────────────────────────
POST-WILP (July 2026 onward): Weekends split with WILP
Phase 2  Month 6–9    ML Core (synced with WILP Sem 2–3)
Phase 3  Month 10–13  Deep Learning + Transformers (synced WILP Sem 4–5)
Phase 4  Month 14–18  AI Engineering + Job Hunt (synced WILP Sem 6)
```

---

## 🎯 WILP CURRICULUM SYNC MAP

| WILP Semester | WILP Subjects | Roadmap Phase | Sync Strategy |
|---|---|---|---|
| Sem 1 | Essential Math for ML, Discrete Math, Python, Digital Electronics | Phase 0–1 | WILP does theory → You implement in NumPy |
| Sem 2 | DSA, Prob & Stats, DB Systems, Computer Org | Phase 1–2 | WILP DSA theory → You grind Neetcode problems |
| Sem 3 | Optimization for ML, OS, Foundations of AI, Data/Feature Eng | Phase 2 | WILP Optimization → You implement gradient descent |
| Sem 4 | Deep Learning Intro, ML Fundamentals, Software Eng | Phase 2–3 | WILP theory → You build in PyTorch |
| Sem 5 | RL, NLP Intro, **Elective 1: Information Retrieval** | Phase 3 | WILP NLP → You build HuggingFace projects |
| Sem 6 | Attention Based Architectures, **Elective 2: MLOps**, **Elective 3: AI System Arch** | Phase 3–4 | WILP Transformers → You implement from scratch |
| Sem 7 | Project Work (**Elective 4: App Dev for ML**) | Phase 4 | Use your Capstone projects as WILP dissertation |

> 💡 **Chosen Electives:**
> 1. **MLOps** (Infrastructure & Production)
> 2. **AI System Architecture** (Design at scale)
> 3. **Application Development for ML** (MERN + AI integration)
> 4. **Information Retrieval** (RAG & Search optimization)

> 💡 **Your WILP final project (Sem 7) should be your AI Engineer capstone. Plan it from Month 12 onward. Kill two birds.**

---

---

# PHASE 0 — FOUNDATION REPAIR
## `Month 1–2` | Weeks 1–8 | Pre-WILP (Full Weekends)

**Goal:** Build the minimum foundation to survive Phase 1. Math not scary. Python functional. DSA habit locked in.

---

## 📅 WEEK-BY-WEEK PLAN

### WEEK 1 — Arrays & Setup

**Daily Block 1 (55 min): Python + Setup**
- Day 1: Install Python 3.11, VS Code, Git. Create GitHub account. Push a "hello world" repo.
- Day 2: Python syntax review — data types, lists, dicts, loops. Resource: `python.org/docs` (Chapters 3–5)
- Day 3: Functions, scope, lambda. Write 5 small functions from scratch.
- Day 4: List comprehension, zip, enumerate, map/filter. Practice all 4.
- Day 5: File I/O, try/except, string methods. Build: script that reads a CSV and prints top 5 rows.

**Daily Block 2 (55 min): DSA — Arrays & Hashing**

Neetcode problems this week (do in this exact order):
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 1 | Contains Duplicate | LC 217 | Easy | 15 min |
| 2 | Valid Anagram | LC 242 | Easy | 15 min |
| 3 | Two Sum | LC 1 | Easy | 20 min |
| 4 | Group Anagrams | LC 49 | Medium | 30 min |
| 5 | Top K Frequent Elements | LC 347 | Medium | 30 min |

**Rule:** Attempt for 20 min before looking at solution. After solving, explain it out loud.

**Weekend (2 days × 5 hrs = 10 hrs):**
- Sat AM: 3Blue1Brown — Essence of Linear Algebra, Videos 1–5
  - Video 1 (5:09): Vectors
  - Video 2 (9:49): Linear combinations, span
  - Video 3 (10:58): Linear transformations
  - Video 4 (11:50): Matrix multiplication
  - Video 5 (7:03): 3D linear transformations
- Sat PM: Solve 5 Khan Academy linear algebra exercises (khanacademy.org/math/linear-algebra)
- Sun AM: 3Blue1Brown — Essence of Linear Algebra, Videos 6–8
  - Video 6 (14:14): Determinants
  - Video 7 (12:09): Inverse matrices, column space, null space
  - Video 8 (9:55): Nonsquare matrices
- Sun PM: NumPy tutorial — create arrays, reshape, dot products, matrix multiply (numpy.org quickstart)

**Weekly Checkpoint Target:** 5 Leetcode solved, 8 LA videos watched, NumPy basics working

---

### WEEK 2 — Arrays Continued + Linear Algebra Finish

**Daily Block 1 (55 min): Python for Data**
- Day 1–2: NumPy — array ops, slicing, broadcasting, `np.dot`, `np.linalg`. Do all exercises in numpy.org quickstart guide.
- Day 3–4: Pandas — DataFrame creation, read_csv, head, describe, loc/iloc, dropna, groupby. Kaggle Pandas micro-course (kaggle.com/learn/pandas) — Lessons 1–4.
- Day 5: Mini-project: Load the Titanic dataset (Kaggle), answer 5 questions using Pandas only. No AI help.

**Daily Block 2 (55 min): DSA — Arrays & Hashing continued**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 6 | Encode and Decode Strings | LC 271 | Medium | 30 min |
| 7 | Product of Array Except Self | LC 238 | Medium | 30 min |
| 8 | Valid Sudoku | LC 36 | Medium | 35 min |
| 9 | Longest Consecutive Sequence | LC 128 | Medium | 35 min |

**Weekend:**
- Sat AM: 3Blue1Brown — Linear Algebra Videos 9–13
  - Video 9 (16:21): Dot products and duality
  - Video 10 (11:09): Cross products
  - Video 11 (17:22): Change of basis
  - Video 12 (21:03): Eigenvectors and eigenvalues
  - Video 13 (12:09): Abstract vector spaces
- Sat PM: Implement matrix multiply and dot product FROM SCRATCH in Python (no NumPy). Then verify with NumPy.
- Sun: 3Blue1Brown — Essence of Calculus, Videos 1–5
  - Video 1 (17:04): Essence of calculus
  - Video 2 (18:42): Paradox of the derivative
  - Video 3 (12:21): Derivative formulas through geometry
  - Video 4 (15:24): Visualizing chain rule and product rule
  - Video 5 (12:39): Derivatives of exponentials

**Weekly Checkpoint Target:** 9/9 Arrays & Hashing done, NumPy + Pandas basics solid

---

### WEEK 3 — Two Pointers + Calculus

**Daily Block 1 (55 min): Python for Data continued**
- Day 1–2: Pandas — merging, pivot tables, apply, value_counts. Kaggle Pandas Lessons 5–6.
- Day 3–5: Matplotlib + Seaborn — line plots, bar charts, histograms, heatmaps, pairplot. Make 10 different plots on Titanic data.

**Daily Block 2 (55 min): DSA — Two Pointers**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 10 | Valid Palindrome | LC 125 | Easy | 15 min |
| 11 | Two Sum II | LC 167 | Medium | 25 min |
| 12 | 3Sum | LC 15 | Medium | 35 min |
| 13 | Container With Most Water | LC 11 | Medium | 30 min |
| 14 | Trapping Rain Water | LC 42 | Hard | 45 min — attempt 30 min, then study solution |

**Weekend:**
- Sat AM: 3Blue1Brown Calculus Videos 6–10
  - Video 6 (12:58): Implicit differentiation
  - Video 7 (11:56): Limits
  - Video 8 (16:53): Integration and fundamental theorem
  - Video 9 (8:16): Higher order derivatives
  - Video 10 (12:05): Taylor series
- Sat PM: Khan Academy — Derivatives practice problems (15 problems minimum)
- Sun: StatQuest — Probability basics playlist
  - "Probability is not that weird" (~8 min)
  - "Bayes' Theorem" (~15 min)
  - "Normal Distribution" (~5 min)
  - "Expected Value" (~8 min)
  - Practice: Solve 10 probability problems from Khan Academy

---

### WEEK 4 — Sliding Window + Stats

**Daily Block 1 (55 min): Scikit-learn Introduction**
- Day 1: Install sklearn. Run your first ML model — Linear Regression on California Housing dataset. Understand: fit(), predict(), score().
- Day 2: Train/test split, cross-validation. Why it matters. Hands-On ML (Géron) — Chapter 2 pages 1–30 (PDF freely available).
- Day 3: Feature scaling — StandardScaler, MinMaxScaler. When to use each.
- Day 4: Logistic Regression on Iris dataset. Confusion matrix, accuracy, precision, recall.
- Day 5: Mini-project: Build a spam classifier (SMS Spam dataset from UCI). Accuracy > 95%.

**Daily Block 2 (55 min): DSA — Sliding Window**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 15 | Best Time to Buy & Sell Stock | LC 121 | Easy | 15 min |
| 16 | Longest Substring Without Repeating | LC 3 | Medium | 30 min |
| 17 | Longest Repeating Char Replacement | LC 424 | Medium | 35 min |
| 18 | Permutation in String | LC 567 | Medium | 35 min |
| 19 | Minimum Window Substring | LC 76 | Hard | Study solution, implement twice |
| 20 | Sliding Window Maximum | LC 239 | Hard | Study solution, implement twice |

**Weekend:**
- Sat: StatQuest playlist — "Statistics Fundamentals"
  - "Mean, Variance, Standard Deviation" (~10 min)
  - "Covariance and Correlation" (~12 min)
  - "Central Limit Theorem" (~8 min)
  - "Hypothesis Testing" (~18 min)
  - "p-values" (~11 min)
  - Practice: Solve problem sets on Khan Academy Stats (10 problems)
- Sun: PHASE 0 REVIEW DAY
  - Re-solve 5 Leetcode problems you struggled with — WITHOUT looking at solution
  - Review all math notes — can you explain eigenvectors in plain English?
  - GitHub check — do you have at least 3 repos with commits?

---

### WEEK 5 — Stack + Probability Deepening

**Daily Block 1 (55 min): Python Intermediate**
- Day 1–2: Object-Oriented Python — classes, inheritance, `__init__`, `__repr__`. Build a simple `NeuralNetwork` class (no logic, just structure).
- Day 3: Decorators, generators, context managers. These appear everywhere in ML codebases.
- Day 4: `*args`, `**kwargs`, type hints. Read 500 lines of a popular GitHub ML repo (e.g., `karpathy/micrograd`).
- Day 5: Mini-project: Build a CLI tool that takes a CSV, cleans it (remove nulls, standardize), and outputs stats. Pure Python + Pandas.

**Daily Block 2 (55 min): DSA — Stack**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 21 | Valid Parentheses | LC 20 | Easy | 10 min |
| 22 | Min Stack | LC 155 | Medium | 25 min |
| 23 | Evaluate Reverse Polish Notation | LC 150 | Medium | 25 min |
| 24 | Generate Parentheses | LC 22 | Medium | 30 min |
| 25 | Daily Temperatures | LC 739 | Medium | 30 min |
| 26 | Car Fleet | LC 853 | Medium | 35 min |
| 27 | Largest Rectangle in Histogram | LC 84 | Hard | Study + implement |

**Weekend:**
- Sat AM: StatQuest — ML-specific stats
  - "Linear Regression" StatQuest style (~25 min)
  - "Logistic Regression" StatQuest style (~20 min)
  - "Decision Trees" StatQuest (~17 min)
  - "Random Forests" (~10 min)
- Sat PM: Implement Linear Regression from scratch (gradient descent, no sklearn). Verify predictions match sklearn's output.
- Sun: FastAPI crash course — build a "Hello World" API that accepts a JSON payload and returns a prediction from your sklearn model. Deploy locally. (fastapi.tiangolo.com/tutorial — Sections 1–5)

---

### WEEK 6 — Binary Search + EDA Project

**Daily Block 1 (55 min): First Real Project**
Full week on one project: **End-to-End EDA + Baseline Model on Kaggle**
- Day 1: Pick dataset — "House Prices: Advanced Regression" (Kaggle). Download. Explore shape, dtypes, missing values.
- Day 2: Full EDA — distributions, correlations, outlier detection. 10 plots minimum.
- Day 3: Feature engineering — encode categoricals, handle nulls, create new features.
- Day 4: Train 3 models — Linear Regression, Random Forest, XGBoost. Compare scores.
- Day 5: Write a proper README.md. Push everything to GitHub. No AI-generated code.

**Daily Block 2 (55 min): DSA — Binary Search**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 28 | Binary Search | LC 704 | Easy | 10 min |
| 29 | Search a 2D Matrix | LC 74 | Medium | 20 min |
| 30 | Koko Eating Bananas | LC 875 | Medium | 30 min |
| 31 | Find Minimum in Rotated Sorted Array | LC 153 | Medium | 25 min |
| 32 | Search in Rotated Sorted Array | LC 33 | Medium | 30 min |
| 33 | Time Based Key-Value Store | LC 981 | Medium | 35 min |
| 34 | Median of Two Sorted Arrays | LC 4 | Hard | Study + implement |

**Weekend:**
- Sat: Complete and polish the Kaggle project. Submit to competition. Screenshot your score.
- Sun: Phase 0 Full Review
  - Re-do 3 "failed" DSA problems cold
  - Can you explain: what is a derivative, what is an eigenvector, what does fit() do internally?
  - Update GitHub README files

---

### WEEK 7 — Linked Lists + Python Advanced

**Daily Block 1 (55 min): Advanced Python for ML**
- Day 1–2: Decorators in ML context — `@property`, `@staticmethod`, `@classmethod`. Read PyTorch source for `nn.Module`.
- Day 3: Multithreading vs multiprocessing — why it matters for data loading in ML.
- Day 4: `pathlib`, `os`, `subprocess` — file handling for ML pipelines.
- Day 5: Virtual environments, `requirements.txt`, project structure for an ML repo. Set up your standard template.

**Daily Block 2 (55 min): DSA — Linked Lists**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 35 | Reverse Linked List | LC 206 | Easy | 15 min |
| 36 | Merge Two Sorted Lists | LC 21 | Easy | 20 min |
| 37 | Reorder List | LC 143 | Medium | 30 min |
| 38 | Remove Nth Node From End | LC 19 | Medium | 25 min |
| 39 | Copy List with Random Pointer | LC 138 | Medium | 30 min |
| 40 | Add Two Numbers | LC 2 | Medium | 25 min |

**Weekend:**
- Sat AM: StatQuest — "What is a Confusion Matrix?" + "ROC and AUC" + "Precision-Recall" (~40 min total). Implement all metrics from scratch in Python.
- Sat PM: Scikit-learn pipeline — build a full Pipeline object with preprocessing + model. Pickle it. Load and predict.
- Sun: REST API for ML — extend your FastAPI to serve the sklearn model from Week 5. Add `/predict` endpoint. Test with curl/Postman.

---

### WEEK 8 — Linked Lists Finish + Phase 0 Close

**Daily Block 1 (55 min): API + Serving**
- Day 1–2: Add input validation to your FastAPI. Return proper error messages.
- Day 3: Dockerize your FastAPI ML app. `docker build`, `docker run`. (You know Docker already — this is fast.)
- Day 4: Push Docker image to Docker Hub. Write a proper README with setup instructions.
- Day 5: Phase 0 Final Project: **Deployed ML API** — sklearn model, FastAPI, Docker, pushed to GitHub with README. This is your first real portfolio piece.

**Daily Block 2 (55 min): DSA — Linked Lists finish**
| # | Problem | Link | Difficulty | Target Time |
|---|---|---|---|---|
| 41 | Linked List Cycle | LC 141 | Easy | 15 min |
| 42 | Find the Duplicate Number | LC 287 | Medium | 30 min |
| 43 | LRU Cache | LC 146 | Medium | 45 min — important, take time |
| 44 | Merge K Sorted Lists | LC 23 | Hard | Study + implement |
| 45 | Reverse Nodes in K Group | LC 25 | Hard | Study solution |

**Weekend:**
- Both days: PHASE 0 COMPLETE REVIEW
  - DSA: 45 problems done. Re-solve any with <60% confidence.
  - Math: Can you multiply matrices, explain chain rule, calculate mean/variance by hand?
  - Python: Can you write a Pandas pipeline, train a model, serve it via API?
  - GitHub: 3+ repos with proper READMEs?
  - If any box is no → use this weekend to fix it before moving to Phase 1.

---

### ✅ PHASE 0 EXIT CHECKLIST
- [ ] Neetcode: 45/150 problems done (Arrays, Two Pointers, Sliding Window, Stack, Binary Search, Linked Lists)
- [ ] Can solve Leetcode Easy in <20 min without hints
- [ ] Linear algebra basics: matrices, eigenvectors, dot product — not scary
- [ ] Calculus: chain rule, derivatives, gradient — can calculate by hand
- [ ] Python: NumPy, Pandas, sklearn, matplotlib — comfortable
- [ ] FastAPI: Built and dockerized a working ML API
- [ ] GitHub: 3+ repos with proper READMEs
- [ ] Consistency: Hit at least 80% of daily sessions

---
---

# PHASE 1 — CS CORE + DSA GRIND
## `Month 3–5` | Weeks 9–20

**Goal:** Neetcode 150 done. Python for ML solid. First ML projects on Kaggle. WILP Sem 1 starts reinforcing math.

> ⚠️ WILP Sem 1 will cover Essential Math for ML and Python. Use your weekend WILP time to go DEEPER on what they teach — implement every concept they show.

---

### WEEKS 9–10 — Trees Part 1

**Daily Block 1 (55 min): Kaggle + Sklearn Deep Dive**
- Week 9: Kaggle micro-course — "Intermediate Machine Learning" (all 7 lessons). Build: a pipeline with imputers, encoders, and XGBoost.
- Week 10: Kaggle "Feature Engineering" micro-course (all 6 lessons). Apply to House Prices dataset. Improve your score by 10%.

**Daily Block 2 (55 min): DSA — Trees**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 46 | Invert Binary Tree | LC 226 | Easy |
| 47 | Maximum Depth of Binary Tree | LC 104 | Easy |
| 48 | Diameter of Binary Tree | LC 543 | Easy |
| 49 | Balanced Binary Tree | LC 110 | Easy |
| 50 | Same Tree | LC 100 | Easy |
| 51 | Subtree of Another Tree | LC 572 | Easy |
| 52 | Lowest Common Ancestor of BST | LC 235 | Medium |
| 53 | Binary Tree Level Order Traversal | LC 102 | Medium |
| 54 | Binary Tree Right Side View | LC 199 | Medium |
| 55 | Count Good Nodes in Binary Tree | LC 1448 | Medium |

**Weekend Focus:** Implement a Binary Tree class from scratch in Python — insert, delete, BFS, DFS (inorder, preorder, postorder). No Leetcode for this — build it yourself.

---

### WEEKS 11–12 — Trees Part 2 + BST + Tries

**Daily Block 1 (55 min): First Kaggle Competition**
- Join "Titanic - Machine Learning from Disaster" (classic beginner competition)
- Week 11: Full EDA, feature engineering, baseline model
- Week 12: Improve with ensemble methods, submit 3+ versions, aim for top 30%

**Daily Block 2 (55 min): DSA — Trees continued + Tries**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 56 | Validate Binary Search Tree | LC 98 | Medium |
| 57 | Kth Smallest Element in BST | LC 230 | Medium |
| 58 | Construct Binary Tree from Preorder and Inorder | LC 105 | Medium |
| 59 | Binary Tree Maximum Path Sum | LC 124 | Hard |
| 60 | Serialize and Deserialize Binary Tree | LC 297 | Hard — study |
| 61 | Implement Trie (Prefix Tree) | LC 208 | Medium |
| 62 | Design Add and Search Words | LC 211 | Medium |
| 63 | Word Search II | LC 212 | Hard — study |

---

### WEEKS 13–14 — Heap + Priority Queue

**Daily Block 1 (55 min): PyTorch Foundations**
- Week 13:
  - Day 1: Install PyTorch. Understand Tensors — creation, operations, shapes. (pytorch.org/tutorials — "Tensors" tutorial)
  - Day 2: Autograd — how PyTorch computes gradients automatically. Run the autograd tutorial.
  - Day 3: `nn.Module` — build your first neural network class. A simple 2-layer network.
  - Day 4: Training loop — forward pass, loss computation, backward pass, optimizer step. Write it all manually.
  - Day 5: Train a simple classifier (MNIST) on Kaggle GPU. Save model checkpoint.
- Week 14:
  - Build a linear regression from scratch in PyTorch — manually compute gradients THEN use autograd. Compare.
  - Build a logistic regression in PyTorch. Evaluate on Iris dataset.

**Daily Block 2 (55 min): DSA — Heap**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 64 | Kth Largest Element in a Stream | LC 703 | Easy |
| 65 | Last Stone Weight | LC 1046 | Easy |
| 66 | K Closest Points to Origin | LC 973 | Medium |
| 67 | Kth Largest Element in an Array | LC 215 | Medium |
| 68 | Task Scheduler | LC 621 | Medium |
| 69 | Design Twitter | LC 355 | Medium |
| 70 | Find Median from Data Stream | LC 295 | Hard |

---

### WEEKS 15–16 — Backtracking

**Daily Block 1 (55 min): PyTorch + First Deep Learning Project**
- Week 15:
  - Day 1–2: CNNs — convolutions, pooling, feature maps. Read: pytorch.org/tutorials/beginner/blitz/cifar10_tutorial.html
  - Day 3–5: Build a CNN image classifier on CIFAR-10 (Kaggle GPU). Target: >70% accuracy.
- Week 16:
  - Day 1–2: Data loaders, transforms, augmentation in PyTorch
  - Day 3–5: Improve CIFAR-10 model — add BatchNorm, Dropout. Target: >80% accuracy.
  - Push full project to GitHub with README, training curves, accuracy screenshots.

**Daily Block 2 (55 min): DSA — Backtracking**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 71 | Subsets | LC 78 | Medium |
| 72 | Combination Sum | LC 39 | Medium |
| 73 | Permutations | LC 46 | Medium |
| 74 | Subsets II | LC 90 | Medium |
| 75 | Combination Sum II | LC 40 | Medium |
| 76 | Word Search | LC 79 | Medium |
| 77 | Palindrome Partitioning | LC 131 | Medium |
| 78 | Letter Combinations of a Phone Number | LC 17 | Medium |
| 79 | N-Queens | LC 51 | Hard — study |

---

### WEEKS 17–18 — Graphs Part 1

**Daily Block 1 (55 min): Andrew Ng ML Specialization — Start**
- Use Coursera (free audit available)
- Week 17: Course 1 — Supervised Machine Learning
  - Week 1 content: Intro to ML, supervised vs unsupervised (~3 hrs video)
  - Week 2 content: Linear regression, cost function, gradient descent (~4 hrs video)
  - Do ALL programming assignments — don't skip.
- Week 18: Course 1 continued
  - Week 3 content: Logistic regression, regularization (~4 hrs video)
  - Complete all quizzes + assignments
  - Also implement everything from scratch in PyTorch alongside Numpy assignments

**Daily Block 2 (55 min): DSA — Graphs**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 80 | Number of Islands | LC 200 | Medium |
| 81 | Clone Graph | LC 133 | Medium |
| 82 | Max Area of Island | LC 695 | Medium |
| 83 | Pacific Atlantic Water Flow | LC 417 | Medium |
| 84 | Surrounded Regions | LC 130 | Medium |
| 85 | Rotting Oranges | LC 994 | Medium |
| 86 | Walls and Gates | LC 286 | Medium |

---

### WEEKS 19–20 — Graphs Part 2 + Advanced

**Daily Block 1 (55 min): Andrew Ng — Course 2 (Advanced Learning Algorithms)**
- Week 19:
  - Week 1 content: Neural networks intro, forward propagation (~4 hrs)
  - Week 2 content: Training NNs, activation functions (~4 hrs)
  - All assignments completed.
- Week 20:
  - Week 3 content: Advice for ML (bias/variance, regularization) (~3 hrs)
  - Week 4 content: Decision trees, random forests, XGBoost (~3 hrs)
  - Implement bias/variance diagnosis on your Kaggle project.

**Daily Block 2 (55 min): DSA — Graphs continued + Advanced**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 87 | Course Schedule | LC 207 | Medium |
| 88 | Course Schedule II | LC 210 | Medium |
| 89 | Redundant Connection | LC 684 | Medium |
| 90 | Number of Connected Components | LC 323 | Medium |
| 91 | Graph Valid Tree | LC 261 | Medium |
| 92 | Word Ladder | LC 127 | Hard |
| 93 | Reconstruct Itinerary | LC 332 | Hard |
| 94 | Min Cost to Connect All Points | LC 1584 | Medium |
| 95 | Network Delay Time | LC 743 | Medium |
| 96 | Swim in Rising Water | LC 778 | Hard |
| 97 | Alien Dictionary | LC 269 | Hard |
| 98 | Cheapest Flights Within K Stops | LC 787 | Medium |
| 99 | Find if Path Exists in Graph | LC 1971 | Easy |

### ✅ PHASE 1 EXIT CHECKLIST
- [ ] DSA: 99/150 Neetcode done
- [ ] Andrew Ng Course 1 + 2 completed with all assignments
- [ ] CIFAR-10 CNN project on GitHub
- [ ] Titanic Kaggle competition: score submitted
- [ ] PyTorch: can write training loop from scratch
- [ ] FastAPI + Docker: have deployed at least 1 model as API

---
---

# PHASE 2 — MACHINE LEARNING CORE
## `Month 6–9` | Weeks 21–36

**WILP Sync:** Sem 2 (Prob/Stats, DSA) + Sem 3 (Optimization for ML, Foundations of AI) — your WILP is doing theory, you build implementation

**Goal:** Deep ML understanding. Can't just call `.fit()` — must know what happens inside. DSA at 130/150.

---

### WEEKS 21–22 — ML Theory Deep Dive

**Daily Block 1 (55 min): Andrew Ng Course 3 + Unsupervised ML**
- Week 21: Unsupervised Learning — K-Means, anomaly detection, recommender systems
- Week 22: Reinforcement Learning introduction (Course 3, Week 3) — aligns with WILP Sem 5 RL preview

> WILP alignment: If WILP is covering Probability & Statistics in Sem 2 — do StatQuest's "Statistics for ML" series alongside and implement every concept.

**Daily Block 2 (55 min): DSA — 1D Dynamic Programming**
| # | Problem | Link | Difficulty |
|---|---|---|---|
| 100 | Climbing Stairs | LC 70 | Easy |
| 101 | Min Cost Climbing Stairs | LC 746 | Easy |
| 102 | House Robber | LC 198 | Medium |
| 103 | House Robber II | LC 213 | Medium |
| 104 | Longest Palindromic Substring | LC 5 | Medium |
| 105 | Palindromic Substrings | LC 647 | Medium |
| 106 | Decode Ways | LC 91 | Medium |
| 107 | Coin Change | LC 322 | Medium |
| 108 | Maximum Product Subarray | LC 152 | Medium |
| 109 | Word Break | LC 139 | Medium |
| 110 | Longest Increasing Subsequence | LC 300 | Medium |
| 111 | Partition Equal Subset Sum | LC 416 | Medium |

---

### WEEKS 23–26 — ML from Scratch + PyTorch Mastery

**Daily Block 1 (55 min): Implement ML Algorithms from Scratch**

This is where you separate from tutorial-only developers:

| Week | Algorithm | What to Implement |
|---|---|---|
| 23 | Linear Regression | Gradient descent, MSE loss, from scratch in NumPy |
| 24 | Logistic Regression | Sigmoid, cross-entropy, gradient descent in NumPy |
| 25 | Decision Tree | Node splitting, information gain, Gini impurity |
| 26 | K-Means Clustering | Centroid init, assignment step, update step |

Rules: No sklearn. No PyTorch autograd. Pure NumPy math. Verify outputs against sklearn after.

**Daily Block 2 (55 min): DSA — 2D DP + Greedy**
| # | Problem | Difficulty |
|---|---|---|
| 112 | Unique Paths | Medium |
| 113 | Longest Common Subsequence | Medium |
| 114 | Best Time to Buy/Sell Stock with Cooldown | Medium |
| 115 | Coin Change II | Medium |
| 116 | Target Sum | Medium |
| 117 | Interleaving String | Medium |
| 118 | Longest Increasing Path in Matrix | Hard |
| 119 | Distinct Subsequences | Hard |
| 120 | Edit Distance | Medium |
| 121 | Burst Balloons | Hard |
| 122 | Regular Expression Matching | Hard |
| 123 | Jump Game | Medium |
| 124 | Jump Game II | Medium |
| 125 | Gas Station | Medium |
| 126 | Hand of Straights | Medium |

---

### WEEKS 27–30 — Deep Learning from Scratch

**Daily Block 1 (55 min): Andrew Ng Deep Learning Specialization**
- Week 27: DL Spec Course 1 — Neural Networks and Deep Learning
  - Week 1 (DL): Intro to DL (~3 hrs)
  - Week 2: Neural Networks basics, logistic regression as NN (~5 hrs)
- Week 28: DL Spec Course 1 continued
  - Week 3: Shallow neural networks (~5 hrs)
  - Week 4: Deep neural networks (~5 hrs)
  - Implement 2-layer NN from scratch in NumPy — the assignment demands it.
- Week 29: DL Spec Course 2 — Improving Deep Neural Networks
  - Hyperparameter tuning, regularization, optimization (~5 hrs)
  - Implement: Dropout, BatchNorm, Adam optimizer from scratch
- Week 30: DL Spec Course 2 continued + batch norm theory
  - Implement: Mini-batch gradient descent, momentum, RMSProp, Adam

**Daily Block 2 (55 min): DSA — Finish remaining Neetcode**
| # | Category | Target |
|---|---|---|
| 127–132 | Intervals (Meeting Rooms, Merge Intervals, etc.) | 6 problems |
| 133–140 | Math & Geometry (Rotate Image, Spiral Matrix, etc.) | 8 problems |
| 141–147 | Bit Manipulation (Number of 1 bits, etc.) | 7 problems |
| 148–150 | Greedy remaining | 3 problems |

**🎯 NEETCODE 150 COMPLETE — END OF WEEK 30**

---

### WEEKS 31–36 — PyTorch Deep + CNNs + RNNs

**Daily Block 1 (55 min): DL Spec Courses 4 & 5 + Fast.ai**
- Weeks 31–32: DL Spec Course 4 — CNNs
  - ConvNet architectures, object detection (~5 hrs)
  - Implement ResNet block from scratch in PyTorch
  - Project: Transfer learning — fine-tune ResNet18 on a custom image dataset (Kaggle GPU)
- Weeks 33–34: DL Spec Course 5 — Sequence Models
  - RNNs, LSTMs, GRUs, attention basics (~6 hrs)
  - Project: Character-level language model in PyTorch (predict next character)
- Weeks 35–36: fast.ai Practical Deep Learning (lesson.fast.ai)
  - Lesson 1: Practical image classification
  - Lesson 2: Deployment
  - Lesson 3: Neural net foundations
  - Lesson 4: Natural language (NLP basics)
  - Push all projects to GitHub with README

**Daily Block 2 (55 min): Interview Prep Mode — Leetcode Medium Rotation**
- DSA is done. Now maintenance: 3 problems/day on weak areas.
- Rotate: DP → Graphs → Trees → Sliding Window every week
- Target: Solve a Medium problem in under 25 minutes consistently

### ✅ PHASE 2 EXIT CHECKLIST
- [ ] Neetcode 150: **COMPLETE** ✅
- [ ] Andrew Ng: ML Spec + DL Spec Courses 1, 2, 4, 5 done
- [ ] Implemented from scratch: Linear Reg, Logistic Reg, Decision Tree, Neural Net (NumPy)
- [ ] PyTorch: ResNet, RNN, LSTM projects on GitHub
- [ ] 5+ GitHub projects with proper READMEs
- [ ] Can solve 80% of Leetcode Mediums in <30 min

---
---

# PHASE 3 — DEEP LEARNING + TRANSFORMERS + LLMs
## `Month 10–13` | Weeks 37–52

**WILP Sync:** Sem 4 (Deep Learning, ML Fundamentals) + Sem 5 (NLP) + Sem 6 (Attention Based Architectures)
**This is the phase where your WILP curriculum and your self-study PERFECTLY align.**

**Goal:** Understand transformers at code level. Build with LLMs. Move from "user" to "builder."

> DSA drops to 3x/week (maintenance). Full energy on DL + AI Engineering foundations.

---

### WEEKS 37–40 — Transformers from Scratch

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource | Output |
|---|---|---|---|
| 37 | Word embeddings — Word2Vec, GloVe (aligns WILP Sem 6 content) | StatQuest "Word2Vec" series (~40 min) | Implement Word2Vec skip-gram in PyTorch |
| 38 | Attention mechanism — Query, Key, Value math | Andrej Karpathy "Attention is All You Need explained" | Implement self-attention layer from scratch |
| 39 | Full Transformer architecture | "Attention is All You Need" paper (arxiv.org/abs/1706.03762) + Karpathy walkthrough | Implement encoder block |
| 40 | Build mini-GPT | Karpathy "Let's build GPT from scratch" (YouTube, 2:14:00) — watch in full, implement alongside | Working character-level GPT |

> Karpathy's "Let's build GPT" is THE most important resource in this entire roadmap. Watch it 2x. Build it yourself without copy-pasting.

---

### WEEKS 41–44 — HuggingFace + BERT + LLM Basics

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource |
|---|---|---|
| 41 | HuggingFace Transformers basics | huggingface.co/learn/nlp-course — Chapter 1–3 |
| 42 | BERT — masked language modeling, fine-tuning | HuggingFace NLP Course Chapter 4–5 |
| 43 | HuggingFace Datasets, Tokenizers deep dive | Chapter 6 of HF course |
| 44 | Fine-tuning BERT for text classification | Build: Sentiment analysis on movie reviews (Kaggle GPU) |

**Projects this block:**
1. Text classifier with fine-tuned BERT — push to GitHub with demo
2. Named Entity Recognition (NER) with HuggingFace pipeline

---

### WEEKS 45–48 — LLMs + Prompt Engineering

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource |
|---|---|---|
| 45 | What LLMs actually are — pretraining, SFT, RLHF | Andrej Karpathy "State of GPT" (YouTube, 43 min) |
| 46 | Prompt engineering — zero-shot, few-shot, CoT, structured outputs | Anthropic docs + OpenAI Cookbook |
| 47 | LLM APIs — Groq (you use it at work!), OpenAI, Anthropic | Build an AI app using Groq API with tool calling |
| 48 | Structured outputs, function calling, multi-turn conversations | Anthropic docs — tool use section |

**Project:** Build a "Smart Document Q&A" bot — user uploads text, bot answers questions. Use Groq API (you already have experience from work). FastAPI + Docker.

---

### WEEKS 49–52 — RAG Foundations + Vector Databases

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource |
|---|---|---|
| 49 | Embeddings — what they are, how they work, why RAG needs them | OpenAI embeddings blog + HuggingFace sentence-transformers docs |
| 50 | Vector databases — Chroma (local), pgvector (you know PostgreSQL!) | Chroma docs (chromadb.com) |
| 51 | RAG pipeline — chunking strategies, retrieval, reranking | LlamaIndex docs (llamaindex.ai) — Starter Tutorial |
| 52 | Build your first RAG system | Full RAG pipeline: PDF ingestion → chunking → embeddings → Chroma → Groq LLM → answer |

**Phase 3 Capstone Project:**
**RAG Chatbot over Custom Documents** — full pipeline:
- Input: PDF documents
- Processing: PyMuPDF → text chunks → sentence-transformers embeddings → Chroma
- Retrieval: top-k chunks + reranking
- Generation: Groq Llama-3.3-70B (you already use this!)
- Interface: FastAPI + Docker
- Evaluation: RAGAS metrics
- Push to GitHub. Live demo on Hugging Face Spaces (free hosting).

### ✅ PHASE 3 EXIT CHECKLIST
- [ ] Transformer implemented from scratch (can explain every component)
- [ ] BERT fine-tuned project on GitHub
- [ ] Mini-GPT (Karpathy-style) built and working
- [ ] RAG pipeline deployed on Hugging Face Spaces
- [ ] HuggingFace NLP Course completed
- [ ] LLM APIs: comfortable with Groq, Anthropic, OpenAI
- [ ] 8+ GitHub projects total

---
---

# PHASE 4 — AI ENGINEERING (PRODUCTION READY)
## `Month 14–18` | Weeks 53–72

**WILP Sync:** Sem 6 (Attention Architectures, Electives) + preparing for Sem 7 Project
**Goal:** Build production-grade AI systems. Get hired.

> You know Docker. Use it everywhere. Every project is Dockerized from day 1.

---

### WEEKS 53–56 — LLM Fine-tuning

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource | Output |
|---|---|---|---|
| 53 | LoRA — what it is, why it works mathematically | HuggingFace PEFT docs + LoRA paper (arxiv.org/abs/2106.09685) | Understand parameter-efficient fine-tuning |
| 54 | QLoRA — 4-bit quantization + LoRA | QLoRA paper + Tim Dettmers blog | Fine-tune Phi-3-mini on Kaggle GPU (fits in free tier) |
| 55 | Fine-tune a domain-specific LLM | Pick domain: tiffin customer service, code assistant, medical QA | Push fine-tuned model to HuggingFace Hub |
| 56 | Evaluate fine-tuned model | BLEU, ROUGE, LLM-as-judge, task-specific metrics | Evaluation report in README |

**Model choice for free GPU:** `microsoft/Phi-3-mini-4k-instruct` (3.8B params, fits on Kaggle P100 with QLoRA)

---

### WEEKS 57–60 — AI Agents

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource |
|---|---|---|
| 57 | LLM Agents — ReAct pattern, tool calling, action loops | Anthropic docs on tool use + "ReAct" paper |
| 58 | Build an agent from scratch — no LangChain | Use Groq API directly. Agent that can search web, calculate, read files. |
| 59 | Multi-agent basics — when and why | LangGraph intro docs (langgraph.dev) |
| 60 | Production agent — error handling, fallbacks, logging | Build: Agent that monitors your tiffin service data and generates daily reports |

---

### WEEKS 61–64 — MLOps Production

**Primary Focus (1.5 hrs/day):**
You know Docker. Now add the rest of the production stack.

| Week | Topic | Resource | Output |
|---|---|---|---|
| 61 | MLflow — experiment tracking, model registry | mlflow.org/docs — Quickstart | Track all your training runs |
| 62 | Model serving — FastAPI + Uvicorn + Gunicorn + Nginx | Build production-grade API server | Deploy model with proper concurrency |
| 63 | Docker Compose — multi-container apps | docs.docker.com/compose/ | Compose: API + Redis cache + PostgreSQL |
| 64 | GitHub Actions — CI/CD for ML projects | Build pipeline: lint → test → build Docker → push to Hub | Auto-deploy on push |

---

### WEEKS 65–68 — LLM Evaluation + System Design

**Primary Focus (1.5 hrs/day):**

| Week | Topic | Resource |
|---|---|---|
| 65 | RAGAS — evaluating RAG pipelines | docs.ragas.io |
| 66 | LLM-as-judge evaluation framework | Build your own eval harness for your projects |
| 67 | AI System Design — latency, cost, caching, fallbacks | "Designing ML Systems" (Chip Huyen) — Chapters 7–9 |
| 68 | AI System Design practice — design 3 systems from scratch | RAG at scale, real-time inference, batch processing |

---

### WEEKS 69–72 — JOB HUNT + INTERVIEW PREP

**Primary Focus (Split equally):**

| Activity | Time | Details |
|---|---|---|
| DSA Sharpening | 45 min/day | Neetcode.io — revisit all 150, focus on patterns |
| System Design | 30 min/day | AI system design + general (Grokking System Design) |
| Project Polish | 30 min/day | Improve READMEs, add demos, fix bugs |
| Applications | 1 hr/day | Apply to 5 companies/day — track in a spreadsheet |
| LinkedIn | 30 min/day | Post, engage, DM engineers (not HR) |
| Mock Interviews | 2×/week | Pramp.com (free peer mock interviews) |

---

## 🚀 CAPSTONE PROJECTS (All 4 Required for Job Applications)

### Project 1: RAG Chatbot (Phase 3 — Month 13)
```
Stack: PyMuPDF + Sentence-Transformers + ChromaDB + Groq + FastAPI + Docker
Eval:  RAGAS metrics (faithfulness, answer relevancy, context precision)
Host:  HuggingFace Spaces (Gradio UI) + Docker Hub image
```

### Project 2: Fine-tuned Domain LLM (Phase 4 — Month 15)
```
Stack: Phi-3-mini + QLoRA + PEFT + HuggingFace Trainer + Kaggle GPU
Domain: Tiffin service customer support OR Indian law QA OR code review
Host:  HuggingFace Hub (public model) + Gradio demo
```

### Project 3: AI Agent with Tool Use (Phase 4 — Month 16)
```
Stack: Groq API + custom tool framework + FastAPI + Docker + Redis (memory)
Tools: Web search, calculator, database query, file reader
Host:  Dockerized, deployed on Railway.app (free tier)
```

### Project 4: End-to-End ML System with MLOps (Phase 4 — Month 17)
```
Stack: PyTorch + MLflow + FastAPI + Docker Compose + GitHub Actions + PostgreSQL
Pipeline: Data → Training → Registry → API → Monitoring
Host:  GitHub with CI/CD pipeline, README with architecture diagram
```

> 💡 **WILP Tip:** Use Project 1 (RAG) or Project 4 (ML System) as your Sem 7 dissertation. Start planning with your WILP mentor from Month 12. Kill two birds.

---

## 💼 JOB HUNT STRATEGY (Month 17–18)

### Target Companies (India — AI Engineer Roles)
| Tier | Companies | Salary Range |
|---|---|---|
| Tier 1 | Sarvam AI, Krutrim, Ola Krutrim AI | ₹18–35 LPA |
| Tier 2 | Clevertap, Razorpay AI, Swiggy AI, Zepto | ₹14–22 LPA |
| Tier 3 | AI-first startups (YC-backed Indian) | ₹12–20 LPA |
| Service (avoid) | Infosys, TCS AI divisions | Low learning, low pay |

### Resume Must-Haves
- Projects at the top — before education
- GitHub links for every project
- Metrics for everything: "Reduced RAG latency by 40%", "Fine-tuned Phi-3 achieving 87% accuracy"
- BITS WILP listed — it's real, use it
- No "familiar with" — only "built", "deployed", "implemented"

### Interview Preparation
| Type | Prepare | Resource |
|---|---|---|
| DSA | Neetcode 150 + Leetcode Mediums | 3 problems/day |
| ML Fundamentals | Be able to explain backprop, attention, LoRA | Andrew Ng + your own notes |
| AI System Design | RAG, fine-tuning tradeoffs, serving at scale | Chip Huyen's book |
| Project Deep Dive | Know every line of your projects | No AI-generated code allowed |
| Behavioral | STAR format, 5 stories ready | Failure, success, conflict, learning, leadership |

---

## 📚 COMPLETE RESOURCE LIST

### Math
| Resource | Link | Phase |
|---|---|---|
| 3Blue1Brown Linear Algebra (13 videos, ~2.5 hrs) | youtube.com/3blue1brown | Phase 0 |
| 3Blue1Brown Calculus (10 videos, ~2.5 hrs) | youtube.com/3blue1brown | Phase 0 |
| StatQuest Statistics Playlist | youtube.com/@statquest | Phase 0–1 |
| Khan Academy (gap filling) | khanacademy.org/math | Phase 0 |

### DSA
| Resource | Link | Phase |
|---|---|---|
| Neetcode.io (150 problems, organized) | neetcode.io | Phase 0–2 |
| Neetcode YouTube (video solutions) | youtube.com/@NeetCode | Phase 0–2 |
| Leetcode | leetcode.com | All phases |

### ML/DL
| Resource | Link | Phase |
|---|---|---|
| Andrew Ng ML Specialization (3 courses) | coursera.org — free audit | Phase 1–2 |
| Andrew Ng DL Specialization (5 courses) | coursera.org — free audit | Phase 2–3 |
| fast.ai Practical Deep Learning | lesson.fast.ai | Phase 2 |
| Hands-On ML — Aurélien Géron (book) | O'Reilly (free online many places) | Phase 1–2 |

### Transformers + LLMs
| Resource | Link | Phase |
|---|---|---|
| Andrej Karpathy "Let's build GPT" (2:14 hrs) | youtube.com/@AndrejKarpathy | Phase 3 |
| Andrej Karpathy "State of GPT" (43 min) | youtube.com/@AndrejKarpathy | Phase 3 |
| HuggingFace NLP Course (free) | huggingface.co/learn/nlp-course | Phase 3 |
| "Attention is All You Need" paper | arxiv.org/abs/1706.03762 | Phase 3 |

### AI Engineering
| Resource | Link | Phase |
|---|---|---|
| HuggingFace PEFT docs | huggingface.co/docs/peft | Phase 4 |
| LlamaIndex docs | llamaindex.ai | Phase 3–4 |
| RAGAS docs | docs.ragas.io | Phase 4 |
| Designing ML Systems — Chip Huyen (book) | chinahuyen.com | Phase 4 |
| MLflow docs | mlflow.org/docs | Phase 4 |
| Full Stack Deep Learning (free) | fullstackdeeplearning.com | Phase 4 |

---

## 📈 MILESTONE TRACKER

| # | Milestone | Month | Status |
|---|---|---|---|
| 1 | 45 Neetcode problems done | 2 | ⬜ |
| 2 | First ML model deployed as API (Docker) | 2 | ⬜ |
| 3 | 99 Neetcode problems done | 5 | ⬜ |
| 4 | Andrew Ng ML Spec complete | 5 | ⬜ |
| 5 | CIFAR-10 CNN project on GitHub | 5 | ⬜ |
| 6 | Neetcode 150 COMPLETE | 8 | ⬜ |
| 7 | Andrew Ng DL Spec complete | 9 | ⬜ |
| 8 | 5+ GitHub projects live | 9 | ⬜ |
| 9 | Transformer implemented from scratch | 11 | ⬜ |
| 10 | HuggingFace BERT project deployed | 12 | ⬜ |
| 11 | RAG chatbot live on HuggingFace Spaces | 13 | ⬜ |
| 12 | Fine-tuned LLM on HuggingFace Hub | 15 | ⬜ |
| 13 | AI Agent project deployed | 16 | ⬜ |
| 14 | CI/CD pipeline for ML project | 17 | ⬜ |
| 15 | LinkedIn: 10+ posts published | 17 | ⬜ |
| 16 | First AI Engineer interview | 17 | ⬜ |
| 17 | 50+ applications sent | 18 | ⬜ |
| 18 | **Job offer received** | 18 | ⬜ |

## 📅 PROGRESS LOG

### Phase 0 Week 1 (May 18, 2026 - May 24, 2026)
- Python Environment Setup: ✅ (Python 3.14, Git, Docker, Pytest)
- Python Syntax Review: ✅
- Intermediate Python (List comp, Lambda, Map, Zip): ✅
- CSV Reader Script: ✅
- Neetcode Arrays & Hashing (9/9 done): ✅ COMPLETE
  - Contains Duplicate
  - Valid Anagram
  - Two Sum
  - Group Anagrams
  - Top K Frequent Elements
  - Encode and Decode Strings
  - Product of Array Except Self
  - Valid Sudoku
  - Longest Consecutive Sequence
- NumPy Basics (Vector/Matrix ops, Dot, Matmul): ✅
- Git repo initialized and work tracked: ✅

---

## 🔴 THE IRON RULES

1. **DSA every day for 6 months.** No AI help on problems. Attempt 20 min before looking at solutions.
2. **No AI-generated code in your learning projects.** Use AI to debug — never to build. Interviewers will expose you in 5 minutes.
3. **Every project on GitHub.** Even ugly ones. Date-stamped proof of learning.
4. **Colab/Kaggle for GPU.** Never pay for GPU until you're employed.
5. **WILP assignments done properly.** Don't copy. Your WILP math courses directly feed your ML understanding.
6. **LinkedIn post every 2 weeks from Month 2.** What you built, what you learned, what was hard.
7. **Sunday weekly review — every week — no exceptions.**
8. **Minimum viable day = 1 Leetcode problem + 1 video.** On your worst days. No zeros.
9. **Use your tiffin service automation for projects.** Real-world problems you already understand beat generic tutorials.
10. **Switch jobs at Month 16 or later — not before.** You need the projects done first.

---

*Version 2.0 | Built for Rohit | BITS WILP AI/ML Synced | CPU-only hardware adapted*
*Last Updated: May 2026*
