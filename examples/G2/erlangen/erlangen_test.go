package erlangen

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G2/hyper"
)

func identity(n int) [][]float64 {
	a := make([][]float64, n)
	for i := range n {
		a[i] = make([]float64, n)
		a[i][i] = 1
	}
	return a
}

func near(a, b [][]float64, eps float64) bool {
	for i := range a {
		for j := range a[i] {
			if math.Abs(a[i][j]-b[i][j]) > eps {
				return false
			}
		}
	}
	return true
}

// inGroup reports whether A^T G A = G, with G = diag(b).
func inGroup(b Form, a [][]float64, eps float64) bool {
	n := len(b)
	for i := range n {
		for j := range n {
			s := 0.0
			for k := range n {
				s += a[k][i] * b[k] * a[k][j]
			}
			want := 0.0
			if i == j {
				want = b[i]
			}
			if math.Abs(s-want) > eps {
				return false
			}
		}
	}
	return true
}

// randVec returns a vector v with |B(v, v)| >= 0.3 |v|^2.
func randVec(r *rand.Rand, b Form) []float64 {
	for {
		v := make([]float64, len(b))
		for i := range v {
			v[i] = 2*r.Float64() - 1
		}
		if math.Abs(b.Apply(v, v)) >= 0.3*norm(v)*norm(v) {
			return v
		}
	}
}

// randElement returns a product of k random reflections of B.
func randElement(r *rand.Rand, b Form, k int) [][]float64 {
	a := identity(len(b))
	for range k {
		a = mul(b.Reflection(randVec(r, b)), a)
	}
	return a
}

func maxEntry(a [][]float64) float64 {
	m := 0.0
	for _, row := range a {
		for _, x := range row {
			m = math.Max(m, math.Abs(x))
		}
	}
	return m
}

var forms = []Form{{1, 1, 1}, {1, 1, -1}, {1, 1, 1, 1}, {1, 1, 1, -1}, {1, 1, 1, 1, -1}}

func TestFormReflection(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, b := range forms {
		for range 200 {
			v := randVec(r, b)
			rv := b.Reflection(v)
			if !inGroup(b, rv, 1e-12) {
				t.Fatalf("%v: r_v is not in O(B)", b)
			}
			if !near(mul(rv, rv), identity(len(b)), 1e-12) {
				t.Fatalf("%v: r_v r_v is not I", b)
			}
			w := randVec(r, b) // the part of w that is B-orthogonal to v
			c := b.Apply(w, v) / b.Apply(v, v)
			for i := range w {
				w[i] -= c * v[i]
			}
			for i := range v {
				img, imw := 0.0, 0.0
				for k := range v {
					img += rv[i][k] * v[k]
					imw += rv[i][k] * w[k]
				}
				if math.Abs(img+v[i]) > 1e-12 || math.Abs(imw-w[i]) > 1e-12 {
					t.Fatalf("%v: r_v does not negate v and fix v-perp", b)
				}
			}
		}
	}
}

func TestMovesVector(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for _, b := range forms {
		for range 200 {
			x := randVec(r, b)
			a := randElement(r, b, 3)
			y := make([]float64, len(b)) // y = A x, so B(y, y) = B(x, x)
			d := make([]float64, len(b))
			for i := range y {
				for k := range x {
					y[i] += a[i][k] * x[k]
				}
				d[i] = x[i] - y[i]
			}
			if math.Abs(b.Apply(d, d)) < 1e-3 {
				continue
			}
			rd := b.Reflection(d)
			for i := range y {
				s := 0.0
				for k := range x {
					s += rd[i][k] * x[k]
				}
				if math.Abs(s-y[i]) > 1e-9*(1+math.Abs(y[i])) {
					t.Fatalf("%v: r_{x-y} x != y", b)
				}
			}
		}
	}
}

func TestCartanDieudonne(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for _, b := range forms {
		n := len(b)
		tested := 0
		for trial := range 1000 {
			a := randElement(r, b, 1+trial%(2*n))
			if maxEntry(a) > 30 {
				continue // keep the rounding errors small
			}
			tested++
			vs := b.Decompose(a, 1e-9)
			if len(vs) > n {
				t.Fatalf("%v: %d reflections", b, len(vs))
			}
			p := identity(n)
			for _, v := range vs {
				p = mul(p, b.Reflection(v))
			}
			if !near(p, a, 1e-9) {
				t.Fatalf("%v: the product of the reflections is not A", b)
			}
		}
		if tested < 300 {
			t.Fatalf("%v: only %d elements tested", b, tested)
		}
		minus := identity(n) // -I needs n reflections
		for i := range minus {
			minus[i][i] = -1
		}
		if k := len(b.Decompose(minus, 1e-9)); k != n {
			t.Fatalf("%v: -I gave %d reflections", b, k)
		}
	}
}

func product(e float64, ms []Vec) Mat {
	p := hyper.Identity()
	for _, m := range ms {
		p = hyper.Mul(p, Reflect(e, m))
	}
	return p
}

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

