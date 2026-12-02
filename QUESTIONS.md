# Question Bank

Pick one each day. Solve it, then show Claude for review.

## How to use this

1. **Pick** one from **Redo** or **New DSA**. When you have the energy, also do one **Build** slice. Try to touch both tracks across the week.
2. **Create** `<id>_<name>.py` and `test_<id>_<name>.py` (e.g. `n01_first_unique.py`). Build slices go in their own folder.
3. **Work in this order:** plan as comments → tests from the table (one `test_` per row) → code → `pytest -v`.
4. **Show Claude** the code and the pytest output. Claude reviews it, and you fix and rerun.
5. **Close it out:** tick the box here, add a row to `log.md`, and `git commit`.

Hints are folded away. Open one only after you've been stuck for 10 minutes, and note in log.md that you used it.

### Rules of thumb (read before you start)
- **Position or value?** Ask this before every `+`, `==`, `in`, and `return`.
- **`return` goes after the loop** unless you're returning early on purpose.
- **Tests come from the table, never from your output.** Never change an expected value to make a test pass.
- **One case per `test_` function**, and each message says what that case checks.
- **Every path through a `while` loop moves something or returns.**

---

## Redo: done before, solve again from a blank file

Redo each one about 3 days and again about 7 days after you last solved it. Don't open the old file.

### R1 · Two Sum  - [ ]
Given a list `nums` and a `target`, return the **0-indexed** positions `(i, j)` of two different elements that add up to `target`, or `None` if there are none. Aim for O(n).
```python
def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
```
| nums | target | expected |
|---|---|---|
| `[2, 7, 11, 15]` | `9` | `(0, 1)` |
| `[3, 2, 4]` | `6` | `(1, 2)` |
| `[3, 3]` | `6` | `(0, 1)` |
| `[1, 2]` | `10` | `None` |

### R2 · Contains Duplicate  - [ ]
Return `True` if any value appears at least twice in `nums`, otherwise `False`.
```python
def contains_duplicate(nums: list[int]) -> bool:
```
| nums | expected |
|---|---|
| `[1, 2, 3, 1]` | `True` |
| `[1, 2, 3, 4]` | `False` |
| `[]` | `False` |
| `[1]` | `False` |
| `[1, 1]` | `True` |

### R3 · Valid Anagram  - [ ]
Return `True` if `t` uses exactly the same letters as `s` the same number of times, ignoring case. Use a `count_letters(text) -> dict[str, int]` helper.
```python
def valid_anagram(s: str, t: str) -> bool:
```
| s | t | expected |
|---|---|---|
| `"anagram"` | `"nagaram"` | `True` |
| `"Listen"` | `"Silent"` | `True` |
| `""` | `""` | `True` |
| `"a"` | `"ab"` | `False` |
| `"aab"` | `"abb"` | `False` |
| `"rat"` | `"car"` | `False` |

### R4 · Group Anagrams  - [ ]
Group the words that are anagrams of each other. The order of the groups, and of the words inside each group, doesn't matter, so your tests should sort before comparing.
```python
def group_anagrams(words: list[str]) -> list[list[str]]:
```
| words | expected (any order) |
|---|---|
| `["eat", "tea", "tan", "ate", "nat", "bat"]` | `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]` |
| `[""]` | `[[""]]` |
| `["a"]` | `[["a"]]` |

### R5 · Valid Palindrome (two pointers, O(1) space)  - [ ]
Ignore everything that isn't a letter or a digit, and ignore case. Does the phrase read the same backwards? Don't build a cleaned copy.
```python
def valid_palindrome(phrase: str) -> bool:
```
| phrase | expected |
|---|---|
| `"A man, a plan, a canal: Panama"` | `True` |
| `"race a car"` | `False` |
| `" "` | `True` |
| `"0P"` | `False` |
| `"a"` | `True` |
| `"ab"` | `False` |

