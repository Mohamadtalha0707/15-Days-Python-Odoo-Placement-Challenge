# Day 10 – Odoo XML Views, Actions and Menus

## Objective
Learn how Odoo XML views, window actions and menus work together to display model records through the user interface.

## 1. Odoo XML Views

XML views define how records are displayed in Odoo.

Main types of views:

- **List View:** Displays multiple records in a table.
- **Form View:** Displays one record with its fields.
- **Search View:** Provides search fields, filters and grouping options.

## 2. Window Actions

A window action opens a model's records using the specified views.

Model used:

`ir.actions.act_window`

Important fields:

- `name`: Name of the action.
- `res_model`: Model whose records should open.
- `view_mode`: Views available to the user.
- `search_view_id`: Search view connected to the action.

Example:

```xml
<record id="action_college_student" model="ir.actions.act_window">
    <field name="name">Students</field>
    <field name="res_model">college.student</field>
    <field name="view_mode">list,form</field>
    <field name="search_view_id" ref="view_college_student_search"/>
</record>
```

## 3. Odoo Menus

Menus provide navigation to different sections of an Odoo application.

Important attributes:

- `id`: Unique external identifier.
- `name`: Menu display name.
- `parent`: Connects a submenu to its parent.
- `action`: Connects a menu to an action.
- `sequence`: Controls menu order.

Example:

```xml
<menuitem id="menu_college_student_root"
          name="College Management"
          sequence="10"/>

<menuitem id="menu_college_student"
          name="Students"
          parent="menu_college_student_root"
          action="action_college_student"
          sequence="10"/>
```

## 4. Practical Implementation

Worked with the existing `college_student_management` addon.

Verified the following:

1. College Management menu is visible.
2. Students menu opens the student list.
3. Clicking a student opens the form view.
4. Search bar and filters are visible.
5. List, form and search views work correctly.

## 5. Important Interview Questions

**Q1. Which model is used to create a window action?**

Answer: `ir.actions.act_window`

**Q2. What does `res_model` specify?**

Answer: It specifies the model whose records should open.

**Q3. What does `view_mode='list,form'` mean?**

Answer: It allows users to open records in list and form views.

**Q4. Which attribute connects a submenu to an action?**

Answer: `action`

**Q5. What is the purpose of `search_view_id`?**

Answer: It connects a search view to the window action.

## 6. Key Learnings

- XML views control how Odoo records appear.
- Window actions open model records.
- Menus provide application navigation.
- The `action` attribute connects menus to actions.
- Search views provide filters and grouping options.

## Day 10 Result

- Practical verification: Successful
- Interview quiz: 5/5
- List, form and search views: Working

**Status: Day 10 Completed – Odoo XML Views, Actions and Menus.**
