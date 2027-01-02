package competition

import "math"

func sqrt(x float64) float64 { return math.Sqrt(x) }
func ln(x float64) float64   { return math.Log(x) }

// Rosenzweig returns the field of x' = x(1 - x/K) - m x y/(1 + x), y' = y(m x/(1 + x) - d).
func Rosenzweig(k, m, d float64) Field {
	return func(x, dx []float64) {
		g := m * x[0] / (1 + x[0])
		dx[0] = x[0]*(1-x[0]/k) - g*x[1]
		dx[1] = x[1] * (g - d)
	}
}

// region breakeven
// BreakEven returns the prey level xh = d/(m - d) at which the predator neither grows nor
// declines, the predator level yh = (1 - xh/K)(1 + xh)/m of the inner equilibrium, and
// the trace of the Jacobian matrix there.
func BreakEven(k, m, d float64) (xh, yh, trace float64) {
	xh = d / (m - d)
	yh = (1 - xh/k) * (1 + xh) / m
	trace = xh * (k - 1 - 2*xh) / (k * (1 + xh))
	return xh, yh, trace
}

// endregion

// region dulac
// DulacDiv returns the divergence of psi f for the Dulac function
// psi = (1 + x) y^g / x with g = (4 xh - K + 1)/(K (m - d)) - 1, at the point (x, y).
func DulacDiv(k, m, d, x, y float64) float64 {
	xh := d / (m - d)
	g := (4*xh-k+1)/(k*(m-d)) - 1
	b := (1 + x) * math.Pow(y, g) / x
	h := -2*sq(x-xh) + xh*(k-1-2*xh)
	return b * h / (k * (1 + x))
}

// endregion

// DulacDivNumeric returns the divergence of psi f by central differences, as a check of DulacDiv.
func DulacDivNumeric(k, m, d, x, y float64) float64 {
	xh := d / (m - d)
	g := (4*xh-k+1)/(k*(m-d)) - 1
	f := Rosenzweig(k, m, d)
	bf := func(x, y float64) (float64, float64) {
		dx := make([]float64, 2)
		f([]float64{x, y}, dx)
		b := (1 + x) * math.Pow(y, g) / x
		return b * dx[0], b * dx[1]
	}
	e := 1e-5
	p1, _ := bf(x+e, y)
	p0, _ := bf(x-e, y)
	_, q1 := bf(x, y+e)
	_, q0 := bf(x, y-e)
	return (p1-p0)/(2*e) + (q1-q0)/(2*e)
}

// Cycle follows the solution of the predator model from (x0, y0) for the time t0, and then
// measures the period of the motion as the time between two upward crossings of the line
// x = xh with y < yh. It also returns the least and the largest prey size on the last turn.
func Cycle(k, m, d, x0, y0, t0, h float64) (period, xmin, xmax float64) {
	f := Rosenzweig(k, m, d)
	xh, yh, _ := BreakEven(k, m, d)
	x := []float64{x0, y0}
	for range int(t0 / h) {
		Step(f, x, h)
	}
	var times []float64
	t := 0.0
	xmin, xmax = math.Inf(1), math.Inf(-1)
	for len(times) < 3 && t < 1e4 {
		prev := x[0]
		Step(f, x, h)
		t += h
		if len(times) == 2 {
			xmin, xmax = math.Min(xmin, x[0]), math.Max(xmax, x[0])
		}
		if prev < xh && x[0] >= xh && x[1] < yh {
			// linear interpolation of the crossing time
			times = append(times, t-h*(x[0]-xh)/(x[0]-prev))
		}
	}
	return times[2] - times[1], xmin, xmax
}
