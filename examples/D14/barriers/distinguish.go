package barriers

// region gap

// Gap returns how often the test accepts a random function of three variables, and how often it
// accepts the function of a random key with k letters.
func Gap(test func(Table) bool, k int, keyed func(key int) Table) (random, family float64) {
	for f := range 256 {
		if test(Table(f)) {
			random += 1.0 / 256
		}
	}
	for y := range 1 << k {
		if test(keyed(y)) {
			family += 1 / float64(int(1)<<k)
		}
	}
	return random, family
}

// endregion gap

// Keyed returns the table of (x1 + y1)(x2 + y2) + x3 + y3 modulo 2 for the key y1 y2 y3.
func Keyed(key int) Table {
	var f Table
	for i := range 8 {
		z := i ^ key // the letters of z are x1 + y1, x2 + y2 and x3 + y3
		if ((z>>2)&(z>>1)^z)&1 == 1 {
			f |= 1 << i
		}
	}
	return f
}
