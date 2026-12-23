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

// region sawtooth

// SawtoothBounds returns the coefficients c_0, ..., c_D of two real
// trigonometric polynomials below and above Sawtooth. The other coefficients
// are the complex conjugates. Each polynomial is a mean of the sawtooth over an
// interval of length 1/K, cut at the degree D and moved down or up.
func SawtoothBounds(K, D int) (below, above []complex128) {
	k := float64(K)
	room := 1/(2*k) + k/(math.Pi*math.Pi*float64(D))
	below, above = []complex128{complex(-room, 0)}, []complex128{complex(room, 0)}
	for j := 1; j <= D; j++ {
		x := float64(j)
		w := complex(k/(4*math.Pi*math.Pi*x*x), 0)
		z := cmplx.Rect(1, 2*math.Pi*float64(j%K)/k)
		below = append(below, w*(z-1))
		above = append(above, w*(1-cmplx.Conj(z)))
	}
	return below, above
}

// endregion

// TrigValue returns c_0 + 2 Re(c_1 e(x) + c_2 e(2x) + ...).
func TrigValue(c []complex128, x float64) float64 {
	s := real(c[0])
	for k := 1; k < len(c); k++ {
		s += 2 * real(c[k]*cmplx.Rect(1, 2*math.Pi*float64(k)*x))
	}
	return s
}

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
