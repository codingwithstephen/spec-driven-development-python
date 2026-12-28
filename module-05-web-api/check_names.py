"""Find names that a file takes from its imports but that don't exist.

It imports those modules to look, so only run it on packages you already trust and have installed.
"""
import ast
import difflib
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
source = Path(sys.argv[1])
tree = ast.parse(source.read_text())
modules, problems = {}, []


def load(name, line):
    try:
        return importlib.import_module(name)
    except ImportError:
        problems.append((line, f"{name} can't be imported"))


def look(module, attribute, line):
    if hasattr(module, attribute):
        return getattr(module, attribute)
    try:
        return importlib.import_module(f"{module.__name__}.{attribute}")
    except ImportError:
        close = difflib.get_close_matches(attribute, dir(module), n=1, cutoff=0.5)
        problems.append((line, f"{module.__name__}.{attribute} doesn't exist" + (f" (did it mean {close[0]}?)" if close else "")))


for node in ast.walk(tree):
    if isinstance(node, ast.Import):
        for item in node.names:
            modules[(item.asname or item.name).split(".")[0]] = load(item.name if item.asname else item.name.split(".")[0], node.lineno)
    elif isinstance(node, ast.ImportFrom) and node.module and (module := load(node.module, node.lineno)):
        for item in node.names:
            found = look(module, item.name, node.lineno)
            if isinstance(found, type(ast)):
                modules[item.asname or item.name] = found

for node in ast.walk(tree):
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and modules.get(node.value.id):
        look(modules[node.value.id], node.attr, node.lineno)

for line, problem in sorted(set(problems)):
    print(f"line {line:<3} {problem}")
print(f"\n{len(set(problems))} names that don't exist")
sys.exit(1 if problems else 0)
