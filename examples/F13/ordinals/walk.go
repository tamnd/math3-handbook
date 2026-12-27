package ordinals

// IsSucc tells if a is a successor: its last term is w^0.
func IsSucc(a Code) bool { return len(a) > 0 && len(a[len(a)-1]) == 0 }

// IsLimit tells if a is a limit: it has a last term, and this term is not w^0.
func IsLimit(a Code) bool { return len(a) > 0 && len(a[len(a)-1]) > 0 }

// region walk

// At returns a[n], the n-th member of the fundamental sequence of a limit a (def:onot-fundamental-sequence).
func At(a Code, n int) Code {
	k := len(a) - 1
	front, e := a[:k], a[k] // a = front + w^e
	if IsSucc(e) {
		return join(front, repeat(e[:len(e)-1], n+1))
	}
	return join(front, Pow(At(e, n)))
}

// Step goes one step down with the number n: from b+1 to b, and from a limit a to a[n]. The code 0 has no step, and Step
// returns it again.
func Step(a Code, n int) Code {
	switch {
	case IsSucc(a):
		return a[:len(a)-1]
	case IsLimit(a):
		return At(a, n)
	}
	return a
}

// Walk returns the walk down from a with the number n: a, its step, the next step, and so on to 0. It ends early after
// limit steps, since many walks are too long for any machine.
func Walk(a Code, n, limit int) []Code {
	w := []Code{a}
	for len(a) > 0 && len(w) <= limit {
		a = Step(a, n)
		w = append(w, a)
	}
	return w
}

// endregion

// Reaches tells if the walk down from a with the number n meets b. The steps fall strictly, so the walk is over as soon
// as it is at b or below it. If this takes more than limit steps, the second result is false.
func Reaches(a, b Code, n, limit int) (meets, done bool) {
	for i := 0; Less(b, a); i++ {
		if i == limit {
			return false, false
		}
		a = Step(a, n)
	}
	return Equal(a, b), true
}
