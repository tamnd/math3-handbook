package sysf_test

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/sysf"
	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// The derivation of Section 5.2.
func ExampleCheck() {
	d, _ := sysf.Check(nil, sysf.MustParse("id [Nat] 2"))
	fmt.Print(d)
	_, err := sysf.Check(nil, sysf.MustParse("λx:∀X.X.x x"))
	fmt.Println(err)
	// Output:
	// (→E) ⊢ id [Nat] 2 : Nat
	//   (∀E) ⊢ id [Nat] : Nat → Nat
	//     (def) ⊢ id : ∀X.X → X
	//   (def) ⊢ 2 : Nat
	// (→E) x has type ∀X.X, not a function type
}

// The reduction of not true in Section 5.2.
func ExampleReduce() {
	fmt.Print(sysf.Reduce(sysf.MustParse("not true"), 100))
	// Output:
	// 0       (λb:Bool.b [Bool] (ΛX.λx:X.λy:X.y) (ΛX.λx:X.λy:X.x)) (ΛX.λx:X.λy:X.x)
	// 1   β   (ΛX.λx:X.λy:X.x) [Bool] (ΛX.λx:X.λy:X.y) (ΛX.λx:X.λy:X.x)
	// 2   β∀  (λx:Bool.λy:Bool.x) (ΛX.λx:X.λy:X.y) (ΛX.λx:X.λy:X.x)
	// 3   β   (λy:Bool.ΛX.λx:X.λy:X.y) (ΛX.λx:X.λy:X.x)
	// 4   β   ΛX.λx:X.λy:X.y
}

// The step counts of Section 5.3 and of fig:sysf-pred.
func ExampleNormalize() {
	for _, src := range []string{"add 2 3", "mul 2 3", "pred 3", "pred 0", "not true"} {
		m := sysf.MustParse(src)
		a, _ := sysf.TypeOf(m)
		b, t := sysf.Reduce(m, 10000).Count()
		n, k, _ := sysf.Normalize(m, 10000)
		fmt.Printf("%-9s %3d %3d %3d  %s\n", src, b, t, k, sysf.Value(a, n))
	}
	for n := 0; n <= 10; n++ {
		m := sysf.MustParse(fmt.Sprintf("pred %d", n))
		b, t := sysf.Reduce(m, 10000).Count()
		_, k, _ := sysf.Normalize(m, 10000)
		fmt.Print(b+t, " ", k, "; ")
	}
	fmt.Println()
	// Output:
	// add 2 3    10   3  10  5
	// mul 2 3    30   9  30  6
	// pred 3     36  23  36  2
	// pred 0      9   6   9  0
	// not true    3   1   3  false
	// 15 9; 27 16; 43 26; 59 36; 75 46; 91 56; 107 66; 123 76; 139 86; 155 96; 171 106;
}

// The free theorem of Section 5.6 for rev.
func ExampleFreeTheorem() {
	lhs, rhs, eq := sysf.FreeTheorem(sysf.MustParse("rev"))
	fmt.Println(ulc.Show(lhs))
	fmt.Println(ulc.Show(rhs), eq)
	// Output:
	// λc.λn.c(fw)(c(fv)(c(fu)n))
	// λc.λn.c(fw)(c(fv)(c(fu)n)) true
}
