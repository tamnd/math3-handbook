package desargues

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G25/planes"
)

func plane(q int) *Plane {
	if q == 4 {
		return New(planes.Cyclic(21, []int{3, 6, 7, 12, 14}))
	}
	g, _ := planes.FieldPlane(q)
	return New(g)
}

// TestDesargues checks all figures of the planes over the fields with at most 5 elements, and the formula of
// exr:dsrg-count-figures.
func TestDesargues(t *testing.T) {
	for q, want := range map[int]int{2: 0, 3: 2340, 4: 100800, 5: 1581000} {
		all, closed := plane(q).CountDesargues()
		n := (q*q + q + 1) * (q + 1) * q * (q - 1) / 6 * q * q * (q - 1) * (q - 2) * (q*q - 2*q + 2) / 2
		if all != closed || all != want || all != n {
			t.Errorf("order %d: %d of %d figures close, and the formula gives %d", q, closed, all, n)
		}
	}
}

// TestHessenberg follows the proof of thm:dsrg-hessenberg for each figure, in order 5 for one centre.
func TestHessenberg(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5} {
		p := plane(q)
		var cases [3]int
		equal := 0
		for f := range p.Figures {
			if q == 5 && f.C > 0 { // the collineations are transitive on the points
				break
			}
			g, tables, c := p.Hessenberg(f)
			cases[c]++
			x, y, z := p.Meets(g)
			var cp [][3]int
			for i, tab := range tables {
				if !p.Allowed(tab) {
					t.Fatalf("order %d, case %d: table %d is not allowed for %v", q, c, i+1, g)
				}
				cp = append(cp, p.CrossPoints(tab))
			}
			switch {
			case c == 1:
				s1 := p.Cross(g.A[0], g.B[1], g.C, g.A[2])
				if cp[0][1] != s1 || cp[0][2] != z || cp[1][1] != s1 || cp[1][2] != y {
					t.Fatalf("order %d: cross points of the first case", q)
				}
				if len(tables) == 3 && cp[2] != [3]int{x, y, z} {
					t.Fatalf("order %d: third table of the first case", q)
				}
				if len(tables) == 2 {
					equal++
					if cp[0][0] != x || cp[1][0] != x || s1 == x {
						t.Fatalf("order %d: the case U = V", q)
					}
				}
			case c == 2:
				if !p.Inscribed(g) || cp[0] != [3]int{g.A[1], tables[2].A[0], y} || cp[1] != [3]int{g.A[0], tables[2].B[1], z} || cp[2] != [3]int{x, y, z} {
					t.Fatalf("order %d: cross points of the second case", q)
				}
			}
		}
		t.Log("order", q, "first case", cases[1]/2, "with U = V", equal/2, "second case", cases[2]/2)
	}
}

// TestDrawing checks that the sum and the product are those of the field for each frame and each helping point.
func TestDrawing(t *testing.T) {
	for _, q := range []int{3, 5} {
		g, pts := planes.FieldPlane(q)
		p := New(g)
		num := func(x, y, z int) int { // the number of the point [x : y : z]
			for s := 1; s < q; s++ {
				if i := slices.Index(pts, [3]int{x * s % q, y * s % q, z * s % q}); i >= 0 {
					return i
				}
			}
			return -1
		}
		f := Frame{M: num(0, 1, 0), L: num(0, 0, 1), O: num(0, 0, 1), I: num(1, 0, 1)}
		for h := range p.Points {
			if p.On[h][f.M] || p.On[h][f.L] {
				continue
			}
			for a := range q {
				for b := range q {
					s, m := p.Sum(f, h, num(a, 0, 1), num(b, 0, 1)), 0
					if s != num((a+b)%q, 0, 1) {
						t.Errorf("order %d: %d + %d", q, a, b)
					}
					m = p.Product(f, h, num(a, 0, 1), num(b, 0, 1))
					if m != num(a*b%q, 0, 1) {
						t.Errorf("order %d: %d * %d", q, a, b)
					}
				}
			}
		}
	}
	for _, q := range []int{4, 5} { // sum and product do not depend on the helping point, and they commute
		p := plane(q)
		for l := range p.Lines {
			m := (l + 1) % len(p.Lines)
			var star []int
			for _, x := range p.Lines[m] {
				if !p.On[x][l] {
					star = append(star, x)
				}
			}
			f := Frame{m, l, star[0], star[1]}
			for _, a := range star {
				for _, b := range star {
					sum, product := -1, -1
					for h := range p.Points {
						if p.On[h][m] || p.On[h][l] {
							continue
						}
						s, r := p.Sum(f, h, a, b), p.Product(f, h, a, b)
						if sum >= 0 && (s != sum || r != product) {
							t.Fatalf("order %d: the result depends on the helping point", q)
						}
						sum, product = s, r
						if s != p.Sum(f, h, b, a) || r != p.Product(f, h, b, a) {
							t.Fatalf("order %d: the order of a and b matters", q)
						}
					}
				}
			}
		}
	}
}

