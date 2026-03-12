import streamlit as st
import ast

st.title("AI Code Explainer")

code = st.text_area("Paste your Python code here")


def analyze_complexity(tree):

    loop_depth = 0
    max_depth = 0

    def visit(node, depth=0):
        nonlocal max_depth

        if isinstance(node, (ast.For, ast.While)):
            depth += 1
            max_depth = max(max_depth, depth)

        for child in ast.iter_child_nodes(node):
            visit(child, depth)

    visit(tree)

    if max_depth == 0:
        return "Estimated Time Complexity: O(1)"
    elif max_depth == 1:
        return "Estimated Time Complexity: O(n)"
    elif max_depth == 2:
        return "Estimated Time Complexity: O(n²)"
    else:
        return f"Estimated Time Complexity: O(n^{max_depth})"


def explain_code(code):

    try:
        tree = ast.parse(code)
        explanations = []

        for node in ast.walk(tree):

            if isinstance(node, ast.For):
                explanations.append(
                    "This is a for loop that iterates over a sequence."
                )

            elif isinstance(node, ast.While):
                explanations.append(
                    "This is a while loop that runs while a condition is true."
                )

            elif isinstance(node, ast.If):
                explanations.append(
                    "This code contains a conditional statement."
                )

            elif isinstance(node, ast.FunctionDef):
                explanations.append(
                    f"A function named '{node.name}' is defined."
                )

            elif isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        explanations.append(
                            f"A variable named '{target.id}' is assigned a value."
                        )

            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    explanations.append(
                        f"The function '{node.func.id}' is called."
                    )

            elif isinstance(node, ast.Return):
                explanations.append(
                    "This statement returns a value from a function."
                )

            elif isinstance(node, ast.Import):
                explanations.append(
                    "This line imports a library."
                )

        complexity = analyze_complexity(tree)

        if not explanations:
            explanations.append(
                "This code runs sequential instructions."
            )

        return explanations, complexity

    except Exception as e:
        return [f"Invalid Python code: {e}"], ""


if st.button("Explain Code"):

    explanation, complexity = explain_code(code)

    st.subheader("Explanation")

    for line in explanation:
        st.write("-", line)

    st.subheader("Complexity Analysis")
    st.write(complexity)
