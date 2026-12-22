package conservation

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.17g, want %.17g within %g", name, got, want, tol)
	}
}

// cells returns the means of the box data 1 on [0, 1] on n cells of [-1, 4].
func cells(n int) (u []float64, h float64) {
	h = 5 / float64(n)
	u = make([]float64, n)
	for j := range u {
		a := -1 + float64(j)*h
		u[j] = math.Max(0, math.Min(a+h, 1)-math.Max(a, 0)) / h
	}
	return u, h
}

// front returns the point where the values fall below half of their maximum.
func front(u []float64, x0, h float64) float64 {
	top, at := 0.0, 0
	for j, v := range u {
		if v >= top {
			top, at = v, j
		}
	}
	for u[at] > top/2 {
		at++
	}
	return x0 + float64(at)*h
}

func TestBoxShock(t *testing.T) {
	want := 2 * math.Sqrt2
	near(t, "exact", Box(want-1e-9, 4), want/4, 1e-8)
	near(t, "exact", Box(want+1e-9, 4), 0, 0)
	for _, n := range []int{500, 1000, 2000} {
		u, h := cells(n)
		mu := 0.8
		k := int(math.Round(4 / (mu * h)))
		near(t, "Godunov", front(Run(Burgers.Step, u, mu, k), -1, h), want, 2*h)
		G, x := make([]float64, n+1), make([]float64, n)
		for j := range G {
			G[j] = math.Max(0, math.Min(1, -1+float64(j)*h))
		}
		for j := range x {
			x[j] = -1 + (float64(j)+0.5)*h
		}
		v := LaxOleinik(G, -1, h, 4, x)
		near(t, "Lax-Oleinik", front(v, -1, h), want, 2*h)
		worst := 0.0
		for j := range v {
			if math.Abs(x[j]-want) > 2*h {
				worst = math.Max(worst, math.Abs(v[j]-Box(x[j], 4)))
			}
		}
		t.Logf("n = %d: largest error of the formula away from the shock %.2e, h = %.2e", n, worst, h)
		if worst > h {
			t.Errorf("n = %d: error %g", n, worst)
		}
	}
}

// The minimum over all points of the grid gives the same values.
func TestSearch(t *testing.T) {
	rng := rand.New(rand.NewSource(10))
	for trial := 0; trial < 100; trial++ {
		n := 5 + rng.Intn(200)
		h, time := 0.01+rng.Float64(), 0.1+rng.Float64()
		G, x := make([]float64, n), make([]float64, n)
		for j := 1; j < n; j++ {
			G[j] = G[j-1] + h*rng.NormFloat64()
		}
		for i := range x {
			x[i] = (float64(i) + rng.Float64()) * h
		}
		for i, u := range LaxOleinik(G, 0, h, time, x) {
			best, y := math.Inf(1), 0.0
			for j := range G {
				d := x[i] - float64(j)*h
				if a := d*d/(2*time) + G[j]; a < best {
					best, y = a, float64(j)*h
				}
			}
			near(t, "u", u, (x[i]-y)/time, 1e-9)
		}
	}
}

func random(rng *rand.Rand, n int) []float64 {
	u := make([]float64, n)
	for j := 5; j < n-5; j++ {
		u[j] = 2*rng.Float64() - 1
	}
	return u
}

// For mu*max|f'| <= 1 the variation and the distance of two solutions do not
// grow, the order stays, and the sum of the values stays.
func TestGodunovProperties(t *testing.T) {
	rng := rand.New(rand.NewSource(11))
	fluxes := []Convex{Burgers, {F: func(u float64) float64 { return math.Exp(u) / 3 }, Low: math.Inf(-1)},
		{F: func(u float64) float64 { return (u - 0.2) * (u - 0.2) * (u - 0.2) * (u - 0.2) / 7 }, Low: 0.2}}
	for trial := 0; trial < 300; trial++ {
		c := fluxes[trial%3]
		u, v := random(rng, 400), random(rng, 400)
		w := make([]float64, 400)
		for j := range w {
			w[j] = math.Max(u[j], v[j])
		}
		for k := 0; k < 100; k++ {
			a, b, m := c.Step(u, 1), c.Step(v, 1), c.Step(w, 1)
			if Variation(a) > Variation(u)+1e-11 {
				t.Fatalf("variation grows from %g to %g", Variation(u), Variation(a))
			}
			before, after, sum0, sum1 := 0.0, 0.0, 0.0, 0.0
			for j := range u {
				before += math.Abs(u[j] - v[j])
				after += math.Abs(a[j] - b[j])
				sum0 += u[j]
				sum1 += a[j]
				if a[j] > m[j]+1e-12 {
					t.Fatal("the order is lost")
				}
			}
			if after > before+1e-11 {
				t.Fatalf("distance grows from %g to %g", before, after)
			}
			if k < 5 {
				near(t, "sum", sum1, sum0, 1e-11)
			}
			u, v, w = a, b, m
		}
	}
}

