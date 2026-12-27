package integer

import (
	"fmt"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

func same(t *testing.T, what string, got, want any) {
	t.Helper()
	if g, w := fmt.Sprint(got), fmt.Sprint(want); g != w {
		t.Errorf("%s: got %s, want %s", what, g, w)
	}
}

func str(x []*big.Rat) (s []string) {
	for _, v := range x {
		s = append(s, v.RatString())
	}
	return s
}

func show(r polyhedra.Row) string { return fmt.Sprint(str(r.A), " <= ", r.B.RatString()) }

var triangle = [][]int{{1, 1, 0}, {1, 0, 1}, {0, 1, 1}}

func TestDeterminants(t *testing.T) {
	same(t, "triangle", Det(triangle), -2)
	ok, r, c := ByDeterminants(triangle)
	same(t, "smallest bad part", fmt.Sprint(ok, r, c), "false [0 1 2] [0 1 2]")
	// the cycle with k vertices has the determinant 1 + (−1)^(k−1)
	for k := 3; k <= 9; k++ {
		var e []Arc
		for v := range k {
			e = append(e, Arc{v, (v + 1) % k})
		}
		same(t, "cycle", Det(Edges(k, e)), 2*(k%2))
	}
	// the matrix of the first exercise
	a := [][]int{{1, 1, 0, 1}, {-1, 0, 1, 0}, {0, -1, -1, 0}}
	ok, _, _ = ByDeterminants(a)
	same(t, "exercise", ok, true)
	// the two matrices in the theorem of Seymour
	s1 := [][]int{{1, -1, 0, 0, -1}, {-1, 1, -1, 0, 0}, {0, -1, 1, -1, 0}, {0, 0, -1, 1, -1}, {-1, 0, 0, -1, 1}}
	s2 := [][]int{{1, 1, 1, 1, 1}, {1, 1, 1, 0, 0}, {1, 0, 1, 1, 0}, {1, 0, 0, 1, 1}, {1, 1, 0, 0, 1}}
	for _, s := range [][][]int{s1, s2} {
		ok, _, _ = ByDeterminants(s)
		same(t, "Seymour", ok, true)
	}
	// the matrix of the figure
	m := [][]int{{1, 1, 0, 0}, {1, 0, 1, 1}, {0, 1, 1, 1}, {0, 0, 1, 0}}
	same(t, "bad part of the figure", Det(Submatrix(m, []int{0, 1, 2}, []int{0, 1, 2})), -2)
	ok, r, c = ByDeterminants(m)
	same(t, "figure", fmt.Sprint(ok, r, c), "false [0 1 2] [0 1 2]")
}

func TestColors(t *testing.T) {
	same(t, "triangle", Coloring(triangle, []int{0, 1, 2}), []int{})
	rng := rand.New(rand.NewPCG(3, 7))
	yes := 0
	for range 1000 {
		a := make([][]int, 4)
		for i := range a {
			a[i] = make([]int, 4)
			for j := range a[i] {
				a[i][j] = rng.IntN(3) - 1
			}
		}
		p, _, _ := ByDeterminants(a)
		q, _ := ByColors(a)
		if p != q {
			t.Fatalf("the two tests differ at %v", a)
		}
		if p {
			yes++
		}
	}
	same(t, "totally unimodular ones of 1000", yes, 117)
}

func TestIntervals(t *testing.T) {
	// interval rows and one row whose columns are intervals: together the triangle
	ok, _, _ := ByDeterminants([][]int{{1, 1, 0}, {0, 1, 1}, {1, 0, 1}})
	same(t, "mixture", ok, false)
	// shifts of two blocks on a day with three blocks
	round := [][]int{{1, 0, 1}, {1, 1, 0}, {0, 1, 1}}
	same(t, "over midnight", Det(round), 2)
	tab, err := Staff(round, []int{1, 1, 1}, []int{1, 1, 1})
	same(t, "over midnight, plan", fmt.Sprint(str(tab.X()), tab.Z.RatString(), err), "[1/2 1/2 1/2]-3/2<nil>")
}

func TestShifts(t *testing.T) {
	var pay []int
	for _, s := range Shifts() {
		pay = append(pay, s.Pay)
	}
	a := Hours(Shifts(), 8)
	ok, _, _ := ByDeterminants(a)
	same(t, "shifts", ok, true)
	tab, err := Staff(a, pay, []int{2, 2, 3, 5, 4, 3, 3, 2})
	same(t, "plan", fmt.Sprint(str(tab.X()), tab.Z.RatString(), err), "[2 1 1 0 2 2]-57<nil>")
	same(t, "prices", str(tab.Y()), "[3 0 4 2 2 0 7 0]")
	rng := rand.New(rand.NewPCG(8, 7))
	for range 300 {
		need := make([]int, 8)
		for h := range need {
			need[h] = rng.IntN(10)
		}
		tab, err := Staff(a, pay, need)
		if err != nil || fractional(tab.X()) >= 0 || fractional(tab.Y()) >= 0 {
			t.Fatalf("need %v: %v %v %v", need, str(tab.X()), str(tab.Y()), err)
		}
	}
}

func TestNetwork(t *testing.T) {
	// the tree of the figure, with the vertices 1 to 6 written as 0 to 5
	tree := []Arc{{0, 1}, {2, 1}, {1, 3}, {3, 4}, {5, 3}}
	arcs := []Arc{{0, 4}, {2, 5}, {4, 2}, {5, 0}}
	m := NetworkMatrix(tree, arcs)
	same(t, "figure", m, "[[1 0 0 -1] [0 1 -1 0] [1 1 -1 -1] [1 0 -1 0] [0 -1 0 1]]")
	ok, _, _ := ByDeterminants(m)
	same(t, "figure", ok, true)
	rng := rand.New(rand.NewPCG(5, 7))
	for range 100 {
		n := 3 + rng.IntN(4)
		var tree, arcs, star []Arc
		for v := 1; v < n; v++ {
			a := Arc{rng.IntN(v), v}
			if rng.IntN(2) == 0 {
				a = Arc{a.Head, a.Tail}
			}
			tree = append(tree, a)
		}
		for range 6 {
			arcs = append(arcs, Arc{rng.IntN(n), rng.IntN(n)})
		}
		ok, _, _ := ByDeterminants(NetworkMatrix(tree, arcs))
		same(t, "network matrix", ok, true)
		for v := range n {
			star = append(star, Arc{n, v})
		}
		same(t, "star", NetworkMatrix(star, arcs), Incidence(n, arcs))
	}
	// intervals from a path, and two chains of sets
	path := []Arc{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 5}, {5, 6}, {6, 7}, {7, 8}}
	var blocks []Arc
	for _, s := range Shifts() {
		blocks = append(blocks, Arc{s.First - 1, s.Last})
	}
	same(t, "path", NetworkMatrix(path, blocks), Hours(Shifts(), 8))
}

