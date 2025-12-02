# MAT496 - Monsoon 2025
## AI Development with Langchain Framework

---

## 📚 Course Modules

| Module | Topic | Resource |
|--------|-------|----------|
| **Module 1** | Langchain Tutorials | [Documentation](https://python.langchain.com/docs/tutorials/) |
| **Module 2** | Langsmith | [Course](https://academy.langchain.com/courses/intro-to-langsmith) |
| **Module 3** | Langgraph | [Course](https://academy.langchain.com/courses/intro-to-langgraph) |
| **Capstone** | Research Assistant | [Deep Research Course](https://academy.langchain.com/courses/deep-research-with-langgraph) |

### 🎯 Capstone Project Adaptations
Choose one specialized research assistant for:
- Scientific research review writing
- Legal case building
- Economic policy analysis
- Custom domain of your choice

---

## 🧪 Experimentation Log

### Module 1: Langchain Basics

#### **Notebook 1a: Basic Chatbot** (`nb01_langchain_basic_chatbot.ipynb`)

**Models Tested:**
- `meta-llama/llama-4-maverick-17b-128e-instruct`
- `llama-3.3-70b-versatile`

| Experiment | Objective | Key Tests |
|------------|-----------|-----------|
| **1. Context Window Testing** | Evaluate context handling limits | Small (~60 chars), Medium (3000 chars), Large (full book.txt) |
| **2. Response Time Analysis** | Measure performance metrics | Response time, length, throughput (chars/sec) |
| **3. Multi-Turn Conversation** | Test memory retention | 3-turn math tutor conversation with context building |
| **4. Edge Case Handling** | Test robustness | Empty strings, repetitive patterns, excessive whitespace |

---

#### **Notebook 1b: Model IQ Testing** (`nb01a_models_IQ_testing.ipynb`)

**Models Compared:**
- `llama3-8b-8192`
- `llama-3.3-70b-versatile`
- `meta-llama/llama-4-maverick-17b-128e-instruct`

| Test Category | Focus Areas | Sample Problems |
|---------------|-------------|-----------------|
| **1. Logical Reasoning** | Problem-solving & deduction | Water jug, hotel paradox, two-door riddle |
| **2. Mathematical Reasoning** | Calculation accuracy & intuition | Bat & ball, exponential growth, relative motion |
| **3. Pattern Recognition** | Sequence identification | Fibonacci, primes, geometric progressions |
| **4. Verbal Reasoning** | Analogies & relationships | Occupational, categorical, antonym pairs |
| **5. Spatial Reasoning** | 3D visualization | Painted cube, paper folding, Rubik's cube |
| **6. Context Window Challenge** | Long-context handling | Multi-department salary calculations |
| **7. Creative Problem Solving** | Lateral thinking | Elevator, photographer, match lighting puzzles |
| **8. Performance Benchmarking** | Speed vs. accuracy | Response time, length, throughput comparison |

---

#### **Notebook 1c: Prompt Engineering** (`nb02_prompts.ipynb`)

| Experiment | Techniques Tested | Purpose |
|------------|-------------------|---------|
| **1. Zero-Shot vs Few-Shot** | No examples vs. 3 labeled examples | Evaluate impact of examples on accuracy |
| **2. Chain-of-Thought (CoT)** | Standard vs. step-by-step reasoning | Test transparency and accuracy gains |
| **3. Role-Based Prompting** | 5 roles: Generic, Expert, Teacher, Journalist, Skeptic | Assess role influence on depth and tone |
| **4. Prompt Length vs Quality** | Minimal to over-specified prompts | Find optimal verbosity balance |
| **5. Format Control** | JSON, XML, Markdown, bullet points | Structured output generation |
| **6. Instruction Clarity** | Vague vs. precise instructions | Impact on output quality |
| **7. System Message Impact** | With/without system instructions | Behavior modification effectiveness |
| **8. Constraints & Guardrails** | Word limits, forbidden topics | Output control testing |
| **9. Temperature Effects** | 0.0 to 2.0 temperature range | Creativity vs. consistency trade-offs |

---

### Module 2: Semantic Search & RAG

#### **Notebook 2a: RAG Optimization** (`nb04_semantic_search_rag.ipynb`)

**Document Sources:**
- Paul Graham essays
- State of the Union speeches
- Custom text datasets

| Experiment | Configuration | Evaluation Metrics |
|------------|---------------|-------------------|
| **1. Chunking Strategy** | Fixed (500, 1000, 2000 chars) vs. recursive | Retrieval accuracy, answer quality |
| **2. Embedding Comparison** | OpenAI vs. HuggingFace | Semantic similarity, speed |
| **3. Retrieval Methods** | Similarity search, MMR, compression | Relevance, diversity, context size |
| **4. Vector Store Performance** | Chroma, FAISS, in-memory | Speed, scalability, persistence |
| **5. Chunk Overlap Impact** | 0%, 10%, 20% overlap | Context continuity |
| **6. Query Transformation** | Original, rewritten, multi-query | Coverage and precision |

**Key Metrics:**
- Retrieval precision & recall
- Answer relevance scores
- Response generation time
- Context window utilization

---

### Module 3: Tools & Agents

#### **Notebook 3a: Basic Tool Calling** (`nb05_tools.ipynb`)

**Tools Implemented:**
- Calculator (arithmetic operations)
- Database query (mock customer DB)
- Weather API (current conditions)
- Unit converter (temperature, distance)

| Experiment | Objective | Test Cases |
|------------|-----------|------------|
| **1. Single Tool Usage** | Direct function binding | Simple calculations, single queries |
| **2. Multi-Tool Coordination** | Tool selection logic | Mixed tasks requiring different tools |
| **3. Error Recovery** | Handling failures | Invalid inputs, API timeouts |
| **4. Parallel Tool Execution** | Concurrent operations | Multiple independent queries |

---

#### **Notebook 3b: Web Search Agent** (`nb06_web_search_agent.ipynb`)

**Search Tools:**
- DuckDuckGo, Tavily, Wikipedia
- Custom scraping functions

| Experiment | Focus | Queries Tested |
|------------|-------|----------------|
| **1. Search Accuracy** | Result relevance | Current events, historical facts |
| **2. Source Verification** | Cross-referencing | Multi-source validation |
| **3. Summarization Quality** | Information synthesis | Long articles, multiple sources |
| **4. Real-Time Data** | Fresh information | Stock prices, weather, news |

---

#### **Notebook 3c: ReAct Agent** (`nb07_react_agent.ipynb`)

**ReAct Pattern:** Reasoning + Acting in iterative loop

| Experiment | Test Scenario | Evaluation |
|------------|---------------|------------|
| **1. Problem Decomposition** | Complex multi-step tasks | Step count, logical flow |
| **2. Tool Selection Reasoning** | Why agent chose specific tools | Decision transparency |
| **3. Error Handling** | Recovery from failures | Retry strategies, fallbacks |
| **4. Performance Comparison** | ReAct vs. direct tool binding | Speed, quality, reliability |

**When to Use:**
- **ReAct Agent:** Complex decisions, sequential dependencies, debugging needed
- **Direct Tool Binding:** Simple scenarios, parallel execution, low latency required

---

### Module 4: Model Context Protocol (MCP)

**MCP Servers:**
- Math Server (custom Python)
- Fetch Server (official)
- Sequential Thinking Server (official)

#### **Notebook 4a: Single Server** (`client_01_math.ipynb`)

| Experiment | Operations Tested | Features |
|------------|-------------------|----------|
| **1. Basic Operations** | Division, square root, power, absolute | Connection establishment, error handling |
| **2. Multi-Step Calculations** | 4-step complex workflow | Problem decomposition, reasoning trace |
| **3. Conversational Context** | Follow-up calculations | Context retention, reference resolution |

---

#### **Notebook 4b: Dual Server** (`client_02_math_and_fetch.ipynb`)

| Experiment | Objective | Metrics |
|------------|-----------|---------|
| **1. Tool Selection** | Cross-server routing | Selection accuracy |
| **2. Combined Operations** | Fetch → Process → Calculate | Multi-server workflow |
| **3. Performance Comparison** | Math vs. Fetch benchmarking | Response time, throughput |

---

#### **Notebook 4c: Triple Server** (`client_03_math_and_fetch_seq_thinking.ipynb`)

| Experiment | Integration | Analytics |
|------------|-------------|-----------|
| **1. Complex Reasoning** | 3-server workflow | Reasoning trace visualization |
| **2. Server Orchestration** | Sequential coordination | Usage statistics, call distribution |

**MCP Best Practices:**
- Use `errlog=None` in Jupyter notebooks
- Test single-server before multi-server
- Monitor performance across servers
- Properly manage async context managers

---

## 📊 Project Summary

### Scope
- **Notebooks Enhanced:** 11
- **Total Experiments:** 50+
- **Models Tested:** 5+ LLM variants
- **Tools Integrated:** 15+

### Experiment Distribution
| Category | Count |
|----------|-------|
| Model Testing & Chatbot | 12 |
| Prompt Engineering | 9 |
| RAG Optimization | 6 |
| Tool Calling | 11 |
| Web Search | 4 |
| ReAct Agents | 4 |
| MCP Integration | 8 |

### Learning Outcomes
✅ Context window management and limitations  
✅ Performance benchmarking across architectures  
✅ Prompt engineering best practices  
✅ RAG pipeline optimization  
✅ Tool selection and coordination  
✅ Agent reasoning patterns  
✅ Multi-server MCP integration  
✅ Production-ready code patterns

---

## 🎓 Evaluation Criteria

Each experiment includes:
- ✓ Clear objectives and test cases
- ✓ Measurable metrics and results
- ✓ Performance comparisons
- ✓ Best practice documentation
- ✓ Well-commented code
- ✓ Error handling examples

---

**Last Updated:** October 23, 2025