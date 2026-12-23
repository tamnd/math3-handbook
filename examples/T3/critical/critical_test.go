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

func TestGram(t *testing.T) {
	for n, want := range map[int]float64{-1: 9.6669, 0: 17.8456, 1: 23.1703, 2: 27.6702, 3: 31.7180, 126: 282.4547, 134: 295.5839} {
		near(t, "g_n", Gram(n), want, 1e-4)
	}
	bad, open := GramFailures(0, int(pick(134, 647)))
	t.Log(len(bad), open, bad)
	if open > 0 || len(bad) < 2 || bad[0] != 126 || bad[1] != 134 {
		t.Error("wrong failures of Gram's law", bad, open)
	}
	if *long && len(bad) != 22 {
		t.Error("wrong number of failures", len(bad))
	}
}

func TestTuring(t *testing.T) {
	for _, r := range [][3]float64{{200, 210, 79}, {200, 215, 79}, {200, 220, 79}, {200, 230, 79}, {300, 315, 138}, {300, 320, 138},
		{1000, 1005, 649}, {1000, 1010, 649}, {1000, 1015, 649}, {1000, 1020, 649}, {1000, 1030, 649}} {
		if r[1] > pick(320, 1030) {
			break
		}
		below, above := TestPoints(14, r[0], heights()), TestPoints(r[0], r[1], heights())
		if !Alternate(below) || !Alternate(above) {
			t.Error("a sign is not proved", r)
		}
		t.Log(r, len(below)-1, len(above)-1, UpperCount(above))
	}
	low, high := ArgumentIntegrals(heights())
	t.Log("integral of S", low, high)
}

func TestAreas(t *testing.T) {
	for _, T := range []float64{100, 200, 400} {
		if 2*T > pick(320, 1030) {
			break
		}
		p, m := Areas(T, 2*T, heights())
		t.Log(T, p, m, p+m, p-m)
	}
	p, m := Areas(100, 120, heights())
	t.Log("100..120", p, m)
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
	t.Log(len(g), len(s), sum/float64(len(s)), s[lo], g[lo], s[hi], g[hi], small, big)
}

func TestLehmer(t *testing.T) {
	z := zeta.Zeros(7005, 7005.2, 0.01)
	top, at := 0.0, 0.0
	for i := 0; i <= 200; i++ {
		u := z[0] + (z[1]-z[0])*float64(i)/200
		if v := math.Abs(zeta.HardyZ(u)); v > top {
			top, at = v, u
		}
	}
	t.Logf("%.7f %d %.7f at %.6f", z, len(z), top, at)
	d := (z[1] - z[0]) * math.Log(7005/(2*math.Pi)) / (2 * math.Pi)
	t.Log(d)
}

func TestMertens(t *testing.T) {
	m, at, r := LargestMertens(int(pick(1e5, 1e6)))
	t.Log(m, at, r)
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
	t.Log(len(bad), bad)
	t.Log(s[5040], Robin(5040, s[5040]), s[10080], Robin(10080, s[10080]))
	near(t, "Robin 5040", Robin(5040, s[5040]), 1.0055, 1)
}

func TestNonresidues(t *testing.T) {
	n := int(pick(1e5, 1e6))
	primes := arith.Primes(n)
	record, ratio, worst := 0, 0.0, 0
	for _, p := range primes[1:] {
		q := LeastNonresidue(p, primes)
		l := math.Log(float64(p))
		if q > record {
			record = q
			t.Log("record", p, q, float64(q)/(l*l))
		}
		if v := float64(q) / (l * l); p > 100 && v > ratio {
			ratio, worst = v, p
		}
	}
	t.Log(ratio, worst)
}