func TestPlane(t *testing.T) {
	c := polyhedra.Vec(5, 8)
	rows := []polyhedra.Row{polyhedra.R(6, 1, 1), polyhedra.R(45, 5, 9)}
	values, added, tab, done, err := CuttingPlanes(c, rows, 9)
	same(t, "values", str(values), "[165/4 41 81/2 40]")
	same(t, "rows", fmt.Sprint(show(added[0]), show(added[1]), show(added[2])), "[4 7] <= 35[3 5] <= 25[2 3] <= 15")
	same(t, "end", fmt.Sprint(str(tab.X()), done, err), "[0 5] true <nil>")
	first, _ := polyhedra.Solve(c, rows)
	same(t, "corner", str(first.X()), "[9/4 15/4]")
	cut := Round(rows, Weights(first, 1))
	same(t, "weights", str(Weights(first, 1)), "[3/4 1/4]")
	same(t, "one round", show(cut), "[2 3] <= 15")
	same(t, "halves", show(Round(rows, []*big.Rat{big.NewRat(1, 2), big.NewRat(1, 2)})), "[3 5] <= 25")
	// with this row the polygon is the integer hull
	all := []polyhedra.Row{rows[0], rows[1], cut, polyhedra.R(0, -1, 0), polyhedra.R(0, 0, -1)}
	corners := []string{}
	for _, v := range polyhedra.Corners(2, all) {
		corners = append(corners, fmt.Sprint(str(v)))
	}
	slices.Sort(corners)
	same(t, "corners", corners, "[[0 0] [0 5] [3 3] [6 0]]")
	points := 0
	for x := range 7 {
		for y := range 7 {
			if x+y <= 6 && 5*x+9*y <= 45 {
				points++
				if 2*x+3*y > 15 {
					t.Error("the cut removes", x, y)
				}
			}
		}
	}
	same(t, "whole points", points, 25)
}

