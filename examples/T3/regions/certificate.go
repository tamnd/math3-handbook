package regions

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// DerivativeBound returns a bound for |ζ'(s)| that holds for every s with Re s >= sigma >= 0, |s| <= size and
// |s - 1| >= dist. It is @eq:anzr-derivative-bound with the parameter N.
func DerivativeBound(sigma, size, dist float64, N int) float64 {
	// region derivative
	n, l := float64(N), math.Log(float64(N))
	sum := 0.0
	for k := 2.0; k < n; k++ {
		sum += math.Log(k) * math.Pow(k, -sigma)
	}
	sum += math.Pow(n, 1-sigma) * (l/dist + 1/(dist*dist))
	sum += math.Pow(n, -sigma) * l / 2
	return sum + (size+0.5)*(size+1.5)/(6*(sigma+0.5))*math.Pow(n, -sigma-0.5)
	// endregion
}

// value returns ζ(s) with an error of at most eps, for a height of at least 1.
func value(s complex128) (v complex128, eps float64) {
	v, bound := zeta.EulerMaclaurin(s, int(math.Abs(imag(s))/2)+12, 14)
	return v, bound + Round
}

// Certificate walks around the rectangle with the corners lo and hi, where 1 <= Im lo, counterclockwise. It returns the
// number of zeros of ζ inside and the number of pieces of the boundary that it used. On each piece the image lies in a
// disc without the point 0. The result ok is false if a piece would get shorter than 10^{-9}.
func Certificate(lo, hi complex128) (zeros, pieces int, ok bool) {
	// region certificate
	corner := []complex128{lo, complex(real(hi), imag(lo)), hi, complex(real(lo), imag(hi)), lo}
	angle := 0.0
	var walk func(a, b complex128) bool
	walk = func(a, b complex128) bool {
		m, r := (a+b)/2, cmplx.Abs(b-a)/2
		v, eps := value(m)
		t := math.Min(imag(a), imag(b))
		size := cmplx.Abs(m) + r
		D := DerivativeBound(math.Min(real(a), real(b)), size, t, int(size)+10)
		if cmplx.Abs(v) > D*r+3*eps { // the image of [a, b] lies in the disc about v with the radius D*r
			va, _ := value(a)
			vb, _ := value(b)
			angle += cmplx.Phase(v/va) + cmplx.Phase(vb/v)
			pieces++
			return true
		}
		return r > 1e-9 && walk(a, m) && walk(m, b)
	}
	for i := 0; i < 4; i++ {
		if !walk(corner[i], corner[i+1]) {
			return 0, pieces, false
		}
	}
	return int(math.Round(angle / (2 * math.Pi))), pieces, true
	// endregion
}
