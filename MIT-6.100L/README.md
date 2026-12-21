# MIT 6.100L — Introduction to CS and Programming Using Python

**Status:** 🟡 In Progress — Lecture 1 of ~22+ complete  
**Provider:** MIT OpenCourseWare (self-paced, free, audit)  
**Course page:** https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/  
**Textbook:** John Guttag, *Introduction to Computation and Programming Using Python*, 3rd ed. (MIT Press)

---

## What 6.100L Is

6.100L is the full-semester version of MIT's 6.100A (formerly 6.0001) — same material, slower pace, roughly twice as many lecture sessions. It has no prerequisites and is MIT's standard entry point into computer science for Course 6 (EECS) majors. The OpenCourseWare release includes lecture videos, slides, problem sets, and the course textbook.

I'm using it to formalize CS fundamentals I'd partly picked up informally while building working Python tools for the security repos — closing gaps between working code and the underlying theory rather than starting from zero.

---

## 📁 Folder Structure

```
MIT-6.100L/
├── Lecture-01-Introduction-to-Computation/   ← sequential lecture log starts here
│   ├── notes/
│   ├── resources/
│   ├── scripts/
│   └── screenshots/
├── Reference-Synthesis/                       ← written before starting the sequential log
│   ├── notes/      (recursion, OOP, data structures, Big-O)
│   ├── resources/
│   └── scripts/    (3 original practice programs)
└── README.md
```

**Why two kinds of folders exist:** `Reference-Synthesis/` was written as a broad orientation across several course topics before I started working through lectures in order. It is **not** tied to specific lecture numbers — 6.100L's slower pacing means topics like Big-O complexity don't show up until well past the midpoint of the course (lecture ~22 in this version, not an early lecture), so retroactively assigning that content to specific lecture folders would overstate precision I don't have. Going forward, each completed lecture gets its own `Lecture-NN-.../` folder, built the same way the certificate repo's `Course-NN/` folders are.

---

## 📊 Lecture Log

| Lecture | Topic | Status | Folder |
|:-------:|-------|:------:|--------|
| 1 | Introduction to Computation | ✅ Complete | [`Lecture-01-Introduction-to-Computation/`](Lecture-01-Introduction-to-Computation/) |
| 2 | Strings, Input/Output, and Branching | ⏳ Not yet | — |
| — | *(added as completed)* | | |

---

## A Note on Originality

Problem sets and finger exercises from 6.100L are not reproduced here — reproducing graded course material is unnecessary and a poor way to show understanding. `scripts/` in any folder that has one contains original practice programs written independently to exercise the same concepts, not course solutions.

---

## 🔗 Related Repositories

| Repository | Purpose |
|------------|---------|
| [secure-computing](https://github.com/Brian-otieno592/secure-computing) | Security projects, labs, research |
| [google-cybersecurity-certificate](https://github.com/Brian-otieno592/google-cybersecurity-certificate) | 8-course certificate documentation — the structural pattern this repo follows |
| [google-cybersecurity-portfolio](https://github.com/Brian-otieno592/google-cybersecurity-portfolio) | Job-application portfolio deliverables |
| [SIEM-Simulations-Log-Analysis](https://github.com/Brian-otieno592/SIEM-Simulations-Log-Analysis) | Suricata / SIEM detection lab |
