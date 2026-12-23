// Package transversality counts the crossings of two closed curves in the
// plane and certifies the count, for Chapter 2 of volume G9.
package transversality

import "math"

// Trig is the function of t with period 1 that has the coefficient Cos[k] at
// cos(2 pi k t) and the coefficient Sin[k] at sin(2 pi k t).
type Trig struct{ Cos, Sin []float64 }

// Curve is a closed curve in the plane with the parameter t in [0, 1].
type Curve [2]Trig

// At encloses the values and the derivatives of the two components of c on
// the interval t.
func (c Curve) At(t Interval) (value, slope [2]Interval) {
	n := 0
	for _, f := range c {
		n = max(n, len(f.Cos), len(f.Sin))
	}
	for k := 0; k < n; k++ {
		cos, sin := cosSin(k, t)
		w := twoPi.Mul(Point(float64(k)))
		dcos, dsin := w.Mul(sin).Neg(), w.Mul(cos)
		for i, f := range c {
			if k < len(f.Cos) {
				a := Point(f.Cos[k])
				value[i] = value[i].Add(a.Mul(cos))
				slope[i] = slope[i].Add(a.Mul(dcos))
			}
			if k < len(f.Sin) {
				b := Point(f.Sin[k])
				value[i] = value[i].Add(b.Mul(sin))
				slope[i] = slope[i].Add(b.Mul(dsin))
			}
		}
	}
	return value, slope
}

// Box is a product of two intervals of parameters.
type Box [2]Interval

// Pair is the map F(s, t) = P(s) - Q(t). Mu bounds a push: the certificate
// holds for each pair of curves whose map differs from F by at most Mu in
// each component and in each partial derivative.
type Pair struct {
	P, Q Curve
	Mu   float64
}

// at encloses F and DF on the box b, for all pairs within Mu.
func (p Pair) at(b Box) (value [2]Interval, slope [2][2]Interval) {
	x, dx := p.P.At(b[0])
	y, dy := p.Q.At(b[1])
	for i := range value {
		value[i] = x[i].Sub(y[i]).Widen(p.Mu)
		slope[i] = [2]Interval{dx[i].Widen(p.Mu), dy[i].Neg().Widen(p.Mu)}
	}
	return value, slope
}

// region krawczyk

// krawczyk encloses c - Y F(c) + (I - Y DF(b)) (b - c), where c is the centre
// of b and Y is an approximate inverse of the middle points of DF(b).
func (p Pair) krawczyk(b Box) (k Box, ok bool) {
	c := Box{Point(b[0].Mid()), Point(b[1].Mid())}
	f, _ := p.at(c)
	_, d := p.at(b)
	y, ok := inverse(d)
	if !ok {
		return b, false
	}
	for i := range k {
		k[i] = c[i]
		for j := range b {
			// e is the entry (i, j) of I - Y DF(b).
			e := Point(0)
			if i == j {
				e = Point(1)
			}
			for l := range f {
				e = e.Sub(Point(y[i][l]).Mul(d[l][j]))
			}
			k[i] = k[i].Sub(Point(y[i][j]).Mul(f[j]))
			k[i] = k[i].Add(e.Mul(b[j].Sub(c[j])))
		}
	}
	return k, true
}

// endregion

// inverse returns an approximate inverse of the matrix of the middle points.
func inverse(d [2][2]Interval) (y [2][2]float64, ok bool) {
	a, b, c, e := d[0][0].Mid(), d[0][1].Mid(), d[1][0].Mid(), d[1][1].Mid()
	det := a*e - b*c
	if math.Abs(det) < 1e-9 {
		return y, false
	}
	return [2][2]float64{{e / det, -b / det}, {-c / det, a / det}}, true
}
