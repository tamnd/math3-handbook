package lattices

import (
	"math"
	"math/rand/v2"
)

// Random returns a reduced basis of a random lattice of covolume 1, with the
// invariant law on SL(2, R)/SL(2, Z).
//
// region random
func Random(r *rand.Rand) (Vec, Vec) {
	x := math.Sin((r.Float64() - 0.5) * math.Pi / 3)
	y := math.Sqrt(1-x*x) / (1 - r.Float64())
	sin, cos := math.Sincos(2 * math.Pi * r.Float64())
	a := 1 / math.Sqrt(y)
	return Vec{a * cos, a * sin}, Vec{a * (x*cos - y*sin), a * (x*sin + y*cos)}
}

// endregion

// Primitive returns the number of primitive vectors of the lattice with the
// reduced basis v, w in the region inside, which is in the disk of radius R
// around 0.
func Primitive(v, w Vec, R float64, inside func(Vec) bool) int {
	n := Dot(v, v)
	h := math.Abs(Det(v, w)) / math.Sqrt(n) // the distance of the rows
	x := Dot(v, w) / n
	count := 0
	for k := -int(R / h); k <= int(R/h); k++ {
		half := R / math.Sqrt(n)
		for m := int(math.Ceil(-half - float64(k)*x)); float64(m) <= half-float64(k)*x; m++ {
			p := Vec{float64(m)*v[0] + float64(k)*w[0], float64(m)*v[1] + float64(k)*w[1]}
			if gcd(m, k) == 1 && inside(p) {
				count++
			}
		}
	}
	return count
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}
