// Package riemannmap computes the Riemann map of a plane region by the
// square root iteration of Koebe, as in N5 Chapter 10 (alg:rmt-koebe).
// The region U lies in the unit disc, contains 0 and is bounded by a
// Jordan curve. Each step takes the boundary point c nearest to 0, moves c
// to 0 by a disc automorphism, takes a square root and moves the image of 0
// back to 0. The composite maps F_n are injective holomorphic maps of U into
// the disc with F_n(0) = 0, and they converge to the Riemann map f.
package riemannmap

import (
	"math"
	"math/cmplx"
)

// Curve is a parametrization of the boundary on [0, 1), positively oriented.
type Curve func(t float64) complex128

// Koebe holds the state of the iteration. The boundary is kept as samples:
// ts[j] is the parameter of sample j and hist[j][k] is its image after k
// steps. The samples are in the cyclic order of the curve.
type Koebe struct {
	gamma  Curve
	ts     []float64
	hist   [][]complex128
	cs, ws []complex128
	deriv  complex128
	gap    float64
	maxN   int
}

// New starts the iteration with n equally spaced samples of the curve.
func New(gamma Curve, n int) *Koebe {
	k := &Koebe{gamma: gamma, deriv: 1, gap: 8 / float64(n), maxN: 64 * n}
	for j := 0; j < n; j++ {
		t := float64(j) / float64(n)
		k.ts = append(k.ts, t)
		k.hist = append(k.hist, []complex128{gamma(t)})
	}
	return k
}

// moebius is the disc automorphism z -> (z - a)/(1 - conj(a) z).
func moebius(a, z complex128) complex128 {
	return (z - a) / (1 - cmplx.Conj(a)*z)
}

// current returns the image of sample j after the steps done so far.
func (k *Koebe) current(j int) complex128 {
	h := k.hist[j]
	return h[len(h)-1]
}

// Radius returns the smallest modulus of a boundary sample, an estimate of
// the radius of the largest disc about 0 inside the image region.
func (k *Koebe) Radius() float64 {
	r := math.Inf(1)
	for j := range k.ts {
		r = math.Min(r, cmplx.Abs(k.current(j)))
	}
	return r
}

// Deriv returns F_n'(0) for the composite map F_n of the steps done so far.
func (k *Koebe) Deriv() complex128 { return k.deriv }

// Bounds returns |F_n'(0)| and |F_n'(0)|/r. By the Schwarz lemma the
// derivative |f'(0)| of the Riemann map lies between them.
func (k *Koebe) Bounds() (lo, hi float64) {
	lo = cmplx.Abs(k.deriv)
	return lo, lo / k.Radius()
}

// Boundary returns the current images of the boundary samples.
func (k *Koebe) Boundary() []complex128 {
	b := make([]complex128, len(k.ts))
	for j := range b {
		b[j] = k.current(j)
	}
	return b
}

// winding returns the winding number of the closed polygon p around a.
func winding(p []complex128, a complex128) float64 {
	s := 0.0
	for j := range p {
		s += cmplx.Phase((p[(j+1)%len(p)] - a) / (p[j] - a))
	}
	return s / (2 * math.Pi)
}

// region koebe
// Step does one step of the iteration.
func (k *Koebe) Step() {
	n := len(k.ts)
	jc, r := 0, math.Inf(1)
	for j := 0; j < n; j++ {
		if a := cmplx.Abs(k.current(j)); a < r {
			jc, r = j, a
		}
	}
	c := k.current(jc)
	// Square root along the boundary arc from c back to c, with a
	// continuous argument; the point c itself goes to 0.
	s := make([]complex128, n)
	theta := 0.0
	var prev complex128
	for i := 1; i < n; i++ {
		j := (jc + i) % n
		z := moebius(c, k.current(j))
		if i == 1 {
			theta = cmplx.Phase(z)
		} else {
			theta += cmplx.Phase(z / prev)
		}
		prev = z
		s[j] = cmplx.Rect(math.Sqrt(cmplx.Abs(z)), theta/2)
	}
	// Of the two branches keep the one whose image contains sqrt(-c).
	w := cmplx.Sqrt(-c)
	if math.Abs(winding(s, w)) < 0.5 {
		for j := range s {
			s[j] = -s[j]
		}
	}
	for j := 0; j < n; j++ {
		k.hist[j] = append(k.hist[j], moebius(w, s[j]))
	}
	k.cs = append(k.cs, c)
	k.ws = append(k.ws, w)
	k.deriv *= complex(1+r, 0) / (2 * w)
	k.refine()
}

// endregion

// replay maps the boundary point with parameter t through all steps. At
// each square root it takes the sign that keeps the image next to the image
// of one of the neighbouring samples a and b.
func (k *Koebe) replay(t float64, a, b int) []complex128 {
	z := k.gamma(t)
	h := []complex128{z}
	for i, c := range k.cs {
		w := k.ws[i]
		nb := a
		if cmplx.Abs(moebius(c, k.hist[b][i])) > cmplx.Abs(moebius(c, k.hist[a][i])) {
			nb = b
		}
		q := cmplx.Sqrt(moebius(c, z))
		z1, z2 := moebius(w, q), moebius(w, -q)
		if cmplx.Abs(z2-k.hist[nb][i+1]) < cmplx.Abs(z1-k.hist[nb][i+1]) {
			z1 = z2
		}
		z = z1
		h = append(h, z)
	}
	return h
}

// refine inserts samples where neighbouring images are far apart.
func (k *Koebe) refine() {
	for pass := 0; pass < 30 && len(k.ts) < k.maxN; pass++ {
		n := len(k.ts)
		var ts []float64
		var hist [][]complex128
		added := false
		for j := 0; j < n; j++ {
			ts = append(ts, k.ts[j])
			hist = append(hist, k.hist[j])
			jn := (j + 1) % n
			if cmplx.Abs(k.current(jn)-k.current(j)) <= k.gap || n+len(ts)-j-1 >= k.maxN {
				continue
			}
			t1 := k.ts[jn]
			if jn == 0 {
				t1++
			}
			t := (k.ts[j] + t1) / 2
			if t >= 1 {
				t--
			}
			ts = append(ts, t)
			hist = append(hist, k.replay(t, j, jn))
			added = true
		}
		k.ts, k.hist = ts, hist
		if !added {
			return
		}
	}
}
