package permgroup

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func isPrime(p int) bool {
	for d := 2; d*d <= p; d++ {
		if p%d == 0 {
			return false
		}
	}
	return p > 1
}

// LongPrimes returns the primes p with n/2 < p <= n-3. For n >= 8 there is
// at least one.
func LongPrimes(n int) []int {
	var ps []int
	for p := n/2 + 1; p <= n-3; p++ {
		if isPrime(p) {
			ps = append(ps, p)
		}
	}
	return ps
}

// LongShare returns the proportion of the elements of S_n, or of A_n, that
// have a cycle of one of these lengths: the sum of 1/p (prop:prim-giant).
func LongShare(n int) float64 {
	share := 0.0
	for _, p := range LongPrimes(n) {
		share += 1 / float64(p)
	}
	return share
}

// Trials returns a number of random elements that is enough to miss A_n or
// S_n with a probability of at most eps.
func Trials(n int, eps float64) int {
	return int(math.Ceil(math.Log(1/eps) / LongShare(n)))
}

// LongCycle returns the length of a cycle of g whose length is a prime p with
// n/2 < p <= n-3, and 0 if there is none.
func LongCycle(g perm.Perm) int {
	n := len(g)
	for _, c := range g.Cycles() {
		if p := len(c); 2*p > n && p <= n-3 && isPrime(p) {
			return p
		}
	}
	return 0
}

// Giant is the random test of alg:prim-giant for a transitive group G of
// degree n >= 8. The function random gives random elements of G. The answer
// true is always right: G contains A_n. The answer false is wrong with a
// probability of at most eps.
func Giant(n int, random func() perm.Perm, eps float64) bool {
	// region giant
	for t := Trials(n, eps); t > 0; t-- {
		if LongCycle(random()) > 0 {
			return true // by the theorem of Jordan
		}
	}
	return false
	// endregion
}
