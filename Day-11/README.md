# Day 11 – Odoo Security: ACLs and Record Rules

## Objective
Understand and implement security in Odoo using Access Control Lists (ACLs), security groups, and record rules.

## 1. Security Groups
Created two custom security groups:
- College Student Staff
- College Student Manager

## 2. Access Control Lists (ACLs)
Configured `security/ir.model.access.csv`.

| Group | Read | Write | Create | Delete |
|---|---|---|---|---|
| Staff | Yes | No | No | No |
| Manager | Yes | Yes | Yes | Yes |

ACLs were configured for:
- College Students
- College Departments
- College Courses

## 3. Record Rules
Implemented a department-based record rule in `security/record_rules.xml`.

Domain:
```python
[('department_id', '=', user.college_department_id.id)]
```

Staff members can only view students belonging to their assigned department.

## 4. User Department Assignment
Extended `res.users` with a Many2one field:

```python
college_department_id = fields.Many2one(
    "college.department",
    string="College Department"
)
```

## 5. Practical Testing

### Staff User
- Assigned department: Computer Science
- Visible students: Rahul Patil and Mehfuj Jamadar
- Read access: Allowed
- Write access: Denied
- Create access: Denied
- Delete access: Denied

### Manager User
- Read access: Allowed
- Write access: Allowed
- Create access: Allowed
- Delete access: Allowed

## 6. Interview Questions

**Q1. What is an ACL in Odoo?**

An ACL defines whether a user group can read, write, create, or delete records of a model.

**Q2. What is a record rule?**

A record rule restricts which records a user can access based on a domain condition.

**Q3. What is the difference between ACLs and record rules?**

ACLs control model-level permissions, while record rules control record-level access.

**Q4. Can a record rule grant access denied by an ACL?**

No. Record rules cannot grant permissions that ACLs deny.

**Q5. What is `ir.model.access.csv`?**

It is the CSV file used to configure model-level access permissions.

**Q6. What does `user` represent in a record rule?**

It represents the currently logged-in user.

## 7. Key Learnings
- Created custom security groups.
- Configured model-level permissions.
- Implemented department-based record rules.
- Extended the Odoo user model.
- Tested Staff and Manager access permissions.

## Result
Successfully implemented and verified Odoo security using ACLs and record rules. Staff users have read-only access to students in their assigned department, while Managers have full CRUD access.
