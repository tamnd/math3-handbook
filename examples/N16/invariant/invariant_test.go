package invariant

import (
	"math"
	"math/big"
	"slices"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func equal[T comparable](t *testing.T, name string, got, want []T) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

func occurrences(w, u string, places int) int {
	c := 0
	for i := range places {
		if strings.HasPrefix(w[i:], u) {
			c++
		}
	}
	return c
}

// Section 5.1, cor:uqe-leading-digits and exr:uqe-powers-of-three.
func TestLeadingDigits(t *testing.T) {
	count := func(b int64) []int {
		c := make([]int, 9)
		for _, d := range LeadingDigits(b, 1000) {
			c[d-1]++
		}
		return c
	}
	equal(t, "2", count(2), []int{303, 162, 117, 107, 81, 81, 60, 43, 46})
	three := count(3)
	equal(t, "3", three, []int{309, 173, 132, 88, 71, 74, 64, 51, 38})
	equal(t, "first ten", LeadingDigits(2, 10), []int{2, 1, 5, 6, 3, 6, 5, 1, 2, 1})
	worst, at := 0.0, 0
	for d := 1; d <= 9; d++ {
		law := 1000 * math.Log10(1+1/float64(d))
		near(t, "Benford", law, []float64{301.0, 176.1, 124.9, 96.9, 79.2, 66.9, 58.0, 51.2, 45.8}[d-1], 0.05)
		if e := math.Abs(float64(three[d-1]) - law); e > worst {
			worst, at = e, d
		}
	}
	if at != 4 {
		t.Errorf("farthest digit %d", at)
	}
}

// The tables of Section 5.6 and exr:uqe-discrepancies.
func TestDiscrepancies(t *testing.T) {
	rows := []struct {
		name  string
		a     Fraction
		k     int
		want  []float64
		slope float64
	}{
		{"n sqrt2", Root2, 1, []float64{0.0147, 0.0017, 0.0003, 0.00003}, 0},
		{"n^2 sqrt2", Root2, 2, []float64{0.0748, 0.0195, 0.0064, 0.0029, 0.0006}, -0.50},
		{"n^2 pi", Pi, 2, []float64{0.0848, 0.0570, 0.0100, 0.0024, 0.0006}, -0.57},
		{"n^3 sqrt2", Root2, 3, []float64{0.0770, 0.0383, 0.0076, 0.0053, 0.0025}, -0.38},
	}
	for _, r := range rows {
		n := 100
		var d []float64
		for i, want := range r.want {
			d = append(d, Discrepancy(Powers(r.a, r.k, n)))
			tol := 0.00005
			if want == 0.00003 {
				tol = 0.000005
			}
			near(t, r.name, d[i], want, tol)
			n *= 10
		}
		if r.slope != 0 {
			s := 0.0
			for i, v := range d {
				s += float64(i-2) * math.Log10(v) / 10
			}
			near(t, r.name+" slope", s, r.slope, 0.005)
		}
	}
}

// The orbit of the skew product agrees with the products up to n^2 2^-64.
func TestSquares(t *testing.T) {
	x, y := Squares(Root2.Hi, 1000000), Powers(Root2, 2, 1000000)
	for i := range x {
		if e := int64(y[i] - x[i]); e < 0 || float64(e) > float64(i+1)*float64(i+1) {
			t.Fatalf("n = %d: difference %d", i+1, e)
		}
	}
	if 1e12/math.Pow(2, 64) >= 1e-7 {
		t.Error("error bound")
	}
	near(t, "discrepancy", Discrepancy(x), 0.0006, 0.00005)
	// Double precision: neighbors of 10^12 sqrt 2 are 0.0002 apart.
	near(t, "spacing", math.Nextafter(1e12*math.Sqrt2, 2e12)-1e12*math.Sqrt2, 0.0002, 0.0001)
}

// The counts of alg:uqe-word-frequencies.
func TestWordCounts(t *testing.T) {
	m, sum := ThueMorse.WordCounts("001", 10), 0
	for _, u := range []string{"001", "010", "011", "100", "101", "110"} {
		if m[u] != 170 && m[u] != 171 {
			t.Errorf("%s: %d", u, m[u])
		}
		sum += m[u]
	}
	if len(m) != 6 || sum != 1024 {
		t.Errorf("%d words, sum %d", len(m), sum)
	}
	// The algorithm against a direct count.
	long := ThueMorse.Iterate("001", 10)
	for u, c := range m {
		if occurrences(long, u, 1024) != c {
			t.Errorf("direct count of %s", u)
		}
	}
	// The left panel of fig:uqe-words and the limit 1/6.
	long = ThueMorse.Iterate("0", 5)
	for u, c := range map[string]int{"000": 0, "001": 2, "010": 3, "011": 3, "100": 2, "101": 3, "110": 3, "111": 0} {
		if occurrences(long, u, 16) != c {
			t.Errorf("n = 4, %s", u)
		}
	}
	// The number of words of the lengths 1 to 8.
	start := ThueMorse.Iterate("0", 5)
	for l, want := range []int{2, 4, 6, 10, 12, 16, 20, 22} {
		if m := ThueMorse.WordCounts(start[:l+1], 12); len(m) != want {
			t.Errorf("length %d: %d words", l+1, len(m))
		}
	}
	if m := Fibonacci.WordCounts("ab", 2); len(m) != 3 || m["ab"]*m["ba"]*m["aa"] == 0 {
		t.Errorf("Fibonacci words: %v", m)
	}
}

// Q_l p = 2p holds exactly for the frequencies in ex:uqe-thue-morse.
func TestFrequencies(t *testing.T) {
	check := func(p map[string]*big.Rat) {
		image, sum := map[string]*big.Rat{}, new(big.Rat)
		for w, v := range p {
			sum.Add(sum, v)
			for _, u := range ThueMorse.Row(w) {
				if image[u] == nil {
					image[u] = new(big.Rat)
				}
				image[u].Add(image[u], v)
			}
		}
		if len(image) != len(p) || sum.Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("words %v", image)
		}
		for u, v := range image {
			if v.Cmp(new(big.Rat).Mul(p[u], big.NewRat(2, 1))) != 0 {
				t.Errorf("%s: %v", u, v)
			}
		}
	}
	s, d := big.NewRat(1, 6), big.NewRat(1, 3)
	check(map[string]*big.Rat{"00": s, "01": d, "10": d, "11": s})
	check(map[string]*big.Rat{"001": s, "010": s, "011": s, "100": s, "101": s, "110": s})
	equal(t, "row 001", ThueMorse.Row("001"), []string{"010", "101"})
	equal(t, "row 110", ThueMorse.Row("110"), []string{"101", "010"})
}

