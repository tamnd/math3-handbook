package binomial

import (
	"fmt"
	"math/big"
	"math/bits"
	"testing"
)

func TestPascalMatchesFormula(t *testing.T) {
	rows := Pascal(60)
	for n, row := range rows {
		var sum uint64
		for k, x := range row {
			if Choose(int64(n), int64(k)).Uint64() != x {
				t.Fatalf("C(%d,%d) = %d", n, k, x)
			}
			if row[n-k] != x {
				t.Fatalf("row %d is not symmetric", n)
			}
			sum += x
		}
		if sum != 1<<n {
			t.Fatalf("row %d sums to %d", n, sum)
		}
	}
}

func TestHockeyStickAndVandermonde(t *testing.T) {
	rows := Pascal(40)
	c := func(n, k int) uint64 {
		if k < 0 || k > n {
			return 0
		}
		return rows[n][k]
	}
	for n := 0; n < 39; n++ {
		for k := 0; k <= n; k++ {
			var s uint64
			for j := k; j <= n; j++ {
				s += c(j, k)
			}
			if s != c(n+1, k+1) {
				t.Fatalf("hockey stick fails at n=%d k=%d", n, k)
			}
		}
	}
	for m := 0; m <= 20; m++ {
		for n := 0; n <= 20; n++ {
			for k := 0; k <= m+n; k++ {
				var s uint64
				for j := 0; j <= k; j++ {
					s += c(m, j) * c(n, k-j)
				}
				if s != c(m+n, k) {
					t.Fatalf("Vandermonde fails at m=%d n=%d k=%d", m, n, k)
				}
			}
		}
	}
}

func TestLucas(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		rows := PascalMod(80, p)
		for n, row := range rows {
			for k, x := range row {
				if Lucas(n, k, p) != x {
					t.Fatalf("p=%d: Lucas(%d,%d) = %d, want %d", p, n, k, Lucas(n, k, p), x)
				}
			}
		}
	}
}

func TestOddEntries(t *testing.T) {
	for n, row := range PascalMod(255, 2) {
		odd := 0
		for _, x := range row {
			odd += x
		}
		if odd != 1<<bits.OnesCount(uint(n)) {
			t.Fatalf("row %d has %d odd entries", n, odd)
		}
	}
	for j := 0; j <= 7; j++ { // row 2^j - 1 is all odd; row 2^j is odd only at its ends
		r1, r2 := PascalMod(1<<j, 2)[(1<<j)-1], PascalMod(1<<j, 2)[1<<j]
		for _, x := range r1 {
			if x != 1 {
				t.Fatalf("row %d has an even entry", (1<<j)-1)
			}
		}
		for k, x := range r2 {
			if want := map[bool]int{true: 1, false: 0}[k == 0 || k == 1<<j]; x != want {
				t.Fatalf("row %d entry %d is %d", 1<<j, k, x)
			}
		}
	}
}

func TestCentralBounds(t *testing.T) {
	for n := int64(1); n <= 200; n++ {
		c := Choose(2*n, n)
		four := new(big.Int).Lsh(big.NewInt(1), uint(2*n))
		lo := new(big.Int).Mul(c, big.NewInt(2*n+1))
		if c.Cmp(four) > 0 || lo.Cmp(four) < 0 {
			t.Fatalf("bounds fail at n=%d", n)
		}
		// 4^n / (2 sqrt n) <= C(2n, n) <= 4^n / sqrt(2n + 1), squared
		c2 := new(big.Int).Mul(c, c)
		f2 := new(big.Int).Mul(four, four)
		if new(big.Int).Mul(c2, big.NewInt(4*n)).Cmp(f2) < 0 || new(big.Int).Mul(c2, big.NewInt(2*n+1)).Cmp(f2) > 0 {
			t.Fatalf("sharp bounds fail at n=%d", n)
		}
	}
}

func TestBallotsAndReflection(t *testing.T) {
	for a := 1; a <= 12; a++ {
		for b := 0; b < a; b++ {
			want := new(big.Int).Mul(Choose(int64(a+b), int64(a)), big.NewInt(int64(a-b)))
			want.Quo(want, big.NewInt(int64(a+b)))
			if int64(Ballots(a, b)) != want.Int64() {
				t.Fatalf("Ballots(%d,%d) = %d, want %d", a, b, Ballots(a, b), want)
			}
		}
	}
	for m := 0; m <= 10; m++ {
		for n := 0; n <= m; n++ {
			want := int64(0)
			if n >= 1 {
				want = Choose(int64(m+n), int64(m+1)).Int64() // reflected paths end at (n - 1, m + 1)
			}
			if int64(PathsTouching(m, n)) != want {
				t.Fatalf("PathsTouching(%d,%d) = %d, want %d", m, n, PathsTouching(m, n), want)
			}
		}
	}
}

func ExampleArt() {
	fmt.Print(Art(7, 2))
	// Output:
	//        #
	//       # #
	//      # . #
	//     # # # #
	//    # . . . #
	//   # # . . # #
	//  # . # . # . #
	// # # # # # # # #
}
