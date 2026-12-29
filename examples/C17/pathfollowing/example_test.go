package pathfollowing

import (
	"fmt"
	"math"
	"math/big"
)

// The volume program of pfol-opening: maximize 3 x_1 + 2 x_2 subject to x_1 + x_2 <= 4, x_1 + 3 x_2 <= 6,
// x_1 <= 3, x >= 0, written as min <c, x> subject to A x <= b with c = (-3, -2).
var (
	volA = Mat{{1, 1}, {1, 3}, {1, 0}, {-1, 0}, {0, -1}}
	volB = Vec{4, 6, 3, 0, 0}
	volC = Vec{-3, -2}
	vol  = Polytope{A: volA, B: volB}
)

func must[T any](v T, err error) T {
	if err != nil {
		panic(err)
	}
	return v
}

// The table of pfol-opening: points of the central path of the volume program and their gaps.
func Example_volume() {
	x0 := must(Centre(vol, volC, 0, Vec{1, 1}, 1e-10))
	fmt.Printf("analytic centre (%.4f, %.4f)\n", x0[0], x0[1])
	x := x0
	for _, t := range []float64{0.1, 0.3, 1, 3, 10, 30, 100, 1000} {
		x = must(Centre(vol, volC, t, x, 1e-10))
		v := 3*x[0] + 2*x[1]
		fmt.Printf("t=%-6g x=(%.4f, %.4f) value=%.4f gap=%.4f 5/t=%.4f\n", t, x[0], x[1], v, 11-v, 5/t)
	}
	// Output:
	// analytic centre (0.8333, 0.7143)
	// t=0.1    x=(0.9948, 0.7503) value=4.4850 gap=6.5150 5/t=50.0000
	// t=0.3    x=(1.3967, 0.7822) value=5.7545 gap=5.2455 5/t=16.6667
	// t=1      x=(2.3598, 0.7567) value=8.5928 gap=2.4072 5/t=5.0000
	// t=3      x=(2.8038, 0.8381) value=10.0877 gap=0.9123 5/t=1.6667
	// t=10     x=(2.9433, 0.9392) value=10.7084 gap=0.2916 5/t=0.5000
	// t=30     x=(2.9813, 0.9786) value=10.9009 gap=0.0991 5/t=0.1667
	// t=100    x=(2.9944, 0.9934) value=10.9701 gap=0.0299 5/t=0.0500
	// t=1000   x=(2.9994, 0.9993) value=10.9970 gap=0.0030 5/t=0.0050
}

// Three short steps from x(1), and the limit of the dual path.
func Example_shortSteps() {
	x := must(Centre(vol, volC, 1, Vec{1, 1}, 1e-10))
	for _, s := range must(ShortSteps(vol, volC, 1, x, 3)) {
		fmt.Printf("t=%.4f before=%.4f after=%.6f\n", s.T, s.Before, s.After)
	}
	t := 1e7
	x = must(Centre(vol, volC, 1, Vec{1, 1}, 1e-10))
	for tt := 1.0; tt < t; tt *= 4 {
		x = must(Centre(vol, volC, tt, x, 1e-10))
	}
	x = must(Centre(vol, volC, t, x, 1e-10))
	s := vol.Slack(x)
	fmt.Printf("dual point at t=1e7: (%.4f, %.4f, %.4f, %.1e, %.1e)\n", 1/(t*s[0]), 1/(t*s[1]), 1/(t*s[2]),
		1/(t*s[3]), 1/(t*s[4]))
	fmt.Printf("(11 - sqrt 37)/6 = %.4f\n", (11-math.Sqrt(37))/6)
	// Output:
	// t=1.0592 before=0.0843 after=0.004290
	// t=1.1218 before=0.0806 after=0.003943
	// t=1.1882 before=0.0816 after=0.004075
	// dual point at t=1e7: (0.8195, 0.3935, 1.7870, 3.3e-08, 1.0e-07)
	// (11 - sqrt 37)/6 = 0.8195
}

// The path of min x_1 + x_2 on the unit disk.
func Example_disk() {
	for _, t := range []float64{1, 10, 100} {
		x := must(Centre(Disk{}, Vec{1, 1}, t, Vec{0, 0}, 1e-10))
		a := (math.Sqrt(1+2*t*t) - 1) / (2 * t)
		fmt.Printf("t=%g x=(%.6f, %.6f) formula %.6f gap %.6f\n", t, x[0], x[1], -a, math.Sqrt(2)-2*a)
	}
	// Output:
	// t=1 x=(-0.366025, -0.366025) formula -0.366025 gap 0.682163
	// t=10 x=(-0.658872, -0.658872) formula -0.658872 gap 0.096469
	// t=100 x=(-0.702124, -0.702124) formula -0.702124 gap 0.009965
}

