# Day 8 – Odoo Models and ORM

## Objective
Understand Odoo models, model relationships, computed fields and ORM operations.

## 1. Odoo Model Concepts

- `models.Model`: Creates persistent database models.
- `models.TransientModel`: Creates temporary models, commonly used for wizards.
- `_name`: Defines the technical model name.
- `_description`: Describes the model.
- `self`: Represents the current model recordset and environment.

## 2. Existing College Student Management Module

Practised using the existing `college_student_management` addon.

Model: `college.student`

Fields and concepts:
- Char and Integer fields
- Many2one relationship
- One2many relationship
- Many2many relationship
- Computed field using `@api.depends()`
- Onchange method using `@api.onchange()`

## 3. Odoo ORM Practical

Successfully practised:

### create()
Created a temporary student record:
- Name: Day 8 ORM Test
- Python Marks: 85
- Java Marks: 90
- Initial Total: 175

### search()
Retrieved existing student records using:
`env['college.student'].search([], limit=5)`

### write()
Updated Python marks from 85 to 95.

Updated total: 185.

### browse()
Retrieved the test record using its database ID.

### unlink()
Successfully deleted the temporary test record.

## 4. Interview Preparation

1. `models.Model` stores persistent records, whereas `models.TransientModel` is used for temporary records.
2. `self` represents the current recordset and provides access to the Odoo environment.
3. `search()` finds records using a domain; `browse()` creates a recordset from known IDs.
4. `@api.depends()` declares dependencies of computed fields.
5. `Many2one` links many records to one record; `Many2many` links multiple records on both sides.

## Outcome

- Understood Odoo model fundamentals.
- Practised five ORM methods.
- Verified computed fields.
- Completed five Odoo interview questions with correct answers.

**Status: Practical and interview preparation completed.**
