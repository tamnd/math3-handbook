package qres

import (
	"math/big"
	"testing"
)

func isPrime(n uint64) bool {
	if n < 2 {
		return false
	}
	for d := uint64(2); d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

func TestLegendre(t *testing.T) {
	for p := uint64(3); p < 2000; p += 2 {
		if !isPrime(p) {
			continue
		}
		count := 0
		for a := uint64(0); a < 3*p; a++ {
			want := big.Jacobi(new(big.Int).SetUint64(a), new(big.Int).SetUint64(p))
			got := Legendre(a, p)
			if got != want {
				t.Fatalf("Legendre(%d, %d) = %d, want %d", a, p, got, want)
			}
			if a > 0 && a < p && got == 1 {
				count++
			}
		}
		if count != int(p-1)/2 {
			t.Fatalf("p = %d has %d residues", p, count)
		}
	}
}

func TestSqrt(t *testing.T) {
	for p := uint64(3); p < 2000; p += 2 {
		if !isPrime(p) {
			continue
		}
		for a := uint64(0); a < p; a++ {
			x, ok := Sqrt(a, p)
			if ok != (Legendre(a, p) >= 0) {
				t.Fatalf("Sqrt(%d, %d) reports %v", a, p, ok)
			}
			if ok && x*x%p != a {
				t.Fatalf("Sqrt(%d, %d) = %d, whose square is %d", a, p, x, x*x%p)
			}
		}
	}
	if x, _ := Sqrt(5, 41); x != 28 {
		t.Fatalf("Sqrt(5, 41) = %d, want 28", x)
	}
}

func TestLeastNonresidue(t *testing.T) {
	for p := uint64(3); p < 20000; p += 2 {
		if !isPrime(p) {
			continue
		}
		n := LeastNonresidue(p)
		if (n-1)*(n-1) >= p && p > 3 {
			t.Fatalf("p = %d has least nonresidue %d", p, n)
		}
	}
	if LeastNonresidue(366791) != 43 {
		t.Fatal("the least nonresidue modulo 366791 is 43")
	}
}
