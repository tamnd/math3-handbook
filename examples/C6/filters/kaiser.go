// Package filters has the programs of Chapter 4 of C6: the ideal low-pass filter with its taps cut, the design with
// the window of Kaiser, the design by least squares, the exchange method for the smallest largest error, the best
// finite filter against noise, and the filter that learns by the least mean squares method.
//
// A symmetric filter with M + 1 taps, M even, has the response e^{−iωM/2} A(ω) with a real amplitude A.
package filters

import "math"

// IdealTaps returns the taps sin(wc(n − M/2)) / (π(n − M/2)) for n = 0, ..., M of the ideal low-pass filter with the
// cutoff wc, moved by M/2 and cut to M + 1 taps.
func IdealTaps(M int, wc float64) []float64 {
	h := make([]float64, M+1)
	for n := range h {
		t := float64(n) - float64(M)/2
		if t == 0 {
			h[n] = wc / math.Pi
		} else {
			h[n] = math.Sin(wc*t) / (math.Pi * t)
		}
	}
	return h
}

// besselI0 returns I0(x), the sum of ((x/2)^k / k!)².
func besselI0(x float64) float64 {
	s, t := 1.0, 1.0
	for k := 1; t > 1e-17*s; k++ {
		t *= x / 2 / float64(k) * x / 2 / float64(k)
		s += t
	}
	return s
}

// KaiserRule returns the shape beta and the number M from the attenuation A in decibels and the width dw of the
// transition band. The filter has M + 1 taps.
func KaiserRule(A, dw float64) (beta float64, M int) {
	// region rule
	switch {
	case A > 50:
		beta = 0.1102 * (A - 8.7)
	case A >= 21:
		beta = 0.5842*math.Pow(A-21, 0.4) + 0.07886*(A-21)
	}
	M = int(math.Ceil((A - 8) / (2.285 * dw)))
	return beta, M
	// endregion
}

// KaiserWindow returns the values I0(beta √(1 − (2n/M − 1)²)) / I0(beta) for n = 0, ..., M.
func KaiserWindow(M int, beta float64) []float64 {
	w := make([]float64, M+1)
	for n := range w {
		t := 2*float64(n)/float64(M) - 1
		w[n] = besselI0(beta*math.Sqrt(1-t*t)) / besselI0(beta)
	}
	return w
}

// KaiserLowpass designs a low-pass filter for the passband [0, wp], the stopband [ws, π] and the attenuation A.
func KaiserLowpass(wp, ws, A float64) []float64 {
	beta, M := KaiserRule(A, ws-wp)
	h, w := IdealTaps(M, (wp+ws)/2), KaiserWindow(M, beta)
	for n := range h {
		h[n] *= w[n]
	}
	return h
}

// Amplitude returns A(w) = Σ h[n] cos((n − M/2)w) for symmetric taps h.
func Amplitude(h []float64, w float64) float64 {
	s, c := 0.0, float64(len(h)-1)/2
	for n, v := range h {
		s += v * math.Cos((float64(n)-c)*w)
	}
	return s
}

// Band is a closed interval [A, B] of frequencies with the wanted amplitude Want and the weight Weight there.
type Band struct{ A, B, Want, Weight float64 }

// Errors returns the largest |A(w) − Want| on each band, from points about π/20000 apart.
func Errors(h []float64, bands []Band) []float64 {
	e := make([]float64, len(bands))
	for i, b := range bands {
		m := int(math.Ceil((b.B - b.A) / math.Pi * 20000))
		for j := 0; j <= m; j++ {
			w := b.A + (b.B-b.A)*float64(j)/float64(m)
			e[i] = math.Max(e[i], math.Abs(Amplitude(h, w)-b.Want))
		}
	}
	return e
}
