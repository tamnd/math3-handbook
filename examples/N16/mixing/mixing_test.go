package mixing

import (
	"math"
	"math/rand/v2"
	"strings"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func correlation(n int) float64 {
	p, q := Correlation(n)
	return float64(p) / float64(q)
}

func TestWord(t *testing.T) {
	heights := []int{1, 4, 13, 40, 121, 364, 1093, 3280}
	for k, h := range heights {
		w := Word(k)
		if len(w) != h {
			t.Errorf("height %d = %d, want %d", k, len(w), h)
		}
		zeros, pairs, pow := 0, 0, int(math.Pow(3, float64(k)))
		for i, s := range w {
			if s == 0 {
				zeros++
				if i > 0 && w[i-1] == 0 {
					pairs++
				}
			}
		}
		if zeros != pow || pairs != (pow-1)/2 {
			t.Errorf("word %d has %d zeros and %d pairs 00", k, zeros, pairs)
		}
	}
	var b strings.Builder
	for _, s := range Word(2) {
		b.WriteByte('0' + s)
	}
	if b.String() != "0010001010010" {
		t.Errorf("B_2 = %s", b.String())
	}
}

// The peaks at the heights are 1/2 - 1/(2*3^(n+1)), exactly.
func TestPeaks(t *testing.T) {
	pow := 3
	for _, h := range []int{1, 4, 13, 40, 121, 364, 1093} {
		p, q := Correlation(h)
		if 2*p*pow != (pow-1)*q {
			t.Errorf("Correlation(%d) = %d/%d", h, p, q)
		}
		pow *= 3
	}
}

// The numbers printed in Section 4.9 and in the exercise on Chacon's map.
func TestCorrelation(t *testing.T) {
	for n, want := range map[int]float64{
		0: 0.6667, 1: 0.3333, 2: 0.4444, 3: 0.4444, 4: 0.4444, 9: 0.5185,
		13: 0.4815, 27: 0.5432, 40: 0.4938, 81: 0.5514, 243: 0.5542,
		729: 0.5551, 1093: 0.4998, 1094: 0.4999, 1095: 0.3890,
	} {
		near(t, "correlation", correlation(n), want, 5e-5)
	}
	best, at, low, lowAt := 0.0, 0, 1.0, 0
	sum, far, multiples := 0.0, 0, 0
	for n := range 2001 {
		c := correlation(n)
		if n > 0 && c > best {
			best, at = c, n
		}
		if n > 1 && c < low {
			low, lowAt = c, n
		}
		switch n {
		case 10:
			near(t, "mean 10", sum/10, 0.0519, 5e-5)
		case 100:
			near(t, "mean 100", sum/100, 0.0257, 5e-5)
		case 1000:
			near(t, "mean 1000", sum/1000, 0.0164, 6e-5)
		}
		sum += math.Abs(c - 4.0/9)
		if n > 0 && math.Abs(c-4.0/9) > 0.05 {
			far++
			if n > 366 && n%27 == 0 {
				multiples++
			}
		}
	}
	near(t, "mean to 2000", (sum-2.0/9)/2000, 0.0145, 5e-5)
	if far != 41 || multiples != 16 {
		t.Errorf("%d values are far, %d multiples of 27 above 366", far, multiples)
	}
	near(t, "largest", best, 1214.0/2187, 1e-15)
	if at != 729 || lowAt != 1095 {
		t.Errorf("largest value at %d, smallest at %d", at, lowAt)
	}
}

// The word of a larger tower gives the same measure.
func TestCorrelationAgainstOrbit(t *testing.T) {
	w := Word(9)
	for _, n := range []int{1, 2, 5, 13, 50} {
		hits := 0
		for i := 0; i+n < len(w); i++ {
			if w[i] == 0 && w[i+n] == 0 {
				hits++
			}
		}
		near(t, "share", float64(hits)*2/3/math.Pow(3, 9), correlation(n), 2e-3)
	}
}

func TestMarkov(t *testing.T) {
	p := [][]float64{{0.9, 0.1}, {0.5, 0.5}}
	for n := range 40 {
		got := 5.0 / 6 * Power(p, n)[0][0]
		near(t, "markov", got, 25.0/36+5.0/36*math.Pow(0.4, float64(n)), 1e-14)
	}
	near(t, "error after 25 steps", 5.0/36*math.Pow(0.4, 25)*1e11, 1.6, 0.05)
	cycle := [][]float64{{0, 1, 0}, {0, 0, 1}, {1, 0, 0}}
	if c := Power(cycle, 7); c[0][1] != 1 || c[0][0] != 0 {
		t.Errorf("power of the cycle: %v", c)
	}
}

// For the cat map only the constant wave is common from the first step on.
func TestCharacters(t *testing.T) {
	cat := [4]int{2, 1, 1, 1}
	near(t, "cat, n = 0", CharacterSum(cat, 0, 100001), 0.5, 1e-5)
	for n := 1; n <= 20; n++ {
		if c := CharacterSum(cat, n, 1001); c != 0.25 {
			t.Errorf("cat, n = %d: %v", n, c)
		}
	}
	turn := [4]int{0, -1, 1, 0}
	near(t, "turn, n = 1", CharacterSum(turn, 1, 100001), 0.25, 0)
	near(t, "turn, n = 2", CharacterSum(turn, 2, 100001), 0, 1e-5)
	orbit := Orbit(turn, [2]int{1, 0}, 5)
	if orbit[4] != orbit[0] || orbit[2] != [2]int{-1, 0} {
		t.Errorf("orbit of the turn: %v", orbit)
	}
	if o := Orbit(cat, [2]int{1, 0}, 4); o[3] != [2]int{13, 8} {
		t.Errorf("orbit of the cat map: %v", o)
	}
}

func TestSample(t *testing.T) {
	disc := func(x, y float64) bool { return (x-0.5)*(x-0.5)+(y-0.5)*(y-0.5) < 0.09 }
	near(t, "square of the area", math.Pow(0.09*math.Pi, 2), 0.0799, 5e-5)
	for n, want := range map[int][2]float64{
		0: {0.2826, 0.0005}, 1: {0, 0}, 2: {0.0893, 0.0003}, 3: {0.0743, 0.0003},
		4: {0.0786, 0.0003}, 6: {0.0798, 0.0003}, 8: {0.0801, 0.0003},
	} {
		p, se := Sample([4]uint64{2, 1, 1, 1}, disc, n, 1000000, rand.New(rand.NewPCG(1, 0)))
		near(t, "share", p, want[0], 5.01e-5)
		near(t, "standard error", se, want[1], 5.01e-5)
	}
}
