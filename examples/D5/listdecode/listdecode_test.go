package listdecode

import (
	"math"
	"math/rand/v2"
	"os"
	"slices"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/rs"
	"github.com/tamnd/math3-handbook/examples/D5/rsdecode"
)

func seed1() *rand.Rand { return rand.New(rand.NewPCG(1, 0)) }

func all(q int) []int {
	a := make([]int, q)
	for i := range a {
		a[i] = i
	}
	return a
}

func random(r *rand.Rand, n, q int) []int {
	c := make([]int, n)
	for i := range c {
		c[i] = r.IntN(q)
	}
	return c
}

// spoil changes w letters of c, chosen at random.
func spoil(r *rand.Rand, c []int, w, q int) []int {
	y := slices.Clone(c)
	for _, i := range r.Perm(len(c))[:w] {
		y[i] = (y[i] + 1 + r.IntN(q-1)) % q
	}
	return y
}

func sorted(l []gf.Poly) []gf.Poly {
	slices.SortFunc(l, func(a, b gf.Poly) int { return slices.Compare(a, b) })
	return l
}

func equal(a, b []gf.Poly) bool {
	return slices.EqualFunc(sorted(a), sorted(b), func(x, y gf.Poly) bool { return slices.Equal(x, y) })
}

func has(l []gf.Poly, g gf.Poly) bool {
	return slices.ContainsFunc(l, func(x gf.Poly) bool { return slices.Equal(x, g) })
}

func weighted(q Poly2, k int) (d, ydeg int) {
	d, ydeg = -1, -1
	for j, p := range q {
		if p.Deg() >= 0 {
			d, ydeg = max(d, p.Deg()+(k-1)*j), j
		}
	}
	return d, ydeg
}

// The radius for each r <= 400, the least r for each value, and the comparison with n - sqrt(n(k-1)).
func TestRadius(t *testing.T) {
	for _, c := range []struct {
		n, k int
		want [][2]int // the least r and the radius
	}{
		{16, 2, [][2]int{{1, 10}, {2, 11}}},
		{32, 4, [][2]int{{1, 19}, {2, 20}, {3, 21}, {17, 22}}},
		{64, 4, [][2]int{{1, 45}, {2, 47}, {3, 48}, {5, 49}, {38, 50}}},
		{255, 32, nil},
	} {
		best, first := -1, [][2]int(nil)
		at := map[int]int{}
		for r := 1; r <= 400; r++ {
			_, _, e := Params(c.n, c.k, r)
			at[r] = e
			if e > best {
				best = e
				first = append(first, [2]int{r, e})
			}
		}
		t.Logf("(%d, %d): %v, J = %d, bound %.3f, t = %d", c.n, c.k, first, Johnson(c.n, c.k),
			float64(c.n)-math.Sqrt(float64(c.n*(c.k-1))), (c.n-c.k)/2)
		if c.want != nil && !slices.Equal(first, c.want) {
			t.Errorf("(%d, %d): %v", c.n, c.k, first)
		}
		if c.n == 255 && (at[1] != 144 || at[26] != 164 || at[27] != 165 || at[321] != 165 || at[322] != 166 || best != 166) {
			t.Error("(255, 32)", at[1], at[26], at[27], at[321], at[322])
		}
		if best != Johnson(c.n, c.k) {
			t.Error("best", best, Johnson(c.n, c.k))
		}
		r, d := Explicit(c.n, c.k, best)
		t.Log("explicit r, D", r, d, "y-degree at most", d/(c.k-1))
	}
	for r := 1; r <= 17; r++ {
		d, n, e := Params(32, 4, r)
		t.Log(r, d, Count(d, 4), 32*r*(r+1)/2, n, e)
	}
	for _, r := range []int{1, 2, 27, 322} {
		d, n, e := Params(255, 32, r)
		t.Log(r, d, Count(d, 32), 255*r*(r+1)/2, n, e)
	}
}

