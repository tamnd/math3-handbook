package shift

import (
	"math"
	"math/big"
	"testing"
)

var golden = Matrix{{1, 1}, {1, 0}}

var tests = []Matrix{
	golden,
	{{1, 1}, {1, 1}},
	{{0, 1}, {1, 0}},
	{{1, 1, 0}, {0, 0, 1}, {1, 1, 1}},
	{{0, 1, 1}, {1, 0, 1}, {1, 1, 0}},
	{{0, 1, 0}, {0, 0, 1}, {1, 1, 0}},
}

func TestGolden(t *testing.T) {
	fib := []int64{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144}
	lucas := []int64{2, 1, 3, 4, 7, 11, 18, 29, 47, 76}
	for n := 1; n < 10; n++ {
		if w := Words(golden, n); w != fib[n+1] {
			t.Errorf("Words(%d) = %d, want %d", n, w, fib[n+1])
		}
		if p := Periodic(golden, n); p != lucas[n] {
			t.Errorf("Periodic(%d) = %d, want %d", n, p, lucas[n])
		}
	}
	if p := Periodic(golden, 5); p != 11 {
		t.Errorf("trace A^5 = %d, want 11", p)
	}
}

func TestSearch(t *testing.T) {
	for _, a := range tests {
		for n := 1; n <= 10; n++ {
			w, p := Search(a, n)
			if w != Words(a, n) || p != Periodic(a, n) {
				t.Errorf("%v n=%d: search (%d, %d), powers (%d, %d)",
					a, n, w, p, Words(a, n), Periodic(a, n))
			}
		}
	}
}

func TestPrime(t *testing.T) {
	full := Matrix{{1, 1}, {1, 1}}
	want := []int64{0, 2, 2, 6, 12, 30, 54}
	for n := 1; n <= 6; n++ {
		if p := Prime(full, n); p != want[n] {
			t.Errorf("Prime(full, %d) = %d, want %d", n, p, want[n])
		}
	}
	for _, a := range tests {
		for n := 1; n <= 12; n++ {
			if p := Prime(a, n); p < 0 || p%int64(n) != 0 {
				t.Errorf("%v: Prime(%d) = %d is not a multiple of n", a, n, p)
			}
		}
	}
}

// expSeries returns the coefficients of exp(sum_m N_m t^m / m) up to t^n,
// from z' = z g' with g' = sum N_m t^(m-1).
func expSeries(a Matrix, n int) []*big.Rat {
	z := make([]*big.Rat, n+1)
	z[0] = big.NewRat(1, 1)
	for m := 1; m <= n; m++ {
		s := new(big.Rat)
		for j := 1; j <= m; j++ {
			term := new(big.Rat).Mul(big.NewRat(Periodic(a, j), 1), z[m-j])
			s.Add(s, term)
		}
		z[m] = s.Quo(s, big.NewRat(int64(m), 1))
	}
	return z
}

func TestZeta(t *testing.T) {
	z := Zeta(golden, 8)
	fib := []int64{1, 1, 2, 3, 5, 8, 13, 21, 34}
	for i, v := range z {
		if v != fib[i] {
			t.Errorf("zeta of the golden mean shift: coefficient %d is %d, want %d", i, v, fib[i])
		}
	}
	for _, a := range tests {
		z := Zeta(a, 12)
		e := expSeries(a, 12)
		for i := range z {
			if e[i].Cmp(big.NewRat(z[i], 1)) != 0 {
				t.Errorf("%v: coefficient %d: %d against %s", a, i, z[i], e[i].RatString())
			}
		}
	}
}

func TestItinerary(t *testing.T) {
	for _, mu := range []float64{4.5, 5, 6} {
		// The fixed points 0 and 1 - 1/mu have the itineraries 000... and 111...
		s, err := Itinerary(mu, 1-1/mu, 10)
		if err != nil {
			t.Fatal(err)
		}
		for _, v := range s {
			if v != 1 {
				t.Errorf("mu=%v: itinerary of 1 - 1/mu is %v", mu, s)
				break
			}
		}
		// Every word of length 12 is the itinerary of an interval.
		words := 1 << 12
		for k := 0; k < words; k++ {
			w := make([]int, 12)
			for i := range w {
				w[i] = (k >> (11 - i)) & 1
			}
			lo, hi := Point(mu, w)
			if !(lo <= hi) {
				t.Fatalf("mu=%v %v: empty interval", mu, w)
			}
			got, err := Itinerary(mu, (lo+hi)/2, 12)
			if err != nil {
				t.Fatalf("mu=%v %v: %v", mu, w, err)
			}
			for i := range w {
				if got[i] != w[i] {
					t.Fatalf("mu=%v: the interval of %v has the itinerary %v", mu, w, got)
				}
			}
		}
	}
}

func TestPeriodTwo(t *testing.T) {
	mu := 5.0
	s := make([]int, 60)
	for i := range s {
		s[i] = i % 2
	}
	lo, hi := Point(mu, s)
	if hi-lo > 1e-12 {
		t.Fatalf("interval too long: %g", hi-lo)
	}
	x := (lo + hi) / 2
	f := func(x float64) float64 { return mu * x * (1 - x) }
	if math.Abs(f(f(x))-x) > 1e-9 || math.Abs(f(x)-x) < 0.1 {
		t.Errorf("x = %v is not a point of prime period 2: f(x) = %v, f^2(x) = %v", x, f(x), f(f(x)))
	}
	// The exact 2-cycle of mu x (1 - x) solves mu^2 x^2 - mu(mu+1) x + mu + 1 = 0.
	want := ((mu + 1) - math.Sqrt((mu+1)*(mu-3))) / (2 * mu)
	if math.Abs(x-want) > 1e-9 {
		t.Errorf("x = %v, want %v", x, want)
	}
}

func TestEscape(t *testing.T) {
	if _, err := Itinerary(5, 0.5, 3); err != ErrEscape {
		t.Errorf("the orbit of 1/2 under 5x(1-x) should escape, got %v", err)
	}
}
