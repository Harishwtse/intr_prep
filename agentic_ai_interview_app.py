import json
import streamlit as st
import streamlit.components.v1 as components

# Agentic AI interview practice app
QUESTIONS = [{'question': 'What is Agentic AI, and how is it different from traditional Generative AI?',
  'answer': 'Generative AI mainly responds to a prompt by generating content. Agentic AI uses an '
            'LLM to pursue a goal through a cycle of planning, choosing actions, using tools, '
            'observing results, and deciding what to do next. An agent can maintain state and '
            'complete multi-step tasks. It should still operate within defined permissions, '
            'budgets, and human-approval rules.'},
 {'question': 'What are the core components of an AI agent?',
  'answer': 'Common components are: (1) a model for reasoning and decisions, (2) instructions or a '
            'goal, (3) tools for external actions, (4) state or memory, (5) a control loop or '
            'workflow, and (6) guardrails and evaluation. Not every agent needs every component; '
            'the design depends on the task.'},
 {'question': 'Explain the ReAct pattern.',
  'answer': 'ReAct means Reasoning and Acting. The model reasons about the next step, selects an '
            'action or tool, receives the observation, and uses that result to decide the next '
            'step. This loop continues until the task is complete or a stopping condition is met. '
            'In production, tool calls and stopping conditions should be validated.'},
 {'question': 'What is the difference between an AI agent and an AI workflow?',
  'answer': 'A workflow follows a mostly predefined sequence of steps. An agent dynamically '
            'chooses actions based on the current state and observations. Workflows are usually '
            'more predictable and easier to test; agents are useful when the next step depends on '
            'changing information. Many production systems combine both.'},
 {'question': 'What is LangGraph, and why would you use it?',
  'answer': 'LangGraph is a framework for building stateful, multi-step LLM applications as '
            'graphs. Nodes perform work, edges determine transitions, and shared state carries '
            'information between steps. It supports conditional routing, loops, persistence, '
            'human-in-the-loop pauses, and controlled execution—useful for complex agent '
            'workflows.'},
 {'question': 'What are nodes, edges, and state in LangGraph?',
  'answer': 'A node is a function that performs a task, such as retrieving documents or calling an '
            'LLM. An edge connects nodes and determines the next step; conditional edges choose a '
            'route based on state. State is the shared data structure passed through the graph, '
            'such as the user request, tool results, messages, and validation status.'},
 {'question': 'What is the difference between a conditional edge and a normal edge?',
  'answer': 'A normal edge routes execution to a predetermined next node. A conditional edge uses '
            'a routing function to choose the next node based on the current state. For example, '
            'after validation, the graph may continue to the response node if valid, or route to a '
            'retry node if errors are found.'},
 {'question': 'How do you prevent an agent from running forever?',
  'answer': 'Set a maximum number of steps or tool calls, define clear completion conditions, use '
            'timeouts, enforce token and cost budgets, detect repeated actions, and provide a safe '
            'failure path. Log why execution stopped. A maximum-iteration limit is an important '
            'safeguard, but it should be combined with task-specific stopping logic.'},
 {'question': 'What is tool calling in an LLM application?',
  'answer': 'Tool calling lets a model request a structured action, such as searching a database '
            'or calling an API. The application validates the requested tool and its arguments, '
            'executes it, and returns the result to the model. The model generally requests the '
            'action; the application is responsible for actually executing and authorizing it.'},
 {'question': 'How do you make tool calling reliable and safe?',
  'answer': 'Use strict schemas and validate arguments, allowlist tools, check user permissions, '
            'apply timeouts and retries for transient errors, make write operations idempotent '
            'where possible, and log inputs and outcomes. Require human approval for high-impact '
            'actions. Never treat model-generated arguments as trusted.'},
 {'question': 'What is the Model Context Protocol (MCP)?',
  'answer': 'MCP is an open protocol that standardizes how AI applications connect to external '
            'tools and context providers. It defines ways for a client to discover and use '
            'capabilities exposed by an MCP server. It is not a replacement for every API or '
            'transport; it provides a common integration interface.'},
 {'question': 'What is the difference between short-term memory and long-term memory in agents?',
  'answer': 'Short-term memory is information needed during the current conversation or task, '
            'often held in graph state or message history. Long-term memory persists useful '
            'information across sessions, often in a database or vector store. Long-term memory '
            'needs retention, access-control, privacy, update, and deletion policies.'},
 {'question': 'What is an Agentic RAG system?',
  'answer': 'Agentic RAG combines retrieval-augmented generation with agent-style decisions. The '
            'system may decide whether retrieval is needed, choose a data source, rewrite a query, '
            'retrieve and rerank evidence, check whether the evidence is sufficient, and then '
            'answer with citations. The extra decision loop should improve quality enough to '
            'justify its latency and cost.'},
 {'question': 'How is Agentic RAG different from a basic RAG pipeline?',
  'answer': 'A basic RAG pipeline commonly follows a fixed sequence: retrieve relevant chunks and '
            'pass them to the model to answer. Agentic RAG can make conditional decisions, such as '
            'selecting a retriever, reformulating a query, retrying retrieval, or requesting '
            'another source. It is more flexible but also harder to evaluate and control.'},
 {'question': 'Explain the main stages of a RAG pipeline.',
  'answer': 'A typical pipeline includes document ingestion, text extraction, chunking, embedding '
            'generation, vector indexing, query embedding, retrieval, optional reranking, prompt '
            'construction, answer generation, and citation or grounding checks. Production systems '
            'also need access control, monitoring, and data refresh.'},
 {'question': 'What is the purpose of chunking in RAG?',
  'answer': 'Chunking splits large documents into smaller passages that can be indexed and '
            'retrieved. Good chunking balances enough context with precise retrieval. Chunk size '
            'and overlap depend on document structure, content, embedding model, and task; they '
            'should be selected through evaluation rather than guessed.'},
 {'question': 'What is the difference between semantic search and keyword search?',
  'answer': 'Keyword search matches terms and is effective for exact names, IDs, and phrases. '
            'Semantic search uses embeddings to find passages with similar meaning, even when '
            'wording differs. Hybrid retrieval combines both and can improve coverage, especially '
            'for enterprise search.'},
 {'question': 'Why do we use reranking in RAG?',
  'answer': 'Initial retrieval quickly finds candidate passages. A reranker then scores those '
            'candidates against the query using a more focused relevance model and reorders them. '
            'This can improve the quality of context sent to the LLM, at the cost of extra latency '
            'and compute.'},
 {'question': 'How do you reduce hallucinations in an agentic application?',
  'answer': 'Ground answers in trusted retrieved evidence, instruct the model to say when evidence '
            'is insufficient, validate structured outputs, verify tool results, require citations '
            'where appropriate, and add deterministic checks. Measure hallucination and '
            'groundedness on representative test cases. No single prompt can eliminate '
            'hallucinations completely.'},
 {'question': 'What is multi-agent architecture?',
  'answer': 'A multi-agent system divides a task among multiple agents with defined roles, such as '
            'planner, researcher, executor, and reviewer. Agents communicate through a coordinator '
            'or shared state. Use it when separation of responsibility or parallel work provides '
            'measurable value; otherwise a single agent or deterministic workflow may be simpler '
            'and more reliable.'},
 {'question': 'What are the common patterns for coordinating multiple agents?',
  'answer': 'Common patterns include supervisor-worker, sequential handoff, parallel specialists '
            'with result aggregation, and hierarchical teams. Choose based on dependencies, '
            "latency, failure isolation, and observability. Define each agent's responsibility, "
            'input/output contract, and allowed tools.'},
 {'question': 'When would you choose a single agent instead of multiple agents?',
  'answer': 'Choose a single agent when the task is narrow, the tool set is small, or a '
            'deterministic graph can handle the steps. Multiple agents add coordination overhead, '
            'more model calls, more failure points, and higher cost. Add agents only when '
            'specialization, parallelism, or independent review improves measured outcomes.'},
 {'question': 'How do you handle failures in a multi-agent system?',
  'answer': 'Use explicit contracts, timeouts, bounded retries, fallback routes, and structured '
            "error states. Validate every agent's output before passing it onward. Make tasks "
            'resumable where possible, prevent duplicate side effects, and trace which agent '
            'failed and why. Escalate to a human when safe recovery is not possible.'},
 {'question': 'What is human-in-the-loop in an agentic system?',
  'answer': 'Human-in-the-loop introduces a human review or approval step before selected actions '
            'or decisions. It is especially important for hiring, finance, healthcare, access '
            'changes, and external communications. The system should show the evidence, proposed '
            'action, and reason for approval, then record the review outcome.'},
 {'question': 'How would you design an AI resume screening application using agents?',
  'answer': 'I would build a controlled workflow: validate the uploaded file, extract resume text, '
            'parse the job description, identify job-related criteria, retrieve or map evidence '
            'from the resume, generate a structured assessment, validate it, and send it for '
            'recruiter review. I would avoid protected attributes, provide evidence for each '
            'finding, audit the process, and make clear that a match score is not a hiring '
            'probability or an automated hiring decision.'},
 {'question': "How would you validate an LLM's structured output?",
  'answer': 'Define a schema with Pydantic or JSON Schema, parse the response, and validate types, '
            'required fields, ranges, and business rules. If validation fails, capture the errors '
            'and allow a bounded repair or retry. If it still fails, return a safe error for '
            'review rather than silently accepting malformed data.'},
 {'question': 'What is Pydantic, and why is it useful in LLM applications?',
  'answer': 'Pydantic is a Python library for defining data models and validating data using type '
            'annotations. It helps enforce predictable structures for LLM outputs, API requests, '
            'and workflow state. It does not prove that the content is factually correct, so '
            'semantic and business-rule checks are still needed.'},
 {'question': 'How would you evaluate an agent?',
  'answer': 'Evaluate task success, answer correctness, evidence quality, tool-selection accuracy, '
            'argument validity, policy compliance, latency, token usage, and cost. Build a '
            'representative test set with expected outcomes, include adversarial and failure '
            'cases, and combine automated metrics with human review. Evaluate the full workflow, '
            'not only the LLM response.'},
 {'question': 'What is observability in an agentic AI system?',
  'answer': 'Observability means being able to understand what happened during execution. Capture '
            'trace IDs, model and prompt versions, node transitions, tool calls, latency, token '
            'usage, retries, errors, and final outcomes. Redact sensitive data and apply access '
            'controls. Traces should help diagnose failures without exposing secrets.'},
 {'question': 'How do you optimize LLM cost and latency?',
  'answer': 'Use the smallest model that meets quality requirements, reduce unnecessary context, '
            'limit agent loops, cache repeatable results, batch suitable operations, and use '
            'retrieval or deterministic code instead of LLM calls where appropriate. Stream '
            'responses when useful and measure cost and latency per workflow. Confirm quality does '
            'not regress.'},
 {'question': 'What security risks are specific to tool-using agents?',
  'answer': 'Risks include prompt injection, excessive permissions, data exfiltration, unsafe tool '
            'arguments, secret leakage, and unintended side effects. Defend with least privilege, '
            'tool allowlists, input and output validation, sandboxing, secret management, approval '
            'gates, and audit logs. Treat retrieved documents and tool outputs as untrusted data.'},
 {'question': 'What is prompt injection, and how would you mitigate it?',
  'answer': 'Prompt injection is an attempt to manipulate a model through untrusted input, such as '
            'a user prompt or retrieved document, to ignore instructions or misuse tools. Separate '
            'trusted instructions from untrusted content, restrict tool permissions, validate '
            'actions outside the model, screen risky inputs, and require approval for sensitive '
            'operations. Prompt wording alone is not a complete defense.'},
 {'question': 'How would you make an agent application production-ready?',
  'answer': 'I would add authentication and authorization, secrets management, input validation, '
            'bounded retries and timeouts, persistence where needed, monitoring and tracing, '
            'evaluation tests, rate limits, cost controls, deployment automation, and incident '
            'runbooks. I would also test load, failure recovery, privacy, and rollback before '
            'release.'},
 {'question': 'Describe a practical approach to debugging an agent that gives inconsistent '
              'answers.',
  'answer': 'First reproduce the issue with a fixed test case. Inspect the trace: prompt and model '
            'version, retrieved documents, state transitions, tool arguments and results, and '
            'validation outcomes. Identify whether the cause is retrieval, model variability, '
            'state handling, or tool failure. Add a regression test and change one component at a '
            'time.'},
 {'question': 'How would you explain an agentic AI project to a non-technical customer?',
  'answer': "Start with the customer's problem and current process. Explain what the application "
            'automates, what information it uses, where a person remains in control, and what '
            'measurable improvement is expected. Avoid starting with framework names. Demonstrate '
            'a real workflow and clearly state limitations and failure handling.'},
 {'question': 'A customer says the agent is too slow. What would you investigate first?',
  'answer': 'Measure end-to-end latency and break it down by each graph node, model call, '
            'retrieval operation, and external tool. Check repeated calls, oversized prompts, slow '
            'dependencies, and unnecessary sequential work. Optimize the largest measured '
            'bottleneck, then rerun quality and load tests to ensure the change is safe.'},
 {'question': 'How would you decide whether a task needs an LLM or ordinary Python code?',
  'answer': 'Use ordinary code for deterministic rules, calculations, validation, access checks, '
            'and predictable transformations. Use an LLM when language understanding, flexible '
            'interpretation, or generation is required. A robust system often combines both: the '
            'LLM interprets or proposes, while code validates and executes.'},
 {'question': 'What is idempotency, and why does it matter for agents?',
  'answer': 'An operation is idempotent when repeating it has the same intended effect as doing it '
            'once. Agents may retry after timeouts or uncertain tool results, so non-idempotent '
            'actions can create duplicate payments, tickets, or messages. Use idempotency keys, '
            'deduplication, and confirmation checks for side-effecting operations.'},
 {'question': 'How would you design fallback behavior when an external tool is unavailable?',
  'answer': 'Set a timeout, classify the error, and retry only transient failures with a bounded '
            'backoff. If retries fail, use an approved fallback source or return a clear partial '
            'result. Do not fabricate tool data. Record the failure and offer a human escalation '
            'path when the task is important.'},
 {'question': "What is the difference between an LLM's context window and an agent's memory?",
  'answer': 'The context window is the amount of text or tokens the model can consider in one '
            'request. Agent memory is the application-managed information retained or retrieved '
            'across steps or sessions. Memory may be stored outside the model context and selected '
            'for inclusion when needed; it is not unlimited model knowledge.'},
 {'question': 'How would you measure whether adding a second agent actually improves a system?',
  'answer': 'Compare the single-agent baseline with the multi-agent version on the same test set. '
            'Measure task success, factual quality, policy violations, latency, cost, and failure '
            'rate. Keep the second agent only if the quality or operational benefit justifies the '
            'extra complexity and expense.'},
 {'question': 'What would you do if an agent proposes an action outside its permissions?',
  'answer': "Reject the action in the application layer, regardless of the model's explanation. "
            'Return a safe permission error, log the attempted action, and do not expose '
            'additional data. Permissions must be enforced by trusted code and the underlying '
            'service, not by relying on the model to follow instructions.'},
 {'question': 'Explain the difference between retrying a failed step and replanning.',
  'answer': 'Retrying repeats an operation, usually because of a transient failure such as a '
            'network timeout. Replanning changes the strategy because the current approach is '
            'unsuitable or its result shows the goal cannot be reached that way. Retries should be '
            'bounded; replanning should use the new observation and remain within policy.'},
 {'question': "How do you keep an agent's answers grounded in retrieved documents?",
  'answer': 'Pass relevant retrieved passages with source identifiers, instruct the model to base '
            'claims on those passages, and require citations for factual statements. Check that '
            'cited sources exist and support the claims. If retrieval is weak or conflicting, ask '
            'for clarification or state that the evidence is insufficient.'},
 {'question': 'What are the key design principles for a reliable agentic system?',
  'answer': 'Use the simplest architecture that meets the need, keep responsibilities explicit, '
            'validate inputs and outputs, constrain tools and permissions, bound execution, '
            'preserve useful state, make failures observable, evaluate continuously, and keep '
            'humans involved in high-impact decisions.'}]