func TestFibonacci(t *testing.T) {
	r := (1 + math.Sqrt(5)) / 2
	if w := Fibonacci.Iterate("a", 5); w != "abaababaabaab" || strings.Count(w[:10], "a") != 6 {
		t.Error(w)
	}
	m := Fibonacci.WordCounts("ab", 30)
	total := float64(m["aa"] + m["ab"] + m["ba"])
	near(t, "aa", float64(m["aa"])/total, 1/(r*r*r), 1e-9)
	near(t, "aa", 1/(r*r*r), 0.2360, 0.0001)
	near(t, "ab", float64(m["ab"])/total, 1/(r*r), 1e-9)
	near(t, "ba", float64(m["ba"])/total, 1/(r*r), 1e-9)
	near(t, "a", 1/r, 0.6180, 0.0001)
}

func TestOdometer(t *testing.T) {
	near(t, "trailing zeros", TrailingZeros(1000), 0.994, 1e-12)
	equal(t, "2201", AddOne([]int{2, 2, 0, 1}, 3), []int{0, 0, 1, 1})
	equal(t, "222", AddOne([]int{2, 2, 2}, 3), []int{0, 0, 0})
}

// The words of eq:uqe-oxtoby in chk:uqe-not-unique and exr:uqe-minimal-subshift.
func TestBlockShares(t *testing.T) {
	a, b := BlockShares([]int64{3, 3})
	for i, want := range []*big.Rat{big.NewRat(0, 1), big.NewRat(1, 4), big.NewRat(3, 8)} {
		if a[i].Cmp(want) != 0 || new(big.Rat).Add(a[i], b[i]).Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("i = %d: %v, %v", i, a[i], b[i])
		}
	}
	n := make([]int64, 20)
	for i := range n {
		n[i] = 1 << (i + 3)
	}
	a, b = BlockShares(n)
	for i := range a {
		if new(big.Rat).Sub(b[i], a[i]).Cmp(big.NewRat(1, 2)) < 0 {
			t.Errorf("i = %d: difference less than 1/2", i)
		}
	}
}
