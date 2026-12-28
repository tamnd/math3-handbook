package transfer

// A Factor is a prime p with its exponent e in a number.
type Factor struct{ P, E, Q int } // Q = p^e

// Factors returns the prime factors of n in increasing order.
func Factors(n int) (f []Factor) {
	for p := 2; n > 1; p++ {
		if n%p == 0 {
			x := Factor{P: p, Q: 1}
			for ; n%p == 0; n /= p {
				x.E, x.Q = x.E+1, x.Q*p
			}
			f = append(f, x)
		}
	}
	return f
}

// A Rule says which test removes a number from the list of the orders of
// nonabelian simple groups.
type Rule int

// The tests in the order in which the sieve uses them.
const (
	Open       Rule = iota // no test removes n
	PrimePower             // n is 1 or a prime power
	SylowThree             // some n_p must be 1
	Index                  // the subgroup N(P) has an index that is too small
	Burnside               // some Sylow subgroup lies in the center of its normalizer
	TwoPrimes              // n has only two prime divisors
)

// Candidates returns the numbers d that can be the number of the Sylow
// p-subgroups of a simple group of order n: d > 1 divides n/p^e, d is 1
// modulo p, and n divides d!/2 if small is set.
func Candidates(n int, f Factor, small bool) (c []int) {
	for d := 2; d <= n/f.Q; d++ {
		if n/f.Q%d == 0 && d%f.P == 1 && (!small || dividesHalfFactorial(n, d)) {
			c = append(c, d)
		}
	}
	return c
}

// dividesHalfFactorial reports whether n divides d!/2, for d > 1.
func dividesHalfFactorial(n, d int) bool {
	r := 1
	for i := 3; i <= d; i++ {
		r = r * i % n
	}
	return r%n == 0
}

// Central reports whether a Sylow subgroup of order p or p^2 must lie in the
// center of its normalizer N, when N has the order m.
func Central(m int, f Factor) bool {
	aut := f.P - 1 // the part of |Aut P| that is prime to p
	if f.E == 2 {
		aut *= f.P*f.P - 1
	}
	return f.E <= 2 && gcd(m/f.Q, aut) == 1
}

// Sieve returns the first test that removes n (alg:tnsf-sieve).
func Sieve(n int) Rule {
	f := Factors(n)
	if len(f) < 2 {
		return PrimePower
	}
	for _, x := range f {
		if len(Candidates(n, x, false)) == 0 {
			return SylowThree
		}
	}
	for _, x := range f {
		if len(Candidates(n, x, true)) == 0 {
			return Index
		}
	}
	for _, x := range f {
		central := true
		for _, d := range Candidates(n, x, true) {
			central = central && Central(n/d, x)
		}
		if central {
			return Burnside
		}
	}
	if len(f) == 2 {
		return TwoPrimes
	}
	return Open
}

func gcd(a, b int) int {
	for b > 0 {
		a, b = b, a%b
	}
	return a
}
