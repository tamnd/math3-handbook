package pointproc

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/P4/data"
)

const dir = "../data"

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", what, got, want)
	}
}

func scale(p []float64, n float64) []float64 {
	for i := range p {
		p[i] *= n
	}
	return p
}

func cov(a, b []float64) float64 {
	ma, _ := MeanVar(a)
	mb, _ := MeanVar(b)
	s := 0.0
	for i := range a {
		s += (a[i] - ma) * (b[i] - mb)
	}
	return s / float64(len(a)-1)
}

func TestClarke(t *testing.T) {
	const lam = 537.0 / 576
	obs := []float64{229, 211, 93, 35, 7, 1}
	exp := scale(PoissonCells(lam, []int{0, 1, 2, 3, 4}), 576)
	for i, w := range []float64{226.74, 211.39, 98.54, 30.62, 7.14, 1.57} {
		near(t, "expected", exp[i], w, 0.005)
	}
	x := Pearson(obs, exp)
	near(t, "chi-square", x, 1.169, 5e-4)
	near(t, "p with 4 df", ChiTail(x, 4), 0.883, 5e-4)
	near(t, "closed form", ChiTail(x, 4), math.Exp(-x/2)*(1+x/2), 1e-12)
	exp = scale(PoissonCells(lam, []int{0, 1, 2, 3}), 576)
	x = Pearson([]float64{229, 211, 93, 35, 8}, exp)
	near(t, "expected 4 or more", exp[4], 8.71, 0.005)
	near(t, "chi-square, 5 cells", x, 1.018, 5e-4)
	near(t, "p with 3 df", ChiTail(x, 3), 0.797, 5e-4)
	// The estimate from the six grouped counts.
	best, at := math.Inf(-1), 0.0
	for l := 0.9; l < 1; l += 1e-4 {
		s := 0.0
		for i, p := range PoissonCells(l, []int{0, 1, 2, 3, 4}) {
			s += obs[i] * math.Log(p)
		}
		if s > best {
			best, at = s, l
		}
	}
	near(t, "grouped estimate", at, 0.929, 5e-4)
	// Bombs for each square kilometre.
	near(t, "density", 537.0/144, 3.729, 5e-4)
	near(t, "no bomb within 500 m", math.Exp(-537.0/144*math.Pi/4), 0.0535, 5e-5)
	near(t, "mean distance", 1/(2*math.Sqrt(537.0/144)), 0.259, 5e-4)
}

func TestHorseKicks(t *testing.T) {
	exp := scale(PoissonCells(0.61, []int{0, 1, 2, 3}), 200)
	for i, w := range []float64{108.67, 66.29, 20.22, 4.11, 0.71} {
		near(t, "expected", exp[i], w, 0.005)
	}
}

// quakes returns the times in days after 1 January 1990 and the magnitudes.
func quakes(t *testing.T) (day, mag []float64, year, month []float64) {
	qs, err := data.Earthquakes(dir)
	if err != nil {
		t.Fatal(err)
	}
	start := time.Date(1990, 1, 1, 0, 0, 0, 0, time.UTC)
	year, month = make([]float64, 30), make([]float64, 360)
	for _, q := range qs {
		day = append(day, q.Time.Sub(start).Hours()/24)
		mag = append(mag, q.Mag)
		y := q.Time.Year() - 1990
		year[y]++
		month[12*y+int(q.Time.Month())-1]++
	}
	return
}

func TestEarthquakes(t *testing.T) {
	day, mag, year, month := quakes(t)
	m, v := MeanVar(year)
	near(t, "rate", m, 457.0/30, 1e-9)
	near(t, "variance", v, 12.87, 0.005)
	near(t, "dispersion", 29*v/m, 24.51, 0.005)
	near(t, "p with 29 df", ChiTail(29*v/m, 29), 0.703, 5e-4)
	near(t, "quiet month", math.Exp(-m/12), 0.2810, 5e-5)
	quiet := 0
	for _, c := range month {
		if c == 0 {
			quiet++
		}
	}
	if quiet != 108 {
		t.Errorf("quiet months = %d", quiet)
	}
	near(t, "expected quiet months", 360*math.Exp(-m/12), 101.2, 0.05)
	// Large and small magnitudes in the two halves of the record.
	var tab [4]float64
	for i, d := range day {
		k := 0
		if d >= 5479 { // 1 January 2005
			k = 1
		}
		if mag[i] < 8 {
			k += 2
		}
		tab[k]++
	}
	if tab != [4]float64{11, 19, 217, 210} {
		t.Errorf("table %v", tab)
	}
	n1, n2 := tab[0]+tab[2], tab[1]+tab[3]
	x := Pearson(tab[:], []float64{30 * n1 / 457, 30 * n2 / 457, 427 * n1 / 457, 427 * n2 / 457})
	near(t, "marks", x, 2.246, 5e-4)
	near(t, "p with 1 df", ChiTail(x, 1), 0.134, 5e-4)
	// Gaps below one day, against 457 uniform points of the 10957 days.
	if c := Close(day, 1); c != 36 {
		t.Errorf("close pairs = %d", c)
	}
	rng := Rng(8)
	var c []float64
	above := 0
	for range 20000 {
		u := make([]float64, 457)
		for i := range u {
			u[i] = 10957 * rng.Float64()
		}
		slices.Sort(u)
		k := Close(u, 1)
		c = append(c, float64(k))
		if k >= 36 {
			above++
		}
	}
	cm, cv := MeanVar(c)
	near(t, "mean close pairs", cm, 18.62, 0.005)
	near(t, "deviation of the close pairs", math.Sqrt(cv), 4.10, 0.005)
	if above != 1 {
		t.Errorf("runs with 36 close pairs = %d", above)
	}
}

