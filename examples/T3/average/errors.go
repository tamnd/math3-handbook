// Package average computes the errors in the prime number theorem for arithmetic progressions for all moduli q <= Q at
// once: the largest error of each modulus, the sum of squares over the classes, the parts of Vaughan's identity on
// average over characters, and sums over the numbers p - 1. Section 11.9 of the handbook explains the methods. The sieve
// comes from the package arith, the characters from the package characters.
package average

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/pnt"
)

// A Sequence is a list of integers with weights. Main is the expected sum of all the weights.
type Sequence struct {
	N      []uint32
	Weight []float64
	Main   float64
}

// Primes returns the primes up to x with the weight 1. The expected sum is li(x).
func Primes(x int) Sequence {
	s := Sequence{Main: pnt.Li(float64(x))}
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for i, tau := range b.Tau {
			if tau == 2 {
				s.N, s.Weight = append(s.N, uint32(b.Lo+i)), append(s.Weight, 1)
			}
		}
	})
	return s
}

// PrimePowers returns the prime powers n up to x with the weight Λ(n). The expected sum is x.
func PrimePowers(x int) Sequence {
	s := Sequence{Main: float64(x)}
	arith.Blocks(x, 1<<16, func(b *arith.Block) {
		for i, v := range b.Lambda {
			if v != 0 {
				s.N, s.Weight = append(s.N, uint32(b.Lo+i)), append(s.Weight, v)
			}
		}
	})
	return s
}

// A Row describes the errors S(q, a) - Main/φ(q) for one modulus q, where S(q, a) is the sum of the weights in the
// class a and a runs over the classes prime to q.
type Row struct {
	Largest float64 // the largest absolute value of an error
	Class   int     // the first class where it occurs
	Total   float64 // the sum of the errors
	Squares float64 // the sum of the squares of the errors
}

// region table

// Errors returns the rows of the moduli q = 0, ..., Q. The row 0 is empty.
func Errors(s Sequence, Q int) []Row {
	rows := make([]Row, Q+1)
	for q := 1; q <= Q; q++ {
		sum := make([]float64, q)
		for i, n := range s.N {
			sum[n%uint32(q)] += s.Weight[i]
		}
		share := s.Main / float64(characters.Phi(q))
		for a := 1; a <= q; a++ {
			if characters.GCD(a, q) > 1 {
				continue
			}
			e := sum[a%q] - share
			if math.Abs(e) > rows[q].Largest {
				rows[q].Largest, rows[q].Class = math.Abs(e), a
			}
			rows[q].Total += e
			rows[q].Squares += e * e
		}
	}
	return rows
}

// endregion

// Sums returns the sum of the largest errors and the sum of the squares over the moduli q <= Q.
func Sums(rows []Row, Q int) (largest, squares float64) {
	for _, r := range rows[:Q+1] {
		largest += r.Largest
		squares += r.Squares
	}
	return largest, squares
}

// Reach returns the greatest Q such that the largest errors of the moduli q <= Q add up to at most limit. The second
// value is false if the rows end before the limit.
func Reach(rows []Row, limit float64) (Q int, ok bool) {
	sum := 0.0
	for q, r := range rows {
		if sum += r.Largest; sum > limit {
			return q - 1, true
		}
	}
	return len(rows) - 1, false
}
