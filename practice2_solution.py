"""ADSDS 1309. № 2 практикалық жұмыс. Сызықтық деректер құрылымдары."""

import platform
from collections import deque
from timeit import repeat


# 1.1. Жылжу санын амалға дейінгі ұзындық пен индекс арқылы табамыз.
def array_trace():
    labels = ["A", "B", "C", "D"]
    print("1.1", labels, "жылжу:", 0)
    shifted = len(labels) - 1
    labels.insert(1, "X")
    assert labels == ["A", "X", "B", "C", "D"] and shifted == 3
    print("insert(1, X)", labels, "жылжу:", shifted)

    shifted = len(labels) - 3 - 1
    removed = labels.pop(3)
    assert labels == ["A", "X", "B", "D"] and shifted == 1
    print("pop(3)", labels, "жылжу:", shifted, "алынды:", removed)

    labels.append("E")
    print("append(E)", labels, "жылжу:", 0)
    assert labels == ["A", "X", "B", "D", "E"] and removed == "C"


# 1.2. Әр түйін тек өз мәнін және келесі түйінге сілтемені сақтайды.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def insert_after(self, target, value):
        current = self.head
        while current is not None:
            if current.data == target:
                # Алдымен тізімнің қалған бөлігіне сілтемені сақтаймыз.
                new_node = Node(value)
                new_node.next = current.next
                current.next = new_node
                if current is self.tail:
                    self.tail = new_node
                return True
            current = current.next
        return False

    def to_list(self):
        # Python тізімі тек нәтижені қайтару үшін қажет.
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result


def linked_tests():
    linked = SinglyLinkedList()
    for value in ["A", "B", "C"]:
        linked.append(value)
    inserted = linked.insert_after("B", "X")
    print("1.2 B:", inserted, linked.to_list())
    assert inserted is True and linked.to_list() == ["A", "B", "X", "C"]
    missing = linked.insert_after("Z", "Y")
    print("Z:", missing, linked.to_list())
    assert missing is False and linked.to_list() == ["A", "B", "X", "C"]

    single = SinglyLinkedList()
    assert single.to_list() == [] and single.insert_after("A", "B") is False
    single.append("A")
    print("Бір түйін:", single.to_list(), "head is tail:", single.head is single.tail)
    assert single.head is single.tail and single.head.data == "A"
    assert single.tail.next is None

    # Соңғы түйіннен кейін кірістірсек, келесі append жаңа tail-ды қолдануы керек.
    single.insert_after("A", "B")
    assert single.tail.data == "B" and single.tail.next is None
    single.append("A")
    single.insert_after("A", "X")
    assert single.to_list() == ["A", "X", "B", "A"]


# 2.1. Стектің төбесі тізімнің оң жағында.
class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Бос стектен элемент алу мүмкін емес")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Бос стекте жоғарғы элемент жоқ")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def __repr__(self):
        return repr(self._items)


def stack_tests():
    stack = Stack()
    print("2.1 start", stack)
    assert stack.is_empty() and stack.size() == 0
    for operation in (stack.pop, stack.peek):
        try:
            operation()
        except IndexError:
            print(operation.__name__, "бос стек: IndexError")
        else:
            raise AssertionError("IndexError күтілді")
    stack.push("A")
    print("push(A)", stack)
    stack.push("B")
    print("push(B)", stack)
    top = stack.peek()
    print("peek()", top, stack)
    assert top == "B" and stack.size() == 2
    removed = stack.pop()
    print("pop()", removed, stack)
    assert removed == "B" and stack.peek() == "A"
    stack.push("C")
    print("push(C)", stack)
    assert stack.size() == 2 and stack.peek() == "C"


# 2.2. Тек дөңгелек жақшаларды ескереміз.
def balanced_parentheses(text):
    stack = Stack()
    for char in text:
        if char == "(":
            stack.push(char)
        elif char == ")":
            if stack.is_empty():
                return False
            stack.pop()
    return stack.is_empty()


def parentheses_tests():
    print("2.2")
    cases = [
        ("(a + b)", True),
        ("((a + b)", False),
        ("a + b)", False),
        ("(()())", True),
        (")(", False),
        ("", True),
        ("abc", True),
        ("()()", True),
        ("(", False),
    ]
    for text, expected in cases:
        actual = balanced_parentheses(text)
        print(repr(text), actual)
        assert actual is expected, (text, actual, expected)


# 3.1. FRONT сол жақта, REAR оң жақта.
def queue_trace():
    queue = deque()
    print("3.1 Команда | FRONT | Кезек | REAR | Қайтарылған мән")
    print("start | — | [] | — | —")
    for name in ["A", "B", "C"]:
        queue.append(name)
        print(f"enqueue {name} | {queue[0]} | {list(queue)} | {queue[-1]} | —")
    served = queue.popleft()
    print(f"dequeue | {queue[0]} | {list(queue)} | {queue[-1]} | {served}")
    assert served == "A" and list(queue) == ["B", "C"]


# 3.2. Дектің екі шетін де қолдануға болады.
def deque_trace():
    requests = deque(["B", "C"])
    print("3.2 start", list(requests))
    requests.append("D")
    print("append(D)", list(requests))
    requests.appendleft("URGENT")
    print("appendleft(URGENT)", list(requests))
    first = requests.popleft()
    print("popleft()", first, list(requests))
    last = requests.pop()
    print("pop()", last, list(requests))
    assert first == "URGENT" and last == "D" and list(requests) == ["B", "C"]
    empty = deque()
    try:
        empty.popleft()
    except IndexError:
        print("popleft() бос дек: IndexError")
    else:
        raise AssertionError("IndexError күтілді")


# 3.3. Тапсырмадағы өлшеу әдісі. Әр шақыру жаңа контейнер жасайды.
def list_queue(n):
    q = list(range(n))
    while q:
        q.pop(0)


def deque_queue(n):
    q = deque(range(n))
    while q:
        q.popleft()


def measure(func, n):
    return min(repeat(lambda: func(n), repeat=3, number=1))


def benchmark():
    print(platform.python_implementation(), platform.python_version(),
          platform.system(), platform.release(), platform.machine())
    print("timeit.repeat: repeat=3, number=1, min")
    print("3.3 n  list (s)  deque (s)  faster")
    list_times = {}
    deque_times = {}
    for n in [1000, 2000, 4000]:
        list_times[n] = measure(list_queue, n)
        deque_times[n] = measure(deque_queue, n)
        a, b = list_times[n], deque_times[n]
        faster = "list" if a < b else "deque" if b < a else "equal"
        print(n, f"{a:.9f}", f"{b:.9f}", faster)
    print("list  t(4000)/t(2000):", round(list_times[4000] / list_times[2000], 3))
    print("deque t(4000)/t(2000):", round(deque_times[4000] / deque_times[2000], 3))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Тексерістерді қосу үшін Python-ды -O параметрінсіз іске қосыңыз.")
    array_trace()
    linked_tests()
    stack_tests()
    parentheses_tests()
    queue_trace()
    deque_trace()
    print("Барлық тексеріс сәтті өтті.")
    benchmark()
