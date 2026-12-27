package coding2

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestExactSums(t *testing.T) {
	for _, c := range []struct {
		n    int
		rate float64
	}{{128, 0.214}, {200, 0.275}, {500, 0.362}, {1000, 0.404}, {2000, 0.433}, {4000, 0.453}, {10000, 0.471}} {
		near(t, "proved rate", DTRate(c.n, 0.11, 0.001), c.rate, 5.1e-4)
	}
	near(t, "10,000 uses", DTBound(10000, 5000, 0.1), 0.000656, 5e-7)
	near(t, "5300 uses", DTBound(5300, 2650, 0.1), 0.00966, 5e-6)
	near(t, "1000 uses", DTBound(1000, 500, 0.1), 0.156, 5e-4)
	near(t, "capacity", 1-H(0.11), 0.500, 5e-4)
	near(t, "dispersion", Dispersion(0.11), 0.891, 5e-4)
	near(t, "normal", QInverse(0.001), 3.090, 5e-4)
	if DTErasure(1024, 461, 0.5) > 0.001 || DTErasure(1024, 462, 0.5) <= 0.001 {
		t.Error("the bound for the erasure channel does not stop at 461 bits")
	}
}

func TestExponent(t *testing.T) {
	near(t, "E_r(0)", Exponent(0, 0.1), 0.322, 5e-4)
	near(t, "E_r(0.25)", Exponent(0.25, 0.1), 0.08196, 5e-6)
	near(t, "n = 1000, rate 0.4", math.Exp2(-1000*Exponent(0.4, 0.1)), 2.8e-5, 5e-7)
	near(t, "n = 1000, rate 0.5", math.Exp2(-1000*Exponent(0.5, 0.1)), 0.58, 5e-3)
	near(t, "at capacity", Exponent(1-H(0.1), 0.1), 0, 1e-9)
	// The exponent of Gallager is d(q || p) with h(q) = 1 - R above the
	// critical rate.
	q := 0.2
	d := q*math.Log2(q/0.1) + (1-q)*math.Log2((1-q)/0.9)
	near(t, "as a divergence", Exponent(1-H(q), 0.1), d, 1e-9)
}

// The mean over 4000 random tables agrees with the exact mean. The seed is
// (9, 7), and the standard error of the mean is below 0.001.
func TestRandomCode(t *testing.T) {
	want := NearestWord(7, 16, 0.05)
	near(t, "16 random words", want, 0.1812, 5e-5)
	near(t, "Hamming", 1-Flips(7, 0, 1, 0.05), 0.0444, 5e-5)
	r := rand.New(rand.NewPCG(9, 7))
	sum := 0.0
	for range 4000 {
		sum += CodeError(7, RandomTable(7, 16, r), 0.05)
	}
	near(t, "mean over tables", sum/4000, want, 0.004)
}

func TestPolarNumbers(t *testing.T) {
	want := []float64{0.9961, 0.8789, 0.8086, 0.3164, 0.6836, 0.1914, 0.1211, 0.0039}
	for i, z := range Erasures(3, 0.5) {
		near(t, "Z_3", z, want[i], 5e-5)
	}
	if got := Best(Erasures(3, 0.5), 4); !slices.Equal(got, []int{7, 6, 5, 3}) {
		t.Errorf("best places %v", got)
	}
	rates := map[int]float64{10: 0.302, 12: 0.352, 14: 0.390, 16: 0.420, 18: 0.442, 20: 0.458}
	for n, rate := range rates {
		z := Erasures(n, 0.5)
		slices.Sort(z)
		sum, k := 0.0, 0
		for sum+z[k] <= 0.001 {
			sum += z[k]
			k++
		}
		near(t, "rate", float64(k)/float64(len(z)), rate, 5.1e-4)
		if n == 10 && k != 309 {
			t.Errorf("%d good places, want 309", k)
		}
	}
}

// Three routes to one answer: the numbers Z, the decoder and the patterns of
// 64 blocks agree on which blocks are lost.
func TestPolarCode(t *testing.T) {
	const n, size = 10, 1 << 10
	set := Best(Erasures(n, 0.5), 400)
	r := rand.New(rand.NewPCG(9, 11))
	lost := 0
	for range 640 {
		u := make([]uint8, size)
		for _, i := range set {
			u[i] = uint8(r.Uint32() >> 31)
		}
		x, additions := Transform(u)
		if additions != 5120 {
			t.Fatalf("%d additions, want 5120", additions)
		}
		e := make([]uint64, size)
		for i := range x {
			if r.Uint32()>>31 == 1 {
				x[i], e[i] = Lost, 1
			}
		}
		lostPlaces(e, make([]uint64, size))
		bad := uint64(0)
		for _, i := range set {
			bad |= e[i]
		}
		got, steps, ok := Decode(x, set)
		if ok != (bad == 0) || steps > 15360 {
			t.Fatalf("decoder: ok = %v, lost = %d, steps = %d", ok, bad, steps)
		}
		if ok && !slices.Equal(got, u) {
			t.Fatal("the decoder made a wrong word")
		}
		if !ok {
			lost++
		}
	}
	near(t, "share of lost blocks", float64(lost)/640, 0.31, 0.06)
}

func TestLostBlocks(t *testing.T) {
	z := Erasures(10, 0.5)
	for _, c := range []struct {
		k            int
		sum, largest float64
		lost         int
	}{{300, 0.000428, 0.0000359, 455}, {350, 0.0227, 0.00161, 22899}, {400, 0.421, 0.0195, 324136}} {
		set := Best(z, c.k)
		sum := 0.0
		for _, i := range set {
			sum += z[i]
		}
		near(t, "sum", sum/c.sum, 1, 2e-3)
		near(t, "largest", z[set[c.k-1]]/c.largest, 1, 4e-3)
		lost := LostBlocks(10, set, 1<<14, rand.New(rand.NewPCG(9, 11)))
		if lost != c.lost {
			t.Errorf("K = %d: %d of 2^20 blocks are lost, want %d", c.k, lost, c.lost)
		}
	}
}
