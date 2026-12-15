package sieve

import (
	"fmt"
	"testing"
)

func TestPrimes(t *testing.T) {
	if got := len(Primes(1000)); got != 168 {
		t.Fatalf("%d primes up to 1000, want 168", got)
	}
	if fmt.Sprint(Primes(30)) != "[2 3 5 7 11 13 17 19 23 29]" {
		t.Fatalf("primes up to 30: %v", Primes(30))
	}
}

func TestTotients(t *testing.T) {
	phi := Totients(2000)
	for n := 1; n <= 2000; n++ {
		c := 0
		for m := 1; m <= n; m++ {
			if gcd(m, n) == 1 {
				c++
			}
		}
		if phi[n] != c || Totient(n) != c {
			t.Fatalf("phi(%d): sieve %d, formula %d, count %d", n, phi[n], Totient(n), c)
		}
	}
}

func TestGaussSum(t *testing.T) {
	phi := Totients(500)
	for n := 1; n <= 500; n++ {
		s := 0
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				s += phi[d]
			}
		}
		if s != n {
			t.Fatalf("the sum of phi(d) over d | %d is %d", n, s)
		}
	}
}

func TestNoneDivides(t *testing.T) {
	lists := [][]int{{2, 3, 5}, {2, 3, 5, 7}, {4, 6, 9}, {6, 10, 15}, {7}}
	for _, d := range lists {
		for _, n := range []int{1, 30, 100, 999, 1000} {
			c := 0
			for m := 1; m <= n; m++ {
				ok := true
				for _, x := range d {
					if m%x == 0 {
						ok = false
					}
				}
				if ok {
					c++
				}
			}
			if got := NoneDivides(n, d); got != c {
				t.Fatalf("NoneDivides(%d, %v) = %d, want %d", n, d, got, c)
			}
		}
	}
	if NoneDivides(1000, []int{2, 3, 5}) != 266 {
		t.Fatal("up to 1000, none of 2, 3, 5: want 266")
	}
}

// permutations of 0..n-1 with no fixed point, counted by brute force
func bruteDerangements(n int) int {
	a := make([]int, n)
	used := make([]bool, n)
	var rec func(i int) int
	rec = func(i int) int {
		if i == n {
			return 1
		}
		c := 0
		for v := 0; v < n; v++ {
			if !used[v] && v != i {
				used[v] = true
				a[i] = v
				c += rec(i + 1)
				used[v] = false
			}
		}
		return c
	}
	return rec(0)
}

func TestDerangements(t *testing.T) {
	D := Derangements(20)
	for n := 0; n <= 9; n++ {
		if b := bruteDerangements(n); D[n] != b {
			t.Fatalf("D_%d = %d, brute force %d", n, D[n], b)
		}
	}
	for n := 2; n <= 20; n++ {
		if D[n] != (n-1)*(D[n-1]+D[n-2]) {
			t.Fatalf("D_%d fails the recurrence (n-1)(D_{n-1} + D_{n-2})", n)
		}
	}
}

func TestSurjections(t *testing.T) {
	// k^n = sum over j of C(k, j) Sur(n, j): sort the functions by their image
	binom := func(n, k int) int {
		c := 1
		for i := 0; i < k; i++ {
			c = c * (n - i) / (i + 1)
		}
		return c
	}
	for n := 0; n <= 10; n++ {
		for k := 0; k <= 8; k++ {
			s, p := 0, 1
			for j := 0; j <= k; j++ {
				s += binom(k, j) * Surjections(n, j)
			}
			for i := 0; i < n; i++ {
				p *= k
			}
			if s != p {
				t.Fatalf("n=%d k=%d: %d != %d", n, k, s, p)
			}
		}
	}
	if Surjections(4, 3) != 36 || Surjections(5, 3) != 150 || Surjections(3, 4) != 0 || Surjections(5, 5) != 120 {
		t.Fatal("small surjection numbers")
	}
}

func ExampleTotients() {
	phi := Totients(12)
	fmt.Println(phi[1:])
	fmt.Println(NoneDivides(100, []int{2, 3, 5}), NoneDivides(1000, []int{2, 3, 5}))
	fmt.Println(Derangements(10)[1:])
	// Output:
	// [1 1 2 2 4 2 6 4 6 4 10 4]
	// 26 266
	// [0 1 2 9 44 265 1854 14833 133496 1334961]
}
