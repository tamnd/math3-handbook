package ode

import (
	"math"
	"testing"
)

func near(a, b Matrix, tol float64) bool {
	for i := range a {
		for j := range a[i] {
			if math.Abs(a[i][j]-b[i][j]) > tol*math.Max(1, math.Abs(b[i][j])) {
				return false
			}
		}
	}
	return true
}

func TestExpmExamples(t *testing.T) {
	// a diagonal matrix
	d := Expm(Matrix{{1, 0}, {0, -2}}, 1.5)
	if !near(d, Matrix{{math.Exp(1.5), 0}, {0, math.Exp(-3)}}, 1e-14) {
		t.Errorf("e^{tD} = %v", d)
	}
	// N^2 = 0, so e^{tN} = I + tN
	n := Expm(Matrix{{0, 1}, {0, 0}}, 3)
	if !near(n, Matrix{{1, 3}, {0, 1}}, 1e-15) {
		t.Errorf("e^{tN} = %v", n)
	}
	// e^{tJ} is the rotation by t
	for _, s := range []float64{0.3, math.Pi / 2, 2, 10} {
		r := Expm(Matrix{{0, -1}, {1, 0}}, s)
		c, sn := math.Cos(s), math.Sin(s)
		if !near(r, Matrix{{c, -sn}, {sn, c}}, 1e-13) {
			t.Errorf("e^{%vJ} = %v", s, r)
		}
	}
	// the saddle of Section 9.4: e^{tA} = P e^{tD} P^{-1}
	a := Matrix{{1, 1}, {4, 1}}
	for _, s := range []float64{-1, 0.5, 1, 2} {
		e3, e1 := math.Exp(3*s), math.Exp(-s)
		want := Matrix{{(e3 + e1) / 2, (e3 - e1) / 4}, {e3 - e1, (e3 + e1) / 2}}
		if !near(Expm(a, s), want, 1e-13) {
			t.Errorf("e^{%vA} = %v, want %v", s, Expm(a, s), want)
		}
	}
	// lambda I + N: e^{tA} = e^{lambda t}(I + tN)
	j := Expm(Matrix{{-1, 1}, {0, -1}}, 2)
	if !near(j, Matrix{{math.Exp(-2), 2 * math.Exp(-2)}, {0, math.Exp(-2)}}, 1e-14) {
		t.Errorf("e^{2(-I+N)} = %v", j)
	}
}

// e^{A+B} differs from e^A e^B for A = [[0,1],[0,0]], B = [[0,0],[1,0]].
func TestExpNotAdditive(t *testing.T) {
	a, b := Matrix{{0, 1}, {0, 0}}, Matrix{{0, 0}, {1, 0}}
	ab := mul(Expm(a, 1), Expm(b, 1))
	if !near(ab, Matrix{{2, 1}, {1, 1}}, 1e-15) {
		t.Errorf("e^A e^B = %v", ab)
	}
	sum := Expm(Matrix{{0, 1}, {1, 0}}, 1)
	ch, sh := math.Cosh(1), math.Sinh(1)
	if !near(sum, Matrix{{ch, sh}, {sh, ch}}, 1e-13) {
		t.Errorf("e^{A+B} = %v", sum)
	}
}

// Euler's method on the center x' = Jx multiplies the length by
// sqrt(1 + h^2) at each step, while the exact steps keep it.
func TestEulerCenter(t *testing.T) {
	j := Matrix{{0, -1}, {1, 0}}
	h, n := 0.25, 25
	eu := Euler(j, []float64{1, 0}, h, n)
	ex := Exact(j, []float64{1, 0}, h, n)
	for k := range n + 1 {
		le := math.Hypot(eu[k][0], eu[k][1])
		if math.Abs(le-math.Pow(1+h*h, float64(k)/2)) > 1e-12 {
			t.Errorf("Euler step %d has length %v", k, le)
		}
		if math.Abs(math.Hypot(ex[k][0], ex[k][1])-1) > 1e-12 {
			t.Errorf("exact step %d has length %v", k, math.Hypot(ex[k][0], ex[k][1]))
		}
	}
	if le := math.Hypot(eu[n][0], eu[n][1]); math.Abs(le-2.1336) > 1e-4 {
		t.Errorf("after %d Euler steps the length is %v", n, le)
	}
}
