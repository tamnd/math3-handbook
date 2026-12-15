package pairing

import "testing"

// The first places of the list, as in the table of Section 10.3.
func TestFirstPlaces(t *testing.T) {
	want := [][2]uint64{{0, 0}, {1, 0}, {0, 1}, {2, 0}, {1, 1}, {0, 2}, {3, 0}, {2, 1}, {1, 2}, {0, 3}}
	for p, w := range want {
		m, n := Unpair(uint64(p))
		if m != w[0] || n != w[1] {
			t.Fatalf("Unpair(%d) = (%d, %d), want (%d, %d)", p, m, n, w[0], w[1])
		}
		if got := Pair(w[0], w[1]); got != uint64(p) {
			t.Fatalf("Pair(%d, %d) = %d, want %d", w[0], w[1], got, p)
		}
	}
}

// The values of the worked example: (3, 4) has the place 32, and the place 100 holds (4, 9).
func TestExample(t *testing.T) {
	if got := Pair(3, 4); got != 32 {
		t.Fatalf("Pair(3, 4) = %d, want 32", got)
	}
	if m, n := Unpair(100); m != 4 || n != 9 {
		t.Fatalf("Unpair(100) = (%d, %d), want (4, 9)", m, n)
	}
}

// Pair and Unpair are inverse to each other.
func TestInverse(t *testing.T) {
	for p := uint64(0); p < 20000; p++ {
		if m, n := Unpair(p); Pair(m, n) != p {
			t.Fatalf("Pair(Unpair(%d)) = %d", p, Pair(m, n))
		}
	}
	for m := uint64(0); m < 150; m++ {
		for n := uint64(0); n < 150; n++ {
			if a, b := Unpair(Pair(m, n)); a != m || b != n {
				t.Fatalf("Unpair(Pair(%d, %d)) = (%d, %d)", m, n, a, b)
			}
		}
	}
}
