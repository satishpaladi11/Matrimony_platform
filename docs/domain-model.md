# Domain Model

## Core Entities

### Profile

Represents one unique person.

A profile never gets recreated.
If the same person is uploaded again, create an Occurrence.

Relationships

Profile
├── Images (1:N)
├── Occurrences (1:N)
├── Notes (1:N)
├── Bookmarks (1:N)
└── Marriage (0:1)

---

### Image

Represents a downloaded Telegram image.

Contains:

- raw path
- processed path
- image hash
- face embedding path
- classification

Every occurrence may reference one image.

---

### Occurrence

Represents one time a profile appeared.

Example

Sunil

2024-08-10

2025-01-12

2026-07-18

Renew Count = 3

Occurrences are never deleted.

---

### Marriage

Stores marriage detection information.

Contains

- groom profile
- confidence
- marriage image
- detected date

---

### Note

Private notes.

---

### Bookmark

Bookmarked profiles.

---

## Status Flow

NEW

↓

ACTIVE

↓

RENEWED

↓

MARRIED

↓

ARCHIVED

---

## Duplicate Logic

Priority

1 Phone

2 Face

3 DOB

4 Name Similarity

5 Image Hash

---

Database never stores duplicate profiles.

Only occurrences.