package symmetric

// Box4 is the S-box of the small cipher, the first row of the first S-box
// of DES. Box4Inv is its inverse.
var (
	Box4 = [16]byte{14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7}

	Box4Inv = invert(Box4)
)

func invert(s [16]byte) (inv [16]byte) {
	for x, y := range s {
		inv[y] = byte(x)
	}
	return inv
}

// Sub applies the S-box s to the four 4-bit parts of x.
func Sub(s [16]byte, x uint16) (y uint16) {
	for i := 0; i < 16; i += 4 {
		y |= uint16(s[x>>i&15]) << i
	}
	return y
}

// Move sends bit i of part j to bit j of part i.
func Move(x uint16) (y uint16) {
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			y |= x >> (4*j + i) & 1 << (4*i + j)
		}
	}
	return y
}

// Small encrypts a block of 16 bits with four rounds and five round keys.
func Small(rk [5]uint16, x uint16) uint16 {
	for r := 0; r < 3; r++ {
		x = Move(Sub(Box4, x^rk[r]))
	}
	return Sub(Box4, x^rk[3]) ^ rk[4]
}

// Trail is a sequence of differences over three rounds: In[r] enters the
// S-boxes of round r+1. P is its probability.
type Trail struct {
	In [4]uint16
	P  float64
}

// Trails returns for each a the best trail that ends in In[3] = a.
func Trails() []Trail {
	table := Differences(Box4[:])
	best := make([]Trail, 1<<16)
	for a := 1; a < 1<<16; a++ {
		best[a] = Trail{In: [4]uint16{uint16(a)}, P: 1}
	}
	for r := 0; r < 3; r++ {
		next := make([]Trail, 1<<16)
		for _, t := range best {
			if t.P > 0 {
				extend(table, t, r, 0, 0, next)
			}
		}
		best = next
	}
	return best
}

// extend tries all output differences of the parts i, i+1, ... of round r+1.
func extend(table [][]int, t Trail, r, i int, out uint16, next []Trail) {
	if i == 4 {
		b := Move(out)
		t.In[r+1] = b
		if t.P > next[b].P {
			next[b] = t
		}
		return
	}
	p := t.P
	for b, n := range table[t.In[r]>>(4*i)&15] {
		if n > 0 {
			t.P = p * float64(n) / 16
			extend(table, t, r, i+1, out|uint16(b)<<(4*i), next)
		}
	}
}

// Mask has the digit f where a has a digit other than 0.
func Mask(a uint16) (m uint16) {
	for i := 0; i < 16; i += 4 {
		if a>>i&15 != 0 {
			m |= 15 << i
		}
	}
	return m
}

// region recover
// Count returns, for each guess g of the last round key inside mask, the
// number of pairs whose difference before the last S-boxes is d.
func Count(pairs [][2]uint16, d, mask uint16) map[uint16]int {
	count := make(map[uint16]int)
	for _, c := range pairs {
		if (c[0]^c[1])&^mask != 0 {
			continue // the pair cannot have followed the trail
		}
		for g := mask; ; g = (g - 1) & mask {
			u := Sub(Box4Inv, c[0]^g) ^ Sub(Box4Inv, c[1]^g)
			if u&mask == d {
				count[g]++
			}
			if g == 0 {
				break
			}
		}
	}
	return count
}

// endregion
