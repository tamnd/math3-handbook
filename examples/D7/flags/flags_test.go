package flags

import (
	"math/big"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

var (
	point = Graph{N: 1}
	empty = Graph{N: 3}
	edge3 = New(3, [2]int{0, 1})
	c5    = New(5, [2]int{0, 1}, [2]int{1, 2}, [2]int{2, 3}, [2]int{3, 4}, [2]int{4, 0})
)

func edgeDensity(g Graph) *big.Rat { return rat(int64(g.Edges()), int64(g.N*(g.N-1)/2)) }

func TestLists(t *testing.T) {
	s := NewLister()
	for n, want := range []int{1, 1, 2, 4, 11, 34, 156} {
		if m := len(s.Flags(Graph{}, n, All)); m != want {
			t.Errorf("%d graphs on %d vertices", m, n)
		}
	}
	for _, c := range []struct {
		sigma Graph
		l     int
		ok    func(Graph) bool
		want  int
	}{{Graph{}, 5, TriangleFree, 14}, {point, 3, All, 6}, {point, 3, TriangleFree, 5}, {empty, 4, TriangleFree, 8},
		{edge3, 4, TriangleFree, 6}, {New(2, [2]int{0, 1}), 3, All, 4}} {
		if m := len(s.Flags(c.sigma, c.l, c.ok)); m != c.want {
			t.Errorf("type %v, %d vertices: %d flags", c.sigma, c.l, m)
		}
	}
}

// The chain rule for all flags with 0 or 1 root in all graphs on 5 vertices.
func TestChain(t *testing.T) {
	s := NewLister()
	for k, sigma := range []Graph{{}, point} {
		for _, g := range s.Flags(sigma, 5, All) {
			for l := k; l <= 4; l++ {
				for _, f := range s.Flags(sigma, l, All) {
					for m := l; m <= 4; m++ {
						sum := new(big.Rat)
						for _, h := range s.Flags(sigma, m, All) {
							sum.Add(sum, new(big.Rat).Mul(s.Density(f, h, k), s.Density(h, g, k)))
						}
						if sum.Cmp(s.Density(f, g, k)) != 0 {
							t.Fatalf("chain rule fails for %v in %v", f, g)
						}
					}
				}
			}
		}
	}
}

func TestSemidefinite(t *testing.T) {
	m := func(a, b, c int64) [][]*big.Rat { return [][]*big.Rat{{rat(a, 1), rat(b, 1)}, {rat(b, 1), rat(c, 1)}} }
	for _, c := range []struct {
		q    [][]*big.Rat
		want bool
	}{{m(1, -1, 1), true}, {m(0, 0, 1), true}, {m(0, 1, 1), false}, {m(1, 2, 3), false}, {m(1, 2, 4), true}, {m(0, 0, -1), false}} {
		if Semidefinite(c.q) != c.want {
			t.Errorf("%v", c.q)
		}
	}
}

func check(t *testing.T, s *Lister, c Certificate, want *big.Rat) []*big.Rat {
	t.Helper()
	b, v, err := s.Check(c)
	if err != nil || b.Cmp(want) != 0 {
		t.Errorf("bound %v instead of %v: %v", b, want, err)
	}
	return v
}

// One square with one root proves the theorems of Mantel and Goodman.
func TestMantelGoodman(t *testing.T) {
	s := NewLister()
	list := s.Flags(point, 2, All) // no edge, edge
	mantel := Squares(point, 2, list, []*big.Rat{rat(1, 2)}, [][]int64{{1, -1}})
	check(t, s, Certificate{3, TriangleFree, edgeDensity, []Block{mantel}}, rat(1, 2))
	goodman := Squares(point, 2, list, []*big.Rat{rat(3, 4)}, [][]int64{{1, -1}})
	mixed := func(g Graph) *big.Rat {
		if e := g.Edges(); e == 1 || e == 2 {
			return rat(1, 1)
		}
		return rat(0, 1)
	}
	check(t, s, Certificate{3, All, mixed, []Block{goodman}}, rat(3, 4))
}

// Turán's density of K_4 from graphs on 4 vertices.
func TestCompleteFour(t *testing.T) {
	s := NewLister()
	free := func(g Graph) bool { return g.N < 4 || g.Edges() < 6 }
	pair := New(2, [2]int{0, 1})
	fl := s.Flags(pair, 3, free) // the new vertex is adjacent to no root, to 0, to 1, to both
	if len(fl) != 4 || !fl[1].Has(0, 2) || !fl[2].Has(1, 2) || fl[3].Edges() != 3 {
		t.Fatal("order of the flags")
	}
	v := check(t, s, Certificate{4, free, edgeDensity, []Block{
		Squares(point, 2, s.Flags(point, 2, free), []*big.Rat{rat(1, 6)}, [][]int64{{-2, 1}}),
		Squares(pair, 3, fl, []*big.Rat{rat(1, 4)}, [][]int64{{0, 1, 1, -2}}),
	}}, rat(2, 3))
	if len(v) != 10 {
		t.Errorf("%d graphs", len(v))
	}
}

// Names of the flags of the pentagon certificate, in the order of Section 10.6.
var (
	pointFlags = []Graph{New(3), New(3, [2]int{0, 1}), New(3, [2]int{1, 2}), New(3, [2]int{0, 1}, [2]int{0, 2}),
		New(3, [2]int{0, 1}, [2]int{1, 2})}
)

// neighbors lists the flags on 4 vertices of a type on 3 vertices by the set of roots adjacent to the last vertex.
func neighbors(sigma Graph, sets ...[]int) []Graph {
	var out []Graph
	for _, a := range sets {
		g := sigma
		g.N = 4
		for _, x := range a {
			g.Adj[x] |= 1 << 3
			g.Adj[3] |= 1 << x
		}
		out = append(out, g)
	}
	return out
}

// pentagon returns the seven squares: the type, the coefficient and the flags with their numbers.
func pentagon() []Block {
	one := neighbors(empty, nil, []int{0}, []int{1}, []int{2}, []int{0, 1}, []int{0, 2}, []int{1, 2}, []int{0, 1, 2})
	two := neighbors(edge3, nil, []int{0}, []int{1}, []int{2}, []int{0, 2}, []int{1, 2})
	sq := func(sigma Graph, l int, list []Graph, c *big.Rat, v ...int64) Block {
		return Squares(sigma, l, list, []*big.Rat{c}, [][]int64{v})
	}
	return []Block{
		sq(point, 3, pointFlags, rat(3, 2), 4, -7, -20, 0, 5),
		sq(point, 3, pointFlags, rat(45, 2), 0, -3, 2, 0, 1),
		sq(point, 3, pointFlags, rat(27, 1), 0, 1, -2, 0, 0),
		sq(empty, 4, one, rat(196, 1), 0, 1, 1, 1, -1, -1, -1, 0),
		sq(edge3, 4, two, rat(444, 1), 0, 1, -1, 0, 3, -3),
		sq(edge3, 4, two, rat(474, 1), 0, 0, 0, 0, 1, -1),
		sq(edge3, 4, two, rat(138, 1), -2, 0, 0, 4, 1, 1),
	}
}

// The fourteen graphs of Section 10.6 and the numbers of the table there: 30 times the average of each square.
var table = []struct {
	edges [][2]int
	n     [7]int64
	slack int64
}{
	{nil, [7]int64{480, 0, 0, 0, 0, 0, 0}, 0},
	{[][2]int{{0, 1}}, [7]int64{-624, 0, 0, 0, 0, 0, 12}, 0},
	{[][2]int{{0, 1}, {0, 2}}, [7]int64{-524, 36, 4, 3, 0, 0, 0}, 0},
	{[][2]int{{0, 1}, {2, 3}}, [7]int64{1536, -40, -8, 12, 0, 0, -24}, 492},
	{[][2]int{{0, 1}, {0, 2}, {0, 3}}, [7]int64{-408, 0, 0, 0, 3, 0, 0}, 0},
	{[][2]int{{0, 1}, {0, 2}, {1, 3}}, [7]int64{1256, 8, 4, -3, -1, 0, -4}, 132},
	{[][2]int{{0, 1}, {0, 2}, {3, 4}}, [7]int64{580, -4, -12, -6, 0, 0, 0}, 1440},
	{[][2]int{{0, 1}, {0, 2}, {0, 3}, {0, 4}}, [7]int64{480, 0, 0, 0, 0, 0, 0}, 0},
	{[][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 4}}, [7]int64{28, -28, -8, -3, 6, 0, -4}, 0},
	{[][2]int{{0, 1}, {0, 2}, {1, 3}, {2, 3}}, [7]int64{1072, -32, 16, 6, -4, 0, 0}, 0},
	{[][2]int{{0, 1}, {0, 2}, {1, 3}, {2, 4}}, [7]int64{252, 28, -2, 3, -6, 0, 8}, 738},
	{[][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 4}, {2, 4}}, [7]int64{-636, -12, 0, 0, 3, 1, 1}, 0},
	{[][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}}, [7]int64{740, 100, 10, 0, -45, -5, 5}, 0},
	{[][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 4}, {2, 4}, {3, 4}}, [7]int64{300, 12, 0, 0, 0, 0, 0}, 0},
}

