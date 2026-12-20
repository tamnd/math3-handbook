package indt

import "fmt"

// The recursor of binary trees and its two ι-rules, read off from the
// declaration.
func ExampleDecl_Recursor() {
	d := MustDecl(Chapter["Tree"])
	fmt.Println(Positive(d))
	fmt.Println(d.Minor(d.Ctors[1]))
	fmt.Println(d.Recursor())
	for _, r := range d.Iota() {
		fmt.Println(r)
	}
	// Output:
	// <nil>
	// (l : Tree α) → (a : α) → (r : Tree α) → motive l → motive r → motive (Tree.node l a r)
	// {α : Type} → {motive : Tree α → Sort u} → motive Tree.leaf → ((l : Tree α) → (a : α) → (r : Tree α) → motive l → motive r → motive (Tree.node l a r)) → (t : Tree α) → motive t
	// Tree.rec leaf node Tree.leaf ⟶ leaf
	// Tree.rec leaf node (Tree.node l a r) ⟶ node l a r (Tree.rec leaf node l) (Tree.rec leaf node r)
}

// A family: the motive of Vec takes the index, and each case gives it.
func ExampleDecl_Recursor_family() {
	d := MustDecl(Chapter["Vec"])
	fmt.Println(d.Motive())
	fmt.Println(d.Minor(d.Ctors[1]))
	// Output:
	// (a : Nat) → Vec α a → Sort u
	// (a : α) → {n : Nat} → (v : Vec α n) → motive n v → motive (n + 1) (Vec.cons a v)
}

// An argument of function type gets an induction hypothesis for each value.
func ExampleDecl_Iota() {
	d := MustDecl(Chapter["Ord"])
	fmt.Println(d.Minor(d.Ctors[2]))
	fmt.Println(d.Iota()[2])
	// Output:
	// (f : Nat → Ord) → ((a : Nat) → motive (f a)) → motive (Ord.lim f)
	// Ord.rec zero succ lim (Ord.lim f) ⟶ lim f (fun a => Ord.rec zero succ lim (f a))
}

// The first bad occurrence in four declarations that Lean rejects.
func ExamplePositive() {
	for _, n := range []string{"D", "Bad", "P", "Rose"} {
		fmt.Println(Positive(MustDecl(Chapter[n])))
	}
	fmt.Println(Positive(MustDecl("inductive T | c : (Nat → T) → (T → Nat) → T")))
	// Output:
	// D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
	// Bad.mk, argument 1 of type Bad → False: Bad occurs to the left of an arrow, in Bad
	// P.mk, argument 1 of type (P → Bool) → Bool: P occurs to the left of an arrow, in P → Bool
	// Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
	// T.c, argument 2 of type T → Nat: T occurs to the left of an arrow, in T
}

// The recursor of System T unfolding on 3, with free a and g.
func ExampleNormalize() {
	var tr []string
	nf, beta, iota, _ := Normalize(MustT("R a g 3"), 100, &tr)
	for _, s := range tr {
		fmt.Println(s)
	}
	fmt.Println(Show(nf), beta, iota)
	// Output:
	// R a g 3
	// g 2 (R a g 2)
	// g 2 (g 1 (R a g 1))
	// g 2 (g 1 (g 0 (R a g 0)))
	// g 2 (g 1 (g 0 a))
	// g 2 (g 1 (g 0 a)) 0 4
}

// The terms of the chapter, with their types, values and step counts.
func ExampleNormalize_counts() {
	for _, s := range []string{"add 2 3", "add 3 2", "mul 2 3", "mul 3 2", "pred 3", "fact 3", "fact 4", "ack 2 2", "ack 3 1"} {
		m := MustT(s)
		a, _ := TypeOf(nil, m)
		nf, beta, iota, _ := Normalize(m, 100000, nil)
		fmt.Printf("%-8s : %s = %-3s %3d β %3d ι\n", s, a, Show(nf), beta, iota)
	}
	// Output:
	// add 2 3  : N = 5     8 β   4 ι
	// add 3 2  : N = 5     6 β   3 ι
	// mul 2 3  : N = 6    26 β  13 ι
	// mul 3 2  : N = 6    22 β  11 ι
	// pred 3   : N = 2     3 β   1 ι
	// fact 3   : N = 6    47 β  24 ι
	// fact 4   : N = 24  123 β  62 ι
	// ack 2 2  : N = 7    47 β  31 ι
	// ack 3 1  : N = 13  176 β 117 ι
}