// speed returns the speed of the front between the times 1 and 2, for the data
// left for x < 0 and right for x > 0.
func speed(step func([]float64, float64) []float64, left, right, h, mu float64) float64 {
	n := int(math.Round(4 / h))
	u := make([]float64, n)
	for j := range u {
		u[j] = right
		if -1+float64(j)*h < -h/2 {
			u[j] = left
		}
	}
	mass := func(v []float64) float64 { // the distance that the front has moved
		s := 0.0
		for j := range v {
			s += (v[j] - u[j]) * h / (left - right)
		}
		return s
	}
	k := int(math.Round(1 / (mu * h)))
	one := Run(step, u, mu, k)
	return mass(Run(step, one, mu, k)) - mass(one)
}

func TestSpeed(t *testing.T) {
	for _, h := range []float64{0.02, 0.01, 0.005} {
		near(t, "Godunov 1 to 0", speed(Burgers.Step, 1, 0, h, 0.5), 0.5, 1e-9)
		near(t, "Godunov 1.2 to 0.4", speed(Burgers.Step, 1.2, 0.4, h, 0.5), 0.8, 1e-9)
		a, b := speed(Wrong, 1, 0, h, 0.5), speed(Wrong, 1.2, 0.4, h, 0.5)
		t.Logf("h = %g: speeds of the other scheme %.4f (exact 0.5), %.4f (exact 0.8)", h, a, b)
		if math.Abs(a-0.5) < 0.05 || math.Abs(b-0.8) < 0.02 {
			t.Error("the other scheme is too good")
		}
	}
}

// The numbers of the exercise: the error in the mean for the box data.
func TestError(t *testing.T) {
	for _, time := range []float64{1, 4} {
		last := 0.0
		for _, n := range []int{100, 200, 400, 800, 1600} {
			u, h := cells(n)
			mu := 0.8
			u = Run(Burgers.Step, u, mu, int(math.Round(time/(mu*h))))
			e := 0.0
			for j := range u {
				a := -1 + float64(j)*h
				e += h * math.Abs(u[j]-BoxMean(a, a+h, time))
			}
			t.Logf("t = %g, h = 1/%d: error %.5f, order %.2f", time, n/5, e, math.Log2(last/e))
			if last > 0 && (last/e < 1.4 || last/e > 2.1) {
				t.Errorf("t = %g, n = %d: ratio %g", time, n, last/e)
			}
			last = e
		}
	}
}

// The sine wave: the height of the shock at x = pi solves z = t sin z.
func TestSine(t *testing.T) {
	const n = 4000
	h := 2 * math.Pi / n
	G, x := make([]float64, 3*n+1), []float64{math.Pi - 1e-9, math.Pi + 1e-9}
	for j := range G {
		G[j] = -math.Cos(-2*math.Pi + float64(j)*h)
	}
	for _, time := range []float64{1.5, math.Pi / 2, 2, 5} {
		z := 3.0
		for k := 0; k < 100; k++ {
			z -= (z - time*math.Sin(z)) / (1 - time*math.Cos(z))
		}
		u := LaxOleinik(G, -2*math.Pi, h, time, x)
		t.Logf("t = %.4f: z = %.5f, height %.5f, computed %.5f and %.5f", time, z, math.Sin(z), u[0], u[1])
		near(t, "left", u[0], math.Sin(z), h/time)
		near(t, "right", u[1], -math.Sin(z), h/time)
	}
}
