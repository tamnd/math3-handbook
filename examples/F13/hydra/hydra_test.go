package hydra

import (
	"fmt"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/fastgrowing"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

func want(t *testing.T, got any, want string) {
	t.Helper()
	if s := fmt.Sprint(got); s != want {
		t.Errorf("got %s, want %s", s, want)
	}
}

func lengths(t *testing.T, codes []Code, stages []int) []int {
	t.Helper()
	var out []int
	for _, a := range codes {
		for _, s := range stages {
			end, err := Battle(FromCode(a), s, 3000)
			if err != nil {
				t.Fatalf("%v from stage %d: %v", a, s, err)
			}
			out = append(out, end-s)
		}
	}
	return out
}

func TestLengths(t *testing.T) {
	w := ordinals.Omega
	square, tower := ordinals.Pow(ordinals.Nat(2)), ordinals.Pow(w)
	want(t, lengths(t, []Code{ordinals.Nat(2), w, ordinals.Add(w, ordinals.One), square, tower}, []int{1}), "[2 3 5 13 37]")
	want(t, lengths(t, []Code{square}, []int{1, 2, 3, 4, 5}), "[13 36 91 218 505]")
	for s := 1; s <= 5; s++ { // omega^2 from stage s ends at stage (s+3) 2^(s+1) - 2
		if got := lengths(t, []Code{square}, []int{s})[0] + s; got != (s+3)<<(s+1)-2 {
			t.Errorf("w^2 from stage %d ends at %d", s, got)
		}
	}
	var spiders []Code
	for c := 1; c <= 7; c++ {
		spiders = append(spiders, ordinals.Mul(w, ordinals.Nat(c)))
	}
	want(t, lengths(t, spiders, []int{1}), "[3 9 21 45 93 189 381]")
	for s := 1; s <= 5; s++ { // omega*c from stage s ends at stage (s+2) 2^c - 2
		for c, a := range spiders {
			if got := lengths(t, []Code{a}, []int{s})[0] + s; got != (s+2)<<(c+1)-2 {
				t.Errorf("w*%d from stage %d ends at %d", c+1, s, got)
			}
		}
	}
	if _, err := Battle(FromCode(tower), 2, 3000); err != ErrTooLarge {
		t.Error("the battle with w^w from stage 2 ended within 3000 steps")
	}
}

// The battle with the hydra omega^omega from stage 1, as codes, for the figure of the first eight hydras.
func TestBattle(t *testing.T) {
	var out []Code
	for _, h := range First(FromCode(ordinals.Tower(1)), 1, 8) {
		out = append(out, h.Ordinal())
	}
	want(t, out, "[w^w w^2 w*3 w*2+4 w*2+3 w*2+2 w*2+1 w*2]")
	out = nil
	for _, h := range First(FromCode(ordinals.Pow(ordinals.Nat(2))), 1, 100) {
		out = append(out, h.Ordinal())
	}
	want(t, out, "[w^2 w*2 w+3 w+2 w+1 w 7 6 5 4 3 2 1 0]")
}

func same(g, h Hydra) bool { return slices.EqualFunc(g, h, same) }

// The step of the battle is the step of the walk, for the first 12 steps, for each code of norm at most 5 and the
// stages 1 to 4. The last stage is at least the Hardy function, for the battles that end within 200 steps.
func TestRight(t *testing.T) {
	ends := 0
	for _, a := range ordinals.CodesUpTo(5) {
		for s := 1; s <= 4; s++ {
			h, b := FromCode(a), a
			for i := 0; i < 12 && len(b) > 0; i++ {
				h, b = h.Cut(h.Right(), s+i), ordinals.Step(b, s+i)
				if !same(h, FromCode(b)) {
					t.Fatalf("%v from stage %d: %v and %v", a, s, h, b)
				}
			}
			end, err := Battle(FromCode(a), s, 200)
			if err != nil {
				continue
			}
			ends++
			if v, _, err := fastgrowing.Hardy(a, s, 5000); err != nil || end < v {
				t.Errorf("%v from stage %d: %d < %d", a, s, end, v)
			}
		}
	}
	want(t, ends, "55")
}

// Each cut makes the ordinal smaller, for any head and any number of copies (thm:indp-hydra-ends), and a battle with
// random heads gives the same ordinals for any order of the branches.
func TestFalls(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, a := range ordinals.CodesUpTo(6) {
		h := FromCode(a)
		r.Shuffle(len(h), func(i, j int) { h[i], h[j] = h[j], h[i] })
		if !ordinals.Equal(h.Ordinal(), a) {
			t.Errorf("order of the branches of %v", a)
		}
		for _, p := range h.Heads() {
			for n := 0; n <= 4; n++ {
				if b := h.Cut(p, n).Ordinal(); !ordinals.Less(b, a) {
					t.Errorf("%v goes to %v", a, b)
				}
			}
		}
	}
}

// The shortest and the longest battles from stage 1.
func TestExtremes(t *testing.T) {
	w := ordinals.Omega
	for _, x := range []struct {
		a    Code
		want string
	}{{w, "3 3"}, {ordinals.Nat(5), "5 5"}, {ordinals.Mul(w, ordinals.Nat(2)), "7 9"}, {ordinals.Pow(ordinals.Nat(2)), "10 13"},
		{ordinals.Add(w, ordinals.One), "4 5"}} {
		least, most, err := Extremes(FromCode(x.a), 1, 60)
		if err != nil {
			t.Fatal(err)
		}
		want(t, fmt.Sprint(least, most), x.want)
	}
}

// end is B_a(n) of eq:indp-battle.
func end(t *testing.T, a Code, n int) int {
	t.Helper()
	e, err := Battle(FromCode(a), n, 3000)
	if err != nil {
		t.Fatal(err)
	}
	return e
}

// all returns the lengths of all battles with a hydra from a stage on.
func all(a Code, stage int, seen map[string][]int) []int {
	if len(a) == 0 {
		return []int{0}
	}
	key := fmt.Sprint(a, stage)
	if out, ok := seen[key]; ok {
		return out
	}
	var out []int
	h := FromCode(a)
	for _, p := range h.Heads() {
		for _, k := range all(h.Cut(p, stage).Ordinal(), stage+1, seen) {
			if !slices.Contains(out, k+1) {
				out = append(out, k+1)
			}
		}
	}
	slices.Sort(out)
	seen[key] = out
	return out
}

// The numbers of the exercises on hydras, and the second row of the table in ex:indp-battle-lengths.
func TestExercises(t *testing.T) {
	w := ordinals.Omega
	square := ordinals.Pow(ordinals.Nat(2))
	want(t, end(t, ordinals.Add(ordinals.Mul(w, ordinals.Nat(2)), ordinals.One), 1), "14")
	var row []int
	for n := 1; n <= 5; n++ {
		h, _, err := fastgrowing.Hardy(square, n, 5000)
		if err != nil {
			t.Fatal(err)
		}
		row = append(row, h-n)
	}
	want(t, row, "[6 21 60 155 378]")
	want(t, all(square, 1, map[string][]int{}), "[10 11 12 13]")
	two := all(square, 2, map[string][]int{})
	want(t, fmt.Sprint(two[0], two[len(two)-1]), "19 36")
	for c := 1; c <= 3; c++ { // the star hydras from stage 1
		ls := all(ordinals.Mul(w, ordinals.Nat(c)), 1, map[string][]int{})
		if ls[0] != c*(c+5)/2 || ls[len(ls)-1] != 3<<c-3 {
			t.Errorf("c = %d: %v", c, ls)
		}
	}
}
