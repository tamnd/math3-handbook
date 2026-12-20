package univ_test

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/indt"
	"github.com/tamnd/math3-handbook/examples/F7/univ"
)

func ExampleLeq() {
	ok, trace := univ.Leq(univ.MustLevel("imax u v"), univ.MustLevel("max u v"))
	fmt.Println(strings.Join(trace, "\n"))
	fmt.Println(ok)
	ok, trace = univ.Leq(univ.MustLevel("max u v"), univ.MustLevel("imax u v"))
	fmt.Println(strings.Join(trace, "\n"))
	fmt.Println(ok)
	// Output:
	// u≥1 v≥1: max(u, v) ≤ max(u, v) yes
	// u=0 v≥1: v ≤ v yes
	// u≥1 v=0: 0 ≤ u yes
	// u=0 v=0: 0 ≤ 0 yes
	// true
	// u≥1 v≥1: max(u, v) ≤ max(u, v) yes
	// u=0 v≥1: v ≤ v yes
	// u≥1 v=0: u ≤ 0 no
	// u=0 v=0: 0 ≤ 0 yes
	// false
}

func ExampleLargeElim() {
	for _, n := range univ.PropNames {
		ok, why := univ.LargeElim(indt.MustDecl(univ.Props[n]))
		fmt.Println(n, ok, why)
	}
	// Output:
	// True true one constructor, every argument a proof or an index
	// False true no constructor
	// Eq true one constructor, every argument a proof or an index
	// And true one constructor, every argument a proof or an index
	// Acc true one constructor, every argument a proof or an index
	// Or false 2 constructors
	// Exists false the argument w : α is data, not an index
	// Nonempty false the argument val : α is data, not an index
	// Ev false 2 constructors
}

func ExampleHurkens() {
	fmt.Println(strings.Join(univ.Hurkens(4000, 1000), "\n"))
	// Output:
	// λ*: paradox : Π(q : *). q (size 2553)
	// λU⁻: paradox : Π(q : Type0). q
	// λC: Π(X : *). (((X → *) → *) → X) → (X → *) → * does not fit *
	// step 1000: size 19175
	// step 2000: size 26083
	// step 3000: size 31383
	// step 4000: size 36695
	// no normal form within 4000 steps
}
