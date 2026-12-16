package asymptotics

import (
	"fmt"
	"io"
	"math/big"
)

// Compare writes, for each n in ns, the exact value a[n] and the ratio of
// the asymptotic form exp(logForm(n)) to it.
func Compare(w io.Writer, name string, a []*big.Int, logForm func(int) float64, ns []int) {
	fmt.Fprintf(w, "%s\n", name)
	// region compare
	for _, n := range ns {
		lambda := LogBig(a[n])
		ratio := Ratio(a[n], logForm(n))
		fmt.Fprintf(w, "%5d  log a_n = %10.4f  form/a_n = %.6f\n", n, lambda, ratio)
	}
	// endregion
}
