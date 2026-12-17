package surface

// This file computes the Christoffel symbols and the Gauss curvature of a surface from its first fundamental
// form alone (G3 Chapter 7, alg:egr-christoffel and alg:egr-brioschi).

// Metric gives the coefficients E, F, G of a first fundamental form at (u, v), with EG - F^2 > 0.
type Metric func(u, v float64) (E, F, G float64)

// Induced returns the metric of the patch x, computed by FirstForm with the step h.
func Induced(x Patch, h float64) Metric {
	return func(u, v float64) (float64, float64, float64) { return FirstForm(x, u, v, h) }
}

// samples holds E, F, G at the nine points (u + i h, v + j h), i, j = -1, 0, 1.
type samples [3][3][3]float64

func sample(m Metric, u, v, h float64) (s samples) {
	for i := -1; i <= 1; i++ {
		for j := -1; j <= 1; j++ {
			E, F, G := m(u+float64(i)*h, v+float64(j)*h)
			s[i+1][j+1] = [3]float64{E, F, G}
		}
	}
	return s
}

// du and dv are central differences of the coefficient c (0 for E, 1 for F, 2 for G).
func (s *samples) du(c int, h float64) float64 { return (s[2][1][c] - s[0][1][c]) / (2 * h) }
func (s *samples) dv(c int, h float64) float64 { return (s[1][2][c] - s[1][0][c]) / (2 * h) }

// region christoffel

// Christoffel returns the symbols Gamma^k_ij at (u, v) as gam[k][i][j], where the index 0 stands for u and
// 1 for v. For each pair i, j it solves the two equations E Gamma^1 + F Gamma^2 = a, F Gamma^1 + G Gamma^2 = b,
// whose right sides a, b are the derivatives of E, F, G, found by central differences with the step h.
func Christoffel(m Metric, u, v, h float64) (gam [2][2][2]float64) {
	s := sample(m, u, v, h)
	E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
	Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
	Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
	rhs := [2][2][2]float64{
		{{Eu / 2, Fu - Ev/2}, {Ev / 2, Gu / 2}},
		{{Ev / 2, Gu / 2}, {Fv - Gu/2, Gv / 2}},
	}
	det := E*G - F*F
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			a, b := rhs[i][j][0], rhs[i][j][1]
			gam[0][i][j] = (G*a - F*b) / det
			gam[1][i][j] = (E*b - F*a) / det
		}
	}
	return gam
}

// endregion

// region brioschi

// BrioschiK returns the Gauss curvature at (u, v) from E, F, G and their first and second derivatives, by
// Brioschi's formula. The derivatives are central differences with the step h, so the error is of order h^2
// plus the rounding error of the second differences, of order eps/h^2.
func BrioschiK(m Metric, u, v, h float64) float64 {
	s := sample(m, u, v, h)
	E, F, G := s[1][1][0], s[1][1][1], s[1][1][2]
	Eu, Fu, Gu := s.du(0, h), s.du(1, h), s.du(2, h)
	Ev, Fv, Gv := s.dv(0, h), s.dv(1, h), s.dv(2, h)
	Evv := (s[1][2][0] - 2*E + s[1][0][0]) / (h * h)
	Guu := (s[2][1][2] - 2*G + s[0][1][2]) / (h * h)
	Fuv := (s[2][2][1] - s[2][0][1] - s[0][2][1] + s[0][0][1]) / (4 * h * h)
	a := det3([3][3]float64{
		{-Evv/2 + Fuv - Guu/2, Eu / 2, Fu - Ev/2},
		{Fv - Gu/2, E, F},
		{Gv / 2, F, G},
	})
	b := det3([3][3]float64{
		{0, Ev / 2, Gu / 2},
		{Ev / 2, E, F},
		{Gu / 2, F, G},
	})
	d := E*G - F*F
	return (a - b) / (d * d)
}

func det3(m [3][3]float64) float64 {
	return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) -
		m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
		m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
}

// endregion
