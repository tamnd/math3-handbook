package multipole

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N24/abel"
	"github.com/tamnd/math3-handbook/examples/N24/layers"
	"github.com/tamnd/math3-handbook/examples/N24/nystrom"
)

func below(t *testing.T, name string, got, bound float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got) > bound {
		t.Errorf("%s: got %.3g, want at most %.3g", name, got, bound)
	}
}

// disc returns n points of the unit disc with charges between -1 and 1.
func disc(n int) (z, q []complex128, total float64) {
	r := abel.Noise{State: 1}
	for len(z) < n {
		if w := complex(r.Next(), r.Next()); cmplx.Abs(w) < 1 {
			c := r.Next()
			z, q, total = append(z, w), append(q, complex(c, 0)), total+math.Abs(c)
		}
	}
	return z, q, total
}

// exact returns the sum of q_j (Log z + Log(1 - z_j/z)) for |z| > |z_j|.
func exact(z, q []complex128, w complex128) complex128 {
	s := 0i
	for j := range z {
		s += q[j] * (cmplx.Log(w) + cmplx.Log(1-z[j]/w))
	}
	return s
}

func TestExpansion(t *testing.T) {
	z, q, total := disc(100)
	below(t, "total", total-48.8633, 1e-4)
	for p, want := range map[int]float64{2: .193, 5: 4.26e-3, 10: 1.35e-4, 20: 5.10e-8} {
		a, top := Multipole(z, q, 0, p), 0.0
		for i := range 360 {
			w := cmplx.Rect(2, math.Pi*float64(i)/180)
			top = math.Max(top, cmplx.Abs(a.Outside(0, w)-exact(z, q, w)))
		}
		below(t, "error", top/want-1, 0.01)
		below(t, "bound", top, total/float64(p+1)*math.Pow(2, -float64(p)))
	}
}

func TestTranslations(t *testing.T) {
	z, q, total := disc(60)
	const p = 24
	a := Multipole(z, q, 0, p)
	// The shifted coefficients are the coefficients of the expansion around the
	// new center, without a new error.
	c := complex(0.7, -0.4)
	b, d := a.Shift(-c), Multipole(z, q, c, p)
	for l := range b {
		below(t, "shift", cmplx.Abs(b[l]-d[l]), 1e-10*math.Pow(2, float64(l)))
	}
	// A local expansion around 4, at the distance 3 + 1 of the first center.
	loc := a.ToLocal(-4)
	ratio := 3.0
	bound := 2 * total / (float64(p+1) * (ratio - 1)) * math.Pow(ratio, -p)
	for i := range 40 {
		w := 4 + cmplx.Rect(1, 2*math.Pi*float64(i)/40)
		v, _ := loc.Inside(4, w)
		below(t, "local", cmplx.Abs(v-exact(z, q, w)), bound+1e-13)
		u, _ := loc.ShiftLocal(0.5i).Inside(4+0.5i, w)
		below(t, "shift of a local expansion", cmplx.Abs(u-v), 1e-11)
	}
}

func cloud(n int) (z, q []complex128, total float64) {
	r := abel.Noise{State: 7}
	for range n {
		w := complex((r.Next()+1)/2, (r.Next()+1)/2)
		c := r.Next()
		z, q, total = append(z, w), append(q, complex(c, 0)), total+math.Abs(c)
	}
	return z, q, total
}

func TestSum(t *testing.T) {
	c := 2*math.Sqrt2 - 1
	for _, n := range []int{1000, 4000} {
		z, q, total := cloud(n)
		v, s := Direct(z, q)
		for _, p := range []int{5, 10, 20, 30} {
			f, g, count := Sum(z, q, 0, 1, p, Levels(n, p))
			bound := 2 * total / (float64(p+1) * (c - 1)) * math.Pow(c, -float64(p))
			for i := range v {
				below(t, "sum", real(f[i]-v[i]), bound)
				if p == 30 {
					below(t, "derivative", cmplx.Abs(g[i]-s[i]), 1e-8)
				}
			}
			below(t, "far squares", float64(count.Far), 27)
			below(t, "operations", float64(count.Pairs+count.Changes*p*p), 60*float64(n*p))
		}
	}
}

func TestLists(t *testing.T) {
	near, far := NearFar(4, 6, 9)
	if len(near) != 9 || len(far) != 27 {
		t.Errorf("inner square: %d near, %d far", len(near), len(far))
	}
	near, far = NearFar(2, 0, 0)
	if len(near) != 4 || len(far) != 12 {
		t.Errorf("corner at level 2: %d near, %d far", len(near), len(far))
	}
}

// The solver of Section 5.1 with the fast sums, for N = 10000 nodes.
func TestSolver(t *testing.T) {
	const N, p, L = 10000, 30, 8
	c := layers.Ellipse(2, 1).Nodes(N)
	f := func(x, y float64) float64 { return math.Exp(x) * math.Cos(y) }
	z, b := make([]complex128, N), make([]float64, N)
	for i := range z {
		z[i], b[i] = complex(c.X[i], c.Y[i]), f(c.X[i], c.Y[i])
	}
	// region apply
	apply := func(x []float64) []float64 {
		m := make([]complex128, N)
		for j := range m {
			m[j] = complex(c.NX[j], c.NY[j]) * complex(x[j]*c.W[j]/(2*math.Pi), 0)
		}
		_, s, _ := Sum(z, m, complex(-2.1, -2.1), 4.2, p, L)
		y := make([]float64, N)
		for i := range y {
			y[i] = real(s[i]) + (c.Kernel(i, i)*c.W[i]-0.5)*x[i]
		}
		return y
	}
	phi, res := nystrom.GMRES(apply, b, 1e-12, 50)
	// endregion
	below(t, "steps", float64(len(res)-1), 7)
	below(t, "inside", c.Double(phi, .5, .3)-f(.5, .3), 1e-13)
	below(t, "near the curve", c.Double(phi, 1.9, 0)-f(1.9, 0), 1e-12)
}
