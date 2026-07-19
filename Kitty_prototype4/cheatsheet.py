"""
A small offline Python cheat-sheet for the coding console.

No AI, no network, no API key - just keyword-matched canned answers to
common questions. Good for quick reminders, not for anything genuinely
novel; if nothing matches well it says so and lists what it does know.
"""

ENTRIES = [
    {
        "topic": "lists",
        "keywords": ["list", "lists", "append", "array"],
        "answer": (
            "Lists hold an ordered, changeable collection of items:\n"
            "  nums = [1, 2, 3]\n"
            "  nums.append(4)        # add to the end\n"
            "  nums[0]                # first item\n"
            "  nums[-1]               # last item\n"
            "  nums.remove(2)         # remove by value\n"
            "  len(nums)              # length"
        ),
    },
    {
        "topic": "dictionaries",
        "keywords": ["dict", "dictionary", "dictionaries", "key", "value", "hashmap"],
        "answer": (
            "Dictionaries map keys to values:\n"
            "  person = {'name': 'Sam', 'age': 30}\n"
            "  person['name']            # 'Sam'\n"
            "  person['email'] = 'x@y.com'\n"
            "  person.get('phone', 'n/a')  # safe lookup with default\n"
            "  for k, v in person.items(): ..."
        ),
    },
    {
        "topic": "loops",
        "keywords": ["loop", "loops", "for", "while", "iterate", "iteration"],
        "answer": (
            "for loops iterate over a sequence:\n"
            "  for item in [1, 2, 3]:\n"
            "      print(item)\n"
            "  for i in range(5): ...       # 0..4\n\n"
            "while loops repeat until a condition is false:\n"
            "  n = 0\n"
            "  while n < 5:\n"
            "      n += 1"
        ),
    },
    {
        "topic": "functions",
        "keywords": ["function", "functions", "def", "return", "argument", "parameter"],
        "answer": (
            "Define a function with def, return sends a value back:\n"
            "  def greet(name, excited=False):\n"
            "      msg = f'Hello, {name}'\n"
            "      return msg + '!' if excited else msg\n\n"
            "  greet('Sam')             # 'Hello, Sam'\n"
            "  greet('Sam', excited=True)"
        ),
    },
    {
        "topic": "classes",
        "keywords": ["class", "classes", "object", "oop", "self", "init", "__init__"],
        "answer": (
            "Classes bundle data and behavior:\n"
            "  class Dog:\n"
            "      def __init__(self, name):\n"
            "          self.name = name\n"
            "      def bark(self):\n"
            "          return f'{self.name} says woof'\n\n"
            "  d = Dog('Rex')\n"
            "  d.bark()"
        ),
    },
    {
        "topic": "try/except",
        "keywords": ["try", "except", "error", "exception", "errors", "exceptions", "traceback"],
        "answer": (
            "try/except catches errors so your program doesn't crash:\n"
            "  try:\n"
            "      value = int(user_input)\n"
            "  except ValueError:\n"
            "      print('That was not a number')\n"
            "  finally:\n"
            "      print('always runs')"
        ),
    },
    {
        "topic": "reading files",
        "keywords": ["file", "files", "open", "read", "write", "readlines"],
        "answer": (
            "Reading and writing files, always with 'with' so they close properly:\n"
            "  with open('data.txt') as f:\n"
            "      text = f.read()          # whole file as one string\n"
            "      # or: lines = f.readlines()\n\n"
            "  with open('out.txt', 'w') as f:\n"
            "      f.write('hello\\n')"
        ),
    },
    {
        "topic": "string formatting",
        "keywords": ["fstring", "f-string", "format", "string", "concatenate", "concat"],
        "answer": (
            "f-strings are the easiest way to build strings with values inside:\n"
            "  name = 'Sam'\n"
            "  age = 30\n"
            "  print(f'{name} is {age} years old')\n"
            "  print(f'{3.14159:.2f}')      # '3.14' - 2 decimal places"
        ),
    },
    {
        "topic": "list comprehensions",
        "keywords": ["comprehension", "comprehensions"],
        "answer": (
            "List comprehensions build a list in one line:\n"
            "  squares = [n * n for n in range(10)]\n"
            "  evens = [n for n in range(20) if n % 2 == 0]\n\n"
            "Same idea works for dicts: {k: v for k, v in pairs}"
        ),
    },
    {
        "topic": "slicing",
        "keywords": ["slice", "slicing", "index", "indexing"],
        "answer": (
            "Slicing grabs a sub-range with [start:stop:step]:\n"
            "  s = 'hello world'\n"
            "  s[0:5]      # 'hello'\n"
            "  s[:5]       # same thing, start defaults to 0\n"
            "  s[-5:]      # last 5 characters\n"
            "  s[::-1]     # reversed"
        ),
    },
    {
        "topic": "sorting",
        "keywords": ["sort", "sorting", "sorted", "order"],
        "answer": (
            "sorted() returns a new sorted list; .sort() sorts in place:\n"
            "  nums = [3, 1, 2]\n"
            "  sorted(nums)                    # [1, 2, 3]\n"
            "  nums.sort(reverse=True)         # [3, 2, 1], in place\n\n"
            "  people.sort(key=lambda p: p['age'])   # sort by a field"
        ),
    },
    {
        "topic": "lambda",
        "keywords": ["lambda", "anonymous function"],
        "answer": (
            "lambda makes a small, throwaway function inline:\n"
            "  square = lambda x: x * x\n"
            "  square(5)          # 25\n\n"
            "Most common use is as a 'key' for sorting/filtering:\n"
            "  sorted(words, key=lambda w: len(w))"
        ),
    },
    {
        "topic": "args and kwargs",
        "keywords": ["args", "kwargs", "*args", "**kwargs", "unpacking"],
        "answer": (
            "*args collects extra positional arguments, **kwargs collects\n"
            "extra keyword arguments:\n"
            "  def greet(*args, **kwargs):\n"
            "      print(args)      # tuple, e.g. ('a', 'b')\n"
            "      print(kwargs)    # dict, e.g. {'loud': True}\n\n"
            "  greet('a', 'b', loud=True)"
        ),
    },
    {
        "topic": "virtual environments",
        "keywords": ["venv", "virtualenv", "virtual environment", "pip install"],
        "answer": (
            "A venv keeps a project's packages separate from the rest of\n"
            "your system:\n"
            "  python3 -m venv myenv\n"
            "  source myenv/bin/activate      # on macOS/Linux\n"
            "  pip install requests\n"
            "  deactivate                     # when done"
        ),
    },
    {
        "topic": "imports and modules",
        "keywords": ["import", "imports", "module", "modules", "package"],
        "answer": (
            "import brings in code from another file or library:\n"
            "  import math\n"
            "  math.sqrt(16)\n\n"
            "  from pathlib import Path\n"
            "  Path.home()\n\n"
            "  import mymodule as mm          # rename on import"
        ),
    },
    {
        "topic": "json",
        "keywords": ["json"],
        "answer": (
            "The json module converts between Python objects and JSON text:\n"
            "  import json\n"
            "  json.dumps({'a': 1})       # Python -> JSON string\n"
            "  json.loads('{\"a\": 1}')    # JSON string -> Python dict"
        ),
    },
    {
        "topic": "common errors",
        "keywords": ["indentationerror", "typeerror", "nameerror", "keyerror",
                      "attributeerror", "indexerror", "valueerror", "syntaxerror"],
        "answer": (
            "Quick error guide:\n"
            "  IndentationError - mismatched spaces/tabs, check consistent indent\n"
            "  NameError        - using a variable before defining it (typo?)\n"
            "  TypeError        - wrong type, e.g. '1' + 1\n"
            "  KeyError         - dict key that doesn't exist, use .get()\n"
            "  IndexError       - list index out of range\n"
            "  AttributeError   - method/attr doesn't exist on that object\n"
            "  ValueError       - right type, wrong value, e.g. int('abc')"
        ),
    },
    {
        "topic": "debugging with print",
        "keywords": ["debug", "debugging", "print statement"],
        "answer": (
            "Quick debugging tricks:\n"
            "  print(f'{variable=}')       # prints 'variable=<value>'\n"
            "  import pdb; pdb.set_trace() # drops into an interactive debugger\n"
            "  Read the LAST line of a traceback first - that's the actual error"
        ),
    },
]


def find_answer(question):
    """Very simple keyword-overlap matcher. Returns the best entry's
    answer, or a fallback listing known topics if nothing matches."""
    words = set(w.strip(".,?!:;()'\"").lower() for w in question.split())
    best_entry = None
    best_score = 0
    for entry in ENTRIES:
        score = sum(1 for kw in entry["keywords"] if kw in words or kw in question.lower())
        if score > best_score:
            best_score = score
            best_entry = entry
    if best_entry and best_score > 0:
        return f"[{best_entry['topic']}]\n{best_entry['answer']}"
    topics = ", ".join(e["topic"] for e in ENTRIES)
    return (
        "I don't have a canned answer for that one. I know about:\n"
        f"  {topics}\n\n"
        "Try asking with one of those words in it."
    )
