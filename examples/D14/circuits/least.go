package circuits

// Table is the truth table of a function of three variables. The bit 4a+2b+c is the value at
// (a, b, c).
type Table uint8

// The variables as functions of three variables.
const (
	X1 Table = 0b11110000
	X2 Table = 0b11001100
	X3 Table = 0b10101010
)

// combine returns the function o(f, g).
func combine(o Op, f, g Table) Table {
	var h Table
	for i := range 8 {
		if o.Apply(f>>i&1 == 1, g>>i&1 == 1) {
			h |= 1 << i
		}
	}
	return h
}

// region least

// Least returns the least number of gates for each function of three variables. A function that
// needs more than limit gates gets the value -1.
func Least(limit int) [256]int {
	var size [256]int
	for f := range size {
		size[f] = -1
	}
	known := []Table{0, 0xff, X1, X2, X3}
	for _, f := range known {
		size[f] = 0
	}
	var extend func(s int)
	extend = func(s int) { // known contains the results of s-1 gates
		if s > limit {
			return
		}
		var tried [256]bool
		for _, f := range known {
			tried[f] = true
		}
		for i, f := range known {
			for _, g := range known[:i] {
				for o := range Op(16) {
					h := combine(o, f, g)
					if tried[h] {
						continue
					}
					tried[h] = true
					if size[h] < 0 || size[h] > s {
						size[h] = s
					}
					known = append(known, h)
					extend(s + 1)
					known = known[:len(known)-1]
				}
			}
		}
	}
	extend(1)
	return size
}

// endregion least

// Counts returns how many functions have the size 0, 1, 2 and so on.
func Counts(size [256]int) []int {
	var n []int
	for _, s := range size {
		for len(n) <= s {
			n = append(n, 0)
		}
		n[s]++
	}
	return n
}

// Formulas returns the least number of gates for each function of three variables if the result
// of a gate can be used only once. The variables can be used as often as one likes. The gates are
// the operations in ops.
func Formulas(ops []Op) [256]int {
	var size [256]int
	byg := [][]Table{{0, 0xff, X1, X2, X3}}
	left := 256 - 5
	for f := range size {
		size[f] = -1
	}
	for _, f := range byg[0] {
		size[f] = 0
	}
	for s := 1; left > 0; s++ {
		var level []Table
		for a := range s {
			for _, f := range byg[a] {
				for _, g := range byg[s-1-a] {
					for _, o := range ops {
						if h := combine(o, f, g); size[h] < 0 {
							size[h] = s
							level = append(level, h)
							left--
						}
					}
				}
			}
		}
		byg = append(byg, level)
	}
	return size
}
