package rsa

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestRSA(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	for range 5 {
		k := GenerateKey(512, rnd)
		if k.N.BitLen() < 511 || k.N.BitLen() > 512 {
			t.Fatalf("N has %d bits", k.N.BitLen())
		}
		if !k.P.ProbablyPrime(20) || !k.Q.ProbablyPrime(20) {
			t.Fatal("P or Q is not prime")
		}
		for range 50 {
			m := new(big.Int).Rand(rnd, k.N)
			c := k.Encrypt(m)
			if k.Decrypt(c).Cmp(m) != 0 {
				t.Fatalf("Decrypt(Encrypt(%v)) differs", m)
			}
			if k.DecryptCRT(c).Cmp(m) != 0 {
				t.Fatalf("DecryptCRT(Encrypt(%v)) differs", m)
			}
		}
	}
}

// TestSharedFactor shows that two keys with a common prime are broken by
// one gcd.
func TestSharedFactor(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	k1 := GenerateKey(512, rnd)
	q := randomPrime(256, k1.E, rnd)
	n2 := new(big.Int).Mul(k1.P, q)
	if g := new(big.Int).GCD(nil, nil, k1.N, n2); g.Cmp(k1.P) != 0 {
		t.Fatal("gcd(N1, N2) is not P")
	}
}

func BenchmarkDecrypt(b *testing.B) {
	k := GenerateKey(2048, rand.New(rand.NewSource(3)))
	c := k.Encrypt(big.NewInt(42))
	for b.Loop() {
		k.Decrypt(c)
	}
}

func BenchmarkDecryptCRT(b *testing.B) {
	k := GenerateKey(2048, rand.New(rand.NewSource(3)))
	c := k.Encrypt(big.NewInt(42))
	for b.Loop() {
		k.DecryptCRT(c)
	}
}
