package interactive

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(10, seed)) }

const p101 = Field(101)

// The formula (x1 or x2) and (not x1 or x3) of the text.
func formula(p Field) Poly {
	return Arithmetize(p, 3, [][]Literal{{{0, false}, {1, false}}, {{0, true}, {2, false}}})
}

func TestAt(t *testing.T) {
	r := rng(1)
	for range 200 {
		a, b, c, x := r.Int64N(101), r.Int64N(101), r.Int64N(101), r.Int64N(101)
		f := func(x int64) int64 { return p101.Norm(a + b*x + c*x*x) }
		if p101.At([]int64{f(0), f(1), f(2)}, x) != f(x) {
			t.Fatal(a, b, c, x)
		}
	}
}

func TestExample(t *testing.T) {
	g := formula(p101)
	prove := Honest(p101, g)
	want := func(x int64) int64 { return p101.Norm(2 + x - x*x) }
	if s := prove(nil, 4); !slices.Equal(s, []int64{want(0), want(1), want(2)}) || want(0)+want(1) != 4 {
		t.Fatal(s)
	}
	r, c := []int64{7, 20, 55}, int64(4)
	for i, next := range []int64{61, 60, 98} {
		s := prove(r[:i], c)
		if p101.Norm(s[0]+s[1]) != c {
			t.Fatal("round", i+1)
		}
		if c = p101.At(s, r[i]); c != next {
			t.Fatal(i+1, c)
		}
	}
	if g.At(r) != 98 {
		t.Fatal(g.At(r))
	}
	// The false claim 5 of the text with the message 2 + 3x - 2x^2 in the first round.
	if c := p101.Norm(2 + 3*7 - 2*49); c != 26 {
		t.Fatal(c)
	}
}

func TestSumCheck(t *testing.T) {
	g := formula(p101)
	r := rng(2)
	for range 200 {
		if ok, _, _ := SumCheck(p101, g, 4, Honest(p101, g), r); !ok {
			t.Fatal("an honest prover failed")
		}
	}
	found := 0
	for range 100 {
		if ok, _, _ := SumCheck(p101, g, 5, Liar(p101, g, r), r); !ok {
			found++
		}
	}
	t.Log("found", found, "of 100")
	if found < 95 {
		t.Fatal(found)
	}
	const runs = 100000
	passed := 0
	for range runs {
		if ok, _, _ := SumCheck(p101, g, 5, Liar(p101, g, r), r); ok {
			passed++
		}
	}
	t.Log("passed", passed, "of", runs)
	if q := float64(passed) / runs; q > 4.0/101 || q < 0.03 {
		t.Fatal(q)
	}
}

func TestShen(t *testing.T) {
	g := Arithmetize(p101, 2, [][]Literal{{{0, false}, {1, false}}, {{0, true}, {1, true}}})
	steps := Steps("AE", g)
	if len(steps) != 5 || Value(p101, steps, g, 0, []int64{0, 0}) != 1 {
		t.Fatal(steps)
	}
	r := rng(3)
	for x := range int64(101) {
		// The polynomials of the example: x + y - 2xy, 1 - x + x^2 and 1.
		y := r.Int64N(101)
		if Value(p101, steps, g, 3, []int64{x, y}) != p101.Norm(x+y-2*x*y) ||
			Value(p101, steps, g, 2, []int64{x, y}) != p101.Norm(1-x+x*x) ||
			Value(p101, steps, g, 1, []int64{x, y}) != 1 {
			t.Fatal(x, y)
		}
	}
	for range 200 {
		if !Shen(p101, steps, g, HonestShen(p101, steps, g), r) {
			t.Fatal("an honest prover failed")
		}
	}
	// Exchange the quantifiers: there is a y that differs from each x. This is false.
	false2 := Steps("EA", g)
	if Value(p101, false2, g, 0, []int64{0, 0}) != 0 {
		t.Fatal("value")
	}
	found := 0
	for range 1000 {
		if !Shen(p101, false2, g, LiarShen(p101, false2, g), r) {
			found++
		}
	}
	t.Log("found", found, "of 1000")
	if found < 900 {
		t.Fatal(found)
	}
}

func TestShenRandom(t *testing.T) {
	r := rng(4)
	p := Field(100003)
	truths := 0
	for range 60 {
		var cl [][]Literal
		for range 3 + r.IntN(3) {
			v := r.Perm(3)
			cl = append(cl, []Literal{{v[0], r.IntN(2) == 0}, {v[1], r.IntN(2) == 0}})
		}
		g := Arithmetize(p, 3, cl)
		var eval func(q string, x []int64) bool
		eval = func(q string, x []int64) bool {
			if q == "" {
				return g.At(x) == 1
			}
			a, b := eval(q[1:], append(slices.Clone(x), 0)), eval(q[1:], append(slices.Clone(x), 1))
			return a && b || q[0] == Exists && (a || b)
		}
		q := []string{"EAE", "AEA", "AAE", "EEA"}[r.IntN(4)]
		steps := Steps(q, g)
		truth := eval(q, nil)
		if truth {
			truths++
		}
		if (Value(p, steps, g, 0, make([]int64, 3)) == 1) != truth {
			t.Fatal(q, cl)
		}
		if Shen(p, steps, g, HonestShen(p, steps, g), r) != truth {
			t.Fatal("protocol", q, cl)
		}
	}
	t.Log("true formulas", truths)
}

