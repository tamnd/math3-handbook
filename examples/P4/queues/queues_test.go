package queues

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.8f, want %.8f within %g", what, got, want, tol)
	}
}

func share(w []float64) (p, mean float64) {
	for _, x := range w {
		if x > 0 {
			p++
		}
		mean += x
	}
	return p / float64(len(w)), mean / float64(len(w))
}

// TestCallCentre checks the numbers of Section 6.1 and the waiting times after alg:ctq-erlang. The unit of time is a
// minute: 40 calls an hour, a mean service time of 3 minutes, three agents, a day of ten hours.
func TestCallCentre(t *testing.T) {
	const lambda, mu = 2.0 / 3, 1.0 / 3
	day := CallCentre(lambda, mu, 3, 600, newRNG(1))
	p, mean := share(day)
	near(t, "calls on the day", float64(len(day)), 415, 0)
	near(t, "callers who wait", p*float64(len(day)), 170, 1e-9)
	near(t, "fraction on the day", p, 0.410, 5e-4)
	near(t, "mean wait on the day", mean, 0.81, 5e-3)
	near(t, "longest wait", slices.Max(day), 6.3, 0.05)
	rng := newRNG(2)
	var shares []float64
	for range 2000 {
		q, _ := share(CallCentre(lambda, mu, 3, 600, rng))
		shares = append(shares, q)
	}
	slices.Sort(shares)
	near(t, "5 percent of the days", shares[100], 0.319, 5e-4)
	near(t, "95 percent of the days", shares[1900], 0.556, 5e-4)
	long := CallCentre(lambda, mu, 3, 1.5e6, newRNG(3))
	p, mean = share(long)
	near(t, "calls in the long run", float64(len(long)), 1e6, 1e3)
	near(t, "fraction in the long run", p, 0.4441, 5e-5)
	near(t, "mean wait in the long run", mean, 1.330, 5e-4)
	n := 0.0
	for _, w := range long {
		if w > 5 {
			n++
		}
	}
	near(t, "waits above 5", n/float64(len(long)), 0.0834, 5e-5)
	near(t, "formula for waits above 5", ErlangC(3, 2)*math.Exp(-5.0/3), 0.0839, 5e-5)
}

// TestExplosion checks ex:ctq-births, the law of the explosion time and the size of the Yule process.
func TestExplosion(t *testing.T) {
	rng := newRNG(1)
	early, sum := 0.0, 0.0
	const paths = 4000
	for range paths {
		end := 0.0
		square := BirthRates(func(n int) float64 { return float64(n * n) })
		Run(square, 1, math.Inf(1), rng, func(n int, in, out float64) bool {
			end = out
			return n < 1000
		})
		sum += end
		if end < 2 {
			early++
		}
	}
	near(t, "mean explosion time", sum/paths, 1.623, 5e-4)
	near(t, "explosions before 2", early/paths, 0.737, 5e-4)
	law := 1.0
	for k := 1.0; k < 20; k++ {
		law += 2 * math.Pow(-1, k) * math.Exp(-2*k*k)
	}
	near(t, "P(zeta <= 2)", law, 0.7300, 5e-5)

	size, big := 0.0, 0.0
	for range paths {
		last := 0
		Run(BirthRates(func(n int) float64 { return float64(n) }), 1, 4, rng, func(n int, in, out float64) bool {
			last = n
			return true
		})
		size += float64(last) / paths
		if last > 54 {
			big += 1.0 / paths
		}
	}
	near(t, "mean of the Yule process at 4", size, math.Exp(4), 3)
	near(t, "P(N_4 > 54)", big, math.Pow(1-math.Exp(-4), 54), 0.03)
}

// TestErlang checks the formula, the table of the agents, exr:ctq-agents and the chk answers of Section 6.7.
func TestErlang(t *testing.T) {
	near(t, "C(3, 2)", ErlangC(3, 2), 4.0/9, 1e-14)
	near(t, "C(4, 2)", ErlangC(4, 2), 4.0/23, 1e-14)
	near(t, "C(2, 1)", ErlangC(2, 1), 1.0/3, 1e-14)
	near(t, "C(1, 1/2)", ErlangC(1, 0.5), 0.5, 1e-14)
	near(t, "C(2, 1.6)", ErlangC(2, 1.6), 2*0.64/1.8, 1e-14)
	for i, c := range []int{6, 7, 8} {
		near(t, "C(c, 5)", ErlangC(c, 5), []float64{0.5875, 0.3241, 0.1673}[i], 5e-5)
	}
	for i, c := range []int{7, 8} {
		p, _ := share(CallCentre(5, 1, c, 2e5, newRNG(uint64(c))))
		near(t, "simulated fraction", p, []float64{0.3241, 0.1663}[i], 5e-5)
	}
	loads := []float64{0.50, 0.63, 0.77, 0.90, 0.95}
	for i, a := range []float64{2, 5, 20, 100, 500} {
		c := Agents(a, 0.2)
		if want := []int{4, 8, 26, 111, 525}[i]; c != want {
			t.Errorf("Agents(%g, 0.2) = %d, want %d", a, c, want)
		}
		near(t, "load", a/float64(c), loads[i], 0.0051)
	}
	one, three, total := 0.0, 0.0, 0.0
	for k := range 400 {
		one += float64(k) * MMC(1, 0.5, k)
		three += float64(k) * MMC(3, 2, k)
		total += MMC(3, 2, k)
	}
	near(t, "mean length of the M/M/1 queue with load 1/2", one, 1, 1e-12)
	near(t, "mean number of callers", three, 26.0/9, 1e-12)
	near(t, "sum of the law", total, 1, 1e-12)
	for k, want := range []float64{1.0 / 9, 2.0 / 9, 2.0 / 9, 4.0 / 27, 8.0 / 81} {
		near(t, "pi(k)", MMC(3, 2, k), want, 1e-14)
	}
}

