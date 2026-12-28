package transfer

// Squarefree reports whether no square of a prime divides n.
func Squarefree(n int) bool {
	for _, f := range Factors(n) {
		if f.E > 1 {
			return false
		}
	}
	return true
}

// Holder returns the number of the groups of the squarefree order n up to
// isomorphism (thm:tnsf-holder).
func Holder(n int) int {
	sum := 0
	for d := 1; d <= n; d++ {
		if n%d != 0 {
			continue
		}
		// region holder
		term := 1
		for _, x := range Factors(n / d) {
			pc := 1 // p^c with the number c of the primes q = 1 mod p in d
			for _, y := range Factors(d) {
				if y.P%x.P == 1 {
					pc *= x.P
				}
			}
			term *= (pc - 1) / (x.P - 1)
		}
		sum += term
		// endregion
	}
	return sum
}
