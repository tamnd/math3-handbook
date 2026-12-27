package approx

// Arrow is an edge of a label cover game. The label a at the left vertex U asks for the label Map[a]
// at the right vertex V.
type Arrow struct {
	U, V int
	Map  []int
}

// Game is a label cover game. The left vertices are 0, ..., Left-1 with the labels 0, ..., A-1, and
// the right vertices are 0, ..., Right-1 with the labels 0, ..., B-1.
type Game struct {
	Left, Right, A, B int
	Edges             []Arrow
}

// region labels

// Best returns the largest number of satisfied edges and labels that reach it. It tries all labels
// of the right side. For fixed labels there, each left vertex can take its best label alone.
func (g Game) Best() (most int, left, right []int) {
	most = -1
	r := make([]int, g.Right)
	for {
		votes := make([]int, g.Left*g.A) // the satisfied edges at u for the label a
		for _, e := range g.Edges {
			for a, b := range e.Map {
				if r[e.V] == b {
					votes[e.U*g.A+a]++
				}
			}
		}
		sum, l := 0, make([]int, g.Left)
		for u := range l {
			for a := range g.A {
				if votes[u*g.A+a] > votes[u*g.A+l[u]] {
					l[u] = a
				}
			}
			sum += votes[u*g.A+l[u]]
		}
		if sum > most {
			most, left, right = sum, l, append([]int(nil), r...)
		}
		v := 0 // the next word of labels, counted like a number in base B
		for ; v < g.Right && r[v] == g.B-1; v++ {
			r[v] = 0
		}
		if v == g.Right {
			return most, left, right
		}
		r[v]++
	}
}

// endregion labels

// Square is the game that asks two independent questions at once. The pair (i, j) of two numbers
// below n has the number i*n + j.
func (g Game) Square() Game {
	s := Game{Left: g.Left * g.Left, Right: g.Right * g.Right, A: g.A * g.A, B: g.B * g.B}
	for _, e := range g.Edges {
		for _, f := range g.Edges {
			m := make([]int, 0, s.A)
			for _, b := range e.Map {
				for _, c := range f.Map {
					m = append(m, b*g.B+c)
				}
			}
			s.Edges = append(s.Edges, Arrow{e.U*g.Left + f.U, e.V*g.Right + f.V, m})
		}
	}
	return s
}

// Cover turns a game into sets as in the proof on set cover. Each left vertex and each right vertex
// has one copy for each of its edges. The points are (edge, copy of U, copy of V, subset of the
// right labels). The sets are lists of points.
func (g Game) Cover() (points int, sets [][]int) {
	dl, dr := make([]int, g.Left), make([]int, g.Right)
	for _, e := range g.Edges {
		dl[e.U]++
		dr[e.V]++
	}
	left := make(map[[3]int][]int) // vertex, copy, label
	right := make(map[[3]int][]int)
	for _, e := range g.Edges {
		for i := range dl[e.U] {
			for j := range dr[e.V] {
				for x := range 1 << g.B {
					for b := range g.B {
						if x>>b&1 == 1 {
							right[[3]int{e.V, j, b}] = append(right[[3]int{e.V, j, b}], points)
						}
					}
					for a, b := range e.Map {
						if x>>b&1 == 0 {
							left[[3]int{e.U, i, a}] = append(left[[3]int{e.U, i, a}], points)
						}
					}
					points++
				}
			}
		}
	}
	for u, d := range dl {
		for i := range d {
			for a := range g.A {
				sets = append(sets, left[[3]int{u, i, a}])
			}
		}
	}
	for v, d := range dr {
		for j := range d {
			for b := range g.B {
				sets = append(sets, right[[3]int{v, j, b}])
			}
		}
	}
	return points, sets
}