var (
	path = NewGraph(4, [2]int{0, 1}, [2]int{1, 2}, [2]int{2, 3})
	star = NewGraph(4, [2]int{0, 1}, [2]int{0, 2}, [2]int{0, 3})
)

func TestPairs(t *testing.T) {
	other := path.Apply([]int{2, 0, 3, 1})
	if a, b := len(Copies(4, path)), len(Copies(4, star)); a != 12 || b != 4 {
		t.Fatal(a, b)
	}
	if a, b := len(Pairs(4, path, other)), len(Pairs(4, path, star)); a != 24 || b != 48 {
		t.Fatal(a, b)
	}
}

func TestChance(t *testing.T) {
	four, all := Chance([]uint64{0, 1, 2, 4}, 3, 3)
	two, _ := Chance([]uint64{0, 1}, 3, 3)
	t.Log(four, two, all)
	if 8*four < 3*all || 4*two > all {
		t.Fatal(four, two, all)
	}
	plane, _ := Chance([]uint64{0, 1, 2, 3}, 3, 3)
	t.Log("plane", plane)
	if 8*plane < 3*all {
		t.Fatal(plane)
	}
}

func TestAtLeast(t *testing.T) {
	r := rng(5)
	small, large := Pairs(4, path, path.Apply([]int{2, 0, 3, 1})), Pairs(4, path, star)
	count := func(set []uint64) (n int) {
		for range 50 {
			if AtLeast(set, 11, 48, 600, r) {
				n++
			}
		}
		return n
	}
	if a, b := count(small), count(large); a != 0 || b != 50 {
		t.Fatal(a, b)
	}
	hits := func(set []uint64) (n int) {
		for range 20000 {
			if Hits(set, 11, 7, r) {
				n++
			}
		}
		return n
	}
	a, b := hits(small), hits(large)
	t.Log("hits in 20000 runs", a, b)
	if a > 20000*3/16 || b < 20000*9/32 {
		t.Fatal(a, b)
	}
}

// The protocol for two graphs that are not isomorphic, with a prover that knows the copies.
func TestGraphs(t *testing.T) {
	r := rng(6)
	other := path.Apply([]int{2, 0, 3, 1})
	play := func(g [2]Graph) (won int) {
		first := Copies(4, g[0])
		for range 10000 {
			b := r.IntN(2)
			h := g[b].Apply(r.Perm(4))
			answer := 1
			if first[h] > 0 {
				answer = 0
			}
			if answer == b {
				won++
			}
		}
		return won
	}
	if a, b := play([2]Graph{path, star}), play([2]Graph{path, other}); a != 10000 || math.Abs(float64(b)-5000) > 200 {
		t.Fatal(a, b)
	}
}

// The cycle with six vertices and two triangles.
func TestHexagon(t *testing.T) {
	hexagon := NewGraph(6, [2]int{0, 1}, [2]int{1, 2}, [2]int{2, 3}, [2]int{3, 4}, [2]int{4, 5}, [2]int{0, 5})
	triangles := NewGraph(6, [2]int{0, 1}, [2]int{1, 2}, [2]int{0, 2}, [2]int{3, 4}, [2]int{4, 5}, [2]int{3, 5})
	if a, b := len(Copies(6, hexagon)), len(Copies(6, triangles)); a != 60 || b != 10 {
		t.Fatal(a, b)
	}
}

// The exercise on the liar: 100000 runs with the claim 5, and the largest chance of any liar.
func TestLiar(t *testing.T) {
	g := formula(p101)
	r := rand.New(rand.NewPCG(10, 7))
	won := 0
	for range 100000 {
		if ok, _, _ := SumCheck(p101, g, 5, Liar(p101, g, r), r); ok {
			won++
		}
	}
	best := 40301.0 / 1030301
	if d := 1 - 99.0*100*100/(101*101*101); math.Abs(d-best) > 1e-12 || math.Abs(best-0.03912) > 5e-6 {
		t.Fatal(d)
	}
	t.Log("won", won)
	if !slices.Equal(g.Deg, []int{2, 1, 1}) || math.Abs(float64(won)/100000-best) > 0.002 {
		t.Fatal(won)
	}
}
