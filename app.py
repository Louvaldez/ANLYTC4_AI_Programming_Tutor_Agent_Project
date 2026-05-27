import re
import streamlit as st

st.set_page_config(page_title="AI Programming Tutor Agent", page_icon="🤖", layout="centered")

ERROR_PATTERNS = {
    "SyntaxError": "A syntax error means the code structure is invalid. Check missing colons, parentheses, quotes, or commas.",
    "NameError": "A name error means a variable, function, or object is being used before it is defined or spelled correctly.",
    "IndentationError": "An indentation error means Python blocks are not aligned correctly. Check spaces and tabs after colons.",
    "TypeError": "A type error means an operation is being used on the wrong data type, such as adding text to a number.",
    "IndexError": "An index error means the code is trying to access a list position that does not exist.",
    "KeyError": "A key error means the code is trying to access a dictionary key that is missing.",
    "NullPointerException": "A Java null pointer error usually means an object is being used before it has an actual value.",
    "ReferenceError": "A JavaScript reference error means a variable or function is not defined in the current scope."
}

CONCEPT_KEYWORDS = {
    "loop": "A loop repeats a block of code while a condition is true or for every item in a sequence.",
    "function": "A function is a reusable block of code that performs a specific task.",
    "array": "An array or list stores multiple values in one variable so they can be accessed by position.",
    "class": "A class is a blueprint for creating objects in object-oriented programming.",
    "object": "An object is an instance of a class that can store data and perform actions.",
    "variable": "A variable stores data that can be used and changed while the program runs.",
    "condition": "A condition lets the program choose what action to take using if, else if, or else statements."
}


def classify_input(text: str) -> str:
    for err in ERROR_PATTERNS:
        if err.lower() in text.lower():
            return "error_message"
    if any(word in text.lower() for word in CONCEPT_KEYWORDS):
        return "concept_question"
    if any(symbol in text for symbol in ["=", "def ", "class ", "for ", "while ", "if ", "public static", "function "]):
        return "code_review"
    return "general_help"


def detect_language(text: str) -> str:
    if "public static" in text or "System.out" in text or "NullPointerException" in text:
        return "Java"
    if "console.log" in text or "function " in text or "ReferenceError" in text:
        return "JavaScript"
    if "def " in text or "print(" in text or "IndentationError" in text or "SyntaxError" in text:
        return "Python"
    return "Unknown or mixed language"


def tool_check_common_issues(text: str):
    """A small custom Python tool that checks common beginner programming issues."""
    findings = []
    lines = text.splitlines()

    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        if re.match(r"^(if|for|while|def|class)\b.*[^:]$", stripped) and detect_language(text) == "Python":
            findings.append(f"Line {i}: Possible missing colon ':' at the end of the statement.")
        if stripped.count('(') != stripped.count(')'):
            findings.append(f"Line {i}: Possible unmatched parentheses.")
        if stripped.count('"') % 2 != 0 or stripped.count("'") % 2 != 0:
            findings.append(f"Line {i}: Possible unmatched quotation mark.")
        if "==" not in stripped and re.search(r"\bif\b.*=[^=]", stripped):
            findings.append(f"Line {i}: Possible use of assignment '=' instead of comparison '=='.")

    if not findings:
        findings.append("No obvious beginner-level syntax pattern was detected by the checker tool.")
    return findings


def generate_agent_response(user_input: str) -> str:
    input_type = classify_input(user_input)
    language = detect_language(user_input)
    tool_findings = tool_check_common_issues(user_input)

    response = []
    response.append(f"### Agent Decision\n- Input type detected: **{input_type.replace('_', ' ').title()}**\n- Programming language detected: **{language}**")

    if input_type == "error_message":
        matched = [err for err in ERROR_PATTERNS if err.lower() in user_input.lower()]
        response.append("### Error Explanation")
        for err in matched:
            response.append(f"**{err}:** {ERROR_PATTERNS[err]}")
        response.append("### Suggested Next Steps\n1. Find the line number shown in the error message.\n2. Check the code near that line and the line before it.\n3. Apply the checker findings below.\n4. Run the program again and test the expected output.")
    elif input_type == "concept_question":
        response.append("### Concept Explanation")
        for key, explanation in CONCEPT_KEYWORDS.items():
            if key in user_input.lower():
                response.append(f"**{key.title()}:** {explanation}")
        response.append("### Learning Tip\nTry writing a small example and changing one part of the code to see how the output changes.")
    elif input_type == "code_review":
        response.append("### Code Review Result\nThe agent treated your input as code and checked it using decision rules and the custom checker tool.")
        response.append("### Suggested Debugging Approach\n1. Read the code from top to bottom.\n2. Check variables before they are used.\n3. Check syntax symbols like colons, brackets, and quotes.\n4. Test the code using a small input first.")
    else:
        response.append("### General Programming Help\nPlease provide a code snippet, error message, or concept question. The agent can explain errors, review beginner code, and give learning tips.")

    response.append("### Tool Findings")
    for finding in tool_findings:
        response.append(f"- {finding}")

    response.append("### Responsible AI Note\nThis agent is a learning assistant. Always test the suggested fix and ask your instructor or check official documentation for critical assignments.")
    return "\n".join(response)


if "history" not in st.session_state:
    st.session_state.history = []

st.title("AI Programming Tutor Agent")
st.caption("A simple agentic AI prototype that helps students debug code and understand programming concepts.")

with st.expander("How the agent works"):
    st.write("User Input → Classification → Language Detection → Checker Tool → Decision Logic → Explanation and Suggestions")
    st.write("Agentic capabilities: goal-oriented debugging, decision-making rules, tool usage, and short-term memory through chat history.")

user_input = st.text_area("Paste your code, error message, or programming question:", height=180)

if st.button("Ask Agent"):
    if user_input.strip():
        answer = generate_agent_response(user_input)
        st.session_state.history.append((user_input, answer))
    else:
        st.warning("Please enter a code snippet, error message, or question.")

for idx, (question, answer) in enumerate(reversed(st.session_state.history), start=1):
    st.markdown(f"---\n#### Interaction {len(st.session_state.history) - idx + 1}")
    st.markdown("**User input:**")
    st.code(question)
    st.markdown(answer)
