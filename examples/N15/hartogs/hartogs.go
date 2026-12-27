// Package hartogs extends functions of two complex variables from a Hartogs
// figure, computes hulls of Reinhardt domains with their volumes, and the
// Cauchy transform of the unit disc. It belongs to N15, Chapter 2.
package hartogs

import (
	"math"
	"math/cmplx"
	"sort"
)

// Func is a function of two complex variables.
type Func func(z, w complex128) complex128

// region extend

// Extend returns the sum for Cauchy's integral of f(z, .) at w.
// It uses N points on the circle of radius c around 0.
func Extend(f Func, c float64, N int, z, w complex128) complex128 {
	var sum complex128
	for k := 0; k < N; k++ {
		t := cmplx.Rect(c, 2*math.Pi*float64(k)/float64(N))
		sum += f(z, t) * t / (t - w)
	}
	return sum / complex(float64(N), 0)
}

// endregion

// Bidisc is the set of all (z, w) with |z| < R1 and |w| < R2.
type Bidisc struct{ R1, R2 float64 }

// corners returns the bidiscs that lie in no other one, with growing R1 and
// falling R2.
func corners(union []Bidisc) []Bidisc {
	s := append([]Bidisc(nil), union...)
	sort.Slice(s, func(i, j int) bool {
		if s[i].R1 != s[j].R1 {
			return s[i].R1 < s[j].R1
		}
		return s[i].R2 < s[j].R2
	})
	var out []Bidisc
	for _, b := range s {
		for len(out) > 0 && out[len(out)-1].R2 <= b.R2 {
			out = out[:len(out)-1]
		}
		out = append(out, b)
	}
	return out
}

// Volume returns the volume of a union of bidiscs with center 0.
func Volume(union []Bidisc) float64 {
	v, inner := 0.0, 0.0
	for _, b := range corners(union) {
		v += math.Pi * math.Pi * (b.R1*b.R1 - inner*inner) * b.R2 * b.R2
		inner = b.R1
	}
	return v
}

// Hull returns the corners of the least complete, logarithmically convex
// Reinhardt domain that contains the bidiscs. In the plane of log|z| and
// log|w| they are joined by segments.
func Hull(union []Bidisc) []Bidisc {
	var out []Bidisc
	for _, b := range corners(union) {
		for len(out) > 1 && !above(out[len(out)-2], out[len(out)-1], b) {
			out = out[:len(out)-1]
		}
		out = append(out, b)
	}
	return out
}

// above reports whether the corner b lies above the segment from a to c in
// the plane of the logarithms.
func above(a, b, c Bidisc) bool {
	return math.Log(b.R2/a.R2)*math.Log(c.R1/a.R1) > math.Log(c.R2/a.R2)*math.Log(b.R1/a.R1)+1e-12
}

// HullVolume returns the volume of the hull of a union of bidiscs. On the
// segment between two corners |w| < C |z|^(-m), so the volume is an integral
// of a power of |z|.
func HullVolume(union []Bidisc) float64 {
	h := Hull(union)
	v := math.Pi * math.Pi * h[0].R1 * h[0].R1 * h[0].R2 * h[0].R2
	for i := 1; i < len(h); i++ {
		a, b := h[i-1], h[i]
		m := math.Log(a.R2/b.R2) / math.Log(b.R1/a.R1)
		var in float64
		if math.Abs(m-1) < 1e-12 {
			in = math.Log(b.R1 / a.R1)
		} else {
			in = (math.Pow(b.R1/a.R1, 2-2*m) - 1) / (2 - 2*m)
		}
		v += 2 * math.Pi * math.Pi * a.R1 * a.R1 * a.R2 * a.R2 * in
	}
	return v
}

// Disc returns the Cauchy transform of the unit disc at z. In polar
// coordinates around z the factor 1/|z-t| cancels, and the length of the ray
// inside the disc remains. The sum uses N directions.
func Disc(z complex128, N int) complex128 {
	var sum complex128
	for k := 0; k < N; k++ {
		e := cmplx.Rect(1, 2*math.Pi*(float64(k)+0.5)/float64(N))
		p := z * cmplx.Conj(e)
		x, y := real(p), imag(p)
		if y*y >= 1 {
			continue
		}
		h := math.Sqrt(1 - y*y)
		length := math.Max(x+h, 0) - math.Max(x-h, 0)
		sum += complex(length, 0) * cmplx.Conj(e)
	}
	return sum * complex(2/float64(N), 0)
}

// Dbar returns the two derivatives of g with respect to the conjugates of z
// and w, by central differences with the step h.
func Dbar(g Func, z, w complex128, h float64) (complex128, complex128) {
	d := func(f func(t complex128) complex128) complex128 {
		s := complex(h, 0)
		x := f(s) - f(-s)
		y := f(1i*s) - f(-1i*s)
		return (x + 1i*y) / (4 * s)
	}
	return d(func(t complex128) complex128 { return g(z+t, w) }),
		d(func(t complex128) complex128 { return g(z, w+t) })
}
