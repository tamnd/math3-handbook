package wedderburn

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A6/semisimple"
)

// cyclic returns C_n acting on 0, ..., n-1 by rotation.
func cyclic(n int) *Group {
	r := make(Perm, n)
	for x := range r {
		r[x] = (x + 1) % n
	}
	return NewGroup(r)
}

// d4 returns the symmetries of a square with vertices 0, 1, 2, 3.
func d4() *Group {
	return NewGroup(Perm{1, 2, 3, 0}, Perm{0, 3, 2, 1})
}

// q8 returns the quaternion group acting on itself by left multiplication.
// The points are 0..7 for 1, i, j, k, -1, -i, -j, -k.
func q8() *Group {
	// unit[a][b] = (s, c): the product of the units a, b in {1, i, j, k} is s c.
	type signed struct{ s, c int }
	unit := [4][4]signed{
		{{1, 0}, {1, 1}, {1, 2}, {1, 3}},
		{{1, 1}, {-1, 0}, {1, 3}, {-1, 2}},
		{{1, 2}, {-1, 3}, {-1, 0}, {1, 1}},
		{{1, 3}, {1, 2}, {-1, 1}, {-1, 0}},
	}
	left := func(a int) Perm { // left multiplication by the unit a
		p := make(Perm, 8)
		for x := range 8 {
			s, c := 1, x%4
			if x >= 4 {
				s = -1
			}
			u := unit[a][c]
			if s*u.s == 1 {
				p[x] = u.c
			} else {
				p[x] = u.c + 4
			}
		}
		return p
	}
	return NewGroup(left(1), left(2))
}

func classSizes(g *Group) []int {
	var s []int
	for _, c := range g.Classes() {
		s = append(s, len(c))
	}
	slices.Sort(s)
	return s
}

// The groups of Section 11.6 and of the figure a6-artw-dimensions.
func TestClasses(t *testing.T) {
	cases := []struct {
		name  string
		g     *Group
		order int
		sizes []int
	}{
		{"C_4", cyclic(4), 4, []int{1, 1, 1, 1}},
		{"C_12", cyclic(12), 12, []int{1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}},
		{"S_3", S3(), 6, []int{1, 2, 3}},
		{"D_4", d4(), 8, []int{1, 1, 2, 2, 2}},
		{"Q_8", q8(), 8, []int{1, 1, 2, 2, 2}},
	}
	for _, c := range cases {
		if c.g.Order() != c.order {
			t.Errorf("%s: order %d, want %d", c.name, c.g.Order(), c.order)
		}
		if got := classSizes(c.g); !slices.Equal(got, c.sizes) {
			t.Errorf("%s: class sizes %v, want %v", c.name, got, c.sizes)
		}
		if got := len(c.g.Center()); got != len(c.sizes) {
			t.Errorf("%s: center of dimension %d, want %d", c.name, got, len(c.sizes))
		}
	}
}

// The order of Q_8 is 8 and -1 is its only element of order 2.
func TestQ8(t *testing.T) {
	g := q8()
	twos := 0
	for a := range g.Elems {
		if a != 0 && g.Mul[a][a] == 0 {
			twos++
		}
	}
	if twos != 1 {
		t.Errorf("Q_8 has %d elements of order 2, want 1", twos)
	}
	d := d4()
	twos = 0
	for a := range d.Elems {
		if a != 0 && d.Mul[a][a] == 0 {
			twos++
		}
	}
	if twos != 5 {
		t.Errorf("D_4 has %d elements of order 2, want 5", twos)
	}
}

// The only ways to write 8 as a sum of 5 squares with a 1 in it are
// 1 + 1 + 1 + 1 + 4, so C[D_4] = C[Q_8] = C^4 x M_2(C); and 6 = 1 + 1 + 4 for S_3.
func TestSumsOfSquares(t *testing.T) {
	count := func(n, r int) [][]int {
		var out [][]int
		var rec func(rest, k, max int, cur []int)
		rec = func(rest, k, max int, cur []int) {
			if k == 0 {
				if rest == 0 {
					out = append(out, slices.Clone(cur))
				}
				return
			}
			for m := max; m >= 1; m-- {
				if m*m <= rest {
					rec(rest-m*m, k-1, m, append(cur, m))
				}
			}
		}
		rec(n, r, n, nil)
		var keep [][]int
		for _, s := range out {
			if slices.Contains(s, 1) {
				keep = append(keep, s)
			}
		}
		return keep
	}
	if got := count(8, 5); len(got) != 1 || !slices.Equal(got[0], []int{2, 1, 1, 1, 1}) {
		t.Errorf("8 as 5 squares: %v", got)
	}
	if got := count(6, 3); len(got) != 1 || !slices.Equal(got[0], []int{2, 1, 1}) {
		t.Errorf("6 as 3 squares: %v", got)
	}
}

