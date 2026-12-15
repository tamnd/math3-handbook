package editdist

import (
	"math/rand/v2"
	"testing"
)

func TestKnown(t *testing.T) {
	cases := []struct {
		s, t string
		d    int
	}{
		{"", "", 0},
		{"", "abc", 3},
		{"kitten", "sitting", 3},
		{"flaw", "lawn", 2},
		{"intention", "execution", 5},
		{"metric", "matrix", 2},
		{"0101", "1010", 2},
	}
	for _, c := range cases {
		if got := Distance(c.s, c.t); got != c.d {
			t.Errorf("Distance(%q, %q) = %d, want %d", c.s, c.t, got, c.d)
		}
	}
	t.Logf("kitten -> sitting: %d", Distance("kitten", "sitting"))
}

func randWord(r *rand.Rand) string {
	n := r.IntN(8)
	b := make([]byte, n)
	for i := range b {
		b[i] = "abc"[r.IntN(3)]
	}
	return string(b)
}

// The metric axioms on random words over a small alphabet, where many
// letters agree.
func TestAxioms(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for k := 0; k < 3000; k++ {
		x, y, z := randWord(r), randWord(r), randWord(r)
		dxy, dyx := Distance(x, y), Distance(y, x)
		if (dxy == 0) != (x == y) {
			t.Fatalf("d(%q, %q) = %d", x, y, dxy)
		}
		if dxy != dyx {
			t.Fatalf("d(%q, %q) = %d but d(%q, %q) = %d", x, y, dxy, y, x, dyx)
		}
		if dxz := Distance(x, z); dxz > dxy+Distance(y, z) {
			t.Fatalf("triangle fails for %q, %q, %q", x, y, z)
		}
		// The length difference is a lower bound, and the Hamming distance
		// an upper bound for words of the same length.
		if diff := len(x) - len(y); dxy < max(diff, -diff) {
			t.Fatalf("d(%q, %q) = %d is below the length difference", x, y, dxy)
		}
		if h, ok := Hamming(x, y); ok && dxy > h {
			t.Fatalf("d(%q, %q) = %d exceeds the Hamming distance %d", x, y, dxy, h)
		}
	}
}

func TestHammingTriangle(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for k := 0; k < 3000; k++ {
		n := r.IntN(10)
		w := make([][]byte, 3)
		for i := range w {
			w[i] = make([]byte, n)
			for j := range w[i] {
				w[i][j] = "01"[r.IntN(2)]
			}
		}
		a, _ := Hamming(string(w[0]), string(w[1]))
		b, _ := Hamming(string(w[1]), string(w[2]))
		c, _ := Hamming(string(w[0]), string(w[2]))
		if c > a+b {
			t.Fatalf("Hamming triangle fails for %s %s %s", w[0], w[1], w[2])
		}
	}
	if _, ok := Hamming("ab", "abc"); ok {
		t.Error("Hamming of words of different lengths should fail")
	}
}
