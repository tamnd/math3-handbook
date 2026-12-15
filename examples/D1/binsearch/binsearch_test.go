package binsearch

import (
	"math/bits"
	"testing"
)

func TestSearch(t *testing.T) {
	for n := 0; n <= 300; n++ {
		a := make([]int, n)
		for i := range a {
			a[i] = 2*i + 1 // the odd numbers 1, 3, ..., 2n-1
		}
		worst := 0
		for x := 0; x <= 2*n; x++ {
			i, r := Search(a, x)
			j, _ := Linear(a, x)
			if (i == -1) != (j == -1) || (i != -1 && a[i] != x) {
				t.Fatalf("n = %d, x = %d: Search gave %d, Linear gave %d", n, x, i, j)
			}
			worst = max(worst, r)
		}
		// The largest number of rounds is floor(log2 n) + 1, the number of binary digits of n.
		if worst != bits.Len(uint(n)) {
			t.Errorf("n = %d: worst case %d rounds, want %d", n, worst, bits.Len(uint(n)))
		}
	}
}

func TestMillion(t *testing.T) {
	n := 1000000
	a := make([]int, n)
	for i := range a {
		a[i] = i
	}
	if _, r := Search(a, -1); r > 20 {
		t.Errorf("%d rounds for a million elements, want at most 20", r)
	}
}
