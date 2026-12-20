package lkern_test

import (
	"fmt"
	"os"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/lkern"
)

func tiny() *lkern.Env {
	f, err := os.Open("testdata/tiny.ndjson")
	if err != nil {
		panic(err)
	}
	defer f.Close()
	e, err := lkern.Read(f)
	if err != nil {
		panic(err)
	}
	return e
}

func Example_read() {
	e := tiny()
	fmt.Println(e.Lines, "lines")
	for _, d := range e.Decls {
		fmt.Println(strings.TrimSpace(fmt.Sprint(d.Kind, " ", d.Name, " ", d.Hint)))
	}
	d, _ := e.Find("twice")
	fmt.Print(lkern.Tree(d.Value))
	// Output:
	// 60 lines
	// axiom N
	// axiom z
	// axiom P
	// axiom p0
	// axiom s
	// def twice regular 1
	// def two regular 2
	// theorem two_eq
	// theorem lets
	// lam f
	//   forallE a._@._internal._hyg.0
	//     const N []
	//     const N []
	//   lam x
	//     const N []
	//     app
	//       bvar 1
	//       app
	//         bvar 1
	//         bvar 0
}

func Example_axioms() {
	e := tiny()
	axs := lkern.Axioms(e)
	for _, d := range e.Decls {
		fmt.Println(lkern.PrintAxioms(d.Name.String(), axs[d.Name.String()]))
	}
	// Output:
	// 'N' depends on axioms: [N]
	// 'z' depends on axioms: [N, z]
	// 'P' depends on axioms: [N, P]
	// 'p0' depends on axioms: [N, P, p0, z]
	// 's' depends on axioms: [N, s]
	// 'twice' depends on axioms: [N]
	// 'two' depends on axioms: [N, s, z]
	// 'two_eq' depends on axioms: [N, P, s, z]
	// 'lets' depends on axioms: [N, P, s, z]
}

func Example_check() {
	log, err := lkern.Check(tiny())
	fmt.Println(strings.Join(log, "\n"))
	fmt.Println(err)
	// Output:
	// axiom N : Type
	// axiom z : N
	// axiom P : N → Prop
	// axiom p0 : P z
	// axiom s : N → N
	// def twice : (N → N) → N → N
	//         f x : N
	//       f (f x) : N
	//     λ(x : N). f (f x) : N → N
	//   λ(f : N → N). λ(x : N). f (f x) : (N → N) → N → N
	//   ⊢ λ(f : N → N). λ(x : N). f (f x) : (N → N) → N → N
	// def two : N
	//       twice : (N → N) → N → N
	//       s : N → N
	//     twice s : N → N
	//     z : N
	//   twice s z : N
	//   ⊢ twice s z : N
	// theorem two_eq : P (s (s z)) → P two
	//   λ(h : P (s (s z))). h : P (s (s z)) → P (s (s z))
	//   P (s (s z)) → P (s (s z)) ≡ P (s (s z)) → P two by δ two, δ twice, β, β
	//   ⊢ λ(h : P (s (s z))). h : P (s (s z)) → P two
	// theorem lets : P ((λ(y : N). s y) (s z)) → P two
	//   λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z))
	//   P ((λ(y : N). s y) (s z)) → P ((λ(y : N). s y) (s z)) ≡ P ((λ(y : N). s y) (s z)) → P two by β, δ two, δ twice, β, β
	//   ⊢ λ(h : P ((λ(y : N). s y) (s z))). h : P ((λ(y : N). s y) (s z)) → P two
	// <nil>
}
