---
title: Phép phản xạ bằng máy tính
source: content/G2-classical-geometry/12-erlangen/07-erl-compute.md
source_hash: "194feef7"
translator: agent
reviewed_by: ""
---

Gói examples/G2/erlangen biến các chứng minh của chương này thành chương trình. Nó dùng các vectơ và ma trận của gói hyper của Chương 10. Một dạng đường chéo là một danh sách các số, một phép phản xạ là một ma trận, và một phép đẳng cự của mỗi mặt phẳng trong ba mặt phẳng là một ma trận $3 \times 3$.

## Phép phản xạ của một dạng đường chéo

Với một dạng đường chéo $B = \operatorname{diag}(d_1, \ldots, d_n)$, bước 3 của @alg:erl-form-reflection có các phần tử $\delta_{ij} - 2 v_i d_j v_j / q$. Hàm Decompose đi theo chứng minh ngắn hơn trong @sec:erl-beyond: với $i = n, \ldots, 1$ nó phản xạ ảnh của $e_i$ trở về $e_i$. Nó cần một dạng có ký số $(n, 0)$ hoặc $(n - 1, 1)$, với phần tử âm đứng cuối, để mỗi vectơ $v$ mà nó phản xạ qua đều không đẳng hướng.

```go file=examples/G2/erlangen/erlangen.go region=form
// A Form is the diagonal form B(x, y) = d1 x1 y1 + ... + dn xn yn.
type Form []float64

// Apply returns B(x, y).
func (b Form) Apply(x, y []float64) float64 {
    s := 0.0
    for i, d := range b {
        s += d * x[i] * y[i]
    }
    return s
}

// Reflection returns the matrix of r_v(x) = x - 2 B(x, v)/B(v, v) v, the
// reflection of B in a vector v with B(v, v) != 0.
func (b Form) Reflection(v []float64) [][]float64 {
    n, q := len(b), b.Apply(v, v)
    r := make([][]float64, n)
    for i := range n {
        r[i] = make([]float64, n)
        for j := range n {
            r[i][j] = -2 * v[i] * b[j] * v[j] / q
        }
        r[i][i]++
    }
    return r
}
```

```go file=examples/G2/erlangen/erlangen.go region=cartan
// Decompose returns vectors v1, ..., vk with k <= n and A = r_v1 ... r_vk,
// for A in O(B). At most one entry of B may be negative, and it must be the
// last. Step i makes the product fix e_i, for i = n, ..., 1.
func (b Form) Decompose(a [][]float64, tol float64) [][]float64 {
    n := len(b)
    var vs [][]float64
    for i := n - 1; i >= 0; i-- {
        v := make([]float64, n) // v = A e_i - e_i
        for k := range n {
            v[k] = a[k][i]
        }
        v[i]--
        if norm(v) <= tol {
            continue // A fixes e_i already
        }
        vs = append(vs, v)
        a = mul(b.Reflection(v), a) // r_v maps A e_i to e_i
    }
    return vs
}
```

Phép thử xem $A$ có giữ cố định $e_i$ hay không so sánh $v$ với một sai số cho phép. Với $\mathrm{O}(B)$ khi $B$ không xác định, nhóm không compact, và một phần tử có các phần tử ma trận gần $1000$ mất sáu chữ số do làm tròn. Các phép kiểm thử dùng các phần tử có các phần tử ma trận nhiều nhất là $30$.

## Một thuật toán cho ba mặt phẳng

::: algorithm alg:erl-three-reflections (Một phép đẳng cự của một mặt phẳng dưới dạng các phép phản xạ)
1. cho $\varepsilon$ thuộc $\{1, 0, -1\}$ và ma trận $A$ của một phép đẳng cự của $S^2$, $\mathrm{E}^2$ hoặc $\mathbf{H}^2$, tính $w = A e_3$
2. nếu $w \ne e_3$, đặt $m = (w_1, w_2, \varepsilon (w_3 - 1))$; nếu $w_3 > 0$, thay $m_3$ bằng $-(w_1^2 + w_2^2)/(1 + w_3)$; thêm $m$ và thay $A$ bằng $r_m A$, ma trận giữ cố định $e_3$
3. đọc khối $2 \times 2$ $Q$ ở góc trên bên trái của $A$
4. nếu $\det Q < 0$, thêm đối vectơ $(-\sin t, \cos t, 0)$, trong đó $2t$ là góc của cột thứ nhất của $Q$
5. nếu không, $Q$ là một phép quay một góc $t$; nếu $t \ne 0$, thêm $(-\sin(t/2), \cos(t/2), 0)$ và $(0, 1, 0)$
:::

Đây là chứng minh của @thm:erl-three-reflections, với công thức $(\ast)$ của @sec:erl-three-reflections ở bước 2. Với $w$ gần $e_3$, hiệu $w_3 - 1$ mất chữ số, còn $(\ast)$ thì không. Với $\varepsilon = 1$ và $w = -e_3$, công thức $(\ast)$ chia cho không, và bước 2 giữ $m = (0, 0, -2)$. Các bước 3 đến 5 là các bước của @alg:hyb-decompose, vì ba mặt phẳng có cùng nhóm con ổn định.