// The explicit r and D of the milestone have enough monomials for all n <= 80 and all radii below the bound, and the
// estimates for Count and Params hold.
func TestExplicit(t *testing.T) {
	for n := 2; n <= 80; n++ {
		for k := 2; k <= n; k++ {
			m := n * (k - 1)
			for e := 0; e < n && (n-e)*(n-e) > m; e++ {
				r, d := Explicit(n, k, e)
				if r < 1 || r > m || Count(d, k) <= n*r*(r+1)/2 || r*(n-e) <= d {
					t.Fatal(n, k, e, r, d)
				}
				if _, _, e2 := Params(n, k, r); e2 < e {
					t.Fatal(n, k, e, r, e2)
				}
			}
			for r := 1; r < 6; r++ {
				d, _, e := Params(n, k, r)
				if e < 0 || e > Johnson(n, k) {
					t.Fatal("radius", n, k, r, e, Johnson(n, k))
				}
				if 2*(k-1)*Count(d, k) <= (d+1)*(d+1) {
					t.Fatal("count", n, k, r, d)
				}
			}
			if _, _, e := Params(n, k, 1); e < n-int(math.Ceil(math.Sqrt(float64(2*m)))) {
				t.Fatal("Sudan", n, k, e)
			}
			if n >= 3 {
				_, _, e1 := Params(n, k, 1)
				if e1 < (n-k)/2 {
					t.Log("Sudan below unique", n, k, e1, (n-k)/2)
				}
			}
		}
	}
}

// Exact asymptotic radius of Sudan's algorithm: the largest l/(l+1) - lR/2.
func TestSudanLimit(t *testing.T) {
	n := 60000
	for _, c := range []float64{0.05, 0.1, 0.1716, 0.2, 0.3, 1. / 3, 0.4, 0.6} {
		k := int(c * float64(n))
		// binary search by hand: Count is quadratic in d
		lo, hi := 0, n
		for lo < hi {
			m := (lo + hi) / 2
			if Count(m, k) > n {
				hi = m
			} else {
				lo = m + 1
			}
		}
		best := 0.0
		for l := 1.; l < 100; l++ {
			best = max(best, l/(l+1)-l*c/2)
		}
		got := 1 - float64(lo+1)/float64(n)
		if math.Abs(got-best) > 1e-3 {
			t.Error(c, got, best)
		}
		t.Logf("R = %.4f: %.4f, unique %.4f, estimate %.4f", c, best, (1-c)/2, 1-math.Sqrt(2*c))
	}
}

// The word (0, 1, 2, 2, 1) over F_5.
func TestHand(t *testing.T) {
	f, a, y := gf.Prime(5), all(5), []int{0, 1, 2, 2, 1}
	d, tt, e := Params(5, 2, 1)
	list, q := Sudan(f, a, 2, y)
	t.Log(d, tt, e, q, list)
	if e != 2 || !equal(list, []gf.Poly{{0, 1}, {0, 4}}) {
		t.Error("the list")
	}
	want := Poly2{{0, 0, 4}, nil, {1}}
	_, nodes := Roots(f, want, 2)
	t.Log("nodes", nodes)
}

// The figure over F_13: all points of the zero set of Q.
func TestFigure(t *testing.T) {
	f, a := gf.Prime(13), all(13)
	y := []int{1, 0, 5, 7, 6, 9, 8, 2, 12, 5, 11, 10, 3}
	d, tt, e := Params(13, 2, 1)
	list, q := Sudan(f, a, 2, y)
	t.Log(d, tt, e, "Q", q, "list", list)
	if e != 8 || !equal(list, []gf.Poly{{1, 2}, {1, 12}}) {
		t.Error("the list")
	}
	for x := range 13 {
		var z []int
		for v := range 13 {
			if Compose(f, q, gf.Poly{v}).Deg() < 0 || f.Eval(Compose(f, q, gf.Poly{v}), x) == 0 {
				z = append(z, v)
			}
		}
		t.Log(x, y[x], z)
	}
}

