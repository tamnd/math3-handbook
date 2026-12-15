package calkinwilf

import (
	"fmt"
	"strings"
	"testing"
)

func gcd(a, b uint64) uint64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// The first ten fractions, as in Section 10.3 of the text.
func TestFirstTen(t *testing.T) {
	var parts []string
	for _, f := range First(10) {
		parts = append(parts, fmt.Sprintf("%d/%d", f.A, f.B))
	}
	got := strings.Join(parts, " ")
	want := "1/1 1/2 2/1 1/3 3/2 2/3 3/1 1/4 4/3 3/5"
	if got != want {
		t.Fatalf("got %s, want %s", got, want)
	}
}

// The levels 0 to 11 hold each fraction in lowest terms once, and each
// fraction a/b in lowest terms with a + b <= 13 appears in them.
func TestEachOnce(t *testing.T) {
	list := First(1<<12 - 1)
	seen := map[Frac]bool{}
	for _, f := range list {
		if gcd(f.A, f.B) != 1 {
			t.Fatalf("%d/%d is not in lowest terms", f.A, f.B)
		}
		if seen[f] {
			t.Fatalf("%d/%d appears twice", f.A, f.B)
		}
		seen[f] = true
	}
	for a := uint64(1); a < 13; a++ {
		for b := uint64(1); a+b <= 13; b++ {
			if gcd(a, b) == 1 && !seen[Frac{a, b}] {
				t.Fatalf("%d/%d is missing", a, b)
			}
		}
	}
}

func TestEmpty(t *testing.T) {
	if len(First(0)) != 0 {
		t.Fatal("First(0) is not empty")
	}
}