// The scaling point of two 2 x 2 matrices, and the semidefinite program max 2 x_12 with unit diagonal.
func Example_scaling() {
	w := ScalingPoint(Mat{{6, 4}, {4, 3}}, Mat{{1, 0}, {0, 2}})
	fmt.Printf("W = [[%.6f, %.6f], [%.6f, %.6f]]\n", w[0][0], w[0][1], w[1][0], w[1][1])
	e := Elliptope{C: Mat{{0, -1}, {-1, 0}}}
	pts := must(e.ShortStepSDP(e.Start(), 40))
	for _, k := range []int{0, 10, 20, 40} {
		p := pts[k]
		fmt.Printf("k=%d mu=%.5f proximity=%.4f x12=%.6f\n", k, p.Mu(), p.Proximity(), p.X[0][1])
	}
	// Output:
	// W = [[2.000000, 1.000000], [1.000000, 1.000000]]
	// k=0 mu=5.65685 proximity=0.2500 x12=0.000000
	// k=10 mu=0.80863 proximity=0.0111 x12=0.671380
	// k=20 mu=0.11559 proximity=0.0019 x12=0.943796
	// k=40 mu=0.00236 proximity=0.0000 x12=0.998820
}

// The path in the 3 x 3 correlation matrices for min 2a + 2b + 4c, and exact bounds.
func Example_elliptope() {
	e := Elliptope{C: Mat{{0, 1, 1}, {1, 0, 2}, {1, 2, 0}}}
	pts := must(e.ShortStepSDP(e.Start(), 120))
	p := pts[len(pts)-1]
	fmt.Printf("mu=%.3e a=%.5f b=%.5f c=%.5f\n", p.Mu(), p.X[0][1], p.X[0][2], p.X[1][2])
	b := must(SDPCertificate(RatMat([][]int64{{0, 1, 1}, {1, 0, 2}, {1, 2, 0}}), p))
	lo, _ := b.Lower.Float64()
	hi, _ := b.Upper.Float64()
	g, _ := b.Gap().Float64()
	fmt.Printf("%.6f <= p* <= %.6f, gap %.3e\n", lo, hi, g)
	// Output:
	// mu=1.042e-07 a=-0.25000 b=-0.25000 c=-0.87500
	// -4.500000 <= p* <= -4.500000, gap 3.127e-07
}

// The primal-dual method on the volume program in standard form, and an exact certificate.
func Example_primalDual() {
	t := 1.0
	x := must(Centre(vol, volC, t, Vec{1, 1}, 1e-10))
	sl := vol.Slack(x) // slacks of x_1 + x_2 <= 4, x_1 + 3x_2 <= 6, x_1 <= 3, then x_1, x_2
	xs := Vec{sl[3], sl[4], sl[0], sl[1], sl[2]}
	a := Mat{{1, 1, 1, 0, 0}, {1, 3, 0, 1, 0}, {1, 0, 0, 0, 1}}
	s := make(Vec, 5)
	for i := range s {
		s[i] = 1 / (t * xs[i])
	}
	y := Vec{-s[2], -s[3], -s[4]}
	sigma := 1 - 0.25/math.Sqrt(5)
	for k := 1; k <= 120; k++ {
		xs, y, s = must3(LPStep(a, xs, y, s, sigma))
		if k == 1 || k == 60 || k == 120 {
			fmt.Printf("k=%d gap=%.4e\n", k, Dot(xs, s))
		}
	}
	ra := RatMat([][]int64{{1, 1}, {1, 3}, {1, 0}, {-1, 0}, {0, -1}})
	rb := []*big.Rat{big.NewRat(4, 1), big.NewRat(6, 1), big.NewRat(3, 1), new(big.Rat), new(big.Rat)}
	rc := []*big.Rat{big.NewRat(-3, 1), big.NewRat(-2, 1)}
	b := must(LPCertificate(ra, rb, rc, Vec{xs[0], xs[1]}, Vec{s[2], s[3], s[4], s[0], s[1]}))
	g, _ := b.Gap().Float64()
	fmt.Printf("exact gap %.3e\n", g)
	// Output:
	// k=1 gap=4.4410e+00
	// k=60 gap=4.0693e-03
	// k=120 gap=3.3118e-06
	// exact gap 3.312e-06
}

func must3(a, b, c Vec, err error) (Vec, Vec, Vec) {
	if err != nil {
		panic(err)
	}
	return a, b, c
}
