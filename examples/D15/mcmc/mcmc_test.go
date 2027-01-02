package mcmc

import (
	"math/big"
	"math/rand/v2"
	"testing"
)

// chromatic returns the number of proper q-colourings of g by inclusion and exclusion over the sets of edges,
// a count that does not list the colourings.
func chromatic(g *Graph, q int) int {
	var edges [][2]int
	for v, a := range g.Adj {
		for _, u := range a {
			if u > v {
				edges = append(edges, [2]int{v, u})
			}
		}
	}
	total := 0
	for s := 0; s < 1<<len(edges); s++ {
		parent := make([]int, g.N)
		for i := range parent {
			parent[i] = i
		}
		var find func(int) int
		find = func(i int) int {
			for parent[i] != i {
				i = parent[i]
			}
			return i
		}
		comp, k := g.N, 0
		for i, e := range edges {
			if s>>i&1 == 1 {
				k++
				a, b := find(e[0]), find(e[1])
				if a != b {
					parent[a] = b
					comp--
				}
			}
		}
		p := 1
		for i := 0; i < comp; i++ {
			p *= q
		}
		if k%2 == 1 {
			p = -p
		}
		total += p
	}
	return total
}

// independence returns the sum of lambda^|I| over the independent sets I inside the vertex set s, by the
// recursion Z(s) = Z(s - v) + lambda Z(s - N[v]).
func independence(g *Graph, s int, lambda *big.Rat) *big.Rat {
	if s == 0 {
		return big.NewRat(1, 1)
	}
	v := 0
	for s>>v&1 == 0 {
		v++
	}
	nv := s &^ (1 << v)
	closed := nv
	for _, u := range g.Adj[v] {
		closed &^= 1 << u
	}
	a := independence(g, nv, lambda)
	b := independence(g, closed, lambda)
	return a.Add(a, b.Mul(b, lambda))
}

// smallGraphs returns one graph from each isomorphism class of graphs with n vertices.
func smallGraphs(n int) []*Graph {
	var pairs [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			pairs = append(pairs, [2]int{i, j})
		}
	}
	idx := map[[2]int]int{}
	for k, p := range pairs {
		idx[p] = k
	}
	perms := Permutations(n)
	var out []*Graph
	for m := 0; m < 1<<len(pairs); m++ {
		canon := true
		for _, p := range perms {
			pm := 0
			for k, e := range pairs {
				if m>>k&1 == 1 {
					a, b := p[e[0]], p[e[1]]
					if a > b {
						a, b = b, a
					}
					pm |= 1 << idx[[2]int{a, b}]
				}
			}
			if pm < m {
				canon = false
				break
			}
		}
		if !canon {
			continue
		}
		var e [][2]int
		for k, p := range pairs {
			if m>>k&1 == 1 {
				e = append(e, p)
			}
		}
		out = append(out, NewGraph(n, e))
	}
	return out
}

func complete(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			e = append(e, [2]int{i, j})
		}
	}
	return NewGraph(n, e)
}

func connected(g *Graph) bool {
	seen := make([]bool, g.N)
	seen[0] = true
	stack, k := []int{0}, 1
	for len(stack) > 0 {
		x := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, y := range g.Adj[x] {
			if !seen[y] {
				seen[y] = true
				k++
				stack = append(stack, y)
			}
		}
	}
	return k == g.N
}

func TestCycleCounts(t *testing.T) {
	for n := 3; n <= 8; n++ {
		for q := 2; q <= 5; q++ {
			want := 1
			for i := 0; i < n; i++ {
				want *= q - 1
			}
			if n%2 == 0 {
				want += q - 1
			} else {
				want -= q - 1
			}
			if got := len(Colourings(Cycle(n), q, true)); got != want {
				t.Errorf("C_%d with %d colours: %d, want %d", n, q, got, want)
			}
		}
	}
	for _, c := range []struct{ n, q, want int }{{5, 3, 30}, {6, 3, 66}, {6, 4, 732}, {5, 5, 1020}, {6, 5, 4100}} {
		if got := len(Colourings(Cycle(c.n), c.q, true)); got != c.want {
			t.Errorf("C_%d, q = %d: %d, want %d", c.n, c.q, got, c.want)
		}
	}
}

