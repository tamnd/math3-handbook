package sampling

import "math"

// Round returns the multiple of step that is nearest to x. A value half way
// between two multiples goes up.
func Round(x, step float64) float64 {
	return step * math.Floor(x/step+0.5)
}

// SNR returns the ratio of the power of x to the power of the error of
// rounding, in decibels.
func SNR(x []float64, step float64) float64 {
	var p, e float64
	for _, v := range x {
		d := Round(v, step) - v
		p += v * v
		e += d * d
	}
	return 10 * math.Log10(p/e)
}

// Resample changes the rate of x by the factor up/down: it puts up-1 zeros
// after each sample, filters with taps h, and keeps each down-th value. The
// centre of h is the output time 0.
func Resample(x, h []float64, up, down int) []float64 {
	c := len(h) / 2
	y := make([]float64, 0, len(x)*up/down+1)
	for m := 0; m < len(x)*up; m += down {
		s := 0.0
		for k, a := range h {
			i := m + c - k
			if i >= 0 && i%up == 0 && i/up < len(x) {
				s += a * x[i/up]
			}
		}
		y = append(y, s)
	}
	return y
}
