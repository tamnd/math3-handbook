package bounded

// Shift is sh(x, z), the number x without its last |z| digits.
var Shift = Rec(Proj(0, 1), Comp(Half, Proj(2, 3)), Proj(0, 2))

// Add is x + y from the basic functions, as in the text: one recursion on
// w = (2x+1)#(2y+1) that reads x and y from the first digit on.
var Add = func() Fn {
	odd := func(f Fn) Fn { return Comp(Succ, Comp(Double, f)) }
	// The arguments of the step are x, y, w, z and the value v for z/2.
	u := Comp(Shift, Proj(2, 5), Proj(3, 5))
	digit := func(i int) Fn { return Comp(Last, Comp(Shift, Proj(i, 5), u)) }
	step := plusDigit(digit(1), plusDigit(digit(0), Comp(Double, Proj(4, 5))))
	a := Rec(Zero(3), step, Proj(2, 4))
	x, y := Proj(0, 2), Proj(1, 2)
	w := Comp(Smash, odd(x), odd(y))
	return Comp(a, x, y, w, w)
}()

// plusDigit is v + i for a digit i.
func plusDigit(i, v Fn) Fn { return Comp(Choice, i, v, Comp(Succ, v)) }

// BaseThree reads the binary digits of z as digits in base 3, if the bound
// never acts.
func BaseThree(bound Fn) Fn {
	z, v := Proj(0, 2), Proj(1, 2)
	triple := Comp(Add, Comp(Double, v), v)
	return Rec(Zero(0), plusDigit(Comp(Last, z), triple), bound)
}
