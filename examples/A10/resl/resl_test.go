package resl

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
)

func ranks(m []Map) []int {
	r := []int{m[0].Rank}
	for _, d := range m {
		r = append(r, len(d.Cols))
	}
	return r
}

// checkMinimal tests that the maps form a minimal resolution: d d = 0, the
// entries lie in the maximal ideal, and the dimensions show exactness.
func checkMinimal(t *testing.T, a Algebra, m []Map) {
	t.Helper()
	for n, d := range m {
		for _, c := range d.Cols {
			for i := 0; i < len(c); i += a.Dim {
				if c[i] != 0 {
					t.Fatalf("an entry of d_%d is a unit", n+1)
				}
			}
			if n > 0 && !zero(a.Apply(m[n-1], c)) {
				t.Fatalf("d_%d d_%d is not 0", n, n+1)
			}
		}
		if n > 0 {
			s, _ := a.eliminate(d)
			if len(s.rows) != len(a.Kernel(m[n-1])) {
				t.Fatalf("the row is not exact at P_%d", n)
			}
		}
	}
}

func zero(v []int64) bool {
	for _, x := range v {
		if x != 0 {
			return false
		}
	}
	return true
}

// ex:resl-ranks and exr:resl-ranks
func TestRanks(t *testing.T) {
	a := Truncated(2, 2)
	m := a.Resolve(1, a.ResidueField(), 9)
	checkMinimal(t, a, m)
	if got := ranks(m); !reflect.DeepEqual(got, []int{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}) {
		t.Errorf("over F_2[x]/(x^2): ranks %v", got)
	}
	for _, p := range []int64{2, 3, 5} {
		b := Truncated(p, 2, 2)
		m = b.Resolve(1, b.ResidueField(), 9)
		checkMinimal(t, b, m)
		if got := ranks(m); !reflect.DeepEqual(got, []int{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}) {
			t.Errorf("over F_%d[x, y]/(x^2, y^2): ranks %v", p, got)
		}
	}
	// exr:resl-truncated-hull has the dual statement: x and x^{n-1} in turn.
	c := Truncated(2, 5)
	m = c.Resolve(1, c.ResidueField(), 6)
	checkMinimal(t, c, m)
	for n, d := range m {
		want := []int64{0, 1, 0, 0, 0}
		if n%2 == 1 {
			want = []int64{0, 0, 0, 0, 1}
		}
		if !reflect.DeepEqual(d.Cols, [][]int64{want}) {
			t.Errorf("d_%d = %v", n+1, d.Cols)
		}
	}
}

// Two lifts of the identity of k, from the minimal resolution to a longer
// one with an extra contractible summand in the degrees 0 and -1.
func TestLiftHomotopy(t *testing.T) {
	for _, a := range []Algebra{Truncated(2, 2), Truncated(3, 3), Truncated(5, 2, 2), Truncated(2, 2, 3)} {
		p := a.Resolve(1, a.ResidueField(), 5)
		// Q_0 = R^2 with two generators 1 and 1: the kernel of Q_0 -> k.
		k := [][]int64{append(unit(a, 1), unit(a, a.P-1)...)}
		for _, v := range a.ResidueField() {
			k = append(k, append(append([]int64(nil), v...), make([]int64, a.Dim)...))
			k = append(k, append(make([]int64, a.Dim), v...))
		}
		q := a.Resolve(2, k, 5)
		if got := ranks(q)[1]; got != ranks(p)[1]+1 {
			t.Fatalf("Q_1 has rank %d", got)
		}
		zeroR := make([]int64, a.Dim)
		f0 := Map{Rank: 2, Cols: [][]int64{append(unit(a, 1), zeroR...)}}
		g0 := Map{Rank: 2, Cols: [][]int64{append(append([]int64(nil), zeroR...), unit(a, 1)...)}}
		f, err := a.Lift(f0, p, q)
		if err != nil {
			t.Fatal(err)
		}
		g, err := a.Lift(g0, p, q)
		if err != nil {
			t.Fatal(err)
		}
		var d []Map
		for n := range f {
			if n > 0 {
				for j, c := range p[n-1].Cols {
					if !zero(a.sub(a.Apply(q[n-1], f[n].Cols[j]), a.Apply(f[n-1], c), 1)) {
						t.Fatal("the lift does not commute with d")
					}
				}
			}
			d = append(d, a.Minus(f[n], g[n]))
		}
		s, err := a.Homotopy(d, p, q)
		if err != nil {
			t.Fatal(err)
		}
		for n := range s {
			for j := range d[n].Cols {
				v := a.sub(d[n].Cols[j], a.Apply(q[n], s[n].Cols[j]), 1)
				if n > 0 {
					v = a.sub(v, a.Apply(s[n-1], p[n-1].Cols[j]), 1)
				}
				if !zero(v) {
					t.Fatalf("t_%d is not ds + sd", n)
				}
			}
		}
		// The maps 1 -> (1, 0) and 1 -> 0 do not lift the same map.
		if _, err := a.Homotopy([]Map{f0}, p, q); err != ErrNoSolution {
			t.Error("a homotopy between lifts of different maps")
		}
	}
}

