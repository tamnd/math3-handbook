package machin

import (
	"fmt"
	"math/big"
	"strings"
	"testing"
)

// The first 50 decimal digits of pi, from a published table.
const pi50 = "314159265358979323846264338327950288419716939937510"

// arctanInvRat is the partial sum of the series for arctan(1/m) with k terms,
// as an exact fraction.
func arctanInvRat(m int64, k int64) *big.Rat {
	s := new(big.Rat)
	for j := int64(0); j < k; j++ {
		den := new(big.Int).Exp(big.NewInt(m), big.NewInt(2*j+1), nil)
		den.Mul(den, big.NewInt(2*j+1))
		term := new(big.Rat).SetFrac(big.NewInt(1), den)
		if j%2 == 0 {
			s.Add(s, term)
		} else {
			s.Sub(s, term)
		}
	}
	return s
}

func TestArctanInvBound(t *testing.T) {
	// Compare with the exact partial sum with many more terms: its error is
	// below 1/m^(2K+1), far below the bound k + 1 in units of 1/S.
	for _, m := range []int64{2, 5, 239} {
		for _, d := range []int64{5, 20, 60} {
			scale := new(big.Int).Exp(big.NewInt(10), big.NewInt(d), nil)
			a, k := ArctanInv(m, scale)
			exact := arctanInvRat(m, k+20)
			exact.Mul(exact, new(big.Rat).SetInt(scale))
			diff := new(big.Rat).Sub(new(big.Rat).SetInt(a), exact)
			diff.Abs(diff)
			if diff.Cmp(new(big.Rat).SetInt64(k+1)) >= 0 {
				t.Errorf("m = %d, d = %d: error %s is not below k + 1 = %d",
					m, d, diff.FloatString(3), k+1)
			}
		}
	}
}

func TestPiFirstDigits(t *testing.T) {
	r, err := Pi(50, 10)
	if err != nil {
		t.Fatal(err)
	}
	if r.Digits != pi50 {
		t.Errorf("got %s, want %s", r.Digits, pi50)
	}
}

func TestPi1000(t *testing.T) {
	r, err := Pi(1000, 10)
	if err != nil {
		t.Fatal(err)
	}
	if len(r.Digits) != 1001 || !strings.HasPrefix(r.Digits, pi50) {
		t.Fatalf("wrong start or length %d", len(r.Digits))
	}
	// The six nines that start at the 762nd decimal digit.
	if got := r.Digits[762:768]; got != "999999" {
		t.Errorf("digits 762 to 767 are %s, want 999999", got)
	}
	// A run with more digits must extend this one.
	r2, err := Pi(1100, 10)
	if err != nil {
		t.Fatal(err)
	}
	if !strings.HasPrefix(r2.Digits, r.Digits) {
		t.Errorf("the 1100-digit run does not extend the 1000-digit run")
	}
}

func ExamplePi() {
	r, err := Pi(1000, 10)
	if err != nil {
		fmt.Println(err)
		return
	}
	d := r.Digits
	fmt.Println("terms:", r.K5, r.K239, "bound:", r.Bound)
	fmt.Println("first:", d[:1]+"."+d[1:51])
	fmt.Println("last: ", d[951:])
	// Output:
	// terms: 722 212 bound: 12420
	// first: 3.14159265358979323846264338327950288419716939937510
	// last:  18577805321712268066130019278766111959092164201989
}
