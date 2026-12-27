package groupschemes

import "testing"

// The table of ℤ/n, and the one of S_3 with the rotations 0, 1, 2 and the
// reflections 3, 4, 5.
func cyclic(n int) [][]int {
	t := make([][]int, n)
	for i := range t {
		for j := range n {
			t[i] = append(t[i], (i+j)%n)
		}
	}
	return t
}

func s3() [][]int {
	t := make([][]int, 6)
	for x := range t {
		for y := range 6 {
			sign := 1 - 2*(x/3)
			t[x] = append(t[x], (x/3+y/3)%2*3+mod(x%3+sign*(y%3), 3))
		}
	}
	return t
}

func field(p int) Algebra { return Quotient(p, 1, 1) }
func dual(p int) Algebra  { return Quotient(p, 2) }
func four() Algebra       { return Quotient(2, 2, 1, 1) }

func TestHopf(t *testing.T) {
	for name, h := range map[string]Hopf{
		"mu_3 over F_2": Mu(3, 2), "mu_3 over F_3": Mu(3, 3), "mu_4 over F_5": Mu(4, 5), "alpha_2": Alpha(2),
		"alpha_3": Alpha(3), "alpha_5": Alpha(5), "Z/3 over F_2": Constant(cyclic(3), 2), "S_3 over F_2": Constant(s3(), 2),
	} {
		if err := h.Check(); err != nil {
			t.Errorf("%s: %v", name, err)
		}
	}
	bad := Alpha(3)
	bad.Delta[1][1][0] = 2
	if bad.Check() == nil {
		t.Error("a wrong coproduct passes")
	}
}

// ex:tnag-mu-three and ex:tnag-groups: the number of points over fields and over
// algebras with nilpotent elements.
func TestPoints(t *testing.T) {
	for _, c := range []struct {
		name string
		h    Hopf
		r    Algebra
		want int
	}{
		{"mu_3 over F_2", Mu(3, 2), field(2), 1},
		{"mu_3 over F_3", Mu(3, 3), field(3), 1},
		{"mu_3 over F_5", Mu(3, 5), field(5), 1},
		{"mu_3 over F_7", Mu(3, 7), field(7), 3},
		{"mu_3 over F_4", Mu(3, 2), four(), 3},
		{"mu_3 over F_3[e]", Mu(3, 3), dual(3), 3},
		{"alpha_3 over F_3", Alpha(3), field(3), 1},
		{"alpha_3 over F_3[e]", Alpha(3), dual(3), 3},
		{"alpha_2 over F_4", Alpha(2), four(), 1},
		{"S_3 over F_2", Constant(s3(), 2), field(2), 6},
		{"S_3 over F_2[e]", Constant(s3(), 2), dual(2), 6},
		{"Z/2 over F_3 x F_3", Constant(cyclic(2), 3), Quotient(3, 2, 1), 4},
	} {
		points := c.h.Points(c.r)
		if len(points) != c.want {
			t.Errorf("%s: %d points, want %d", c.name, len(points), c.want)
		}
		for _, g := range points { // the product of points is a point
			for _, g1 := range points {
				if !c.h.homomorphism(c.r, c.h.Multiply(c.r, g, g1)) {
					t.Errorf("%s: a product is no point", c.name)
				}
			}
		}
	}
}

// The caption of fig:tnag-functor and the first check question.
func TestSL2(t *testing.T) {
	for _, c := range []struct {
		r    Algebra
		want int
	}{{field(2), 6}, {four(), 60}, {dual(2), 48}, {field(3), 24}} {
		if n := len(SL2(c.r)); n != c.want {
			t.Errorf("%d matrices, want %d", n, c.want)
		}
	}
}

// poly is a polynomial with integer coefficients in the entries of two matrices.
type poly map[[8]int]int

func (f poly) times(g poly, sign int, sum poly) {
	for m, c := range f {
		for n, d := range g {
			for i := range n {
				n[i] += m[i]
			}
			sum[n] += sign * c * d
		}
	}
}

// ex:tnag-sl2: Δ(a)Δ(d) - Δ(b)Δ(c) = (ad - bc) ⊗ (ad - bc) for all entries.
func TestDeterminant(t *testing.T) {
	entry := func(s, i, j int) poly { // the entry (i, j) of the matrix s
		var m [8]int
		m[4*s+2*i+j] = 1
		return poly{m: 1}
	}
	delta := func(i, j int) poly {
		sum := poly{}
		for k := range 2 {
			entry(0, i, k).times(entry(1, k, j), 1, sum)
		}
		return sum
	}
	det := func(x func(i, j int) poly) poly {
		sum := poly{}
		x(0, 0).times(x(1, 1), 1, sum)
		x(0, 1).times(x(1, 0), -1, sum)
		return sum
	}
	difference := det(delta)
	first := det(func(i, j int) poly { return entry(0, i, j) })
	first.times(det(func(i, j int) poly { return entry(1, i, j) }), -1, difference)
	for m, c := range difference {
		if c != 0 {
			t.Errorf("the coefficient of %v is %d", m, c)
		}
	}
}

// thm:tnag-comodules: a coaction gives an action of the points, and
// lem:tnag-faithful finds the faithful representations.
func TestCoactions(t *testing.T) {
	line := func(h Hopf, k int) Coaction { return Coaction{{unit(len(h.One), k)}} }
	mu, alpha := Mu(6, 7), Alpha(3)
	for k, want := range []int{1, 6, 3, 2, 3, 6} { // the line of degree k
		if err := mu.CheckCoaction(line(mu, k)); err != nil {
			t.Error(err)
		}
		if d := mu.Generated(line(mu, k)); d != want {
			t.Errorf("degree %d generates the dimension %d, want %d", k, d, want)
		}
	}
	zero, one, x := make(Vector, 3), unit(3, 0), unit(3, 1)
	plane := Coaction{{one, x}, {zero, one}}
	if err := alpha.CheckCoaction(plane); err != nil || alpha.Generated(plane) != 3 {
		t.Error("the plane of alpha_3 is no faithful representation:", err)
	}
	if alpha.CheckCoaction(Coaction{{one, unit(3, 2)}, {zero, one}}) == nil {
		t.Error("x^2 passes as a primitive element")
	}
	r := dual(3)
	points := alpha.Points(r)
	for _, g := range points {
		for _, g1 := range points {
			a, b, c := alpha.Act(plane, g), alpha.Act(plane, g1), alpha.Act(plane, alpha.Multiply(r, g, g1))
			for i := range a {
				for j := range a {
					sum := make(Vector, len(r.One))
					for k := range a {
						add(sum, 1, r.Product(a[i][k], b[k][j]), r.P)
					}
					if add(sum, -1, c[i][j], r.P); sum[0] != 0 || sum[1] != 0 {
						t.Errorf("the entry (%d, %d) of a product is wrong", i, j)
					}
				}
			}
		}
	}
}
