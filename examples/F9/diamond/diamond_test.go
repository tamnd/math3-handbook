package diamond

import (
	"fmt"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

var lists = map[string]func(int) []Formula{"short": Short, "long": Long}

// TestStages checks that both orders are total on the first 65536 sets and that each stage is an initial segment.
func TestStages(t *testing.T) {
	for name, list := range lists {
		order := Stage(5, list)
		if len(order) != 65536 {
			t.Fatalf("%s: %d sets", name, len(order))
		}
		place := map[uint64]int{}
		for i, x := range order {
			if _, twice := place[x]; twice {
				t.Fatalf("%s: the set %d occurs twice", name, x)
			}
			place[x] = i
		}
		for n := 0; n <= 5; n++ {
			stage := hfset.StageCodes(n)
			for _, x := range stage {
				if place[x] >= len(stage) {
					t.Errorf("%s: %d is in V_%d and comes too late", name, x, n)
				}
			}
		}
	}
}

// TestOrder checks the first 16 sets in the two orders, as Section 3.9 and an exercise print them.
func TestOrder(t *testing.T) {
	want := map[string]string{
		"short": "[0 1 2 3 4 8 5 9 6 10 12 7 11 13 14 15]",
		"long":  "[0 1 3 2 15 14 12 13 8 4 9 5 10 6 11 7]",
	}
	for name, list := range lists {
		if got := fmt.Sprint(Stage(4, list)); got != want[name] {
			t.Errorf("%s: %s", name, got)
		}
	}
}

// TestContains checks the last part of an exercise: with "x1 in x0" in front of the short list the first new set of L_3
// has the code 2 and the first new set of L_4 has the code 10.
func TestContains(t *testing.T) {
	contains := Formula{"x1 in x0", 1, false, func(b uint64, a []uint64) bool { return hfset.In(a[0], b) }}
	list := func(size int) []Formula { return append([]Formula{contains}, Short(size)...) }
	if got := fmt.Sprint(Stage(3, list), Stage(4, list)[4]); got != "[0 1 2 3] 10" {
		t.Error(got)
	}
}

// TestPlaces checks the table of Section 3.9: the places of some sets among the first 65536.
func TestPlaces(t *testing.T) {
	want := []struct {
		code        uint64
		short, long int
	}{
		{3, 3, 2},          // 2
		{11, 12, 14},       // 3
		{15, 15, 4},        // V_3
		{2059, 0, 0},       // 4
		{65535, 65535, 16}, // V_4
	}
	short, long := map[uint64]int{}, map[uint64]int{}
	for i, x := range Stage(5, Short) {
		short[x] = i
	}
	for i, x := range Stage(5, Long) {
		long[x] = i
	}
	for _, w := range want {
		if short[w.code] != w.short || long[w.code] != w.long {
			t.Errorf("code %d: places %d and %d, want %d and %d", w.code, short[w.code], long[w.code], w.short, w.long)
		}
	}
}

// TestGame checks the finite guessing game: no list with one guess for each place catches all sets.
func TestGame(t *testing.T) {
	for _, n := range []int{4, 8, 16} {
		if got := Evaders(EvenGuesses(n)); got != 1<<(n-1) {
			t.Errorf("even guesses, n = %d: %d", n, got)
		}
		if got := Evaders(LastGuesses(n)); got != 1 {
			t.Errorf("last guesses, n = %d: %d", n, got)
		}
	}
	rng := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 1 + rng.Intn(12)
		guess := make([]uint64, n+1)
		for k := 1; k <= n; k++ {
			guess[k] = uint64(rng.Intn(1 << k))
		}
		a := Evader(guess)
		for k := 1; k <= n; k++ {
			if a&(1<<k-1) == guess[k] {
				t.Fatalf("the set %b is caught at %d by %v", a, k, guess)
			}
		}
		if Evaders(guess) < 1 {
			t.Fatalf("no evader for %v", guess)
		}
	}
}
