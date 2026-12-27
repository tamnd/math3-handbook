package presburger

import (
	"math/rand"
	"slices"
	"testing"
)

var x, y, a, b, c = Var("x"), Var("y"), Var("a"), Var("b"), Var("c")

// put replaces free variables by numbers.
func put(f Formula, env map[string]int64) Formula {
	for v, k := range env {
		f = f.Sub(v, Num(k))
	}
	return f
}

func isTrue(t *testing.T, f Formula) bool {
	t.Helper()
	if f.Op != Top && f.Op != Bot {
		t.Fatalf("not decided: %v", f)
	}
	return f.Op == Top
}

// search looks for an x with f, where f has no other variable. If all x-parts
// 0 < kx + s have |s| <= m, then the truth of f has the period p outside the
// interval from -m to m, where p is a common multiple of the divisors. So the
// numbers from -m-p to m+p are enough.
func search(t *testing.T, v string, f Formula) bool {
	t.Helper()
	m, p := int64(0), int64(1)
	f.mapAtoms(func(a Formula) Formula {
		if a.Op == Pos {
			m = max(m, abs(a.T.K))
		} else {
			p = lcm(p, a.N)
		}
		return a
	})
	for k := -m - p; k <= m+p; k++ {
		if isTrue(t, f.Sub(v, Num(k))) {
			return true
		}
	}
	return false
}

func TestMultipleOfSix(t *testing.T) {
	f := Exists("x", All(Less(a, x.Times(2)), Less(x.Times(3), b)))
	g := Eliminate(f)
	for i := int64(-12); i <= 12; i++ {
		for j := int64(-12); j <= 12; j++ {
			want := false
			for k := 3*i + 1; k < 2*j; k++ {
				want = want || k%6 == 0
			}
			if got := isTrue(t, put(g, map[string]int64{"a": i, "b": j})); got != want {
				t.Errorf("a = %d, b = %d: got %v", i, j, got)
			}
		}
	}
}

func TestCombinations(t *testing.T) {
	for _, test := range []struct {
		a    []int64
		miss []int64
	}{
		{[]int64{3, 5}, []int64{1, 2, 4, 7}},
		{[]int64{4, 7}, []int64{1, 2, 3, 5, 6, 9, 10, 13, 17}},
		{[]int64{6, 10, 15}, []int64{1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29}},
	} {
		var miss []int64
		last := test.miss[len(test.miss)-1]
		g := Eliminate(Combination(c, test.a...))
		t.Logf("%v: %d parts", test.a, len(g.Args))
		for k := int64(0); k <= 2*last; k++ {
			if !isTrue(t, g.Sub("c", Num(k))) {
				miss = append(miss, k)
			}
		}
		if !slices.Equal(miss, test.miss) {
			t.Errorf("%v: got %v, want %v", test.a, miss, test.miss)
		}
		if !Decide(Forall("c", Any(AtMost(c, Num(last)), g))) {
			t.Errorf("%v: a larger number is missing", test.a)
		}
	}
}

func TestSentences(t *testing.T) {
	between := All(Less(x, c), Less(c, y))
	for _, test := range []struct {
		name string
		f    Formula
		want bool
	}{
		{"even or odd", Forall("x", Exists("y", Any(Equal(x, y.Times(2)), Equal(x, y.Times(2).Plus(Num(1)))))), true},
		{"all even", Forall("x", Exists("y", Equal(x, y.Times(2)))), false},
		{"dense", Forall("x", Forall("y", Any(AtMost(y, x), Exists("c", between)))), false},
		{"dense from distance 2", Forall("x", Forall("y", Any(AtMost(y, x.Plus(Num(1))), Exists("c", between)))), true},
		{"largest", Exists("x", Forall("y", AtMost(y, x))), false},
		{"common residue", Exists("x", All(Divides(4, x.Minus(Num(1))), Divides(6, x.Minus(Num(2))))), false},
		{"coprime residues", Exists("x", All(Divides(4, x.Minus(Num(1))), Divides(9, x.Minus(Num(2))))), true},
	} {
		if got := Decide(test.f); got != test.want {
			t.Errorf("%s: got %v", test.name, got)
		}
	}
}

func TestPoints(t *testing.T) {
	// The example of the figure f8-qelm-cooper.
	f := Normal("x", All(
		Any(All(Less(Num(2), x), Less(x, Num(6))), Less(Num(9), x)),
		Divides(4, x)))
	delta, lower := Points("x", f)
	if delta != 4 || len(lower) != 2 || lower[0].K != 2 || lower[1].K != 9 {
		t.Errorf("got %d and %v", delta, lower)
	}
	// The quantifier of a < 2x and 3x < b: Delta is 6, and 3a is the only bound.
	delta, lower = Points("x", Normal("x", All(Less(a, x.Times(2)), Less(x.Times(3), b))))
	if delta != 6 || len(lower) != 1 || lower[0].String() != "+3a" {
		t.Errorf("got %d and %v", delta, lower)
	}
}

// random returns a formula in x and y without quantifiers. The coefficients
// have at most the absolute values cx and cy.
func random(r *rand.Rand, depth int, cx, cy int64) Formula {
	s := x.Times(r.Int63n(2*cx+1) - cx).Plus(y.Times(r.Int63n(2*cy+1) - cy)).Plus(Num(r.Int63n(15) - 7))
	switch k := r.Intn(6); {
	case depth > 0 && k < 2:
		return All(random(r, depth-1, cx, cy), random(r, depth-1, cx, cy))
	case depth > 0 && k < 4:
		return Any(random(r, depth-1, cx, cy), random(r, depth-1, cx, cy))
	case k == 5:
		return Not(Divides(r.Int63n(cx)+2, s))
	case k == 4:
		return Divides(r.Int63n(cx)+2, s)
	}
	return Less(Num(0), s)
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	count := 0
	for i := 0; i < 200; i++ {
		f := random(r, 3, 3, 2)
		g := Eliminate(Exists("x", f))
		if g.Has("x") {
			t.Fatalf("x is still in %v", g)
		}
		for k := int64(-9); k <= 9; k++ {
			got, want := isTrue(t, g.Sub("y", Num(k))), search(t, "x", f.Sub("y", Num(k)))
			if got != want {
				t.Fatalf("%v at y = %d: got %v", f, k, got)
			}
			if got {
				count++
			}
		}
	}
	t.Logf("%d of %d cases are true", count, 200*19)
}

func TestRandomTwoQuantifiers(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	count := 0
	for i := 0; i < 200; i++ {
		f := random(r, 2, 2, 1)
		g := Eliminate(Exists("x", f))
		// g has only the variable y, so a search decides it.
		got, want := Decide(Forall("y", Exists("x", f))), !search(t, "y", Not(g))
		if got != want {
			t.Fatalf("for all y there is an x with %v: got %v", f, got)
		}
		if got {
			count++
		}
	}
	t.Logf("%d of 200 sentences are true", count)
}
