package exponential

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// Gamma is Euler's constant.
const Gamma = 0.57721566490153286061

// DivisorError returns the sum of tau(n) for n <= x minus the main term
// x log x + (2 gamma - 1) x.
func DivisorError(x int) float64 {
	y := float64(x)
	return float64(arith.DivisorSum(x)) - y*(math.Log(y)+2*Gamma-1)
}

// CircleError returns the number of integer points in the disc of radius
// sqrt x minus pi x.
func CircleError(x int) float64 {
	return float64(arith.CirclePoints(x)) - math.Pi*float64(x)
}

// Sawtooth returns {x} - 1/2.
func Sawtooth(x float64) float64 { return x - math.Floor(x) - 0.5 }

// region jackson

// Jackson returns the coefficients j_0, ..., j_{2K-2} of the kernel
// J(u) = c (sin(pi K u)/sin(pi u))^4 = j_0 + 2 (j_1 cos 2 pi u + ...), j_0 = 1.
func Jackson(K int) []float64 {
	j := make([]float64, 2*K-1)
	for k := 1 - K; k < K; k++ {
		for l := 1 - K; l < K; l++ {
			if k+l >= 0 {
				j[k+l] += float64((K - abs(k)) * (K - abs(l)))
			}
		}
	}
	for k := len(j) - 1; k >= 0; k-- {
		j[k] /= j[0]
	}
	return j
}

// Smooth returns the value at x of the sawtooth folded with J.
func Smooth(x float64, j []float64) float64 {
	s := 0.0
	for k := 1; k < len(j); k++ {
		s -= j[k] * math.Sin(2*math.Pi*float64(k)*x) / (math.Pi * float64(k))
	}
	return s
}

// Room returns the bound (5/K)(F(x) + F(x + 1/(2K))) for |Smooth - Sawtooth|,
// where F is the Fejér kernel with K terms on each side.
func Room(x float64, K int) float64 {
	return 5 / float64(K) * (fejer(x, K) + fejer(x+0.5/float64(K), K))
}

// endregion

func fejer(x float64, K int) float64 {
	x -= math.Round(x)
	if math.Abs(x) < 1e-9 {
		return float64(K)
	}
	r := math.Sin(math.Pi*float64(K)*x) / math.Sin(math.Pi*x)
	return r * r / float64(K)
}

func abs(k int) int { return max(k, -k) }

func logs(m int) float64 { return math.Log(float64(m)) }

// region kloosterman

// Kloosterman returns S(a, b; p) for a prime p. The sum is real, so it adds
// only the cosines.
func Kloosterman(a, b, p int) float64 {
	inverse := make([]int, p)
	s := 0.0
	for x := 1; x < p; x++ {
		inverse[x] = 1
		if x > 1 { // p = (p/x) x + p%x, so the inverse of x is known from that of p%x
			inverse[x] = (p - p/x) * inverse[p%x] % p
		}
		s += math.Cos(2 * math.Pi * float64((a*x+b*inverse[x])%p) / float64(p))
	}
	return s
}

// endregion

// CompleteSum returns the sum of e((a x + b y)/q) over the pairs x, y modulo q
// with xy = 1, for any q >= 1.
func CompleteSum(a, b, q int) complex128 {
	var s Sum
	for x := 0; x < q; x++ {
		for y := 0; y < q; y++ {
			if x*y%q == 1%q {
				s.Add(cmplx.Rect(1, 2*math.Pi*float64((a*x+b*y)%q)/float64(q)))
			}
		}
	}
	return s.Value()
}

// FourthMoment returns the sum of S(1, b; p)^4 over b = 1, ..., p-1.
func FourthMoment(p int) float64 {
	s := 0.0
	for b := 1; b < p; b++ {
		s += math.Pow(Kloosterman(1, b, p), 4)
	}
	return s
}
