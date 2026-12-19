package jacobian

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestInImage(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 12))
	for range 1000 {
		x := X0 + (X1-X0)*r.Float64()
		y := Y0 + (Y1-Y0)*r.Float64()
		u, v := Phi(x, y)
		if !InImage(u, v) {
			t.Fatalf("phi(%v, %v) = (%v, %v) is not found in the image", x, y, u, v)
		}
	}
	if InImage(Phi(0.4, 0.5)) || InImage(Phi(1, 1.2)) {
		t.Fatal("a point outside the image was found in it")
	}
}

func TestAreaAndQuadrature(t *testing.T) {
	const exact = 17.0 / 3
	if q := Quadrature(400); math.Abs(q-exact) > 1e-4 {
		t.Fatalf("quadrature %v, want %v", q, exact)
	}
	if a := ImageArea(2000); math.Abs(a-exact) > 0.01 {
		t.Fatalf("image area %v, want %v", a, exact)
	}
}

func TestBallVolume(t *testing.T) {
	for n := range 21 {
		want := math.Pow(math.Pi, float64(n)/2) / math.Gamma(float64(n)/2+1)
		if got := BallVolume(n); math.Abs(got-want) > 1e-12*want {
			t.Fatalf("omega_%d = %v, want %v", n, got, want)
		}
	}
	for n := 2; n <= 6; n++ {
		if got, want := BallVolumeMC(n, 200000, 1), BallVolume(n); math.Abs(got-want) > 0.05*want {
			t.Fatalf("sampling gives omega_%d = %v, want %v", n, got, want)
		}
	}
}

