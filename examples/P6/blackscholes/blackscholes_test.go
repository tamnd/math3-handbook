package blackscholes

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %.6f", what, got, want, tol)
	}
}

// The numbers of Section 11.1: S = K = 100, one year, r = 0.05, sigma = 0.2,
// and the mean return mu = 0.1 of the stock under P in the figures.
const (
	s0, strike, maturity, rate, vol, drift = 100.0, 100.0, 1.0, 0.05, 0.2, 0.1
)

// The seeds of the worked examples, the exercise and the figures.
const (
	simSeed   = 1101 // exr:bsm-compute, the simulation under Q
	hedgeSeed = 1102 // exr:bsm-compute and fig:bsm-hedging-error, one seed for each number of dates
	pathSeed  = 1105 // fig:bsm-hedge
	mcSeed    = 1106 // the Euler check of the Dupire solver
)

func TestFormula(t *testing.T) {
	d1, d2 := D(s0, strike, maturity, rate, vol)
	near(t, "d1", d1, 0.35, 1e-12)
	near(t, "d2", d2, 0.15, 1e-12)
	c, p := Call(s0, strike, maturity, rate, vol), Put(s0, strike, maturity, rate, vol)
	t.Logf("C = %.6f, P = %.6f, C - P = %.6f", c, p, c-p)
	near(t, "C", c, 10.4506, 5e-5)
	near(t, "P", p, 5.5735, 5e-5)
	near(t, "C - P", c-p, 4.8771, 5e-5)
	near(t, "parity", c-p, s0-strike*math.Exp(-rate*maturity), 1e-12)
	near(t, "digital", Digital(s0, strike, maturity, rate, vol), 0.5323, 5e-5)
	near(t, "E_Q S_1", s0*math.Exp(rate*maturity), 105.13, 5e-3)
	near(t, "E_P S_1", s0*math.Exp(drift*maturity), 110.52, 5e-3)
	// The discounted mean of the payoff under P, with the drift in place of the rate.
	naive := math.Exp((drift-rate)*maturity) * Call(s0, strike, maturity, drift, vol)
	t.Logf("discounted mean of the payoff under P = %.4f", naive)
	near(t, "discounted mean under P", naive, 13.950, 5e-3)
	c0 := Call(s0, strike, maturity, 0, vol)
	near(t, "C with r = 0", c0, 7.9656, 5e-5)
	near(t, "100 (2 Phi(0.1) - 1)", 100*(2*Phi(0.1)-1), c0, 1e-12)
	near(t, "Bachelier", Bachelier(s0, strike, maturity, vol*s0), 7.9788, 5e-5)
	near(t, "Bachelier at the money", Bachelier(s0, strike, maturity, vol*s0), 20/math.Sqrt(2*math.Pi), 1e-12)
	q, b := Binomial(100, 120, 90, 100)
	near(t, "q", q, 1.0/3, 1e-15)
	near(t, "binomial call", b, 6.6667, 5e-5)
	for _, T := range []float64{1, 0.5, 0.1} {
		t.Logf("T = %.1f: C(80) = %.4f, C(100) = %.4f, C(120) = %.4f", T, Call(80, strike, T, rate, vol), Call(100, strike, T, rate, vol), Call(120, strike, T, rate, vol))
	}
}

func TestGreeks(t *testing.T) {
	delta, gamma, vega, theta := Greeks(s0, strike, maturity, rate, vol)
	t.Logf("delta = %.6f, gamma = %.6f, vega = %.5f, theta = %.5f", delta, gamma, vega, theta)
	near(t, "delta", delta, 0.6368, 5e-5)
	near(t, "gamma", gamma, 0.01876, 5e-6)
	near(t, "vega", vega, 37.524, 5e-4)
	near(t, "theta", theta, -6.414, 5e-4)
	// The derivatives by central differences.
	h := 1e-3
	up, down := Call(s0+h, strike, maturity, rate, vol), Call(s0-h, strike, maturity, rate, vol)
	near(t, "delta by differences", (up-down)/(2*h), delta, 1e-7)
	near(t, "gamma by differences", (up-2*Call(s0, strike, maturity, rate, vol)+down)/(h*h), gamma, 1e-5)
	near(t, "vega by differences", (Call(s0, strike, maturity, rate, vol+h)-Call(s0, strike, maturity, rate, vol-h))/(2*h), vega, 1e-4)
	near(t, "theta by differences", -(Call(s0, strike, maturity+h, rate, vol)-Call(s0, strike, maturity-h, rate, vol))/(2*h), theta, 1e-5)
	// The equation of Black and Scholes at (0, 100).
	c := Call(s0, strike, maturity, rate, vol)
	near(t, "the equation", theta+vol*vol*s0*s0*gamma/2+rate*s0*delta-rate*c, 0, 1e-10)
}