func TestBlossom(t *testing.T) {
	half := big.NewRat(1, 2)
	for n := 3; n <= 7; n += 2 {
		var e []Arc
		for v := range n {
			for w := range v {
				e = append(e, Arc{w, v})
			}
		}
		var rows []polyhedra.Row
		var y []*big.Rat
		for _, a := range Edges(n, e) {
			rows, y = append(rows, row(1, a)), append(y, half)
		}
		one := make([]int, len(e))
		for i := range one {
			one[i] = 1
		}
		same(t, "blossom inequality", show(Round(rows, y)), show(row((n-1)/2, one)))
	}
}

var value, weight = []int{36, 23, 29, 14, 41}, []int{7, 4, 6, 3, 8}

func TestKnapsack(t *testing.T) {
	same(t, "smallest covers", SmallestCovers(weight, 15), "[[0 1 2] [0 2 3] [0 1 4] [0 2 4] [1 2 4] [0 3 4] [2 3 4]]")
	same(t, "lift 2, then 4", Lift(weight, 15, []int{0, 2, 4}, []int{1, 3}), "[1 1 1 0 1]")
	same(t, "lift 4, then 2", Lift(weight, 15, []int{0, 2, 4}, []int{3, 1}), "[1 0 1 1 1]")
	same(t, "lifted to 2", Lift([]int{4, 6, 3, 5, 8}, 11, []int{0, 1, 3}, []int{4, 2}), "[1 1 0 1 2]")
	p := Program{value, [][]int{weight}, []int{15}}
	root, _ := polyhedra.Solve(vec(value), p.Rows())
	same(t, "relaxation", root.Z.RatString()+fmt.Sprint(str(root.X())), "159/2[1 1 0 0 1/2]")
	for kind, want := range []string{"7 0 13", "5 3 14", "1 1 6"} {
		r, err := p.Solve(Cuts(kind))
		same(t, "run", fmt.Sprint(r.X, r.Value, err), "[0 1 0 1 1] 78 <nil>")
		same(t, "nodes, cuts, pivots", fmt.Sprint(len(r.Tree), r.Cuts, r.Pivots), want)
	}
	// each cover inequality is a facet of the polytope of its own things, and so is each lifted one of the whole one
	for _, C := range SmallestCovers(weight, 15) {
		var order []int
		for j := range weight {
			if !slices.Contains(C, j) {
				order = append(order, j)
			}
		}
		a := Lift(weight, 15, C, order)
		var on [][]*big.Rat
		for _, l := range Lines(value, weight, 15, value, 0) {
			sum, x := 0, make([]int, 5)
			for _, j := range l.X {
				sum += a[j]
				x[j] = 1
			}
			if sum > len(C)-1 {
				t.Error("not valid", a, l.X)
			}
			if sum == len(C)-1 {
				on = append(on, vec(x))
			}
		}
		same(t, "dimension of the face", polyhedra.Dim(on), 4)
	}
}

