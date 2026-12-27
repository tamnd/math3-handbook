package coding2

import (
	"math/rand/v2"
	"slices"
)

// Erasures returns the numbers Z of the polar transform with 2^n places for
// the erasure channel that loses a bit with the chance a. The place i of the
// text has the index i-1.
func Erasures(n int, a float64) []float64 {
	z := []float64{a}
	for range n {
		next := make([]float64, 0, 2*len(z))
		for _, x := range z {
			next = append(next, 2*x-x*x, x*x)
		}
		z = next
	}
	return z
}

// Best returns the indices of the k smallest numbers in z. Between equal
// numbers it takes the smaller index.
func Best(z []float64, k int) []int {
	order := make([]int, len(z))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(i, j int) int {
		switch {
		case z[i] < z[j]:
			return -1
		case z[i] > z[j]:
			return 1
		}
		return 0
	})
	return order[:k]
}

// Transform returns the word T_n(u) for a word u of 2^n bits, and the number
// of the additions.
func Transform(u []uint8) (x []uint8, additions int) {
	if len(u) == 1 {
		return []uint8{u[0]}, 0
	}
	half := len(u) / 2
	a, b := make([]uint8, half), make([]uint8, half)
	for j := range half {
		a[j], b[j] = u[2*j]^u[2*j+1], u[2*j+1]
	}
	xa, na := Transform(a)
	xb, nb := Transform(b)
	return append(xa, xb...), na + nb + half
}

// Lost is the output of the erasure channel for a lost bit.
const Lost uint8 = 2

// A decoder finds the bits of u one after the other. The call next reports
// the next bit or Lost, and tell gives the decoder the true value.
type decoder struct {
	a, b   *decoder // the decoders of the two halves, nil for one bit
	x, y   uint8    // the last reports of a and b, or the output bit
	first  uint8    // the true value of the first bit of the pair
	second bool     // the next bit is the second one of its pair
	steps  *int
}

func newDecoder(out []uint8, steps *int) *decoder {
	if len(out) == 1 {
		return &decoder{x: out[0]}
	}
	half := len(out) / 2
	return &decoder{a: newDecoder(out[:half], steps), b: newDecoder(out[half:], steps), steps: steps}
}

func (d *decoder) next() uint8 {
	if d.a == nil {
		return d.x
	}
	*d.steps++
	if !d.second {
		d.x, d.y = d.a.next(), d.b.next()
		if d.x == Lost || d.y == Lost {
			return Lost
		}
		return d.x ^ d.y
	}
	if d.y != Lost {
		return d.y
	}
	if d.x != Lost {
		return d.x ^ d.first
	}
	return Lost
}

func (d *decoder) tell(bit uint8) {
	if d.a == nil {
		return
	}
	if !d.second {
		d.first, d.second = bit, true
		return
	}
	*d.steps++
	d.a.tell(d.first ^ bit)
	d.b.tell(bit)
	d.second = false
}

// Decode finds the word u from the output of the erasure channel. The places
// outside the set carry the bit 0. It stops with ok = false at the first
// place of the set that is lost. It also returns the number of its steps.
func Decode(out []uint8, set []int) (u []uint8, steps int, ok bool) {
	good := make([]bool, len(out))
	for _, i := range set {
		good[i] = true
	}
	d := newDecoder(out, &steps)
	for i := range out {
		bit := d.next()
		if !good[i] {
			bit = 0
		} else if bit == Lost {
			return nil, steps, false
		}
		u = append(u, bit)
		d.tell(bit)
	}
	return u, steps, true
}

// lostPlaces turns 64 patterns of lost outputs into the patterns of the lost
// places. The bit k of each number belongs to the block k. It works on e.
func lostPlaces(e, work []uint64) {
	if len(e) == 1 {
		return
	}
	half := len(e) / 2
	lostPlaces(e[:half], work[:half])
	lostPlaces(e[half:], work[half:])
	copy(work, e)
	for j := range half {
		a, b := work[j], work[half+j]
		e[2*j], e[2*j+1] = a|b, a&b
	}
}

// LostBlocks sends 64*rounds blocks of 2^n bits through the erasure channel
// with the chance 1/2 and counts the blocks in which a place of the set is
// lost.
func LostBlocks(n int, set []int, rounds int, r *rand.Rand) int {
	e, work := make([]uint64, 1<<n), make([]uint64, 1<<n)
	count := 0
	for range rounds {
		for i := range e {
			e[i] = r.Uint64()
		}
		lostPlaces(e, work)
		bad := uint64(0)
		for _, i := range set {
			bad |= e[i]
		}
		for ; bad != 0; bad &= bad - 1 {
			count++
		}
	}
	return count
}
