package ce

// This file is the proof of the recursion theorem in a model in which a
// program is a Go value and the s-m-n theorem is the building of a
// closure. A Val is a number or a program; a program is a name and a
// partial function of one argument, which spends a unit of fuel at each
// call and fails when the fuel runs out.

// A Val is an int or a *Prog.
type Val any

// Prog is a program of the model.
type Prog struct {
	Name string
	Run  func(x Val, fuel *int) (Val, bool)
}

// Call runs p on x with the given fuel.
func (p *Prog) Call(x Val, fuel *int) (Val, bool) {
	if *fuel <= 0 {
		return nil, false
	}
	*fuel--
	return p.Run(x, fuel)
}

// Diag is the program d(x) of the proof: on y it runs x on x, and if that
// gives a program z, it runs z on y. So phi_d(x) = phi_(phi_x(x)).
func Diag(x *Prog) *Prog {
	return &Prog{Name: "d(" + x.Name + ")", Run: func(y Val, fuel *int) (Val, bool) {
		z, ok := x.Call(x, fuel)
		if !ok {
			return nil, false
		}
		zp, isProg := z.(*Prog)
		if !isProg {
			return nil, false
		}
		return zp.Call(y, fuel)
	}}
}

// FixedPoint returns e = d(v) with v the program x -> f(d(x)), so that e
// on y computes f(e) on y (alg:cenum-fixed-point).
func FixedPoint(f func(*Prog) *Prog) *Prog {
	// region fixed
	v := &Prog{Name: "v", Run: func(x Val, fuel *int) (Val, bool) {
		xp, isProg := x.(*Prog)
		if !isProg {
			return nil, false
		}
		return f(Diag(xp)), true
	}}
	return Diag(v)
	// endregion fixed
}