st.set_page_config(page_title="Agentic AI Interview Practice", page_icon="🎙️", layout="centered")

st.title("🎙️ Agentic AI Interview Practice")
st.caption("One question at a time • Listen • Think • Reveal • Practise")

with st.sidebar:
    st.header("Practice settings")
    voice_rate = st.slider("Speaking speed", min_value=0.7, max_value=1.3, value=1.0, step=0.1)
    st.caption("Voice uses your browser's built-in text-to-speech.")
    st.divider()
    st.write(f"**Total questions:** {len(QUESTIONS)}")
    st.write("**Keyboard:** Tab to select a control, Enter or Space to activate it.")

if "started" not in st.session_state:
    st.session_state.started = False
if "index" not in st.session_state:
    st.session_state.index = 0
if "revealed" not in st.session_state:
    st.session_state.revealed = False
if "speech_event" not in st.session_state:
    st.session_state.speech_event = 0
if "speech_text" not in st.session_state:
    st.session_state.speech_text = ""

def queue_speech(text):
    st.session_state.speech_text = text
    st.session_state.speech_event += 1

def speak_in_browser(text, event, rate):
    # A fresh component instance is rendered for each requested speech event.
    safe_text = json.dumps(text)
    html = f"""
    <div style="font:14px Arial;color:#666;padding:2px 0">
      <span id="voice-status">🔊 Preparing voice playback…</span>
    </div>
    <script>
    const textToSpeak = {safe_text};
    const eventId = {event};
    const rate = {rate};
    const status = document.getElementById("voice-status");
    if ("speechSynthesis" in window) {{
      window.speechSynthesis.cancel();
      const utterance = new SpeechSynthesisUtterance(textToSpeak);
      utterance.rate = rate;
      utterance.lang = "en-US";
      utterance.onstart = () => status.textContent = "🔊 Speaking…";
      utterance.onend = () => status.textContent = "✓ Finished speaking";
      utterance.onerror = (e) => status.textContent = "Voice playback unavailable: " + e.error;
      window.speechSynthesis.speak(utterance);
    }} else {{
      status.textContent = "This browser does not support speech synthesis.";
    }}
    </script>
    """
    components.html(html, height=32)

