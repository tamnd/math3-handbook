package wavelet

import (
	"math"
	"math/rand"
	"testing"
)

// block is the block signal of the volume.
var block = []float64{3, 5, 4, 8, 13, 11, 7, 5}

func near(t *testing.T, what string, got, want []float64, eps float64) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s: length %d, want %d", what, len(got), len(want))
	}
	for i := range got {
		if math.Abs(got[i]-want[i]) > eps {
			t.Errorf("%s: %v, want %v", what, got, want)
			return
		}
	}
}

func energy(x []float64) float64 {
	var s float64
	for _, v := range x {
		s += v * v
	}
	return s
}

// The example ex:wvlt-haar.
func TestHaarBlock(t *testing.T) {
	a, d := Transform(block, Haar(), 3)
	r2, r8 := math.Sqrt2, math.Sqrt(8)
	near(t, "mean", a, []float64{7 * r8}, 1e-12)
	near(t, "coarse", d[2], []float64{-2 * r8}, 1e-12)
	near(t, "middle", d[1], []float64{-2, 6}, 1e-12)
	near(t, "fine", d[0], []float64{-r2, -2 * r2, r2, r2}, 1e-12)
	if e := energy(block); e != 478 {
		t.Errorf("energy %v", e)
	}
}

// The record of the opening: 341 zeros, then ones.
func TestOneJump(t *testing.T) {
	x := make([]float64, 1024)
	for n := 341; n < len(x); n++ {
		x[n] = 1
	}
	_, d := Transform(x, Haar(), 10)
	count := 0
	for _, e := range d {
		for _, v := range e {
			if math.Abs(v) > 1e-12 {
				count++
			}
		}
	}
	if count != 10 {
		t.Errorf("%d nonzero differences, want 10", count)
	}
}

// The example ex:wvlt-four-taps.
func TestFourTaps(t *testing.T) {
	h := Daubechies(2)
	near(t, "h", h, []float64{0.482963, 0.836516, 0.224144, -0.129410}, 1e-6)
	a, d := Step(block, h)
	near(t, "a", a, []float64{5.4928, 10.1143, 16.4022, 7.5887}, 1e-4)
	near(t, "d", d, []float64{-1.9319, -2.0266, 3.2513, -0.7071}, 1e-4)
	near(t, "energies", []float64{energy(a), energy(d)}, []float64{459.09, 18.91}, 0.005)
	near(t, "back", Back(a, d, h), block, 1e-12)
	ramp := []float64{0, 1, 2, 3, 4, 5, 6, 7}
	_, d = Step(ramp, h)
	near(t, "ramp", d, []float64{-2 * math.Sqrt2, 0, 0, 0}, 1e-12)
}

// The transform keeps the energy, and the inverse gives the record back.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	filters := [][]float64{Haar(), Daubechies(2), Daubechies(3), Daubechies(4)}
	for i := range 10000 {
		x := make([]float64, 32)
		for n := range x {
			x[n] = r.NormFloat64()
		}
		h := filters[i%len(filters)]
		a, d := Transform(x, h, 4)
		e := energy(a)
		for _, v := range d {
			e += energy(v)
		}
		if math.Abs(e-energy(x)) > 1e-12*energy(x) {
			t.Fatalf("energy %v, want %v", e, energy(x))
		}
		near(t, "inverse", Inverse(a, d, h), x, 1e-12)
	}
}

// The filters eq:wvlt-longer and exr:wvlt-compute.
func TestDaubechies(t *testing.T) {
	near(t, "p=3", Daubechies(3), []float64{0.332671, 0.806892, 0.459878, -0.135011, -0.085441, 0.035226}, 1e-6)
	near(t, "p=4", Daubechies(4), []float64{0.230378, 0.714847, 0.630881, -0.027984, -0.187035, 0.030841, 0.032883, -0.010597}, 1e-6)
	// The table of the solution of exr:wvlt-compute. Rounding may differ from machine to machine.
	printed := map[int][2]float64{2: {2e-16, 6e-17}, 4: {4e-16, 9e-16}, 6: {1e-15, 7e-14}, 8: {4e-15, 1e-11}, 10: {9e-15, 3e-9}}
	for p := 2; p <= 10; p++ {
		h := Daubechies(p)
		r, m := Residual(h), Moment(h, p)
		t.Logf("p = %2d: equations %.1e, moments %.1e", p, r, m)
		if want, ok := printed[p]; ok && (r > 3*want[0] || m > 3*want[1]) {
			t.Errorf("p = %d: errors %.1e and %.1e, the table has %v", p, r, m, want)
		}
		if r > 1e-10 {
			t.Errorf("p = %d: residual %v", p, r)
		}
		if m > 1e-10*math.Pow(float64(2*p-2), float64(p-1)) {
			t.Errorf("p = %d: moment %v", p, m)
		}
	}
}

// The largest term of the last row of that table, and the second moment of psi in ex:wvlt-two-rates.
func TestMoments(t *testing.T) {
	big := 0.0
	for n, c := range Daubechies(10) {
		big = max(big, math.Abs(c)*math.Pow(math.Abs(float64(1-n)), 9))
	}
	if big < 5.5e7 || big > 6.5e7 {
		t.Errorf("largest term %.3g, want about 6e7", big)
	}
	sum := 0.0
	for n, c := range Daubechies(2) {
		sum -= sign(n) * c * float64((1-n)*(1-n))
	}
	near(t, "second moment", []float64{sum * math.Sqrt2 / 8}, []float64{-math.Sqrt(3) / 8}, 1e-12)
}

// The example ex:wvlt-cascade-four.
func TestCascade(t *testing.T) {
	h := Daubechies(2)
	r3 := math.Sqrt(3)
	start := []float64{0, (1 + r3) / 2, (1 - r3) / 2, 0}
	near(t, "halves", Cascade(h, start, 1), []float64{0, 0.9330, 1.3660, 0, -0.3660, 0.0670, 0}[:7], 1e-4)
	for _, c := range []struct {
		n   int
		err float64
	}{{6, 0.193}, {12, 0.0205}} {
		exact, box := Cascade(h, start, c.n), Cascade(h, []float64{1}, c.n)
		var worst, sum float64
		for k, v := range box {
			worst = max(worst, math.Abs(v-exact[k]))
			sum += v
		}
		near(t, "error", []float64{worst}, []float64{c.err}, 0.01*c.err)
		near(t, "integral", []float64{sum / float64(int(1)<<c.n)}, []float64{1}, 1e-12)
	}
	near(t, "stretched", Cascade([]float64{1 / math.Sqrt2, 0, 0, 1 / math.Sqrt2}, []float64{1}, 1), []float64{1, 0, 0, 1}, 1e-12)
}

func equal(a, b []int) bool {
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return len(a) == len(b)
}

// The example ex:wvlt-lifting, and 10^4 random records of integers.
func TestLifting(t *testing.T) {
	s, d := Lift([]int{3, 5, 4, 8, 13, 11, 7, 5})
	if !equal(s, []int{4, 5, 13, 7}) || !equal(d, []int{2, 0, 1, -2}) {
		t.Errorf("s = %v, d = %v", s, d)
	}
	if x := Unlift([]int{4, 5}, []int{2, 0}); !equal(x, []int{3, 5, 4, 4}) {
		t.Errorf("x = %v", x)
	}
	r := rand.New(rand.NewSource(2))
	for range 10000 {
		x := make([]int, 2+2*r.Intn(20))
		for n := range x {
			x[n] = r.Intn(2001) - 1000
		}
		if y := Unlift(Lift(x)); !equal(x, y) {
			t.Fatalf("x = %v, y = %v", x, y)
		}
	}
}
