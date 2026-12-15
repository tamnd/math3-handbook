package permstat

import (
	"math/big"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

func TestSmall(t *testing.T) {
	w := []int{4, 1, 3, 2} // the permutation of fig:pst-bubble-sort
	if Inv(w) != 4 || Des(w) != 2 || Maj(w) != 4 || BubbleSort(w) != 4 {
		t.Errorf("inv, des, maj, swaps of 4132 = %d, %d, %d, %d", Inv(w), Des(w), Maj(w), BubbleSort(w))
	}
	if got := LehmerCode(w); !reflect.DeepEqual(got, []int{3, 0, 1, 0}) {
		t.Errorf("Lehmer code of 4132 = %v", got)
	}
	if got := Distribution(4, Inv); !poly.Equal(got, poly.New(1, 3, 5, 6, 5, 3, 1)) {
		t.Errorf("inv distribution for n = 4: %v", got)
	}
}

// thm:pst-inversion-gf and thm:pst-macmahon for n <= 9.
func TestInversionAndMajor(t *testing.T) {
	for n := 1; n <= 9; n++ {
		inv := Distribution(n, Inv)
		if !poly.Equal(inv, InvProduct(n)) {
			t.Fatalf("n = %d: inv distribution %v", n, inv)
		}
		if maj := Distribution(n, Maj); !poly.Equal(maj, inv) {
			t.Fatalf("n = %d: maj distribution %v", n, maj)
		}
	}
}

func TestSignInversions(t *testing.T) {
	for n := 1; n <= 7; n++ {
		ForEach(n, func(w []int) {
			if (Inv(w)-(n-Cycles(w)))%2 != 0 {
				t.Fatalf("parity of %v", w)
			}
			if Inv(Inverse(w)) != Inv(w) {
				t.Fatalf("inv of the inverse of %v", w)
			}
		})
	}
}

func TestLehmer(t *testing.T) {
	for n := 1; n <= 7; n++ {
		var prev []int
		ForEach(n, func(w []int) {
			c := LehmerCode(w)
			s := 0
			for i, ci := range c {
				if ci < 0 || ci > n-1-i {
					t.Fatalf("code %v out of range", c)
				}
				s += ci
			}
			if s != Inv(w) || !reflect.DeepEqual(FromLehmer(c), w) {
				t.Fatalf("Lehmer code of %v", w)
			}
			if prev != nil && !less(prev, c) { // the code keeps the lexicographic order
				t.Fatalf("order of codes %v, %v", prev, c)
			}
			prev = c
		})
	}
}

func less(a, b []int) bool {
	for i := range a {
		if a[i] != b[i] {
			return a[i] < b[i]
		}
	}
	return false
}

func TestFoata(t *testing.T) {
	for n := 1; n <= 8; n++ {
		seen := map[string]bool{}
		ForEach(n, func(w []int) {
			u := Foata(w)
			if Inv(u) != Maj(w) || u[n-1] != w[n-1] {
				t.Fatalf("Foata(%v) = %v", w, u)
			}
			if !reflect.DeepEqual(FoataInverse(u), w) {
				t.Fatalf("FoataInverse(%v) = %v, want %v", u, FoataInverse(u), w)
			}
			seen[string(rune(0))+fmtKey(u)] = true
		})
		if len(seen) != factorial(n) {
			t.Fatalf("Foata is not onto for n = %d", n)
		}
	}
	if got := Foata([]int{3, 1, 5, 4, 2, 6}); Inv(got) != 8 || !reflect.DeepEqual(got, []int{5, 3, 4, 1, 2, 6}) {
		t.Errorf("Foata(315426) = %v", got)
	}
}

func fmtKey(u []int) string {
	b := make([]byte, len(u))
	for i, x := range u {
		b[i] = byte('0' + x)
	}
	return string(b)
}

func factorial(n int) int {
	f := 1
	for k := 2; k <= n; k++ {
		f *= k
	}
	return f
}

// prop:pst-eulerian-recurrence, thm:pst-worpitzky and thm:pst-eulerian-gf.
func TestEulerian(t *testing.T) {
	for n := 1; n <= 9; n++ {
		row := EulerianRow(n)
		des := Distribution(n, func(w []int) int { return Des(w) + 1 })
		if !poly.Equal(row, des) {
			t.Fatalf("n = %d: Eulerian row %v, des %v", n, row, des)
		}
		if exc := Distribution(n, func(w []int) int { return Exc(w) + 1 }); !poly.Equal(row, exc) {
			t.Fatalf("n = %d: exc distribution %v", n, exc)
		}
	}
	for n := 1; n <= 12; n++ {
		row := EulerianRow(n)
		for x := int64(0); x <= 15; x++ { // Worpitzky: x^n = sum A(n, k) C(x + k - 1, n)
			s := new(big.Int)
			for k := 1; k <= n; k++ {
				b := new(big.Int)
				if x+int64(k)-1 >= int64(n) {
					b.Binomial(x+int64(k)-1, int64(n))
				}
				s.Add(s, b.Mul(b, row.Coeff(k)))
			}
			want := new(big.Int).Exp(big.NewInt(x), big.NewInt(int64(n)), nil)
			if s.Cmp(want) != 0 {
				t.Fatalf("Worpitzky fails for n = %d, x = %d", n, x)
			}
		}
		// (1 - x)^(n+1) times the sum of k^n x^k for k <= N agrees with
		// A_n(x) up to x^N.
		const N = 30
		c := make([]*big.Int, N+1)
		for k := range c {
			c[k] = new(big.Int).Exp(big.NewInt(int64(k)), big.NewInt(int64(n)), nil)
		}
		p := poly.Poly(c)
		for i := 0; i <= n; i++ {
			p = poly.Mul(p, poly.New(1, -1))
		}
		for k := 0; k <= N; k++ {
			if p.Coeff(k).Cmp(row.Coeff(k)) != 0 {
				t.Fatalf("Eulerian gf fails for n = %d at x^%d", n, k)
			}
		}
	}
}

// thm:pst-fundamental-bijection.
func TestFundamental(t *testing.T) {
	if got := Fundamental([]int{3, 6, 1, 2, 5, 7, 4}); !reflect.DeepEqual(got, []int{3, 1, 5, 7, 4, 2, 6}) {
		t.Errorf("Fundamental = %v", got)
	}
	for n := 1; n <= 8; n++ {
		ForEach(n, func(w []int) {
			u := Fundamental(w)
			if !reflect.DeepEqual(FundamentalInverse(u), w) {
				t.Fatalf("round trip of %v", w)
			}
			if Records(u) != Cycles(w) || Des(u) != Deficiencies(w) || Deficiencies(w) != Exc(Inverse(w)) {
				t.Fatalf("statistics of %v and %v", w, u)
			}
		})
	}
}

func catalan(n int) int {
	c := 1
	for k := 0; k < n; k++ {
		c = c * 2 * (2*k + 1) / (k + 2)
	}
	return c
}

// thm:pst-avoid-132 and thm:pst-stack-sortable.
func TestPatterns(t *testing.T) {
	for n := 1; n <= 8; n++ {
		count := map[string]int{}
		ForEach(n, func(w []int) {
			s := Sorted(StackSort(w))
			if s == Contains(w, []int{2, 3, 1}) {
				t.Fatalf("stack sort of %v", w)
			}
			for _, p := range [][]int{{1, 2, 3}, {1, 3, 2}, {2, 3, 1}} {
				if !Contains(w, p) {
					count[fmtKey(p)]++
				}
			}
		})
		for p, k := range count {
			if k != catalan(n) {
				t.Fatalf("n = %d: %d avoiders of %s, want %d", n, k, p, catalan(n))
			}
		}
	}
}