// The decoders against a search through all messages, on random words and on words with two near codewords.
func TestBruteForce(t *testing.T) {
	rnd := seed1()
	for _, c := range []struct{ q, n, k, r int }{
		{5, 5, 2, 1}, {5, 5, 2, 2}, {7, 7, 2, 1}, {7, 7, 2, 3}, {7, 6, 3, 2}, {8, 8, 2, 2}, {8, 8, 3, 4}, {9, 9, 2, 3},
		{9, 9, 3, 2}, {13, 13, 2, 2}, {4, 4, 3, 2}, {3, 3, 2, 2}, {2, 2, 2, 1}, {5, 5, 4, 2},
	} {
		f, a := gf.Of(c.q), all(c.q)[c.q-c.n:]
		_, tt, _ := Params(c.n, c.k, c.r)
		most, total := 0, 0
		for range 60 {
			y := random(rnd, c.n, c.q)
			if rnd.IntN(2) == 0 { // letters from two codewords
				u := rs.Encode(f, a, rs.Ones(c.n), random(rnd, c.k, c.q))
				v := rs.Encode(f, a, rs.Ones(c.n), random(rnd, c.k, c.q))
				for i := range y {
					y[i] = []int{u[i], v[i]}[rnd.IntN(2)]
				}
			}
			list, q := GS(f, a, c.k, c.r, y)
			brute := BruteForce(f, a, c.k, tt, y)
			if !equal(list, brute) {
				t.Fatal(c, y, list, brute)
			}
			d, ydeg := weighted(q, c.k)
			dmax, _, _ := Params(c.n, c.k, c.r)
			if d > dmax || len(list) > ydeg || ydeg > dmax/(c.k-1) {
				t.Fatal(c, "degrees", d, ydeg, len(list))
			}
			for i := range a {
				if m := Multiplicity(f, q, a[i], y[i]); m < c.r {
					t.Fatal(c, "multiplicity", m)
				}
			}
			most, total = max(most, len(list)), total+len(list)
			// proposition composition
			for range 5 {
				g := gf.Poly(random(rnd, c.k, c.q))
				h := Compose(f, q, g)
				if h.Deg() < 0 {
					continue
				}
				for i := range a {
					if f.Eval(g, a[i]) == y[i] {
						if _, rem := f.PolyDivMod(h, f.FromRoots(slices.Repeat([]int{a[i]}, c.r))); rem.Deg() >= 0 {
							t.Fatal("composition")
						}
					}
				}
			}
		}
		t.Log(c, "largest list", most, "total", total)
	}
}

// All polynomials with small coefficients: the roots, and the number of nodes at each depth.
func TestRoots(t *testing.T) {
	rnd := seed1()
	for range 300 {
		q := []int{2, 3, 4, 5}[rnd.IntN(4)]
		f, k, l := gf.Of(q), 1+rnd.IntN(3), 1+rnd.IntN(4)
		p := Poly2{{1}}
		for range l {
			g := gf.Poly(random(rnd, 1+rnd.IntN(k+1), q))
			next := make(Poly2, len(p)+1) // (y - g) p
			for j := range next {
				if j > 0 {
					next[j] = f.PolyAdd(next[j], p[j-1])
				}
				if j < len(p) {
					next[j] = f.PolySub(next[j], f.PolyMul(g, p[j]))
				}
			}
			p = next
		}
		for j := range p {
			p[j] = f.PolyMul(p[j], gf.Poly{0, 0, 1, 1})
		}
		list, nodes := Roots(f, p, k)
		for _, n := range nodes {
			if n > l {
				t.Fatal("nodes", nodes, l)
			}
		}
		count := 0
		g := make(gf.Poly, k)
		for {
			if Compose(f, p, g).Deg() < 0 {
				count++
				if !has(list, g) {
					t.Fatal("missing", g, list)
				}
			}
			i := 0
			for i < k && g[i] == q-1 {
				g[i] = 0
				i++
			}
			if i == k {
				break
			}
			g[i]++
		}
		if count != len(list) {
			t.Fatal(count, list)
		}
	}
}

// The search tree of the figure: Q = (y - 1 - 2x - 3x^2)(y - 1 - 2x)(y - 4 - x^2)(y - 5 - x^3)(y^2 - x) over F_7.
func TestTree(t *testing.T) {
	f := gf.Prime(7)
	mul := func(a, b Poly2) Poly2 {
		c := make(Poly2, len(a)+len(b)-1)
		for i := range a {
			for j := range b {
				c[i+j] = f.PolyAdd(c[i+j], f.PolyMul(a[i], b[j]))
			}
		}
		return c
	}
	minus := func(g ...int) Poly2 { return Poly2{f.PolyScale(6, g), {1}} }
	q := minus(1, 2, 3)
	for _, g := range []Poly2{minus(1, 2), minus(4, 0, 1), minus(5, 0, 0, 1), {{0, 6}, nil, {1}}} {
		q = mul(q, g)
	}
	list, nodes := Roots(f, q, 3)
	t.Log(q, list, nodes)
	if !slices.Equal(nodes, []int{1, 4, 3, 4}) || len(list) != 3 {
		t.Error("the tree")
	}
}

