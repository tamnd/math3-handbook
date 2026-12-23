---
title: "Tính phổ"
source: content/N12-spectral-theory/08-essential-spectrum/09-essp-computing.md
source_hash: "94d370fc"
translator: agent
reviewed_by: ""
---

Máy tính chỉ thấy các ma trận, và một ma trận không có phổ cốt yếu. Đặt $H = -\frac{d^2}{dx^2} + V$ vào hộp $(-L, L)$ với điều kiện Dirichlet và thay $-u''$ bằng tỉ sai phân $(2u_j - u_{j+1} - u_{j-1})/h^2$ tại các điểm $x_j = -L + jh$, $j = 1, \ldots, N$, với $(N + 1) h = 2L$ và $u_0 = u_{N+1} = 0$. Ta được ma trận đối xứng ba đường chéo $T$ với đường chéo $2/h^2 + V(x_j)$ và các phần tử $-1/h^2$ ở cạnh nó. Với $V = 0$, các trị riêng của nó là $\frac{4}{h^2} \sin^2 \frac{k\pi h}{4L}$, gần với $(\frac{k\pi}{2L})^2$ khi $k \ll L/h$: chúng lấp đầy $[0, \infty)$ ngày càng dày khi $L$ tăng.

Phép khử Gauss không đổi chỗ các hàng viết $T - x = L_0 D L_0^{T}$ với $L_0$ là ma trận tam giác dưới có đường chéo gồm các số $1$ và $D$ là ma trận đường chéo, với các phần tử trụ $d_1 = a_1 - x$ và $d_j = a_j - x - b^2/d_{j-1}$, trong đó $a_j$ là các phần tử đường chéo và $b = -1/h^2$. Số trị riêng âm của một ma trận đối xứng $S$ là số chiều lớn nhất của một không gian con mà trên đó $\langle y, S y \rangle < 0$ với $y \ne 0$, và $y \mapsto L_0^{T} y$ biến các không gian con như thế của $T - x$ thành các không gian con như thế của $D$. Vậy số phần tử trụ âm là số trị riêng của $T$ nhỏ hơn $x$, và phép chia đôi theo $x$ tìm được từng trị riêng. Nếu một phần tử trụ bằng $0$, chương trình thay nó bằng $-10^{-300}$. Điều này cho số đếm ứng với $x$ được dịch lên một lượng rất nhỏ, chỉ khác số đếm ứng với $x$ khi $x$ là một trị riêng, và phép chia đôi không cần xử lý chính xác các trường hợp bằng nhau.

::: algorithm alg:essp-box-eigenvalues (Các trị riêng trong hộp bằng phép chia đôi Sturm)
1. đầu vào: $V$, hộp $L$, bước $h$ và chỉ số $k \ge 0$
2. đặt $a_j = 2/h^2 + V(x_j)$ với $j = 1, \ldots, N$ và $b = -1/h^2$
3. lấy $[\ell, r]$ chứa $\sigma(T)$, chẳng hạn $\ell = \min_j a_j - 2|b|$ và $r = \max_j a_j + 2|b|$
4. lặp lại cho đến khi $r - \ell$ nhỏ: đặt $x = (\ell + r)/2$, đếm các phần tử trụ âm $d_j$ của $T - x$, và đặt $r = x$ nếu số đếm lớn hơn $k$, nếu không thì đặt $\ell = x$
5. trả về $(\ell + r)/2$, trị riêng thứ $k$ khi đếm từ $0$
:::

```go file=examples/N12/essential/essential.go region=sturm
d := 1.0
for j, a := range t.Diag {
    if j == 0 {
        d = a - x
    } else {
        d = a - x - b2/d
    }
    if d == 0 {
        d = -1e-300
    }
    if d < 0 {
        count++
    }
}
```

Với giếng $-2 \operatorname{sech}^2 x$ của @sec:essp-opening, với $h = 10^{-3}$:

| $L$ | $E_0$ | $E_1$ | $E_2$ |
| --- | --- | --- | --- |
| $2.5$ | $-0.94360371$ | $0.86647710$ | $2.79453016$ |
| $5$ | $-0.99963658$ | $0.15072171$ | $0.57464654$ |
| $10$ | $-1.00000002$ | $0.03039448$ | $0.12083551$ |
| $20$ | $-1.00000004$ | $0.00683327$ | $0.02731386$ |

