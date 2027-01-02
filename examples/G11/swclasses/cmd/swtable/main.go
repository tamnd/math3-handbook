// Command swtable prints the classes of the real projective spaces of
// dimension at most 16, with the immersion bounds, and the dimensions of the
// rings Z/2[w1, w2] / (v_(N-1), v_N) for N at most 8, as in Section 2.9 of
// G11.
package main

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/G11/swclasses"
)

func main() {
	for n := 1; n <= 16; n++ {
		w := swclasses.Tangent(n)
		v := swclasses.Inverse(w)
		fmt.Printf("%2d  w = %-40s  dual = %-30s  no immersion in R^%d\n",
			n, swclasses.Format(w), swclasses.Format(v), swclasses.NoImmersion(n))
	}
	for N := 2; N <= 8; N++ {
		q := swclasses.QuotientDims(N)[:2*(N-2)+1]
		fmt.Printf("N = %d  ring %v  cells %v\n", N, q, swclasses.CellDims(N)[:2*(N-2)+1])
	}
}
