package crt

import (
	"math/big"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

func ints(xs ...int64) []*big.Int {
	r := make([]*big.Int, len(xs))
	for i, x := range xs {
		r[i] = big.NewInt(x)
	}
	return r
}

func TestSolveSmall(t *testing.T) {
	// the problem of Sunzi: 2 mod 3, 3 mod 5, 2 mod 7 gives 23
	x, err := Solve(ints(2, 3, 2), ints(3, 5, 7))
	if err != nil || x.Int64() != 23 {
		t.Fatalf("Sunzi: %v, %v", x, err)
	}
	if _, err := Solve(ints(1, 0), ints(4, 6)); err != ErrNotCoprime {
		t.Fatalf("moduli 4 and 6: err = %v", err)
	}
	if _, err := Solve(ints(1), ints(0)); err != ErrModulus {
		t.Fatalf("modulus 0: err = %v", err)
	}
	if x, err := Solve(ints(5, 2), ints(1, 3)); err != nil || x.Int64() != 2 {
		t.Fatalf("modulus 1: %v, %v", x, err)
	}
	if x, err := Solve(nil, nil); err != nil || x.Sign() != 0 {
		t.Fatalf("no moduli: %v, %v", x, err)
	}
}

// TestSolveAll checks every pair of remainders for the moduli 4, 9 and 5
// against a search through 0, ..., 179.
func TestSolveAll(t *testing.T) {
	m := []int64{4, 9, 5}
	seen := make(map[int64]bool)
	for a := int64(0); a < 4; a++ {
		for b := int64(0); b < 9; b++ {
			for c := int64(-5); c < 0; c++ {
				x, err := Solve(ints(a, b, c), ints(m...))
				if err != nil {
					t.Fatal(err)
				}
				v := x.Int64()
				if v < 0 || v >= 180 || v%4 != a || v%9 != b || (v-c)%5 != 0 {
					t.Fatalf("(%d, %d, %d): x = %d", a, b, c, v)
				}
				seen[v] = true
			}
		}
	}
	if len(seen) != 180 {
		t.Fatalf("%d distinct solutions, want 180", len(seen))
	}
}

func TestInterpolate(t *testing.T) {
	// the values 1, 3, 2 at 0, 1, 2 over F_5 give 1 + x + x^2
	f := Interpolate(5, []int{0, 1, 2}, []int{1, 3, 2})
	if !f.Equal(fpoly.New(5, 1, 1, 1)) {
		t.Fatalf("f = %v", f)
	}
	rng := rand.New(rand.NewSource(7))
	for _, p := range []int{2, 3, 5, 7, 101} {
		for trial := 0; trial < 50; trial++ {
			n := 1 + rng.Intn(p)
			xs := rng.Perm(p)[:n]
			ys := make([]int, n)
			for i := range ys {
				ys[i] = rng.Intn(p)
			}
			f := Interpolate(p, xs, ys)
			if f.Deg() >= n {
				t.Fatalf("p = %d: deg %d for %d nodes", p, f.Deg(), n)
			}
			for i, a := range xs {
				if f.Eval(a) != ys[i] {
					t.Fatalf("p = %d: f(%d) = %d, want %d", p, a, f.Eval(a), ys[i])
				}
			}
		}
	}
}

func TestInterpolateEqualNodes(t *testing.T) {
	defer func() {
		if recover() == nil {
			t.Fatal("no panic for the nodes 1 and 6 modulo 5")
		}
	}()
	Interpolate(5, []int{1, 6}, []int{0, 1})
}

func TestMulModular(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	ps := Primes(220, 1<<31)
	for i := 1; i < len(ps); i++ {
		if ps[i] >= ps[i-1] || ps[i] >= 1<<31 {
			t.Fatalf("primes out of order: %d, %d", ps[i-1], ps[i])
		}
	}
	// 220 primes above 2^30 have a product above 2^6600, more than the
	// product of two numbers below 10^1000 < 2^3322 each.
	ten := new(big.Int).Exp(big.NewInt(10), big.NewInt(1000), nil)
	for trial := 0; trial < 5; trial++ {
		a := new(big.Int).Rand(rng, ten)
		b := new(big.Int).Rand(rng, ten)
		if got, want := MulModular(a, b, ps), new(big.Int).Mul(a, b); got.Cmp(want) != 0 {
			t.Fatalf("trial %d: wrong product", trial)
		}
	}
	if got := MulModular(big.NewInt(1234), big.NewInt(5678), []int64{1009, 1013, 1019}); got.Int64() != 1234*5678 {
		t.Fatalf("1234 * 5678 = %v", got)
	}
}

func distinctPrimes(n int) int {
	k := 0
	for q := 2; q*q <= n; q++ {
		if n%q == 0 {
			k++
			for n%q == 0 {
				n /= q
			}
		}
	}
	if n > 1 {
		k++
	}
	return k
}

// TestCounts checks prop:rcrt-idempotents-zn and the count of the square
// roots of 1 modulo an odd n.
func TestCounts(t *testing.T) {
	if got := Idempotents(30); !slices.Equal(got, []int{0, 1, 6, 10, 15, 16, 21, 25}) {
		t.Fatalf("idempotents of Z/30: %v", got)
	}
	if got := SquareRootsOfOne(15); !slices.Equal(got, []int{1, 4, 11, 14}) {
		t.Fatalf("square roots of 1 in Z/15: %v", got)
	}
	for n := 2; n <= 2000; n++ {
		k := distinctPrimes(n)
		if got := len(Idempotents(n)); got != 1<<k {
			t.Fatalf("Z/%d has %d idempotents, want %d", n, got, 1<<k)
		}
		if n%2 == 1 {
			if got := len(SquareRootsOfOne(n)); got != 1<<k {
				t.Fatalf("Z/%d has %d square roots of 1, want %d", n, got, 1<<k)
			}
		}
	}
}
