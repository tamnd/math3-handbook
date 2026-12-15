package process

import "testing"

func TestPentagonExample(t *testing.T) {
	states, ok := Pentagon([5]int{2, -3, 4, -1, 1}, 100)
	if !ok || len(states) != 5 || states[4] != [5]int{0, 2, 0, 0, 1} {
		t.Fatalf("got %v, %v", states, ok)
	}
	want := []int{42, 24, 18, 12, 6}
	for i, s := range states {
		if F(s) != want[i] {
			t.Errorf("F(%v) = %d, want %d", s, F(s), want[i])
		}
	}
}

// TestPentagonBound runs every start with entries from -4 to 4 and a positive sum S, and checks that the process
// stops, that F falls by at least 2S at each step, and so that the number of steps is at most F/(2S).
func TestPentagonBound(t *testing.T) {
	var x [5]int
	var rec func(i int)
	rec = func(i int) {
		if i == 5 {
			s := x[0] + x[1] + x[2] + x[3] + x[4]
			if s <= 0 {
				return
			}
			states, ok := Pentagon(x, 10000)
			if !ok {
				t.Fatalf("no stop from %v", x)
			}
			for j := 0; j+1 < len(states); j++ {
				if F(states[j])-F(states[j+1]) < 2*s {
					t.Fatalf("F falls too little from %v", states[j])
				}
			}
			if len(states)-1 > F(x)/(2*s) {
				t.Fatalf("too many steps from %v", x)
			}
			return
		}
		for v := -4; v <= 4; v++ {
			x[i] = v
			rec(i + 1)
		}
	}
	rec(0)
}

func TestCoinsExample(t *testing.T) {
	if got := Steps([]bool{false, true, false}); got != 3 {
		t.Errorf("L(THT) = %d, want 3", got)
	}
	if got := Steps([]bool{false, false, false}); got != 0 {
		t.Errorf("L(TTT) = %d, want 0", got)
	}
}

// TestCoinsAverage checks that the average of L over the 2^n configurations is n(n+1)/4 for n up to 12, that is,
// that the total is 2^n n(n+1)/4.
func TestCoinsAverage(t *testing.T) {
	for n := 1; n <= 12; n++ {
		if got, want := Total(n), (1<<n)*n*(n+1)/4; got != want {
			t.Errorf("n = %d: total %d, want %d", n, got, want)
		}
	}
}
