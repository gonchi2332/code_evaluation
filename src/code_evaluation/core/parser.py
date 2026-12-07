import tree_sitter_python as tspython
import tree_sitter_java as tsjava
from tree_sitter import Language, Parser

EXAM_PATH = "./src/code_evaluation/data/"
STUDENT_EXAM = "201900173.py"

PY_LANGUAGE = Language(tspython.language())
JAVA_LANGUAGE = Language(tsjava.language())

with open(EXAM_PATH + STUDENT_EXAM, "rb") as file:
    code = file.read()

py_parser = Parser(PY_LANGUAGE)
java_parser = Parser(JAVA_LANGUAGE)

if STUDENT_EXAM.endswith(".py"):
    parser = py_parser
elif STUDENT_EXAM.endswith(".java"):
    parser = java_parser

tree = parser.parse(code)

def find_errors(node, errors=None):
    if errors is None:
        errors = []
    if node.is_error or node.is_missing:
        errors.append(node)
    # has_error evita recorrer ramas sin problemas
    for child in node.children:
        if child.has_error or child.is_error or child.is_missing:
            find_errors(child, errors)
    return errors

if tree.root_node.has_error:
    for node in find_errors(tree.root_node):
        row, col = node.start_point
        tipo = "MISSING" if node.is_missing else "ERROR"
        texto = node.text.decode().strip()
        print(f"Línea {row + 1}, columna {col + 1}: {tipo} -> {texto!r}")
else:
    print("Sin errores de sintaxis")