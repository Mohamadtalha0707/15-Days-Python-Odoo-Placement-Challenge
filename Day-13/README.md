# Day 13 – Odoo Relations and Advanced ORM

## Topics Covered
- Many2one relationship
- One2many relationship
- Many2many relationship
- Odoo ORM methods: `mapped()`, `filtered()`, `sorted()`

## 1. Many2one

Many records can be linked to one record.

Example:
`college.student.department_id`

Multiple students can belong to one department.

## 2. One2many

Displays multiple related records through the inverse Many2one relationship.

Example:
`college.department.student_ids`

One department can have multiple students.

## 3. Many2many

Multiple records can be linked to multiple other records.

Example:
`college.student.course_ids`

One student can join multiple courses, and one course can have multiple students. Odoo manages this using a relation table.

## 4. Advanced ORM Methods

### mapped()

Extracts field values from a recordset.

```python
names = students.mapped('name')
print(names)
```

### filtered()

Filters an existing recordset using a condition.

```python
high_scorers = students.filtered(
    lambda s: s.total_marks >= 150
)
print(high_scorers.mapped('name'))
```

### sorted()

Sorts records based on a field.

```python
sorted_students = students.sorted(
    key=lambda s: s.total_marks,
    reverse=True
)

for student in sorted_students:
    print(student.name, student.total_marks)
```

## 5. Practical Results

- Total students found: 6
- High scorers (150 or above): 3
- Highest total marks: 170
- Rahul Patil's department: Computer Science
- Rahul Patil's courses: Python, Java

## 6. Interview Questions and Answers

**Q1. What is the difference between Many2one and One2many?**

Many2one links multiple records to one record and stores a foreign key. One2many is its inverse relationship that displays linked child records.

**Q2. Why do we use Many2many for student-course relationships?**

One student can join multiple courses, and one course can have multiple students. Odoo manages the relationship through a separate relation table.

**Q3. What does mapped() return?**

It returns a Python list for regular fields or a recordset for relational fields.

**Q4. What is the difference between filtered() and search()?**

search() queries the database, while filtered() filters an existing recordset in Python.

**Q5. What does reverse=True do in sorted()?**

It sorts records in descending order.

## 7. Day 13 Completion Status
- [x] Many2one relationship understood
- [x] One2many relationship understood
- [x] Many2many relationship understood
- [x] mapped() practical completed
- [x] filtered() practical completed
- [x] sorted() practical completed
- [x] Relationship access verified
- [x] Interview knowledge check completed

**Interview Score: 10/10**

**Day 13: Completed**