func TestPower(t *testing.T) {
	rng := Rng(7)
	want := []float64{0.051, 0.257, 0.620, 0.918}
	for i, d := range []float64{0, 2, 3, 4} {
		rej := 0
		for range 10000 {
			y := make([]float64, 30)
			for i := range y {
				s := d
				if i%2 == 0 {
					s = -d
				}
				y[i] = float64(PoissonNumber(rng, 457.0/30+s))
			}
			m, v := MeanVar(y)
			if ChiTail(29*v/m, 29) < 0.05 {
				rej++
			}
		}
		near(t, "power", float64(rej)/10000, want[i], 5e-4)
	}
}

func TestCoal(t *testing.T) {
	x, err := data.Coal(dir)
	if err != nil {
		t.Fatal(err)
	}
	f := FitTwoLevel(x, 1851, 1963)
	if data.CoalDate(f.C).Format("2006-01-02") != "1890-03-10" || f.N1 != 125 || f.N2 != 66 {
		t.Errorf("fit %+v", f)
	}
	near(t, "rate before", f.R1, 3.190, 5e-4)
	near(t, "rate after", f.R2, 0.906, 5e-4)
	near(t, "gain", f.Gain, 36.56, 0.005)
	// The profile over whole years.
	bestY, best := 0.0, 0.0
	for y := 1852.0; y < 1963; y++ {
		k := 0
		for _, z := range x {
			if z < y {
				k++
			}
		}
		g := level(k, y-1851) + level(191-k, 1963-y) - level(191, 112)
		if g > best {
			bestY, best = y, g
		}
		if y == 1892 {
			near(t, "before 1892", float64(k), 127, 0)
			near(t, "rate before 1892", float64(k)/41, 3.098, 5e-4)
			near(t, "rate from 1892", float64(191-k)/71, 0.901, 5e-4)
		}
	}
	near(t, "best year", bestY, 1892, 0)
	near(t, "gain of the year", best, 34.99, 0.005)
	// The gain when the true rate is constant.
	rng := Rng(6)
	most := 0.0
	for range 10000 {
		s := SampleRate(rng, 1851, 1963, 191.0/112, func(float64) float64 { return 191.0 / 112 })
		most = math.Max(most, FitTwoLevel(s, 1851, 1963).Gain)
	}
	near(t, "largest gain at a constant rate", most, 13.69, 0.005)
	// The change time in data simulated from the fitted rate.
	var c []float64
	for range 2000 {
		s := SampleRate(rng, 1851, 1963, f.R1, func(z float64) float64 {
			if z < f.C {
				return f.R1
			}
			return f.R2
		})
		c = append(c, FitTwoLevel(s, 1851, 1963).C)
	}
	_, v := MeanVar(c)
	near(t, "spread of the change time", math.Sqrt(v), 2.02, 0.005)
}

func TestSquare(t *testing.T) {
	rng := Rng(1)
	var n, a, b []float64
	for range 10000 {
		p := Sample(rng, 50, Square)
		l, _ := Thin(rng, p, func(q Point) float64 {
			if q.X < 0.3 {
				return 1
			}
			return 0
		})
		n = append(n, float64(len(p)))
		a = append(a, float64(len(l)))
		b = append(b, float64(len(p)-len(l)))
	}
	m, v := MeanVar(n)
	near(t, "mean count", m, 50, 0.5)
	near(t, "mean count", m, 49.96, 0.005)
	near(t, "variance", v, 49.58, 0.005)
	near(t, "covariance", cov(a, b), 0.06, 0.005)
}

