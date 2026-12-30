package arabic

import (
	"math"
	"math/big"
	"testing"
)

func TestTypes(t *testing.T) {
	six := Types(2)
	if len(six) != 6 || Count(3) != 6 {
		t.Fatalf("degree 2: %d types, Count(3) = %d", len(six), Count(3))
	}
	for _, ty := range six {
		t.Logf("%d terms: %v", ty.Terms(), ty)
	}
	all := Types(3)
	if len(all) != 25 || Count(4) != 25 {
		t.Fatalf("degree 3: %d types, Count(4) = %d", len(all), Count(4))
	}
	byTerms := map[int]int{}
	withCube := 0
	lower := map[string]bool{}
	for _, ty := range all {
		byTerms[ty.Terms()]++
		if ty.Degree() == 3 {
			withCube++
		} else {
			lower[ty.String()] = true
		}
	}
	if byTerms[2] != 6 || byTerms[3] != 12 || byTerms[4] != 7 || withCube != 19 {
		t.Errorf("split by terms %v, with a cube %d", byTerms, withCube)
	}
	for _, ty := range six {
		if !lower[ty.String()] {
			t.Errorf("%v is missing among the types without a cube", ty)
		}
	}
	// The two-term types with a cube: number, roots or squares equal to a cube.
	twoCube := 0
	for _, ty := range all {
		if ty.Terms() == 2 && ty.Degree() == 3 {
			twoCube++
		}
	}
	if twoCube != 3 {
		t.Errorf("%d two-term types with a cube", twoCube)
	}
}

func TestRules(t *testing.T) {
	if x := SquaresRoots(10, 39); x != 3 {
		t.Errorf("x^2 + 10x = 39 gives %v", x)
	}
	if r := SquaresNumber(10, 21); len(r) != 2 || r[0] != 3 || r[1] != 7 {
		t.Errorf("x^2 + 21 = 10x gives %v", r)
	}
	if x := RootsNumber(3, 4); x != 4 {
		t.Errorf("3x + 4 = x^2 gives %v", x)
	}
	if r := SquaresNumber(10, 25); len(r) != 1 || r[0] != 5 {
		t.Errorf("x^2 + 25 = 10x gives %v", r)
	}
	if r := SquaresNumber(10, 26); r != nil {
		t.Errorf("x^2 + 26 = 10x gives %v", r)
	}
	// The first figure: four rectangles of x by b/4 and four corner squares of side b/4.
	b, c := 10.0, 39.0
	corners := 4 * (b / 4) * (b / 4)
	if corners != 25 || math.Sqrt(c+corners) != 8 {
		t.Errorf("corners %v, side %v", corners, math.Sqrt(c+corners))
	}
	// Each rule gives a root of its equation.
	for _, bc := range [][2]float64{{10, 39}, {2, 3}, {7, 1}} {
		x := SquaresRoots(bc[0], bc[1])
		if math.Abs(x*x+bc[0]*x-bc[1]) > 1e-12 {
			t.Errorf("SquaresRoots%v = %v", bc, x)
		}
		y := RootsNumber(bc[0], bc[1])
		if math.Abs(bc[0]*y+bc[1]-y*y) > 1e-12 {
			t.Errorf("RootsNumber%v = %v", bc, y)
		}
	}
}

func TestKhayyam(t *testing.T) {
	b, c := math.Sqrt(6), 10.0/3
	x, y := Khayyam(b, c)
	if math.Abs(x-2) > 1e-12 {
		t.Errorf("x^3 + 6x = 20 gives %v", x)
	}
	if math.Abs(x*x-b*y) > 1e-12 || math.Abs(x*x+y*y-c*x) > 1e-12 {
		t.Errorf("(%v, %v) is not on both curves", x, y)
	}
	if math.Abs(y-4/math.Sqrt(6)) > 1e-12 {
		t.Errorf("y = %v", y)
	}
	t.Logf("x^3 + 6x = 20: b = %.6f, c = %.6f, point (%.12f, %.12f)", b, c, x, y)
}

