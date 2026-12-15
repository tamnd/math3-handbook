package sieve

import (
	"reflect"
	"testing"
)

func isPrime(n int) bool {
	if n < 2 {
		return false
	}
	for d := 2; d < n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return true
}

func TestPrimes(t *testing.T) {
	ps := Primes(100)
	if len(ps) != 25 || ps[0] != 2 || ps[24] != 97 {
		t.Fatalf("Primes(100) = %v", ps)
	}
	if n := len(Primes(1000)); n != 168 {
		t.Fatalf("len(Primes(1000)) = %d, want 168", n)
	}
	k := 0
	for n := 0; n <= 2000; n++ {
		if isPrime(n) {
			if Primes(2000)[k] != n {
				t.Fatalf("prime %d missing", n)
			}
			k++
		}
	}
}

func TestFactor(t *testing.T) {
	if got := Factor(360); !reflect.DeepEqual(got, []int{2, 2, 2, 3, 3, 5}) {
		t.Fatalf("Factor(360) = %v", got)
	}
	for n := 2; n <= 5000; n++ {
		p := 1
		for _, f := range Factor(n) {
			if !isPrime(f) {
				t.Fatalf("Factor(%d) has %d", n, f)
			}
			p *= f
		}
		if p != n {
			t.Fatalf("the factors of %d multiply to %d", n, p)
		}
	}
}