func TestAbelianQ(t *testing.T) {
	cases := []struct {
		ns   []int
		want map[int]int
	}{
		{[]int{12}, map[int]int{1: 1, 2: 1, 3: 1, 4: 1, 6: 1, 12: 1}},
		{[]int{2, 2}, map[int]int{1: 1, 2: 3}},
		{[]int{4}, map[int]int{1: 1, 2: 1, 4: 1}},
		{[]int{2, 4}, map[int]int{1: 1, 2: 3, 4: 2}},
		{[]int{3, 3}, map[int]int{1: 1, 3: 4}},
		{[]int{2, 2, 2}, map[int]int{1: 1, 2: 7}},
	}
	for _, c := range cases {
		got := AbelianQ(c.ns...)
		if len(got) != len(c.want) {
			t.Errorf("%v: %v, want %v", c.ns, got, c.want)
			continue
		}
		for d, a := range c.want {
			if got[d] != a {
				t.Errorf("%v: %v, want %v", c.ns, got, c.want)
			}
		}
	}
}

// The exercise exr:artw-compute: Q[C_n] and R[C_n] for n <= 24.
func TestCyclicUpTo24(t *testing.T) {
	for n := 1; n <= 24; n++ {
		dims := CyclicQ(n)
		s := 0
		for _, d := range dims {
			s += d
		}
		if s != n {
			t.Errorf("Q[C_%d]: dimensions %v add up to %d", n, dims, s)
		}
		a, b := RealCyclic(n)
		// Q(zeta_d) tensor R is R for d <= 2 and C^(phi(d)/2) otherwise.
		ra, rb := 0, 0
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				if d <= 2 {
					ra++
				} else {
					rb += phi(d) / 2
				}
			}
		}
		if a != ra || b != rb {
			t.Errorf("R[C_%d] = R^%d x C^%d, from Q: R^%d x C^%d", n, a, b, ra, rb)
		}
	}
	if got := CyclicQ(12); !slices.Equal(got, []int{1, 1, 2, 2, 2, 4}) {
		t.Errorf("Q[C_12]: %v", got)
	}
	if a, b := RealCyclic(12); a != 2 || b != 5 {
		t.Errorf("R[C_12] = R^%d x C^%d, want R^2 x C^5", a, b)
	}
	if a, b := RealCyclic(3); a != 1 || b != 1 {
		t.Errorf("R[C_3] = R^%d x C^%d, want R x C", a, b)
	}
}

// Each check of AbelianQ, CyclicQ and RealCyclic catches a wrong input.
func TestChecksCatchWrongInput(t *testing.T) {
	sub := cyclicSubgroups([]int{2, 4})
	want := map[int]int{1: 1, 2: 3, 4: 2}
	if len(sub) != len(want) || sub[1] != 1 || sub[2] != 3 || sub[4] != 2 {
		t.Errorf("cyclic subgroups of C_2 x C_4: %v, want %v", sub, want)
	}
	// AbelianQ: the blocks of C_2 x C_2 do not fit the subgroups of C_4.
	c4 := degrees(cyclicSubgroups([]int{4}))
	if sameDegrees(degrees(AbelianQ(2, 2)), c4) == nil {
		t.Errorf("the degrees of Q[C_2 x C_2] pass against C_4")
	}
	if sameDegrees(degrees(AbelianQ(4)), c4) != nil {
		t.Errorf("the degrees of Q[C_4] fail against C_4")
	}
	// CyclicQ: Q[C_2 x C_2] is not Q[C_4], whose Dims are 1, 1, 2.
	dims, _ := semisimple.Dims(4, 0)
	dims = slices.Sorted(slices.Values(dims))
	if sameDegrees(degrees(AbelianQ(2, 2)), dims) == nil {
		t.Errorf("the degrees of Q[C_2 x C_2] pass against Dims(4)")
	}
	if sameDegrees(degrees(AbelianQ(4)), []int{1, 1, 1, 1}) == nil {
		t.Errorf("the degrees of Q[C_4] pass against 1, 1, 1, 1")
	}
	// RealCyclic: the number of real factors.
	for _, c := range []struct{ n, a int }{{12, 1}, {12, 3}, {3, 2}, {1, 0}} {
		if checkReal(c.n, c.a) == nil {
			t.Errorf("R[C_%d] passes with %d real factors", c.n, c.a)
		}
	}
	for _, c := range []struct{ n, a int }{{12, 2}, {3, 1}, {1, 1}} {
		if err := checkReal(c.n, c.a); err != nil {
			t.Errorf("R[C_%d] with %d real factors: %v", c.n, c.a, err)
		}
	}
}

func TestS3Blocks(t *testing.T) {
	_, dims := S3Blocks()
	if dims != [3]int{1, 1, 4} {
		t.Errorf("Q[S_3] blocks %v", dims)
	}
}