func TestC5ThreeColours(t *testing.T) {
	st := Colourings(Cycle(5), 3, true)
	c := GlauberColouring(Cycle(5), 3, st)
	cl := c.ClosedClasses()
	if len(cl) != 2 || len(cl[0]) != 15 || len(cl[1]) != 15 {
		t.Fatalf("classes %v", cl)
	}
	for _, k := range cl {
		w := Winding(st[k[0]])
		if w != 1 && w != -1 {
			t.Errorf("winding %d", w)
		}
		for _, i := range k {
			if Winding(st[i]) != w {
				t.Errorf("winding not constant on a class")
			}
		}
	}
	if Winding(st[cl[0][0]]) == Winding(st[cl[1][0]]) {
		t.Errorf("the two classes have the same winding")
	}
}

func TestC6ThreeColours(t *testing.T) {
	st := Colourings(Cycle(6), 3, true)
	c := GlauberColouring(Cycle(6), 3, st)
	frozen, big := 0, 0
	for _, k := range c.ClosedClasses() {
		switch len(k) {
		case 1:
			frozen++
			if w := Winding(st[k[0]]); w != 2 && w != -2 {
				t.Errorf("frozen colouring with winding %d", w)
			}
		case 60:
			big++
		default:
			t.Errorf("class of size %d", len(k))
		}
	}
	if frozen != 6 || big != 1 {
		t.Errorf("frozen %d, classes of 60: %d", frozen, big)
	}
}

func TestManyColoursIrreducible(t *testing.T) {
	for _, c := range []struct{ n, q int }{{6, 4}, {5, 5}, {6, 5}} {
		g := Cycle(c.n)
		ch := GlauberColouring(g, c.q, Colourings(g, c.q, true))
		if !ch.Irreducible() || !ch.Lazy() || !ch.Stochastic() {
			t.Errorf("C_%d with %d colours", c.n, c.q)
		}
		if !ch.DetailedBalance(Uniform(ch.N)) {
			t.Errorf("C_%d with %d colours: not reversible", c.n, c.q)
		}
	}
}

// All graphs with at most 5 vertices, one from each class of isomorphic graphs: the chains commute with a
// relabelling of the vertices, so this covers all graphs.
func TestSmallGraphs(t *testing.T) {
	lambda := big.NewRat(2, 3)
	r := big.NewRat(2, 1)
	count := 0
	for n := 1; n <= 5; n++ {
		for _, g := range smallGraphs(n) {
			count++
			q := g.MaxDegree() + 2
			st := Colourings(g, q, true)
			if len(st) != chromatic(g, q) {
				t.Errorf("count of colourings")
			}
			c := GlauberColouring(g, q, st)
			if !c.Stochastic() || !c.Irreducible() || !c.Lazy() || !c.DetailedBalance(Uniform(c.N)) {
				t.Errorf("colourings on %v", g.Adj)
			}
			sets := IndependentSets(g)
			law, z := HardcoreLaw(sets, lambda)
			if z.Cmp(independence(g, 1<<n-1, lambda)) != 0 {
				t.Errorf("hardcore Z")
			}
			h := GlauberHardcore(g, sets, lambda)
			if !h.Stochastic() || !h.Irreducible() || !h.Stationary(law) || !h.DetailedBalance(law) {
				t.Errorf("hardcore on %v", g.Adj)
			}
			il := IsingLaw(g, r)
			is := GlauberIsing(g, r)
			if !is.Stochastic() || !is.Irreducible() || !is.Stationary(il) || !is.DetailedBalance(il) {
				t.Errorf("Ising on %v", g.Adj)
			}
			w := make([]*big.Rat, n)
			sum := new(big.Rat)
			for v := range w {
				w[v] = big.NewRat(int64(v+1), 1)
				sum.Add(sum, w[v])
			}
			pi := make([]*big.Rat, n)
			for v := range pi {
				pi[v] = new(big.Rat).Quo(w[v], sum)
			}
			m := g.MaxDegree()
			if m == 0 {
				m = 1
			}
			mp := Metropolis(g, m, w)
			if !mp.Stochastic() || !mp.Stationary(pi) || !mp.DetailedBalance(pi) || mp.Irreducible() != connected(g) {
				t.Errorf("Metropolis on %v", g.Adj)
			}
		}
	}
	if count != 1+2+4+11+34 {
		t.Errorf("%d graphs", count)
	}
}

