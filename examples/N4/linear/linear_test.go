package linear

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A1/ode"
)

var cases = []M2{
	{{1, 1}, {4, 1}},      // saddle, eigenvalues 3 and -1
	{{-2, 1}, {0, -3}},    // stable node
	{{-1, 1}, {0, -1}},    // degenerate node, a Jordan block
	{{-1, -2}, {2, -1}},   // stable focus, eigenvalues -1 +- 2i
	{{0, 1}, {-4, 0}},     // center
	{{0, 1}, {0, 0}},      // shear
	{{0.3, -5}, {7, 0.2}}, // large rotation
}

func series(a M2, t float64) M2 {
	var e, term M2
	e[0][0], e[1][1] = 1, 1
	term = e
	for k := 1; k < 60; k++ {
		var n M2
		for i := 0; i < 2; i++ {
			for j := 0; j < 2; j++ {
				n[i][j] = t / float64(k) * (term[i][0]*a[0][j] + term[i][1]*a[1][j])
			}
		}
		term = n
		for i := range e {
			for j := range e[i] {
				e[i][j] += term[i][j]
			}
		}
	}
	return e
}

func TestExpm2(t *testing.T) {
	for _, a := range cases {
		for _, s := range []float64{-1.5, -0.3, 0, 1e-9, 0.7, 2} {
			got := Expm2(a, s)
			ser := series(a, s)
			ss := ode.Expm(ode.Matrix{{a[0][0], a[0][1]}, {a[1][0], a[1][1]}}, s)
			for i := 0; i < 2; i++ {
				for j := 0; j < 2; j++ {
					scale := 1 + math.Abs(ser[i][j])
					if d := math.Abs(got[i][j] - ser[i][j]); d > 1e-11*scale {
						t.Errorf("A=%v t=%v entry %d%d: closed form %v, series %v", a, s, i, j, got[i][j], ser[i][j])
					}
					if d := math.Abs(got[i][j] - ss[i][j]); d > 1e-10*scale {
						t.Errorf("A=%v t=%v entry %d%d: closed form %v, scaling and squaring %v", a, s, i, j, got[i][j], ss[i][j])
					}
				}
			}
		}
	}
}

func TestGroup(t *testing.T) {
	a := M2{{-1, -2}, {2, -1}}
	p, q := Expm2(a, 0.4), Expm2(a, 0.9)
	r := Expm2(a, 1.3)
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			if d := math.Abs(p[i][0]*q[0][j] + p[i][1]*q[1][j] - r[i][j]); d > 1e-13 {
				t.Errorf("e^{0.4A} e^{0.9A} differs from e^{1.3A} by %g", d)
			}
		}
	}
}

func TestClassify(t *testing.T) {
	want := []struct {
		k  Kind
		st bool
	}{{Saddle, false}, {Node, true}, {DegenerateNode, true}, {Focus, true}, {Center, false}, {Degenerate, false}, {Focus, false}}
	for i, a := range cases {
		k, st := Classify(a[0][0]+a[1][1], a[0][0]*a[1][1]-a[0][1]*a[1][0], 1e-12)
		if k != want[i].k || st != want[i].st {
			t.Errorf("A=%v: got %v %v, want %v %v", a, k, st, want[i].k, want[i].st)
		}
	}
}
