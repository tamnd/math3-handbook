package pairing

import "testing"

const limit = 1_000_000

func TestCantorBijection(t *testing.T) {
	for z := uint64(0); z < limit; z++ {
		x, y := CantorInverse(z)
		if Cantor(x, y) != z {
			t.Fatalf("Cantor(CantorInverse(%d)) = %d", z, Cantor(x, y))
		}
	}
	for x := uint64(0); x < 1000; x++ {
		for y := uint64(0); y < 1000; y++ {
			if a, b := CantorInverse(Cantor(x, y)); a != x || b != y {
				t.Fatalf("CantorInverse(Cantor(%d, %d)) = (%d, %d)", x, y, a, b)
			}
		}
	}
}

func TestCanonicalBijection(t *testing.T) {
	for z := uint64(0); z < limit; z++ {
		x, y := CanonicalInverse(z)
		if Canonical(x, y) != z {
			t.Fatalf("Canonical(CanonicalInverse(%d)) = %d", z, Canonical(x, y))
		}
	}
	for x := uint64(0); x < 1000; x++ {
		for y := uint64(0); y < 1000; y++ {
			if a, b := CanonicalInverse(Canonical(x, y)); a != x || b != y {
				t.Fatalf("CanonicalInverse(Canonical(%d, %d)) = (%d, %d)", x, y, a, b)
			}
		}
	}
}

// The canonical order lists the square n × n first: its places are 0 to n*n - 1.
func TestCanonicalSquares(t *testing.T) {
	for n := uint64(1); n <= 300; n++ {
		for x := uint64(0); x < n; x++ {
			for y := uint64(0); y < n; y++ {
				if Canonical(x, y) >= n*n {
					t.Fatalf("(%d, %d) is not among the first %d places", x, y, n*n)
				}
			}
		}
	}
}

// The places agree with the order Less.
func TestCanonicalOrder(t *testing.T) {
	const n = 40
	for a := uint64(0); a < n; a++ {
		for b := uint64(0); b < n; b++ {
			for c := uint64(0); c < n; c++ {
				for d := uint64(0); d < n; d++ {
					if Less(a, b, c, d) != (Canonical(a, b) < Canonical(c, d)) {
						t.Fatalf("order of (%d, %d) and (%d, %d)", a, b, c, d)
					}
				}
			}
		}
	}
}

func TestSmallValues(t *testing.T) {
	want := [][2]uint64{{0, 0}, {0, 1}, {1, 0}, {1, 1}, {0, 2}, {1, 2}, {2, 0}, {2, 1}, {2, 2}}
	for z, p := range want {
		if x, y := CanonicalInverse(uint64(z)); x != p[0] || y != p[1] {
			t.Errorf("place %d: got (%d, %d), want %v", z, x, y, p)
		}
	}
	if Cantor(2, 1) != 7 || Cantor(0, 3) != 9 {
		t.Errorf("Cantor(2, 1) = %d, Cantor(0, 3) = %d", Cantor(2, 1), Cantor(0, 3))
	}
}