```go file=examples/G2/erlangen/erlangen.go region=chart
// Reflect returns the matrix I - 2 (J m) m^T / (m^T J m), J = diag(1, 1, e).
// For e = 1 or e = -1 it is the reflection of the form diag(1, 1, e) in the
// vector J m. For e = 0 it is the reflection of the chart x3 = 1 in the line
// m1 u1 + m2 u2 + m3 = 0. In each case it fixes the plane m . x = 0.
func Reflect(e float64, m Vec) Mat {
    jm := Vec{m[0], m[1], e * m[2]}
    q := m[0]*jm[0] + m[1]*jm[1] + m[2]*jm[2]
    var r Mat
    for i := range 3 {
        for j := range 3 {
            r[i][j] = -2 * jm[i] * m[j] / q
        }
        r[i][i]++
    }
    return r
}

// Decompose returns at most three covectors m1, ..., mk with
// A = Reflect(e, m1) ... Reflect(e, mk). A is in O(3) for e = 1, in
// O+(2,1) for e = -1, and the matrix [[Q, t], [0, 1]] of the motion
// u -> Q u + t of the plane for e = 0.
func Decompose(e float64, a Mat, tol float64) []Vec {
    var ms []Vec
    w := a.Apply(hyper.Origin) // the image of the base point e3
    if math.Hypot(w[0], w[1]) > tol || w[2] < 0 {
        m := Vec{w[0], w[1], e * (w[2] - 1)} // J(w - e3)
        // For w3 > 0 the same value, without cancellation:
        if w[2] > 0 {
            m[2] = -(w[0]*w[0] + w[1]*w[1]) / (1 + w[2])
        }
        ms = append(ms, m)
        a = hyper.Mul(Reflect(e, m), a) // now a fixes e3
    }
    // a is diag(Q, 1) with Q in O(2): one or two lines through e3.
    q00, q01, q10 := a[0][0], a[0][1], a[1][0]
    if q00*a[1][1]-q01*q10 < 0 { // Q is the reflection in the line at angle t
        t := math.Atan2(q10, q00) / 2
        return append(ms, Vec{-math.Sin(t), math.Cos(t), 0})
    }
    if t := math.Atan2(q10, q00); math.Abs(t) > tol { // Q is a rotation by t
        ms = append(ms, Vec{-math.Sin(t / 2), math.Cos(t / 2), 0}, Vec{0, 1, 0})
    }
    return ms
}
```

## Khoảng cách Klein

KleinDist đi theo @def:erl-cayley-klein-distance. Đường thẳng qua $p$ và $q$ là $p + s (q - p)$, nên $P$, $Q$ có $s = 0, 1$, và hai đầu $A$, $B$ của dây cung là các nghiệm $a < 0 < 1 < b$ của một phương trình bậc hai. Chương trình tính nghiệm có độ lớn lớn hơn bằng công thức thông thường và nghiệm kia từ tích $a b$ của các nghiệm, để tránh triệt tiêu. Theo @lem:pmap-cross-ratio-coordinates, tỉ số kép là một tỉ số của các hiệu của các tham số.

```go file=examples/G2/erlangen/erlangen.go region=klein
// KleinDist returns the distance of the points p and q of the open unit
// disc in the Klein model: half of |log (A, B; P, Q)|, where A and B are the
// ends of the chord through p and q.
func KleinDist(p, q [2]float64) float64 {
    d := [2]float64{q[0] - p[0], q[1] - p[1]}
    dd := d[0]*d[0] + d[1]*d[1]
    if dd == 0 {
        return 0
    }
    // p + s d lies on the unit circle when dd s^2 + 2 pd s + pp - 1 = 0.
    pd, pp := p[0]*d[0]+p[1]*d[1], p[0]*p[0]+p[1]*p[1]
    root := math.Sqrt(pd*pd - dd*(pp-1))
    var a, b float64 // the roots, a < 0 < 1 < b, with a b = (pp - 1)/dd
    if pd >= 0 {
        a = (-pd - root) / dd
        b = (pp - 1) / (dd * a)
    } else {
        b = (-pd + root) / dd
        a = (pp - 1) / (dd * b)
    }
    // The cross ratio (A, B; P, Q) in the coordinate s, where P is 0, Q is 1.
    cr := (0 - a) * (1 - b) / ((0 - b) * (1 - a))
    return math.Abs(math.Log(cr)) / 2
}
```

Các phép kiểm thử kiểm tra mỗi khẳng định của chương tới $10^{-9}$. Với các dạng $\operatorname{diag}(1, 1, 1)$, $\operatorname{diag}(1, 1, -1)$ và ba dạng chiều $4$ và $5$, mỗi phép phản xạ thuộc $\mathrm{O}(B)$, có bình phương bằng $I$, biến $v$ thành $-v$ và giữ cố định $v^{\perp}$, và @lem:erl-reflection-moves-vector đúng. Với ít nhất $300$ phần tử ngẫu nhiên của mỗi nhóm, Decompose cho nhiều nhất $n$ vectơ mà tích các phép phản xạ của chúng cho lại phần tử đó, và $-I$ cần đúng $n$ vectơ. Với $1000$ phép đẳng cự ngẫu nhiên của mỗi mặt phẳng, hàm Decompose thứ hai cho nhiều nhất ba đối vectơ, và ánh xạ xuyên tâm cần ba. KleinDist khớp với khoảng cách của gói hyper trên các điểm nâng của các điểm, và $d_K(0, \tfrac12) = \tfrac12 \log 3$.

::: check chk:erl-compute
1. @alg:erl-three-reflections cho gì với $\varepsilon = 0$ và phép tịnh tiến theo $(0, 2)$?
2. Vì sao phần tử âm của dạng phải đứng cuối đối với hàm Decompose của một Form?
3. Với $p = (0, 0)$ và $q = (\tfrac12, 0)$, hãy tìm các nghiệm $a$ và $b$ mà KleinDist tính.
:::
