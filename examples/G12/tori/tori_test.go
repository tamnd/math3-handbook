package tori

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
	"github.com/tamnd/math3-handbook/examples/G12/haar"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func shift(n int) [][]float64 {
	q := make([][]float64, n)
	for i := range q {
		q[i] = make([]float64, n)
		q[i][(i+n-1)%n] = 1
	}
	return q
}

func distance(a, b [][]float64) float64 {
	var s float64
	for i := range a {
		for j := range a[i] {
			s = math.Max(s, math.Abs(a[i][j]-b[i][j]))
		}
	}
	return s
}

func randomRotation(r *rand.Rand, m int) [][]float64 {
	q := haar.RandomOrthogonal(r, m)
	if haar.Determinant(q) < 0 {
		for j := range q[0] {
			q[0][j] = -q[0][j]
		}
	}
	return q
}

func TestShift(t *testing.T) {
	_, a, err := TorusForm(shift(5))
	if err != nil || len(a) != 2 {
		t.Fatal(a, err)
	}
	near(t, "first angle", a[0], 144*math.Pi/180, 1e-12)
	near(t, "second angle", a[1], 72*math.Pi/180, 1e-12)
	_, a, _ = TorusForm(shift(7))
	for k := 1; k <= 3; k++ {
		near(t, "7-cycle", a[3-k], 2*math.Pi*float64(k)/7, 1e-12)
	}
}

func TestTorusForm(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	form := func(q [][]float64) []float64 {
		p, a, err := TorusForm(q)
		if err != nil {
			t.Fatal(err)
		}
		if d := haar.Defect(p); d > 1e-12 {
			t.Errorf("P is not orthogonal: %v", d)
		}
		near(t, "det P", haar.Determinant(p), 1, 1e-12)
		if d := distance(q, Rotation(p, a)); d > 1e-12 {
			t.Errorf("size %d, angles %v: error %v", len(q), a, d)
		}
		return a
	}
	for m := 1; m <= 8; m++ {
		for k := 0; k < 100; k++ {
			form(randomRotation(r, m))
		}
	}
	// equal and special angles, in a random basis
	for _, want := range [][]float64{{math.Pi / 2, math.Pi / 2}, {math.Pi / 2, -math.Pi / 2}, {math.Pi, math.Pi}, {math.Pi, 0}, {0, 0}, {math.Pi, 1}, {1, -1}} {
		for m := 4; m <= 5; m++ {
			a := form(Rotation(randomRotation(r, m), want))
			near(t, "angle 1", a[0], want[0], 1e-7)
			last := want[1]
			if m == 5 || want[0] == math.Pi { // then both signs are the same class
				last, a[1] = math.Abs(last), math.Abs(a[1])
			}
			near(t, "angle 2", a[1], last, 1e-7)
		}
	}
}

func TestUnitary(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	w := cmplx.Exp(2i * math.Pi / 3)
	corners := [3][3]float64{{0, 0, 0}, {2, 2, -4}, {4, -2, -2}}
	for k := 0; k < 3; k++ {
		z := cmplx.Pow(w, complex(float64(k), 0))
		u := cmat.Zero(3, 3)
		for i := range u {
			u[i][i] = z
		}
		_, a, err := UnitaryForm(u)
		if err != nil {
			t.Fatal(err)
		}
		// move the angles off the cut at 0
		for i := range a {
			if math.Abs(a[i]) < 1e-9 {
				a[i] = 0
			}
		}
		for i, x := range Alcove(a) {
			near(t, "corner", x, corners[k][i]*math.Pi/3, 1e-9)
		}
	}
	for k := 0; k < 200; k++ {
		a := []float64{r.NormFloat64() * 5, r.NormFloat64() * 5, r.NormFloat64() * 5, 0}
		a[3] = -a[0] - a[1] - a[2]
		b := Alcove(a)
		near(t, "sum", b[0]+b[1]+b[2]+b[3], 0, 1e-12)
		if b[0] < b[1] || b[1] < b[2] || b[2] < b[3] || b[3] < b[0]-2*math.Pi {
			t.Errorf("order: %v", b)
		}
		var s, u complex128
		for i := range a {
			s += cmplx.Exp(complex(0, a[i]))
			u += cmplx.Exp(complex(0, b[i]))
		}
		near(t, "trace", cmplx.Abs(s-u), 0, 1e-12)
	}
}

func TestMaximalTorus(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, c := range classical {
		for try := 0; try < 3; try++ {
			torus, err := MaximalTorus(r, c.basis)
			if err != nil {
				t.Fatal(c.name, err)
			}
			if len(torus.H) != c.rank || len(torus.Roots) != c.roots {
				t.Errorf("%s: rank %d, %d roots", c.name, len(torus.H), len(torus.Roots))
			}
			if len(c.basis) != c.rank+c.roots {
				t.Errorf("%s: dimension %d", c.name, len(c.basis))
			}
			if w := torus.WeylOrder(); w != c.weyl {
				t.Errorf("%s: |W| = %d, want %d", c.name, w, c.weyl)
			}
			for _, a := range torus.Roots {
				for _, b := range torus.Roots {
					x := Integer(a, b)
					near(t, "integer", x, math.Round(x), 1e-8)
				}
			}
		}
	}
}

func TestBases(t *testing.T) {
	for _, c := range classical {
		for i, a := range c.basis {
			for j, b := range c.basis {
				want := 0.0
				if i == j {
					want = 1
				}
				near(t, c.name, inner(a, b), want, 1e-12)
			}
		}
	}
}

// For angles near 0 or pi the eigenvalues of Q+Q^T are close together. Then
// the error grows, but P stays orthogonal.
func TestSmallAngles(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	worst := 0.0
	for k := 1; k <= 15; k++ {
		small := math.Pow(10, float64(-k))
		for try := 0; try < 100; try++ {
			for _, a := range [][]float64{{1, small}, {math.Pi - small, small}, {3 * small, small}} {
				q := Rotation(randomRotation(r, 5), a)
				p, b, err := TorusForm(q)
				if err != nil {
					t.Fatal(err)
				}
				if d := haar.Defect(p); d > 1e-12 {
					t.Errorf("angles %v: P is not orthogonal: %v", a, d)
				}
				worst = math.Max(worst, distance(q, Rotation(p, b)))
			}
		}
	}
	t.Logf("largest error %.1e", worst)
	if worst > 2e-7 {
		t.Errorf("error %v", worst)
	}
}
