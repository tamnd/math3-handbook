package projective

import (
	"math/rand"
	"testing"
)

var std = [4]Vec{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}}

func isFrame(pl Plane, q [4]Vec) bool {
	for i := 0; i < 4; i++ {
		var r []Vec
		for j := 0; j < 4; j++ {
			if j != i {
				r = append(r, q[j])
			}
		}
		if pl.Collinear(r[0], r[1], r[2]) {
			return false
		}
	}
	return true
}

func same(pl Plane, u, v Vec) bool {
	return pl.Normalize(u) == pl.Normalize(v)
}

// The ordered frames of P^2(F_p) are as many as the elements of PGL_3(F_p),
// p^3 (p^3 - 1)(p^2 - 1), and FourPoints sends the standard frame to each.
func TestFrames(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		pl := Plane{p}
		pts := pl.Points()
		n := 0
		for _, a := range pts {
			for _, b := range pts {
				for _, c := range pts {
					for _, d := range pts {
						q := [4]Vec{a, b, c, d}
						m, ok := pl.FourPoints(std, q)
						if ok != isFrame(pl, q) {
							t.Fatalf("p=%d: frame test fails for %v", p, q)
						}
						if !ok {
							continue
						}
						n++
						for i := range q {
							if !same(pl, pl.Apply(m, std[i]), q[i]) {
								t.Fatalf("p=%d: %v does not map to %v", p, std, q)
							}
						}
					}
				}
			}
		}
		if want := p * p * p * (p*p*p - 1) * (p*p - 1); n != want {
			t.Fatalf("p=%d: %d frames, want %d", p, n, want)
		}
		t.Logf("p=%d: %d ordered frames", p, n)
	}
}

func randomFrame(pl Plane, r *rand.Rand) [4]Vec {
	pts := pl.Points()
	for {
		var q [4]Vec
		for i := range q {
			q[i] = pts[r.Intn(len(pts))]
		}
		if isFrame(pl, q) {
			return q
		}
	}
}

func TestFourPoints(t *testing.T) {
	pl := Plane{101}
	r := rand.New(rand.NewSource(9))
	for trial := 0; trial < 1000; trial++ {
		p, q := randomFrame(pl, r), randomFrame(pl, r)
		m, ok := pl.FourPoints(p, q)
		if !ok || pl.Det(m) == 0 {
			t.Fatalf("no map from %v to %v", p, q)
		}
		for i := range p {
			if !same(pl, pl.Apply(m, p[i]), q[i]) {
				t.Fatalf("%v does not map to %v", p, q)
			}
		}
	}
}

// Projective maps keep the cross ratio; the permutations give 1/x and 1 - x;
// the diagonals of a complete quadrangle cut out a harmonic quadruple.
func TestCrossRatio(t *testing.T) {
	pl := Plane{13}
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 2000; trial++ {
		l := pl.Lines()[r.Intn(len(pl.Lines()))]
		on := pl.LineOf(l)
		r.Shuffle(len(on), func(i, j int) { on[i], on[j] = on[j], on[i] })
		a, b, c, d := on[0], on[1], on[2], on[3]
		x := pl.CrossRatio(a, b, c, d)
		m, _ := pl.FourPoints(std, randomFrame(pl, r))
		f := func(v Vec) Vec { return pl.Apply(m, v) }
		if y := pl.CrossRatio(f(a), f(b), f(c), f(d)); y != x {
			t.Fatalf("cross ratio %d becomes %d", x, y)
		}
		if y := pl.CrossRatio(b, a, c, d); pl.mod(x*y) != 1 {
			t.Fatalf("(B, A; C, D) = %d, (A, B; C, D) = %d", y, x)
		}
		if y := pl.CrossRatio(a, c, b, d); pl.mod(x+y) != 1 {
			t.Fatalf("(A, C; B, D) = %d, (A, B; C, D) = %d", y, x)
		}
		if y := pl.CrossRatio(c, d, a, b); y != x {
			t.Fatalf("(C, D; A, B) = %d, (A, B; C, D) = %d", y, x)
		}
		q := randomFrame(pl, r)
		side := func(i, j int) Vec { return pl.Cross(q[i], q[j]) }
		ha := pl.Cross(side(0, 1), side(2, 3))
		hb := pl.Cross(side(0, 3), side(1, 2))
		axis := pl.Cross(ha, hb)
		hc := pl.Cross(axis, side(0, 2))
		hd := pl.Cross(axis, side(1, 3))
		if y := pl.CrossRatio(ha, hb, hc, hd); y != pl.P-1 {
			t.Fatalf("quadrangle %v gives %d, not -1", q, y)
		}
	}
}

// Pascal's theorem holds for every ordered hexagon of distinct points on the
// conic xz = y^2 over F_p.
func TestPascal(t *testing.T) {
	for _, p := range []int{7, 11} {
		pl := Plane{p}
		c := pl.Conic()
		if len(c) != p+1 {
			t.Fatalf("p=%d: %d points on the conic", p, len(c))
		}
		for _, v := range c {
			if pl.mod(v[0]*v[2]-v[1]*v[1]) != 0 {
				t.Fatalf("p=%d: %v is not on the conic", p, v)
			}
		}
		n := 0
		var h [6]Vec
		var used [12]bool
		var rec func(k int)
		rec = func(k int) {
			if k == 6 {
				if !pl.Pascal(h) {
					t.Fatalf("p=%d: Pascal fails for %v", p, h)
				}
				n++
				return
			}
			for i, v := range c {
				if !used[i] {
					used[i] = true
					h[k] = v
					rec(k + 1)
					used[i] = false
				}
			}
		}
		rec(0)
		t.Logf("p=%d: Pascal holds for %d hexagons", p, n)
	}
}
