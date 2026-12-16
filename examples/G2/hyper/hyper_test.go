package hyper

import (
	"math"
	"math/rand"
	"testing"
)

const tol = 1e-12

func near(a, b float64) bool { return math.Abs(a-b) <= tol*math.Max(1, math.Abs(b)) }

func matNear(a, b Mat, eps float64) bool {
	for i := range 3 {
		for j := range 3 {
			if math.Abs(a[i][j]-b[i][j]) > eps {
				return false
			}
		}
	}
	return true
}

func randPoint(r *rand.Rand) Vec { return Point(2*r.Float64()-1, 2*r.Float64()-1) }

// randIsometry returns a random element of O+(2,1) and its determinant.
func randIsometry(r *rand.Rand) Mat {
	a := Mul(Rotation(6*r.Float64()), Mul(Boost(0.1+1.5*r.Float64()), Rotation(6*r.Float64())))
	if r.Intn(2) == 0 {
		a = Mul(a, Reflection(Vec{0, 1, 0}))
	}
	return a
}

func TestDist(t *testing.T) {
	p := Vec{math.Sinh(1), 0, math.Cosh(1)}
	if d := Dist(Origin, p); !near(d, 1) {
		t.Fatalf("Dist = %v, want 1", d)
	}
	if d := Dist(p, p); d != 0 {
		t.Fatalf("Dist(p, p) = %v", d)
	}
	r := rand.New(rand.NewSource(1))
	for range 1000 {
		x, y, z := randPoint(r), randPoint(r), randPoint(r)
		if Dist(x, z) > Dist(x, y)+Dist(y, z)+tol {
			t.Fatal("triangle inequality fails")
		}
		if Form(x, y) > 0 {
			t.Fatal("two points with <x, y> > 0")
		}
	}
}

func TestReflection(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for range 1000 {
		x, y := randPoint(r), randPoint(r)
		n := Bisector(x, y)
		m := Reflection(n)
		if !InGroup(m, 1e-12) {
			t.Fatal("reflection not in O+(2,1)")
		}
		if !near(m.Det(), -1) {
			t.Fatalf("det = %v", m.Det())
		}
		if !matNear(Mul(m, m), Identity(), 1e-12) {
			t.Fatal("reflection is not an involution")
		}
		mx := m.Apply(x)
		for i := range 3 {
			if math.Abs(mx[i]-y[i]) > 1e-12 {
				t.Fatalf("reflection sends %v to %v, want %v", x, mx, y)
			}
		}
	}
}

func TestLine(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for range 1000 {
		x, y := randPoint(r), randPoint(r)
		n := Line(x, y)
		if !near(Form(n, n), 1) || math.Abs(Form(n, x)) > 1e-12 || math.Abs(Form(n, y)) > 1e-12 {
			t.Fatalf("bad normal %v", n)
		}
		// The reflection in the line fixes x and y.
		if Dist(Reflection(n).Apply(x), x) > 1e-6 {
			t.Fatal("reflection moves a point of its line")
		}
	}
}

func TestClassify(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for range 200 {
		g := Mul(Rotation(6*r.Float64()), Boost(r.Float64()))
		var gi Mat // the inverse of g is J g^T J
		for i := range 3 {
			for j := range 3 {
				s := 1.0
				if (i == 2) != (j == 2) {
					s = -1
				}
				gi[i][j] = s * g[j][i]
			}
		}
		conj := func(a Mat) Mat { return Mul(g, Mul(a, gi)) }
		cases := []struct {
			a    Mat
			want Kind
		}{
			{Identity(), IdentityKind},
			{Rotation(0.1 + 3*r.Float64()), EllipticKind},
			{Parabolic(0.2 + r.Float64()), ParabolicKind},
			{Boost(0.2 + r.Float64()), HyperbolicKind},
			{Reflection(Vec{1, 0, 0}), ReversingKind},
		}
		for _, c := range cases {
			if k := Classify(conj(c.a), 1e-12); k != c.want {
				t.Fatalf("Classify = %v, want %v", k, c.want)
			}
		}
	}
	if !InGroup(Parabolic(0.7), tol) || !InGroup(Boost(0.7), tol) {
		t.Fatal("generators not in O+(2,1)")
	}
	f := Parabolic(0.7).Apply(Vec{-1, 0, 1})
	if !near(f[0], -1) || !near(f[1], 0) || !near(f[2], 1) {
		t.Fatalf("parabolic moves its ideal point: %v", f)
	}
}

func TestDecompose(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for range 1000 {
		a := randIsometry(r)
		ns := Decompose(a, 1e-14)
		if len(ns) > 3 {
			t.Fatalf("%d reflections", len(ns))
		}
		p := Identity()
		for _, n := range ns {
			p = Mul(p, Reflection(n))
		}
		if !matNear(p, a, 1e-12) {
			t.Fatalf("product %v, want %v", p, a)
		}
	}
	if len(Decompose(Identity(), 1e-12)) != 0 {
		t.Fatal("identity needs no reflection")
	}
}

func TestSolve(t *testing.T) {
	// The triangle with a vertex at the origin, sides b and c along two rays.
	r := rand.New(rand.NewSource(6))
	for range 1000 {
		b, c, alpha := 2*r.Float64()+0.01, 2*r.Float64()+0.01, 0.05+3*r.Float64()
		p := Origin
		q := Boost(c).Apply(Origin)
		s := Mul(Rotation(alpha), Boost(b)).Apply(Origin)
		a := Dist(q, s)
		al, be, ga := Solve(a, b, c)
		if math.Abs(al-alpha) > 1e-12 || math.Abs(al-Angle(p, q, s)) > 1e-12 {
			t.Fatalf("alpha = %v, want %v", al, alpha)
		}
		if math.Abs(be-Angle(q, s, p)) > 1e-7 || math.Abs(ga-Angle(s, p, q)) > 1e-7 {
			t.Fatal("beta or gamma wrong")
		}
		if al+be+ga >= math.Pi {
			t.Fatal("angle sum not below pi")
		}
		ls := []float64{math.Sin(al) / math.Sinh(a), math.Sin(be) / math.Sinh(b), math.Sin(ga) / math.Sinh(c)}
		if math.Abs(ls[0]-ls[1]) > 1e-7*ls[0] || math.Abs(ls[0]-ls[2]) > 1e-7*ls[0] {
			t.Fatalf("law of sines fails: %v", ls)
		}
	}
	// Small triangles: the 3-4-5 triangle shrunk is nearly right angled.
	for _, e := range []float64{1e-2, 1e-3, 1e-4} {
		al, be, ga := Solve(5*e, 3*e, 4*e)
		if math.Abs(al-math.Pi/2) > 10*e*e || math.Abs(al+be+ga-math.Pi) > 10*e*e {
			t.Fatalf("small triangle %v: %v %v %v", e, al, be, ga)
		}
	}
	// Exercise hyb-solve-sss: sides 1, 1.5, 2.
	al, be, ga := Solve(1, 1.5, 2)
	t.Logf("angles of (1, 1.5, 2): %.6f %.6f %.6f, defect %.6f", al, be, ga, math.Pi-al-be-ga)
}
