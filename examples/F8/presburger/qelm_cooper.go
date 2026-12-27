package presburger

// lcm returns the least common multiple of two positive numbers.
func lcm(a, b int64) int64 {
	x, y := a, b
	for y != 0 {
		x, y = y, x%y
	}
	return mul(a/x, b)
}

// Normal does steps 1 and 2 of the algorithm for a formula f without
// quantifiers: in the result x has only the coefficients 1 and -1, and only 1
// in a divisibility. It has a solution x if and only if f has one.
func Normal(x string, f Formula) Formula {
	l := int64(1)
	f.mapAtoms(func(a Formula) Formula {
		if k := a.T.C[x]; k != 0 {
			l = lcm(l, abs(k))
		}
		return a
	})
	g := f.mapAtoms(func(a Formula) Formula {
		k := a.T.C[x]
		if k == 0 {
			return a
		}
		j := l / abs(k)
		if a.Op != Pos {
			a.N = mul(a.N, j)
			j = l / k
		}
		a.T = a.T.Times(j)
		a.T.C[x] /= l
		return a
	})
	return All(g, Divides(l, Var(x)))
}

// Points returns the number Delta and the lower bounds B of a normal formula.
func Points(x string, f Formula) (delta int64, lower []Term) {
	delta = 1
	seen := map[string]bool{}
	f.mapAtoms(func(a Formula) Formula {
		switch {
		case a.T.C[x] == 0:
		case a.Op != Pos:
			delta = lcm(delta, a.N)
		case a.T.C[x] == 1: // 0 < x + s says -s < x
			b := Var(x).Minus(a.T)
			if !seen[b.String()] {
				seen[b.String()] = true
				lower = append(lower, b)
			}
		}
		return a
	})
	return delta, lower
}

// Far returns the formula for a normal f and an x far below all bounds.
func Far(x string, f Formula) Formula {
	return f.mapAtoms(func(a Formula) Formula {
		if a.Op == Pos && a.T.C[x] != 0 {
			return truth(a.T.C[x] < 0)
		}
		return a
	})
}

// Cooper returns a formula without quantifiers that is equivalent to "there
// is an x with f", for a formula f without quantifiers.
func Cooper(x string, f Formula) Formula {
	if !f.Has(x) {
		return f
	}
	// region cooper
	f = Normal(x, f)
	delta, lower := Points(x, f)
	far := Far(x, f)
	var parts []Formula
	for r := int64(1); r <= delta; r++ {
		parts = append(parts, far.Sub(x, Num(r)))
		for _, b := range lower {
			parts = append(parts, f.Sub(x, b.Plus(Num(r))))
		}
	}
	return Any(parts...)
	// endregion
}

// project removes "there is an x" from f. It treats the parts of a
// disjunction one by one, and it takes the parts without x out of a
// conjunction. If the rest says x = t, it puts t in the place of x.
func project(x string, f Formula) Formula {
	switch f.Op {
	case Or:
		parts := make([]Formula, len(f.Args))
		for i, g := range f.Args {
			parts[i] = project(x, g)
		}
		return Any(parts...)
	case And:
		var with, without []Formula
		for _, g := range f.Args {
			if g.Has(x) {
				with = append(with, g)
			} else {
				without = append(without, g)
			}
		}
		g := All(with...)
		n := Normal(x, g)
		if t, ok := value(x, n); ok {
			g = n.Sub(x, t)
		} else {
			g = Cooper(x, g)
		}
		return All(append(without, g)...)
	}
	return Cooper(x, f)
}

// value looks in a normal conjunction f for two parts t < x+1 and x < t+1.
func value(x string, f Formula) (t Term, ok bool) {
	if f.Op != And {
		return t, false
	}
	upper := map[string]bool{}
	for _, g := range f.Args {
		if g.Op == Pos && g.T.C[x] == -1 {
			upper[g.T.Plus(Var(x)).String()] = true
		}
	}
	for _, g := range f.Args {
		if g.Op == Pos && g.T.C[x] == 1 {
			// 0 < x+s says b < x with b = -s, and x < b+2 leaves x = b+1.
			b := Var(x).Minus(g.T)
			if upper[b.Plus(Num(2)).String()] {
				return b.Plus(Num(1)), true
			}
		}
	}
	return t, false
}

// Eliminate returns a formula without quantifiers that is equivalent to f.
func Eliminate(f Formula) Formula {
	switch f.Op {
	case And, Or:
		args := make([]Formula, len(f.Args))
		for i, g := range f.Args {
			args[i] = Eliminate(g)
		}
		return join(f.Op, args)
	case Neg:
		return Not(Eliminate(f.Args[0]))
	case Ex:
		return project(f.X, Eliminate(f.Args[0]))
	}
	return f
}

// Decide says if a sentence is true in the integers.
func Decide(f Formula) bool {
	g := Eliminate(f)
	if g.Op != Top && g.Op != Bot {
		panic("presburger: the formula has a free variable")
	}
	return g.Op == Top
}

// Combination returns the formula that c is a sum of multiples of the numbers
// in a with nonnegative integer factors.
func Combination(c Term, a ...int64) Formula {
	vars := []string{"x", "y", "z", "u", "v", "w"}[:len(a)]
	sum := Num(0)
	var parts []Formula
	for i, v := range vars {
		sum = sum.Plus(Var(v).Times(a[i]))
		parts = append(parts, AtMost(Num(0), Var(v)))
	}
	f := All(append(parts, Equal(sum, c))...)
	for _, v := range vars {
		f = Exists(v, f)
	}
	return f
}