func TestTusi(t *testing.T) {
	bound, m := TusiBound(12)
	if bound != 16 || m != 2 {
		t.Fatalf("b = 12: bound %v at m = %v", bound, m)
	}
	if r := TusiRoots(16, 12); len(r) != 1 || r[0] != 2 {
		t.Errorf("x^3 + 16 = 12x gives %v", r)
	}
	if r := TusiRoots(17, 12); r != nil {
		t.Errorf("x^3 + 17 = 12x gives %v", r)
	}
	r := TusiRoots(11, 12)
	if len(r) != 2 {
		t.Fatalf("x^3 + 11 = 12x gives %v", r)
	}
	for _, x := range r {
		if math.Abs(x*x*x+11-12*x) > 1e-9 {
			t.Errorf("root %v of x^3 + 11 = 12x fails", x)
		}
	}
	t.Logf("x^3 + 11 = 12x: roots %.10f and %.10f", r[0], r[1])
	// (x - 2)^2 (x + 4) = x^3 - 12x + 16, by the coefficients of the product.
	p := []int{4, -4, 1} // (x - 2)^2, lowest degree first
	q := []int{4, 1}     // x + 4
	prod := make([]int, 4)
	for i, a := range p {
		for j, b := range q {
			prod[i+j] += a * b
		}
	}
	if prod[0] != 16 || prod[1] != -12 || prod[2] != 0 || prod[3] != 1 {
		t.Errorf("(x - 2)^2 (x + 4) = %v", prod)
	}
	// The identity (bm - m^3) - (bx - x^3) = (x - m)^2 (x + 2m) for b = 3m^2, at some points.
	for _, mx := range [][2]float64{{2, 0.5}, {1.5, 3}, {0.3, 0.1}} {
		mm, x := mx[0], mx[1]
		b := 3 * mm * mm
		lhs := (b*mm - mm*mm*mm) - (b*x - x*x*x)
		rhs := (x - mm) * (x - mm) * (x + 2*mm)
		if math.Abs(lhs-rhs) > 1e-12 {
			t.Errorf("identity fails at m = %v, x = %v", mm, x)
		}
	}
}

func TestPolygon(t *testing.T) {
	n, per, out := Polygon(27)
	low, high := Sexagesimal(per, 10), Sexagesimal(out, 10)
	t.Logf("2 pi lies between %v and %v", low, high)
	for i, v := range []int64{6, 16, 59, 28, 1, 34, 51, 46, 14} {
		if low[i] != v || high[i] != v {
			t.Errorf("place %d of the bounds", i)
		}
	}
	if low[9] != 49 || high[9] != 50 {
		t.Errorf("ninth places %d and %d", low[9], high[9])
	}
	if n != 805306368 || n>>28 != 3 || n%(1<<28) != 0 {
		t.Fatalf("n = %d", n)
	}
	twoPi := newF().Mul(newF().SetInt64(2), Pi())
	gap := newF().Sub(twoPi, per)
	err, bound := InnerError(n)
	twice := newF().Mul(newF().SetInt64(2), err)
	rel := newF().Quo(newF().Sub(gap, twice), twice)
	if r, _ := rel.Float64(); math.Abs(r) > 1e-30 {
		t.Errorf("doubling and series disagree: relative %v", r)
	}
	if err.Cmp(bound) >= 0 || err.Sign() <= 0 {
		t.Errorf("error %v, bound %v", err, bound)
	}
	e, _ := err.Float64()
	bd, _ := bound.Float64()
	if math.Abs(bd-8.0e-18) > 0.05e-18 {
		t.Errorf("bound %.3e", bd)
	}
	t.Logf("n = %d, 2 pi - perimeter = %.4e, pi - n sin(pi/n) = %.6e, bound = %.6e", n, gapF(gap), e, bd)
	// 800335168 is not 3 * 2^28.
	if 3<<28 == 800335168 {
		t.Error("the slip")
	}
	t.Logf("3*2^28 - 800335168 = %d", 3<<28-800335168)
}

func gapF(x *big.Float) float64 { f, _ := x.Float64(); return f }

func TestSexagesimal(t *testing.T) {
	twoPi := newF().Mul(newF().SetInt64(2), Pi())
	d := Sexagesimal(twoPi, 10)
	kashi := []int64{6, 16, 59, 28, 1, 34, 51, 46, 14, 50}
	t.Logf("2 pi in base sixty, cut off: %v", d)
	for i := 0; i < 9; i++ {
		if d[i] != kashi[i] {
			t.Errorf("place %d: %d against al-Kashi's %d", i, d[i], kashi[i])
		}
	}
	k := FromSexagesimal(kashi)
	kf := newF().SetRat(k)
	diff := newF().Sub(kf, twoPi)
	df, _ := diff.Float64()
	t.Logf("al-Kashi's 2 pi minus 2 pi = %.4e; one unit of the ninth place is %.4e", df, math.Pow(60, -9))
	if math.Abs(df) > math.Pow(60, -9)/2 {
		t.Errorf("al-Kashi's value is off by more than half a unit of the ninth place")
	}
	piK := newF().Quo(kf, newF().SetInt64(2))
	t.Logf("al-Kashi's pi = %s", piK.Text('f', 20))
	t.Logf("pi          = %s", Pi().Text('f', 20))
}

