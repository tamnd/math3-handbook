package bounds

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

func TestVolumeAndBounds(t *testing.T) {
	if v := Volume(2, 10, 2).Int64(); v != 56 {
		t.Errorf("V_2(10, 2) = %d, want 56", v)
	}
	if h := HammingBound(2, 10, 5).Int64(); h != 18 {
		t.Errorf("Hamming bound for (10, 5) = %d, want 18", h)
	}
	if p, ok := Plotkin(2, 8, 5); !ok || p != 5 {
		t.Errorf("Plotkin(2, 8, 5) = %d, %v, want 5", p, ok)
	}
	if p, ok := Plotkin(2, 9, 6); !ok || p != 4 {
		t.Errorf("Plotkin(2, 9, 6) = %d, %v, want 4", p, ok)
	}
	if _, ok := Plotkin(2, 8, 4); ok {
		t.Error("the Plotkin bound needs d > n/2")
	}
	for r, n := 2, 4; r <= 5; r, n = r+1, 3*n+1 {
		d := 1
		for range r - 1 {
			d *= 3
		}
		if p, ok := Plotkin(3, n, d); !ok || p != 3*d {
			t.Errorf("ternary simplex code with r = %d: Plotkin gives %d, want %d", r, p, 3*d)
		}
	}
}

func TestLexicode(t *testing.T) {
	for _, c := range []struct{ n, d, size int }{{7, 3, 16}, {8, 4, 16}, {5, 3, 4}, {6, 3, 8}, {8, 3, 16}, {9, 5, 4}, {10, 5, 8}} {
		code := Lexicode(c.n, c.d)
		if len(code) != c.size || MinDistance(code) != c.d {
			t.Errorf("lexicode(%d, %d): %d words, distance %d", c.n, c.d, len(code), MinDistance(code))
		}
		if gv := GilbertVarshamov(2, c.n, c.d); gv.Cmp(big.NewInt(int64(len(code)))) > 0 {
			t.Errorf("lexicode(%d, %d) is below the Gilbert bound %v", c.n, c.d, gv)
		}
	}
	// Length 7, distance 3: closed under addition, 2^4 words, distance 3. The
	// dual has 8 words, and the 7 columns of a check matrix are distinct and
	// nonzero, so the code is a Hamming code.
	code := Lexicode(7, 3)
	for _, x := range code {
		for _, y := range code {
			if !slices.Contains(code, x^y) {
				t.Fatalf("%07b + %07b is not in the lexicode", x, y)
			}
		}
	}
	t.Logf("lexicode(7, 3) = %07b", code)
}

func TestLargestCode(t *testing.T) {
	want := map[int][]int{
		3: {3: 2, 4: 2, 5: 4, 6: 8, 7: 16},
		4: {4: 2, 5: 2, 6: 4, 7: 8, 8: 16},
		5: {5: 2, 6: 2, 7: 2, 8: 4, 9: 6},
	}
	for d, row := range want {
		for n, size := range row {
			if n < d {
				continue // the row starts at n = d
			}
			code := LargestCode(n, d)
			if len(code) != size || MinDistance(code) < d {
				t.Errorf("A_2(%d, %d): found %d, want %d", n, d, len(code), size)
			}
			m := big.NewInt(int64(size))
			if Singleton(2, n, d).Cmp(m) < 0 || HammingBound(2, n, d).Cmp(m) < 0 || GilbertVarshamov(2, n, d).Cmp(m) > 0 {
				t.Errorf("A_2(%d, %d) = %d breaks a bound", n, d, size)
			}
			if p, ok := Plotkin(2, n, d); ok && p < size {
				t.Errorf("A_2(%d, %d) = %d breaks the Plotkin bound %d", n, d, size, p)
			}
		}
	}
}

// distanceFromColumns returns the least number of dependent columns, found by
// a search over all words of the code with the given check matrix.
func distanceFromColumns(p int, cols []int) int {
	best := len(cols) + 1
	var walk func(i, sum, weight int)
	walk = func(i, sum, weight int) {
		if i == len(cols) {
			if sum == 0 && weight > 0 {
				best = min(best, weight)
			}
			return
		}
		for a := 0; a < p; a++ {
			w := weight
			if a > 0 {
				w++
			}
			walk(i+1, sum, w)
			sum = addColumns(p, sum, cols[i])
		}
	}
	walk(0, 0, 0)
	return best
}

func TestVarshamov(t *testing.T) {
	for _, c := range []struct{ p, r, d int }{{2, 3, 3}, {2, 4, 4}, {2, 5, 4}, {2, 6, 5}, {3, 2, 3}, {3, 3, 4}, {3, 4, 5}, {5, 2, 3}} {
		// The largest n that the theorem promises.
		n := c.r + 1
		for Volume(c.p, n, c.d-2).Cmp(power(c.p, c.r)) < 0 {
			n++
		}
		if Volume(c.p, n-1, c.d-2).Cmp(power(c.p, c.r)) >= 0 {
			n--
		}
		cols := Varshamov(c.p, c.r, c.d, 14)
		t.Logf("p = %d, r = %d, d = %d: the theorem gives n = %d, the search %d: %v", c.p, c.r, c.d, n, len(cols), cols)
		if len(cols) < n {
			t.Errorf("only %d columns, want at least %d", len(cols), n)
		}
		if len(cols) > c.r && len(cols) <= 14 {
			if got := distanceFromColumns(c.p, cols); got < c.d {
				t.Errorf("p = %d, r = %d: distance %d, want at least %d", c.p, c.r, got, c.d)
			}
		}
	}
}

func TestCurves(t *testing.T) {
	for _, q := range []int{2, 3, 4, 16, 49, 256} {
		theta := 1 - 1/float64(q)
		for i := 1; i < 200; i++ {
			c := CurvesAt(q, theta*float64(i)/200)
			upper := min(c.Singleton, c.Hamming, c.Plotkin, c.Elias)
			if q == 2 {
				upper = min(upper, c.MRRW)
			}
			if c.GV > upper {
				t.Errorf("q = %d, step %d: lower bound %v above %v", q, i, c.GV, upper)
			}
			// Elias is below Hamming for every q, and below Plotkin for q = 2, 3.
			if c.Elias > c.Hamming || (q <= 3 && c.Elias > c.Plotkin) {
				t.Errorf("q = %d, step %d: Elias is not the better bound", q, i)
			}
		}
	}
	if c := CurvesAt(2, 0.1); math.Abs(c.GV-0.531) > 5e-4 || math.Abs(c.Hamming-0.7136) > 5e-4 {
		t.Errorf("curves at 0.1: %+v", c)
	}
}
