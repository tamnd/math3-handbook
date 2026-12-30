package competition

// region chemostat
// Chemostat returns the field of the chemostat with the dilution rate q, the supply level 1
// and two species with the uptake rates b1 and b2, that is R' = q(1 - R) - R (b1 x1 + b2 x2)
// and x_i' = x_i (b_i R - q).
// The state is (R, x1, x2). The break-even level of species i is q/b_i.
func Chemostat(q, b1, b2 float64) Field {
	return func(z, dz []float64) {
		r, x1, x2 := z[0], z[1], z[2]
		dz[0] = q*(1-r) - r*(b1*x1+b2*x2)
		dz[1] = x1 * (b1*r - q)
		dz[2] = x2 * (b2*r - q)
	}
}

// endregion
