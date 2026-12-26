// Package quantum has the programs of Chapter 8 of D14: a simulator for quantum circuits with real
// amplitudes, Simon's algorithm, Grover's steps and the forrelation of two functions.
package quantum

import (
	"math"
	"math/rand/v2"
)

// region gates

// State has the amplitudes of the basis states of some qubits. Qubit q is bit q of the index.
type State []float64

// Basis returns the basis state x of m qubits.
func Basis(m int, x uint64) State {
	s := make(State, 1<<m)
	s[x] = 1
	return s
}

// Hadamard applies a Hadamard gate to the qubit q.
func (s State) Hadamard(q int) {
	for x := range s {
		if y := x | 1<<q; y != x { // x has the letter 0 at the place q, and y has the letter 1
			s[x], s[y] = (s[x]+s[y])/math.Sqrt2, (s[x]-s[y])/math.Sqrt2
		}
	}
}

// Toffoli flips the qubit c in the basis states in which the qubits a and b are 1.
func (s State) Toffoli(a, b, c int) {
	for x := range s {
		if y := x | 1<<c; y != x && x>>a&1 == 1 && x>>b&1 == 1 {
			s[x], s[y] = s[y], s[x]
		}
	}
}

// Probability is the probability that a measurement of the qubit q gives 1.
func (s State) Probability(q int) float64 {
	var p float64
	for x, a := range s {
		if x>>q&1 == 1 {
			p += a * a
		}
	}
	return p
}

// endregion gates

// Norm is the length of the vector.
func (s State) Norm() float64 {
	var p float64
	for _, a := range s {
		p += a * a
	}
	return math.Sqrt(p)
}

// Query applies one question to f. It adds f(x), modulo 2 in each bit, to the qubits after the
// first n qubits, where x is the word of the first n qubits.
func (s State) Query(n int, f func(uint64) uint64) {
	for i := range s {
		if j := i ^ int(f(uint64(i)&(1<<n-1)))<<n; i < j {
			s[i], s[j] = s[j], s[i]
		}
	}
}

// Sign multiplies the amplitudes of the basis states x with f(x) true by -1.
func (s State) Sign(f func(uint64) bool) {
	for x := range s {
		if f(uint64(x)) {
			s[x] = -s[x]
		}
	}
}

// Measure returns a basis state, each with the square of its amplitude as probability.
func (s State) Measure(rng *rand.Rand) uint64 {
	u, last := rng.Float64(), 0
	for x, a := range s {
		if a != 0 {
			last = x
			if u -= a * a; u < 0 {
				break
			}
		}
	}
	return uint64(last)
}

// RandomCircuit applies g gates to the state |0...0> of m qubits and returns the state. Each gate
// is a Hadamard gate or a Toffoli gate with probability 1/2, on random qubits.
func RandomCircuit(m, g int, rng *rand.Rand) State {
	s := Basis(m, 0)
	for range g {
		q := rng.Perm(m)
		if rng.IntN(2) == 0 {
			s.Hadamard(q[0])
		} else {
			s.Toffoli(q[0], q[1], q[2])
		}
	}
	return s
}
