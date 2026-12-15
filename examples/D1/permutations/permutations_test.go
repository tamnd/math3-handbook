package permutations

import (
	"fmt"
	"slices"
	"testing"
)

func key(a []int) string { return fmt.Sprint(a) }

func TestPermutations(t *testing.T) {
	for n := 1; n <= 7; n++ {
		all := Permutations(n)
		if len(all) != Factorial(n) {
			t.Fatalf("n=%d: %d permutations, want %d", n, len(all), Factorial(n))
		}
		seen := map[string]bool{}
		for i, p := range all {
			seen[key(p)] = true
			if i > 0 && slices.Compare(all[i-1], p) >= 0 {
				t.Fatalf("n=%d: not in lexicographic order at %d", n, i)
			}
		}
		if len(seen) != Factorial(n) {
			t.Fatalf("n=%d: repeated permutations", n)
		}
	}
}

func TestNextPermutationLast(t *testing.T) {
	a := []int{3, 2, 1}
	if NextPermutation(a) || key(a) != "[3 2 1]" {
		t.Fatalf("the last permutation must stay: %v", a)
	}
	b := []int{1, 3, 2}
	if !NextPermutation(b) || key(b) != "[2 1 3]" {
		t.Fatalf("after 132 comes 213, got %v", b)
	}
}

func TestHeap(t *testing.T) {
	for n := 1; n <= 7; n++ {
		all := Heap(n)
		if len(all) != Factorial(n) {
			t.Fatalf("n=%d: %d permutations, want %d", n, len(all), Factorial(n))
		}
		seen := map[string]bool{}
		for i, p := range all {
			seen[key(p)] = true
			if i > 0 {
				diff := 0
				for j := range p {
					if p[j] != all[i-1][j] {
						diff++
					}
				}
				if diff != 2 {
					t.Fatalf("n=%d: step %d is not one swap", n, i)
				}
			}
		}
		if len(seen) != Factorial(n) {
			t.Fatalf("n=%d: repeated permutations", n)
		}
	}
}

func TestCombinations(t *testing.T) {
	for n := 0; n <= 10; n++ {
		total := 0
		for k := 0; k <= n; k++ {
			c := Combinations(n, k)
			if len(c) != Binomial(n, k) {
				t.Fatalf("n=%d k=%d: %d subsets, want %d", n, k, len(c), Binomial(n, k))
			}
			total += len(c)
		}
		if total != 1<<n {
			t.Fatalf("n=%d: %d subsets in all", n, total)
		}
	}
}

func TestCounts(t *testing.T) {
	if FallingFactorial(8, 3) != 336 || Factorial(0) != 1 || Factorial(10) != 3628800 {
		t.Fatal("falling factorials")
	}
	if Binomial(10, 4) != 210 || Binomial(52, 5) != 2598960 || Binomial(9, 3) != 84 {
		t.Fatal("binomial coefficients")
	}
	for n := 0; n <= 12; n++ {
		for k := 0; k <= n; k++ {
			if Binomial(n, k)*Factorial(k) != FallingFactorial(n, k) {
				t.Fatalf("n=%d k=%d: C(n,k) k! is not the falling factorial", n, k)
			}
		}
	}
	if Multinomial(1, 4, 4, 2) != 34650 || Multinomial(3, 2, 1) != 60 {
		t.Fatal("multinomial coefficients")
	}
}

func TestAnagrams(t *testing.T) {
	// the anagrams of BANANA, counted by listing the distinct words among all arrangements
	word := []rune("BANANA")
	seen := map[string]bool{}
	for _, p := range Permutations(len(word)) {
		w := make([]rune, len(p))
		for i, j := range p {
			w[i] = word[j-1]
		}
		seen[string(w)] = true
	}
	if len(seen) != Multinomial(3, 2, 1) {
		t.Fatalf("%d anagrams of BANANA, want 60", len(seen))
	}
}

func TestNecklaces(t *testing.T) {
	cases := []struct{ n, k, want int }{{4, 2, 6}, {6, 2, 14}, {5, 3, 51}, {3, 3, 11}, {1, 5, 5}}
	for _, c := range cases {
		if got := Necklaces(c.n, c.k); got != c.want {
			t.Fatalf("necklaces n=%d k=%d: %d, want %d", c.n, c.k, got, c.want)
		}
	}
}

func ExamplePermutations() {
	for _, p := range Permutations(3) {
		fmt.Println(p)
	}
	// Output:
	// [1 2 3]
	// [1 3 2]
	// [2 1 3]
	// [2 3 1]
	// [3 1 2]
	// [3 2 1]
}
