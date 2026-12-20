package cic_test

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
)

func Example_chapter() {
	e, err := cic.Chapter()
	if err != nil {
		panic(err)
	}
	fmt.Println(strings.Join(e.Log, "\n"))
	for _, d := range cic.Rejected {
		_, err := e.AddInductive(d)
		fmt.Println("rejected:", err)
	}
	// Output:
	// inductive Nat : Type
	//   constructor Nat.zero : Nat
	//   constructor Nat.succ : Nat → Nat
	//   recursor Nat.rec.{1} : Π(motive : Nat → Type). motive 0 → (Π(n : Nat). motive n → motive (Nat.succ n)) → Π(t : Nat). motive t
	// inductive Bool : Type
	//   constructor Bool.false : Bool
	//   constructor Bool.true : Bool
	//   recursor Bool.rec.{1} : Π(motive : Bool → Type). motive Bool.false → motive Bool.true → Π(t : Bool). motive t
	// inductive Eq : Π(α : Type). α → α → Prop
	//   constructor Eq.refl : Π(α : Type). Π(x : α). Eq α x x
	//   recursor Eq.rec.{0} : Π(α : Type). Π(x : α). Π(motive : Π(a : α). Eq α x a → Prop). motive x (Eq.refl α x) → Π(a : α). Π(t : Eq α x a). motive a t
	// inductive List : Type → Type
	//   constructor List.nil : Π(α : Type). List α
	//   constructor List.cons : Π(α : Type). α → List α → List α
	//   recursor List.rec.{1} : Π(α : Type). Π(motive : List α → Type). motive (List.nil α) → (Π(head : α). Π(tail : List α). motive tail → motive (List.cons α head tail)) → Π(t : List α). motive t
	// inductive Vec : Type → Nat → Type
	//   constructor Vec.nil : Π(α : Type). Vec α 0
	//   constructor Vec.cons : Π(α : Type). α → Π(n : Nat). Vec α n → Vec α (Nat.succ n)
	//   recursor Vec.rec.{1} : Π(α : Type). Π(motive : Π(a : Nat). Vec α a → Type). motive 0 (Vec.nil α) → (Π(a : α). Π(n : Nat). Π(v : Vec α n). motive n v → motive (Nat.succ n) (Vec.cons α a n v)) → Π(a : Nat). Π(t : Vec α a). motive a t
	// inductive TF : Bool → Type
	//   constructor TF.node : TF Bool.false → TF Bool.true
	//   constructor TF.nil : TF Bool.false
	//   constructor TF.cons : TF Bool.true → TF Bool.false → TF Bool.false
	//   recursor TF.rec.{1} : Π(motive : Π(a : Bool). TF a → Type). (Π(cs : TF Bool.false). motive Bool.false cs → motive Bool.true (TF.node cs)) → motive Bool.false TF.nil → (Π(t : TF Bool.true). Π(f : TF Bool.false). motive Bool.true t → motive Bool.false f → motive Bool.false (TF.cons t f)) → Π(a : Bool). Π(t : TF a). motive a t
	// def Nat.add : Nat → Nat → Nat
	// def double : Nat → Nat
	// rejected: positivity: D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
	// rejected: positivity: Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
	// rejected: Big.mk: the argument A : Type lives in Type 1, above Type
	// rejected: positivity: V.mk returns V Nat: the parameter α is replaced by Nat
}

func run(t, a string) {
	e, err := cic.Chapter()
	if err != nil {
		panic(err)
	}
	k := cic.NewKernel(e)
	err = k.Run(t, a)
	fmt.Println(strings.Join(k.Log, "\n"))
	if err != nil {
		fmt.Println("error:", err)
	}
}

func conv(a, b string) {
	e, err := cic.Chapter()
	if err != nil {
		panic(err)
	}
	var steps []string
	ok := cic.NewKernel(e).Conv(nil, cic.P(a), cic.P(b), &steps)
	fmt.Println(ok, strings.Join(steps, ", "))
}

func ExampleKernel_Run() {
	run("λ(n : Nat). Eq.refl Nat n", "Π(n : Nat). Eq Nat (Nat.add n 0) n")
	// Output:
	// Eq.refl : Π(α : Type). Π(x : α). Eq α x x
	//       Nat : Type
	//     Eq.refl Nat : Π(x : Nat). Eq Nat x x
	//   Eq.refl Nat n : Eq Nat n n
	// λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat n n
	// Π(n : Nat). Eq Nat n n ≡ Π(n : Nat). Eq Nat (Nat.add n 0) n by δ Nat.add, β, β, ι Nat.rec
	// ⊢ λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat (Nat.add n 0) n
}

func ExampleKernel_Run_refused() {
	run("λ(n : Nat). Eq.refl Nat n", "Π(n : Nat). Eq Nat (Nat.add 0 n) n")
	// Output:
	// Eq.refl : Π(α : Type). Π(x : α). Eq α x x
	//       Nat : Type
	//     Eq.refl Nat : Π(x : Nat). Eq Nat x x
	//   Eq.refl Nat n : Eq Nat n n
	// λ(n : Nat). Eq.refl Nat n : Π(n : Nat). Eq Nat n n
	// error: Π(n : Nat). Eq Nat n n ≢ Π(n : Nat). Eq Nat (Nat.add 0 n) n
}

func ExampleKernel_Run_mutual() {
	run("TF.node (TF.cons (TF.node TF.nil) TF.nil)", "TF Bool.true")
	// Output:
	// TF.node : TF Bool.false → TF Bool.true
	//       TF.cons : TF Bool.true → TF Bool.false → TF Bool.false
	//         TF.node : TF Bool.false → TF Bool.true
	//         TF.nil : TF Bool.false
	//       TF.node TF.nil : TF Bool.true
	//     TF.cons (TF.node TF.nil) : TF Bool.false → TF Bool.false
	//     TF.nil : TF Bool.false
	//   TF.cons (TF.node TF.nil) TF.nil : TF Bool.false
	// TF.node (TF.cons (TF.node TF.nil) TF.nil) : TF Bool.true
	// ⊢ TF.node (TF.cons (TF.node TF.nil) TF.nil) : TF Bool.true
}

func ExampleKernel_Conv() {
	conv("λ(m : Nat). Nat.add m 1", "Nat.succ")
	conv("double 2", "Nat.add 2 2")
	conv("double 2", "4")
	conv("Nat.add 0 1", "(λ(f : Nat → Nat). f 1) (λ(m : Nat). m)")
	// Output:
	// true η, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec
	// true δ double, β
	// true δ double, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec, β, β, ι Nat.rec
	// true β, β, δ Nat.add, β, β, ι Nat.rec, β, β, ι Nat.rec
}

func ExampleKernel_Whnf() {
	e, err := cic.Chapter()
	if err != nil {
		panic(err)
	}
	var steps []string
	r := cic.NewKernel(e).Whnf(cic.P("Nat.add 2 1"), &steps)
	fmt.Println(cic.Show(r))
	fmt.Println(strings.Join(steps, ", "))
	// Output:
	// Nat.succ (Nat.rec.{1} (λ(_ : Nat). Nat) 2 (λ(k : Nat). λ(ih : Nat). Nat.succ ih) 0)
	// δ Nat.add, β, β, ι Nat.rec, β, β
}
