package rng

import "math"

// HalfNormalM is the constant of the exponential envelope of the
// half-normal density: 2 e^(1/2) (2 pi)^(-1/2) = 1.3155.
var HalfNormalM = 2 * math.Exp(0.5) / math.Sqrt(2*math.Pi)

// region squeeze
// HalfNormalSqueeze samples the half-normal law by rejection from the
// exponential law. A proposal y is accepted when V <= exp(-(y-1)^2/2).
// The squeeze 1 - (y-1)^2/2 <= exp(-(y-1)^2/2) accepts most proposals
// without the exponential. It returns the sample, the number of rounds and
// the number of evaluations of the exponential.
func HalfNormalSqueeze(s Source) (x float64, rounds, evals int) {
	for {
		rounds++
		y := Exponential(s)
		v := Uniform(s)
		t := (y - 1) * (y - 1) / 2
		if v <= 1-t {
			return y, rounds, evals
		}
		evals++
		if v <= math.Exp(-t) {
			return y, rounds, evals
		}
	}
}

// endregion

// LogConcave samples a log-concave density f on R with the mode m and the
// value fm = f(m), by rejection from the envelope
// fm min(1, exp(1 - fm |x - m|)), whose integral is 4. It returns the
// sample and the number of rounds.
func LogConcave(s Source, f func(float64) float64, m, fm float64) (float64, int) {
	rounds := 0
	for {
		rounds++
		var y, env float64
		if Uniform(s) < 0.5 { // the flat part, mass 2
			y = (2*Uniform(s) - 1) / fm
			env = fm
		} else { // the two tails, mass 2
			e := Exponential(s)
			y = (1 + e) / fm
			if Uniform(s) < 0.5 {
				y = -y
			}
			env = fm * math.Exp(-e)
		}
		x := m + y
		if Uniform(s)*env <= f(x) {
			return x, rounds
		}
	}
}
