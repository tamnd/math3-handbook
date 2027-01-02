package quasi

// Poly is a polynomial in q with integer coefficients; Poly[i] is the
// coefficient of q^i.
type Poly []int64

// polyMul returns ab.
func polyMul(a, b Poly) Poly {
	r := make(Poly, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			r[i+j] += x * y
		}
	}
	return r
}

// polyDiv returns a/b when b has constant term 1 and divides a exactly; ok
// is false if the division leaves a remainder.
func polyDiv(a, b Poly) (Poly, bool) {
	a = append(Poly{}, a...)
	if len(a) < len(b) {
		return Poly{0}, allZero(a)
	}
	r := make(Poly, len(a)-len(b)+1)
	for i := range r {
		c := a[i]
		r[i] = c
		for j, y := range b {
			a[i+j] -= c * y
		}
	}
	return r, allZero(a)
}

func allZero(a Poly) bool {
	for _, x := range a {
		if x != 0 {
			return false
		}
	}
	return true
}

// qInt returns [m]_q = 1 + q + ... + q^{m-1}.
func qInt(m int) Poly {
	r := make(Poly, m)
	for i := range r {
		r[i] = 1
	}
	return r
}

// trim removes zero coefficients at the top.
func trim(a Poly) Poly {
	for len(a) > 1 && a[len(a)-1] == 0 {
		a = a[:len(a)-1]
	}
	return a
}

// MajorIndexSum returns Σ q^{maj(T)} over the standard tableaux T of shape
// λ, with maj(T) the sum of the descents of T.
func MajorIndexSum(lam []int) Poly {
	r := Poly{0}
	for _, pos := range StandardTableaux(lam, nil) {
		m := 0
		for _, j := range TableauDes(pos) {
			m += j
		}
		for len(r) <= m {
			r = append(r, 0)
		}
		r[m]++
	}
	return r
}

// HookFormula returns q^{n(λ)} [n]_q! / Π [h(c)]_q, with n(λ) = Σ (i-1)λ_i.
func HookFormula(lam []int) Poly {
	n, nl := 0, 0
	for i, l := range lam {
		n += l
		nl += i * l
	}
	num := Poly{1}
	for m := 1; m <= n; m++ {
		num = polyMul(num, qInt(m))
	}
	for i, l := range lam {
		for j := 0; j < l; j++ {
			arm := l - j - 1
			leg := 0
			for k := i + 1; k < len(lam) && lam[k] > j; k++ {
				leg++
			}
			var ok bool
			num, ok = polyDiv(num, qInt(arm+leg+1))
			if !ok {
				return nil
			}
		}
	}
	return trim(append(make(Poly, nl), num...))
}

// ToF returns the coefficients of f in the basis F_α, by the inversion
// M_α = Σ (-1)^{ℓ(β)-ℓ(α)} F_β over the β that refine α.
func ToF(f QSym) map[string]int64 {
	r := map[string]int64{}
	for k, c := range f {
		a := ParseKey(k)
		for _, b := range Compositions(a.Size()) {
			if subset(a.Set(), b.Set()) {
				s := int64(1)
				if (len(b)-len(a))%2 != 0 {
					s = -1
				}
				r[b.Key()] += s * c
			}
		}
	}
	for k, v := range r {
		if v == 0 {
			delete(r, k)
		}
	}
	return r
}
