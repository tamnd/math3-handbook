package transversality

import (
	"errors"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

const width = 1e-6

func ellipse(x0, y0, a, b float64) Curve {
	return Curve{
		{Cos: []float64{x0, a}},
		{Cos: []float64{y0}, Sin: []float64{0, b}},
	}
}

func count(t *testing.T, p Pair) int {
	t.Helper()
	found, err := p.Count(width)
	if err != nil {
		t.Fatal(err)
	}
	return len(found)
}

func TestEllipses(t *testing.T) {
	circle := ellipse(0, 0, 1, 1)
	for _, c := range []struct {
		name string
		q    Curve
		want int
	}{
		{"crossing ellipse", ellipse(0, 0, 1.5, 0.7), 4},
		{"shifted circle", ellipse(1, 0, 1, 1), 2},
		{"inside", ellipse(0, 0, 0.5, 0.5), 0},
		{"outside", ellipse(3, 0, 1, 1), 0},
	} {
		if got := count(t, Pair{P: circle, Q: c.q}); got != c.want {
			t.Errorf("%s: %d crossings, want %d", c.name, got, c.want)
		}
	}
	// The points of the first case by hand: x^2 + y^2 = 1 and
	// (x/1.5)^2 + (y/0.7)^2 = 1.
	y2 := (1 - 1/2.25) / (1/0.49 - 1/2.25)
	x2 := 1 - y2
	found, err := Pair{P: circle, Q: ellipse(0, 0, 1.5, 0.7)}.Count(width)
	if err != nil {
		t.Fatal(err)
	}
	for _, z := range found {
		p, _ := circle.At(z.At[0])
		if !p[0].Mul(p[0]).Contains(x2) || !p[1].Mul(p[1]).Contains(y2) {
			t.Errorf("the box %v misses the point (%.4f, %.4f)", z.At, math.Sqrt(x2), math.Sqrt(y2))
		}
	}
}

func TestEllipsesPushed(t *testing.T) {
	// The certificate also holds for all pairs within 1/128.
	p := Pair{P: ellipse(0, 0, 1, 1), Q: ellipse(0, 0, 1.5, 0.7), Mu: 1.0 / 128}
	if got := count(t, p); got != 4 {
		t.Errorf("%d crossings with mu = 1/128, want 4", got)
	}
}

func TestTangent(t *testing.T) {
	// Two circles that touch from outside at (1, 0).
	p := Pair{P: ellipse(0, 0, 1, 1), Q: ellipse(2, 0, 1, 1)}
	if _, err := p.Count(width); !errors.Is(err, ErrUndecided) {
		t.Fatalf("tangent circles: error %v", err)
	}
	// A push to either side is certified.
	p.Q = ellipse(1.99, 0, 1, 1)
	if got := count(t, p); got != 2 {
		t.Errorf("pushed in: %d", got)
	}
	p.Q = ellipse(2.01, 0, 1, 1)
	if got := count(t, p); got != 0 {
		t.Errorf("pushed out: %d", got)
	}
}

func random(rng *rand.Rand, degree int, size float64) Curve {
	var c Curve
	for i := range c {
		c[i] = Trig{Cos: make([]float64, degree+1), Sin: make([]float64, degree+1)}
		for k := 0; k <= degree; k++ {
			scale := size / float64(1+k*k)
			c[i].Cos[k] = scale * (2*rng.Float64() - 1)
			c[i].Sin[k] = scale * (2*rng.Float64() - 1)
		}
	}
	return c
}

// push adds q to p. The change of each value and each derivative is at most
// the returned number.
func push(p, q Curve) (Curve, float64) {
	var sum Curve
	most := 0.0
	for i := range p {
		n := max(len(p[i].Cos), len(q[i].Cos))
		sum[i] = Trig{Cos: make([]float64, n), Sin: make([]float64, n)}
		copy(sum[i].Cos, p[i].Cos)
		copy(sum[i].Sin, p[i].Sin)
		total := 0.0
		for k := range q[i].Cos {
			sum[i].Cos[k] += q[i].Cos[k]
			sum[i].Sin[k] += q[i].Sin[k]
			w := math.Max(1, 2*math.Pi*float64(k))
			total += w * (math.Abs(q[i].Cos[k]) + math.Abs(q[i].Sin[k]))
		}
		most = math.Max(most, total)
	}
	return sum, most * 1.0001
}

func TestRandomPairs(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 2))
	const mu = 1e-3
	undecided, pushed := 0, 0
	histogram := map[int]int{}
	for trial := 0; trial < 200; trial++ {
		p := Pair{P: random(rng, 3, 1), Q: random(rng, 3, 1)}
		found, err := p.Count(width)
		if err != nil {
			undecided++
			continue
		}
		histogram[len(found)]++
		if len(found)%2 != 0 {
			t.Errorf("trial %d: odd count %d", trial, len(found))
		}
		// The same count for all pairs within mu, if the certificate holds.
		p.Mu = mu
		wide, err := p.Count(width)
		if err != nil {
			continue
		}
		if len(wide) != len(found) {
			t.Errorf("trial %d: %d crossings with mu, %d without", trial, len(wide), len(found))
		}
		small := random(rng, 5, mu/60)
		moved, most := push(p.P, small)
		if most > mu {
			t.Fatalf("push too large: %g", most)
		}
		if got := count(t, Pair{P: moved, Q: p.Q}); got != len(found) {
			t.Errorf("trial %d: count %d after a push, want %d", trial, got, len(found))
		}
		pushed++
	}
	t.Logf("undecided %d, pushed %d, counts %v", undecided, pushed, histogram)
	if undecided > 0 {
		t.Errorf("%d pairs undecided", undecided)
	}
}