func TestPentagon(t *testing.T) {
	s := NewLister()
	isC5 := func(g Graph) *big.Rat {
		if s.Class(g, 0) == s.Class(c5, 0) {
			return rat(625, 1)
		}
		return rat(0, 1)
	}
	blocks := pentagon()
	check(t, s, Certificate{5, TriangleFree, isC5, blocks}, rat(24, 1))
	seen := map[uint64]bool{}
	inside := 0
	for i, row := range table {
		g := New(5, row.edges...)
		seen[s.Class(g, 0)] = true
		sum := isC5(g)
		for j, b := range blocks {
			c := []*big.Rat{rat(3, 2), rat(45, 2), rat(27, 1), rat(196, 1), rat(444, 1), rat(474, 1), rat(138, 1)}[j]
			v := s.Value(g, b)
			if v.Cmp(new(big.Rat).Mul(c, rat(row.n[j], 30))) != 0 {
				t.Errorf("graph %d, square %d: %v", i+1, j+1, new(big.Rat).Quo(v, c))
			}
			sum.Add(sum, v)
		}
		if sum.Add(sum, rat(row.slack, 30)); sum.Cmp(rat(24, 1)) != 0 {
			t.Errorf("graph %d: sum %v", i+1, sum)
		}
		if l := s.Limit(g, c5); (l.Sign() > 0) != (row.slack == 0) {
			t.Errorf("graph %d: density %v in the blow-up, slack %d", i+1, l, row.slack)
		} else if l.Sign() > 0 {
			inside++
		}
	}
	if len(seen) != 14 || inside != 10 || s.Limit(c5, c5).Cmp(rat(24, 625)) != 0 {
		t.Errorf("%d graphs, %d in the blow-up", len(seen), inside)
	}
}

// The least number of triangles in a graph and its complement together.
func TestOneColor(t *testing.T) {
	for n, want := range map[int]int{3: 0, 4: 0, 5: 0, 6: 2, 7: 4} {
		least := n * n * n
		for code := range uint32(1) << (n * (n - 1) / 2) {
			least = min(least, OneColor(n, code))
		}
		if least != want {
			t.Errorf("n = %d: %d", n, least)
		}
	}
}
