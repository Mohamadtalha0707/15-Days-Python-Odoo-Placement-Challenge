# Day 12 – Odoo Computed Fields and Onchange

## Objective
Learn computed fields, @api.depends, store=True, and @api.onchange in Odoo.

## 1. Computed Fields

Implemented a computed field in the college.student model.

```python
total_marks = fields.Integer(
    string="Total Marks",
    compute="_compute_total_marks",
    store=True
)
```

## 2. @api.depends

Used @api.depends to automatically recalculate total marks when Python or Java marks change.

```python
@api.depends('python_marks', 'java_marks')
def _compute_total_marks(self):
    for record in self:
        record.total_marks = (
            record.python_marks + record.java_marks
        )
```

## 3. store=True

Used store=True to save the computed total in the database.

## 4. @api.onchange

Implemented an onchange method to display a warning when marks are outside the valid range of 0 to 100.

## 5. Practical Testing

| Test | Result |
|---|---|
| Python 70 + Java 80 | Total 150 |
| Python updated to 90 | Total 170 |
| store=True | Passed |
| Invalid marks warning | Passed |
| Temporary test student deleted | Passed |

### Onchange Test

- Python marks: 120
- Java marks: 80
- Warning: Python and Java marks must be between 0 and 100.
- Entered marks remained unchanged.

## 6. Interview Questions

**Q1. What is a computed field?**

A field whose value is calculated using a Python method.

**Q2. What is @api.depends?**

It defines the fields that affect a computed field.

**Q3. What is store=True?**

It saves the computed value in the database.

**Q4. What is @api.onchange?**

It executes when a field changes in a form view.

**Q5. What is the difference between @api.depends and @api.onchange?**

@api.depends recomputes computed fields, while @api.onchange responds to form changes.

## 7. Key Learnings

- Computed fields
- @api.depends
- store=True
- @api.onchange
- Automatic recalculation
- Onchange warnings

## Result

Successfully implemented and tested Odoo computed fields and onchange functionality.