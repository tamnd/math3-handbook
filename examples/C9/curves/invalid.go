package curves

// region invalid

// Receiver holds a secret k and answers each point Q with kQ, computed by
// the formulas of Curve.Add, which use A but not B. With Check set it first
// rejects O and every point that is not on E, as in the partial public key
// validation of SP 800-186, Appendix D.1.1.1.
type Receiver struct {
	E     Curve
	k     int64
	Check bool
}

// Answer returns kQ and true, or O and false when the check rejects Q.
func (r Receiver) Answer(Q Point) (Point, bool) {
	if r.Check && (Q.Inf || !r.E.On(Q)) {
		return O, false
	}
	R, _ := r.E.Mul(r.k, Q)
	return R, true
}

// SmallPoint returns the least b' != E.B with 4A^3 + 27b'^2 != 0 for which
// y^2 = x^3 + Ax + b' has a number of points divisible by the prime l, and
// the point of order l with the least x, and of the two with this x the one
// with the least y.
func (E Curve) SmallPoint(l int64) (int64, Point) {
	p := E.M
	for b := int64(0); b < p; b++ {
		if b == E.B || Mod(4*E.A*E.A%p*E.A+27*b*b, p) == 0 {
			continue
		}
		F := Curve{E.A, b, p}
		if F.Count()%l != 0 {
			continue
		}
		for _, Q := range F.Points() {
			if R, _ := F.Mul(l, Q); R.Inf {
				if 2*Q.Y > p {
					Q = F.Neg(Q)
				}
				return b, Q
			}
		}
	}
	return 0, O
}

// InvalidCurveAttack finds the secret of r from points of the prime orders
// ls, whose product must be at least the order n of G. For each l it sends
// one point Q of order l and finds k mod l by a search among 0, Q, 2Q, ...
// It joins the residues by the Chinese remainder theorem and checks the
// result against the public key K = kG. It returns the key, the number of
// points sent, and false if the receiver rejected a point.
func InvalidCurveAttack(r Receiver, n int64, G, K Point, ls []int64) (int64, int, bool) {
	F := Curve{r.E.A, 0, r.E.M}
	x, m := int64(0), int64(1) // k = x mod m
	for i, l := range ls {
		b, Q := r.E.SmallPoint(l)
		F.B = b
		R, ok := r.Answer(Q)
		if !ok {
			return 0, i + 1, false
		}
		j, S := int64(0), O
		for S != R {
			S, _ = F.Add(S, Q)
			j++
		}
		// Join x mod m with j mod l.
		for x%l != j%l {
			x += m
		}
		m *= l
	}
	for k := x; k < n; k += m {
		if P, _ := r.E.Mul(k, G); P == K {
			return k, len(ls), true
		}
	}
	return 0, len(ls), false
}

// endregion invalid