if not st.session_state.started:
    st.info("Press Start Practice to begin. The first question will be read aloud.")
    if st.button("▶ Start Practice", type="primary", use_container_width=True):
        st.session_state.started = True
        st.session_state.index = 0
        st.session_state.revealed = False
        queue_speech("Question 1. " + QUESTIONS[0]["question"])
        st.rerun()
    st.markdown("""
    **How to practise**
    1. Listen to the question.
    2. Think about your answer and say it aloud.
    3. Select **Reveal Answer** to hear a suggested answer.
    4. Use **Previous** or **Next** to navigate.
    """)
    st.stop()

idx = st.session_state.index
item = QUESTIONS[idx]
total = len(QUESTIONS)

# Speak only when a new event has been queued by an action.
if st.session_state.speech_text:
    speak_in_browser(
        st.session_state.speech_text,
        st.session_state.speech_event,
        voice_rate
    )
    st.session_state.speech_text = ""

st.progress((idx + 1) / total, text=f"Question {idx + 1} of {total}")

st.subheader("Interview question")
st.markdown(
    f'<div style="font-size:1.35rem;font-weight:600;line-height:1.5;'
    f'padding:18px;border:1px solid rgba(128,128,128,.35);'
    f'border-radius:12px;">{item["question"]}</div>',
    unsafe_allow_html=True
)