### R6 · Two Sum II, sorted input  - [ ]  ← **start here** (`two_sum_ii_redo.py` is waiting)
`numbers` is sorted in non-decreasing order. Return the **1-indexed** positions `[i1, i2]`, with `i1 < i2`, of the two numbers that add up to `target`. There is exactly one answer. You can't use the same element twice. Use **O(1) extra space**.
```python
def two_sum_sorted(numbers: list[int], target: int) -> list[int] | None:
```
| numbers | target | expected |
|---|---|---|
| `[2, 7, 11, 15]` | `9` | `[1, 2]` |
| `[2, 3, 4]` | `6` | `[1, 3]` |
| `[-1, 0]` | `-1` | `[1, 2]` |
| `[1, 3, 4, 5, 7, 10, 11]` | `9` | `[3, 4]` |
| `[1, 2, 3, 4, 4, 9, 56, 90]` | `8` | `[4, 5]` |
| `[5, 25, 75]` | `100` | `[2, 3]` |

### R7 · Best Time to Buy and Sell Stock  - [ ]
`prices[i]` is the price on day `i`. Buy once and sell once on a **later** day. Return the maximum profit, or `0` if no profit is possible.
```python
def max_profit(prices: list[int]) -> int:
```
| prices | expected |
|---|---|
| `[7, 1, 5, 3, 6, 4]` | `5` |
| `[7, 6, 4, 3, 1]` | `0` |
| `[2, 4, 1]` | `2` |
| `[1]` | `0` |
| `[3, 3, 3]` | `0` |
| `[2, 1, 2, 1, 0, 1, 2]` | `2` |
| `[3, 10, 1, 2]` | `7` |
| `[]` | `0` |

---

## New DSA

These are roughly easiest first within each group. ★ is easy, ★★ is medium, ★★★ is hard.

### Hashing and counting

#### N01 · First unique character ★  - [ ]
Return the **position** of the first character that appears exactly once in `s`, or `-1` if there isn't one. Upper and lower case count as different characters.
```python
def first_unique(s: str) -> int:
```
| s | expected |
|---|---|
| `"leetcode"` | `0` |
| `"loveleetcode"` | `2` |
| `"aabb"` | `-1` |
| `""` | `-1` |
| `"z"` | `0` |
| `"aAb"` | `0` |
<details><summary>Hint</summary>Do two passes. The first pass counts every character. The second pass walks the string in order and asks the counts. Position or value?</details>

#### N02 · Ransom note ★  - [ ]
Can you build `note` by cutting letters out of `magazine`? Each letter in the magazine can only be used once.
```python
def can_build(note: str, magazine: str) -> bool:
```
| note | magazine | expected |
|---|---|---|
| `"a"` | `"b"` | `False` |
| `"aa"` | `"ab"` | `False` |
| `"aa"` | `"aab"` | `True` |
| `""` | `"abc"` | `True` |
| `"abc"` | `""` | `False` |
<details><summary>Hint</summary>This is a cousin of Valid Anagram. Count both strings. Then, for every letter the note needs, does the magazine have enough of it?</details>

#### N03 · Top K frequent ★★  - [ ]
Return the `k` values that appear most often in `nums`. The order doesn't matter, so sort the result in your tests. Assume the answer is unique.
```python
def top_k_frequent(nums: list[int], k: int) -> list[int]:
```
| nums | k | expected (any order) |
|---|---|---|
| `[1, 1, 1, 2, 2, 3]` | `2` | `[1, 2]` |
| `[1]` | `1` | `[1]` |
| `[4, 4, 5, 5, 5, 6]` | `1` | `[5]` |
| `[7, 8, 7, 9, 8, 7]` | `2` | `[7, 8]` |
<details><summary>Hint</summary>Count first. Then you need the k biggest counts. Sorting the counts works in O(n log n). Can you beat that? Look up `heapq.nlargest`, or try "bucket sort by count". You'll use top-k again in the retrieval build.</details>

