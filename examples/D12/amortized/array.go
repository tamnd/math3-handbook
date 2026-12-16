package amortized

// Array is a dynamic array of ints. It doubles its block when an append finds it full,
// and halves it when a delete leaves fewer than a quarter of the places in use.
// Steps counts one step for each item written and one for each item copied.
type Array struct {
	block []int // the block of memory; len(block) is the capacity
	n     int   // the number of items in use
	Steps int
}

// Len returns the number of items.
func (d *Array) Len() int { return d.n }

// Cap returns the size of the block.
func (d *Array) Cap() int { return len(d.block) }

// Get returns the item at place i.
func (d *Array) Get(i int) int { return d.block[i] }

func (d *Array) move(size int) {
	b := make([]int, size)
	copy(b, d.block[:d.n])
	d.Steps += d.n // one step for each item copied
	d.block = b
}

// Append adds x at the end.
func (d *Array) Append(x int) {
	// region append
	if d.n == len(d.block) { // full: move to a block twice as large
		d.move(max(1, 2*len(d.block)))
	}
	d.block[d.n] = x
	d.n++
	d.Steps++
	// endregion append
}

// Delete removes the last item and returns it. The array must not be empty.
func (d *Array) Delete() int {
	// region delete
	d.n--
	x := d.block[d.n]
	d.Steps++
	if 4*d.n < len(d.block) { // less than a quarter in use: halve the block
		d.move(len(d.block) / 2)
	}
	// endregion delete
	return x
}

// Potential returns 2Φ, where Φ = max(2n − c, c/2 − n) is the potential of the array
// with n items and capacity c. The factor 2 keeps the value an integer.
func (d *Array) Potential() int {
	c := len(d.block)
	return max(4*d.n-2*c, c-2*d.n)
}
