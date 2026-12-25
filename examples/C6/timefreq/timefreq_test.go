package timefreq

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

// block is the block signal of the volume.
var block = []float64{3, 5, 4, 8, 13, 11, 7, 5}

func toComplex(x []float64) []complex128 {
	z := make([]complex128, len(x))
	for i, v := range x {
		z[i] = complex(v, 0)
	}
	return z
}

func near(t *testing.T, what string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps {
		t.Errorf("%s: %v, want %v", what, got, want)
	}
}

// The table of ex:tfrq-block-frames.
func TestBlockFrames(t *testing.T) {
	want := [][]complex128{
		{10.5, -4 + 1.5i, -2.5, -4 - 1.5i},
		{22.5, -13 + 1.5i, 3.5, -13 - 1.5i},
		{15, -7 - 3i, -1, -7 + 3i},
		{8, -3, -2, -3},
	}
	Y := Analyze(toComplex(block), Hann(4), 2)
	for m := range want {
		for k := range want[m] {
			near(t, "table", cmplx.Abs(Y[m][k]-want[m][k]), 0, 1e-12)
		}
	}
	one := []float64{1, 1, 1, 1}
	for n, v := range Synthesize(Y, Hann(4), one, 2) {
		near(t, "record", cmplx.Abs(v-complex(block[n], 0)), 0, 1e-12)
	}
}

func TestOverlap(t *testing.T) {
	w := Hann(48)
	one := make([]float64, 48)
	for i := range one {
		one[i] = 1
	}
	for _, c := range []struct {
		H         int
		sum, sums float64
	}{{12, 2, 1.5}, {16, 1.5, 1.125}} {
		s, q := Overlap(w, one, c.H, 96), Overlap(w, w, c.H, 96)
		for n := range s {
			near(t, "sum", s[n], c.sum, 1e-12)
			near(t, "sum of squares", q[n], c.sums, 1e-12)
		}
	}
}

func TestRandomRecord(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	x := make([]complex128, 256)
	for i := range x {
		x[i] = complex(r.NormFloat64(), r.NormFloat64())
	}
	w := Hann(32)
	for n, v := range Synthesize(Analyze(x, w, 8), w, w, 8) {
		near(t, "record", cmplx.Abs(v-x[n]), 0, 1e-12)
	}
}

// start is the first record of a run: s <- 1664525 s + 1013904223 mod 2^32.
func start(seed uint32, L int) []complex128 {
	x := make([]complex128, L)
	s := seed
	for i := range x {
		s = 1664525*s + 1013904223
		x[i] = complex(float64(s)/(1<<31)-1, 0)
	}
	return x
}

// The ten runs of exr:tfrq-compute and the four of fig:tfrq-griffin-lim.
func TestGriffinLim(t *testing.T) {
	x := make([]complex128, 64)
	for n := range x {
		x[n] = complex(math.Cos(math.Pi*float64(n*n)/64), 0)
	}
	w := Hann(16)
	var A [][]float64
	norm := 0.0
	for _, row := range Analyze(x, w, 4) {
		a := make([]float64, len(row))
		for k, y := range row {
			a[k] = cmplx.Abs(y)
			norm += a[k] * a[k]
		}
		A = append(A, a)
	}
	norm = math.Sqrt(norm)
	want := []float64{0.0062, 0.1357, 0.1831, 0.0014, 0.1600, 0.2531, 0.1978, 0.2511, 0.2336, 0.0017}
	for i, v := range want {
		y, d := GriffinLim(A, w, 4, 200, start(uint32(i+1), 64))
		for j := 1; j < len(d); j++ {
			if d[j] > d[j-1]*(1+1e-12) {
				t.Errorf("seed %d: the error rises at step %d", i+1, j)
			}
		}
		near(t, "relative error", d[200]/norm, v, 6e-5)
		plus, minus := 0.0, 0.0
		for n := range x {
			plus = math.Max(plus, cmplx.Abs(y[n]-x[n]))
			minus = math.Max(minus, cmplx.Abs(y[n]+x[n]))
		}
		if found := math.Min(plus, minus) < 0.1; found != (v < 0.01) {
			t.Errorf("seed %d: distance %v to x or -x", i+1, math.Min(plus, minus))
		}
	}
}

func TestFrameSolve(t *testing.T) {
	phi := [][]float64{{1, 0}, {0, 1}, {1, 1}}
	want := [][]float64{{2.5, 2}, {1.5, 0.75}, {2.125, 1.25}, {1.875, 0.9375}}
	last := math.Hypot(2, 1)
	for K, v := range want {
		u, _ := FrameSolve(phi, 1, 3, []float64{5, 4}, K+1)
		near(t, "u", u[0], v[0], 1e-14)
		near(t, "u", u[1], v[1], 1e-14)
		e := math.Hypot(u[0]-2, u[1]-1)
		near(t, "factor", e/last, 0.5, 1e-12)
		last = e
	}
	_, c := FrameSolve(phi, 1, 3, []float64{2, 1}, 60)
	for i, v := range []float64{1, 0, 1} {
		near(t, "dual coefficient", c[i], v, 1e-14)
	}
}

func TestMDCT(t *testing.T) {
	want := [][]float64{
		{-7.071930, -3.129627, 0.616753, 0.888955},
		{-20.038046, -0.519464, 3.074330, -0.295060},
		{-0.890024, 1.527771, -0.155549, -1.593895},
	}
	w := Sine(4)
	y := MDCT(block, w)
	for m := range want {
		for k := range want[m] {
			near(t, "coefficient", y[m][k], want[m][k], 1e-6)
		}
	}
	for n, v := range IMDCT(y, w) {
		near(t, "record", v, block[n], 1e-13)
	}
	near(t, "largest", y[1][0]*y[1][0]/478, 0.840, 5e-4)
	near(t, "two largest", (y[1][0]*y[1][0]+y[0][0]*y[0][0])/478, 0.945, 5e-4)
	box := make([]float64, 8)
	for i := range box {
		box[i] = math.Sqrt(0.5)
	}
	var one, two float64
	for _, row := range MDCT(block, box) {
		for _, v := range row {
			if e := v * v / 478; e > one {
				one, two = e, one
			} else if e > two {
				two = e
			}
		}
	}
	near(t, "box, two largest", one+two, 0.817, 5e-4)

	r := rand.New(rand.NewSource(2))
	x := make([]float64, 32*20)
	e := 0.0
	for i := range x {
		x[i] = r.NormFloat64()
		e += x[i] * x[i]
	}
	w = Sine(32)
	y = MDCT(x, w)
	s := 0.0
	for _, row := range y {
		s += dot(row, row)
	}
	near(t, "energy", s/e, 1, 1e-12)
	for n, v := range IMDCT(y, w) {
		near(t, "record", v, x[n], 1e-12)
	}
}
