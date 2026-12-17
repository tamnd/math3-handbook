package tm

// The machines of the text. Each takes its input from position 0 with the
// head on position 0, and the rows are those of the tables in the text.

// Succ adds 1 to a number written in binary (prop:turm-binary-successor).
// It walks right to the end of the input, adds 1 from the right with a
// carry, and walks back to the first symbol.
func Succ() *Machine {
	return New("Succ", "right", "h",
		"right 0 0 R right",
		"right 1 1 R right",
		"right _ _ L carry",
		"carry 1 0 L carry",
		"carry 0 1 L back",
		"carry _ 1 L back",
		"back 0 0 L back",
		"back 1 1 L back",
		"back _ _ R h",
	)
}

// Add adds two numbers in unary: on 1^x _ 1^y it leaves 1^(x+y). It fills
// the gap, walks to the end, erases the last 1 and walks back.
func Add() *Machine {
	return New("Add", "q0", "h",
		"q0 1 1 R q0",
		"q0 _ 1 R q1",
		"q1 1 1 R q1",
		"q1 _ _ L q2",
		"q2 1 _ L q3",
		"q3 1 1 L q3",
		"q3 _ _ R h",
	)
}

// Erase erases its input over {0, 1} and halts on a blank tape.
func Erase() *Machine {
	return New("Erase", "q0", "h",
		"q0 0 _ R q0",
		"q0 1 _ R q0",
		"q0 _ _ R h",
	)
}

// Copy turns w over {0, 1} into w _ w. It marks the next symbol of w by X or
// Y, carries it to the end of the copy, writes it, and walks back to the
// mark, which it restores.
func Copy() *Machine {
	return New("Copy", "q0", "h",
		"q0 0 X R c0",
		"q0 1 Y R c1",
		"q0 _ _ L e",
		"c0 0 0 R c0",
		"c0 1 1 R c0",
		"c0 _ _ R d0",
		"d0 0 0 R d0",
		"d0 1 1 R d0",
		"d0 _ 0 L b",
		"c1 0 0 R c1",
		"c1 1 1 R c1",
		"c1 _ _ R d1",
		"d1 0 0 R d1",
		"d1 1 1 R d1",
		"d1 _ 1 L b",
		"b 0 0 L b",
		"b 1 1 L b",
		"b _ _ L a",
		"a 0 0 L a",
		"a 1 1 L a",
		"a X 0 R q0",
		"a Y 1 R q0",
		"e 0 0 L e",
		"e 1 1 L e",
		"e _ _ R h",
	)
}

// Pal decides the palindromes over {0, 1} (prop:turm-palindromes): it
// erases the first symbol, remembers it in its state, walks to the last
// symbol and compares. It halts with 1 on a palindrome and 0 otherwise, the
// rest of the tape blank.
func Pal() *Machine {
	return New("Pal", "q0", "h",
		"q0 0 _ R r0",
		"q0 1 _ R r1",
		"q0 _ 1 L f",
		"r0 0 0 R r0",
		"r0 1 1 R r0",
		"r0 _ _ L t0",
		"r1 0 0 R r1",
		"r1 1 1 R r1",
		"r1 _ _ L t1",
		"t0 0 _ L b",
		"t0 1 _ L x",
		"t0 _ 1 L f",
		"t1 1 _ L b",
		"t1 0 _ L x",
		"t1 _ 1 L f",
		"b 0 0 L b",
		"b 1 1 L b",
		"b _ _ R q0",
		"x 0 _ L x",
		"x 1 _ L x",
		"x _ 0 L f",
		"f _ _ R h",
	)
}

// AnBn decides the words a^n b^n, n >= 0, over {a, b}, with output 1 or 0
// as Pal does. It erases an a at the left and a b at the right in each
// round.
func AnBn() *Machine {
	return New("AnBn", "q0", "h",
		"q0 a _ R r",
		"q0 b _ R y",
		"q0 _ 1 L f",
		"r a a R r",
		"r b b R r",
		"r _ _ L t",
		"t b _ L k",
		"t a _ L x",
		"t _ _ L x",
		"k a a L k",
		"k b b L k",
		"k _ _ R q0",
		"x a _ L x",
		"x b _ L x",
		"x _ 0 L f",
		"y a _ R y",
		"y b _ R y",
		"y _ 0 L f",
		"f _ _ R h",
	)
}

// Champion2 is the busy beaver with two states: 4 ones in 6 steps.
func Champion2() *Machine {
	return New("BB2", "A", "H",
		"A _ 1 R B",
		"A 1 1 L B",
		"B _ 1 L A",
		"B 1 1 R H",
	)
}
