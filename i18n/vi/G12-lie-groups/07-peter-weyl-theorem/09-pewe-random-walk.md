---
title: "Trở lại bước ngẫu nhiên"
source: content/G12-lie-groups/07-peter-weyl-theorem/09-pewe-random-walk.md
source_hash: "c944e1d1"
translator: agent
reviewed_by: ""
---

Cho $\mu$ là một độ đo xác suất trên các tập Borel của nhóm compact $G$, và cho $g_1, g_2, \dots$ là các phần tử ngẫu nhiên độc lập có phân phối $\mu$. Ta hỏi phân phối $\mu_n$ của tích $g_n \cdots g_1$ cách độ đo Haar bao xa. [Khoảng cách biến phân toàn phần]{.idx} là hiệu xác suất lớn nhất mà một phép thử bất kỳ có thể tìm ra:
$$ d_{TV}(\mu_n, \mu_G) = \sup_A |\mu_n(A) - \mu_G(A)| . $$ {#eq:pewe-tv}
Nếu $\mu_n$ có một mật độ $p$ thì cận trên đúng đạt được tại $A = \{p > 1\}$. Vì $\int (p - 1) \, dg = 0$, nó là $\frac12\int_G |p - 1| \, dg$.

Cho $\mu$ bất biến dưới phép liên hợp, như với một trục ngẫu nhiên và một góc cố định. Trên một biểu diễn bất khả quy $V$, trung bình $\int g|_V \, d\mu(g)$ khi đó giao hoán với $G$. Vậy nó là vô hướng
$$ r_V = \frac{1}{d_V}\int_G \chi_V \, d\mu , \qquad |r_V| \le 1 . $$ {#eq:pewe-factor}
Trung bình của một tích các ma trận độc lập là tích của các trung bình. Vậy trung bình của $g_n \cdots g_1$ trên $V$ là $r_V^n$.

::: theorem thm:pewe-random-walk (Khoảng cách đến độ đo Haar) {lean="none: chứng minh cần công thức Plancherel cho các nhóm compact, mà thư viện này chưa phát biểu"}
Cho $\mu$ là một độ đo xác suất trên một nhóm compact $G$, bất biến dưới phép liên hợp, và cho $n \ge 1$.

1. Nếu $\displaystyle B_n = \sum_{V \ne 1} d_V^2\,|r_V|^{2n} < \infty$, ở đó tổng chạy trên các $V \in \widehat G$ không tầm thường, thì $\mu_n$ có mật độ
$$ p_n = \sum_{V \in \widehat G} d_V \, \overline{r_V}^{\,n}\chi_V \in L^2(G) , \qquad \text{và} \quad d_{TV}(\mu_n, \mu_G) \le \tfrac12\sqrt{B_n} . $$ {#eq:pewe-walk-bound}
2. Với mỗi $V \in \widehat G$ không tầm thường, ta có $d_{TV}(\mu_n, \mu_G) \ge \frac12|r_V|^n$.
:::

::: proof
1\. Các đặc trưng trực chuẩn, nên chuỗi hội tụ trong $L^2(G)$ và $\lVert p_n - 1 \rVert^2 = B_n$. Cho $\varphi(g) = \langle v, gw \rangle$ là một hệ số của $V$. Khi đó $\int \varphi \, d\mu_n = r_V^n\langle v, w \rangle$. Trong $\int \varphi\,p_n \, dg$, chỉ có số hạng với đặc trưng $\overline{\chi_V}$ đóng góp, do tính trực giao. Số hạng này ứng với $\overline V$, với nhân tử $r_{\overline V} = \overline{r_V}$. Theo @eq:pewe-orthogonality, $\int \overline{\chi_V}\,\varphi \, dg = \langle v, w \rangle/d_V$. Vậy $\int \varphi\,p_n \, dg = d_V \, r_V^n\langle v, w \rangle/d_V = r_V^n\langle v, w \rangle$. Hai tích phân bằng nhau trên $\mathcal{R}(G)$. Theo @thm:pewe-peter-weyl, chúng bằng nhau trên $C(G)$. Hàm $p_n$ là hàm thực, vì các số hạng của $V$ và $\overline V$ liên hợp với nhau. Viết $p_n = p^+ - p^-$ với $p^\pm \ge 0$. Khi đó các độ đo $\mu_n + p^- dg$ và $p^+ dg$ cho mỗi hàm liên tục cùng một tích phân, nên chúng bằng nhau (@thm:rmk-regular và @thm:rmk-riesz). Do đó $\mu_n = p_n \, dg$. Cuối cùng, $\int |p_n - 1| \, dg \le \lVert p_n - 1 \rVert$.

2\. Hàm $\psi = \chi_V/d_V$ có $|\psi| \le 1$, $\int \psi \, d\mu_G = 0$ và $\int \psi \, d\mu_n = r_V^n$. Với một $c$ thích hợp có $|c| = 1$, phần thực $u$ của $c\psi$ có các trung bình $0$ và $|r_V|^n$. Khi đó $-1 \le u \le 1$. Với $-1 < s < 1$, xác suất của tập $\{u > s\}$ theo $\mu_n$ và theo $\mu_G$ khác nhau nhiều nhất là $d_{TV}$. Vì $\int u \, d\nu = -1 + \int_{-1}^1 \nu(u > s) \, ds$ với mỗi độ đo xác suất $\nu$, ta được $|r_V|^n \le 2\,d_{TV}$.
:::

Giả sử $B_k$ hữu hạn với một $k$ nào đó. Khi đó trong các nhân tử với $V \ne 1$ có một giá trị tuyệt đối lớn nhất $r$, và $B_n \le r^{2(n - k)}B_k$ với $n > k$. Vậy khoảng cách nằm giữa $\frac12r^n$ và một hằng số nhân với $r^n$, và $r$ quyết định tốc độ.

::: example ex:pewe-quarter (Các phép xoay góc $90^\circ$)
Với một phép xoay góc $\alpha$ quanh một trục ngẫu nhiên đều, nhân tử của $V_{2l}$ là $r_l = \chi_{2l}(\alpha)/(2l + 1)$ (@eq:pewe-chi). Với $\alpha = 90^\circ$, các nhân tử là
$$ 1, \; \tfrac13, \; -\tfrac15, \; -\tfrac17, \; \tfrac19, \; \tfrac1{11}, \; \dots \qquad (l = 0, 1, 2, \dots) , $$ {#eq:pewe-quarter}
vì $\sin(2l + 1)45^\circ = \pm\sin 45^\circ$. Vậy $B_n = \sum_{l \ge 1} (2l + 1)^{2 - 2n}$. Với $n = 1$, tổng là vô hạn, và không có mật độ: góc luôn là $90^\circ$, và khoảng cách là $1$. Với $n \ge 2$, các tổng đã biết: $B_2 = \frac{\pi^2}8 - 1$, $B_3 = \frac{\pi^4}{96} - 1$ và $B_4 = \frac{\pi^6}{960} - 1$.

| $n$ | $B_n$ | $\frac12\sqrt{B_n}$ | $d_{TV}(\mu_n, \mu_G)$ | $\frac12 \cdot 3^{-n}$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.2337$ | $0.2417$ | $0.1154$ | $0.0556$ |
| $3$ | $0.01468$ | $0.0606$ | $0.0537$ | $0.0185$ |
| $4$ | $0.001447$ | $0.0190$ | $0.0143$ | $0.0062$ |
| $5$ | $0.000155$ | $0.0062$ | $0.0054$ | $0.0021$ |

Sau bốn lần xoay, không phép thử nào về vị trí có lợi thế lớn hơn $0.0191$. Về lâu dài, mỗi lần xoay thêm chia khoảng cách cho khoảng $3$ (@fig:pewe-walk).
:::

::: figure fig:pewe-walk {fig=g12-pewe-walk width=0.9}
Bước ngẫu nhiên với các phép xoay góc $90^\circ$. Cận trên của @thm:pewe-random-walk (hình vuông), khoảng cách đúng (chấm) và cận dưới $\frac12 \cdot 3^{-n}$ (vòng tròn) theo số $n$ lần xoay, với thang lôgarit.
:::

Để tính khoảng cách đúng, ta cần các mật độ. Sau hai lần xoay, @eq:pewe-two-turns cho $p_2 = \pi/(4\sin\frac\theta2)$, một hàm không bị chặn. Với ba lần xoay, ta dùng tổng $\sum_{l \ge 0} \cos((2l + 1)x)/(2l + 1)^2 = \frac{\pi^2}8 - \frac{\pi x}4$ với $0 \le x \le \pi$. Thay $(2l + 1)r_l = \sqrt2\sin(2l + 1)\frac\pi4$ và @eq:pewe-chi vào chuỗi của $p_3$, rồi dùng công thức tích của các sin:
$$ p_3(\theta) = \frac{\sqrt2\,\pi}8 \cdot \frac{\min(\theta, \frac\pi2)}{\sin\frac\theta2} . $$ {#eq:pewe-three-turns}
Nhân với $(1 - \cos\theta)/\pi$ để được mật độ của góc, $\frac{\sqrt2}4\min(\theta, \frac\pi2)\sin\frac\theta2$ (@fig:pewe-series).

::: figure fig:pewe-series {fig=g12-pewe-series width=1.0}
Mật độ của góc sau 2 lần xoay (bên trái) và sau 3 lần xoay (bên phải) với góc $90^\circ$. Nét đậm: mật độ đúng. Nét mảnh: các tổng riêng của @eq:pewe-walk-bound với $l \le 2$ và $l \le 8$. Nét đứt: độ đo Haar.
:::

::: pitfall pit:pewe-finite-steps
Nếu $\mu$ tập trung trên hữu hạn phép quay thì mỗi $\mu_n$ cũng vậy, và $d_{TV}(\mu_n, \mu_G) = 1$ với mọi $n$. Trung bình của các hàm liên tục vẫn có thể hội tụ đến trung bình theo độ đo Haar.
:::

::: algorithm alg:pewe-walk (Cận trên và mô phỏng)
**Đầu vào:** góc $\alpha \in (0, \pi]$ của một lần xoay, số $n$ lần xoay, một bậc $L$. **Đầu ra:** một cận trên cho khoảng cách ($n \ge 2$), và một góc ngẫu nhiên sau $n$ lần xoay.

1. Cộng $(2l + 1)^2r_l^{2n}$ với $1 \le l \le L$.
2. Vì $|(2l + 1)r_l| \le 1/\sin\frac\alpha2$, các số hạng với $l > L$ thêm nhiều nhất $\dfrac{(2L + 1)^{3 - 2n}}{2(2n - 3)\sin^{2n}\frac\alpha2}$ vào tổng $B_n$. Cộng thêm cả số này, rồi lấy một nửa căn bậc hai.
3. Với mô phỏng, bắt đầu từ quaternion $1$. Ở mỗi bước, chọn một trục ngẫu nhiên $\mathbf{n}$ có phân phối đều, và nhân từ bên trái với $\cos\frac\alpha2 + \sin\frac\alpha2\,\mathbf{n}$.
:::

```go file=examples/G12/peterweyl/walk.go region=walk
func AngleAfter(r *rand.Rand, a float64, n int) float64 {
    w, x, y, z := 1.0, 0.0, 0.0, 0.0
    c, s := math.Cos(a/2), math.Sin(a/2)
    for range n {
        h, phi := 2*r.Float64()-1, 2*math.Pi*r.Float64()
        k := s * math.Sqrt(1-h*h)
        p, q, t := k*math.Cos(phi), k*math.Sin(phi), s*h
        w, x, y, z = c*w-p*x-q*y-t*z, c*x+p*w+q*z-t*y,
            c*y+q*w+t*x-p*z, c*z+t*w+p*y-q*x
    }
    return 2 * math.Atan2(math.Sqrt(x*x+y*y+z*z), math.Abs(w))
}
```

Hàm `Bound` của gói làm các bước 1 và 2. Một phép kiểm thử thực hiện bước ngẫu nhiên 100,000 lượt, mỗi lượt gồm ba lần xoay, và xếp các góc vào $20$ khoảng. Trong mỗi khoảng, mật độ đo được khác @eq:pewe-three-turns ít hơn $0.02$.

::: check chk:pewe-random-walk
1. Tìm các nhân tử $r_l$ với các phép xoay nửa vòng, $\alpha = 180^\circ$. Bước ngẫu nhiên này có gì đặc biệt?
2. Theo cận trên, cần bao nhiêu lần xoay góc $90^\circ$ để khoảng cách nhiều nhất là $10^{-3}$?
3. Cho $\mu$ là độ đo Haar trên một nhóm con chuẩn tắc đóng $N$. $r_V$ có thể nhận những giá trị nào?
:::
