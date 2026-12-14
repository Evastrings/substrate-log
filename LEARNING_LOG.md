# Learning Log

One line per session: date, topic, key insight, what's next. Deeper writeups live in each concept's `notes.md`.

---

**2026-08-29** — Linear algebra: row reduction
Nailed down that pivot *positions* are invariant but pivot *values* depend on the row operations used to get there. RREF needs both the forward pass (below pivots) and backward pass (above pivots) — easy to think you're done after just the forward pass.
Next: formalize free variables = unknowns − rank, then span/independence.

<!-- Add new entries above this line, most recent first -->

**2026-12-13** — Python: File Handling
json.dump() writes JSON data to a file-like object and returns None; json.load() reads JSON data from a file-like object and returns the corresponding Python object. That object could be a dictionary, list, string, number, Boolean, or None—not necessarily a dictionary.