func toMat(a [][]float64) Mat {
	var m Mat
	for i := range 3 {
		for j := range 3 {
			m[i][j] = a[i][j]
		}
	}
	return m
}

// randMotion returns the matrix of a random motion u -> Q u + t of E^2.
func randMotion(r *rand.Rand) Mat {
	th := 6 * r.Float64()
	c, s := math.Cos(th), math.Sin(th)
	f := 1.0
	if r.Intn(2) == 0 {
		f = -1
	}
	return Mat{{c, -f * s, 4*r.Float64() - 2}, {s, f * c, 4*r.Float64() - 2}, {0, 0, 1}}
}

func randLorentz(r *rand.Rand) Mat {
	a := hyper.Mul(hyper.Rotation(6*r.Float64()), hyper.Mul(hyper.Boost(2*r.Float64()), hyper.Rotation(6*r.Float64())))
	if r.Intn(2) == 0 {
		a = hyper.Mul(a, hyper.Reflection(Vec{0, 1, 0}))
	}
	return a
}

func TestThreeGeometries(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for range 1000 {
		cases := []struct {
			e float64
			a Mat
		}{
			{1, toMat(randElement(r, Form{1, 1, 1}, 1+r.Intn(5)))},
			{-1, randLorentz(r)},
			{0, randMotion(r)},
		}
		for _, c := range cases {
			ms := Decompose(c.e, c.a, 1e-12)
			if len(ms) > 3 {
				t.Fatalf("e = %v: %d reflections", c.e, len(ms))
			}
			if !matNear(product(c.e, ms), c.a, 1e-9) {
				t.Fatalf("e = %v: the product is not A", c.e)
			}
			for _, m := range ms {
				q := m[0]*m[0] + m[1]*m[1] + c.e*m[2]*m[2]
				if q <= 0 {
					t.Fatalf("e = %v: m^T J m = %v", c.e, q)
				}
				f := Reflect(c.e, m)
				if c.e == -1 && !hyper.InGroup(f, 1e-9) {
					t.Fatalf("a reflection is not in O+(2,1)")
				}
				if c.e == 0 && (f[2][0] != 0 || f[2][1] != 0 || f[2][2] != 1) {
					t.Fatalf("a reflection does not keep the chart")
				}
			}
		}
	}
	// The antipodal map of S^2 needs three reflections.
	if k := len(Decompose(1, Mat{{-1, 0, 0}, {0, -1, 0}, {0, 0, -1}}, 1e-12)); k != 3 {
		t.Fatalf("-I gave %d reflections", k)
	}
}

// TestMilestone prints the decomposition of the glide f = T_s R_t S in each
// geometry, with s = 1 and t = 1, for the figure g2-erl-three-reflections.
func TestMilestone(t *testing.T) {
	s, th := 1.0, 1.0
	rot := hyper.Rotation(th)
	mir := Mat{{1, 0, 0}, {0, -1, 0}, {0, 0, 1}}
	trans := map[float64]Mat{
		1:  {{math.Cos(s), 0, math.Sin(s)}, {0, 1, 0}, {-math.Sin(s), 0, math.Cos(s)}},
		0:  {{1, 0, s}, {0, 1, 0}, {0, 0, 1}},
		-1: hyper.Boost(s),
	}
	for _, e := range []float64{1, 0, -1} {
		a := hyper.Mul(trans[e], hyper.Mul(rot, mir))
		ms := Decompose(e, a, 1e-12)
		if len(ms) != 3 || !matNear(product(e, ms), a, 1e-12) {
			t.Fatalf("e = %v: the milestone fails", e)
		}
		t.Logf("e = %2.0f: m1 = %.6f, m2 = %.6f, m3 = %.6f", e, ms[0], ms[1], ms[2])
	}
}

func TestKlein(t *testing.T) {
	if d := KleinDist([2]float64{0, 0}, [2]float64{0.5, 0}); math.Abs(d-math.Log(3)/2) > 1e-15 {
		t.Fatalf("d(0, 1/2) = %v", d)
	}
	r := rand.New(rand.NewSource(5))
	for range 1000 {
		x := hyper.Point(4*r.Float64()-2, 4*r.Float64()-2)
		y := hyper.Point(4*r.Float64()-2, 4*r.Float64()-2)
		want := hyper.Dist(x, y)
		if d := KleinDist(Klein(x), Klein(y)); math.Abs(d-want) > 1e-9*(1+want) {
			t.Fatalf("Klein distance %v, hyperboloid distance %v", d, want)
		}
		a := randLorentz(r)
		if d := KleinDist(Klein(a.Apply(x)), Klein(a.Apply(y))); math.Abs(d-want) > 1e-8*(1+want) {
			t.Fatalf("the distance is not invariant: %v and %v", d, want)
		}
		u := Klein(x)
		if v := Klein(Lift(u)); math.Abs(v[0]-u[0])+math.Abs(v[1]-u[1]) > 1e-12 {
			t.Fatalf("Lift is not the inverse of Klein")
		}
	}
}
