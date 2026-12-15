package recursion

import "testing"

// The factorials of Section 7.5.
func TestFactorial(t *testing.T) {
	want := []uint64{1, 1, 2, 6, 24, 120, 720, 5040}
	for n, w := range want {
		if got := Factorial(n); got != w {
			t.Fatalf("%d! = %d, want %d", n, got, w)
		}
	}
	if Factorial(20) != 2432902008176640000 {
		t.Fatalf("20! = %d", Factorial(20))
	}
}

// The two ways give the same numbers, and the recursion makes
// 2 F_{n+1} - 1 calls, as Section 7.5 proves.
func TestFibonacci(t *testing.T) {
	want := []uint64{0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55}
	for n, w := range want {
		calls := 0
		if got := FibRec(n, &calls); got != w {
			t.Fatalf("FibRec(%d) = %d, want %d", n, got, w)
		}
		if got := FibIter(n); got != w {
			t.Fatalf("FibIter(%d) = %d, want %d", n, got, w)
		}
	}
	for n := 0; n <= 30; n++ {
		calls := 0
		FibRec(n, &calls)
		if want := 2*FibIter(n+1) - 1; uint64(calls) != want {
			t.Fatalf("FibRec(%d) made %d calls, want %d", n, calls, want)
		}
	}
	calls := 0
	FibRec(30, &calls)
	if calls != 2692537 {
		t.Fatalf("FibRec(30) made %d calls", calls)
	}
	if FibIter(93) != 12200160415121876738 {
		t.Fatalf("F_93 = %d", FibIter(93))
	}
}

// The rows of Pascal's triangle agree with n! / (k! (n-k)!), and each row
// sums to 2^n.
func TestPascal(t *testing.T) {
	for n := 0; n <= 20; n++ {
		row := PascalRow(n)
		var sum uint64
		for k, c := range row {
			if w := Factorial(n) / (Factorial(k) * Factorial(n-k)); c != w {
				t.Fatalf("C(%d,%d) = %d, want %d", n, k, c, w)
			}
			sum += c
		}
		if sum != 1<<n {
			t.Fatalf("row %d sums to %d", n, sum)
		}
	}
	if r := PascalRow(4); len(r) != 5 || r[2] != 6 {
		t.Fatalf("row 4 = %v", r)
	}
}
