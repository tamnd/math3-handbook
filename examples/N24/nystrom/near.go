package nystrom

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N24/layers"
)

// Refine returns the values at m*len(f) equally spaced parameters of the
// trigonometric polynomial with the values f at len(f) parameters, for an even
// number of values.
func Refine(f []float64, m int) []float64 {
	N := len(f)
	c := make([]complex128, N/2+1)
	for k := range c {
		for j, v := range f {
			c[k] += complex(v/float64(N), 0) * unit(-j*k, N)
		}
	}
	out := make([]float64, m*N)
	for i := range out {
		out[i] = real(c[0]) + real(c[N/2]*unit(i*(N/2), m*N))
		for k := 1; k < N/2; k++ {
			out[i] += 2 * real(c[k]*unit(i*k, m*N))
		}
	}
	return out
}

// unit returns exp(2 pi i p/n).
func unit(p, n int) complex128 {
	return cmplx.Rect(1, 2*math.Pi*float64(p%n)/float64(n))
}

// Subtract returns the double layer potential at a point inside the curve
// close to the node j. The value phi[j] is taken out of the density, and the
// potential of the constant density 1 is -1.
func Subtract(q layers.Nodes, phi []float64, j int, x, y float64) float64 {
	rest := make([]float64, len(phi))
	for i := range phi {
		rest[i] = phi[i] - phi[j]
	}
	return q.Double(rest, x, y) - phi[j]
}

// Local returns the coefficients a_0, ..., a_p of the Taylor series around the
// point c of the function Phi for which the double layer potential of phi is
// -Re Phi.
func Local(q layers.Nodes, phi []float64, c complex128, p int) []complex128 {
	// region local
	a := make([]complex128, p+1)
	for j := range phi {
		y := complex(q.X[j], q.Y[j])
		n := complex(q.NX[j], q.NY[j])
		term := n * complex(phi[j]*q.W[j]/(2*math.Pi), 0)
		for l := range a {
			term /= y - c
			a[l] += term
		}
	}
	return a
	// endregion
}

// Sum returns the sum of a_l (z-c)^l.
func Sum(a []complex128, c, z complex128) complex128 {
	s := 0i
	for l := len(a) - 1; l >= 0; l-- {
		s = s*(z-c) + a[l]
	}
	return s
}
