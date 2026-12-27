package ordinals

// region add

// Add returns the ordinary sum a + b: the terms of a that are smaller than the first term of b vanish.
func Add(a, b Code) Code {
	if len(b) == 0 {
		return a
	}
	k := len(a)
	for k > 0 && Less(a[k-1], b[0]) {
		k--
	}
	return join(a[:k], b)
}

// Oplus returns the natural sum of a and b: the terms of both, sorted (def:onot-natural-sum).
func Oplus(a, b Code) Code {
	s := make(Code, 0, len(a)+len(b))
	for len(a) > 0 && len(b) > 0 {
		if Less(a[0], b[0]) {
			s, b = append(s, b[0]), b[1:]
		} else {
			s, a = append(s, a[0]), a[1:]
		}
	}
	return append(append(s, a...), b...)
}

// Mul returns the ordinary product of a and b.
func Mul(a, b Code) Code {
	s := Code{}
	for _, e := range b {
		switch {
		case len(a) == 0: // 0 times w^e is 0
		case len(e) == 0: // the term 1 of b gives one more copy of a
			s = Add(s, a)
		default: // a times w^e is w^(a_1 + e)
			s = Add(s, Pow(Add(a[0], e)))
		}
	}
	return s
}

// Exp2 returns 2^a.
func Exp2(a Code) Code {
	e, n := Code{}, 1 // 2^a = w^e times n
	for _, x := range a {
		switch k, ok := x.AsNat(); {
		case ok && k == 0: // 2^1
			n *= 2
		case ok: // 2^(w^k) = w^(w^(k-1))
			e = append(e, Nat(k-1))
		default: // 2^(w^x) = w^(w^x)
			e = append(e, x)
		}
	}
	return repeat(e, n)
}

// endregion

// Otimes returns the natural product of a and b: each term w^x of a with each term w^y of b gives the term w^(x (+) y).
func Otimes(a, b Code) Code {
	s := Code{}
	for _, x := range a {
		for _, y := range b {
			s = Oplus(s, Pow(Oplus(x, y)))
		}
	}
	return s
}

// join returns a new list with the terms of a and then those of b.
func join(a, b Code) Code {
	return append(append(make(Code, 0, len(a)+len(b)), a...), b...)
}