func TestImplied(t *testing.T) {
	c := Call(s0, strike, maturity, rate, vol)
	near(t, "implied volatility of 10.4506", ImpliedVol(10.4506, s0, strike, maturity, rate), 0.2, 1e-5)
	near(t, "implied volatility of C", ImpliedVol(c, s0, strike, maturity, rate), 0.2, 1e-12)
	for _, sigma := range []float64{0.01, 0.05, 0.5, 1, 3} {
		for _, k := range []float64{60, 100, 150} {
			p := Call(s0, k, maturity, rate, sigma)
			near(t, "round trip", Call(s0, k, maturity, rate, ImpliedVol(p, s0, k, maturity, rate)), p, 1e-9)
		}
	}
}

func TestSimulate(t *testing.T) {
	plain, controlled := Simulate(NewSource(simSeed), 10000, s0, strike, maturity, rate, vol)
	m, se := MeanSE(plain)
	mc, sec := MeanSE(controlled)
	t.Logf("plain: %.4f (se %.4f); with the control variate: %.4f (se %.4f); ratio of the variances %.2f", m, se, mc, sec, se*se/(sec*sec))
	c := Call(s0, strike, maturity, rate, vol)
	near(t, "plain", m, c, 3*se)
	near(t, "controlled", mc, c, 3*sec)
	if sec > se/2 {
		t.Errorf("the control variate should halve the standard error: %.4f against %.4f", sec, se)
	}
}

func TestHedge(t *testing.T) {
	var sds [3]float64
	for i, n := range []int{12, 52, 252} {
		e := HedgeErrors(NewSource(hedgeSeed+uint64(i)), 10000, n, s0, strike, maturity, rate, drift, vol)
		m, se := MeanSE(e)
		sds[i] = SD(e)
		t.Logf("%d dates: mean error %.4f (se %.4f), sd %.4f, sd sqrt(n) %.3f", n, m, se, sds[i], sds[i]*math.Sqrt(float64(n)))
	}
	// The standard deviation falls like n^{-1/2}.
	near(t, "sd(12)/sd(252) against sqrt(21)", sds[0]/sds[2], math.Sqrt(21), 0.6)
	stock, value, price := HedgePath(NewSource(pathSeed), 252, s0, strike, maturity, rate, drift, vol)
	t.Logf("one path: S_T = %.4f, V_T = %.4f, payoff %.4f", stock[252], value[252], price[252])
	near(t, "one path", value[252], price[252], 1.0)
}

func TestDupire(t *testing.T) {
	strikes, calls := Dupire(s0, rate, maturity, 300, 600, 10000, CEV)
	prev := 1.0
	for j, k := range strikes {
		if int(k)%10 != 0 || k < 60 || k > 150 || math.Abs(k-math.Round(k)) > 1e-9 {
			continue
		}
		iv := ImpliedVol(calls[j], s0, k, maturity, rate)
		t.Logf("K = %.0f: C = %.4f, implied volatility %.4f, local volatility %.4f", k, calls[j], iv, CEV(k))
		if iv >= prev {
			t.Errorf("the implied volatility should fall with the strike at K = %.0f", k)
		}
		prev = iv
		if k == 100 {
			near(t, "implied volatility at the money", iv, 0.2, 0.003)
			e := LocalVolMC(NewSource(mcSeed), 20000, 200, s0, k, maturity, rate, CEV)
			m, se := MeanSE(e)
			t.Logf("Euler: %.4f (se %.4f)", m, se)
			near(t, "the Dupire price against Euler", calls[j], m, 3*se+0.02)
		}
	}
	near(t, "C at K = 0", calls[0], s0, 1e-12)
}
