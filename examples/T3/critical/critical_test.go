package critical

import (
	"flag"
	"math"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/explicit"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

var long = flag.Bool("long", false, "compute all tables of the chapter")

func pick(short, all float64) float64 {
	if *long {
		return all
	}
	return short
}

var heights = sync.OnceValue(func() []float64 { return explicit.Heights(pick(320, 1030)) })

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %.9g, want %.9g within %g", name, got, want, eps)
	}
}

func upTo(T float64) (g []float64) {
	for _, h := range heights() {
		if h <= T {
			g = append(g, h)
		}
	}
	return g
}

// must reports an error if a count is not the number of the text.
func must(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", name, got, want)
	}
}

func same(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

func TestGram(t *testing.T) {
	for n, want := range map[int]float64{-1: 9.6669, 0: 17.8456, 1: 23.1703, 2: 27.6702, 3: 31.7180, 125: 280.8025, 126: 282.4547, 127: 284.1044, 134: 295.5839} {
		near(t, "g_n", Gram(n), want, 1e-4)
	}
	for n, want := range map[int]float64{0: 2.3402, 1: -1.4574, 2: 2.8451, 3: -0.9253, 125: -7.0032, 126: -0.0276, 127: -1.4283, 128: 1.9804} {
		near(t, "Z(g_n)", zeta.HardyZ(Gram(n)), want, 1e-4)
	}
	all := []int{126, 134, 195, 211, 232, 254, 288, 367, 377, 379, 397, 400, 461, 507, 518, 529, 567, 578, 595, 618, 626, 637}
	last, want := int(pick(134, 647)), all[:2]
	if *long {
		want = all
	}
	bad, open := GramFailures(0, last)
	if open > 0 || !same(bad, want) {
		t.Error("wrong failures of Gram's law", bad, open)
	}
}

func TestTuring(t *testing.T) {
	for _, r := range [][4]float64{{200, 210, 79, 79.8075}, {200, 220, 79, 79.6813}, {200, 230, 79, 79.6139}, {300, 315, 138, 138.6915}, {300, 320, 138, 138.6400},
		{1000, 1005, 649, 650.0475}, {1000, 1010, 649, 649.8188}, {1000, 1020, 649, 649.6546}, {1000, 1030, 649, 649.5989}} {
		if r[1] > pick(320, 1030) {
			break
		}
		below, above := TestPoints(14, r[0], heights()), TestPoints(r[0], r[1], heights())
		if !Alternate(below) || !Alternate(above) {
			t.Error("a sign is not proved", r)
		}
		must(t, "sign changes", len(below)-1, int(r[2]))
		near(t, "upper bound for the count", UpperCount(above), r[3], 1e-3)
		t.Log(r, len(above)-1, UpperCount(above))
	}
	low, high := ArgumentIntegrals(heights())
	near(t, "least integral of S", low, -0.0594, 1e-4)
	near(t, "largest integral of S", high, pick(high, 1.2932), 1e-4)
	t.Log(low, high)
}

func TestAreas(t *testing.T) {
	for _, r := range [][3]float64{{100, 74.7301, -85.1560}, {200, 173.3337, -156.3191}, {400, 330.6240, -352.6833}} {
		if T := r[0]; 2*T <= pick(320, 1030) {
			p, m := Areas(T, 2*T, heights())
			near(t, "positive area", p, r[1], 1e-3)
			near(t, "negative area", m, r[2], 1e-3)
		}
	}
	p, m := Areas(100, 120, heights())
	near(t, "positive area", p, 22.6154, 1e-3)
	near(t, "negative area", m, -8.9243, 1e-3)
}

func TestSpacings(t *testing.T) {
	g := upTo(pick(320, 1000))
	s := Spacings(g)
	sum, lo, hi := 0.0, 0, 0
	small, big := 0, 0
	for i, v := range s {
		sum += v
		if v < s[lo] {
			lo = i
		}
		if v > s[hi] {
			hi = i
		}
		if v < 0.5 {
			small++
		}
		if v > 1.5 {
			big++
		}
	}
	t.Log(len(g), sum/float64(len(s)), s[lo], g[lo], s[hi], g[hi], small, big)
	if !*long {
		return
	}
	must(t, "zeros up to 1000", len(g), 649)
	must(t, "spacings below 0.5", small, 45)
	must(t, "spacings above 1.5", big, 65)
	near(t, "mean", sum/float64(len(s)), 0.998, 1e-3)
	near(t, "least", s[lo], 0.2363, 1e-4)
	near(t, "height of the least", g[lo], 750.656, 1e-3)
	near(t, "largest", s[hi], 2.2014, 1e-4)
	near(t, "height of the largest", g[hi], 650.669, 1e-3)
}

func TestLehmer(t *testing.T) {
	z := zeta.Zeros(7005, 7005.2, 0.01)
	if len(z) != 2 {
		t.Fatal("wrong number of zeros", z)
	}
	near(t, "first zero", z[0], 7005.06287, 1e-5)
	near(t, "second zero", z[1], 7005.10056, 1e-5)
	top := 0.0
	for i := 0; i <= 200; i++ {
		top = math.Max(top, math.Abs(zeta.HardyZ(z[0]+(z[1]-z[0])*float64(i)/200)))
	}
	near(t, "largest |Z|", top, 0.00397, 1e-5)
	near(t, "spacing", Spacings(z)[0], 0.0421, 1e-4)
}

func TestMertens(t *testing.T) {
	m, at, r := LargestMertens(1e6)
	must(t, "largest |M(n)|", m, 368)
	must(t, "place", at, 926265)
	near(t, "largest quotient", r, 0.4722, 1e-4)
	v, l := MertensTable([]int{10, 100, 1000, 10000, 100000, 1000000})
	if !same(v, []int{-1, 1, 2, -23, -48, 212}) || !same(l, []int{2, 4, 12, 43, 132, 368}) {
		t.Error("wrong table of M", v, l)
	}
}

func TestIntervalPrimes(t *testing.T) {
	primes := arith.Primes(20000)
	x := 100000000
	for _, r := range []struct {
		theta    float64
		h, count int
		quotient float64
	}{{0.5, 10000, 551, 1.0150}, {0.525, 15848, 863, 1.0031}, {17.0 / 30, 34145, 1854, 1.0002}, {7.0 / 12, 46415, 2531, 1.0045}, {0.75, 1000000, 54208, 0.9985}, {0.625, 100000, 5411, 0.9967}} {
		h := int(math.Pow(float64(x), r.theta) + 1e-6)
		must(t, "length", h, r.h)
		must(t, "primes in the interval", IntervalPrimes(x, h, primes), r.count)
		near(t, "quotient", float64(r.count)*math.Log(float64(x))/float64(h), r.quotient, 1e-4)
	}
	p, gap, at := arith.Primes(1e6), 0, 0
	for i := 1; i < len(p); i++ {
		if d := p[i] - p[i-1]; d > gap {
			gap, at = d, p[i-1]
		}
	}
	must(t, "largest gap", gap, 114)
	must(t, "largest gap after", at, 492113)
}

func TestRobin(t *testing.T) {
	n := int(pick(1e5, 1e6))
	s := DivisorSums(n)
	var bad []int
	h := 0.0
	for k := 1; k <= n; k++ {
		if k >= 3 && Robin(k, s[k]) >= 1 {
			bad = append(bad, k)
		}
		h += 1 / float64(k)
		if k > 1 && float64(s[k]) >= h+math.Exp(h)*math.Log(h) {
			t.Error("Lagarias fails at", k)
		}
	}
	must(t, "exceptions", len(bad), 26)
	must(t, "last exception", bad[25], 5040)
	must(t, "σ(5040)", s[5040], 19344)
	must(t, "σ(10080)", s[10080], 39312)
	near(t, "Robin 5040", Robin(5040, s[5040]), 1.00556, 1e-5)
	near(t, "Robin 10080", Robin(10080, s[10080]), 0.98582, 1e-5)
}

func TestNonresidues(t *testing.T) {
	primes := arith.Primes(int(pick(1e5, 1e6)))
	records := [][2]int{{3, 2}, {7, 3}, {23, 5}, {71, 7}, {311, 11}, {479, 13}, {1559, 17}, {5711, 19}, {10559, 23}, {18191, 29}, {31391, 31}, {366791, 43}}
	record, ratio, worst, k := 0, 0.0, 0, 0
	for _, p := range primes[1:] {
		q := LeastNonresidue(p, primes)
		l := math.Log(float64(p))
		if q > record {
			record = q
			if k >= len(records) || records[k] != [2]int{p, q} {
				t.Error("wrong record", p, q)
			}
			k++
		}
		if v := float64(q) / (l * l); p > 100 && v > ratio {
			ratio, worst = v, p
		}
	}
	must(t, "worst prime", worst, 479)
	near(t, "largest quotient", ratio, 0.3413, 1e-4)
}
