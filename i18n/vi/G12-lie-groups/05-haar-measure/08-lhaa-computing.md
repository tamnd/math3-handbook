---
title: "Tính toán"
source: content/G12-lie-groups/05-haar-measure/08-lhaa-computing.md
source_hash: "9967e9cc"
translator: agent
reviewed_by: ""
---

## Một phép quay ngẫu nhiên

::: algorithm alg:lhaa-random-rotation (Phép quay ngẫu nhiên)
Đầu ra: một phần tử ngẫu nhiên của $SO(3)$ với phân phối $\mu_{SO(3)}$.

1. Lấy bốn số chuẩn tắc độc lập $x = (x_0, x_1, x_2, x_3)$. Nếu $x = 0$, lặp lại bước này.
2. Đặt $q = x/|x|$, một quaternion đơn vị.
3. Trả về ma trận của $\rho(q)$, ánh xạ $v \mapsto qv\bar q$.
:::

Điểm $q$ phân phối đều trên $S^3$ (@ex:lhaa-moments). Vậy phân phối của nó là $\mu_{SU(2)}$, và phân phối của $\rho(q)$ bất biến vì $\rho$ là một đồng cấu lên $SO(3)$. Theo tính duy nhất, nó là $\mu_{SO(3)}$.

```go file=examples/G12/haar/rotation.go region=rotation
func RandomRotation(r *rand.Rand) Rotation {
    a, b, c, d := r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()
    n := a*a + b*b + c*c + d*d
    if n == 0 {
        return RandomRotation(r)
    }
    s := 2 / n // the matrix of v -> qv/q for q = a + bi + cj + dk
    return Rotation{
        {1 - s*(c*c+d*d), s * (b*c - a*d), s * (b*d + a*c)},
        {s * (b*c + a*d), 1 - s*(b*b+d*d), s * (c*d - a*b)},
        {s * (b*d - a*c), s * (c*d + a*b), 1 - s*(b*b+c*c)},
    }
}
```

## Một chuỗi các nhóm con

Với $O(n)$, ta có thể dựng ma trận từ nhỏ đến lớn, với một vectơ ngẫu nhiên cho mỗi cỡ. Cho $H \cong O(n - 1)$ là nhóm các ma trận $\begin{pmatrix} 1 & 0 \\ 0 & h \end{pmatrix}$ trong $O(n)$. Với $v \in S^{n-1}$, cho $A(v)$ là [[householder-reflection|phép phản xạ]] $I - \frac{2}{|w|^2} \, ww^{\mathsf{T}}$ với $w = \mathbf{e}_1 - v$. Nó đổi chỗ $\mathbf{e}_1$ và $v$. Cho $A(\mathbf{e}_1) = I$.

::: algorithm alg:lhaa-subgroup (Ma trận trực giao ngẫu nhiên)
Đầu vào: $n \ge 1$. Đầu ra: một phần tử ngẫu nhiên của $O(n)$ với phân phối $\mu_{O(n)}$.

1. Cho $Q$ là ma trận $1 \times 1$ $(\varepsilon)$, ở đó $\varepsilon$ là $1$ hoặc $-1$ với xác suất $\frac12$ mỗi số.
2. Với $k = 2, \dots, n$, lấy $x \in \mathbb{R}^k$ có các phần tử chuẩn tắc độc lập. Nếu $x = 0$, lấy một $x$ mới. Cho $v = x/|x|$, và thay $Q$ bằng $A(v)\begin{pmatrix} 1 & 0 \\ 0 & Q \end{pmatrix}$.
3. Trả về $Q$.
:::

