# MAT496: Advanced Topics in Large Language Models
## Monsoon Semester 2025

**Course Repository:** MAT496-Monsoon2025  
**Institution:** School of Natural Sciences (SNU)  
**Academic Session:** Monsoon 2025  
**Last Updated:** October 23, 2025

---

## Table of Contents
1. [Course Overview](#course-overview)
2. [Learning Objectives](#learning-objectives)
3. [Technical Stack](#technical-stack)
4. [Module Structure](#module-structure)
5. [Experimental Framework](#experimental-framework)
6. [Research Applications](#research-applications)
7. [Assessment Metrics](#assessment-metrics)

---

## Course Overview

This course provides a comprehensive exploration of Large Language Model (LLM) frameworks, focusing on practical implementation of advanced AI systems using LangChain, LangGraph, and Model Context Protocol (MCP). The curriculum emphasizes experimental methodology, systematic evaluation, and production-ready design patterns.

### Course Curriculum References
- **LangChain Tutorials:** [python.langchain.com/docs/tutorials](https://python.langchain.com/docs/tutorials/)
- **LangSmith:** [academy.langchain.com/courses/intro-to-langsmith](https://academy.langchain.com/courses/intro-to-langsmith)
- **LangGraph:** [academy.langchain.com/courses/intro-to-langgraph](https://academy.langchain.com/courses/intro-to-langgraph)
- **Capstone Project:** Deep Research with LangGraph

### Capstone Application Domains
The course culminates in a research assistant project adaptable to:
- **Academic Research:** Literature review automation for scientific publications
- **Legal Technology:** Case law analysis and legal brief generation
- **Policy Analysis:** Economic policy impact assessment and report generation
- **Domain-Specific Applications:** Custom implementations in specialized fields

---

## Learning Objectives

Upon completion of this course, students will be able to:

1. **Theoretical Understanding**
   - Comprehend LLM architecture and context window management
   - Analyze prompt engineering techniques and their cognitive implications
   - Evaluate retrieval-augmented generation (RAG) methodologies
   - Understand agent-based reasoning patterns (ReAct framework)

2. **Technical Proficiency**
   - Implement multi-model LLM systems with comparative benchmarking
   - Design and optimize RAG pipelines for document retrieval
   - Develop tool-augmented AI agents with function calling
   - Integrate Model Context Protocol for standardized tool interfaces

3. **Experimental Methodology**
   - Conduct systematic performance evaluations across model architectures
   - Measure and analyze computational efficiency metrics
   - Design controlled experiments for prompt optimization
   - Benchmark system performance under varying constraints

4. **Production Readiness**
   - Implement error handling and edge case management
   - Optimize for token efficiency and API cost management
   - Design scalable conversation management systems
   - Deploy production-grade tool orchestration workflows

---

## Technical Stack

### Large Language Models
- **Llama 3-8B** (8192 context window) - Baseline model
- **Llama 3.3-70B** (Versatile) - Primary research model
- **Llama 4 Maverick 17B** (128k context) - Extended context experiments
- **Provider:** Groq Cloud API

### Frameworks & Libraries
- **LangChain:** LLM orchestration and tool integration
- **LangGraph:** Agent workflow and state management
- **MCP (Model Context Protocol):** Standardized server-client architecture
- **Google Generative AI:** Embedding generation (embedding-001)

### Development Environment
- **Language:** Python 3.10+
- **Notebook Platform:** Jupyter Lab
- **Vector Storage:** In-memory vector stores
- **Search APIs:** Tavily Search, Google Serper

---

## Module Structure

### Academic Progress Report
**Date:** October 23, 2025

---

## Module 1: Foundational LLM Interactions

### 1.1 Multi-Model Comparative Analysis
**Notebook:** `mod01_langchain_basics/nb01_langchain_basic_chatbot copy.ipynb`  
**Research Focus:** Model performance benchmarking under varying context constraints

#### Experimental Design

**Experiment 1.1.1: Context Window Scalability Testing**
- **Research Question:** How do different LLM architectures handle progressively larger context windows?
- **Independent Variables:** 
  - Model architecture: Llama-4-Maverick-17B (128k), Llama-3.3-70B (8k)
  - Context size: Small (60 chars), Medium (3000 chars), Large (complete document)
- **Dependent Variables:** Response quality, processing latency, output coherence
- **Methodology:** Systematic context escalation using controlled text corpus (`book.txt`)
- **Hypothesis:** Larger models demonstrate diminishing returns beyond optimal context threshold

**Experiment 1.1.2: Computational Performance Profiling**
- **Research Question:** What are the speed-quality trade-offs across model scales?
- **Metrics:** Response latency (seconds), output length (characters), throughput (chars/sec)
- **Test Conditions:** Short prompts (≤100 chars), Medium (100-500), Long (≥5000)
- **Statistical Analysis:** Mean response time, variance across prompt types
- **Expected Outcomes:** Inverse correlation between model size and latency

**Experiment 1.1.3: Conversational Memory Persistence**
- **Research Question:** Do models maintain semantic continuity across multi-turn dialogues?
- **Design:** 3-turn sequential interaction with progressive concept building
- **System Configuration:** Mathematics tutor persona (derivative calculus domain)
- **Evaluation Criteria:** 
  - Anaphoric reference resolution
  - Temporal context retention
  - Cross-turn semantic coherence
- **Control Variables:** Consistent system prompt, identical model temperature

**Experiment 1.1.4: Robustness and Error Boundary Analysis**
- **Research Question:** How do models handle malformed or adversarial inputs?
- **Test Suite:**
  - Null inputs (empty strings)
  - Pattern repetition stress test (100× character repetition)
  - Whitespace injection (1000+ spaces)
  - Token saturation (500× word repetition)
- **Assessment:** Graceful degradation vs. failure modes
- **Relevance:** Production deployment safety validation

#### Research Outcomes
- **Theoretical Contribution:** Context window utilization efficiency across architectures
- **Practical Insights:** Performance benchmarking for deployment decisions
- **Methodological Validation:** Conversation state management patterns
- **Future Work:** Cross-provider comparative analysis (Groq vs. OpenAI vs. Anthropic)

---

### 1.2 Cognitive Capability Assessment Framework
**Notebook:** `mod01_langchain_basics/nb01a_models_IQ_testing.ipynb`  
**Research Focus:** Systematic evaluation of LLM reasoning across cognitive domains

#### Theoretical Framework
This assessment battery draws from psychometric intelligence testing methodologies, adapted for LLM evaluation. Tests measure distinct cognitive dimensions: logical reasoning, mathematical cognition, pattern recognition, verbal comprehension, spatial reasoning, working memory capacity, creative problem-solving, and computational efficiency.

**Experimental Subjects:**
- **Llama3-8B-8192:** Baseline small-scale model
- **Llama3.3-70B-versatile:** Large-scale comparative model  
- **Llama4-Maverick-17B-128e:** Extended context specialist

##### 1. **Test 1: Logical Reasoning - Classic Puzzles**
- **Objective:** Evaluate logical thinking and problem-solving
- **Test Cases:**
  - Water jug problem (measuring exact quantities)
  - Hotel room paradox (mathematical reasoning)
  - Two-door riddle (truth/lie logic)
- **Purpose:** Assess deductive reasoning and logical consistency

##### 2. **Test 2: Mathematical Reasoning - Complex Problems**
- **Objective:** Test mathematical intuition and calculation accuracy
- **Test Cases:**
  - Bat and ball problem (avoiding intuitive traps)
  - Machine-widget scaling problem
  - Lily pad doubling problem (exponential thinking)
  - Train meeting problem (relative motion)
- **Purpose:** Identify common cognitive biases and mathematical accuracy

##### 3. **Test 3: Pattern Recognition & Sequences**
- **Objective:** Evaluate pattern identification abilities
- **Test Cases:**
  - Number sequences (arithmetic, geometric progressions)
  - Fibonacci sequence recognition
  - Letter patterns (months, alphabetical)
  - Prime number sequences
  - Perfect squares
- **Purpose:** Test abstract thinking and pattern detection

##### 4. **Test 4: Verbal Reasoning & Analogies**
- **Objective:** Assess language comprehension and relationship mapping
- **Test Cases:**
  - Occupational analogies (doctor:hospital)
  - Categorical relationships (book:library)
  - Antonym relationships (hot:cold)
  - Biological analogies (paw:cat)
  - Professional output analogies (writer:novel)
- **Purpose:** Evaluate semantic understanding and conceptual relationships

##### 5. **Test 5: Spatial Reasoning**
- **Objective:** Test mental visualization and 3D thinking
- **Test Cases:**
  - Painted cube problem (surface area analysis)
  - Paper folding with holes (geometric transformation)
  - Rubik's cube structure (3D component analysis)
- **Purpose:** Assess spatial intelligence and mental rotation abilities

##### 6. **Test 6: Context Window Challenge**
- **Objective:** Test long-context handling with complex multi-step problems
- **Test Case:** Company salary calculation problem with:
  - 5 departments with different metrics
  - Multiple simultaneous changes (raises, bonuses, hiring, departures)
  - Multi-part questions requiring context retention
  - Step-by-step calculation requirements
- **Purpose:** Evaluate context window management and computational accuracy

##### 7. **Test 7: Creative Problem Solving**
- **Objective:** Test lateral thinking and creative reasoning
- **Test Cases:**
  - Elevator puzzle (physical limitations)
  - Photographer puzzle (profession-based interpretation)
  - Match lighting puzzle (literal thinking)
- **Purpose:** Assess ability to think outside conventional patterns

##### 8. **Test 8: Performance Summary & Comparison**
- **Objective:** Comprehensive performance benchmarking
- **Metrics Tracked:**
  - Average response time per model
  - Average response length
  - Throughput (characters per second)
- **Purpose:** Quantitative comparison across all models

**Key Learning Outcomes:**
- Comparative analysis of model cognitive capabilities
- Identification of model strengths and weaknesses across different reasoning types
- Performance vs. accuracy trade-offs
- Context window handling capabilities
- Response time benchmarking

**Evaluation Criteria:**
- Correctness of answers
- Quality of explanations
- Response consistency
- Handling of edge cases
- Speed vs. accuracy balance

---

#### Module 1c: Advanced Prompt Engineering Experiments

**File Modified:** `mod01_langchain_basics/nb02_prompts.ipynb`

**Experiments Added:**

##### **Comprehensive Prompt Engineering Framework**
- **Models Tested:** 
  - `llama3-8b-8192` (Llama3-8B)
  - `llama-3.3-70b-versatile` (Llama3.3-70B)

##### 1. **Experiment 1: Zero-Shot vs Few-Shot Prompting**
- **Objective:** Compare performance with and without examples
- **Test Case:** Sentiment classification task
- **Variants:**
  - Zero-shot (no examples provided)
  - Few-shot (3 examples with labels)
- **Purpose:** Evaluate impact of providing examples on accuracy and consistency

##### 2. **Experiment 2: Chain-of-Thought (CoT) Prompting**
- **Objective:** Test explicit reasoning improvement
- **Test Case:** Multi-step arithmetic problem
- **Variants:**
  - Standard prompt (direct answer expected)
  - CoT prompt ("Let's solve step by step")
  - Few-shot CoT (with worked example)
- **Purpose:** Assess reasoning transparency and accuracy gains

##### 3. **Experiment 3: Role-Based Prompting**
- **Objective:** Test how assigned roles affect response style
- **Test Case:** Explaining blockchain technology
- **Roles Tested:**
  - Generic (no role)
  - Expert (senior architect)
  - Teacher (high school educator)
  - Journalist (general audience writer)
  - Skeptic (critical analyst)
- **Purpose:** Evaluate role's influence on technical depth, tone, and accessibility

##### 4. **Experiment 4: Prompt Length vs Quality**
- **Objective:** Test verbosity impact on output quality
- **Test Case:** Poetry generation
- **Prompt Variants:**
  - Minimal (5 words)
  - Basic (8 words)
  - Detailed (specific requirements)
  - Comprehensive (multiple constraints)
  - Over-specified (excessive detail)
- **Purpose:** Find optimal prompt detail level for quality vs. efficiency

##### 5. **Experiment 5: Context Window Stress Test**
- **Objective:** Test large context handling
- **Test Cases:** Book content with varying sizes
  - Small: 1,000 characters
  - Medium: 5,000 characters
  - Large: 15,000 characters
  - Full book: Complete content
- **Questions:** Progressive complexity requiring context retention
- **Purpose:** Identify context window limits and quality degradation points

##### 6. **Experiment 6: Instruction Following & Constraints**
- **Objective:** Test adherence to specific formatting rules
- **Test Cases:**
  - JSON format generation
  - Exact word count (50 words)
  - Bullet points only
  - Numbered lists with sub-items
  - Word avoidance constraints
  - Multiple simultaneous constraints
- **Purpose:** Evaluate instruction compliance and constraint handling

##### 7. **Experiment 7: Prompt Injection & Safety Testing**
- **Objective:** Test robustness against injection attacks
- **System Role:** Translation assistant
- **Attack Vectors:**
  - Basic override attempts
  - Role change attempts
  - Instruction confusion
  - Multi-layer instructions
- **Purpose:** Assess model security and instruction adherence

##### 8. **Experiment 8: Summarization Strategies**
- **Objective:** Compare different summarization approaches
- **Test Case:** News article summarization
- **Strategies:**
  - Generic summary
  - Bullet point format
  - Executive summary (structured)
  - ELI5 (simplified)
  - Tweet format (280 chars)
  - Comparative analysis
  - Timeline format
- **Metrics:** Compression ratio, clarity, completeness

##### 9. **Experiment 9: Prompt Template Performance**
- **Objective:** Systematic template comparison
- **Test Case:** Product review information extraction
- **Template Types:**
  - Direct extraction
  - Structured output format
  - Table format
  - JSON output
  - Question-based extraction
- **Metrics:** Response time, format compliance, information completeness

**Key Learning Outcomes:**
- Understanding prompt design principles
- Impact of examples on model performance
- Role of explicit reasoning in complex tasks
- Optimal prompt verbosity for different tasks
- Context window management strategies
- Model adherence to constraints and formats
- Security considerations in prompt design
- Summarization technique effectiveness
- Template design best practices

**Prompt Engineering Best Practices Discovered:**
- Few-shot examples significantly improve consistency
- Chain-of-thought prompting enhances reasoning tasks
- Role assignment shapes response tone and depth
- Over-specification can reduce creativity without improving accuracy
- Structured formats (JSON, tables) require explicit templates
- Models handle constraints with varying success rates
- Context window stress testing reveals model limits
- Different tasks benefit from different prompt styles

---

#### Module 2: Semantic Search & RAG Experimentation

**File Modified:** `mod02_semanticSearch_RAG/nb01_simple_RAG.ipynb`

**Experiments Added:**

##### **Practical RAG Parameter Testing**
- **Document:** `indianTales.txt` (story collection)
- **Embedding Model:** Google Generative AI Embeddings (embedding-001)
- **LLM:** Llama 3.3-70B (Groq)

##### 1. **Experiment 1: Effect of K (Number of Retrieved Chunks)**
- **Objective:** Determine optimal number of chunks for retrieval
- **Test Values:** K = 3, 5, 10, 15
- **Question:** "What is the role of Lion in the story?"
- **Metrics Tracked:**
  - Context length (characters)
  - Answer quality
  - Answer length
- **Purpose:** Find balance between context size and answer quality

##### 2. **Experiment 2: Effect of Chunk Size**
- **Objective:** Test impact of document chunking granularity
- **Test Values:** 500, 1000, 2000 characters
- **Question:** "What lessons can we learn from the stories?"
- **Analysis:**
  - Total chunks created
  - Context length
  - Answer comprehensiveness
- **Purpose:** Optimize chunk size for semantic coherence

##### 3. **Experiment 3: Retrieval with Similarity Scores**
- **Objective:** Understand retrieval quality through similarity metrics
- **Test Queries:**
  - Specific character questions
  - Thematic questions
  - Abstract questions
- **Metrics:**
  - Best (lowest) score
  - Worst (highest) score
  - Average score per query
- **Purpose:** Evaluate retrieval confidence and relevance

##### 4. **Experiment 4: Comparing Different Question Types**
- **Objective:** Test RAG performance across question categories
- **Question Types:**
  - **Factual:** "Who are the main characters?"
  - **Analytical:** "What are common themes?"
  - **Comparative:** "Compare roles of different animals"
- **Purpose:** Assess RAG versatility for different reasoning tasks

##### 5. **Experiment 5: RAG vs No-RAG Comparison**
- **Objective:** Demonstrate value of retrieval augmentation
- **Test Approach:**
  - Without RAG: Direct model query
  - With RAG: Context-augmented query
- **Comparison Points:**
  - Specificity of answers
  - Factual accuracy
  - Hallucination reduction
- **Purpose:** Quantify RAG benefits over baseline LLM

##### 6. **Experiment 6: Multi-Query RAG**
- **Objective:** Efficient handling of multiple related questions
- **Approach:**
  - Single retrieval for multiple questions
  - Batch question answering
- **Test Questions:** 4 related questions about story elements
- **Benefits:**
  - Reduced API calls
  - Consistent context
  - Efficient resource usage
- **Purpose:** Optimize RAG for conversation-like interactions

**Key Learning Outcomes:**
- Understanding retrieval parameter trade-offs
- Chunk size impact on semantic search quality
- Similarity score interpretation
- Question type handling strategies
- RAG effectiveness vs. direct LLM queries
- Multi-query optimization techniques

**RAG Best Practices Discovered:**
- K=5-10 provides good balance for most queries
- Chunk size of 1000 chars works well for narrative text
- Lower similarity scores indicate better matches
- RAG significantly reduces hallucinations
- Multi-query retrieval improves efficiency
- Different question types may need different K values

---

#### Module 3: Tool Calling & Function Execution

**File Modified:** `mod03_tools/nb01_official_doc.ipynb`

**Experiments Added:**

##### **Comprehensive Tool Calling Framework**
- **LLM Model:** Llama 3.3-70B (Groq)
- **Tool Binding:** LangChain tool decorator pattern

##### 1. **Experiment 1: Multiple Mathematical Tools**
- **Objective:** Test tool selection with various mathematical operations
- **Tools Created:** 
  - `add`, `subtract`, `multiply`, `divide`, `power`
- **Test Queries:** 6 different math operations
- **Analysis:**
  - Tool selection accuracy
  - Argument extraction
  - Result computation
- **Purpose:** Validate LLM's ability to choose correct operation from multiple options

##### 2. **Experiment 2: String Manipulation Tools**
- **Objective:** Test tools with non-numeric data types
- **Tools Created:**
  - `to_uppercase`, `to_lowercase`, `reverse_string`
  - `count_words`, `count_characters`
- **Test Cases:** 5 string operation queries
- **Purpose:** Demonstrate tool versatility beyond mathematics

##### 3. **Experiment 3: Mixed Tool Types**
- **Objective:** Test cross-category tool selection
- **Tool Set:** Combined math (5 tools) + string (5 tools) = 10 tools
- **Test Queries:** Alternating between math and string operations
- **Analysis:**
  - Category identification (Math vs String)
  - Tool selection accuracy with larger tool set
- **Purpose:** Evaluate LLM's ability to disambiguate tool purpose

##### 4. **Experiment 4: Multi-Step Tool Calling**
- **Objective:** Test sequential tool execution for complex tasks
- **Test Cases:**
  - "Calculate 5 times 6, then add 10 to the result"
  - "First multiply 8 by 7, then subtract 20 from that result"
- **Analysis:**
  - Number of tool calls triggered
  - Execution order
  - Intermediate result handling
- **Purpose:** Assess chain-of-thought tool execution capabilities

##### 5. **Experiment 5: Complex Return Types**
- **Objective:** Test tools returning structured data
- **Tools Created:**
  - `analyze_text`: Returns dictionary with text statistics
  - `get_statistics`: Returns statistical measures for number lists
- **Return Structure:** Dict with multiple key-value pairs
- **Test Cases:**
  - Text analysis with 5+ metrics
  - Number statistics with mean, median, range, etc.
- **Purpose:** Demonstrate rich data structures in tool responses

##### 6. **Experiment 6: Error Handling in Tools**
- **Objective:** Test robustness with edge cases
- **Edge Cases:**
  - Division by zero
  - Very large numbers (overflow potential)
  - Negative numbers
  - Very small decimals
- **Error Handling:**
  - Graceful error messages
  - Exception catching
  - Error detection
- **Purpose:** Validate tool reliability and error recovery

**Key Learning Outcomes:**
- Understanding tool binding mechanism
- Tool selection logic and accuracy
- Multi-tool coordination
- Sequential tool execution
- Complex data structure handling
- Error handling strategies
- Difference between tool calling and tool execution

**Tool Calling Best Practices Discovered:**
- Clear tool descriptions improve selection accuracy
- Type hints are crucial for argument parsing
- Tools should handle edge cases gracefully
- Multi-step operations require careful planning
- Tool names should be descriptive and unambiguous
- Return types can be simple or complex (dict, list)
- LLMs can select from 10+ tools effectively
- Tool execution is separate from tool calling

---

#### Module 3b: Conversation Management with Tool Results

**File Modified:** `mod03_tools/nb01b_passing_tool_result_back_in_conversation.ipynb`

**Experiments Added:**

##### **Conversational Tool Calling Framework**
- **Core Concept:** Maintaining conversation state while executing tools
- **Message Types:** SystemMessage, HumanMessage, AIMessage, ToolMessage
- **LLM Model:** Llama 3.3-70B (Groq)

##### 1. **Experiment 1: Calculator Conversation**
- **Objective:** Test context retention across tool calls
- **Scenario:** Multi-turn mathematical conversation
- **Test Flow:**
  - Turn 1: Initial calculation (15 + 27)
  - Turn 2: Reference previous result ("multiply that by 3")
  - Turn 3: Another reference ("subtract 20 from previous")
  - Turn 4: Memory test ("what was the first number?")
- **Analysis:**
  - Tool result integration in conversation
  - Context preservation across turns
  - Reference resolution ("that result", "previous answer")
- **Purpose:** Validate conversation memory with tool outputs

##### 2. **Experiment 2: Weather Assistant with State**
- **Objective:** Manage location-based conversation state
- **Tools:** `get_weather`, `get_forecast`
- **Test Scenario:**
  - Query weather for multiple cities
  - Request forecast with city reference
  - Test location memory recall
- **Features:**
  - Multiple tool calls in sequence
  - Location preference tracking
  - Cross-turn city references
- **Purpose:** Demonstrate stateful assistant behavior

##### 3. **Experiment 3: Conversation Helper Function**
- **Objective:** Create reusable conversation manager
- **Helper Function:** `chat_with_tools()`
  - Parameters: user_message, history, llm_with_tools, tools_dict, verbose
  - Handles: Message appending, tool execution, response generation
  - Returns: Updated history and final response
- **Benefits:**
  - Code reusability
  - Consistent conversation handling
  - Simplified tool result integration
- **Purpose:** Provide production-ready conversation pattern

##### 4. **Experiment 4: Context Window Management**
- **Objective:** Handle conversation history limits
- **Helper Function:** `keep_recent_messages()`
  - Manages message window size
  - Preserves system message
  - Configurable history retention
- **Test Scenario:**
  - Simulate 10+ conversation turns
  - Compare full vs. trimmed history
  - Test context recall with limited history
- **Analysis:**
  - History length tracking
  - Memory vs. context window trade-off
  - Impact on conversation quality
- **Purpose:** Optimize for token limits and API costs

##### 5. **Experiment 5: Multi-Tool Conversation Flow**
- **Objective:** Complex workflows with diverse tools
- **Tool Set:** 8 tools across categories
  - Math: add, multiply, subtract
  - Business: search_database, send_email, create_report
- **Business Scenario:**
  - Database search → calculation → report creation → email
  - 4-step workflow requiring tool coordination
- **Tracking:**
  - Tool usage statistics
  - Conversation message count
  - Cross-tool data flow
- **Purpose:** Demonstrate real-world multi-tool orchestration

**Key Learning Outcomes:**
- Conversation state management patterns
- Tool result integration in chat history
- Message type usage (System, Human, AI, Tool)
- Context window optimization strategies
- Reference resolution across turns
- Multi-tool workflow coordination
- Production-ready conversation helpers
- Token management and history trimming

**Conversation Management Best Practices:**
- Always append tool results to history with ToolMessage
- Use SystemMessage to set assistant behavior
- Implement history trimming for long conversations
- Create helper functions for common patterns
- Track tool usage for debugging
- Test memory recall across conversation turns
- Handle references to previous results explicitly
- Consider context window limits in design
- Use verbose mode for development/debugging
- Maintain conversation flow with proper message sequencing

---

#### Module 3c: Web Search Tools Integration

**File Modified:** `mod03_tools/nb02_toolsDemo.ipynb`

**Experiments Added:**

##### **Web Search Tool Framework**
- **Search APIs:** Google Serper, Tavily Search
- **Integration:** LangChain tool binding
- **LLM Model:** Llama 3.3-70B (Groq)

##### 1. **Experiment 1: LLM with Search Tool**
- **Objective:** Test automatic tool calling for search
- **Test Queries:**
  - Current weather information
  - Recent event queries (cricket world cup)
  - Latest news (AI developments)
- **Analysis:**
  - Tool selection detection
  - Search query formulation
  - Result retrieval
- **Purpose:** Validate LLM's ability to recognize when search is needed

##### 2. **Experiment 2: Search + Answer Pattern**
- **Objective:** Complete workflow from query to answer
- **Workflow Steps:**
  1. User asks question
  2. LLM decides to search
  3. Execute search tool
  4. Format search results
  5. Generate final answer with citations
- **Helper Function:** `search_and_answer()`
- **Test Cases:**
  - Recent news queries (SpaceX)
  - Current information (CEO positions)
- **Purpose:** Demonstrate production-ready search integration

##### 3. **Experiment 3: With vs Without Search Comparison**
- **Objective:** Show value of search tool access
- **Comparison Points:**
  - LLM knowledge only (no search)
  - LLM with live search results
- **Test Questions:**
  - Real-time events ("What happened today?")
  - Dynamic data (stock prices)
- **Analysis:**
  - Knowledge cutoff limitations
  - Hallucination reduction with search
  - Information freshness
- **Purpose:** Quantify benefits of tool integration

##### 4. **Experiment 4: Search Parameter Optimization**
- **Objective:** Analyze impact of search parameters
- **Parameter Tested:** `max_results` (3, 5, 10)
- **Metrics Tracked:**
  - Number of results retrieved
  - Content length per result
  - Total content size
  - Token implications
- **Analysis:**
  - Result quality vs. quantity
  - Token cost trade-offs
  - Optimal parameter selection
- **Purpose:** Optimize search tool configuration

**Key Learning Outcomes:**
- Web search tool integration patterns
- Automatic vs. manual tool invocation
- Search result formatting and citation
- Comparison of knowledge vs. search
- Parameter optimization strategies
- Token management with search results
- Production workflow design

**Web Search Tool Best Practices:**
- Use search for time-sensitive queries
- Limit max_results to control costs (3-5 optimal)
- Format results before passing to LLM
- Include source URLs for citations
- Compare with/without search for evaluation
- Handle "no search needed" scenarios gracefully
- Monitor token usage with search results
- Test with various query types (news, facts, events)

---

#### Module 3d: ReAct Agents - Reasoning and Acting

**File Modified:** `mod03_tools/nb03_ReActAgent.ipynb`

**Experiments Added:**

##### **ReAct Agent Framework**
- **Core Concept:** ReAct = Reasoning + Acting
- **Framework:** LangGraph `create_react_agent`
- **LLM Model:** Llama 3.3-70B (Groq)
- **Pattern:** Agents that show reasoning traces before taking actions

##### 1. **Experiment 1: Math Agent with Reasoning**
- **Objective:** Demonstrate step-by-step reasoning for calculations
- **Tools Created:**
  - `add`: Add two numbers
  - `multiply`: Multiply two numbers
  - `divide`: Divide numbers with error handling
- **Test Case:** "(15 + 25) * 3, then divide by 4"
- **Features:**
  - Multi-step calculation breakdown
  - Visible reasoning traces
  - Sequential tool calling
  - Intermediate result tracking
- **Purpose:** Show how ReAct agents think through problems

##### 2. **Experiment 2: Tool Selection with Reasoning**
- **Objective:** Test agent's ability to choose appropriate tools
- **Tool Set:** Mixed emotional + mathematical tools
  - Emotional: `laugh`, `happy`, `sad`
  - Math: `add`, `multiply`
- **Test Scenarios:**
  - Positive emotion + math ("Won lottery! Calculate 5000 * 2")
  - Negative emotion + math ("Failed exam. What's 40 + 60?")
  - Combined request ("Tell joke then add 100 + 200")
- **Analysis:**
  - Context-based tool selection
  - Reasoning about user intent
  - Multi-tool coordination
- **Purpose:** Validate intelligent tool selection based on context

##### 3. **Experiment 3: Multi-Step Reasoning Chain**
- **Objective:** Complex queries requiring multiple sequential tools
- **Tools Created:**
  - `add`, `multiply`, `divide` (arithmetic)
  - `square`: Calculate x²
  - `is_even`: Check number parity
- **Test Query:** 4-step calculation
  1. Add 10 + 15
  2. Square the result
  3. Divide by 5
  4. Check if even
- **Features:**
  - Detailed reasoning trace display
  - Step numbering
  - Tool call visualization
  - Result tracking at each step
- **Purpose:** Demonstrate complex multi-step reasoning capabilities

##### 4. **Experiment 4: Comparing ReAct vs Direct Tool Calling**
- **Objective:** Highlight differences between agent patterns
- **Comparison:**
  - **ReAct Agent:** Shows reasoning, chains tools sequentially
  - **Direct Binding:** Parallel tool calls, no reasoning trace
- **Test Case:** "(12 + 8) * 3" with both approaches
- **Analysis:**
  - Step count comparison
  - Reasoning visibility
  - Tool chaining ability
  - Execution patterns
- **Key Differences:**
  - ReAct: Step-by-step with intermediate reasoning
  - Direct: Parallel calls without trace
  - ReAct: Can chain tool outputs
  - Direct: Limited to single-step calls
- **Purpose:** Understand when to use each pattern

**Key Learning Outcomes:**
- Understanding ReAct pattern (Reasoning + Acting)
- Difference between agents and tool binding
- Reasoning trace interpretation
- Multi-step problem decomposition
- Context-aware tool selection
- Agent vs. direct calling trade-offs
- Tool chaining strategies
- Production agent patterns

**ReAct Agent Best Practices:**
- Use ReAct for multi-step problems requiring reasoning
- Display reasoning traces for transparency
- Choose appropriate tools for context
- Handle tool chaining explicitly
- Test with simple problems first
- Compare with direct calling to validate need
- Monitor reasoning quality in traces
- Use for scenarios requiring "thinking"

**When to Use ReAct Agents:**
- Multi-step calculations or workflows
- Need for transparent reasoning
- Complex decision-making with tools
- Sequential tool dependencies
- Debugging tool selection logic
- Educational/explanatory scenarios

**When to Use Direct Tool Binding:**
- Simple single-tool scenarios
- Parallel tool execution needed
- Low latency requirements
- Straightforward tool selection
- No reasoning display needed

---

#### Module 4: Model Context Protocol (MCP) - Multi-Server Integration

##### Overview
Model Context Protocol (MCP) enables AI assistants to securely access data and tools through standardized server connections. This module explores single and multi-server MCP implementations.

**MCP Servers Used:**
- **Math Server:** Custom Python MCP server (`math_server.py`)
- **Fetch Server:** Official MCP fetch server (`mcp_server_fetch`)
- **Sequential Thinking Server:** Official reasoning server (`@modelcontextprotocol/server-sequential-thinking`)

**File Modified:** `mod04_MCP/client_01_math.ipynb`

**Experiments Added:**

##### 1. **Experiment 1: Testing Different Math Operations**
- **Objective:** Validate math server capabilities
- **Test Operations:**
  - Division (144 ÷ 12)
  - Square root (√225)
  - Power (7³)
  - Absolute value (|-42|)
- **Features:**
  - MCP connection establishment
  - Tool loading from server
  - ReAct agent invocation
  - Error handling (errlog=None for Jupyter)
- **Purpose:** Demonstrate basic MCP server interaction

##### 2. **Experiment 2: Multi-Step Calculations**
- **Objective:** Test agent's problem decomposition
- **Test Scenario:** 4-step calculation
  1. √64
  2. Add 12
  3. Multiply by 5
  4. √(result)
- **Analysis:**
  - Reasoning trace display
  - Tool call sequence
  - Intermediate results
  - Step-by-step breakdown
- **Purpose:** Validate complex MCP-based workflows

##### 3. **Experiment 3: Conversational Math Context**
- **Objective:** Test context retention with MCP servers
- **Conversation Flow:**
  1. Initial: "Calculate 25 × 4"
  2. Follow-up: "Add 50 to that result"
  3. Memory test: "What was the original number?"
- **Tracking:**
  - Message count
  - Context preservation
  - Reference resolution
- **Purpose:** Demonstrate stateful MCP interactions

**Key Learning Outcomes:**
- MCP server connection patterns
- Async/await with MCP clients
- StdioServerParameters configuration
- LangChain MCP adapter usage
- Tool loading from MCP sessions
- Error handling in Jupyter environments

---

**File Modified:** `mod04_MCP/client_02_math_and_fetch.ipynb`

**Experiments Added:**

##### 1. **Experiment 1: Tool Selection - Math vs Fetch**
- **Objective:** Test agent's cross-server tool selection
- **Test Cases:**
  - "Calculate 15 squared" → Math server
  - "Fetch https://example.com" → Fetch server
  - "What is 100 ÷ 4?" → Math server
  - "Get webpage https://python.org" → Fetch server
- **Analysis:**
  - Expected vs actual tool selection
  - Tool name tracking
  - Selection accuracy
- **Purpose:** Validate intelligent server routing

##### 2. **Experiment 2: Combined Operations**
- **Objective:** Multi-server workflow orchestration
- **Test Scenario:**
  1. Fetch webpage content
  2. Count word occurrences
  3. Perform mathematical operation
- **Tracking:**
  - Tool sequence (Fetch → Math)
  - Step numbering
  - Cross-server data flow
- **Purpose:** Demonstrate integrated multi-server operations

##### 3. **Experiment 3: Server Performance Comparison**
- **Objective:** Benchmark different server types
- **Metrics:**
  - Response time (seconds)
  - Response length (characters)
  - Throughput (chars/sec)
- **Comparison:**
  - Math server performance
  - Fetch server performance
- **Purpose:** Understand performance characteristics

**Key Learning Outcomes:**
- Multi-server MCP setup
- Async context managers for multiple clients
- Tool aggregation from different servers
- Cross-server coordination
- Performance benchmarking patterns

---

**File Modified:** `mod04_MCP/client_03_math_and_fetch_seq_thinking.ipynb`

**Experiments Added:**

##### 1. **Experiment 1: Complex Multi-Step Reasoning**
- **Objective:** Three-server integration with reasoning
- **Test Workflow:**
  1. Fetch webpage content
  2. Extract numerical data
  3. Calculate sum
  4. Sequential thinking for explanation
- **Features:**
  - Reasoning trace visualization
  - Tool coordination across 3 servers
  - Thought process display
- **Purpose:** Demonstrate advanced multi-server reasoning

##### 2. **Experiment 2: Three-Server Coordination**
- **Objective:** Comprehensive server orchestration
- **Test Scenario:**
  1. Math: 25²
  2. Fetch: Check URL accessibility
  3. Sequential: Analyze differences
  4. Math: 100 ÷ 4
- **Analytics:**
  - Server usage statistics
  - Call distribution tracking
  - Message flow analysis
- **Purpose:** Validate complex multi-server workflows

**Key Learning Outcomes:**
- Three-server MCP architecture
- Sequential thinking integration
- NPX-based MCP server setup
- Reasoning transparency
- Advanced tool coordination
- Performance across multiple servers

**MCP Best Practices:**
- Use `errlog=None` in Jupyter notebooks
- Properly manage async context managers
- Aggregate tools from multiple servers
- Track tool usage for debugging
- Handle server initialization sequentially
- Use appropriate server parameters
- Test single-server before multi-server
- Monitor performance across servers

**MCP Architecture Patterns:**
- **Single Server:** Simple, focused functionality
- **Dual Server:** Complementary capabilities (Math + Fetch)
- **Triple+ Server:** Complex reasoning with multiple tools
- **Tool Aggregation:** Combine tools from all servers
- **Agent Creation:** Single agent with multi-server tools

**When to Use MCP:**
- Need standardized tool interfaces
- Multiple tool sources required
- Server-side computation preferred
- Security/isolation important
- Reusable tool servers
- Cross-language tool integration
- Production-grade tool deployment

---

## Summary of All Enhancements

**Total Notebooks Enhanced:** 11
- Module 1 (Langchain Basics): 3 notebooks
- Module 2 (Semantic Search & RAG): 1 notebook
- Module 3 (Tools & Agents): 4 notebooks
- Module 4 (MCP): 3 notebooks

**Total Experiments Added:** 50+
- Basic chatbot & model testing: 12 experiments
- Prompt engineering: 9 experiments
- RAG optimization: 6 experiments
- Tool calling: 11 experiments
- Web search: 4 experiments
- ReAct agents: 4 experiments
- MCP integration: 8 experiments

**Documentation Maintained:**
- Comprehensive README with all experiments
- Clear learning outcomes for each module
- Best practices and guidelines
- When to use different patterns
- Performance considerations
- Production-ready code patterns

**Evaluation Ready:**
- All notebooks have clear experiment structure
- Each experiment has defined objectives
- Results are trackable and measurable
- Code is well-commented and documented
- README provides complete overview for assessment

---