func TestLagrange(t *testing.T) {
	hours, limit := []int{2, 3, 2, 3, 6}, 7
	lines := Lines(value, weight, 15, hours, limit)
	same(t, "lines", len(lines), 19)
	price, bound, tried := BestPrice(lines)
	same(t, "price, bound", price.RatString()+" "+bound.RatString()+fmt.Sprint(str(tried)), "3 74[13/8 3]")
	for _, c := range []struct{ price, want string }{{"0", "78 [1 3 4]"}, {"1/4", "307/4"}, {"1", "76 [0 4]"}, {"3", "74"}, {"4", "77 [0 2]"}} {
		p, _ := new(big.Rat).SetString(c.price)
		v, l := Bound(lines, p)
		got := v.RatString()
		if len(c.want) > 6 {
			got += " " + fmt.Sprint(l.X)
		}
		same(t, "bound at "+c.price, got, c.want)
	}
	p := Program{value, [][]int{weight, hours}, []int{15, limit}}
	x, best := p.Search()
	same(t, "best", fmt.Sprint(x, best), "[1 0 1 0 0] 65")
	root, _ := polyhedra.Solve(vec(value), p.Rows())
	same(t, "relaxation", root.Z.RatString()+fmt.Sprint(str(root.X())), "394/5[1 1 2/5 0 1/5]")
	// the bound is the best value over the hull of the easy set with the hard condition
	var hull []polyhedra.Row
	var points [][]*big.Rat
	for _, l := range lines {
		x := make([]int, 5)
		for _, j := range l.X {
			x[j] = 1
		}
		points = append(points, vec(x))
	}
	hull = append(polyhedra.Facets(points), row(limit, hours))
	top, _ := polyhedra.Solve(vec(value), hull)
	same(t, "over the hull", top.Z.RatString()+fmt.Sprint(str(top.X())), "74[1 0 1/4 0 3/4]")
}

func TestNodes(t *testing.T) {
	want := map[[2]int]string{
		{6, 1}: "[183 37 17] [0 40 23] [451 137 88]", {8, 1}: "[455 109 73] [0 139 75] [1456 492 327]",
		{10, 1}: "[475 163 61] [0 226 80] [1742 741 352]", {12, 1}: "[1097 381 185] [0 560 221] [4669 2131 955]",
		{8, 3}: "[441 135 83] [0 223 113] [1373 761 449]",
	}
	for z, w := range want {
		n, m := z[0], z[1]
		var nodes, cuts, pivots [3]int
		for seed := range uint64(5) {
			p := Random(n, m, seed)
			x, best := p.Search()
			for k := range nodes {
				r, err := p.Solve(Cuts(k))
				if err != nil || r.Value != best || r.X == nil {
					t.Fatal(p, x, best, r.X, r.Value, err)
				}
				nodes[k] += len(r.Tree)
				cuts[k] += r.Cuts
				pivots[k] += r.Pivots
			}
		}
		same(t, "nodes, cuts, pivots", fmt.Sprint(nodes, cuts, pivots), w)
	}
}

func TestSigns(t *testing.T) {
	// rows with negative entries, right sides that no point satisfies, and ties
	rng := rand.New(rand.NewPCG(9, 7))
	empty := 0
	for range 150 {
		p := Program{C: make([]int, 5)}
		for j := range p.C {
			p.C[j] = rng.IntN(11) - 3
		}
		for range 3 {
			a := make([]int, 5)
			for j := range a {
				a[j] = rng.IntN(9) - 3
			}
			p.A, p.B = append(p.A, a), append(p.B, rng.IntN(8)-2)
		}
		p.A, p.B = append(p.A, []int{3, 5, 0, 4, 2}), append(p.B, 7)
		x, best := p.Search()
		if x == nil {
			empty++
		}
		for k := None; k <= Lifted; k++ {
			r, err := p.Solve(k)
			if err != nil || (r.X == nil) != (x == nil) || r.Value != best {
				t.Fatal(p, k, x, best, r.X, r.Value, err)
			}
		}
	}
	same(t, "programs without a solution", empty, 45)
}
