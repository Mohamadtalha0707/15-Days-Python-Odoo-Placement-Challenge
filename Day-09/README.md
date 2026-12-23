# Day 9 – Odoo Business Logic and Validation

## Objective
Implement server-side validation and understand Odoo business logic.

## 1. Concepts Learned

- @api.constrains()
- ValidationError
- @api.onchange()
- @api.depends()
- Model methods
- Server-side validation

## 2. Validation Implemented

In the existing college.student model:

- Student age cannot be negative.
- Python marks must be between 0 and 100.
- Java marks must be between 0 and 100.
- Email address must follow a valid format.

## 3. Practical Testing

| Test | Result |
|---|---|
| Valid student creation | Passed |
| Invalid Python marks | Rejected |
| Negative age | Rejected |
| Invalid email | Rejected |
| Invalid marks during update | Rejected |
| Temporary test record cleanup | Completed |

## 4. Interview Preparation

1. onchange provides interactive form behaviour; constrains enforces server-side validation.
2. ValidationError rejects invalid data.
3. Constraints execute when declared fields are included in create or write operations.
4. ORM validation works without the user interface.
5. ValidationError is for invalid data; UserError is for disallowed operations or actions.

## Outcome

Implemented and tested server-side validation in the existing Odoo addon.

**Status: Practical and interview preparation completed.**
