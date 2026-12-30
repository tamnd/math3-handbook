package rng

import "math"

// region gamma
// Gamma samples the gamma law with shape a > 0 and scale 1 by the method of
// Marsaglia and Tsang (2000). For a >= 1 it proposes z standard normal,
// sets w = 1 + c z with d = a - 1/3 and c = 1/sqrt(9 d), and accepts
// x = d w^3 when w > 0 and log U <= z^2/2 + d - d w^3 + d log(w^3).
// For a < 1 it returns Gamma(a + 1) times U^(1/a). It also returns the
// number of rounds, so the tests can measure the acceptance.
func Gamma(s Source, a float64) (float64, int) {
	if a < 1 {
		y, rounds := Gamma(s, a+1)
		return y * math.Pow(UniformPos(s), 1/a), rounds
	}
	d := a - 1.0/3
	c := 1 / math.Sqrt(9*d)
	rounds := 0
	for {
		rounds++
		z := Zig128.Normal(s)
		w := 1 + c*z
		if w <= 0 {
			continue
		}
		w3 := w * w * w
		if math.Log(UniformPos(s)) <= z*z/2+d-d*w3+d*math.Log(w3) {
			return d * w3, rounds
		}
	}
}

// endregion

// GammaAcceptance computes the acceptance probability of Gamma for a >= 1:
// the integral of exp(t(z)) over the z with w = 1 + c z > 0, divided by
// sqrt(2 pi), where t(z) = 3 d log w - d w^3 + d. It uses the midpoint rule
// with step h on that interval, cut at |z| <= 40.
func GammaAcceptance(a, h float64) float64 {
	d := a - 1.0/3
	c := 1 / math.Sqrt(9*d)
	lo := math.Max(-1/c, -40)
	sum := 0.0
	for z := lo + h/2; z < 40; z += h { // midpoint rule
		w := 1 + c*z
		if w <= 0 {
			continue
		}
		sum += math.Exp(3*d*math.Log(w) - d*w*w*w + d)
	}
	return sum * h / math.Sqrt(2*math.Pi)
}
