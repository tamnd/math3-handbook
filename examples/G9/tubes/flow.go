package tubes

import "math"

// Moving is a circle in the plane whose centre and radius depend on the time.
type Moving struct {
	Centre func(t float64) (c, dc Vec)
	Radius func(t float64) (r, dr float64)
}

// step is smooth, 0 for s <= 0 and 1 for s >= 1.
func step(s float64) float64 {
	if s <= 0 {
		return 0
	}
	if s >= 1 {
		return 1
	}
	a, b := math.Exp(-1/s), math.Exp(-1/(1-s))
	return a / (a + b)
}

// region flow

// Field is the velocity of the moving circle, extended to the plane. The
// extension is the scaling around the centre near the circle, and it is zero
// at the distances from the centre outside [r/2, 3r/2].
func (m Moving) Field(y Vec, t float64) Vec {
	c, dc := m.Centre(t)
	r, dr := m.Radius(t)
	w := y.Sub(c)
	cut := 1 - step(4*math.Abs(w.Norm()/r-1)-1)
	return Vec{}.Add(cut, dc.Add(dr/r, w))
}

// Flow moves the point y from the time a to the time b with n steps of the
// method of Runge and Kutta. Its inverse is the flow from b to a.
func (m Moving) Flow(y Vec, a, b float64, n int) Vec {
	h := (b - a) / float64(n)
	for i := 0; i < n; i++ {
		t := a + float64(i)*h
		k1 := m.Field(y, t)
		k2 := m.Field(y.Add(h/2, k1), t+h/2)
		k3 := m.Field(y.Add(h/2, k2), t+h/2)
		k4 := m.Field(y.Add(h, k3), t+h)
		y = y.Add(h/6, k1).Add(h/3, k2).Add(h/3, k3).Add(h/6, k4)
	}
	return y
}

// endregion

// Example moves the unit circle around the origin to the circle of radius
// 1/2 around (3, 1). All fields have their support in the ball of radius 4.
var Example = Moving{
	Centre: func(t float64) (c, dc Vec) { return Vec{3 * t, t}, Vec{3, 1} },
	Radius: func(t float64) (r, dr float64) { return 1 - t/2, -0.5 },
}
