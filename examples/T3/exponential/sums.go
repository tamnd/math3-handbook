package exponential

import (
	"math"
	"math/cmplx"
	"sort"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// A Sum adds complex numbers and keeps the digits that each addition loses
// (the method of Kahan and Neumaier, for the two parts).
type Sum struct{ re, im, lostRe, lostIm float64 }

// Add adds z to the sum.
func (s *Sum) Add(z complex128) {
	s.re, s.lostRe = twoSum(s.re, real(z), s.lostRe)
	s.im, s.lostIm = twoSum(s.im, imag(z), s.lostIm)
}

// Value returns the sum with the lost digits.
func (s *Sum) Value() complex128 { return complex(s.re+s.lostRe, s.im+s.lostIm) }

// region sum

func twoSum(a, b, lost float64) (sum, newLost float64) {
	sum = a + b
	if math.Abs(a) >= math.Abs(b) {
		return sum, lost + ((a - sum) + b)
	}
	return sum, lost + ((b - sum) + a)
}

// endregion

// Linear returns the sum of e(n a) for n <= N.
func Linear(N int, a Angle) complex128 {
	var s Sum
	for n := 1; n <= N; n++ {
		s.Add((Angle(n) * a).E())
	}
	return s.Value()
}

// Quadratic returns the sum of e(n^2 a) for n <= N.
func Quadratic(N int, a Angle) complex128 {
	var s Sum
	for n := 1; n <= N; n++ {
		s.Add((Angle(n) * Angle(n) * a).E())
	}
	return s.Value()
}

// Powers returns the sum of e(n^k a) for n <= N.
func Powers(N, k int, a Angle) complex128 {
	var s Sum
	for n := 1; n <= N; n++ {
		x := a
		for range k {
			x *= Angle(n)
		}
		s.Add(x.E())
	}
	return s.Value()
}

// The primes of PrimeSum come from a sieve in blocks, so the memory is
// O(sqrt N) and one block.

// region prime-sum

// PrimeSum returns the sum of log p * e(p a) over the primes p <= N.
func PrimeSum(N int, a Angle) complex128 {
	var s Sum
	arith.Blocks(N, 1<<16, func(b *arith.Block) {
		for i := range b.Mu {
			if n := b.Lo + i; b.Omega[i] == 1 && b.Mu[i] == -1 { // n is a prime
				s.Add(complex(b.Lambda[i], 0) * (Angle(n) * a).E())
			}
		}
	})
	return s.Value()
}

// endregion

// MangoldtSum returns the sum of Lambda(n) e(n a) for n <= N.
func MangoldtSum(N int, a Angle) complex128 {
	var s Sum
	arith.Blocks(N, 1<<16, func(b *arith.Block) {
		for i, l := range b.Lambda {
			if l != 0 {
				s.Add(complex(l, 0) * (Angle(b.Lo+i) * a).E())
			}
		}
	})
	return s.Value()
}

// MinimaSum returns the sum of min(X, 1/(2 ||m a + b||)) for m = 1, ..., M.
func MinimaSum(M int, X float64, a, b Angle) float64 {
	s := 0.0
	for m := 1; m <= M; m++ {
		s += math.Min(X, 1/(2*(Angle(m)*a+b).Norm()))
	}
	return s
}

// TermCap returns the bound min(N, 1/(2 ||a||)) for a sum of N terms e(n a).
func TermCap(N int, a Angle) float64 {
	return math.Min(float64(N), 1/(2*a.Norm()))
}

// Discrepancy returns the largest difference, over all intervals in [0, 1),
// of the share of the points in the interval and its length. It sorts xs.
func Discrepancy(xs []float64) float64 {
	sort.Float64s(xs)
	n := float64(len(xs))
	lo, hi := math.Inf(1), math.Inf(-1)
	for i, x := range xs {
		d := float64(i+1)/n - x
		lo, hi = math.Min(lo, d), math.Max(hi, d)
	}
	return 1/n + hi - lo
}

// PrimePoints returns the fractional parts of p a for the primes p <= N.
func PrimePoints(N int, a Angle) []float64 {
	var xs []float64
	for _, p := range arith.Primes(N) {
		x := (Angle(p) * a).Turns()
		xs = append(xs, x-math.Floor(x))
	}
	return xs
}

// PowerBlock returns the sum of n^(-it) for N < n <= M.
func PowerBlock(N, M int, t float64) complex128 {
	var s Sum
	for n := N + 1; n <= M; n++ {
		s.Add(cmplx.Rect(1, -t*math.Log(float64(n))))
	}
	return s.Value()
}

// SecondBound is the bound of the second derivative test, for at most N terms
// and a second derivative between l and h*l.
func SecondBound(N, l, h float64) float64 { return 3*h*N*math.Sqrt(l) + 6/math.Sqrt(l) }

// ThirdBound is the bound of the third derivative test.
func ThirdBound(N, l, h float64) float64 {
	c := math.Pow(l, 1.0/6)
	return 5*math.Sqrt(h)*N*c + 7*math.Sqrt(N)/c
}
