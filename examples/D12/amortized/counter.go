package amortized

// Counter is a binary counter. Bit i of the value is bits[i].
type Counter struct {
	bits  []bool
	Steps int // the number of bits flipped so far
}

// Increment adds 1 to the counter and returns the number of bits that it flips.
func (c *Counter) Increment() int {
	// region increment
	i := 0
	for i < len(c.bits) && c.bits[i] { // the trailing ones become zeros
		c.bits[i] = false
		i++
	}
	if i == len(c.bits) {
		c.bits = append(c.bits, false)
	}
	c.bits[i] = true // the lowest zero becomes a one
	// endregion increment
	c.Steps += i + 1
	return i + 1
}

// Value returns the value of the counter.
func (c *Counter) Value() int {
	v := 0
	for i := len(c.bits) - 1; i >= 0; i-- {
		v *= 2
		if c.bits[i] {
			v++
		}
	}
	return v
}
