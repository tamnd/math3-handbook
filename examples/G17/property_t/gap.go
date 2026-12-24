package propertyt

import "math"

// CayleyGraph returns the neighbours of the elements of the finite group that
// the generators generate. The type E is a comparable form of an element. Each
// generator gives one entry of a list of neighbours, also when two generators
// are equal. The element number 0 is one.
func CayleyGraph[E comparable](one E, gens []E, mul func(E, E) E) [][]int32 {
	index := map[E]int32{one: 0}
	list := []E{one}
	var next [][]int32
	for i := 0; i < len(list); i++ {
		row := make([]int32, len(gens))
		for j, s := range gens {
			y := mul(list[i], s)
			k, seen := index[y]
			if !seen {
				k = int32(len(list))
				index[y] = k
				list = append(list, y)
			}
			row[j] = k
		}
		next = append(next, row)
	}
	return next
}

// region gap
// Gap returns the least positive eigenvalue of 1 - A for a connected regular
// graph with a symmetric list of neighbours. It iterates (1 + A)/2 on the
// functions with sum 0.
func Gap(next [][]int32, tolerance float64) float64 {
	n := len(next)
	f, h := make([]float64, n), make([]float64, n)
	x := uint64(1)
	for i := range f { // a start with no symmetry
		x = x*6364136223846793005 + 1442695040888963407
		f[i] = float64(x>>40) / (1 << 24)
	}
	for old := math.Inf(1); ; {
		normalize(f)
		energy := 0.0
		for i, row := range next {
			mean := 0.0
			for _, j := range row {
				mean += f[j]
			}
			mean /= float64(len(row))
			energy += f[i] * (f[i] - mean)
			h[i] = (f[i] + mean) / 2
		}
		if old-energy < tolerance {
			return energy
		}
		old = energy
		f, h = h, f
	}
}

// endregion

// normalize subtracts the mean and divides by the norm.
func normalize(f []float64) {
	mean, square := 0.0, 0.0
	for _, x := range f {
		mean += x
	}
	mean /= float64(len(f))
	for i := range f {
		f[i] -= mean
		square += f[i] * f[i]
	}
	r := math.Sqrt(square)
	for i := range f {
		f[i] /= r
	}
}

// Cycle is the cycle with n vertices.
func Cycle(n int) [][]int32 {
	return CayleyGraph(0, []int{1, n - 1}, func(x, y int) int { return (x + y) % n })
}

// Matrix3 is a 3 by 3 matrix with entries mod p.
type Matrix3 [9]uint8

// SL3 returns the Cayley graph of SL(3, Z/p) with the twelve matrices
// e_ij and e_ij^-1. For p = 2 each of the six matrices counts twice.
func SL3(p int) [][]int32 {
	one := Matrix3{0: 1, 4: 1, 8: 1}
	var gens []Matrix3
	for i := range 3 {
		for j := range 3 {
			if i != j {
				e, f := one, one
				e[3*i+j], f[3*i+j] = 1, uint8(p-1)
				gens = append(gens, e, f)
			}
		}
	}
	return CayleyGraph(one, gens, func(a, b Matrix3) Matrix3 {
		var c Matrix3
		for i := range 3 {
			for j := range 3 {
				s := 0
				for k := range 3 {
					s += int(a[3*i+k]) * int(b[3*k+j])
				}
				c[3*i+j] = uint8(s % p)
			}
		}
		return c
	})
}