if st.session_state.revealed:
    st.subheader("Suggested interview answer")
    st.markdown(
        f'<div style="font-size:1.05rem;line-height:1.65;'
        f'padding:18px;border-left:4px solid #16a34a;'
        f'background:rgba(128,128,128,.08);border-radius:8px;">'
        f'{item["answer"]}</div>',
        unsafe_allow_html=True
    )
else:
    st.info("Answer is hidden. Think about your response before revealing it.")

st.divider()

# Main actions
left, middle, right = st.columns(3)
with left:
    if st.button("⬅ Previous", disabled=(idx == 0), use_container_width=True):
        st.session_state.index -= 1
        st.session_state.revealed = False
        new_item = QUESTIONS[st.session_state.index]
        queue_speech(f"Question {st.session_state.index + 1}. " + new_item["question"])
        st.rerun()

with middle:
    if not st.session_state.revealed:
        if st.button("👁 Reveal Answer", type="primary", use_container_width=True):
            st.session_state.revealed = True
            queue_speech("Suggested answer. " + item["answer"])
            st.rerun()
    else:
        if st.button("🙈 Hide Answer", use_container_width=True):
            st.session_state.revealed = False
            st.rerun()

with right:
    if st.button("Next ➡", disabled=(idx == total - 1), use_container_width=True):
        st.session_state.index += 1
        st.session_state.revealed = False
        new_item = QUESTIONS[st.session_state.index]
        queue_speech(f"Question {st.session_state.index + 1}. " + new_item["question"])
        st.rerun()

# Audio replay actions
replay_left, replay_right = st.columns(2)
with replay_left:
    if st.button("🔁 Read Question Again", use_container_width=True):
        queue_speech(f"Question {idx + 1}. " + item["question"])
        st.rerun()
with replay_right:
    if st.button(
        "🔊 Read Answer Again",
        disabled=not st.session_state.revealed,
        use_container_width=True
    ):
        queue_speech("Suggested answer. " + item["answer"])
        st.rerun()

st.caption("Tip: You can use Tab to move between buttons and Enter or Space to activate the focused button.")
st.caption("The final question has no Next button. Use Previous to review earlier questions.")