Trị riêng ở dưới $0$ ổn định dần tại $-1$. Hàm riêng $\operatorname{sech} x$ có cỡ $e^{-L}$ tại các vách, và sai số có cỡ $e^{-2L}$ cho tới khi sai số $O(h^2)$ của tỉ sai phân, ở đây là $4 \cdot 10^{-8}$, chiếm ưu thế. Các trị riêng ở trên $0$ giảm về $0$ như $L^{-2}$ và xích lại gần nhau, như các trị riêng trong hộp của $V = 0$. Khi qua giới hạn, chúng lấp đầy $[0, \infty) = \sigma_{ess}$, và không số nào trong chúng là một trị riêng của $H$ (@fig:essp-box). Một trị riêng tính được mà không di chuyển khi $L$ tăng là một ứng viên của $\sigma_d$; một trị riêng di chuyển như $L^{-2}$ thuộc phần liên tục.

::: figure fig:essp-box {fig=n12-essp-box width=0.95}
(a) Các trị riêng thấp nhất của $-\frac{d^2}{dx^2} - 6 \operatorname{sech}^2 x$ trên $(-L, L)$ theo $L \in [0.5, 12]$. Hai trị riêng ổn định dần tại $-4$ và $-1$ (nét đứt); các trị riêng khác giảm về $0$. (b) Khoảng cách từ hai trị riêng thấp nhất tới giá trị của chúng tại $L = 20$, trên thang lôgarit, theo $L$, với các độ dốc $e^{-4L}$ và $e^{-2L}$ (đường chấm).
:::

Với một ma trận Jacobi tuần hoàn, @eq:essp-discriminant biến việc tìm các dải thành một bài toán một biến. Ma trận đơn đạo là tích của $p$ ma trận cỡ $2$, nên tính $\Delta(E)$ tốn $O(p)$ phép toán.

::: algorithm alg:essp-bands (Các dải từ biệt thức)
1. đầu vào: một chu kỳ $v(0), \ldots, v(p - 1)$ và cỡ lưới $m$
2. với $E$ trong một lưới gồm $m + 1$ điểm của $[\min v - 3, \max v + 3]$, tính $\Delta(E)$ là vết của $M_{p-1} \cdots M_0$
3. với mỗi bước lưới mà $g(E) = |\Delta(E)| - 2$ đổi dấu, tìm không điểm của $g$ bằng phép chia đôi
4. trả về các đoạn giữa các không điểm liên tiếp mà trên đó $g \le 0$
:::

```go file=examples/N12/essential/essential.go region=discriminant
a, b, c, d := 1.0, 0.0, 0.0, 1.0
for _, vn := range v {
    a, b, c, d = (e-vn)*a-c, (e-vn)*b-d, a, b
}
```

```go file=examples/N12/essential/essential.go region=bands
var bands [][2]float64
step := (hi - lo) / float64(grid)
start, inside := lo, g(lo) <= 0
prev := lo
for i := 1; i <= grid; i++ {
    t := lo + float64(i)*step
    switch {
    case !inside && g(t) <= 0:
        start, inside = edge(prev, t), true
    case inside && g(t) > 0:
        bands = append(bands, [2]float64{start, edge(t, prev)})
        inside = false
    }
    prev = t
}
if inside {
    bands = append(bands, [2]float64{start, hi})
}
```

Ở đây $\sigma(H) \subset [\min v - 2, \max v + 2]$, vì $\lVert H - M_v \rVert \le 2$. Lưới có thể bỏ sót một dải hay một khe ngắn hơn bước của nó. @thm:essp-floquet-bloch cho một phép kiểm tra: có nhiều nhất $p$ dải, và các đầu mút của chúng là các trị riêng của $H(0)$ và $H(\pi)$, tại đó $\Delta = \pm 2$. Với $v = (a, -a)$, thuật toán trả về $[-\sqrt{a^2 + 4}, -|a|]$ và $[|a|, \sqrt{a^2 + 4}]$ chính xác tới $10^{-12}$. Với $v = (1, -\frac12, 2)$, nó trả về ba dải
$$ [-1.52101, -1.08378] , \qquad [0.44029, 1.35772] , \qquad [2.66329, 3.14350] . $$
Cũng cách tìm ấy theo biến $k$, với $\Delta = 2 \cos k + \frac{\alpha}{k} \sin k$, cho các dải Kronig-Penney. Với $\alpha = 5$, theo $k$ chúng là $[1.86151, \pi]$, $[4.21275, 2\pi]$, $[6.97179, 3\pi]$ và $[9.91860, 4\pi]$, và các khe ở trên $\pi$, $2\pi$, $3\pi$ và $4\pi$ có các độ rộng $1.071$, $0.689$, $0.494$ và $0.381$.

::: check chk:essp-computing
1. Vì sao ma trận của hộp chỉ có trị riêng $-1$ một cách xấp xỉ, trong khi $-1 \in \sigma_d(H)$ một cách chính xác?
2. Vì sao số dải mà @alg:essp-bands trả về nhiều nhất là $p$?
:::
