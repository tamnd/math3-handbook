package girsn

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/sysf"
	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// The universe of five terms, with the tests of the three subsets.
func ExampleUniverse() {
	var seeds []*ulc.Term
	for _, s := range []string{"(λx.x) y", "(λx.x) (λy.y)", "(λx.x x) (λy.y)", "x (λy.y)", "λx.(λy.y) x"} {
		seeds = append(seeds, ulc.P(s))
	}
	u, err := Close(seeds, 1000)
	if err != nil {
		fmt.Println(err)
		return
	}
	show := func(r []bool) string {
		var in []string
		for i, ok := range r {
			if ok {
				in = append(in, ulc.Show(u.Terms[i]))
			}
		}
		return strings.Join(in, ", ")
	}
	pass := func(s string) string {
		if s == "" {
			return "passes"
		}
		return s
	}
	fmt.Println("U:", show(u.All()))
	fmt.Println("all of U:", pass(u.Check(u.All())))
	fmt.Println("normal terms:", pass(u.Check(u.Normal())))
	least := u.Least()
	fmt.Println("least:", show(least))
	fmt.Println("least set:", pass(u.Check(least)))
	// Output:
	// U: (λx.x)y, (λx.x)(λy.y), (λx.xx)(λy.y), x(λy.y), λx.(λy.y)x, y, λy.y
	// all of U: passes
	// normal terms: CR3 fails: (λx.x)y is neutral, its reducts are in, it is not
	// least: (λx.x)y, x(λy.y), y
	// least set: passes
}

// ν of the erased m n for Church numerals, and the steps in normal order.
func ExampleLongest() {
	num := func(n int) *ulc.Term { return ulc.ToIndex(sysf.Erase(sysf.Numeral(n))) }
	fmt.Println("m n  value  ν  normal order  terms")
	for m := 1; m <= 3; m++ {
		for n := 0; n <= 3; n++ {
			if m == 3 && n == 3 {
				continue
			}
			mn := ulc.A(num(m), num(n))
			l := NewLongest(10000)
			v, err := l.Nu(mn)
			if err != nil {
				fmt.Println(err)
				return
			}
			ts, _ := ulc.Reduce(ulc.NormalOrder, mn, 1000)
			k, _ := sysf.DecodeNat(ts[len(ts)-1])
			fmt.Printf("%d %d  %5d %2d  %12d  %5d\n", m, n, k, v, len(ts)-1, l.Terms())
		}
	}
	// Output:
	// m n  value  ν  normal order  terms
	// 1 0      0  2             2      3
	// 1 1      1  2             2      3
	// 1 2      2  2             2      3
	// 1 3      3  2             2      3
	// 2 0      0  3             2      4
	// 2 1      1  4             4      6
	// 2 2      4  6             6     12
	// 2 3      9  8             8     30
	// 3 0      0  4             2      5
	// 3 1      1  6             6     13
	// 3 2      8 14            14    412
}

// The Ackermann-Péter function in System F, erased and in normal order.
func ExampleAckF() {
	a, _ := sysf.TypeOf(sysf.MustParse(Ack))
	fmt.Println("ack :", a)
	fmt.Printf("%-12s %8s %8s %8s %8s\n", "A(m,n)/steps", "n=0", "n=1", "n=2", "n=3")
	for m := 0; m <= 3; m++ {
		fmt.Printf("m=%-10d", m)
		for n := 0; n <= 3; n++ {
			v, k, ok := AckF(m, n, 100000)
			if !ok || v != AckSpec(m, n) {
				fmt.Print(" wrong")
			}
			fmt.Printf(" %8s", fmt.Sprintf("%d/%d", v, k))
		}
		fmt.Println()
	}
	// Output:
	// ack : Nat → Nat → Nat
	// A(m,n)/steps      n=0      n=1      n=2      n=3
	// m=0               1/6      2/6      3/6      4/6
	// m=1              2/10     3/13     4/16     5/19
	// m=2              3/17     5/33     7/55     9/83
	// m=3              5/37   13/191   29/881  61/3795
}