// TestCentral counts the groups of ex:dsrg-gamma-three, chk:dsrg-baer and exr:dsrg-gamma-five.
func TestCentral(t *testing.T) {
	for _, q := range []int{3, 4, 5} {
		p := plane(q)
		l := 0
		for c := range p.Points {
			a := 0
			for p.On[a][l] || a == c {
				a++
			}
			n := 1
			for _, b := range p.Lines[p.Join[c][a]] {
				if b == c || b == a || p.On[b][l] {
					continue
				}
				if _, ok := planes.CentralMap(p.Geometry, l, c, a, b); ok {
					n++
				}
			}
			want := q - 1
			if p.On[c][l] {
				want = q
			}
			if n != want {
				t.Errorf("order %d: the group has %d elements, not %d", q, n, want)
			}
		}
	}
}

// TestHexagon checks exr:dsrg-order-four for each quadrangle of the plane of order 4.
func TestHexagon(t *testing.T) {
	p := plane(4)
	n := 0
	for a := range p.Points {
		for b := range a {
			for c := range b {
				for d := range c {
					if p.Collinear(a, b, c) || p.Collinear(a, b, d) || p.Collinear(a, c, d) || p.Collinear(b, c, d) {
						continue
					}
					n++
					six := []int{a, b, c, d}
					var sides []int
					for i, x := range six {
						for _, y := range six[:i] {
							sides = append(sides, p.Join[x][y])
						}
					}
					for x := range p.Points {
						if !slices.ContainsFunc(sides, func(l int) bool { return p.On[x][l] }) {
							six = append(six, x)
						}
					}
					if len(six) != 6 {
						t.Fatal("there are not two points off the six sides")
					}
					l := p.Join[six[4]][six[5]]
					if !p.On[p.Cross(a, b, c, d)][l] || !p.On[p.Cross(a, c, b, d)][l] || !p.On[p.Cross(a, d, b, c)][l] {
						t.Fatal("a diagonal point is not on the line of the two points")
					}
					for i, x := range six {
						for j, y := range six[:i] {
							for _, z := range six[:j] {
								if p.Collinear(x, y, z) {
									t.Fatal("three of the six points are on one line")
								}
							}
						}
					}
				}
			}
		}
	}
	t.Log("quadrangles", n)
}

