package minimizers

import (
	"fmt"
	"math"
	"testing"
)

func TestNumbers(t *testing.T) {
	for _, l := range []float64{1, 1.3, 1.5} {
		for _, n := range []int{8, 16, 32, 64} {
			f := NewFilm(n, l, Scherk)
			c := f.Solve(Newton, 1e-10, 60)
			g := NewFilm(n, l, Scherk)
			d := g.Solve(Frozen, 1e-10, 400)
			fmt.Println(l, n, f.Error(Scherk), len(c), len(d), c, d[len(d)-1]/d[len(d)-2])
		}
	}
	for _, n := range []int{8, 16, 32, 64} {
		f := NewFilm(n, 1, func(x, y float64) float64 { return x*x - y*y })
		c := f.Solve(Newton, 1e-10, 60)
		fmt.Println("saddle", n, f.U[n/2][n/2], f.U[3*n/4][n/2], len(c))
	}
	for _, deg := range []float64{45, 90, 135, 157.5} {
		th := deg * math.Pi / 180
		fmt.Println(deg, Saving(Length, 0, th), Saving(Four, 0, th), Saving(Eight, 0, th), Saving(Four, math.Pi/4, th), Saving(Eight, math.Pi/4, th), Saving(Eight, math.Pi/8, th))
	}
}
