package quantum

import (
	"math"
	"math/bits"
)

// region grover

// Grover returns the probability of the marked word after t steps of Grover's algorithm for the
// 2^n words of n bits.
func Grover(n, t int, marked uint64) float64 {
	psi := Basis(n, 0)
	all := func() {
		for q := range n {
			psi.Hadamard(q)
		}
	}
	all()
	for range t {
		psi.Sign(func(x uint64) bool { return x == marked }) // the question
		all()
		psi.Sign(func(x uint64) bool { return x != 0 })
		all()
	}
	return psi[marked] * psi[marked]
}

// endregion grover

// Forrelation is the sum of f(x) (-1)^(x.y) g(y) over all x and y, divided by 2^(3n/2), for two
// functions with the values 1 and -1 on the words of n bits.
func Forrelation(n int, f, g []int) float64 {
	sum := 0
	for x := range f {
		for y := range g {
			sum += f[x] * g[y] * (1 - bits.OnesCount(uint(x&y))%2*2)
		}
	}
	return float64(sum) / math.Pow(2, 1.5*float64(n))
}

// ForrelationTest returns the probability of the result 0 in the test with one question to f and
// one question to g. Qubit n is the control qubit.
func ForrelationTest(n int, f, g []int) float64 {
	psi := Basis(n+1, 0)
	for q := range n + 1 {
		psi.Hadamard(q)
	}
	psi.Sign(func(x uint64) bool { return x>>n == 0 && f[x] < 0 })
	psi.Sign(func(x uint64) bool { return x>>n == 1 && g[x&(1<<n-1)] < 0 })
	for q := range n { // the controlled Hadamard gates act on the half with control 0
		psi[:1<<n].Hadamard(q)
	}
	psi.Hadamard(n)
	return 1 - psi.Probability(n)
}
