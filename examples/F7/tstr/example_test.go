package tstr_test

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/stlc"
	"github.com/tamnd/math3-handbook/examples/F7/tstr"
)

func Example_card() {
	s := tstr.Model{K: 2}
	for _, src := range []string{"o→o", "(o→o)→o", "(o→o)→o→o", "o×o→o+o"} {
		fmt.Println(src, s.Card(stlc.MustType(src)))
	}
	fmt.Println((tstr.Model{K: 3}).Card(stlc.Nat()))
	// Output:
	// o→o 4
	// (o→o)→o 16
	// (o→o)→o→o 256
	// o×o→o+o 256
	// 443426488243037769948249630619149892803
}

func Example_table() {
	fmt.Print((tstr.Model{K: 2}).Table(5))
	// Output:
	//      00 10 01 11
	//   0  01 01 01 01
	//   1  00 10 01 11
	//   2  00 01 01 11
	//   3  00 10 01 11
	//   4  00 01 01 11
	//   5  00 10 01 11
}

func Example_numerals() {
	for k := 1; k <= 3; k++ {
		s := tstr.Model{K: k}
		fmt.Println(k, s.SameNumeral(1, 3), s.SameNumeral(2, 4), s.SameNumeral(2, 16), s.SameNumeral(2, 8))
	}
	// Output:
	// 1 true true true true
	// 2 true true true true
	// 3 false false false true
}

func Example_sound() {
	s := tstr.Model{K: 2}
	for _, t := range tstr.Terms {
		a, n, nf, err := s.Sound(t.G, t.M)
		if err != nil {
			panic(err)
		}
		fmt.Printf("%-9s %-17s %3d %-5s  %s\n", t.Name, a, n, tstr.Steps(n), nf)
	}
	// Output:
	// I         o → o               0 steps  λx.x
	// K         o → o → o           0 steps  λx.λy.x
	// S K I     o → o               5 steps  λz.z
	// twice f   o → o               1 step   λx.f(fx)
	// 2         (o → o) → o → o     0 steps  λf.λx.f(fx)
	// add 2 1   (o → o) → o → o     6 steps  λf.λx.f(f(fx))
	// mult 2 2  (o → o) → o → o     6 steps  λf.λx.f(f(f(fx)))
	// 2 2       (o → o) → o → o     5 steps  λx.λx'.x(x(x(xx')))
	// 2 2 2     (o → o) → o → o    24 steps  λx.λx'.x(x(x(x(x(x(x(x(x(x(x(x(x(x(x(xx')))))))))))))))
}

func env() *cic.Env {
	e, err := cic.Chapter()
	if err == nil {
		err = tstr.Choice(e)
	}
	if err != nil {
		panic(err)
	}
	return e
}

func Example_canonical() {
	r, err := tstr.Run(env(), "double 2")
	if err != nil {
		panic(err)
	}
	fmt.Println(r)
	// Output:
	// 1  δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
	// 2  ι Nat.rec, β, β  ⇒  Nat.succ ·
	// 3  ι Nat.rec  ⇒  Nat.succ ·
	// 4  no step  ⇒  Nat.succ ·
	// 5  no step  ⇒  Nat.zero
	// numeral 4
}

func Example_stuck() {
	for _, src := range []string{
		"Nat.add (choice Nat (Nonempty.intro Nat 0)) 1",
		"Nat.add 2 (choice Nat (Nonempty.intro Nat 0))",
	} {
		r, err := tstr.Run(env(), src)
		if err != nil {
			panic(err)
		}
		fmt.Println(r)
	}
	// Output:
	// 1  δ Nat.add, β, β, ι Nat.rec, β, β  ⇒  Nat.succ ·
	// 2  ι Nat.rec  ⇒  choice Nat (Nonempty.intro Nat 0)
	// stuck after 1 succ: choice blocks the reduction
	// 1  δ Nat.add, β, β  ⇒  Nat.rec.{1} (λ(_ : Nat). Nat) 2 (λ(k : Nat). λ(ih : Nat). Nat.succ ih) (choice Nat (Nonempty.intro Nat 0))
	// stuck after 0 succ: choice blocks the reduction
}

func Example_choice() {
	e := env()
	for _, l := range e.Log[len(e.Log)-4:] {
		fmt.Println(l)
	}
	_, err := tstr.Run(e, "choice Nat")
	fmt.Println(err)
	// Output:
	// inductive Nonempty : Type → Prop
	//   constructor Nonempty.intro : Π(α : Type). α → Nonempty α
	//   recursor Nonempty.rec.{0} : Π(α : Type). Π(motive : Nonempty α → Prop). (Π(a : α). motive (Nonempty.intro α a)) → Π(t : Nonempty α). motive t
	// axiom choice : Π(α : Type). Nonempty α → α
	// Nonempty Nat → Nat ≢ Nat
}

func Example_solutions() {
	for _, src := range []string{
		"double (choice Nat (Nonempty.intro Nat 1))",
		"(λ(x : Nat). 3) (choice Nat (Nonempty.intro Nat 0))",
	} {
		r, err := tstr.Run(env(), src)
		if err != nil {
			panic(err)
		}
		fmt.Println(r)
	}
	// Output:
	// 1  δ double, β, δ Nat.add, β, β  ⇒  Nat.rec.{1} (λ(_ : Nat). Nat) (choice Nat (Nonempty.intro Nat 1)) (λ(k : Nat). λ(ih : Nat). Nat.succ ih) (choice Nat (Nonempty.intro Nat 1))
	// stuck after 0 succ: choice blocks the reduction
	// 1  β  ⇒  Nat.succ ·
	// 2  no step  ⇒  Nat.succ ·
	// 3  no step  ⇒  Nat.succ ·
	// 4  no step  ⇒  Nat.zero
	// numeral 3
}