func TestCosSinEncloses(t *testing.T) {
	// Compare with a sum of 60 terms at 300 bits.
	rng := rand.New(rand.NewPCG(4, 4))
	pi, _ := new(big.Float).SetPrec(300).SetString(
		"3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798")
	for i := 0; i < 500; i++ {
		x, k := rng.Float64(), rng.IntN(7)
		c, s := cosSin(k, Point(x))
		angle := new(big.Float).SetPrec(300).SetFloat64(x)
		angle.Mul(angle, big.NewFloat(float64(2*k)).SetPrec(300)).Mul(angle, pi)
		wantC, wantS := bigCosSin(angle)
		if !encloses(c, wantC) || !encloses(s, wantS) {
			t.Fatalf("k = %d, t = %v: %v %v miss %v %v", k, x, c, s, wantC, wantS)
		}
		if c.Hi-c.Lo > 1e-12 || s.Hi-s.Lo > 1e-12 {
			t.Fatalf("wide enclosure %v %v", c, s)
		}
	}
}

func encloses(a Interval, x *big.Float) bool {
	return big.NewFloat(a.Lo).Cmp(x) <= 0 && x.Cmp(big.NewFloat(a.Hi)) <= 0
}

func bigCosSin(a *big.Float) (c, s *big.Float) {
	c, s = big.NewFloat(1).SetPrec(300), new(big.Float).SetPrec(300)
	term := big.NewFloat(1).SetPrec(300)
	for j := 1; j <= 160; j++ {
		term.Mul(term, a).Quo(term, big.NewFloat(float64(j)).SetPrec(300))
		switch j % 4 {
		case 0:
			c.Add(c, term)
		case 1:
			s.Add(s, term)
		case 2:
			c.Sub(c, term)
		case 3:
			s.Sub(s, term)
		}
	}
	return c, s
}

func TestCubics(t *testing.T) {
	for _, c := range []float64{0.25, 1, 4} {
		share, wrong := ShareOfThree(1000, c, 7)
		if wrong != 0 {
			t.Errorf("c = %v: %d pairs disagree", c, wrong)
		}
		want := 2 / (5 * math.Sqrt(27)) * math.Sqrt(c)
		sigma := math.Sqrt(want * (1 - want) / 1000)
		t.Logf("c = %v: share %.3f, area %.4f, sigma %.4f", c, share, want, sigma)
		if math.Abs(share-want) > 4*sigma {
			t.Errorf("c = %v: share %v, area %v", c, share, want)
		}
	}
}

func TestNumbersOfTheText(t *testing.T) {
	tan := func(deg float64) float64 { return math.Tan(deg * math.Pi / 180) }
	t.Logf("tan 50 = %.4f, x = %.4f", tan(50), tan(50)-0.5)
	t.Logf("tan 45.1 = %.4f, x = %.4f", tan(45.1), tan(45.1)-0.5)
	y2 := (1 - 1/2.25) / (1/0.49 - 1/2.25)
	t.Logf("ellipse: x = %.4f, y = %.4f", math.Sqrt(1-y2), math.Sqrt(y2))
	// The largest mu of the form 2^-j that certifies four crossings.
	p := Pair{P: ellipse(0, 0, 1, 1), Q: ellipse(0, 0, 1.5, 0.7)}
	for j := 0; j < 20; j++ {
		p.Mu = math.Ldexp(1, -j)
		if found, err := p.Count(1e-4); err == nil {
			t.Logf("mu = 2^-%d: %d crossings", j, len(found))
			break
		}
	}
}