#### N04 · Longest consecutive run ★★  - [ ]
Return the length of the longest run of consecutive integers (like 1, 2, 3, 4) found anywhere in `nums`. The numbers can be in any order. Aim for O(n), which rules out sorting.
```python
def longest_consecutive(nums: list[int]) -> int:
```
| nums | expected |
|---|---|
| `[100, 4, 200, 1, 3, 2]` | `4` |
| `[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` | `9` |
| `[]` | `0` |
| `[1, 2, 0, 1]` | `3` |
| `[5]` | `1` |
<details><summary>Hint</summary>Put everything in a set. A number only *starts* a run if `number - 1` isn't in the set. Only count upwards from those starting numbers.</details>

### Two pointers

#### N05 · Move zeroes (in place) ★  - [ ]
Move every `0` to the end of `nums`, keeping the order of the other numbers. **Change the list itself and return `None`**: no new list.
```python
def move_zeroes(nums: list[int]) -> None:
```
| nums before | nums after |
|---|---|
| `[0, 1, 0, 3, 12]` | `[1, 3, 12, 0, 0]` |
| `[0]` | `[0]` |
| `[1, 2]` | `[1, 2]` |
| `[0, 0, 1]` | `[1, 0, 0]` |
| `[]` | `[]` |
<details><summary>Hint</summary>Use one "write" pointer that marks where the next non-zero number goes. Walk through the list, and when you see a non-zero, write it at the write pointer. Fill the rest with zeros at the end. In the test, call the function, *then* assert on the list. Remember the shared-mutable-state lesson.</details>

#### N06 · Merge two sorted lists ★  - [ ]
`a` and `b` are both sorted. Return one sorted list containing everything from both, in O(len(a) + len(b)). **Don't call `sorted()`.**
```python
def merge_sorted(a: list[int], b: list[int]) -> list[int]:
```
| a | b | expected |
|---|---|---|
| `[1, 2, 4]` | `[1, 3, 4]` | `[1, 1, 2, 3, 4, 4]` |
| `[]` | `[0]` | `[0]` |
| `[]` | `[]` | `[]` |
| `[5, 6]` | `[1, 2]` | `[1, 2, 5, 6]` |
<details><summary>Hint</summary>Keep one pointer per list. Take the smaller of the two front items each step. When one list runs out, what do you do with the rest of the other?</details>

#### N07 · Container with most water ★★  - [ ]
`heights[i]` is a vertical line at position `i`. Choose two lines. Together with the floor, they hold water: the area is `min(height_left, height_right) × (distance between them)`. Return the largest area.
```python
def max_area(heights: list[int]) -> int:
```
| heights | expected |
|---|---|
| `[1, 8, 6, 2, 5, 4, 8, 3, 7]` | `49` |
| `[1, 1]` | `1` |
| `[4, 3, 2, 1, 4]` | `16` |
| `[1, 2, 1]` | `2` |
<details><summary>Hint</summary>Start the pointers at both ends. The shorter line limits the area, so moving the *taller* one inward can never help. Which pointer should move?</details>

#### N08 · Three Sum ★★★  - [ ]
Return every **unique** triplet `[a, b, c]` of values from `nums` that adds up to 0. The order doesn't matter, so sort in your tests. Each triplet appears only once.
```python
def three_sum(nums: list[int]) -> list[list[int]]:
```
| nums | expected (any order) |
|---|---|
| `[-1, 0, 1, 2, -1, -4]` | `[[-1, -1, 2], [-1, 0, 1]]` |
| `[0, 1, 1]` | `[]` |
| `[0, 0, 0]` | `[[0, 0, 0]]` |
| `[0, 0, 0, 0]` | `[[0, 0, 0]]` |
<details><summary>Hint</summary>Sort first. Fix one number, then the rest is Two Sum II on the part to its right. The hard part is skipping duplicates.</details>

### Sliding window

