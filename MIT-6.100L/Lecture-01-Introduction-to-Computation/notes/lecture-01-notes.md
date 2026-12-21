# Lecture 1 — Introduction to Computation

**Date completed:** <!-- fill in -->  
**Source:** MIT 6.100L, Fall 2022, Lecture 1 — https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/mit6_100l_f22_lec01.pdf

---

## 1. What a Computer Actually Is

The course opens with a definition worth sitting with: **a computer is a machine that executes algorithms.** Everything else — languages, data structures, software engineering — is built on top of that one fact.

An **algorithm** has three parts:
1. A sequence of simple steps
2. A flow of control that decides which step runs next (and whether to repeat or branch)
3. A means of determining when to stop

### Declarative vs. Imperative Knowledge
- **Declarative knowledge** is a statement of fact — *"the square root of x is the number y such that y² = x."* True, but it doesn't tell you how to find y.
- **Imperative knowledge** is a recipe — a sequence of steps that gets you to the answer, like Newton's method for approximating a square root.

A computer can only act on imperative knowledge. Declarative knowledge is what you check your answer against; imperative knowledge is what you hand to the machine.

---

## 2. Fixed-Program vs. Stored-Program Computers

This is the idea that struck me as worth sitting with longer than the slide gives it.

### Fixed-program computers
A fixed-program computer is built to execute one fixed set of algorithms, hard-wired into the hardware itself. A basic calculator is the clean modern example — it can add, subtract, multiply, and divide, and nothing else, because that behavior is wired into the circuit. You cannot teach it to do something new without physically rebuilding it.

Early electronic computers were close to this. ENIAC (1945) was originally **programmed externally** — by physically setting switches and connecting cables on plugboards. Reconfiguring it for a new problem could take up to three weeks of manual rewiring. The Harvard Mark I (1944) and Konrad Zuse's Z1 took a similar external-control approach, using punched paper tape to sequence operations rather than storing a program internally.

### Stored-program computers
The key insight — and the one the course flags explicitly — is this:

> **A program is no different from any other kind of data.**

If a program can be represented as data and stored in the same memory the machine uses for its data, the machine can run *any* algorithm without being rebuilt. The program becomes something you load, not something you wire. This single move is what separates "hardware" from "software" as distinct concepts at all — before it, there was no meaningful difference between the two.

### Where the idea actually came from
This isn't a clean single-inventor story, and the slide doesn't pretend it is either:
- The theoretical root goes back to Alan Turing's 1936 paper on computable numbers, which described a **universal machine** capable of simulating any other computing machine, given the right input — the first rigorous version of "a machine that can run any program."
- The most influential early hardware description is John von Neumann's 1945 *First Draft of a Report on the EDVAC*, which described a machine storing both instructions and data in the same memory — this is where the term **von Neumann architecture** comes from.
- The attribution is genuinely contested: Eckert and Mauchly had already largely worked out the stored-program approach through their work on ENIAC and its planned successor before discussing it with von Neumann, and his report carried only his signature — a long-standing point of dispute in computing history.
- The first machines to actually run a stored program are generally dated to **1948–1949**: the Manchester Baby (June 1948) is usually credited as the first to execute a stored program, and EDSAC at Cambridge (May 1949) as the first practical, regularly-operating one. ENIAC itself was later modified in 1948 to run in a stored-program-like mode using its function tables as a crude read-only memory.

---

## 3. Basic Machine Architecture

The course gives a simple block diagram that maps directly onto the fixed/stored distinction:

```
┌─────────────┐
│   MEMORY    │ ← stores both instructions AND data, same storage
└──────┬──────┘
       │
┌──────┴──────┐      ┌──────────────────────┐
│  CONTROL    │◄────►│  ARITHMETIC LOGIC     │
│    UNIT     │      │  UNIT (ALU)           │
│ (program    │      │  — does primitive     │
│  counter)   │      │     arithmetic/logic  │
└──────┬──────┘      └──────────────────────┘
       │
┌──────┴──────┐
│ INPUT/OUTPUT│
└─────────────┘
```

- **Memory** holds the sequence of instructions (the program) and the data it operates on, in the same address space.
- **Control unit** tracks which instruction executes next via a **program counter**, fetches it, and interprets what to do.
- **ALU** performs the primitive operations — arithmetic, comparisons, moving data.
- **Input/Output** connects the machine to the outside world.

The control unit and ALU together are what's usually meant by "CPU" in modern terms.

### Turing's primitives
The slide references Turing's result that you can compute anything using a small, fixed set of primitive operations — arithmetic and logic, simple tests, and moving data. This is the practical cash-out of the Church–Turing thesis: the complexity of real software doesn't come from needing more exotic hardware primitives, it comes from composing a tiny set of primitives in enough different ways.

---

## 4. Why This Matters Looking Forward

The stored-program principle is the specific abstraction that makes a computer *general-purpose* rather than single-purpose. It doesn't depend on silicon, transistors, or any particular physical medium — it's a statement about the relationship between a program and the memory that holds it, not about what that memory is made of.

That's the honest version of the "future of computers" thought this lecture raised for me: if a future computing substrate — neural, photonic, quantum, or something not yet named — is going to be general-purpose the way today's computers are, it will need some equivalent of this same move: a way to represent a program as data the machine can store, load, and execute, separate from the physical mechanism doing the executing. Whatever changes at the hardware level, that's the layer that has to be reinvented or preserved for the result to be a *computer* in this sense rather than a fixed-function device.

---

## 5. Aspects of a Programming Language

Four layers, in order of how errors show up:

| Layer | Question it answers | Example |
|-------|---------------------|---------|
| **Primitives** | What are the basic building blocks? | Numbers, strings, simple operators — the "words" of the language |
| **Syntax** | Is this combination of primitives structurally legal? | `"hi"*5` is syntactically valid; `"hi"5` is not |
| **Static semantics** | Does this syntactically valid program also obey the language's meaning-rules? | Some languages catch certain errors here, before running |
| **Semantics** | What does the program actually compute once it runs? | This is where it either does what you intended, or doesn't |

### Where things go wrong
1. **Syntactic errors** — common, and caught immediately by the interpreter/compiler.
2. **Static semantic errors** — some languages check for these before running; left unchecked, they can cause unpredictable behavior.
3. **No syntax or static-semantic errors, but the wrong meaning anyway** — this is the dangerous category, and it splits three ways:
   - The program crashes or stops running
   - The program runs forever (no valid termination condition was ever reached)
   - The program runs to completion and gives an answer — but the wrong one

That third failure mode is the one worth remembering: a program with no errors at all can still be wrong, because "runs without error" and "computes what I meant" are different claims.

---

## 6. First Contact With Python

- A Python program is a sequence of **definitions** and **commands**.
- Definitions are evaluated; commands are executed by the interpreter, one after another, left to right as they appear.
- Assignment (`=`) binds a name to a value stored in memory — it is not the mathematical equals sign.

```python
pi = 3.14159       # binds the name 'pi' to the value 3.14159
```

Detailed branching, strings, and more binding examples are Lecture 2 material — kept out of these notes deliberately so this lecture's scope stays accurate.

---

## Open Questions / Things to Revisit
- How exactly do modern CPUs still implement "program counter + fetch + decode + execute" under the hood, given pipelining and out-of-order execution?
- Where does the Harvard architecture (separate instruction/data memory) fit against what was just learned — why would anyone give up the stored-program unification on purpose? *(Answer likely comes later in the course or in 6.100L's architecture-adjacent material — flag for follow-up.)*
