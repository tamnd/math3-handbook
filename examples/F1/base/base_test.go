package base

import (
	"slices"
	"testing"
)

// The examples of Section 8.6.
func TestExamples(t *testing.T) {
	cases := []struct {
		n, b uint64
		want []uint64
	}{
		{13, 2, []uint64{1, 1, 0, 1}},
		{0, 2, []uint64{0}},
		{2026, 10, []uint64{2, 0, 2, 6}},
		{100, 3, []uint64{1, 0, 2, 0, 1}},
		{255, 16, []uint64{15, 15}},
		{1000, 7, []uint64{2, 6, 2, 6}},
	}
	for _, c := range cases {
		if got := ToBase(c.n, c.b); !slices.Equal(got, c.want) {
			t.Fatalf("ToBase(%d, %d) = %v, want %v", c.n, c.b, got, c.want)
		}
	}
}

// Writing and reading back gives the number again, the leading digit is not
// 0 (except for n = 0), and each digit is less than b.
func TestRoundTrip(t *testing.T) {
	for b := uint64(2); b <= 16; b++ {
		for n := uint64(0); n < 5000; n++ {
			d := ToBase(n, b)
			if FromBase(d, b) != n {
				t.Fatalf("round trip fails for %d in base %d", n, b)
			}
			if n > 0 && d[0] == 0 {
				t.Fatalf("leading zero for %d in base %d", n, b)
			}
			for _, x := range d {
				if x >= b {
					t.Fatalf("digit %d too big in base %d", x, b)
				}
			}
		}
	}
}
