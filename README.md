# AI Programming Tutor Agent

## Overview
The AI Programming Tutor Agent is a simple agentic AI prototype designed to help beginner programming students understand code errors, review basic code, and learn programming concepts. The agent accepts a code snippet, error message, or question from the user, then applies decision rules and a custom Python checker tool to produce an intelligent response.

## Agent Architecture

User Input → Classification → Language Detection → Checker Tool → Decision Logic → Response Generation

### Input / Perception
- User code snippets
- Error messages
- Programming concept questions

### Reasoning / Processing
- Input classification
- Programming language detection
- Rule-based error interpretation
- Custom Python checker for common beginner issues

### Action / Output
- Error explanation
- Debugging steps
- Tool findings
- Learning tips
- Responsible AI reminder

## Agentic Features
1. Goal-oriented task completion - the agent aims to help the user fix or understand a programming issue.
2. Decision-making rules - the agent classifies the user input and chooses a response strategy.
3. Tool usage - the agent uses a custom Python function to detect common syntax issues.
4. Memory/context retention - Streamlit session state stores previous interactions during the session.

## Libraries Used
- Python
- Streamlit
- Regular expressions (`re` module)

## Setup Instructions

1. Clone or download this repository.
2. Open the project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
streamlit run app.py
```

5. Open the local URL displayed in the terminal.

## Example Inputs

### Example 1
```python
for i in range(5)
    print(i)
```

Expected output: The agent detects a possible missing colon and gives debugging steps.

### Example 2
```text
NameError: name 'score' is not defined
```

Expected output: The agent explains that the variable may not have been declared or spelled correctly.

### Example 3
```text
What is a loop?
```

Expected output: The agent explains the concept of loops in simple terms.

## Limitations
- The prototype uses rule-based logic and does not fully replace a human instructor.
- It may not detect complex logic errors.
- It works best for beginner-level Python, Java, and JavaScript issues.
- Users should test suggested fixes before submitting assignments.

## Responsible AI Note
This agent is intended for academic support and learning. It should be used to understand programming concepts, not to blindly copy answers. The agent is transparent about its limitations and reminds users to verify results.
