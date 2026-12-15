package stirling

import (
	"fmt"
	"math/big"
	"testing"
)

func ints(xs []*big.Int) []int64 {
	out := make([]int64, len(xs))
	for i, x := range xs {
		out[i] = x.Int64()
	}
	return out
}

func TestSmall(t *testing.T) {
	S, c := Second(7), First(7)
	if got := fmt.Sprint(ints(S[7])); got != "[0 1 63 301 350 140 21 1]" {
		t.Errorf("S(7, k) = %s", got)
	}
	if got := fmt.Sprint(ints(c[7])); got != "[0 720 1764 1624 735 175 21 1]" {
		t.Errorf("c(7, k) = %s", got)
	}
	if got := fmt.Sprint(ints(BellTriangle(10))); got != "[1 1 2 5 15 52 203 877 4140 21147 115975]" {
		t.Errorf("B = %s", got)
	}
}

// TestRowSums checks that the Bell numbers of the triangle are the row sums of S, and that the row sums of c are
// the factorials, up to n = 100.
func TestRowSums(t *testing.T) {
	const n = 100
	B, C := BellTriangle(n), BellSum(n)
	c := First(n)
	f := big.NewInt(1)
	for m := 0; m <= n; m++ {
		if B[m].Cmp(C[m]) != 0 {
			t.Fatalf("B_%d: %v and %v", m, B[m], C[m])
		}
		if m > 0 {
			f.Mul(f, big.NewInt(int64(m)))
		}
		sum := new(big.Int)
		for _, x := range c[m] {
			sum.Add(sum, x)
		}
		if sum.Cmp(f) != 0 {
			t.Fatalf("the row %d of c sums to %v", m, sum)
		}
	}
}

// TestFalling checks x^n = sum S(n, k) x(x-1)...(x-k+1) for x, n up to 20.
func TestFalling(t *testing.T) {
	S := Second(20)
	for n := 0; n <= 20; n++ {
		for x := int64(0); x <= 20; x++ {
			want := new(big.Int).Exp(big.NewInt(x), big.NewInt(int64(n)), nil)
			got := new(big.Int)
			for k := 0; k <= n; k++ {
				f := big.NewInt(1)
				for i := int64(0); i < int64(k); i++ {
					f.Mul(f, big.NewInt(x-i))
				}
				got.Add(got, f.Mul(f, S[n][k]))
			}
			if got.Cmp(want) != 0 {
				t.Fatalf("n = %d, x = %d: %v, want %v", n, x, got, want)
			}
		}
	}
}

func ExampleBellTriangle() {
	B := BellTriangle(30)
	limit := new(big.Int).Lsh(big.NewInt(1), 64)
	for n, b := range B {
		if b.Cmp(limit) >= 0 {
			fmt.Println(n, B[n-1], b)
			break
		}
	}
	fmt.Println(B[30])
	// Output:
	// 26 4638590332229999353 49631246523618756274
	// 846749014511809332450147
}