// TestQuaternions checks ex:dsrg-quaternion-line, ex:dsrg-open-pappus and the exercises over the quaternions.
func TestQuaternions(t *testing.T) {
	o, e, i, j, k := Q(0, 0, 0, 0), Q(1, 0, 0, 0), Q(0, 1, 0, 0), Q(0, 0, 1, 0), Q(0, 0, 0, 1)
	eq := func(name string, x, y Quaternion) {
		if !x.Equal(y) {
			t.Errorf("%s: %v is not %v", name, x, y)
		}
	}
	eq("ij", i.Mul(j), k)
	eq("jk", j.Mul(k), i)
	eq("ki", k.Mul(i), j)
	eq("ji", j.Mul(i), k.Neg())
	line := Row{i.Neg(), e, k}
	eq("line u", line.Apply(Row{e, i, o}), o)
	eq("line v", line.Apply(Row{j, o, e}), o)
	s := Row{e, i, o}.Scale(k)
	eq("scale", s[1], j.Neg())
	line = Row{j.Neg(), e, i.Neg()}
	eq("exercise u", line.Apply(Row{e, j, o}), o)
	eq("exercise v", line.Apply(Row{o, i, e}), o)
	eq("exercise w", line.Apply(Row{k, i, o}), o)
	slope := func(p, q Quaternion) Quaternion { return q.Mul(p.Inv()).Neg() }
	eq("C12", slope(e, i.Neg()), i)
	eq("C12", slope(i, e), i)
	eq("C13", slope(e, j.Neg()), j)
	eq("C13", slope(j, e), j)
	eq("C23", slope(i, j.Neg()), k)
	eq("C23", slope(j, i.Neg()), k.Neg())
	half := Quaternion{big.NewRat(1, 2), new(big.Rat), new(big.Rat), new(big.Rat)}
	x := i.Add(j).Mul(half)
	eq("y", k.Mul(x).Add(j.Neg()), x.Neg())
	eq("y", k.Neg().Mul(x).Add(i.Neg()), x.Neg())
	// the product of (i, 0) and (j, 0) with the helping point (0, 1): Q = (0, b), and S is on the line QZ
	for _, c := range [][3]Quaternion{{i, j, k}, {j, i, k.Neg()}} {
		a, b, ab := c[0], c[1], c[2]
		eq("Q", b.Add(e.Neg().Mul(b)), o)
		eq("S", a.Mul(b), ab)
	}
}

// TestInscribed follows ex:dsrg-inscribed over F_7 with vectors. The same vectors are points and lines.
func TestInscribed(t *testing.T) {
	type vec [3]int
	cross := func(a, b vec) vec {
		var c vec
		for i := range c {
			j, k := (i+1)%3, (i+2)%3
			c[i] = ((a[j]*b[k]-a[k]*b[j])%7 + 7) % 7
		}
		return c
	}
	same := func(name string, a, b vec) {
		if a == (vec{}) || cross(a, b) != (vec{}) {
			t.Errorf("%s: got %v, want %v", name, a, b)
		}
	}
	meet := func(a, b, c, d vec) vec { return cross(cross(a, b), cross(c, d)) }
	p, q, r, o := vec{1, 0, 0}, vec{0, 1, 0}, vec{0, 0, 1}, vec{1, 1, 1}
	p1, q1, r1 := meet(o, p, q, r), meet(o, q, p, r), meet(o, r, p, q)
	same("OP", cross(o, p), vec{0, 1, -1})
	same("P'", p1, vec{0, 1, 1})
	same("Q'", q1, vec{1, 0, 1})
	same("R'", r1, vec{1, 1, 0})
	same("P'Q'", cross(p1, q1), vec{1, 1, -1})
	x, y, z := meet(p, q, p1, q1), meet(p, r, p1, r1), meet(q, r, q1, r1)
	same("X", x, vec{1, -1, 0})
	same("Y", y, vec{1, 0, -1})
	same("Z", z, vec{0, 1, -1})
	same("XY", cross(x, y), vec{1, 1, 1})
	same("XZ", cross(x, z), vec{1, 1, 1})
	same("RX", cross(r, x), vec{1, 1, 0})
	g, h := meet(r, x, o, p), meet(r, x, o, q)
	same("G", g, vec{-1, 1, 1})
	same("H", h, vec{1, -1, 1})
	same("QG", cross(q, g), vec{1, 0, 1})
	same("QY", cross(q, y), vec{1, 0, 1})
	same("PH", cross(p, h), vec{0, 1, 1})
	same("PZ", cross(p, z), vec{0, 1, 1})
}
