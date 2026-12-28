package classical

import (
	"math/big"
	"math/bits"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A15/linear"
	"github.com/tamnd/math3-handbook/examples/A15/permgroup"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func equal(t *testing.T, name string, got, want any) {
	t.Helper()
	if got != want {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// The orders of thm:liet-table for groups whose order is known from elsewhere,
// and for the classical groups by thm:liet-orders.
func TestTable(t *testing.T) {
	for _, c := range []struct {
		kind string
		m, q int
		want string
	}{
		{"A", 1, 2, "6"}, {"A", 1, 4, "60"}, {"A", 1, 5, "60"}, {"A", 1, 9, "360"}, {"A", 1, 8, "504"}, {"A", 2, 2, "168"}, {"A", 3, 2, "20160"},
		{"2A", 2, 2, "72"}, {"2A", 2, 3, "6048"}, {"2A", 3, 2, "25920"},
		{"C", 2, 2, "720"}, {"C", 2, 3, "25920"}, {"C", 3, 2, "1451520"},
		{"D", 4, 2, "174182400"}, {"2D", 4, 2, "197406720"}, {"3D4", 0, 2, "211341312"},
		{"G2", 0, 2, "12096"}, {"G2", 0, 3, "4245696"}, {"F4", 0, 2, "3311126603366400"},
		{"2B2", 0, 2, "20"}, {"2B2", 0, 8, "29120"}, {"2G2", 0, 3, "1512"}, {"2F4", 0, 2, "35942400"},
	} {
		equal(t, c.kind, Simple(c.kind, c.m, c.q).String(), c.want)
	}
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		k := field(q)
		for m := 2; m <= 4; m++ {
			two := gcd(2, q-1)
			equal(t, "C", multiple(Simple("C", m, q), two), Symplectic(k, m).Order(0).String())
			if two == 2 && m == 3 {
				equal(t, "B", multiple(Simple("B", m, q), 4), Orthogonal(k, 2*m+1, 0, 1).Order(0).String())
			}
		}
	}
}

// multiple returns kn in decimal.
func multiple(n *big.Int, k int) string {
	return new(big.Int).Mul(n, big.NewInt(int64(k))).String()
}

// ex:liet-average: the average number of fixed vectors is the number of orbits.
func TestAverage(t *testing.T) {
	r := rand.New(rand.NewPCG(20, 26))
	for _, c := range []struct {
		name   string
		f      *Form
		orbits float64
	}{{"Sp_6(2)", Symplectic(field(2), 3), 2}, {"O_6^+(2)", Orthogonal(field(2), 6, 1, 0), 3}} {
		vs, sum := c.f.Vectors(), 0
		const elements = 20000
		for range elements {
			g := c.f.Random(r)
			for _, v := range vs {
				if slices.Equal(c.f.Apply(g, v), v) {
					sum++
				}
			}
		}
		average := float64(sum) / elements
		t.Logf("%s: %.3f", c.name, average)
		if average < c.orbits-0.1 || average > c.orbits+0.1 {
			t.Errorf("%s: average %.3f, but %v orbits", c.name, average, c.orbits)
		}
	}
}

// isotropicPoints returns the isotropic points of f, and for each of them the
// numbers of the collinear ones.
func isotropicPoints(f *Form) (points [][]int, near [][]int) {
	for _, v := range f.Points(f.N) {
		if f.Value(v) == 0 {
			points = append(points, v)
		}
	}
	near = make([][]int, len(points))
	for i, v := range points {
		for j, w := range points {
			if i != j && f.B(v, w) == 0 {
				near[i] = append(near[i], j)
			}
		}
	}
	return points, near
}

// The numbers of points and of totally isotropic planes.
func TestPlanes(t *testing.T) {
	for _, c := range []struct {
		name           string
		f              *Form
		points, planes int
	}{
		{"Sp_4(2)", Symplectic(field(2), 2), 15, 15},
		{"Sp_4(3)", Symplectic(field(3), 2), 40, 40},
		{"Sp_4(4)", Symplectic(field(4), 2), 85, 85},
		{"Sp_6(2)", Symplectic(field(2), 3), 63, 315},
		{"GU_3(3)", Unitary(field(9), 3), 28, 0},
		{"GU_4(2)", Unitary(field(4), 4), 45, 27},
		{"O_6^+(2)", Orthogonal(field(2), 6, 1, 0), 35, 105},
	} {
		points, near := isotropicPoints(c.f)
		pairs := 0
		for _, js := range near {
			pairs += len(js)
		}
		size := c.f.Field.Q + 1
		equal(t, c.name+" points", len(points), c.points)
		equal(t, c.name+" planes", pairs/(size*(size-1)), c.planes)
	}
}

// ex:liet-psu33: two isotropic points span a plane with four isotropic points.
func TestSecants(t *testing.T) {
	f := Unitary(field(9), 3)
	points, _ := isotropicPoints(f)
	for i, u := range points {
		for _, v := range points[:i] {
			n := 0
			for _, w := range points {
				if f.Det(linear.Mat{u, v, w}) == 0 {
					n++
				}
			}
			if n != 4 {
				t.Fatalf("%d isotropic points in the plane of %v and %v", n, u, v)
			}
		}
	}
	equal(t, "secant lines", len(points)*(len(points)-1)/(4*3), 63)
}

// frames counts the sets of n pairwise orthogonal points that are not
// isotropic, and the points that are not isotropic.
func frames(f *Form) (points, count int) {
	var ps [][]int
	for _, v := range f.Points(f.N) {
		if f.Value(v) != 0 {
			ps = append(ps, v)
		}
	}
	var extend func(chosen [][]int, from int)
	extend = func(chosen [][]int, from int) {
		if len(chosen) == f.N {
			count++
			return
		}
		for i := from; i < len(ps); i++ {
			if !slices.ContainsFunc(chosen, func(v []int) bool { return f.B(v, ps[i]) != 0 }) {
				extend(append(slices.Clone(chosen), ps[i]), i+1)
			}
		}
	}
	extend(nil, 0)
	return len(ps), count
}

func TestFrames(t *testing.T) {
	points, count := frames(Unitary(field(4), 3))
	equal(t, "GU_3(2) points", points, 12)
	equal(t, "GU_3(2) triples", count, 4)
	points, count = frames(Unitary(field(4), 4))
	equal(t, "GU_4(2) points", points, 40)
	equal(t, "GU_4(2) frames", count, 40)
}

// derived returns generators of the derived group of the group of gens.
func derived(gens []perm.Perm) (d []perm.Perm) {
	n := len(gens[0])
	d = append(d, perm.Identity(n))
	add := func(x perm.Perm) {
		if !permgroup.New(n, d).Contains(x) {
			d = append(d, x)
		}
	}
	for _, g := range gens {
		for _, h := range gens {
			add(perm.Mul(perm.Mul(g, h), perm.Mul(g.Inv(), h.Inv())))
		}
	}
	for i := 0; i < len(d); i++ {
		for _, g := range gens {
			add(perm.Mul(perm.Mul(g, d[i]), g.Inv()))
		}
	}
	return d
}

// series returns the orders of the derived series, until it stops.
func series(gens []perm.Perm) (orders []int64) {
	for {
		order := permgroup.New(len(gens[0]), gens).Order().Int64()
		if len(orders) > 0 && order == orders[len(orders)-1] {
			return orders
		}
		orders, gens = append(orders, order), derived(gens)
	}
}

// PSU_3(2) and O_4^+(2) are solvable, PSp_4(2) has a simple group of order 360
// as its derived group, and the small groups Omega have the stated orders.
func TestDerived(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 2))
	su := func(f *Form) (gens []linear.Mat) {
		for len(gens) < 8 {
			if g := f.Random(r); f.Det(g) == 1 {
				gens = append(gens, g)
			}
		}
		return gens
	}
	all := func(f *Form) (gens []linear.Mat) {
		for range 8 {
			gens = append(gens, f.Random(r))
		}
		return gens
	}
	u3, u4, sp42, sp43 := Unitary(field(4), 3), Unitary(field(4), 4), Symplectic(field(2), 2), Symplectic(field(3), 2)
	o4, o6 := Orthogonal(field(2), 4, 1, 0), Orthogonal(field(2), 6, 1, 0)
	for _, c := range []struct {
		name string
		gens []perm.Perm
		want []int64
	}{
		{"PSU_3(2)", u3.OnPoints(su(u3)...), []int64{72, 18, 9, 1}},
		{"PSU_4(2)", u4.OnPoints(su(u4)...), []int64{25920}},
		{"PSp_4(2)", sp42.OnPoints(all(sp42)...), []int64{720, 360}},
		{"PSp_4(3)", sp43.OnPoints(all(sp43)...), []int64{25920}},
		{"O_4^+(2)", o4.OnVectors(all(o4)...), []int64{72, 18, 9, 1}},
		{"O_6^+(2)", o6.OnVectors(all(o6)...), []int64{40320, 20160}},
	} {
		if got := series(c.gens); !slices.Equal(got, c.want) {
			t.Errorf("%s: derived series %v, want %v", c.name, got, c.want)
		}
	}
}

