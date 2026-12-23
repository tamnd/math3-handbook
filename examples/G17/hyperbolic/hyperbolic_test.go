package hyperbolic

import (
	"math/rand"
	"strings"
	"testing"
)

func randomWord(rng *rand.Rand, n int) string {
	b := make([]byte, n)
	for i := range b {
		b[i] = "abcdABCD"[rng.Intn(8)]
	}
	return string(b)
}

func TestProductsOfConjugates(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for i := 0; i < 1000; i++ {
		w := ""
		for j := 1 + rng.Intn(6); j > 0; j-- {
			x, r := randomWord(rng, rng.Intn(12)), Surface
			if rng.Intn(2) == 0 {
				r = Inverse(r)
			}
			w += x + r + Inverse(x)
		}
		for _, run := range []int{5, 6} {
			v, count := Dehn(w, Surface, run)
			if v != "" {
				t.Fatalf("run %d: %q gives %q", run, w, v)
			}
			if run == 6 && 4*count > len(w) {
				t.Fatalf("%d replacements for %d letters", count, len(w))
			}
		}
	}
}

func TestExamples(t *testing.T) {
	for _, c := range []struct {
		w, v  string
		count int
	}{
		{"cabABDabABcddCDC", "", 2},
		{"acAC", "acAC", 0},
		{"dcDCbaBA", "", 1},
		{"bcdCDabA", "", 1},
		{"abABcdCDCD", "CD", 1},
		{"BabABcdCDb", "", 1},
		{"dBcdCDabAD", "", 1},
		{"abABcdCdCD", "ddCD", 1},
	} {
		v, count := Dehn(c.w, Surface, 5)
		t.Logf("%s (%d letters) -> %q, %d replacements", c.w, len(c.w), v, count)
		if v != c.v || count != c.count {
			t.Errorf("%s: got %q, %d; want %q, %d", c.w, v, count, c.v, c.count)
		}
	}
}

// A word that is 1 has at least 8 letters after the reduction, so no shorter reduced word may become empty.
func TestShortWords(t *testing.T) {
	letters := "abcdABCD"
	var words func(prefix string, n int)
	words = func(prefix string, n int) {
		if prefix != "" {
			if v, _ := Dehn(prefix, Surface, 5); v == "" {
				t.Fatalf("%q is 1", prefix)
			}
		}
		if n == 0 {
			return
		}
		for _, s := range letters {
			if k := len(prefix); k == 0 || prefix[k-1]^0x20 != byte(s) {
				words(prefix+string(s), n-1)
			}
		}
	}
	words("", 5)
}

func TestFourPoints(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	var tree [][2]int
	for v := 1; v < 40; v++ {
		tree = append(tree, [2]int{rng.Intn(v), v})
	}
	if x := FourPoints(GraphTable(40, tree)); x != 0 {
		t.Errorf("tree: %v", x)
	}
	for n := 2; n <= 7; n++ {
		if x := FourPoints(GraphTable(Grid(n))); x != float64(n-1) {
			t.Errorf("grid %d: %v", n, x)
		}
	}
	for n := 3; n <= 24; n++ {
		t.Logf("cycle %d: %v", n, FourPoints(GraphTable(Cycle(n))))
	}
	for r := 1; r <= 2; r++ {
		d := OctagonBall(r)
		x := FourPoints(d)
		t.Logf("octagon group, radius %d: %d points, constant %v", r, len(d), x)
	}
}

func TestInverse(t *testing.T) {
	if Inverse(Surface) != "dcDCbaBA" || strings.ToUpper(Inverse("ab")) != "BA" {
		t.Error("Inverse is wrong")
	}
}
