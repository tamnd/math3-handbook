package primality

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T1/modarith"
)

// TestIsPrime compares IsPrime with big.ProbablyPrime, which is exact below
// 2^64, for 10^5 random numbers of each size and for all n < 10^5.
func TestIsPrime(t *testing.T) {
	for n := uint64(0); n < 100000; n++ {
		if IsPrime(n) != new(big.Int).SetUint64(n).ProbablyPrime(0) {
			t.Fatalf("IsPrime(%d) is wrong", n)
		}
	}
	rnd := rand.New(rand.NewSource(1))
	for i := range 100000 {
		n := rnd.Uint64()>>uint(i%60) | 1
		if IsPrime(n) != new(big.Int).SetUint64(n).ProbablyPrime(0) {
			t.Fatalf("IsPrime(%d) is wrong", n)
		}
	}
	// The strong pseudoprimes to the first k prime bases (Jaeschke).
	for _, n := range []uint64{2047, 1373653, 25326001, 3215031751, 2152302898747,
		3474749660383, 341550071728321, 3825123056546413051} {
		if IsPrime(n) {
			t.Errorf("IsPrime(%d) = true", n)
		}
	}
	if !Strong(3825123056546413051, 2) || !Strong(3825123056546413051, 31) || Strong(3825123056546413051, 37) {
		t.Error("3825123056546413051 should pass the bases up to 31 and fail 37")
	}
}

// isCarmichael applies Korselt's criterion with the factors of n.
func isCarmichael(n uint64) bool {
	ps, es := modarith.Factor(n)
	if len(ps) < 2 {
		return false
	}
	for i, p := range ps {
		if es[i] > 1 || (n-1)%(p-1) != 0 {
			return false
		}
	}
	return true
}

// TestCarmichael finds the 43 Carmichael numbers below 10^6 as the odd
// composite n that pass the Fermat test to every base a < n prime to n
// among the first 50, and checks them against Korselt's criterion and the
// Miller-Rabin test.
func TestCarmichael(t *testing.T) {
	var found []uint64
	for n := uint64(9); n < 1000000; n += 2 {
		if IsPrime(n) {
			continue
		}
		k := isCarmichael(n)
		pass := true
		for a := uint64(2); a < 50 && pass; a++ {
			if gcd(a, n) == 1 && !Fermat(n, a) {
				pass = false
			}
		}
		if pass != k {
			t.Fatalf("n = %d: Fermat %v, Korselt %v", n, pass, k)
		}
		if k {
			found = append(found, n)
		}
	}
	if len(found) != 43 || found[0] != 561 || found[1] != 1105 || found[2] != 1729 {
		t.Fatalf("Carmichael numbers below 10^6: %d, starting %v", len(found), found[:3])
	}
	// Bases 2 and 3 of Miller-Rabin catch each of them.
	for _, n := range found {
		if Strong(n, 2) && Strong(n, 3) {
			t.Errorf("%d passes the strong test to the bases 2 and 3", n)
		}
	}
}

func gcd(a, b uint64) uint64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// TestLiars checks the bound of Rabin and Monier on the strong liars, and
// the bound 1/2 on the Euler liars, for odd composite n < 3000.
func TestLiars(t *testing.T) {
	for n := uint64(9); n < 3000; n += 2 {
		if IsPrime(n) {
			continue
		}
		strong, euler := 0, 0
		for a := uint64(1); a < n; a++ {
			if Strong(n, a) {
				strong++
			}
			if Euler(n, a) {
				euler++
			}
		}
		if uint64(4*strong) > n-1 {
			t.Errorf("n = %d has %d strong liars", n, strong)
		}
		if uint64(2*euler) > n-1 {
			t.Errorf("n = %d has %d Euler liars", n, euler)
		}
		if n == 9 && strong != 2 {
			t.Errorf("n = 9 has %d strong liars, want 2", strong)
		}
	}
	// Every strong liar is an Euler liar, for n = 561.
	for a := uint64(1); a < 561; a++ {
		if Strong(561, a) && !Euler(561, a) {
			t.Errorf("a = %d", a)
		}
	}
}

// TestProbablyPrime compares the test with random bases with big.ProbablyPrime
// on numbers of 200 to 600 bits.
func TestProbablyPrime(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	primes := 0
	for i := range 2000 {
		n := new(big.Int).Rand(rnd, new(big.Int).Lsh(big.NewInt(1), uint(200+i%400)))
		n.SetBit(n, 0, 1)
		got, want := ProbablyPrime(n, 20, rnd), n.ProbablyPrime(20)
		if got != want {
			t.Fatalf("ProbablyPrime(%v) = %v", n, got)
		}
		if got {
			primes++
		}
	}
	if primes == 0 {
		t.Fatal("no primes found")
	}
	for _, n := range []int64{0, 1, 4, 9, 561} {
		if ProbablyPrime(big.NewInt(n), 10, rnd) {
			t.Errorf("ProbablyPrime(%d) = true", n)
		}
	}
	for _, n := range []int64{2, 3, 5, 7, 65537} {
		if !ProbablyPrime(big.NewInt(n), 10, rnd) {
			t.Errorf("ProbablyPrime(%d) = false", n)
		}
	}
}

// TestLucasLehmer finds the Mersenne primes 2^p - 1 with odd p < 1300.
func TestLucasLehmer(t *testing.T) {
	want := []uint{3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127, 521, 607, 1279}
	var got []uint
	for p := uint(3); p < 1300; p += 2 {
		if IsPrime(uint64(p)) && LucasLehmer(p) {
			got = append(got, p)
		}
	}
	if len(got) != len(want) {
		t.Fatalf("got %v", got)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("got %v", got)
		}
	}
}