*Vì sao nó đúng.* Với $n = 1$, dấu có phân phối $\mu_{O(1)}$. Cho $n \ge 2$, và theo quy nạp, cho $Q$ có phân phối $\mu_H$ và độc lập với điểm phân phối đều $v$. Lớp kề trong $O(n)/H = S^{n-1}$ của điểm $v$ là $A(v)H$, vì $A(v)\mathbf{e}_1 = v$. Ánh xạ $A$ liên tục trừ tại $\mathbf{e}_1$. Vậy theo @eq:lhaa-weil, trung bình của $f(A(v)Q)$ là $\int_{S^{n-1}}\int_H f(A(v)h) \, d\mu_H(h) \, d\lambda(v) = \int_{O(n)} f \, d\mu_{O(n)}$ với mỗi hàm Borel $f \ge 0$ trên $O(n)$. Ở đây $\lambda$ là $\sigma$ chia cho tổng khối lượng của nó.

Dấu ngẫu nhiên là cần thiết. Với xác suất $1$, mỗi $A(v)$ là một phép phản xạ, nên kết quả có định thức $\varepsilon(-1)^{n-1}$. Với $\varepsilon = 1$, ta chỉ nhận được một thành phần của $O(n)$. Với $\varepsilon = (-1)^{n-1}$ thay cho một dấu ngẫu nhiên, ta được phân phối của $Q$ với điều kiện $\det Q = 1$. Nó bất biến dưới $SO(n)$, nên nó là $\mu_{SO(n)}$.

```go file=examples/G12/haar/orthogonal.go region=orthogonal
func RandomOrthogonal(r *rand.Rand, n int) [][]float64 {
    q := identity(n)
    if r.Intn(2) == 0 {
        q[n-1][n-1] = -1
    }
    for s := n - 2; s >= 0; s-- { // the size is k = n - s
        w, l := make([]float64, n), 0.0
        for l == 0 { // a zero vector has no direction
            for i := s; i < n; i++ {
                w[i] = r.NormFloat64()
            }
            l = norm(w)
        }
        for i := range w {
            w[i] = -w[i] / l
        }
        w[s]++ // now w = e - v
        reflect(q, w, s)
    }
    return q
}
```

::: example ex:lhaa-tests (Ba phép kiểm thử)
Một phép kiểm thử với các số ngẫu nhiên phải tính đến sự may rủi. Trung bình của $N$ kết quả độc lập có sai số chuẩn $s/\sqrt N$, ở đó $s^2$ là phương sai của một kết quả. Các phép kiểm thử của gói mã dùng các hạt giống cố định. Với 100,000 phép quay ngẫu nhiên, góc trung bình là $126.57^\circ$, với sai số chuẩn $0.12^\circ$. Trung bình chính xác là $126.48^\circ$. Với các mômen @eq:lhaa-moments, ta lấy 20,000 ma trận cho mỗi $n$:

| $n$ | trung bình của $g_{11}^2$ | chính xác | trung bình của $g_{11}^4$ | chính xác |
| --- | --- | --- | --- | --- |
| $3$ | $0.3356$ | $0.3333$ | $0.2020$ | $0.2000$ |
| $4$ | $0.2493$ | $0.2500$ | $0.1240$ | $0.1250$ |
| $5$ | $0.2010$ | $0.2000$ | $0.0858$ | $0.0857$ |

Cả sáu số lệch khỏi các số chính xác ít hơn $2$ sai số chuẩn. Các phần tử của $Q^{\mathsf{T}}Q - I$ có giá trị tuyệt đối nhiều nhất $10^{-12}$, và khoảng một nửa các định thức là $1$.
:::

::: check chk:lhaa-computing
1. Với $n$ nào thì @alg:lhaa-subgroup với $\varepsilon = 1$ cho một ma trận có định thức $1$ với xác suất $1$?
2. @alg:lhaa-subgroup dùng bao nhiêu số chuẩn tắc, và @prop:lhaa-qr dùng bao nhiêu?
3. Đổi bước 1 của @alg:lhaa-random-rotation: chọn $x$ đều trong hình lập phương $[-1, 1]^4$. Ta có thể loại bỏ những điểm nào để được phân phối đúng?
:::