// TestUniformized checks the table of ex:ctq-transient.
func TestUniformized(t *testing.T) {
	want := []float64{0.1370, 0.2668, 0.3897, 0.4289, 0.4419}
	for i, s := range []float64{3, 6, 15, 30, 60} {
		total, busy := 0.0, 0.0
		for k, p := range Uniformized(2.0/3, 1.0/3, 3, 300, 0, s) {
			total += p
			if k >= 3 {
				busy += p
			}
		}
		near(t, "all agents busy", busy, want[i], 5e-5)
		near(t, "row sum", total, 1, 1e-12)
	}
}

// TestFractions checks the fractions of time of Section 6.6, and that arriving customers see the same fractions.
func TestFractions(t *testing.T) {
	const T = 1e6
	time := make([]float64, 200)
	up, upBusy, last := 0.0, 0.0, 0
	Run(QueueRates(2.0/3, 1.0/3, 3), 0, T, newRNG(5), func(x int, in, out float64) bool {
		if x > last {
			up++
			if last >= 3 {
				upBusy++
			}
		}
		last = x
		time[x] += (out - in) / T
		return true
	})
	near(t, "time with no caller", time[0], 0.1111, 5e-5)
	near(t, "time with one caller", time[1], 0.2216, 5e-5)
	near(t, "arrivals per minute", up/T, 2.0/3, 0.003)
	near(t, "arrivals that wait", upBusy/up, 4.0/9, 0.003)
}

// TestJackson checks the traffic equations and ex:ctq-jackson.
func TestJackson(t *testing.T) {
	l := Traffic([]float64{3, 0}, [][]float64{{0, 1}, {0, 0}})
	near(t, "series, station 1", l[0], 3, 1e-12)
	near(t, "series, station 2", l[1], 3, 1e-12)
	alpha, mu, c := []float64{36, 0, 3}, []float64{20, 15, 16}, []int{3, 1, 1}
	r := [][]float64{{0, 0.25, 0}, {0, 0, 0.5}, {0.5, 0, 0}}
	l = Traffic(alpha, r)
	for i, want := range []float64{40, 10, 8} {
		near(t, "traffic", l[i], want, 1e-10)
	}
	near(t, "P(empty)", ProductForm(l, mu, c, []int{0, 0, 0}), 1.0/54, 1e-12)
	var mean [3]float64
	both := 0.0
	const T = 1e4
	Run(NetworkRates(alpha, mu, c, r), [3]int{}, T, newRNG(1), func(x [3]int, in, out float64) bool {
		for i := range x {
			mean[i] += float64(x[i]) * (out - in) / T
		}
		if x[0] >= 3 && x[1] >= 1 {
			both += (out - in) / T
		}
		return true
	})
	for i, want := range []float64{2.89, 2.07, 1.01} {
		near(t, "mean number", mean[i], want, 5e-3)
	}
	near(t, "stations 1 and 2 busy", both, 0.301, 5e-4)
}

// TestBurke checks pit:ctq-burke: the departures of a stationary queue in intervals of length 5, against the state at
// the end and at the start of each interval.
func TestBurke(t *testing.T) {
	const T, w = 4e5, 5.0
	n := int(T / w)
	dep := make([]float64, n+1)
	state := make([]float64, n+1)
	last := -1
	x0 := 0
	rng := newRNG(1)
	for rng.Float64() < 2.0/3 {
		x0++
	}
	Run(QueueRates(2, 3, 1), x0, T, rng, func(x int, in, out float64) bool {
		if last > x {
			dep[int(in/w)]++
		}
		last = x
		for k := int(math.Ceil(in / w)); float64(k)*w < out && k <= n; k++ {
			state[k] = float64(x)
		}
		return true
	})
	cor := func(a, b []float64) (ma, va, c float64) {
		var mb, vb float64
		k := float64(len(a))
		for i := range a {
			ma += a[i] / k
			mb += b[i] / k
		}
		for i := range a {
			va += (a[i] - ma) * (a[i] - ma) / k
			vb += (b[i] - mb) * (b[i] - mb) / k
			c += (a[i] - ma) * (b[i] - mb) / k
		}
		return ma, va, c / math.Sqrt(va*vb)
	}
	m, v, past := cor(dep[:n-1], state[1:n])
	_, _, future := cor(dep[:n-1], state[:n-1])
	near(t, "mean count", m, 10.02, 5e-3)
	near(t, "variance of the count", v, 10.05, 5e-3)
	near(t, "correlation with the end", past, 0.0002, 5e-5)
	near(t, "correlation with the start", future, 0.516, 5e-4)
}