// The code RS_16[16, 2] with 11 errors: one word with seed 1, and 100 words.
func TestEleven(t *testing.T) {
	f, a, rnd := gf.Of(16), all(16), seed1()
	sizes := map[int]int{}
	for i := range 100 {
		m := random(rnd, 2, 16)
		y := spoil(rnd, rs.Encode(f, a, rs.Ones(16), m), 11, 16)
		list, q := GS(f, a, 2, 2, y)
		if !has(list, m) {
			t.Fatal("the sent word is missing")
		}
		sizes[len(list)]++
		if i == 0 {
			d, ydeg := weighted(q, 2)
			t.Log("message", m, "word", y, "list", list, "degree", d, "y-degree", ydeg)
			for _, g := range list {
				t.Log(g, "agreements", agreements(f, a, y, g))
			}
		}
	}
	t.Log("sizes of the lists", sizes)
}

// The opening: RS_32[32, 4] beyond 14 errors.
func TestOpening(t *testing.T) {
	f, a, rnd := gf.Of(32), all(32), seed1()
	m := random(rnd, 4, 32)
	c := rs.Encode(f, a, rs.Ones(32), m)
	for r, e := range map[int]int{1: 19, 2: 20, 3: 21} {
		y := spoil(rnd, c, e, 32)
		list, q := GS(f, a, 4, r, y)
		_, ydeg := weighted(q, 4)
		cc := &rsdecode.Counter{F: f}
		_, _, ok := cc.Welch(a, 4, y)
		t.Log(r, e, list, "sent", m, "y-degree", ydeg, "Welch", ok)
		if !has(list, m) || ok {
			t.Error("r =", r)
		}
	}
	if os.Getenv("LONG") != "" {
		y := spoil(rnd, c, 22, 32)
		start := time.Now()
		list, q := GS(f, a, 4, 17, y)
		_, ydeg := weighted(q, 4)
		t.Log(17, 22, list, "sent", m, "y-degree", ydeg, time.Since(start))
		if !has(list, m) {
			t.Error("r = 17")
		}
	}
}

// The Johnson bound on small codes: the largest number of codewords in a ball of each radius.
func TestJohnson(t *testing.T) {
	for _, c := range []struct{ q, n, k int }{{5, 5, 2}, {4, 4, 2}, {7, 5, 2}, {5, 4, 2}, {3, 3, 2}, {8, 5, 2}, {5, 5, 3}} {
		f, a := gf.Of(c.q), all(c.q)[:c.n]
		d := c.n - c.k + 1
		theta := 1 - 1/float64(c.q)
		if float64(d) > theta*float64(c.n) {
			continue
		}
		radius := float64(c.n) * theta * (1 - math.Sqrt(1-float64(d)/float64(c.n)/theta))
		words := 1
		for range c.n {
			words *= c.q
		}
		most := make([]int, c.n+1)
		var code [][]int
		m := make([]int, c.k)
		for i := range int(math.Pow(float64(c.q), float64(c.k))) {
			for j := range m {
				m[j] = i % c.q
				i /= c.q
			}
			code = append(code, rs.Encode(f, a, rs.Ones(c.n), m))
		}
		for w := range words {
			y, count := make([]int, c.n), make([]int, c.n+1)
			for i := range y {
				y[i], w = w%c.q, w/c.q
			}
			for _, x := range code {
				dist := 0
				for i := range x {
					if x[i] != y[i] {
						dist++
					}
				}
				for e := dist; e <= c.n; e++ {
					count[e]++
				}
			}
			for e := range most {
				most[e] = max(most[e], count[e])
			}
		}
		for e := 0; float64(e) < radius-1e-9; e++ {
			b := JohnsonList(c.q, c.n, d, e)
			t.Log(c, "d", d, "e", e, "most", most[e], "bound", b, "radius", radius)
			if most[e] > b || b > (c.q-1)*c.n*d {
				t.Error("Johnson")
			}
		}
	}
	t.Log("(32, 4), e = 22:", JohnsonList(32, 32, 29, 22))
	t.Log("(255, 32), e = 166:", JohnsonList(256, 255, 224, 166))
	t.Log("(16, 2), e = 11:", JohnsonList(16, 16, 15, 11))
}

// The usual derivative of x^2 over F_2 is 0. The multiplicity at 0 is 2.
func TestHasse(t *testing.T) {
	f := gf.Prime(2)
	q := Poly2{{0, 0, 1}}
	if Multiplicity(f, q, 0, 0) != 2 || Multiplicity(f, q, 1, 0) != 0 || Hasse(f, q, 2, 0, 0, 0) != 1 {
		t.Error("x^2")
	}
	if f.PolyDerivative(gf.Poly{0, 0, 1}).Deg() >= 0 {
		t.Error("derivative")
	}
}
