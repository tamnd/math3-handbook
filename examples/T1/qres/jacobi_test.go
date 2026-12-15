package qres

import (
	"math/big"
	"testing"
)

func TestJacobi(t *testing.T) {
	for n := uint64(1); n < 600; n += 2 {
		for a := uint64(0); a < 2*n+5; a++ {
			want := big.Jacobi(new(big.Int).SetUint64(a), new(big.Int).SetUint64(n))
			if got := Jacobi(a, n); got != want {
				t.Fatalf("Jacobi(%d, %d) = %d, want %d", a, n, got, want)
			}
		}
	}
	for p := uint64(3); p < 3000; p += 2 {
		if !isPrime(p) {
			continue
		}
		for a := uint64(0); a < p; a++ {
			if Jacobi(a, p) != Legendre(a, p) {
				t.Fatalf("Jacobi(%d, %d) differs from Legendre", a, p)
			}
		}
	}
	if Jacobi(1001, 9907) != -1 || Jacobi(2, 15) != 1 {
		t.Fatal("worked examples")
	}
}

func TestReciprocity(t *testing.T) {
	var ps []uint64
	for p := uint64(3); p < 1000; p += 2 {
		if isPrime(p) {
			ps = append(ps, p)
		}
	}
	for _, p := range ps {
		for _, q := range ps {
			if p == q {
				continue
			}
			sign := 1
			if p%4 == 3 && q%4 == 3 {
				sign = -1
			}
			if Legendre(p, q)*Legendre(q, p) != sign {
				t.Fatalf("reciprocity fails for %d, %d", p, q)
			}
		}
	}
}