func unit(a Algebra, c int64) []int64 {
	v := make([]int64, a.Dim)
	v[0] = c
	return v
}

func cohomology(t *testing.T, c chcx.Complex) map[int]chcx.Group {
	t.Helper()
	h, err := chcx.Cohomology(c)
	if err != nil {
		t.Fatal(err)
	}
	return h
}

func two(m chcx.Matrix) chcx.Complex {
	return chcx.Complex{Low: -1, Dims: []int{len(m[0]), len(m)}, Diff: []chcx.Matrix{m}}
}

func isGroup(g chcx.Group, rank int, torsion ...int64) bool {
	return g.Rank == rank && len(g.Torsion) == len(torsion) &&
		(len(torsion) == 0 || reflect.DeepEqual(g.Torsion, torsion))
}

// Sections 3.1 and 3.4, and exr:resl-zn-over-z.
func TestIntegers(t *testing.T) {
	h := cohomology(t, two(chcx.Matrix{{1, 1}, {1, -1}}))
	if !isGroup(h[-1], 0) || !isGroup(h[0], 0, 2) {
		t.Errorf("the second person: %v", h)
	}
	if r := chcx.RankMod(chcx.Matrix{{1, 1}, {1, -1}}, 2); r != 1 {
		t.Errorf("rank %d modulo 2", r)
	}
	for theta := int64(-5); theta <= 5; theta++ {
		h = cohomology(t, two(chcx.Matrix{{2, theta}, {0, 2}}))
		if theta%2 != 0 && !isGroup(h[0], 0, 4) || theta%2 == 0 && !isGroup(h[0], 0, 2, 2) {
			t.Errorf("theta = %d: %v", theta, h[0])
		}
	}
	for m := int64(1); m <= 12; m++ {
		for n := int64(1); n <= 12; n++ {
			kernel, g := 0, m
			for r := int64(0); r < m; r++ {
				if n*r%m == 0 {
					kernel++
				}
			}
			for b := n; b != 0; {
				g, b = b, g%b
			}
			if int64(kernel) != g {
				t.Errorf("m = %d, n = %d: %d", m, n, kernel)
			}
		}
	}
}

// groupRing gives the matrix over Z of a matrix over Z[C_2] whose entries
// are pairs u + v g.
func groupRing(m [][][2]int64) chcx.Matrix {
	r := chcx.Zero(2*len(m), 2*len(m[0]))
	for i, row := range m {
		for j, e := range row {
			r[2*i][2*j], r[2*i][2*j+1] = e[0], e[1]
			r[2*i+1][2*j], r[2*i+1][2*j+1] = e[1], e[0]
		}
	}
	return r
}

// The resolution of Z/2 over Z[C_2], eq:resl-over-zc2.
func TestGroupRing(t *testing.T) {
	two, zero := [2]int64{2, 0}, [2]int64{0, 0}
	plus, minus := [2]int64{1, 1}, [2]int64{1, -1}
	neg := func(e [2]int64) [2]int64 { return [2]int64{-e[0], -e[1]} }
	const n = 6
	c := chcx.Complex{Low: -n}
	for i := n; i >= 1; i-- {
		c.Dims = append(c.Dims, 4)
		var d [][][2]int64
		switch {
		case i == 1:
			d = [][][2]int64{{two, minus}}
		case i%2 == 0:
			d = [][][2]int64{{neg(minus), zero}, {two, plus}}
		default:
			d = [][][2]int64{{neg(plus), zero}, {two, minus}}
		}
		m := groupRing(d)
		c.Diff = append(c.Diff, m)
		// After the tensor product with Z/2 every map is 0: g acts as 1.
		for _, row := range d {
			for _, e := range row {
				if (e[0]+e[1])%2 != 0 {
					t.Errorf("d_%d is not 0 on Z/2", i)
				}
			}
		}
	}
	c.Dims = append(c.Dims, 2)
	h := cohomology(t, c)
	for i := -n + 1; i < 0; i++ {
		if !isGroup(h[i], 0) {
			t.Errorf("H^%d = %v", i, h[i])
		}
	}
	if !isGroup(h[0], 0, 2) {
		t.Errorf("H^0 = %v", h[0])
	}
}
