package gluing

import (
	"reflect"
	"testing"
)

// formula is the product formula for the number of points over Z/m.
func formula(n, m int) int {
	count := 1
	for p := 2; m > 1; p++ {
		if m%p != 0 {
			continue
		}
		sum := 1
		for range n {
			sum = sum*p + 1
		}
		count *= sum
		for m /= p; m%p == 0; m /= p {
			for range n {
				count *= p
			}
		}
	}
	return count
}

func TestPointsOverZ4(t *testing.T) {
	want := [][]int{{0, 1}, {1, 0}, {1, 1}, {1, 2}, {1, 3}, {2, 1}}
	if got := Points(1, 4); !reflect.DeepEqual(got, want) {
		t.Errorf("Points(1, 4) = %v, want %v", got, want)
	}
}

func TestCounts(t *testing.T) {
	for _, c := range []struct{ n, m, want int }{
		{1, 1, 1}, {1, 4, 6}, {1, 6, 12}, {1, 9, 12}, {1, 12, 24}, {2, 4, 28}, {2, 6, 91}, {0, 6, 1},
	} {
		if got := len(Points(c.n, c.m)); got != c.want {
			t.Errorf("n = %d, m = %d: %d points, want %d", c.n, c.m, got, c.want)
		}
	}
}

func TestFormula(t *testing.T) {
	for n := 1; n <= 2; n++ {
		sum := 0
		for m := 1; m <= 100; m++ {
			got := len(Points(n, m))
			if got != formula(n, m) {
				t.Errorf("n = %d, m = %d: %d points, formula %d", n, m, got, formula(n, m))
			}
			sum += got
		}
		t.Logf("n = %d: %d points for all m up to 100, %d for m = 60, %d for m = 100",
			n, sum, formula(n, 60), formula(n, 100))
	}
}

func TestMeetings(t *testing.T) {
	for _, c := range []struct {
		v    [4]int
		want []Meeting
	}{
		{[4]int{1, 0, 1, 2}, []Meeting{{2, 1, [2]int{1, 0}}}},
		{[4]int{1, 1, 1, 7}, []Meeting{{2, 1, [2]int{1, 1}}, {3, 1, [2]int{1, 1}}}},
		{[4]int{5, 3, 0, 1}, []Meeting{{5, 1, [2]int{0, 1}}}},
		{[4]int{5, 3, 1, 2}, []Meeting{{7, 1, [2]int{1, 2}}}},
		{[4]int{2, 1, 3, 5}, []Meeting{{7, 1, [2]int{1, 4}}}},
		{[4]int{1, 0, 7, 24}, []Meeting{{2, 3, [2]int{1, 0}}, {3, 1, [2]int{1, 0}}}},
		{[4]int{1, 5, 0, 1}, nil},
	} {
		v := c.v
		if got := Meetings(v[0], v[1], v[2], v[3]); !reflect.DeepEqual(got, c.want) {
			t.Errorf("Meetings(%v) = %v, want %v", v, got, c.want)
		}
	}
}
