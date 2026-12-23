package spaceforms

import (
	"fmt"
	"math"
	"math/cmplx"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G8/metrics"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

// relation holds the numbers k of the side pairings in a b^-1 c d^-1 a^-1 b c^-1 d.
var relation = [8]int{0, 5, 2, 7, 4, 1, 6, 3}

func TestOctagonNumbers(t *testing.T) {
	R, r, side := Regular(8, math.Pi/4)
	near(t, "circumradius", R, 2.44845, 5e-6)
	near(t, "side", side, 3.05714, 5e-6)
	near(t, "side and distance of opposite sides", side, 2*r, 1e-12)
	near(t, "side by the formula", side, 2*math.Acosh(1+math.Sqrt2), 1e-12)
}

func TestRelation(t *testing.T) {
	g := Mat{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	e := Elem{A: Cyc{1}}
	for _, k := range relation {
		g = g.Mul(Pairing(k))
		e = e.Mul(Generator(k))
	}
	for i := range 3 {
		for j := range 3 {
			want := 0.0
			if i == j {
				want = 1
			}
			near(t, "relation", g[i][j], want, 1e-10)
		}
	}
	if (e != Elem{A: Cyc{1}}) && (e != Elem{A: Cyc{-1}}) {
		t.Errorf("exact relation: %v", e)
	}
	for k := range 8 {
		if e := Generator(k).Mul(Generator((k + 4) % 8)); (e != Elem{A: Cyc{1}}) {
			t.Errorf("the inverse of %d: %v", k, e)
		}
	}
}

// The exact elements and the matrices have the same trace: tr = 1 + 2 cosh l = 4 cosh^2(l/2) - 1.
func TestExact(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for range 200 {
		g, e := Pairing(0), Generator(0)
		for range 5 {
			k := r.IntN(8)
			g, e = g.Mul(Pairing(k)), e.Mul(Generator(k))
		}
		m, n := e.Trace()
		c := float64(m) + float64(n)*math.Sqrt2
		tr := g[0][0] + g[1][1] + g[2][2]
		near(t, "trace", tr/(4*c*c-1), 1, 1e-9)
		if m%2 == 0 || math.Abs(float64(m)-float64(n)*math.Sqrt2) > 1 {
			t.Errorf("m = %d, n = %d", m, n)
		}
	}
}

func TestLengths(t *testing.T) {
	list, letters := Lengths(6)
	near(t, "least length", Length(list[0]), 3.05714, 1e-5)
	for i, c := range Candidates(6) {
		if list[i] != c {
			t.Errorf("length %d: got %v, want %v", i, list[i], c)
		}
		t.Logf("m = %d, n = %d, l = %.5f, letters %d", c[0], c[1], Length(c), letters[c])
	}
}

func TestModuli(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for range 300 {
		z := complex(4*r.Float64()-2, 0.1+2*r.Float64())
		turn := cmplx.Rect(1+r.Float64(), 6*r.Float64())
		a, b := turn, z*turn
		x, y := Moduli(point(a), point(b))
		if math.Abs(x) > 0.5+1e-9 || x*x+y*y < 1-1e-9 {
			t.Fatalf("not in the domain: %g %g", x, y)
		}
		// another basis of the same lattice, by a product of matrices of SL(2, Z)
		for range 6 {
			b += complex(float64(r.IntN(7)-3), 0) * a
			a, b = b, -a
		}
		x2, y2 := Moduli(point(a), point(b))
		near(t, "x", x2, x, 1e-6)
		near(t, "y", y2, y, 1e-6)
		x3, y3 := Moduli(point(cmplx.Conj(b)), point(cmplx.Conj(a))) // the mirror image
		if math.Abs(math.Abs(x)-0.5) > 1e-6 && math.Abs(x*x+y*y-1) > 1e-6 {
			near(t, "x of the mirror image", x3, -x, 1e-6)
			near(t, "y of the mirror image", y3, y, 1e-6)
		}
	}
	x, y := Moduli(metrics.Point{4, 1}, metrics.Point{7, 4})
	near(t, "x of the example", x, 0.4, 1e-12)
	near(t, "y of the example", y, 1.8, 1e-12)
	x, y = Moduli(metrics.Point{1, 0}, metrics.Point{-0.5, math.Sqrt(3) / 2})
	near(t, "x of the hexagonal torus", x, 0.5, 1e-12)
	near(t, "y of the hexagonal torus", y, 0.866025, 1e-6)
}

func point(z complex128) metrics.Point { return metrics.Point{real(z), imag(z)} }

func TestDodecahedron(t *testing.T) {
	for _, c := range []struct {
		turn            int
		edges, vertices string
	}{
		{1, "[3 3 3 3 3 3 3 3 3 3]", "[4 4 4 4 4]"},
		{3, "[5 5 5 5 5 5]", "[20]"},
		{5, "[2 2 2 2 2 2 2 2 2 2 2 2 2 2 2]", "[2 2 2 2 2 2 2 2 2 2]"},
	} {
		e, v := Dodecahedron(c.turn)
		if fmt.Sprint(e) != c.edges || fmt.Sprint(v) != c.vertices {
			t.Errorf("turn %d/10: %v %v", c.turn, e, v)
		}
	}
	// the dihedral angle t and the inradius r of a regular dodecahedron: cos(t/2) = sin(w/2) cs(r), cos w = 1/sqrt 5
	s := math.Sin(math.Acos(1/math.Sqrt(5)) / 2)
	near(t, "angle in space", 2*math.Acos(s)*180/math.Pi, 116.565, 5e-4)
	near(t, "inradius for 120 degrees", math.Acos(0.5/s)*180/math.Pi, 18, 1e-9)
	near(t, "inradius for 72 degrees", math.Acosh(math.Cos(math.Pi/5)/s), 0.99638, 5e-6)
}