// exr:liet-zeros and exr:liet-sp-forms: all quadratic forms on F_2^4, and the
// types of those that have the polar form of Sp_4(2) or Sp_6(2).
func TestFormsTwo(t *testing.T) {
	k := field(2)
	zeros := map[int]bool{}
	for code := range 1 << 10 {
		f := &Form{Field: k, Kind: Quadratic, N: 4, Gram: linear.Diag(0, 0, 0, 0), Diag: make([]int, 4)}
		for i := range 4 {
			f.Diag[i], code = code%2, code/2
			for j := range i {
				f.Gram[i][j], f.Gram[j][i], code = code%2, code%2, code/2
			}
		}
		zeros[len(f.Isotropic())+1] = true
	}
	equal(t, "numbers of zeros", len(zeros), 6)
	for _, z := range []int{4, 6, 8, 10, 12, 16} {
		equal(t, "number of zeros", zeros[z], true)
	}
	for m, want := range map[int][2]int{2: {10, 6}, 3: {36, 28}} {
		sp, types := Symplectic(k, m), map[int]int{}
		for code := range 1 << sp.N {
			f := &Form{Field: k, Kind: Quadratic, N: sp.N, Gram: sp.Gram, Diag: make([]int, sp.N)}
			for i := range f.Diag {
				f.Diag[i] = code >> i & 1
			}
			types[len(f.Isotropic())]++
		}
		plus, minus := Orthogonal(k, 2*m, 1, 0), Orthogonal(k, 2*m, -1, 0)
		equal(t, "type +", types[plus.Zeros(1)], want[0])
		equal(t, "type -", types[minus.Zeros(-1)], want[1])
	}
}

