package schubert

import (
	"math/big"
	"math/rand"
	"reflect"
	"testing"
)

func binom(n, k int) int {
	b := 1
	for i := 1; i <= k; i++ {
		b = b * (n - k + i) / i
	}
	return b
}

func TestGr24(t *testing.T) {
	s := Symbols(2, 4)
	want := [][]int{{1, 2}, {1, 3}, {2, 3}, {1, 4}, {2, 4}, {3, 4}}
	if !reflect.DeepEqual(s, want) {
		t.Fatalf("symbols %v", s)
	}
	var dims []int
	for _, x := range s {
		dims = append(dims, Dim(x))
	}
	if !reflect.DeepEqual(dims, []int{0, 1, 2, 2, 3, 4}) {
		t.Errorf("dimensions %v", dims)
	}
	p := Pattern([]int{2, 4}, 4)
	if string(p[0]) != "*100" || string(p[1]) != "*0*1" {
		t.Errorf("pattern of (2, 4): %q", p)
	}
	edges := 0
	for _, a := range s {
		for _, b := range s {
			if Below(a, b) && Dim(b) == Dim(a)+1 {
				edges++
			}
		}
	}
	if edges != 6 {
		t.Errorf("%d edges", edges)
	}
}

func TestGr37(t *testing.T) {
	c := CellCounts(3, 7)
	if want := []int{1, 1, 2, 3, 4, 4, 5, 4, 4, 3, 2, 1, 1}; !reflect.DeepEqual(c, want) {
		t.Fatalf("c_r = %v", c)
	}
	total := 0
	for _, v := range c {
		total += v
	}
	if total != 35 || len(c)-1 != 12 || AltSum(c) != 3 {
		t.Errorf("total %d, top %d, P(-1) = %d", total, len(c)-1, AltSum(c))
	}
}

// TestCounts compares the cells with the partitions of the corollary on the
// cell count, and the stars of each pattern with the dimension.
func TestCounts(t *testing.T) {
	for n := 1; n <= 9; n++ {
		for k := 0; k <= n; k++ {
			s := Symbols(k, n)
			if len(s) != binom(n, k) {
				t.Errorf("Gr_%d(R^%d): %d symbols", k, n, len(s))
			}
			for r, v := range CellCounts(k, n) {
				if v != Partitions(r, k, n-k) {
					t.Errorf("Gr_%d(R^%d), r = %d: %d cells", k, n, r, v)
				}
			}
			for _, x := range s {
				stars := 0
				for _, row := range Pattern(x, n) {
					for _, b := range row {
						if b == '*' {
							stars++
						}
					}
				}
				if stars != Dim(x) {
					t.Errorf("%v: %d stars", x, stars)
				}
			}
		}
	}
}

func rank(a [][]*big.Rat) int {
	if len(a) == 0 {
		return 0
	}
	b := make([][]*big.Rat, len(a))
	for i := range a {
		b[i] = make([]*big.Rat, len(a[i]))
		for j := range a[i] {
			b[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	r := 0
	for c := 0; c < len(b[0]) && r < len(b); c++ {
		p := r
		for p < len(b) && b[p][c].Sign() == 0 {
			p++
		}
		if p == len(b) {
			continue
		}
		b[r], b[p] = b[p], b[r]
		for i := r + 1; i < len(b); i++ {
			f := new(big.Rat).Quo(b[i][c], b[r][c])
			for j := range b[i] {
				b[i][j].Sub(b[i][j], new(big.Rat).Mul(f, b[r][j]))
			}
		}
		r++
	}
	return r
}

func cols(a [][]*big.Rat, from int) [][]*big.Rat {
	out := make([][]*big.Rat, len(a))
	for i := range a {
		out[i] = a[i][from:]
	}
	return out
}

// TestEchelon checks the symbol against its definition: dim(P cap F^j) is k
// minus the rank of the columns after the j-th.
func TestEchelon(t *testing.T) {
	r := rand.New(rand.NewSource(11))
	for range 400 {
		n := 1 + r.Intn(7)
		k := 1 + r.Intn(n)
		a := make([][]*big.Rat, k)
		for i := range a {
			a[i] = make([]*big.Rat, n)
			for j := range a[i] {
				v := int64(0)
				if r.Intn(3) > 0 {
					v = int64(r.Intn(7) - 3)
				}
				a[i][j] = big.NewRat(v, 1)
			}
		}
		s, w, err := Echelon(a)
		if rank(a) < k {
			if err != ErrRank {
				t.Errorf("%v: error %v", a, err)
			}
			continue
		}
		if err != nil || rank(append(a, w...)) != k {
			t.Fatalf("%v: %v, %v", a, w, err)
		}
		for i := 1; i <= k; i++ {
			j := 1
			for k-rank(cols(a, j)) < i {
				j++
			}
			if s[i-1] != j {
				t.Errorf("%v: symbol %v", a, s)
			}
		}
		pat := Pattern(s, n)
		for i := range w {
			for l := range w[i] {
				switch pat[i][l] {
				case '1':
					if w[i][l].Cmp(big.NewRat(1, 1)) != 0 {
						t.Errorf("%v: w = %v", a, w)
					}
				case '0':
					if w[i][l].Sign() != 0 {
						t.Errorf("%v: w = %v", a, w)
					}
				}
			}
		}
	}
}

func TestExample(t *testing.T) {
	q := func(v int64) *big.Rat { return big.NewRat(v, 1) }
	a := [][]*big.Rat{{q(5), q(0), q(2), q(1)}, {q(3), q(1), q(2), q(1)}}
	s, w, err := Echelon(a)
	// the rows (s, 1, 0, 0) and (t, 0, w, 1) of the text with s = -2, t = 5, w = 2
	want := [][]*big.Rat{{q(-2), q(1), q(0), q(0)}, {q(5), q(0), q(2), q(1)}}
	if err != nil || !reflect.DeepEqual(s, []int{2, 4}) {
		t.Fatalf("%v %v", s, err)
	}
	for i := range want {
		for j := range want[i] {
			if w[i][j].Cmp(want[i][j]) != 0 {
				t.Errorf("w = %v", w)
			}
		}
	}
}
