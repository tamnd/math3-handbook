package bochner

import "math"

// Torus is the torus R^2/Z^2 with a metric, on a grid of N times N nodes. At the node k = N j + i the matrix
// ((A, B), (B, C)) is the inverse of the metric times the root of its determinant.
type Torus struct {
	N       int
	A, B, C []float64
}

// NewTorus takes the entries E, F, G of the metric.
func NewTorus(n int, metric func(x, y float64) (e, f, g float64)) Torus {
	t := Torus{n, make([]float64, n*n), make([]float64, n*n), make([]float64, n*n)}
	for j := range n {
		for i := range n {
			e, f, g := metric(float64(i)/float64(n), float64(j)/float64(n))
			r := math.Sqrt(e*g - f*f)
			t.A[n*j+i], t.B[n*j+i], t.C[n*j+i] = g/r, -f/r, e/r
		}
	}
	return t
}

// Bump is the metric of the graph of (1/2) sin^2(pi x) sin^2(pi y), as in Section 6.9.
func Bump(x, y float64) (e, f, g float64) {
	sx, cx := math.Sincos(math.Pi * x)
	sy, cy := math.Sincos(math.Pi * y)
	hx, hy := math.Pi*sx*cx*sy*sy, math.Pi*sx*sx*sy*cy
	return 1 + hx*hx, hx * hy, 1 + hy*hy
}

// Form is a 1-form on the grid: P[k] is its integral over the edge from the node k to the right, times N, and Q[k] is
// the same for the edge up.
type Form struct{ P, Q []float64 }

// Const returns a dx + b dy.
func (t Torus) Const(a, b float64) Form {
	w := t.D(make([]float64, t.N*t.N))
	for k := range w.P {
		w.P[k], w.Q[k] = a, b
	}
	return w
}

func (t Torus) next(k int) (right, up int) {
	n := t.N
	if right = k + 1; right%n == 0 {
		right -= n
	}
	return right, (k + n) % (n * n)
}

// D returns the differential of a function.
func (t Torus) D(f []float64) Form {
	w := Form{make([]float64, len(f)), make([]float64, len(f))}
	for k := range f {
		r, u := t.next(k)
		w.P[k], w.Q[k] = float64(t.N)*(f[r]-f[k]), float64(t.N)*(f[u]-f[k])
	}
	return w
}

// Curl returns the largest |dw| over the squares of the grid.
func (t Torus) Curl(w Form) float64 {
	worst := 0.0
	for k := range w.P {
		r, u := t.next(k)
		worst = max(worst, float64(t.N)*math.Abs(w.P[k]+w.Q[r]-w.P[u]-w.Q[k]))
	}
	return worst
}

// Inner returns the inner product of two forms in L^2. Each node takes the mean over the four pairs of edges at it.
func (t Torus) Inner(v, w Form) float64 {
	f := t.flux(v)
	sum := 0.0
	for k := range w.P {
		sum += f.P[k]*w.P[k] + f.Q[k]*w.Q[k]
	}
	return sum / float64(len(w.P))
}

func (t Torus) flux(w Form) Form {
	f := Form{make([]float64, len(w.P)), make([]float64, len(w.P))}
	for k := range w.P {
		r, u := t.next(k)
		// The node k has the right edge P[k] and the upper edge Q[k]. It is the right end of the edge of l
		// and the upper end of the edge of d, which are treated from their own nodes.
		f.P[k] += t.A[k] * w.P[k] / 2
		f.P[k] += t.A[r] * w.P[k] / 2
		f.Q[k] += t.C[k] * w.Q[k] / 2
		f.Q[k] += t.C[u] * w.Q[k] / 2
	}
	n := t.N
	for k := range w.P {
		l, d := k-1, k-n
		if k%n == 0 {
			l += n
		}
		if d < 0 {
			d += n * n
		}
		b := t.B[k] / 4
		p, q := b*(w.P[k]+w.P[l]), b*(w.Q[k]+w.Q[d])
		f.P[k] += q
		f.P[l] += q
		f.Q[k] += p
		f.Q[d] += p
	}
	return f
}

// Delta returns the codifferential of w times the density, at the nodes.
func (t Torus) Delta(w Form) []float64 {
	f, n := t.flux(w), float64(t.N)
	s := make([]float64, len(w.P))
	for k := range w.P {
		r, u := t.next(k)
		s[k] -= n * (f.P[k] + f.Q[k])
		s[r] += n * f.P[k]
		s[u] += n * f.Q[k]
	}
	return s
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

// region harmonic

// Harmonic returns the harmonic form w + df in the class of the closed form w,
// and the number of steps. It solves delta(df) = -delta(w) by the method of
// conjugate gradients.
func (t Torus) Harmonic(w Form, tol float64) (Form, int) {
	f := make([]float64, len(w.P))
	r := t.Delta(w)
	for i := range r {
		r[i] = -r[i]
	}
	d, rr, steps := append([]float64{}, r...), dot(r, r), 0
	for ; math.Sqrt(rr) > tol; steps++ {
		q := t.Delta(t.D(d))
		a := rr / dot(d, q)
		for i := range f {
			f[i] += a * d[i]
			r[i] -= a * q[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range d {
			d[i] = r[i] + rr/old*d[i]
		}
	}
	return t.Plus(w, 1, t.D(f)), steps
}

// endregion

// Plus returns v + c w.
func (t Torus) Plus(v Form, c float64, w Form) Form {
	s := Form{make([]float64, len(v.P)), make([]float64, len(v.P))}
	for k := range v.P {
		s.P[k], s.Q[k] = v.P[k]+c*w.P[k], v.Q[k]+c*w.Q[k]
	}
	return s
}
