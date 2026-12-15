package debruijn

import (
	"math/big"
	"math/bits"
	"testing"
)

// TestGray checks for d up to 16 that the code lists every word once and that cyclic neighbours differ in one bit.
func TestGray(t *testing.T) {
	for d := 0; d <= 16; d++ {
		c := Gray(d)
		if len(c) != 1<<d {
			t.Fatalf("d=%d: length %d", d, len(c))
		}
		seen := make([]bool, 1<<d)
		for i, w := range c {
			if w >= 1<<d || seen[w] {
				t.Fatalf("d=%d: word %d repeated or too large", d, w)
			}
			seen[w] = true
			if d > 0 {
				if n := bits.OnesCount64(w ^ c[(i+1)%len(c)]); n != 1 {
					t.Fatalf("d=%d: words %d and %d differ in %d bits", d, i, i+1, n)
				}
			}
		}
	}
	want := []uint64{0, 1, 3, 2, 6, 7, 5, 4}
	for i, w := range Gray(3) {
		if w != want[i] {
			t.Fatalf("Gray(3) = %v", Gray(3))
		}
	}
}

// TestDeBruijn checks for k up to 16 that the sequence has length 2^k and that its 2^k cyclic windows of k bits
// are all different.
func TestDeBruijn(t *testing.T) {
	for k := 1; k <= 16; k++ {
		s := DeBruijn(k)
		n := 1 << k
		if len(s) != n {
			t.Fatalf("k=%d: length %d", k, len(s))
		}
		seen := make([]bool, n)
		for i := 0; i < n; i++ {
			w := 0
			for j := 0; j < k; j++ {
				w = w<<1 | int(s[(i+j)%n])
			}
			if seen[w] {
				t.Fatalf("k=%d: window %d repeated", k, w)
			}
			seen[w] = true
		}
	}
	got := ""
	for _, b := range DeBruijn(3) {
		got += string('0' + rune(b))
	}
	if got != "01011100" {
		t.Fatalf("DeBruijn(3) = %s", got)
	}
}

// TestEgyptian checks every fraction p/q with q up to 60: the denominators increase and the unit fractions add up
// to p/q. It also checks two known expansions.
func TestEgyptian(t *testing.T) {
	for q := int64(2); q <= 60; q++ {
		for p := int64(1); p < q; p++ {
			d := Egyptian(p, q)
			sum := new(big.Rat)
			for i, n := range d {
				if i > 0 && d[i-1].Cmp(n) >= 0 {
					t.Fatalf("%d/%d: denominators %v not increasing", p, q, d)
				}
				sum.Add(sum, new(big.Rat).SetFrac(big.NewInt(1), n))
			}
			if sum.Cmp(big.NewRat(p, q)) != 0 {
				t.Fatalf("%d/%d: sum %v", p, q, sum)
			}
			if int64(len(d)) > p {
				t.Fatalf("%d/%d: %d terms, more than the numerator", p, q, len(d))
			}
		}
	}
	check := func(p, q int64, want ...string) {
		d := Egyptian(p, q)
		if len(d) != len(want) {
			t.Fatalf("%d/%d: %v", p, q, d)
		}
		for i := range want {
			if d[i].String() != want[i] {
				t.Fatalf("%d/%d: %v", p, q, d)
			}
		}
	}
	check(4, 13, "4", "18", "468")
	check(5, 121, "25", "757", "763309", "873960180913", "1527612795642093418846225")
}