#### N09 · Best window of size k ★  - [ ]
Return the largest sum of any `k` **consecutive** numbers in `nums`. If `k < 1` or `k > len(nums)`, **raise `ValueError`**.
```python
def max_window_sum(nums: list[int], k: int) -> int:
```
| nums | k | expected |
|---|---|---|
| `[2, 1, 5, 1, 3, 2]` | `3` | `9` |
| `[2, 3, 4, 1, 5]` | `2` | `7` |
| `[5]` | `1` | `5` |
| `[-1, -2, -3]` | `2` | `-3` |
| `[1, 2]` | `3` | raises `ValueError` |
<details><summary>Hint</summary>Don't re-add all k numbers every time. When the window slides one step, add the number coming in and subtract the number leaving. Test the error with `pytest.raises`.</details>

#### N10 · Longest substring without repeats ★★  - [ ]
Return the length of the longest stretch of `s` in which no character repeats.
```python
def longest_unique_substring(s: str) -> int:
```
| s | expected |
|---|---|
| `"abcabcbb"` | `3` |
| `"bbbbb"` | `1` |
| `"pwwkew"` | `3` |
| `""` | `0` |
| `" "` | `1` |
| `"dvdf"` | `3` |
| `"abba"` | `2` |
<details><summary>Hint</summary>Use a window `[left, right]` and a dict that maps each character to the last position you saw it. When the new character is already inside the window, jump `left` past its last position. `"abba"` is the trap: never let `left` move backwards.</details>

### Stack

#### N11 · Valid brackets ★  - [ ]
Return `True` if every bracket in `s` (made only of `()[]{}`) is closed by the right type, in the right order.
```python
def valid_brackets(s: str) -> bool:
```
| s | expected |
|---|---|
| `"()"` | `True` |
| `"()[]{}"` | `True` |
| `"(]"` | `False` |
| `"([)]"` | `False` |
| `"{[]}"` | `True` |
| `""` | `True` |
| `"("` | `False` |
| `")"` | `False` |
<details><summary>Hint</summary>Push openers onto a list used as a stack. When you see a closer, the top of the stack must be its partner. A dict can map each closer to its opener. What does the stack look like at the end if everything matched?</details>

#### N12 · Min stack (a class) ★★  - [ ]
Write a class `MinStack` with methods `push(x)`, `pop()`, `top()` and `get_min()`, **all O(1)**. `pop()`, `top()` and `get_min()` on an empty stack raise `IndexError`.
```python
s = MinStack()
s.push(5); s.push(2); s.push(7)
s.get_min()  # 2
s.pop()      # removes 7
s.get_min()  # 2
s.pop()      # removes 2
s.get_min()  # 5
s.top()      # 5
```
<details><summary>Hint</summary>Searching for the minimum would be O(n). Instead, store with each item the minimum *at the moment it was pushed*, for example as tuples `(value, min_so_far)`.</details>

### Binary search

#### N13 · Binary search ★  - [ ]
`nums` is sorted. Return the position of `target`, or `-1` if it's not there. It must be O(log n), so **don't use `in` or `.index()`**.
```python
def binary_search(nums: list[int], target: int) -> int:
```
| nums | target | expected |
|---|---|---|
| `[-1, 0, 3, 5, 9, 12]` | `9` | `4` |
| `[-1, 0, 3, 5, 9, 12]` | `2` | `-1` |
| `[5]` | `5` | `0` |
| `[]` | `1` | `-1` |
| `[1, 3]` | `1` | `0` |
| `[1, 3]` | `3` | `1` |
<details><summary>Hint</summary>Use `lo` and `hi` pointers, and look at the middle each step. Is it `while lo < hi` or `lo <= hi`? The `[5]` case will tell you.</details>

#### N14 · Search insert position ★  - [ ]
`nums` is sorted with no duplicates. Return the position of `target` if it's there, or the position where it **would be inserted** to keep the list sorted. Make it O(log n).
```python
def search_insert(nums: list[int], target: int) -> int:
```
| nums | target | expected |
|---|---|---|
| `[1, 3, 5, 6]` | `5` | `2` |
| `[1, 3, 5, 6]` | `2` | `1` |
| `[1, 3, 5, 6]` | `7` | `4` |
| `[1, 3, 5, 6]` | `0` | `0` |
<details><summary>Hint</summary>It's N13 with one change: when the loop ends without finding the target, where is `lo`?</details>