func TestHeatBathMonotone(t *testing.T) {
	r := big.NewRat(2, 1)
	for n := 1; n <= 4; n++ {
		for _, g := range smallGraphs(n) {
			d := IsingDen(g)
			for m := 0; m < 1<<n; m++ {
				for v := 0; v < n; v++ {
					plus := 0
					for k := 0; k < d; k++ {
						if HeatBath(g, d, m, Move{v, k})>>v&1 == 1 {
							plus++
						}
					}
					if big.NewRat(int64(plus), int64(d)).Cmp(IsingPlus(g, m, v, r)) != 0 {
						t.Errorf("heat bath threshold")
					}
					for m2 := m; m2 < 1<<n; m2 = (m2 + 1) | m {
						for k := 0; k < d; k++ {
							a, b := HeatBath(g, d, m, Move{v, k}), HeatBath(g, d, m2, Move{v, k})
							if a&^b != 0 {
								t.Errorf("order not kept")
							}
						}
					}
				}
			}
		}
	}
	if IsingDen(Path(6)) != 30 {
		t.Errorf("D = %d", IsingDen(Path(6)))
	}
}

// The exact joint law of the coupling of Levin, Peres and Wilmer, for all pairs of colourings at distance 1.
func TestColouringCoupling(t *testing.T) {
	for _, c := range []struct {
		name string
		g    *Graph
		q    int
	}{{"C_4", Cycle(4), 5}, {"C_5", Cycle(5), 5}, {"K_4", complete(4), 7}} {
		g, q := c.g, c.q
		st := Colourings(g, q, false)
		ch := GlauberColouring(g, q, st)
		index := map[int]int{}
		for i, x := range st {
			index[Code(x, q)] = i
		}
		dl := g.MaxDegree()
		bound := new(big.Rat).Sub(big.NewRat(1, 1), big.NewRat(int64(q-2*dl), int64(g.N*(q-dl))))
		worst := new(big.Rat)
		for i, x := range st {
			for v := 0; v < g.N; v++ {
				for col := 0; col < q; col++ {
					if col == x[v] {
						continue
					}
					y := append([]int(nil), x...)
					y[v] = col
					e, ok := CheckCoupling(ch, ColouringCoupling(g, q, x, y, v), i, index[Code(y, q)], index, q)
					if !ok {
						t.Fatalf("%s: marginals wrong at %v %v", c.name, x, y)
					}
					if e.Cmp(worst) > 0 {
						worst = e
					}
				}
			}
		}
		if worst.Cmp(bound) > 0 {
			t.Errorf("%s: E rho = %s > %s", c.name, worst.RatString(), bound.RatString())
		}
		t.Logf("%s, q = %d: largest E rho after one step %s, bound %s", c.name, q, worst.RatString(), bound.RatString())
	}
}

// The coupling of Section 9.5 on all graphs with at most 5 vertices and largest degree at least 1, with
// lambda = 1/Δ, so that (Δ - 1) lambda < 1.
func TestHardcoreCoupling(t *testing.T) {
	for n := 2; n <= 5; n++ {
		for _, g := range smallGraphs(n) {
			dl := g.MaxDegree()
			if dl == 0 {
				continue
			}
			lambda := big.NewRat(1, int64(dl))
			sets := IndependentSets(g)
			ch := GlauberHardcore(g, sets, lambda)
			index := map[int]int{}
			for i, m := range sets {
				index[m] = i
			}
			one := big.NewRat(1, 1)
			// 1 - (1 - (Δ-1) λ)/((1 + λ) n)
			num := new(big.Rat).Sub(one, new(big.Rat).Mul(big.NewRat(int64(dl-1), 1), lambda))
			den := new(big.Rat).Mul(new(big.Rat).Add(one, lambda), big.NewRat(int64(n), 1))
			bound := new(big.Rat).Sub(one, num.Quo(num, den))
			for _, m := range sets {
				for v := 0; v < n; v++ {
					m2 := m | 1<<v
					if m2 == m {
						continue
					}
					if _, ok := index[m2]; !ok {
						continue
					}
					x, y := Decode(m, n, 2), Decode(m2, n, 2)
					e, ok := CheckCoupling(ch, HardcoreCoupling(g, lambda, x, y), index[m], index[m2], index, 2)
					if !ok || e.Cmp(bound) > 0 {
						t.Errorf("hardcore coupling on %v at %d, %d: ok %v, E rho %s", g.Adj, m, m2, ok, e.RatString())
					}
				}
			}
		}
	}
}

