package hartogs

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi2 = math.Pi * math.Pi

func example(z, w complex128) complex128 { return cmplx.Exp(z*w) / (2 - z - w) }

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.9g, want %.9g", name, got, want)
	}
}

// The table of Section 2.2 for the circle of radius 0.6, and the exercise
// with the radius 0.7.
func TestExtend(t *testing.T) {
	want := math.Exp(0.24) / 0.9
	near(t, "value", want, 1.412499, 1e-6)
	for _, c := range []struct {
		c   float64
		n   int
		err float64
	}{
		{0.6, 8, 0.016919}, {0.6, 16, 6.583e-5}, {0.6, 32, 1.00452e-9},
		{0.7, 8, 0.041044}, {0.7, 16, 5.2354e-4}, {0.7, 32, 9.37624e-8},
	} {
		e := cmplx.Abs(Extend(example, c.c, c.n, 0.8, 0.3) - complex(want, 0))
		near(t, "error", e, c.err, 1e-3*c.err)
	}
	for _, c := range []struct {
		n   int
		val float64
	}{{8, 1.429418}, {16, 1.412565}, {32, 1.412499}} {
		near(t, "sum", real(Extend(example, 0.6, c.n, 0.8, 0.3)), c.val, 5e-7)
	}
}

// The integral for 1/w on a ring is 0, so it does not extend the function.
func TestPole(t *testing.T) {
	f := func(z, w complex128) complex128 { return 1 / w }
	near(t, "1/w", cmplx.Abs(Extend(f, 0.75, 64, 0.5, 0.3)), 0, 1e-12)
}

func TestVolumes(t *testing.T) {
	for _, c := range []struct {
		name        string
		union       []Bidisc
		corners     int
		volume, hul float64
	}{
		{"two bidiscs", []Bidisc{{1, 2}, {2, 1}}, 2, 7 * pi2, (4 + 4*math.Log(4)) * pi2},
		{"three bidiscs", []Bidisc{{1, 8}, {4, 4}, {8, 1}}, 3, 352 * pi2, 640 * pi2},
		{"small middle", []Bidisc{{1, 8}, {2, 2}, {8, 1}}, 2, 136 * pi2, 64 * (1 + 6*math.Log(2)) * pi2},
	} {
		if got := len(Hull(c.union)); got != c.corners {
			t.Errorf("%s: %d corners, want %d", c.name, got, c.corners)
		}
		near(t, c.name, Volume(c.union), c.volume, 1e-9*c.volume)
		near(t, c.name+", hull", HullVolume(c.union), c.hul, 1e-9*c.hul)
	}
	near(t, "7 pi^2", Volume([]Bidisc{{1, 2}, {2, 1}}), 69.09, 0.005)
	near(t, "hull", HullVolume([]Bidisc{{1, 2}, {2, 1}}), 94.21, 0.005)
}

// The transform of the unit disc is the conjugate of z inside and 1/z outside.
func TestDisc(t *testing.T) {
	for _, z := range []complex128{0, 0.5, 0.3 - 0.6i, -0.9i} {
		near(t, "inside", cmplx.Abs(Disc(z, 4000)-cmplx.Conj(z)), 0, 1e-9)
	}
	for _, z := range []complex128{1.5, 2i, -3 + 1i} {
		near(t, "outside", cmplx.Abs(Disc(z, 400000)-1/z), 0, 1e-6)
	}
}

// The two identities of Section 2.9 for the form with the coefficients
// -conj(w)/N^2 and conj(z)/N^2.
func TestForm(t *testing.T) {
	norm := func(z, w complex128) complex128 { return z*cmplx.Conj(z) + w*cmplx.Conj(w) }
	first := func(z, w complex128) complex128 { return cmplx.Conj(w) / norm(z, w) }
	second := func(z, w complex128) complex128 { return -cmplx.Conj(z) / norm(z, w) }
	for _, p := range [][2]complex128{{1, 0.5i}, {0.3 - 0.4i, -1 + 0.2i}, {-0.7, 0.6 + 0.1i}} {
		z, w := p[0], p[1]
		n := norm(z, w)
		f1, f2 := -cmplx.Conj(w)/(n*n), cmplx.Conj(z)/(n*n)
		a, b := Dbar(first, z, w, 1e-4)
		near(t, "z f", cmplx.Abs(a-z*f1)+cmplx.Abs(b-z*f2), 0, 1e-6)
		a, b = Dbar(second, z, w, 1e-4)
		near(t, "w f", cmplx.Abs(a-w*f1)+cmplx.Abs(b-w*f2), 0, 1e-6)
	}
}
