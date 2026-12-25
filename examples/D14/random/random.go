// Package random has the programs of D14, Chapter 5: Freivalds' test of a matrix product, the exact error of a
// majority vote, identity testing with a random point and a random modulus, and the largest other eigenvalue of
// the Gabber-Galil graph by the power method.
package random

import (
	"math"
	"math/big"
	"math/rand/v2"
)

// Matrix is a square matrix of integers.
type Matrix [][]int64

// Apply is the product of the matrix and the vector r. It makes n*n multiplications.
func (a Matrix) Apply(r []int64) []int64 {
	v := make([]int64, len(a))
	for i, row := range a {
		for j, x := range row {
			v[i] += x * r[j]
		}
	}
	return v
}

// region freivalds

// Agree says if A(Br) = Cr. If AB = C, then it is true for each vector r.
func Agree(a, b, c Matrix, r []int64) bool {
	left, right := a.Apply(b.Apply(r)), c.Apply(r)
	for i := range left {
		if left[i] != right[i] {
			return false
		}
	}
	return true
}

// Freivalds makes k tests with random vectors of zeros and ones.
func Freivalds(a, b, c Matrix, k int, rng *rand.Rand) bool {
	r := make([]int64, len(a))
	for range k {
		for j := range r {
			r[j] = rng.Int64N(2)
		}
		if !Agree(a, b, c, r) {
			return false
		}
	}
	return true
}

// endregion freivalds

// region vote

// VoteError is the exact probability that at least half of k independent runs are
// wrong, if each run is wrong with probability p.
func VoteError(k int, p *big.Rat) *big.Rat {
	q := new(big.Rat).Sub(big.NewRat(1, 1), p)
	sum := new(big.Rat)
	for i := (k + 1) / 2; i <= k; i++ {
		term := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k), int64(i)))
		term.Mul(term, power(p, i))
		sum.Add(sum, term.Mul(term, power(q, k-i)))
	}
	return sum
}

// endregion vote

func power(x *big.Rat, k int) *big.Rat {
	e := big.NewInt(int64(k))
	num, den := new(big.Int).Exp(x.Num(), e, nil), new(big.Int).Exp(x.Denom(), e, nil)
	return new(big.Rat).SetFrac(num, den)
}

// VoteBound is Hoeffding's bound for VoteError if p < 1/2.
func VoteBound(k int, p float64) float64 {
	return math.Exp(-2 * float64(k) * (0.5 - p) * (0.5 - p))
}

// Gate is one gate of an arithmetic circuit. Op 'x' is the variable with the number I, op '1' the constant 1,
// and '+', '-' and '*' work on the values of the earlier gates I and J.
type Gate struct {
	Op   byte
	I, J int
}

// Circuit is a list of gates. Its value is the value of the last gate.
type Circuit []Gate

// region identity

// Value is the value of the circuit at the point a modulo k.
func (c Circuit) Value(a []*big.Int, k *big.Int) *big.Int {
	v := make([]*big.Int, len(c))
	for i, g := range c {
		v[i] = new(big.Int)
		switch g.Op {
		case 'x':
			v[i].Set(a[g.I])
		case '1':
			v[i].SetInt64(1)
		case '+':
			v[i].Add(v[g.I], v[g.J])
		case '-':
			v[i].Sub(v[g.I], v[g.J])
		case '*':
			v[i].Mul(v[g.I], v[g.J])
		}
		v[i].Mod(v[i], k)
	}
	return v[len(c)-1]
}

// IsZero makes 8(s+2) rounds. It is true for each circuit of the zero polynomial,
// and false with probability at least 1/2 for each other circuit.
func (c Circuit) IsZero(vars int, rng *rand.Rand) bool {
	s := len(c)
	a := make([]*big.Int, vars)
	for range 8 * (s + 2) {
		for j := range a {
			a[j] = randomBits(s+1, rng)
		}
		k := randomBits(2*s+4, rng)
		if c.Value(a, k.Add(k, big.NewInt(1))).Sign() != 0 {
			return false
		}
	}
	return true
}

// endregion identity

// randomBits is a uniform integer from 0 to 2^t - 1.
func randomBits(t int, rng *rand.Rand) *big.Int {
	x := new(big.Int)
	for range t {
		x.Lsh(x, 1).SetBit(x, 0, uint(rng.IntN(2)))
	}
	return x
}

// Neighbours has the eight neighbours of the vertex (x, y) of the Gabber-Galil graph on pairs modulo n.
func Neighbours(x, y, n int) [8][2]int {
	m := func(a int) int { return ((a % n) + n) % n }
	return [8][2]int{
		{m(x + 2*y), y}, {m(x - 2*y), y}, {m(x + 2*y + 1), y}, {m(x - 2*y - 1), y},
		{x, m(y + 2*x)}, {x, m(y - 2*x)}, {x, m(y + 2*x + 1)}, {x, m(y - 2*x - 1)},
	}
}

// region eigenvalue

// OtherEigenvalue is the largest absolute value of an eigenvalue of the Gabber-Galil
// graph other than the first. It multiplies a vector with the sum 0 by the matrix.
func OtherEigenvalue(n, steps int, rng *rand.Rand) float64 {
	f, length := make([]float64, n*n), 0.0
	for i := range f {
		f[i] = rng.Float64()
	}
	for range steps {
		mean := 0.0
		for _, x := range f {
			mean += x / float64(n*n)
		}
		norm := 0.0
		for i := range f {
			f[i] -= mean
			norm += f[i] * f[i]
		}
		g := make([]float64, n*n)
		for i := range g {
			for _, w := range Neighbours(i/n, i%n, n) {
				g[i] += f[w[0]*n+w[1]] / math.Sqrt(norm)
			}
		}
		length = 0
		for _, x := range g {
			length += x * x
		}
		f = g
	}
	return math.Sqrt(length)
}

// endregion eigenvalue
