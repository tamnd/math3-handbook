---
title: "Tính toán"
source: content/P7-mathematical-statistics/06-delta-method/11-dlth-computing.md
source_hash: "ab74b2fd"
translator: agent
reviewed_by: ""
---

Một chương trình có thể áp dụng phương pháp delta mà không cần công thức của đạo hàm. Theo @thm:dlth-delta, sai số của $\varphi(\bar X)$ gần bằng trung bình của các số $\dot\varphi \, (X_i - \mu)$. Ta thay $\mu$ bằng $\bar X$ và thay đạo hàm bằng một tỉ số sai phân.

::: algorithm alg:dlth-delta (Phương pháp delta với đạo hàm số)
Đầu vào: các hàng $x_1, \ldots, x_n \in \mathbb{R}^d$ và một hàm $\varphi$. Đầu ra: ước lượng và sai số chuẩn của nó.

1. Tính trung bình $m$ của các hàng và ước lượng $\varphi(m)$.
2. Với mỗi $j$, đặt $g_j = \big( \varphi(m + h e_j) - \varphi(m - h e_j) \big) / 2h$ với $h$ nhỏ.
3. Sai số chuẩn là $\frac1n \big( \sum_i (g \cdot (x_i - m))^2 \big)^{1/2}$.
:::

```go file=examples/P7/asymp/asymp.go region=delta
g := make([]float64, len(m)) // the derivative of phi at the mean m
for j := range m {
    h := 1e-5 * (1 + math.Abs(m[j]))
    up, down := slices.Clone(m), slices.Clone(m)
    up[j] += h
    down[j] -= h
    g[j] = (phi(up) - phi(down)) / (2 * h)
}
sum := 0.0
for _, x := range rows {
    d := 0.0
    for j := range m {
        d += g[j] * (x[j] - m[j])
    }
    sum += d * d
}
return phi(m), math.Sqrt(sum) / float64(len(rows))
```

Chương trình không lưu ma trận hiệp phương sai nào. Sai số của bước 2 có cấp $h^2$ do công thức Taylor và có cấp $10^{-16}/h$ do làm tròn, nên $h$ gần $10^{-5}$ là tốt.

## Thêm hai khoảng

*Tỉ số hợp lý.* Tập $\{ t : Q_n^L(t) \le 3.841 \}$ là một khoảng nếu $Q_n^L$ giảm cho đến ước lượng rồi tăng sau đó. Hàm `Ends` tìm hai đầu mút của khoảng này bằng phương pháp chia đôi.

*Bootstrap-t.* Rút $B$ mẫu từ dữ liệu, và với mỗi mẫu tính $t^* = (\varphi(\bar X^*) - \varphi(\bar X))/\mathrm{se}^*$ với sai số chuẩn của chính mẫu đó, lấy từ @alg:dlth-delta. Các phân vị của các giá trị $t^*$ thay cho $\pm 1.96$. Phân vị trên cho đầu mút dưới.

```go file=examples/P7/asymp/asymp.go region=bootstrap
t, star := make([]float64, B), make([][]float64, len(rows))
for i := range t {
    for j := range star {
        star[j] = rows[rng.IntN(len(rows))]
    }
    e, s := Delta(star, phi)
    t[i] = (e - est) / s
}
slices.Sort(t)
k := int(alpha / 2 * float64(B))
return est - t[B-1-k]*se, est - t[k]*se
```

::: example ex:dlth-three-intervals (Bốn khoảng cho một hệ số tương quan)
Với một hệ số tương quan, các hàng là $(x, y, x^2, y^2, xy)$, và $\varphi$ là hàm trong @ex:dlth-correlation. Với các cặp chuẩn, ta có thể tính bằng tay các kỳ vọng và phương sai tốt nhất ứng với một $\rho$ cố định, và $Q_n^L(\rho) = n \ln \frac{(1 - \rho r)^2}{(1 - \rho^2)(1 - r^2)}$. Ta mô phỏng $50$ cặp chuẩn và hiệu chỉnh chúng bằng một ánh xạ tuyến tính để có đúng $r = 0.6$.

| Phương pháp | Khoảng | Cần các cặp chuẩn |
| --- | --- | --- |
| phương pháp delta, sai số chuẩn $0.0900$ | $(0.424, 0.776)$ | không |
| tỉ số hợp lý | $(0.392, 0.750)$ | có |
| bootstrap-t, $B = 4000$ | $(0.367, 0.782)$ | không |
| lôgarit của Fisher | $(0.386, 0.753)$ | có |

Khoảng thứ nhất đối xứng quanh $0.6$, nhưng phân phối của $r$ bị lệch (@fig:dlth-correlation). Ba khoảng kia kéo dài hơn về bên trái. Khoảng theo tỉ số hợp lý gần với khoảng của Fisher mà không cần chọn thang đo. Khoảng bootstrap-t là khoảng rộng nhất.
:::

Phương pháp thứ nhất và phương pháp thứ ba phụ thuộc vào thang đo: chúng cho các khoảng khác nếu ta xuất phát từ $z(\varphi)$. Phương pháp tỉ số hợp lý không phụ thuộc vào thang đo (@exr:dlth-invariance).

::: check chk:dlth-computing
1. Với $d = 1$ và $\varphi(x) = x$, @alg:dlth-delta trả về gì?
2. Vì sao phân vị trên của $t^*$ cho đầu mút dưới của khoảng?
3. Phương pháp bootstrap-t tính giá trị của $\varphi$ bao nhiêu lần với $d = 5$ và $B = 4000$?
:::
