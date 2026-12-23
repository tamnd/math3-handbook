package sard

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

func TestSlope(t *testing.T) {
	for n := range 30 {
		want := new(big.Rat).Mul(scale(int64((n+1)*(n+2)), power(3, n+1)), new(big.Rat).Inv(power(2, n)))
		if Slope(n).Cmp(want) != 0 {
			t.Errorf("slope %d is %v, want %v", n, Slope(n), want)
		}
		if Slope(n).Cmp(big.NewRat(160, 81)) > 0 {
			t.Errorf("slope %d is larger than 160/81", n)
		}
		f, _ := Slope(n).Float64()
		t.Logf("s_%d = %v = %.4f", n, Slope(n), f)
	}
	if Slope(3).Cmp(Slope(4)) != 0 || Slope(3).Cmp(big.NewRat(160, 81)) != 0 {
		t.Error("the largest slope is not 160/81 at the steps 3 and 4")
	}
}

// g maps the end points of step n of C to those of K, exactly and in floating point.
func TestEnds(t *testing.T) {
	const n = 10
	inC, inK := Ends(n)
	if len(inC) != 1<<(n+1) || !slices.IsSortedFunc(inC, (*big.Rat).Cmp) || !slices.IsSortedFunc(inK, (*big.Rat).Cmp) {
		t.Fatal("the end points are not in order")
	}
	for i, x := range inC {
		y, ok := Exact(x, n)
		if !ok || y.Cmp(inK[i]) != 0 {
			t.Fatalf("g(%v) = %v, want %v", x, y, inK[i])
		}
	}
	if _, ok := Exact(big.NewRat(1, 2), n); ok {
		t.Error("1/2 is not an end point")
	}
}

// The derivative over a gap of step n is at most twice the slope, and it agrees with difference quotients.
func TestDerivative(t *testing.T) {
	largest := 0.0
	for i := range 100001 {
		_, d := Climb(float64(i)/100000, 30)
		largest = max(largest, d)
	}
	t.Logf("largest derivative %v, bound %v", largest, 320.0/81)
	if largest > 320.0/81+1e-9 || largest < 3.9 {
		t.Errorf("largest derivative %v", largest)
	}
	for i := 1; i < 1000; i++ {
		if _, dh := step(float64(i) / 1000); dh > 2+1e-12 {
			t.Errorf("h' = %v > 2", dh)
		}
	}
	inC, _ := Ends(6)
	for i := 1; i+1 < len(inC); i += 2 {
		a, _ := inC[i].Float64()
		b, _ := inC[i+1].Float64()
		step := 5
		for n := range 6 { // the gap number (i-1)/2 belongs to the step given by the power of 2 in (i+1)/2
			if ((i+1)/2)%(1<<n) == 0 {
				step = 5 - n
			}
		}
		slope, _ := Slope(step).Float64()
		if _, d := Climb((a+b)/2, 30); math.Abs(d-2*slope) > 1e-9 {
			t.Errorf("gap %d of step %d: derivative %v in the middle, slope %v", i, step, d, slope)
		}
		for j := 1; j < 100; j++ {
			x, e := a+float64(j)/100*(b-a), 1e-4*(b-a)
			g1, _ := Climb(x+e, 30)
			g0, _ := Climb(x-e, 30)
			if _, d := Climb(x, 30); math.Abs((g1-g0)/(2*e)-d) > 1e-4 {
				t.Errorf("x = %v: quotient %v, derivative %v", x, (g1-g0)/(2*e), d)
			}
		}
	}
}

func TestHeight(t *testing.T) {
	points := CriticalPoints(Height, 7)
	var got []float64
	for _, p := range points {
		got = append(got, math.Round(p.Value*1e9)/1e9)
	}
	if !slices.Equal(got, []float64{-3, -1, 1, 3}) || EulerSum(points) != 0 {
		t.Errorf("critical values %v", got)
	}
}

// Each critical value lies in the set of Blind, whose length goes to 0 like 1/s^2.
func TestBlind(t *testing.T) {
	last := math.Inf(1)
	for _, s := range []int{25, 50, 100, 200, 400, 800, 1600} {
		n, length := Blind(Height, s)
		t.Logf("s = %d: %d grid points, length %.5f", s, n, length)
		if length >= last {
			t.Errorf("s = %d: length %v does not decrease", s, length)
		}
		last = length
	}
	if last > 0.01 {
		t.Errorf("last length %v", last)
	}
}

func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(9, 1))
	count := map[int]int{}
	sum, smallest, bad := 0, math.Inf(1), 0
	for range 100 {
		f := Random(3, r)
		points := CriticalPoints(f, 24)
		if EulerSum(points) != 0 {
			points = CriticalPoints(f, 96)
			bad++
		}
		if EulerSum(points) != 0 || len(points)%2 != 0 {
			t.Errorf("%d points, Euler sum %d", len(points), EulerSum(points))
		}
		count[len(points)]++
		sum += len(points)
		for i := 1; i < len(points); i++ {
			smallest = min(smallest, points[i].Value-points[i-1].Value)
		}
	}
	t.Logf("numbers of critical points %v, mean %v, smallest gap %.3g, finer grid needed %d times", count, float64(sum)/100, smallest, bad)
	if smallest <= 0 {
		t.Error("two critical points with one value")
	}
}
