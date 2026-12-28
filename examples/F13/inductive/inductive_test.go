package inductive

import (
	"errors"
	"maps"
	"math"
	"slices"
	"testing"
)

func rumor(t *testing.T, bound int) map[int]int {
	t.Helper()
	rules, err := Rumor(bound)
	if err != nil {
		t.Fatal(err)
	}
	stage, err := Stages(rules, bound)
	if err != nil {
		t.Fatal(err)
	}
	return stage
}

// TestRumor has the numbers of Sections 12.1 and 12.9: the rounds up to 30 and the stage of 85.
func TestRumor(t *testing.T) {
	want := [][]int{{1}, {2, 4}, {7, 8, 13}, {14, 16, 22, 25, 26}, {28}}
	got := make([][]int, len(want))
	stage := rumor(t, 30)
	for _, x := range slices.Sorted(maps.Keys(stage)) {
		if stage[x] >= len(want) {
			t.Fatalf("%d has the stage %d", x, stage[x])
		}
		got[stage[x]] = append(got[stage[x]], x)
	}
	for i := range want {
		if !slices.Equal(got[i], want[i]) {
			t.Errorf("round %d: %v, want %v", i, got[i], want[i])
		}
	}
	if s, in := rumor(t, 200)[85]; !in || s != 5 {
		t.Errorf("85: %d, %v", s, in)
	}
}

// TestClosed compares the set up to 1000 with the view from outside: it is closed, and no member can be left out.
func TestClosed(t *testing.T) {
	const bound = 1000
	stage := rumor(t, bound)
	for x := 1; x <= bound; x++ {
		_, in := stage[x]
		half, inHalf := stage[x/2]
		third, inThird := stage[(x-1)/3]
		called := x == 1 || x%2 == 0 && inHalf || x > 1 && x%3 == 1 && inThird
		if in != called {
			t.Fatalf("%d: in %v, called %v", x, in, called)
		}
		if in && x%3 == 0 {
			t.Fatalf("%d is a multiple of 3", x)
		}
		if in && x > 1 {
			best := math.MaxInt
			if x%2 == 0 && inHalf {
				best = half
			}
			if x%3 == 1 && inThird {
				best = min(best, third)
			}
			if stage[x] != best+1 {
				t.Fatalf("%d has the stage %d, want %d", x, stage[x], best+1)
			}
		}
	}
}

// TestAccessible has the proper divisors of the question in Section 12.2, where the stage is the number of prime factors
// with repetitions, and a relation with a cycle.
func TestAccessible(t *testing.T) {
	below := make([][]int, 101)
	for x := 1; x <= 100; x++ {
		for d := 1; d < x; d++ {
			if x%d == 0 {
				below[x] = append(below[x], d)
			}
		}
	}
	stage, err := Stages(Accessible(below), 100)
	if err != nil {
		t.Fatal(err)
	}
	for x := 1; x <= 100; x++ {
		factors, y := 0, x
		for p := 2; y > 1; p++ {
			for y%p == 0 {
				y /= p
				factors++
			}
		}
		if s, in := stage[x]; !in || s != factors {
			t.Errorf("%d: stage %d, %v, want %d", x, s, in, factors)
		}
	}
	// 1 and 2 are below each other, 3 is above 2, and 0 has no predecessor.
	stage, err = Stages(Accessible([][]int{nil, {2}, {1}, {2}, {0}}), 4)
	if err != nil || !maps.Equal(stage, map[int]int{0: 0, 4: 1}) {
		t.Errorf("cycle: %v, %v", stage, err)
	}
}

// TestRefuse checks that wrong input is refused with the right error.
func TestRefuse(t *testing.T) {
	for _, b := range []int{-1, math.MinInt, MaxElement + 1, math.MaxInt} {
		if _, err := Stages(nil, b); !errors.Is(err, ErrBound) {
			t.Errorf("Stages with the bound %d: %v", b, err)
		}
		if _, err := Rumor(b); !errors.Is(err, ErrBound) {
			t.Errorf("Rumor(%d): %v", b, err)
		}
	}
	for _, r := range []Rule{{nil, -1}, {nil, 5}, {[]int{math.MaxInt}, 1}, {[]int{0, -3}, 1}} {
		if _, err := Stages([]Rule{r}, 4); !errors.Is(err, ErrRange) {
			t.Errorf("%v: %v", r, err)
		}
	}
	if s, err := Stages(nil, 0); err != nil || len(s) != 0 {
		t.Errorf("no rules: %v, %v", s, err)
	}
}
