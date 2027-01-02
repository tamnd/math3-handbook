package covers

import (
	"fmt"
	"testing"
)

// Closed and half-open intervals with a common end: [0, 1] and [1, 2] meet, [0, 1) and [1, 2] do not.
func TestMeet(t *testing.T) {
	closed := Box{{Lo: 0, Hi: 1}}
	right := Box{{Lo: 1, Hi: 2}}
	halfOpen := Box{{Lo: 0, Hi: 1, HiOpen: true}}
	if !Meet(closed, right) {
		t.Errorf("[0, 1] and [1, 2] should meet")
	}
	if Meet(halfOpen, right) {
		t.Errorf("[0, 1) and [1, 2] should not meet")
	}
}

// The grid cover of [0, 2] is [0, 1), (0, 2), (1, 2]: three members and two meeting pairs. The bricks [0, 1] and
// [1, 2] meet in one point.
func TestSmallFVectors(t *testing.T) {
	if got, want := fmt.Sprint(Grid(1, 2).FVector()), "[3 2]"; got != want {
		t.Errorf("grid f-vector %s, want %s", got, want)
	}
	if got, want := fmt.Sprint(Bricks(1, 2).FVector()), "[2 1]"; got != want {
		t.Errorf("brick f-vector %s, want %s", got, want)
	}
}

// The grid cover of the n-cube has order 2^n - 1: a point with no integer coordinate lies in 2^n open cubes.
func TestGridOrder(t *testing.T) {
	var got []int
	for n := 1; n <= 4; n++ {
		got = append(got, Grid(n, 3).Order())
	}
	if s, want := fmt.Sprint(got), "[1 3 7 15]"; s != want {
		t.Errorf("grid orders %s, want %s", s, want)
	}
}

// Lebesgue's brick cover of the n-cube has order n.
func TestBrickOrder(t *testing.T) {
	var got []int
	for n := 1; n <= 4; n++ {
		got = append(got, Bricks(n, 3).Order())
	}
	if s, want := fmt.Sprint(got), "[1 2 3 4]"; s != want {
		t.Errorf("brick orders %s, want %s", s, want)
	}
}

// The bricks cover the cube: each point of [0, 3]^n with coordinates in (1/2^n)Z lies in some brick.
func TestBricksCover(t *testing.T) {
	for n := 1; n <= 3; n++ {
		c := Bricks(n, 3)
		step := int64(1)
		p := make([]int64, n)
		for {
			pt := make(Box, n)
			for i, x := range p {
				pt[i] = Interval{Lo: x, Hi: x}
			}
			found := false
			for _, b := range c.Boxes {
				if Meet(b, pt) {
					found = true
					break
				}
			}
			if !found {
				t.Fatalf("n = %d: point %v lies in no brick", n, p)
			}
			i := 0
			for i < n && p[i] == 3*c.Scale {
				p[i] = 0
				i++
			}
			if i == n {
				break
			}
			p[i] += step
		}
	}
}