### Prefix sums

#### N15 · Running sum ★  - [ ]
Return a list whose item `i` is the sum of `nums[0]` through `nums[i]`.
```python
def running_sum(nums: list[int]) -> list[int]:
```
| nums | expected |
|---|---|
| `[1, 2, 3, 4]` | `[1, 3, 6, 10]` |
| `[3]` | `[3]` |
| `[1, -1, 1]` | `[1, 0, 1]` |
| `[]` | `[]` |

#### N16 · Product of everything except me ★★  - [ ]
Return a list where item `i` is the product of every number **except** `nums[i]`. **Don't use division.** Make it O(n).
```python
def product_except_self(nums: list[int]) -> list[int]:
```
| nums | expected |
|---|---|
| `[1, 2, 3, 4]` | `[24, 12, 8, 6]` |
| `[-1, 1, 0, -3, 3]` | `[0, 0, 9, 0, 0]` |
| `[2, 3]` | `[3, 2]` |
<details><summary>Hint</summary>Each answer is (the product of everything to the left) × (the product of everything to the right). Make one pass left to right, then one pass right to left.</details>

### Recursion

#### N17 · Climbing stairs ★  - [ ]
You climb `n` stairs taking either 1 or 2 steps at a time. How many different ways can you reach the top?
```python
def climb_ways(n: int) -> int:
```
| n | expected |
|---|---|
| `1` | `1` |
| `2` | `2` |
| `3` | `3` |
| `5` | `8` |
| `10` | `89` |
<details><summary>Hint</summary>The last step was either a 1 or a 2, so `ways(n) = ways(n-1) + ways(n-2)`. Write it recursively first, then try `n = 35` and notice how slow it is. Fix it with memoization (a dict, or `functools.cache`) or with a loop.</details>

#### N18 · Flatten a nested list ★★  - [ ]
The list can contain numbers or more lists, nested to any depth. Return all the numbers in order, in one flat list.
```python
def flatten(items: list) -> list[int]:
```
| items | expected |
|---|---|
| `[1, [2, [3, 4]], 5]` | `[1, 2, 3, 4, 5]` |
| `[]` | `[]` |
| `[[[]]]` | `[]` |
| `[[1], [2, [3]]]` | `[1, 2, 3]` |
<details><summary>Hint</summary>For each item: if it's a list, flatten *it* and add the results; otherwise add the item. `isinstance(item, list)` tells you which.</details>

---

## Python fundamentals (exam-style, provisional)

These are a guess until we have the syllabus. Once you send it, this section gets rebuilt to match.

#### P1 · Word counts from a file ★★  - [ ]
Read a text file and return the `n` most common words, as `(word, count)` pairs sorted by count from highest to lowest. Ignore case and strip punctuation (`"Hello,"` counts as `hello`). If the file doesn't exist, let `FileNotFoundError` propagate.
```python
def top_words(path: str, n: int) -> list[tuple[str, int]]:
```
To test it, look up pytest's `tmp_path` fixture. It lets you write a small temporary file inside a test.

#### P2 · Bank account (a class with errors) ★★  - [ ]
Write a class `BankAccount(owner: str, balance: float = 0)` with `deposit(amount)` and `withdraw(amount)`. Both raise `ValueError` if `amount <= 0`. `withdraw` raises `ValueError` if the balance would go below 0. Add a `__repr__` so that `print(acct)` shows `BankAccount(owner='Ada', balance=50.0)`. Write tests for every error path.

#### P3 · Parse what you can ★★  - [ ]
You get lines like `"Ada,36"`, `"Bob,abc"`, `"Cy"`, `"Di,41"`. Return a tuple `(people, errors)`:
- `people` is a `dict[str, int]` of the lines that parsed: `{"Ada": 36, "Di": 41}`
- `errors` is a `list[str]` with one message per bad line, saying which line failed and why

