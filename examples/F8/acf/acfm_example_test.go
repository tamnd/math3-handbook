package acf_test

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F8/acf"
)

// Example_five lists the primes p < 50 for which x^5 + x is a bijection of
// F_p.
func Example_five() {
	// region five
	for p := int64(2); p < 50; p++ {
		if big.NewInt(p).ProbablyPrime(0) && acf.IsBijection([]int64{0, 1, 0, 0, 0, 1}, p) {
			fmt.Println(p)
		}
	}
	// endregion

	// Output:
	// 3
	// 5
}