// The two-state chain P(0, 1) = 1, P(1, 0) = P(1, 1) = 1/2 as a random map with one fair bit.
func twoState(x int, u uint64) int {
	if x == 0 {
		return 1
	}
	return int(u & 1)
}

func TestForwardBiased(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 93))
	draw := func() uint64 { return rng.Uint64() }
	for i := 0; i < 1000; i++ {
		if Forward(2, twoState, draw) != 1 {
			t.Fatalf("forward coupling gave 0")
		}
	}
}

func TestMonotoneCFTPSmall(t *testing.T) {
	g := Path(3)
	law := IsingLaw(g, big.NewRat(2, 1))
	rng := rand.New(rand.NewPCG(2026, 94))
	cnt := make([]int, 8)
	const runs = 40000
	for i := 0; i < runs; i++ {
		s, _, _ := MonotoneCFTP(g, IsingDen(g), rng)
		cnt[s]++
	}
	for m, c := range cnt {
		p, _ := law[m].Float64()
		if d := float64(c)/runs - p; d > 0.01 || d < -0.01 {
			t.Errorf("state %d: %d of %d, law %.4f", m, c, runs, p)
		}
	}
}

// The Metropolis chain on all colourings: pick v and a colour c uniformly, and give v the colour c if no
// neighbour of v has it.
func metropolisColouring(g *Graph, q int, states [][]int) *Chain {
	index := map[int]int{}
	for i, x := range states {
		index[Code(x, q)] = i
	}
	rows := make([]map[int]*big.Rat, len(states))
	for i, x := range states {
		rows[i] = map[int]*big.Rat{}
		for v := 0; v < g.N; v++ {
			ok := map[int]bool{}
			for _, c := range Allowed(g, q, x, v) {
				ok[c] = true
			}
			for c := 0; c < q; c++ {
				y := append([]int(nil), x...)
				if ok[c] {
					y[v] = c
				}
				j := index[Code(y, q)]
				if rows[i][j] == nil {
					rows[i][j] = new(big.Rat)
				}
				rows[i][j].Add(rows[i][j], big.NewRat(1, int64(g.N*q)))
			}
		}
	}
	return NewChain(rows)
}

// The coupling of the exercise: the same vertex w; if w is a neighbour of v, the colour c in x goes with the
// colour s(c) in y, where s swaps x(v) and y(v); otherwise the same colour.
func metropolisCoupling(g *Graph, q int, x, y []int, v int) []Outcome {
	var out []Outcome
	step := func(z []int, w, c int) []int {
		z2 := append([]int(nil), z...)
		for _, u := range g.Adj[w] {
			if z[u] == c {
				return z2
			}
		}
		z2[w] = c
		return z2
	}
	for w := 0; w < g.N; w++ {
		for c := 0; c < q; c++ {
			d := c
			if g.Adjacent(v, w) {
				switch c {
				case x[v]:
					d = y[v]
				case y[v]:
					d = x[v]
				}
			}
			out = append(out, Outcome{step(x, w, c), step(y, w, d), big.NewRat(1, int64(g.N*q))})
		}
	}
	return out
}

func TestMetropolisColouringCoupling(t *testing.T) {
	for _, c := range []struct {
		g *Graph
		q int
	}{{Cycle(4), 5}, {Cycle(5), 5}} {
		g, q := c.g, c.q
		st := Colourings(g, q, false)
		ch := metropolisColouring(g, q, st)
		index := map[int]int{}
		for i, x := range st {
			index[Code(x, q)] = i
		}
		dl := g.MaxDegree()
		bound := new(big.Rat).Sub(big.NewRat(1, 1), big.NewRat(int64(q-2*dl), int64(g.N*q)))
		worst := new(big.Rat)
		for i, x := range st {
			for v := 0; v < g.N; v++ {
				for col := 0; col < q; col++ {
					if col == x[v] {
						continue
					}
					y := append([]int(nil), x...)
					y[v] = col
					e, ok := CheckCoupling(ch, metropolisCoupling(g, q, x, y, v), i, index[Code(y, q)], index, q)
					if !ok {
						t.Fatalf("marginals wrong")
					}
					if e.Cmp(worst) > 0 {
						worst = e
					}
				}
			}
		}
		if worst.Cmp(bound) > 0 {
			t.Errorf("E rho = %s > %s", worst.RatString(), bound.RatString())
		}
		t.Logf("Metropolis, n = %d, q = %d: largest E rho %s, bound %s", g.N, q, worst.RatString(), bound.RatString())
	}
}
