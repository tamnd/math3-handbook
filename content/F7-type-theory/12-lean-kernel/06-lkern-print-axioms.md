---
title: "What a declaration uses"
---

F4 read the output of `#print axioms` as a fact about a proof (@fig:tac-axioms). Here we define what it computes, prove that the answer means what it seems to mean, and compute it again outside Lean, from a file that Lean writes.

## The axioms of a declaration

The command `#print axioms` is the function `CollectAxioms.collect` of the file `Lean/Util/CollectAxioms.lean`. It walks the constants that a declaration names, with these edges.

::: definition def:lkern-axiom-dependency (The axioms of a declaration)
In an environment, a declaration $d$ *uses* a constant $c$ if $c$ occurs in the type of $d$. It also uses $c$ if $d$ is a definition, a theorem or an opaque constant and $c$ occurs in its value, or if $d$ is an inductive type and $c$ is one of its constructors. A recursor uses only the constants of its type, and the four constants of quotients use nothing. The **axioms of a declaration** $d$, written $D(d)$, are the axioms reached from $d$ by a chain of zero or more uses.
:::

::: lean def:lkern-axiom-dependency
:::

::: proposition prop:lkern-print-axioms (What #print axioms prints) {lean="none: the statement is about the output of a command, which a statement in Lean cannot express"}
For a declaration $d$ of the environment, `#print axioms d` prints the names of $D(d)$, sorted by the order `Name.lt`, in the form `'d' depends on axioms: [a, b, c]`, or `'d' does not depend on any axioms` if $D(d)$ is empty.
:::

::: proof
The function `collect` visits a constant at most once. For each constant it reads the kind of its declaration and visits the constants of the type, of the value for `defnInfo`, `thmInfo` and `opaqueInfo`, and the constructors for `inductInfo`. For `ctorInfo` and `recInfo` it visits the type only, and for `quotInfo` nothing. These are the uses of @def:lkern-axiom-dependency. An axiom adds its own name to a set. When the visit of a constant ends, its set is added to the set of the constant that called it. So the set of $d$ at the end holds every axiom reached from $d$, and no other name. Before it visits the uses of a constant, `collect` marks it with an empty list, so a cycle, such as an inductive type and its constructors, stops instead of looping. The set is sorted by `Name.lt` and printed. Constants of earlier files are looked up in a table that was computed in the same way when those files were compiled.
:::

The order `Name.lt` puts a name with fewer parts first, and compares names with equal numbers of parts from the left. So the line of F4 reads `[propext, Classical.choice, Quot.sound]`.

::: theorem thm:lkern-axiom-closure (The axioms of a declaration are enough) {lean="none: this library has only the closure of the set of constants, not the claim that the kernel accepts the smaller environment"}
Let $E$ be an environment that the kernel accepts, and $d$ a declaration of $E$. Remove from $E$ every declaration $e$ with $D(e) \not\subseteq D(d)$, and call the result $E'$. Then $d$ is in $E'$, and the kernel accepts $E'$, with its declarations in the order of $E$. So $d$ is a theorem of Lean with the axioms $D(d)$ and no other.
:::

::: proof
Since $D(d) \subseteq D(d)$, the declaration $d$ is in $E'$. If $e$ uses $c$, then $D(c) \subseteq D(e)$, since a chain from $c$ is a chain from $e$; so if $e$ is in $E'$, then $c$ is in $E'$. A recursor $R$ of an inductive type $I$ is in $E'$ if $I$ is. Its type names $I$ and, in its minor premises, the constructors of $I$ and the constants of their types, and all of these are used by $I$ or by its constructors. Let $K$ be the constants that the kernel brings in by its own code: `Nat`, `Nat.zero`, `Nat.succ`, `String`, `String.ofList`, `Char`, `Char.ofNat`, `List`, `List.nil`, `List.cons`, `Bool`, `Bool.true`, `Bool.false` and `Eq`. In Lean 4.36.0, `#print axioms` gives no axiom for each of them, so $D(k) = \emptyset$ and $K$ is in $E'$. The operations of @prop:lkern-nat-literals are not in $K$, since the kernel computes with one only where the term names it: `Nat.land`, `Nat.lor` and `Nat.xor` depend on `propext`.

Now check $E'$ in order, and let $e$ be its next declaration. The check of $e$ in $E$ consulted only declarations before $e$, and we show that it consulted only declarations of $E'$. It infers types, puts terms in weak head normal form and compares them (@def:lkern-defeq), starting from the type and value of $e$. Each step introduces only constants of three kinds. The first are the constants of the type or the value of a constant already present (by inference or a δ-step). The second are the constants of the rule of a recursor already present and of the constructor it meets (by an ι-step). The third are constants of $K$ (by a literal, the arithmetic of @prop:lkern-nat-literals, step 2 of @def:lkern-defeq, or the quotient rule). By induction on the steps, each constant is in $E'$. A declaration of $E'$ has the same type and value as in $E$, so each step gives the same answer, and the check of $e$ succeeds in $E'$ as it did in $E$.
:::

The theorem is the reason that `#print axioms` can be trusted as a list: an axiom outside the list could be deleted, with the proof still accepted. It does not say that each axiom of the list is needed: `Classical.em` lists `Quot.sound` only because `funext` is proved from it. @fig:lkern-axioms shows the closure for three theorems of Mathlib.

::: figure fig:lkern-axioms {fig=f7-lkern-axioms width=1.0}
The axioms of three theorems of Mathlib, computed by `#print axioms` in math3-lean, with one chain of uses for each axiom. `Nat.Prime.two_le` uses `propext` through a lemma of `simp`. `Nat.gcd_comm` uses `Quot.sound` too, through the equation lemma of `Nat.gcd` and `funext`. `Nat.exists_infinite_primes` uses all three, and `Classical.choice` comes through `Classical.propDecidable`.
:::

The handbook tests this for each of its ties: the `checkaxioms` step of math3-lean reads the output of `#print axioms` and fails on a name outside the three (@prop:m3l-axioms-check).

## The export format

The tool `lean4export` writes the environment of a Lean file to a text file, one JSON object a line. Each name, universe level and expression gets a number, and a later line refers to it by that number, so a term that occurs many times is written once. A line `"in"` adds a name, `"il"` a level and `"ie"` an expression, one of the constructors of @def:lkern-expression with numbers in place of its parts. Other lines add declarations: `axiom`, `def`, `thm`, `opaque`, `quot`, or `inductive` with its constructors and recursors. @fig:lkern-export puts lines beside the term they encode.

::: figure fig:lkern-export {fig=f7-lkern-export width=1.0}
The last lines of the export of the definition `twice` beside the tree of its value $\lambda f.\,\lambda x.\,f\,(f\,x)$. The lines 9 to 14 of the table of expressions build the tree bottom up: two de Bruijn indices, two applications and two λ-terms, each referring to earlier numbers. The line `def` names the type 8 and the value 14, with the height 1.
:::

We wrote the Lean file `Tiny.lean` with the prelude off: the axioms `N`, `z`, `s`, `P` and `p0`, the definitions `twice` and `two` of @fig:lkern-lazy, and two theorems. The `leanexport` of Lean 4.36.0, which is `lean4export` 3.1.0, writes its export in 60 lines.

::: algorithm alg:lkern-export (Reading an export) {lean="none: the algorithm parses export files in JSON, and no such parser is written in Lean"}
Input: an export file. Output: the environment it describes, or the first bad line.

1. Start three tables, with the number 0 for the empty name and for the level zero.
2. For each line, parse the JSON object.
3. If it has the field `in`, `il` or `ie`, build the name, level or expression from the numbers in it, and store it under the number in that field. Each of these numbers must be in its table already.
4. Otherwise it is a declaration: build it from the tables, check that its name is new, and add it to the environment, in the order of the file.
:::

```go file=examples/F7/lkern/export.go region=lkern-read
// Read reads an export in the format of lean4export 3.1, one JSON object
// a line, in which each line refers only to numbers of earlier lines.
func Read(r io.Reader) (*Env, error) {
    rd := &reader{
        names:  map[int]Name{0: {}},
        levels: map[int]*Level{0: {Op: "zero"}},
        exprs:  map[int]Expr{},
        env:    &Env{ByName: map[string]*Decl{}},
    }
    sc := bufio.NewScanner(r)
    sc.Buffer(make([]byte, 1<<20), 1<<26)
    for sc.Scan() {
        rd.env.Lines++
        line := strings.TrimSpace(sc.Text())
        if line == "" {
            continue
        }
        var o rec
        if err := json.Unmarshal([]byte(line), &o); err != nil {
            return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
        }
        if err := rd.line(o); err != nil {
            return nil, fmt.Errorf("line %d: %v", rd.env.Lines, err)
        }
    }
    return rd.env, sc.Err()
}
```

The steps 3 and 4 are the function `line`. A line that refers to a number not yet defined stops the reader, so the file cannot hold a cycle. On `Tiny.lean` the reader finds the nine declarations in the order of dependencies, with `P` and `p0` before `s`.

::: algorithm alg:lkern-axioms (The axioms of each declaration) {lean="none: the algorithm uses the method of Tarjan on the graph of uses, which is long to write in Lean"}
Input: an environment. Output: $D(d)$ for each declaration $d$, in the form of `#print axioms`.

1. Build the graph of uses of @def:lkern-axiom-dependency, with the function `Deps` below.
2. Find its strongly connected components by Tarjan's method, so that each component is finished after the components it uses.
3. For each component, in that order, take the union of the axioms in it and of the sets of the components it uses, and give this set to each member.
4. Sort each set by `Name.lt` and print it as `#print axioms` does.
:::

```go file=examples/F7/lkern/axioms.go region=lkern-deps
// Deps gives the constants that the declaration d uses, as #print axioms
// follows them.
func Deps(d *Decl) []Name {
    var out []Name
    add := func(n Name) { out = append(out, n) }
    if d.Kind != Quot {
        Consts(d.Type, add)
    }
    switch d.Kind {
    case Def, Thm, Opaque:
        Consts(d.Value, add)
    case Inductive:
        out = append(out, d.Ctors...)
    }
    return out
}
```

On the export of `Tiny.lean`, the command `lkern -axioms tiny.ndjson` prints

```text
read 60 lines, 9 declarations
'N' depends on axioms: [N]
'z' depends on axioms: [N, z]
'P' depends on axioms: [N, P]
'p0' depends on axioms: [N, P, p0, z]
's' depends on axioms: [N, s]
'twice' depends on axioms: [N]
'two' depends on axioms: [N, s, z]
'two_eq' depends on axioms: [N, P, s, z]
'lets' depends on axioms: [N, P, s, z]
```

and `#print axioms` in Lean prints the same nine lines. We also exported a file that uses `Classical.em`, `Nat.add_comm`, `funext` and `native_decide`, in 13,637 lines. On it the program agrees with `#print axioms` on each of the 397 declarations whose names a command can write.

## Independent checkers

An **independent checker** is a program that reads an export and checks each declaration in it again, with its own code for the rules of @sec:lkern-checking. It shares no code with the kernel of Lean, so a bug in the kernel passes only if the checker has the same bug. The reference manual of Lean lists these [@leanreference2026]:

- `con-leche`, written in Lean, and `con-ron`, written in Rust, which the manual calls verified kernels. The help text of `con-leche` states its theorem `ConLeche.no_proof_of_False`: an environment it accepts has no constant of type `False`;
- `nanoda`, by Chris Bailey, written in Rust;
- `lean4lean`, the kernel of Lean written again in Lean by Carneiro, with parts verified against a specification of the type theory [@carneiro2024].

The directory `bin` of the toolchain of Lean 4.36.0 holds all four, and also `leanchecker`, which replays the files of a project in the kernel of Lean itself.

We ran `con-leche`, `con-ron` and `nanoda` on the export of `Classical.em`, `Nat.add_comm`, `funext`, `propext` and `Quot.sound` with all their dependencies, 3,981 lines. `con-leche` and `con-ron` each accepted 126 declarations: 69 definitions, 37 theorems, 3 axioms and 17 inductive types. `nanoda` checked 166 with no type error, since it also counts the 19 constructors, 17 recursors and 4 constants of quotients. `lean4lean` refused the files of Lean 4.36.0 with an incompatible header. On `Tiny.lean`, `con-leche` and `con-ron` refused the axiom `N` as an axiom that is not standard.

::: algorithm alg:lkern-check (Checking an export in the kernel of Chapter 9) {lean="none: the algorithm needs the reader of export files, alg:lkern-export, which is not written in Lean"}
Input: an environment read by @alg:lkern-export. Output: a trace of the check of each declaration, or the first declaration that is not accepted or not in the fragment.

1. For each declaration $d$, in order, stop if $d$ has universe parameters or is not an axiom, a definition, a theorem or an opaque constant.
2. Translate the type of $d$ to a term of Chapter 9: indices become names, `forallE` and `lam` become Π and λ, and `letE x A v b` becomes the β-redex $(\lambda x{:}A.\,b)\,v$. A literal or a projection stops the replay.
3. If $d$ is an axiom, check that its type is a type and add it.
4. Otherwise translate the value, check it against the type with the kernel of Chapter 9, log the trace, and add $d$ as a definition, or as an axiom if it is opaque.
:::

```go file=examples/F7/lkern/check.go region=lkern-check
val, err := Translate(d.Value, used)
if err != nil {
    return log, fmt.Errorf("%s: %v", name, err)
}
k := cic.NewKernel(env)
if err := k.Run(cic.Show(val), cic.Show(ty)); err != nil {
    return log, fmt.Errorf("%s %s rejected: %v", d.Kind, name, err)
}
log = append(log, fmt.Sprintf("%s %s : %s", d.Kind, name, cic.Show(ty)))
for _, l := range k.Log {
    log = append(log, "  "+l)
}
```

On `Tiny.lean`, the command `lkern -check tiny.ndjson` prints, after the axioms and the two definitions,

```text
theorem two_eq : P (s (s z)) → P two
  λ(h : P (s (s z))). h : P (s (s z)) → P (s (s z))
  P (s (s z)) → P (s (s z)) ≡ P (s (s z)) → P two by δ two, δ twice, β, β
  ⊢ λ(h : P (s (s z))). h : P (s (s z)) → P two
theorem lets : P ((λ(y : N). s y) (s z)) → P two
  λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z))
  P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z)) ≡ P ((λ(y : N). s y) (s z)) → P two by β, δ two, δ twice, β, β
  ⊢ λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P two
all declarations checked
```

The theorems are checked by conversion, with the steps of the left panel of @fig:lkern-lazy. Step 2 is stricter than Lean: it reads a `let` as a β-redex. So it refuses a value that needs the definition of its variable to be well typed, as in the example of @sec:lkern-checking. The theorem `lets` has no such `let`, and passes with one more β-step.

::: check chk:lkern-print-axioms
1. Why does `twice` depend on the axiom `N`, though its value uses no axiom?
2. What does @thm:lkern-axiom-closure say about a theorem for which `#print axioms` prints no axiom?
:::
