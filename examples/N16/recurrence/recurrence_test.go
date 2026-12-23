package recurrence

import (
	"fmt"
	"math"
	"reflect"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// The probabilities are fractions with the denominator 2^t, so they are exact
// in floating point for t up to 50.
func TestLaw(t *testing.T) {
	law := Law(0, 3, 600)
	want := []float64{0, 1. / 2, 0, 0, 1. / 16, 1. / 32, 1. / 32, 1. / 32, 7. / 256}
	if !reflect.DeepEqual(law[:9], want) {
		t.Errorf("law of 000: %v", law[:9])
	}
	one := Law(1, 3, 600)
	if !reflect.DeepEqual(one[:7], []float64{0, 0, 0, 1. / 8, 1. / 8, 1. / 8, 7. / 64}) {
		t.Errorf("law of 001: %v", one[:7])
	}
	for w := 0; w < 8; w++ {
		sum, mean := 0.0, 0.0
		for n, p := range Law(w, 3, 600) {
			sum += p
			mean += float64(n) * p
		}
		near(t, "sum", sum, 1, 1e-12)
		near(t, "mean", mean, 8, 1e-12)
	}
	near(t, "ratio of the tail", law[60]/law[59], 0.9196, 5e-5)
}

func TestWaiting(t *testing.T) {
	near(t, "000", Waiting(0, 3, 1000), 14, 1e-11)
	near(t, "001", Waiting(1, 3, 1000), 8, 1e-11)
	// the mean of r on the whole space is half the integral of r(r+1) over A
	for w, want := range map[int]float64{0: 12, 1: 6} {
		s := 0.0
		for n, p := range Law(w, 3, 1000) {
			s += float64(n*(n+1)) / 2 * p / 8
		}
		near(t, "mean on X", s, want, 1e-11)
		near(t, "and the word", s+2, Waiting(w, 3, 1000), 1e-11)
	}
}

// The golden rotation with F_29/F_30 in the place of the golden number.
func TestRotation(t *testing.T) {
	p, q := 514229, 832040
	a := q / 10
	count := Rotation(p, q, a)
	if len(count) != 3 {
		t.Fatalf("return times: %v", count)
	}
	total := 0
	for r, n := range count {
		total += r * n
	}
	if total != q {
		t.Errorf("sum of the return times: %d, want %d", total, q)
	}
	t.Log(count)
	if want := map[int]int{5: 8179, 8: 36836, 13: 38189}; !reflect.DeepEqual(count, want) {
		t.Errorf("counts: %v, want %v", count, want)
	}
	near(t, "5", float64(count[5])/float64(a), 0.0983, 5e-5)
	near(t, "8", float64(count[8])/float64(a), 0.4427, 5e-5)
	near(t, "13", float64(count[13])/float64(a), 0.4590, 5e-5)
}

func TestLongest(t *testing.T) {
	name := func(c []int) string {
		s := ""
		for _, q := range c {
			s += string("RBG"[q])
		}
		return s
	}
	for _, v := range []struct{ r, k, n, count int }{{2, 3, 8, 3}, {3, 3, 26, 8}, {2, 4, 34, 14}} {
		n, all := Longest(v.r, v.k)
		if n != v.n || len(all) != v.count {
			t.Errorf("r = %d, k = %d: length %d with %d colorings", v.r, v.k, n, len(all))
		}
		for _, c := range all {
			t.Log(v.r, v.k, name(c))
			for a := 0; a < n; a++ {
				for d := 1; a+(v.k-1)*d < n; d++ {
					same := true
					for j := 1; j < v.k; j++ {
						same = same && c[a+j*d] == c[a]
					}
					if same {
						t.Errorf("progression in %s", name(c))
					}
				}
			}
		}
	}
	_, all := Longest(2, 3)
	got := []string{}
	for _, c := range all {
		got = append(got, name(c))
	}
	if fmt.Sprint(got) != "[RRBBRRBB RBRBBRBR RBBRRBBR]" {
		t.Error(got)
	}
}

func TestMixed(t *testing.T) {
	for _, v := range [][3]int{{3, 3, 9}, {3, 4, 18}, {3, 5, 22}, {3, 6, 32}, {4, 4, 35}} {
		if got := Mixed(v[0], v[1]); got != v[2] {
			t.Errorf("lengths %d, %d: got %d, want %d", v[0], v[1], got, v[2])
		}
	}
}

func TestPeriod(t *testing.T) {
	for n, want := range map[int]int{1: 1, 2: 3, 5: 10, 10: 30, 50: 150, 124: 15, 128: 96, 150: 300, 250: 750} {
		if got := Period(n); got != want {
			t.Errorf("period for %d: %d, want %d", n, got, want)
		}
	}
	equal := []int{}
	for n := 1; n <= 300; n++ {
		if p := Period(n); p > 3*n {
			t.Errorf("period for %d is %d", n, p)
		} else if p == 3*n {
			equal = append(equal, n)
		}
	}
	if !reflect.DeepEqual(equal, []int{10, 50, 250}) {
		t.Errorf("period 3n for %v", equal)
	}
	for _, p := range []int{2, 3, 5, 7, 11, 13, 89, 97, 293} {
		if Period(p) > p*p-1 {
			t.Errorf("period for the prime %d", p)
		}
	}
}