**Don't crash on bad input.** Use `try`/`except`.
```python
def parse_people(lines: list[str]) -> tuple[dict[str, int], list[str]]:
```

---

## Build: structured output system

Work in the `structured_output/` folder. Each slice builds on the one before it.

### B1 · Validator ★★  - [ ]
A model was asked to classify sentiment and reply with JSON like `{"label": "positive", "confidence": 0.9}`. Write `parse_classification(raw: str) -> Classification`, which either returns a clean object or raises `ValidationError` with a message precise enough for the model to fix its mistake.

Starter code, given to you:
```python
import json
from dataclasses import dataclass

ALLOWED_LABELS = {"positive", "negative", "neutral"}


class ValidationError(Exception):
    """Raised when model output doesn't match the expected shape."""


@dataclass
class Classification:
    label: str
    confidence: float


def parse_classification(raw: str) -> Classification:
    """Parse the model's raw text into a Classification, or raise ValidationError."""
    ...
```
Check these rules in order: (1) valid JSON → (2) a JSON object → (3) has `label` and `confidence` (extra keys are ignored) → (4) `label` is in `ALLOWED_LABELS` → (5) `confidence` is a number from 0 to 1 inclusive.

| raw | result |
|---|---|
| `'{"label": "positive", "confidence": 0.9}'` | `Classification("positive", 0.9)` |
| `'{"label": "neutral", "confidence": 1}'` | `Classification("neutral", 1)` |
| `'{"label": "negative", "confidence": 0.2, "reason": "rude"}'` | `Classification("negative", 0.2)` |
| `'Sure! Here is the answer: positive'` | `ValidationError` (not JSON) |
| `'["positive", 0.9]'` | `ValidationError` (not an object) |
| `'{"confidence": 0.9}'` | `ValidationError` (missing label) |
| `'{"label": "happy", "confidence": 0.9}'` | `ValidationError` (label not allowed) |
| `'{"label": "positive", "confidence": "high"}'` | `ValidationError` (not a number) |
| `'{"label": "positive", "confidence": 1.5}'` | `ValidationError` (out of range) |
| `'{"label": "positive", "confidence": true}'` | `ValidationError` (a boolean isn't a confidence) ⚠️ |

Testing that an error is raised:
```python
with pytest.raises(ValidationError):
    parse_classification("Sure! Here is the answer: positive")
```
<details><summary>Hint</summary>What error does `json.loads` raise on bad text? Try it in the REPL, catch that error, and raise yours instead. Look up `isinstance`. Then try `isinstance(True, int)` in the REPL and see why the last row is a trap.</details>

### B2 · Retry loop ★★  - [ ]
Write `classify_with_retry(model, text, max_attempts=3) -> Classification`. `model` is any function that takes a prompt string and returns a string. Call it, validate the reply with B1, and on a `ValidationError` call it again with the error message added to the prompt, so the model knows what to fix. After `max_attempts` failures, raise `GaveUpError` with every attempt's error message in it.

Test it with **fake models**: plain functions you write that return bad output first and good output later. Use no real API. Cases to cover: success on the 1st try; success on the 3rd try; failure every time (raises after exactly 3 calls); and a check that the 2nd prompt really contains the 1st error message.

### B3 · Messy output ★★  - [ ]
Real models wrap JSON in chat, like ```` ```json {...} ``` ```` or `Here you go: {...}`. Before validating, extract the JSON object from the surrounding text. Come up with at least 5 messy inputs of your own and write them as tests first.

### B4 · Real model ★★★  - [ ]
Plug in a real LLM API. We'll decide which provider first. The fake models from B2 stay in the tests, so the tests never make network calls.

*Coming after this system:* the **eval harness** (about 20 cases → pass rate), the **retrieval pipeline**, then the **agent with two tools**.
