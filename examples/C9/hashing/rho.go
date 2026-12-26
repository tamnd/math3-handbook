package hashing

import (
	"encoding/binary"
	"fmt"
	"strconv"
)

// Trunc returns the map of the chapter on words of b bits, for b a multiple
// of 4 up to 64: x goes to the first b bits of SHA-256 of the b/4 lower case
// hexadecimal digits of x.
func Trunc(b int) func(uint64) uint64 {
	return func(x uint64) uint64 {
		h := Sum256([]byte(fmt.Sprintf("%0*x", b/4, x)))
		return binary.BigEndian.Uint64(h[:8]) >> (64 - b)
	}
}

// region rho-collision

// RhoCollision looks for a collision of a map f of a finite set to itself by
// the rho method from the start x0, and it stores two values only. It returns
// two different inputs with the same value, or false when x0 lies on a cycle.
func RhoCollision(f func(uint64) uint64, x0 uint64) (uint64, uint64, bool) {
	x, y := f(x0), f(f(x0))
	for x != y { // x = x_i and y = x_2i
		x, y = f(x), f(f(y))
	}
	x = x0 // from now on x = x_j and y = x_(j+i)
	for {
		fx, fy := f(x), f(y)
		if fx == fy {
			return x, y, x != y
		}
		x, y = fx, fy
	}
}

// endregion

// Prefix32 returns the first 32 bits of SHA-256 of the decimal string of n.
func Prefix32(n int) uint32 {
	h := Sum256([]byte(strconv.Itoa(n)))
	return binary.BigEndian.Uint32(h[:4])
}

// FirstCollision32 hashes the decimal strings 0, 1, 2, ... in turn and keeps a
// table of the first 32 bits, until a value comes a second time. It returns
// the two numbers and the common value.
func FirstCollision32() (int, int, uint32) {
	seen := map[uint32]int{}
	for n := 0; ; n++ {
		v := Prefix32(n)
		if m, ok := seen[v]; ok {
			return m, n, v
		}
		seen[v] = n
	}
}
