// Package recursion computes the sequences that Chapter 7 of F1 Proofs
// defines by recursion: the factorial, the Fibonacci numbers and the rows of
// Pascal's triangle. The Fibonacci numbers come twice: once by the recursion
// as written, which recomputes the same values again and again, and once by
// iteration, which keeps the last two values. A counter of calls shows the
// cost of the first way.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package recursion

// Factorial returns n! = 1 * 2 * ... * n, with 0! = 1. It overflows for
// n > 20, since 21! is more than the largest uint64.
func Factorial(n int) uint64 {
	// region factorial
	f := uint64(1) // 0! = 1
	for k := 1; k <= n; k++ {
		f *= uint64(k) // k! = k * (k-1)!
	}
	return f
	// endregion
}

// FibRec returns the Fibonacci number F_n by the recursion
// F_0 = 0, F_1 = 1, F_{n+2} = F_{n+1} + F_n, as written. It adds 1 to *calls
// at each call, so that the caller can count them.
func FibRec(n int, calls *int) uint64 {
	// region fib-rec
	*calls++
	if n < 2 {
		return uint64(n) // F_0 = 0, F_1 = 1
	}
	return FibRec(n-1, calls) + FibRec(n-2, calls)
	// endregion
}

// FibIter returns F_n by iteration: it keeps the pair (F_k, F_{k+1}) and
// moves it n times. It overflows for n > 93.
func FibIter(n int) uint64 {
	// region fib-iter
	a, b := uint64(0), uint64(1) // (F_0, F_1)
	for k := 0; k < n; k++ {
		a, b = b, a+b // (F_k, F_{k+1}) becomes (F_{k+1}, F_{k+2})
	}
	return a
	// endregion
}

// PascalRow returns the row n of Pascal's triangle, the binomial
// coefficients C(n, 0), ..., C(n, n), by Pascal's rule from the row before.
func PascalRow(n int) []uint64 {
	// region pascal
	row := []uint64{1} // row 0
	for m := 1; m <= n; m++ {
		next := make([]uint64, m+1)
		next[0], next[m] = 1, 1 // C(m, 0) = C(m, m) = 1
		for k := 1; k < m; k++ {
			next[k] = row[k-1] + row[k] // Pascal's rule
		}
		row = next
	}
	return row
	// endregion
}