// exr:liet-two-squares: the number of solutions of x^2 + y^2 = c.
func TestSquares(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9, 25, 27} {
		k, count := field(q), map[int]int{}
		for x := range q {
			for y := range q {
				count[k.Add[k.Mul[x][x]][k.Mul[y][y]]]++
			}
		}
		for c := 1; c < q; c++ {
			equal(t, "x^2 + y^2 = c", count[c], q-[]int{0, 1, 0, -1}[q%4])
		}
	}
}

// exr:liet-s8: the totally isotropic subspaces of dimension 3 of the space of
// even subsets, and the orbits on the 35 divisions.
func TestThreeSpaces(t *testing.T) {
	s := EvenSets{8}
	quarter := func(x int) bool { return bits.OnesCount(uint(x))%4 == 0 }
	var points []int
	for _, y := range s.Classes() {
		if y != 0 && quarter(y) {
			points = append(points, y)
		}
	}
	equal(t, "divisions", len(points), 35)
	near := func(x, y int) bool { return x != y && bits.OnesCount(uint(x&y))%2 == 0 }
	sum := func(x, y int) int { return s.Class(x ^ y) }
	spaces := map[[7]int]bool{}
	for _, x := range points {
		for _, y := range points {
			for _, z := range points {
				if near(x, y) && near(x, z) && near(y, z) && z != sum(x, y) {
					v := [7]int{x, y, z, sum(x, y), sum(x, z), sum(y, z), sum(sum(x, y), z)}
					slices.Sort(v[:])
					spaces[v] = true
				}
			}
		}
	}
	equal(t, "subspaces of dimension 3", len(spaces), 30)
	swap := func(x int) int { // exchanges the first two letters
		return s.Class(x&^3 | x&1<<1 | x>>1&1)
	}
	for v := range spaces {
		w := v
		for i := range w {
			w[i] = swap(w[i])
		}
		slices.Sort(w[:])
		if v == w {
			t.Errorf("a transposition fixes %v", v)
		}
	}
	split := map[int]int{}
	for _, y := range points {
		common := bits.OnesCount(uint(points[0] & y))
		split[min(common, 4-common)]++
	}
	equal(t, "the division itself", split[0], 1)
	equal(t, "divisions 3 + 1", split[1], 16)
	equal(t, "divisions 2 + 2", split[2], 18)
}