func TestThin(t *testing.T) {
	rng := Rng(2)
	var a, b []float64
	for range 100000 {
		k, r := Thin(rng, Sample(rng, 50, Square), func(p Point) float64 { return p.X })
		a = append(a, float64(len(k)))
		b = append(b, float64(len(r)))
	}
	m, v := MeanVar(a)
	near(t, "mean kept", m, 25.004, 5e-4)
	near(t, "variance kept", v, 24.93, 0.005)
	m, v = MeanVar(b)
	near(t, "mean rest", m, 25.011, 5e-4)
	near(t, "variance rest", v, 24.85, 0.005)
	near(t, "covariance", cov(a, b), -0.110, 5e-4)
}

func TestShotNoise(t *testing.T) {
	rng := Rng(3)
	var a, b []float64
	for range 10000 {
		o := ShotNoise(rng, 5, []float64{0, 1})
		a, b = append(a, o[0]), append(b, o[1])
	}
	m, v := MeanVar(a)
	near(t, "mean", m, 5.034, 5e-4)
	near(t, "variance", v, 2.480, 5e-4)
	near(t, "covariance", cov(a, b), 0.913, 5e-4)
	near(t, "exact covariance", 2.5*math.Exp(-1), 0.920, 5e-4)
}

func TestCompound(t *testing.T) {
	rng := Rng(4)
	var a []float64
	for range 100000 {
		a = append(a, Compound(rng, 2, 10, func(r *rand.Rand) float64 { return r.ExpFloat64() }))
	}
	m, v := MeanVar(a)
	near(t, "mean", m, 19.991, 5e-4)
	near(t, "variance", v, 39.762, 5e-4)
}

func TestRuin(t *testing.T) {
	rng := Rng(5)
	want := []float64{0.7997, 0.2933, 0.1089}
	for i, u := range []float64{0, 5, 10} {
		c := 0
		for range 100000 {
			if Ruined(rng, u, 1.25, 1, 1, 500) {
				c++
			}
		}
		near(t, "ruin", float64(c)/100000, want[i], 5.1e-5)
		near(t, "ruin and its formula", float64(c)/100000, 0.8*math.Exp(-0.2*u), 0.0025)
	}
}

// The numbers of the exercises.
func TestExercises(t *testing.T) {
	p := PoissonCells(537.0/576, []int{0, 1, 2, 3})[3]
	near(t, "squares with 3 hits", 576*p, 30.62, 0.005)
	near(t, "deviation", math.Sqrt(576*p*(1-p)), 5.38, 0.005)
	near(t, "quiet month", math.Exp(-15.2/12), 0.282, 5e-4)
	near(t, "quiet 90 days", math.Exp(-15.2*90/365.25), 0.0236, 5e-5)
	near(t, "mean gap", 365.25/15.2, 24.0, 0.05)
	near(t, "size bias", (211+4*93+9*35+16*7+49)/537.0, 1.972, 5e-4)
	near(t, "median claim", math.Log(12/math.Ln2), 2.85, 0.005)
	near(t, "claim above 5", 1-math.Exp(-12*math.Exp(-5)), 0.078, 5e-4)
	near(t, "mean distance in space", math.Gamma(4.0/3)*math.Cbrt(3/(4*math.Pi)), 0.554, 5e-4)
	a, b := 0.1, 1.0 // exp(R) - 1 = 1.25 R
	for range 60 {
		if c := (a + b) / 2; math.Exp(c)-1 < 1.25*c {
			a = c
		} else {
			b = c
		}
	}
	near(t, "adjustment coefficient", a, 0.4308, 5e-5)
	near(t, "Lundberg bound", math.Exp(-5*a), 0.116, 5e-4)
	// Years without an earthquake of magnitude 8 or more.
	day, mag, _, _ := quakes(t)
	start := time.Date(1990, 1, 1, 0, 0, 0, 0, time.UTC)
	great := map[int]bool{}
	for i, m := range mag {
		if m >= 8 {
			great[start.Add(time.Duration(day[i]*24*float64(time.Hour))).Year()] = true
		}
	}
	if len(great) != 21 {
		t.Errorf("years with a great earthquake = %d", len(great))
	}
	// The change years with a gain within 2 of the best.
	x, err := data.Coal(dir)
	if err != nil {
		t.Fatal(err)
	}
	var years []int
	for y := 1852; y < 1963; y++ {
		k, _ := slices.BinarySearch(x, float64(y))
		if level(k, float64(y)-1851)+level(191-k, 1963-float64(y))-level(191, 112) > 34.994-2 {
			years = append(years, y)
		}
	}
	if !slices.Equal(years, []int{1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894}) {
		t.Errorf("years %v", years)
	}
}
