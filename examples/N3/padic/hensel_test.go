package padic

import (
	"math/big"
	"slices"
	"testing"
)

// The square root of -1 in the 5-adic numbers that starts with the digit 2.
func TestSqrtMinusOneFive(t *testing.T) {
	xs, err := SqrtLift(big.NewInt(-1), 2, 5, 20)
	if err != nil {
		t.Fatal(err)
	}
	want := []int64{2, 7, 57, 182, 2057, 14557}
	for i, w := range want {
		if xs[i].Int64() != w {
			t.Errorf("x_%d = %v, want %d", i+1, xs[i], w)
		}
	}
	pk := big.NewInt(1)
	for j, x := range xs {
		pk.Mul(pk, big.NewInt(5))
		r := new(big.Int).Mul(x, x)
		r.Add(r, big.NewInt(1)).Mod(r, pk)
		if r.Sign() != 0 {
			t.Errorf("x_%d^2 + 1 is not divisible by 5^%d", j+1, j+1)
		}
		if j > 0 && new(big.Int).Sub(x, xs[j-1]).Mod(new(big.Int).Sub(x, xs[j-1]), new(big.Int).Quo(pk, big.NewInt(5))).Sign() != 0 {
			t.Errorf("x_%d and x_%d differ in a low digit", j, j+1)
		}
	}
	d := Digits(xs[19], 5, 20)
	if !slices.Equal(d[:6], []int64{2, 1, 2, 1, 3, 4}) {
		t.Errorf("digits %v", d[:6])
	}
	t.Logf("digits of the root with digit 2: %v", d)
}

// The two roots are negatives of each other: x_k + y_k = 5^k.
func TestTwoRoots(t *testing.T) {
	xs, _ := SqrtLift(big.NewInt(-1), 2, 5, 20)
	ys, err := SqrtLift(big.NewInt(-1), 3, 5, 20)
	if err != nil {
		t.Fatal(err)
	}
	pk := big.NewInt(1)
	for k := range xs {
		pk.Mul(pk, big.NewInt(5))
		if s := new(big.Int).Add(xs[k], ys[k]); s.Cmp(pk) != 0 {
			t.Fatalf("x_%d + y_%d = %v, want 5^%d", k+1, k+1, s, k+1)
		}
	}
	t.Logf("digits of the root with digit 3: %v", Digits(ys[19], 5, 20))
}

func TestOtherPrimes(t *testing.T) {
	cases := []struct{ a, x1, p int64 }{{2, 3, 7}, {-1, 5, 13}, {6, 1, 5}, {10, 1, 3}}
	for _, c := range cases {
		xs, err := SqrtLift(big.NewInt(c.a), c.x1, c.p, 15)
		if err != nil {
			t.Fatalf("%v: %v", c, err)
		}
		pk := new(big.Int).Exp(big.NewInt(c.p), big.NewInt(15), nil)
		r := new(big.Int).Mul(xs[14], xs[14])
		r.Sub(r, big.NewInt(c.a)).Mod(r, pk)
		if r.Sign() != 0 {
			t.Errorf("%v: no root modulo p^15", c)
		}
	}
}

func TestErrors(t *testing.T) {
	if _, err := SqrtLift(big.NewInt(-1), 1, 3, 5); err == nil {
		t.Error("1 is not a square root of -1 modulo 3")
	}
	if _, err := SqrtLift(big.NewInt(-1), 2, 2, 5); err == nil {
		t.Error("p = 2 is not allowed")
	}
	if _, err := SqrtLift(big.NewInt(-1), 2, 9, 5); err == nil {
		t.Error("9 is not prime")
	}
}
