package fragments

func atom(pred string, args ...*Term) Line { return Line{Pred: pred, Args: args} }

func exists(x string, f Line) Line { f.Q, f.X = 'E', x; return f }

// region power

// Power is the derivation of "there is a w with P(x, w)" in the text. The
// end of start is the sequent of line 6, and that of chain the one of line 4.
func Power(x *Term) *Proof {
	y, v := V("y"), V("v")
	some := func(x *Term) Line { return exists("w", atom("P", x, V("w"))) }
	step := Fact(atom("P", y, v).Not(), atom("P", Fn("S", y), Fn("+", v, v)))
	step = Exists(step, some(Fn("S", y)), Fn("+", v, v))
	step = Forall(step, some(y).Not(), "v")
	chain := Induct(step, some(y), "y", x)
	start := Exists(Fact(atom("P", N(0), N(1))), some(N(0)), N(1))
	return CutOn(start, chain, some(N(0)))
}

// endregion

// Third is a derivation of "there is a w with 3w <= x < 3w + 3". The step has
// two cases: the quotient stays, or it grows by one.
func Third(x *Term) *Proof {
	y, v := V("y"), V("v")
	some := func(x *Term) Line { return exists("w", atom("D", x, V("w"))) }
	fits := atom("less", Fn("S", y), Fn("*", N(3), Fn("S", v)))
	old, next := atom("D", y, v).Not(), some(Fn("S", y))
	stay := Exists(Fact(old, fits.Not(), atom("D", Fn("S", y), v)), next, v)
	grow := Exists(Fact(old, fits, atom("D", Fn("S", y), Fn("S", v))), next, Fn("S", v))
	step := Forall(CutOn(grow, stay, fits), some(y).Not(), "v")
	start := Exists(Fact(atom("D", N(0), N(0))), some(N(0)), N(0))
	return CutOn(start, Induct(step, some(y), "y", x), some(N(0)))
}
