package matchings

import (
	"math/big"
	"slices"
	"testing"
)

var one, minus = big.NewRat(1, 1), big.NewRat(-1, 1)

// The numbers 1, 2, 5, 14, 42, 132 of Section 6.7. The recursion counts all
// matchings, and the normal words give each of them once and without a circle.
func TestNormalWords(t *testing.T) {
	catalan := []int{1, 1}
	for n := 2; n <= 6; n++ {
		sum := 0
		for k := range n {
			sum += catalan[k] * catalan[n-1-k]
		}
		catalan = append(catalan, sum)
	}
	if !slices.Equal(catalan[1:], []int{1, 2, 5, 14, 42, 132}) {
		t.Fatalf("numbers of matchings: %v", catalan)
	}
	for n := 1; n <= 6; n++ {
		seen := map[string]bool{}
		for _, w := range NormalWords(n) {
			m, circles := w.Value(n)
			if circles != 0 || !m.Planar() || seen[m.Key()] {
				t.Errorf("n=%d, word %v: circles %d, matching %v", n, w, circles, m.Pair)
			}
			seen[m.Key()] = true
			if got := Read(m); !slices.Equal(got, w) {
				t.Errorf("n=%d: read %v from the picture of %v", n, got, w)
			}
		}
		if len(seen) != catalan[n] {
			t.Errorf("n=%d: %d normal words, want %d", n, len(seen), catalan[n])
		}
	}
}

func TestRelations(t *testing.T) {
	for n := 2; n <= 5; n++ {
		for i := 1; i < n; i++ {
			for j := 1; j < n; j++ {
				a, c := Word{i, j, i}.Value(n)
				switch d := max(i-j, j-i); {
				case d == 0 && (c != 2 || a.Key() != E(n, i).Key()),
					d == 1 && (c != 0 || a.Key() != E(n, i).Key()):
					t.Errorf("n=%d: e_%d e_%d e_%d is wrong", n, i, j, i)
				case d >= 2:
					x, _ := Word{i, j}.Value(n)
					y, _ := Word{j, i}.Value(n)
					if x.Key() != y.Key() {
						t.Errorf("n=%d: e_%d and e_%d do not commute", n, i, j)
					}
				}
			}
		}
	}
}

// The products of the first check, of the exercise on circles and of the
// exercise on normal words.
func TestProducts(t *testing.T) {
	a, c := Word{2, 1, 3, 2, 2}.Value(4)
	b, _ := Word{2, 1, 3, 2}.Value(4)
	if c != 1 || a.Key() != b.Key() || a.Pair[0] != 3 || a.Pair[1] != 2 {
		t.Error("e_2 e_1 e_3 e_2 e_2")
	}
	x, _ := Word{1, 3}.Value(4)
	y, c1 := Word{1, 3, 2, 1, 3}.Value(4)
	z, c2 := Word{1, 3, 1, 3}.Value(4)
	if x.Key() != y.Key() || x.Key() != z.Key() || c1 != 1 || c2 != 2 {
		t.Error("products of e_1 e_3")
	}
	m := New(5, 5, [2]int{0, 3}, [2]int{1, 2}, [2]int{4, 5}, [2]int{6, 7}, [2]int{8, 9})
	if w := Read(m); !slices.Equal(w, Word{2, 1, 4, 3, 2}) {
		t.Errorf("read %v", w)
	}
}

// The braid relation holds for δ = -A² - A^{-2} and fails for δ = 2.
func TestBraidRelation(t *testing.T) {
	for k := int64(1); k <= 10; k++ {
		v := big.NewRat(k+12, 10) // 13/10, 14/10, …
		for _, n := range []int{3, 4} {
			good := Algebra{n, BraidDelta(v)}
			for i := 1; i < n; i++ {
				p := good.Mul(good.Cross(i, v), good.CrossInverse(i, v))
				if d := p.Plus(Of(One(n), one), minus); len(d) != 0 {
					t.Errorf("A=%v: s_%d has a wrong inverse", v, i)
				}
			}
			for i := 1; i+1 < n; i++ {
				if d := good.defect(i, v); len(d) != 0 {
					t.Errorf("A=%v: the braid relation fails", v)
				}
			}
		}
		bad := Algebra{3, big.NewRat(2, 1)}
		f := new(big.Rat).Sub(bad.Delta, BraidDelta(v))
		f.Quo(f, v)
		want := Of(E(3, 1), f).Plus(Of(E(3, 2), f), minus)
		d := bad.defect(1, v)
		if len(d) != 2 || len(d.Plus(want, minus)) != 0 {
			t.Errorf("A=%v, δ=2: the difference is not the formula of the text", v)
		}
	}
}

func (a Algebra) defect(i int, v *big.Rat) Element {
	s, u := a.Cross(i, v), a.Cross(i+1, v)
	return a.Mul(s, u, s).Plus(a.Mul(u, s, u), minus)
}

// The idempotent of TL_3 and its trace δ³ - 2δ.
func TestIdempotent(t *testing.T) {
	for _, delta := range []*big.Rat{big.NewRat(0, 1), big.NewRat(3, 1), big.NewRat(5, 2)} {
		a := Algebra{3, delta}
		y := new(big.Rat).Mul(delta, delta)
		y.Inv(y.Sub(y, one))
		x := new(big.Rat).Mul(delta, y)
		x.Neg(x)
		e, f := Of(E(3, 1), one), Of(E(3, 2), one)
		p := Of(One(3), one).Plus(e, x).Plus(f, x).Plus(a.Mul(e, f), y).Plus(a.Mul(f, e), y)
		if len(a.Mul(e, p)) != 0 || len(a.Mul(f, p)) != 0 || len(a.Mul(p, p).Plus(p, minus)) != 0 {
			t.Errorf("δ=%v: no idempotent", delta)
		}
		want := new(big.Rat).Mul(delta, delta)
		want.Mul(want.Sub(want, big.NewRat(2, 1)), delta)
		if a.Trace(p).Cmp(want) != 0 {
			t.Errorf("δ=%v: trace %v, want %v", delta, a.Trace(p), want)
		}
	}
}
