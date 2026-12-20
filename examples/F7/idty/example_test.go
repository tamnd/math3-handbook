package idty_test

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/idty"
)

func env() *cic.Env {
	e, err := idty.Env()
	if err != nil {
		panic(err)
	}
	return e
}

func Example_env() {
	fmt.Println(strings.Join(env().Log, "\n"))
	// Output:
	// inductive Nat : Type
	//   constructor Nat.zero : Nat
	//   constructor Nat.succ : Nat → Nat
	//   recursor Nat.rec.{1} : Π(motive : Nat → Type). motive 0 → (Π(n : Nat). motive n → motive (Nat.succ n)) → Π(t : Nat). motive t
	// inductive Bool : Type
	//   constructor Bool.false : Bool
	//   constructor Bool.true : Bool
	//   recursor Bool.rec.{1} : Π(motive : Bool → Type). motive Bool.false → motive Bool.true → Π(t : Bool). motive t
	// inductive Id : Π(α : Type). α → α → Type
	//   constructor Id.refl : Π(α : Type). Π(x : α). Id α x x
	//   recursor Id.rec.{1} : Π(α : Type). Π(x : α). Π(motive : Π(a : α). Id α x a → Type). motive x (Id.refl α x) → Π(a : α). Π(t : Id α x a). motive a t
	// def J : Π(α : Type). Π(C : Π(x : α). Π(y : α). Id α x y → Type). (Π(x : α). C x x (Id.refl α x)) → Π(x : α). Π(y : α). Π(p : Id α x y). C x y p
	// def sym : Π(α : Type). Π(x : α). Π(y : α). Id α x y → Id α y x
	// def trans : Π(α : Type). Π(x : α). Π(y : α). Π(z : α). Id α x y → Id α y z → Id α x z
	// def ap : Π(α : Type). Π(β : Type). Π(f : α → β). Π(x : α). Π(y : α). Id α x y → Id β (f x) (f y)
	// def transport : Π(α : Type). Π(P : α → Type). Π(x : α). Π(y : α). Id α x y → P x → P y
}

func Example_laws() {
	e := env()
	for _, l := range idty.Laws {
		tr, err := idty.Check(e, l[2], l[1])
		_, by, _ := strings.Cut(tr[0], " by ")
		fmt.Printf("%-10s %v: %s\n", l[0], err == nil, by)
	}
	// Output:
	// trans_refl true: δ trans, β, β, β, β, β, β, ι Id.rec
	// refl_trans true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec
	// trans_sym  true: β, β, δ trans, β, β, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
	// sym_trans  true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ sym, β, β, β, β, ι Id.rec
	// sym_sym    true: β, β, δ sym, β, β, β, β, δ sym, β, β, β, β, ι Id.rec, ι Id.rec
	// assoc      true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ trans, β, β, β, β, β, β
	// ap_trans   true: β, β, δ trans, β, β, β, β, β, β, ι Id.rec, δ ap, β, β, β, β, β, β, δ trans, β, β, β, β, β, β, δ ap, β, β, β, β, β, β, ι Id.rec, ι Id.rec, δ ap, β, β, β, β, β, β
}

func Example_reflTrans() {
	e := env()
	tr, _ := idty.Check(e, idty.Laws[1][2], idty.Laws[1][1])
	fmt.Println(tr[0])
	_, err := idty.Check(e, "λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.refl (Id α x y) p", idty.Laws[1][1])
	fmt.Println("error:", err)
	// Output:
	// Id (Id α x x) (Id.refl α x) (Id.refl α x) ≡ (λ(z : α). λ(q : Id α x z). Id (Id α x z) (trans α x x z (Id.refl α x) q) q) x (Id.refl α x) by β, β, δ trans, β, β, β, β, β, β, ι Id.rec
	// error: Π(α : Type). Π(x : α). Π(y : α). Π(p : Id α x y). Id (Id α x y) p p ≢ Π(α : Type). Π(x : α). Π(y : α). Π(p : Id α x y). Id (Id α x y) (trans α x x y (Id.refl α x) p) p
}

func Example_uip() {
	_, err := idty.Check(env(), idty.UIPTry, idty.UIP)
	fmt.Println("error:", err)
	// Output:
	// error: in Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) q (Id.refl α x)): in Id (Id α x z) q (Id.refl α x): Id α x x ≢ Id α x z
}

func Example_transport() {
	k := cic.NewKernel(env())
	var steps []string
	r := k.Whnf(cic.P("transport Nat (λ(_ : Nat). Bool) 2 2 (Id.refl Nat 2) Bool.true"), &steps)
	fmt.Println(cic.Show(r))
	fmt.Println(strings.Join(steps, ", "))
	steps = nil
	r = k.Whnf(cic.P("trans Nat 1 1 1 (Id.refl Nat 1) (Id.refl Nat 1)"), &steps)
	fmt.Println(cic.Show(r))
	fmt.Println(strings.Join(steps, ", "))
	// Output:
	// Bool.true
	// δ transport, β, β, β, β, β, β, ι Id.rec
	// Id.refl Nat 1
	// δ trans, β, β, β, β, β, β, ι Id.rec
}

func Example_equivs() {
	names := map[string]string{"[0 1]": "id", "[1 0]": "not", "[0 0]": "const false", "[1 1]": "const true"}
	for _, f := range idty.Maps(2, 2) {
		g, h := idty.BiInvertible(f, 2, 2)
		fmt.Printf("%-11s %v left inverse %v right inverse %v\n", names[fmt.Sprint(f)], f, g, h)
	}
	for n := 0; n <= 3; n++ {
		var row []string
		for m := 0; m <= 3; m++ {
			row = append(row, fmt.Sprintf("%d/%d", len(idty.Equivs(n, m)), len(idty.Maps(n, m))))
		}
		fmt.Printf("n = %d: %s\n", n, strings.Join(row, " "))
	}
	// Output:
	// const false [0 0] left inverse false right inverse false
	// id          [0 1] left inverse true right inverse true
	// not         [1 0] left inverse true right inverse true
	// const true  [1 1] left inverse false right inverse false
	// n = 0: 1/1 0/1 0/1 0/1
	// n = 1: 0/0 1/1 0/2 0/3
	// n = 2: 0/0 0/1 2/4 0/9
	// n = 3: 0/0 0/1 0/8 6/27
}