func TestTables(t *testing.T) {
	// 3*2^28 in base sixty, by division.
	n, digits := int64(3)<<28, []int64{}
	for m := n; m > 0; m /= 60 {
		digits = append([]int64{m % 60}, digits...)
	}
	t.Logf("3*2^28 = %d = %v in base sixty", n, digits)
	want := []int64{1, 2, 8, 16, 12, 48}
	for i := range want {
		if len(digits) != len(want) || digits[i] != want[i] {
			t.Fatalf("3*2^28 in base sixty: %v", digits)
		}
	}
	// 120 sin(1/4 degree), the first row of al-Kashi's table 22a in Hogendijk 2007, p. 201.
	q := newF().Quo(Pi(), newF().SetInt64(720))
	v := newF().Mul(newF().SetInt64(120), Sin(q))
	d := Sexagesimal(v, 9)
	t.Logf("120 sin(0.25 degree) = %v in base sixty, cut off", d)
	for i, w := range []int64{0, 31, 24, 56, 58, 35, 58, 41, 46} {
		if d[i] != w {
			t.Errorf("place %d of 120 sin(0.25 degree): %d", i, d[i])
		}
	}
	// The decimal form of al-Kashi's 2 pi.
	kf := newF().SetRat(FromSexagesimal([]int64{6, 16, 59, 28, 1, 34, 51, 46, 14, 50}))
	t.Logf("al-Kashi's 2 pi in decimals: %s", kf.Text('f', 22))
}

func TestIteration(t *testing.T) {
	s1 := Sin(Degrees(1))
	s3 := Sin(Degrees(3))
	// sin 3t = 3 sin t - 4 sin^3 t at t = 1 degree.
	rhs := newF().Mul(newF().SetInt64(3), s1)
	cube := newF().Mul(s1, s1)
	cube.Mul(cube, s1)
	rhs.Sub(rhs, cube.Mul(cube, newF().SetInt64(4)))
	if d, _ := newF().Sub(rhs, s3).Float64(); math.Abs(d) > 1e-80 {
		t.Errorf("sin 3 degrees: identity off by %v", d)
	}
	if s1.Text('f', 15) != "0.017452406437284" {
		t.Errorf("sin 1 degree = %s", s1.Text('f', 20))
	}
	t.Logf("sin 1 degree = %s, sin 3 degrees = %s", s1.Text('f', 20), s3.Text('f', 20))
	// The contraction on [0, 0.02]: it maps the interval into itself, with constant 4 * 0.02^2.
	s, _ := s3.Float64()
	if lo, hi := KashiStep(s, 0), KashiStep(s, 0.02); lo < 0 || hi > 0.02 {
		t.Errorf("the image of [0, 0.02] is [%v, %v]", lo, hi)
	}
	if L := 4 * 0.02 * 0.02; L >= 0.002 {
		t.Errorf("constant %v", L)
	}
	t.Logf("image of [0, 0.02] = [%.10f, %.10f], constant %.4f", KashiStep(s, 0), KashiStep(s, 0.02), 4*0.02*0.02)
	// Five steps in float64.
	xs := KashiIterate(s, 5)
	s1f, _ := s1.Float64()
	for i, x := range xs {
		t.Logf("x_%d = %.18f, error %.3e", i, x, x-s1f)
	}
	if math.Abs(xs[5]-s1f) > 5e-16 {
		t.Errorf("five steps in float64: error %v", xs[5]-s1f)
	}
	// Five steps in exact rationals from sin 3 degrees cut to 40 decimals.
	sr, _ := new(big.Rat).SetString(s3.Text('f', 40))
	rs := KashiIterateRat(sr, 5)
	for i, x := range rs {
		xf := newF().SetRat(x)
		e, _ := newF().Sub(xf, s1).Float64()
		t.Logf("exact x_%d: error %.3e, denominator with %d digits", i, e, len(x.Denom().String()))
		if i == 5 && math.Abs(e) > 1e-19 {
			t.Errorf("exact step %d: error %v", i, e)
		}
	}
	// The a priori error of the contraction theorem after n steps, with L = 0.0016.
	x0, x1 := xs[0], xs[1]
	for n := 1; n <= 5; n++ {
		t.Logf("a priori bound after %d steps: %.3e", n, math.Pow(0.0016, float64(n))/(1-0.0016)*math.Abs(x1-x0))
	}
}
