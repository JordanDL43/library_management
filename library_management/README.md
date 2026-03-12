# Library Management Module

## Answers to Technical Questions

### Question 1

**Difference between Char and Many2one fields**

A `Char` field stores simple text values directly in the database. It is used for short textual information such as names or titles.

A `Many2one` field creates a relationship between two models. Instead of storing text, it stores the ID of another record, allowing the system to link related data between models.

Example:

* Char: `"Clean Code"`
* Many2one: reference to a record in another model (for example `res.partner`)

---

### Question 3

**Difference between `@api.onchange` and `@api.depends`**

`@api.onchange` is executed only in the user interface when a field value changes in a form view. It modifies values dynamically in the UI but does not necessarily store them in the database.

`@api.depends` is used with computed fields and defines dependencies between fields. When one of the dependent fields changes, Odoo recalculates the computed field automatically and stores the value.

---

# Module Description

This module implements a basic library management system for handling books and their lending process.

The main model implemented is:

`library.book`

It allows creating, managing and tracking books and their lending status.

---

# Model: library.book

## Fields

### title

Type: Char
Description: Name or title of the book.

### author

Type: Char
Description: Author of the book.

### date

Type: Date
Description: Publication date of the book.

### state

Type: Selection

Possible values:

* available
* reserved
* borrowed

This field represents the current availability state of the book.

### borrowed_by

Type: Many2one (`res.partner`)
Description: Stores the person who borrowed the book.

### borrowed_date

Type: Date
Description: Date when the book was borrowed.

### library

Type: Char
Description: Name of the library or branch that lent the book.

---

# Views

The module includes:

* List view to display all books
* Form view to create and edit books

The form view also includes a button that allows changing the state of the book.

---

# State Workflow

The state of a book follows this sequence:

```
available → reserved → borrowed → available
```

Behavior:

* When a book becomes **borrowed**, the system records the borrowing date.
* When a book returns to **available**, the borrowing information is cleared.

---

# Security

A security group called **Librarian** was created.

Only users belonging to this group can use the button that changes the state of a book.

Security is implemented using:

* `res.groups`
* button access restriction through the `groups` attribute

---

# Functionality

The module allows users to:

* Create books
* Track book availability
* Reserve books
* Register borrowed books
* Store information about who borrowed the book
* Automatically track borrowing dates
* Reset lending information when the book becomes available again

---

# Technical Notes

The module uses the Odoo ORM and standard field types such as:

* `Char`
* `Date`
* `Selection`
* `Many2one`

The lending logic is implemented through a Python method that updates the state of the book and manages the associated data.
