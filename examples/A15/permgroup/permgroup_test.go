package permgroup

import (
	"math"
	"math/big"
	"math/rand/v2"
	"os"
	"slices"
	"strconv"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

func parse(n int, ss ...string) []perm.Perm {
	var out []perm.Perm
	for _, s := range ss {
		out = append(out, perm.MustParse(s, n))
	}
	return out
}

func symmetric(n int) []perm.Perm {
	return []perm.Perm{
		fromMap(n, func(t int) int { return (t + 1) % n }),
		fromMap(n, func(t int) int {
			if t < 2 {
				return 1 - t
			}
			return t
		}),
	}
}

func randomPerm(r *rand.Rand, n int) perm.Perm { return perm.Perm(r.Perm(n)) }

// list returns all elements of the group, or nil when there are more than most.
func list(gens []perm.Perm, most int) map[string]perm.Perm {
	e := perm.Identity(len(gens[0]))
	all := map[string]perm.Perm{e.Key(): e}
	queue := []perm.Perm{e}
	for len(queue) > 0 {
		g := queue[0]
		queue = queue[1:]
		for _, s := range gens {
			h := perm.Mul(s, g)
			if _, ok := all[h.Key()]; !ok {
				if len(all) == most {
					return nil
				}
				all[h.Key()] = h
				queue = append(queue, h)
			}
		}
	}
	return all
}

func TestTwoShuffles(t *testing.T) {
	g := New(12, Shuffles())
	if got := g.Orbits(); !slices.Equal(got, []int{12, 11, 10, 9, 8}) {
		t.Errorf("the orbits of the chain are %v", got)
	}
	if g.Order().Int64() != 95040 {
		t.Errorf("the order is %v, want 95040", g.Order())
	}
	if !Primitive(g.Gens) {
		t.Error("the group of the two shuffles is not primitive")
	}
	r := rand.New(rand.NewPCG(1, 1))
	if Giant(12, func() perm.Perm { return g.Random(r) }, 1e-6) {
		t.Error("the test says that the group contains A_12")
	}
}

func TestPerfectShuffles(t *testing.T) {
	gens := PerfectShuffles()
	g := New(12, gens)
	if g.Order().Int64() != 7680 {
		t.Errorf("the order is %v, want 7680", g.Order())
	}
	class := MinimalBlock(gens, 0, 11)
	for x := range 12 {
		if got := Block(class, x); !slices.Equal(got, []int{min(x, 11-x), max(x, 11-x)}) {
			t.Errorf("the block of %d is %v", x, got)
		}
	}
	for y := 1; y < 11; y++ {
		if got := len(Block(MinimalBlock(gens, 0, y), 0)); got != 12 {
			t.Errorf("the block of 0 and %d has %d points", y, got)
		}
	}
	top := New(6, []perm.Perm{OnBlocks(gens[0], class), OnBlocks(gens[1], class)})
	if got := top.Orbits(); !slices.Equal(got, []int{6, 5, 4}) {
		t.Errorf("the group on the six blocks has the orbits %v", got)
	}
}

func TestRandomImprimitive(t *testing.T) {
	r := rand.New(rand.NewPCG(15, 1))
	for range 200 {
		m, k := 2+r.IntN(5), 2+r.IntN(5)
		n := m * k
		name := randomPerm(r, n) // hides the blocks
		in := func(p perm.Perm) perm.Perm { return perm.Mul(name, perm.Mul(p, name.Inv())) }
		var gens []perm.Perm
		for range 3 {
			s := randomPerm(r, k)
			var inner []perm.Perm
			for range k {
				inner = append(inner, randomPerm(r, m))
			}
			gens = append(gens, in(fromMap(n, func(x int) int { return m*s[x/m] + inner[s[x/m]][x%m] })))
		}
		if len(Orbit(gens, 0)) < n {
			continue
		}
		if Primitive(gens) {
			t.Fatal("a group with blocks was found primitive")
		}
		// the block of two points of one hidden block lies in this block
		x := r.IntN(k) * m
		class := MinimalBlock(gens, name[x], name[x+1])
		b := Block(class, name[x])
		for _, y := range b {
			if name.Inv()[y]/m != x/m {
				t.Fatalf("the block %v leaves the hidden block", b)
			}
		}
		for _, s := range gens { // the classes are blocks
			for u := range n {
				for v := range n {
					if (class[u] == class[v]) != (class[s[u]] == class[s[v]]) {
						t.Fatal("a generator breaks the classes")
					}
				}
			}
		}
	}
}

func TestChainAgainstList(t *testing.T) {
	r := rand.New(rand.NewPCG(15, 2))
	checked := 0
	for range 400 {
		n := 3 + r.IntN(8)
		gens := []perm.Perm{randomPerm(r, n), randomPerm(r, n)}
		if r.IntN(2) == 0 { // powers give smaller groups
			gens[0], gens[1] = gens[0].Pow(1+r.IntN(4)), gens[1].Pow(1+r.IntN(4))
		}
		all := list(gens, 5000)
		if all == nil {
			continue
		}
		checked++
		g := New(n, gens)
		if g.Order().Cmp(big.NewInt(int64(len(all)))) != 0 {
			t.Fatalf("the chain gives %v and the list %d", g.Order(), len(all))
		}
		for range 50 {
			h := randomPerm(r, n)
			if _, ok := all[h.Key()]; ok != g.Contains(h) {
				t.Fatalf("the chain and the list disagree on %v", h)
			}
			if _, ok := all[g.Random(r).Key()]; !ok {
				t.Fatal("a random element is not in the group")
			}
		}
	}
	if checked < 100 {
		t.Errorf("only %d groups were small enough", checked)
	}
}

func TestPGL2(t *testing.T) {
	for _, p := range []int{3, 5, 7, 11, 13} {
		g := New(p+1, PGL2(p))
		if got := g.Orbits(); !slices.Equal(got, []int{p + 1, p, p - 1}) {
			t.Errorf("PGL_2(%d) has the orbits %v", p, got)
		}
	}
}

func TestPairs(t *testing.T) {
	for n := 4; n <= 7; n++ {
		var gens []perm.Perm
		for _, s := range symmetric(n) {
			gens = append(gens, OnPairs(s))
		}
		if got := Primitive(gens); got != (n != 4) {
			t.Errorf("S_%d on pairs: primitive is %v", n, got)
		}
		stab := New(len(gens[0]), gens).Stabilizer()
		var sizes []int
		seen := map[int]bool{}
		for x := range gens[0] {
			if !seen[x] {
				o := Orbit(stab, x)
				for _, y := range o {
					seen[y] = true
				}
				sizes = append(sizes, len(o))
			}
		}
		if want := []int{1, 2 * (n - 2), (n - 2) * (n - 3) / 2}; !slices.Equal(sizes, want) {
			t.Errorf("S_%d on pairs has the suborbits %v, want %v", n, sizes, want)
		}
	}
}

func TestGiant(t *testing.T) {
	r := rand.New(rand.NewPCG(15, 3))
	alternating := func(n int) []perm.Perm {
		gens := []perm.Perm{}
		for i := 2; i < n; i++ {
			gens = append(gens, fromMap(n, func(t int) int {
				switch t {
				case 0:
					return 1
				case 1:
					return i
				case i:
					return 0
				}
				return t
			}))
		}
		return gens
	}
	for n := 8; n <= 20; n++ {
		for _, gens := range [][]perm.Perm{symmetric(n), alternating(n)} {
			g := New(n, gens)
			if !Giant(n, func() perm.Perm { return g.Random(r) }, 1e-9) {
				t.Errorf("n = %d: the test missed A_n or S_n", n)
			}
		}
	}
	// PGL_2(p) is primitive and smaller than A_n
	for _, p := range []int{7, 11, 13, 17} {
		g := New(p+1, PGL2(p))
		if Giant(p+1, func() perm.Perm { return g.Random(r) }, 1e-9) {
			t.Errorf("the test says that PGL_2(%d) contains A_%d", p, p+1)
		}
	}
	if got := Trials(12, 0.01); got != 33 {
		t.Errorf("Trials(12, 0.01) = %d", got)
	}
}

// TestLongShare counts the elements with a long prime cycle in S_n and A_n.
func TestLongShare(t *testing.T) {
	for n := 8; n <= 9; n++ {
		var all, even, long, longEven int
		p := perm.Identity(n)
		var visit func(int)
		visit = func(k int) {
			if k == n {
				all++
				l := LongCycle(p) > 0
				if l {
					long++
				}
				if p.Sign() == 1 {
					even++
					if l {
						longEven++
					}
				}
				return
			}
			for i := k; i < n; i++ {
				p[k], p[i] = p[i], p[k]
				visit(k + 1)
				p[k], p[i] = p[i], p[k]
			}
		}
		visit(0)
		if long*5 != all || longEven*5 != even {
			t.Errorf("n = %d: %d of %d and %d of %d", n, long, all, longEven, even)
		}
	}
	for n := 8; n <= 3000; n++ {
		if len(LongPrimes(n)) == 0 {
			t.Errorf("no prime p with n/2 < p <= n-3 for n = %d", n)
		}
	}
	if got := LongShare(100); math.Abs(got-0.1412) > 0.0001 {
		t.Errorf("LongShare(100) = %v", got)
	}
}

// walk returns a function that gives the products along a random walk in the
// group that gens generate. Its elements are not uniform, but a long cycle
// proves the same.
func walk(r *rand.Rand, gens []perm.Perm) func() perm.Perm {
	h := perm.Identity(len(gens[0]))
	return func() perm.Perm {
		h = perm.Mul(gens[r.IntN(len(gens))], h)
		return h
	}
}

// TestTwoRandom draws two random permutations of twelve points many times and
// counts the groups that they generate (exr:prim-random-pairs). Set the
// environment variable PAIRS for a larger sample.
func TestTwoRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(15, 4))
	pairs := 5000
	if s := os.Getenv("PAIRS"); s != "" {
		pairs, _ = strconv.Atoi(s)
	}
	var intransitive, alt, sym int
	imprimitive, primitive := map[int64]int{}, map[int64]int{}
	for range pairs {
		gens := []perm.Perm{randomPerm(r, 12), randomPerm(r, 12)}
		switch {
		case len(Orbit(gens, 0)) < 12:
			intransitive++
		case !Primitive(gens):
			imprimitive[New(12, gens).Order().Int64()]++
		case !Giant(12, walk(r, gens), 1e-9):
			primitive[New(12, gens).Order().Int64()]++
		case gens[0].Sign() == 1 && gens[1].Sign() == 1:
			alt++
		default:
			sym++
		}
	}
	t.Log("S_12:", sym, "A_12:", alt, "intransitive:", intransitive)
	t.Log("imprimitive, by order:", imprimitive)
	t.Log("primitive and smaller than A_12, by order:", primitive)
	if f := float64(sym) / float64(pairs); math.Abs(f-0.68) > 0.03 {
		t.Errorf("the share of S_12 is %v", f)
	}
}
