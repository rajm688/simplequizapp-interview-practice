# Bug Injection Report

## Project: SimpleQuizApp

### Bug Summary
- Total Bugs Injected: 4
- Bug Types: Logic errors (3), Off-by-one error (1)

---

### BUG-001: Logic error in quiz creation
**File:** main.py:35
**Type:** Logic error

**Description:**
Wrong condition in create_quiz function - returns None when category exists instead of when it doesn't exist

**Original Code:**
```python
if category not in quiz_data:
```

**Buggy Code:**
```python
if category in quiz_data:
```

**Reason:**
Common mistake when inverting boolean logic conditions

**Expected Impact:**
Quiz creation will fail for valid categories and potentially succeed for invalid ones

---

### BUG-002: Off-by-one error in answer validation
**File:** main.py:51
**Type:** Off-by-one error

**Description:**
Answer validation excludes valid boundary values (0 and max index)

**Original Code:**
```python
if 0 <= answer_index < len(question.options):
```

**Buggy Code:**
```python
if 0 < answer_index < len(question.options):
```

**Reason:**
Common mistake with boundary conditions in range validation

**Expected Impact:**
First answer option (index 0) and last option will be rejected as invalid

---

### BUG-003: Logic error in quiz completion check
**File:** models.py:47
**Type:** Logic error

**Description:**
Wrong comparison operator in is_complete method

**Original Code:**
```python
return len(self.user_answers) >= len(self.questions)
```

**Buggy Code:**
```python
return len(self.user_answers) > len(self.questions)
```

**Reason:**
Using > instead of >= causes quiz to never be marked as complete when exactly all questions are answered

**Expected Impact:**
Quiz completion status will be incorrect, potentially affecting result display logic

---

### BUG-004: Logic error in grade calculation
**File:** utils.py:75
**Type:** Logic error

**Description:**
Grade calculation uses wrong comparison operators, excluding boundary values

**Original Code:**
```python
if percentage >= 90:
```

**Buggy Code:**
```python
if percentage > 90:
```

**Reason:**
Using > instead of >= means students with exactly 90% won't get grade A

**Expected Impact:**
Students with exact boundary percentages (90%, 80%, etc.) will get lower grades than deserved
