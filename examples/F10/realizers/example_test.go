package realizers_test

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F10/realizers"
)

// The swap of a pair, and an application with no value.
func Example() {
	k, s := realizers.K, realizers.S
	pair, _ := realizers.App(realizers.Pair, k, s)
	swapped, _ := realizers.App(realizers.Swap, pair)
	want, _ := realizers.App(realizers.Pair, s, k)
	fmt.Println("swap (p k s) = p s k:", realizers.Equal(swapped, want))
	omega := realizers.Ap(s, realizers.I, realizers.I)
	_, ok := realizers.App(omega, omega)
	fmt.Println("(s i i)(s i i) has a value:", ok)
	// Output:
	// swap (p k s) = p s k: true
	// (s i i)(s i i) has a value: false
}

// One application in the graph model.
func ExampleApplyFin() {
	a := []int{realizers.CPair(1, 3), realizers.CPair(5, 7)}
	fmt.Println(a, realizers.ApplyFin(a, realizers.Of(0, 2)), realizers.ApplyFin(a, realizers.Of(0)))
	// Output: [13 85] [3 7] [3]
}
