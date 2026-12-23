---
title: "Các mở rộng khác"
source: content/N12-spectral-theory/06-quadratic-forms/07-qfrm-extensions.md
source_hash: "cbf720bd"
translator: agent
reviewed_by: ""
---

Các dạng đóng có cùng biểu thức và miền xác định lớn hơn cho các mở rộng tự liên hợp khác (@fig:qfrm-extensions).

::: example ex:qfrm-interval-forms (Ba dạng cho một biểu thức)
Trên $L^2(0, 1)$, xét ba dạng với biểu thức $\int_0^1 |u'|^2$.

1. *Dirichlet.* Dạng $q_D(u) = \int_0^1 |u'|^2$ trên $H_0^1(0, 1)$. Toán tử của nó là $A_D$, theo @ex:qfrm-friedrichs-interval.
2. *Neumann.* Dạng $q_N(u) = \int_0^1 |u'|^2$ trên $H^1(0, 1)$. Chuẩn của dạng là chuẩn đồ thị của toán tử đóng $-i \frac{d}{dx}$ trên $H^1(0, 1)$, nên $q_N$ đóng. Nếu $q_N(u, v) = \langle u, f \rangle$ với mọi $u \in H^1(0, 1)$, thì $u \in C_c^\infty(0, 1)$ cho $-v'' = f$, nên $v \in H^2(0, 1)$ (@lem:sadj-weak-derivative). Tích phân từng phần với $u$ tổng quát thì còn lại $\overline{u(1)} v'(1) - \overline{u(0)} v'(0) = 0$: đó là toán tử Neumann của @sec:sadj-extensions, với điều kiện tự nhiên $v'(0) = v'(1) = 0$.
3. *Robin.* Dạng $q_h(u) = \int_0^1 |u'|^2 + h \big( |u(0)|^2 + |u(1)|^2 \big)$ trên $H^1(0, 1)$, với $h$ thực. Theo @eq:ubd-ftc, $|u(0)| \le |u(x)| + \delta^{1/2} \lVert u' \rVert$ với $x \le \delta \le 1$, và lấy trung bình theo $x \in [0, \delta]$ thì được $|u(0)|^2 \le 2\delta \lVert u' \rVert^2 + \frac{2}{\delta} \lVert u \rVert^2$. Với $2\delta = \varepsilon$,
$$ |u(0)|^2 \le \varepsilon \lVert u' \rVert^2 + \frac{4}{\varepsilon} \lVert u \rVert^2 \qquad (0 < \varepsilon \le 2) , $$ {#eq:qfrm-trace-bound}
và ta có đánh giá tương tự tại $1$. Với $\varepsilon = 1 / (4|h|)$ khi $|h| \ge \frac18$, $q_h(u) \ge \frac12 \lVert u' \rVert^2 - 32 h^2 \lVert u \rVert^2$, và với $\varepsilon = 2$ khi $|h| < \frac18$, $q_h(u) \ge \frac12 \lVert u' \rVert^2 - 4|h| \lVert u \rVert^2$; trong cả hai trường hợp $q_h(u) \ge -(32 h^2 + 1) \lVert u \rVert^2$. Vậy $q_h$ bị chặn dưới, với chuẩn của dạng tương đương với chuẩn của $H^1(0, 1)$, và đóng. Tích phân từng phần như trong mục 2 thì còn lại $\overline{u(1)} (v'(1) + h v(1)) - \overline{u(0)} (v'(0) - h v(0)) = 0$, tức là các điều kiện Robin $v'(0) = h v(0)$ và $v'(1) = -h v(1)$ của @sec:sadj-extensions.

Với $h \ge 0$ các dạng này được sắp thứ tự: $q_D = q_h$ trên $H_0^1(0, 1)$, và $q_h \ge q_N$ trên $H^1(0, 1)$. Theo phần 1 của @thm:qfrm-representation, $0 = \lambda_1(q_N) \le \lambda_1(q_h) \le \lambda_1(q_D) = \pi^2$, và $\lambda_1(q_h)$ tăng theo $h$. Theo @alg:sadj-robin-eigenvalues, $\lambda_1(q_h)$ là $6.9047$ với $h = 10$ và $9.4865$ với $h = 100$.
:::

::: figure fig:qfrm-extensions {fig=n12-qfrm-extensions width=0.95}
Các hàm riêng đầu tiên của các mở rộng tự liên hợp của $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, được chuẩn hóa trong $L^2$. (a) Hàm Dirichlet $\sqrt 2 \sin \pi x$, các hàm Robin với $h = 1$ và $h = 10$, và hằng số Neumann $1$. (b) Mở rộng Krein: trị riêng $0$ có hai hàm riêng $1$ và $\sqrt{12} (x - \frac12)$.
:::

Trên một hình hộp $R$, dạng Robin $\int_R |\nabla u|^2 + h \int_{\partial R} |u|^2 \, dS$, xét trên các hàm trơn tới tận biên, là đóng hóa được: @eq:qfrm-trace-bound trên mỗi đoạn thẳng song song với một trục chặn $\int_{\partial R} |u|^2$ bởi $\varepsilon \lVert \nabla u \rVert^2 + C_\varepsilon \lVert u \rVert^2$. Với $\varepsilon |h| \le \frac12$, chuẩn của dạng vì thế tương đương với chuẩn $(\lVert \nabla u \rVert^2 + \lVert u \rVert^2)^{1/2}$ của $H^1(R)$. Do đó số hạng biên thác triển liên tục lên bao đóng của các hàm này trong $H^1(R)$, và dạng thu được đóng trên đó. Nếu $\varphi_j$ là một hàm riêng Robin của $(0, a_j)$ với trị riêng $\lambda_j$, thì tích phân từng phần cho thấy $v(x) = \prod_j \varphi_j(x_j)$ có $q(u, v) = \langle u, (\lambda_1 + \cdots + \lambda_n) v \rangle$, và theo phần 4 của @thm:qfrm-representation, $v$ là một hàm riêng.

## Mở rộng nhỏ nhất

Với các toán tử tự liên hợp $B, C \ge 0$, ta viết $B \le C$ nếu $Q(C) \subset Q(B)$ và $q_B(u) \le q_C(u)$ với $u \in Q(C)$, trong đó $q_B$ và $q_C$ là các dạng đóng của chúng.

::: theorem thm:qfrm-krein (Mở rộng Krein)
Cho $S$ là một toán tử đối xứng có miền xác định trù mật với $S \ge c > 0$. Có một mở rộng tự liên hợp $A_K \ge 0$ của $S$ sao cho mọi mở rộng tự liên hợp $B \ge 0$ của $S$ thỏa mãn $A_K \le B \le A_F$. Miền xác định của nó là tổng trực tiếp $D(A_K) = D(\bar S) + \ker S^*$, và $A_K (x + k) = \bar S x$.
:::

Toán tử này là **mở rộng Krein** của $S$ [@krein1947]; ta không chứng minh định lý. Các mở rộng tự liên hợp không âm của $S$ là đúng các toán tử nằm giữa $A_K$ và $A_F$, và $\ker A_K = \ker S^*$.

::: example ex:qfrm-krein-interval (Mở rộng Krein trên một khoảng)
Cho $S = -\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, với $S \ge \pi^2$. Theo @sec:sadj-extensions, $D(\bar S)$ là tập các $u \in H^2(0, 1)$ với $u(0) = u'(0) = u(1) = u'(1) = 0$, và $\ker S^*$ được sinh bởi $1$ và $x$. Một hàm $s + a + b x$ với $s \in D(\bar S)$ có $u'(0) = u'(1) = b = u(1) - u(0)$, nên
$$ D(A_K) = \{ u \in H^2(0, 1) : u'(0) = u'(1) = u(1) - u(0) \} , $$
vì cả hai vế có đối chiều $2$ trong $H^2(0, 1)$. Trị riêng $0$ có các hàm riêng $1$ và $x$. Các hàm riêng chẵn còn lại là $\cos 2\pi j (x - \frac12)$ với các trị riêng $4\pi^2 j^2$, và các hàm riêng lẻ là $\sin k (x - \frac12)$ với $\tan \frac k2 = \frac k2$, đầu tiên tại $k \approx 8.9868$. Vậy phổ bắt đầu bằng $0, 0, 39.478, 80.763, 157.914$, còn phổ của $A_F = A_D$ bắt đầu tại $\pi^2$ (@fig:qfrm-friedrichs).
:::

## Tính các trị riêng Robin

Dạng cho phép tính các trị riêng Robin của @alg:sadj-robin-eigenvalues mà không cần công thức nào cho các hàm riêng. Các hàm liên tục trên $[0, 1]$ và tuyến tính trên mỗi đoạn $[x_{i-1}, x_i]$, $x_i = i/N$, nằm trong $H^1(0, 1)$. Trong cơ sở gồm các hàm lều, dạng và tích trong là ma trận độ cứng $K$ và ma trận khối lượng $M$. Với $\ell = 1/N$,
$$ K = \frac1\ell \operatorname{tridiag}(-1, 2, -1) + h (E_{00} + E_{NN}) , \qquad M = \frac\ell6 \operatorname{tridiag}(1, 4, 1) , $$
trừ hai phần tử ở góc trên bên trái và góc dưới bên phải: ở ma trận thứ nhất chúng là $1/\ell$ và ở $M$ chúng là $\ell/3$. Ở đây $E_{ii}$ có phần tử bằng một tại vị trí tương ứng trên đường chéo và bằng không ở mọi vị trí khác. Theo nguyên lý Ritz của Chương 9, các trị riêng của $K x = \lambda M x$ là các cận trên của các trị riêng Robin.

::: algorithm alg:qfrm-robin (Các trị riêng Robin bằng phần tử hữu hạn)
1. đầu vào: tham số $h$, số khoảng $N$, chỉ số $k$ của trị riêng, một ngưỡng sai số $\tau$
2. lập các đường chéo của $K$ và $M$ như trên, cỡ $N + 1$
3. định nghĩa $\operatorname{count}(\sigma)$: thực hiện phép phân tích $L D L^T$ của ma trận ba đường chéo $K - \sigma M$, với $d_0 = a_0$ và $d_i = a_i - b_{i-1}^2 / d_{i-1}$, và trả về số các $d_i < 0$
4. cho $\mathrm{lo} = -32 h^2 - 1$ và $\mathrm{hi} = 1$; nhân đôi $\mathrm{hi}$ cho tới khi $\operatorname{count}(\mathrm{hi}) \ge k$
5. chừng nào $\mathrm{hi} - \mathrm{lo} > \tau$: đặt $\sigma = (\mathrm{lo} + \mathrm{hi})/2$; nếu $\operatorname{count}(\sigma) \ge k$ thì đặt $\mathrm{hi} = \sigma$, nếu không thì đặt $\mathrm{lo} = \sigma$
6. trả về $\mathrm{hi}$, một cận trên của trị riêng Robin thứ $k$, sai khác không quá $\tau$
:::

Theo định luật quán tính Sylvester, số các phần tử trụ âm của $K - \sigma M$ là số các trị riêng của $K x = \lambda M x$ nhỏ hơn $\sigma$. Vì các hàm lều nằm trong $H^1(0, 1)$, các trị riêng này ít nhất bằng cận $-32 h^2 - 1$ của dạng.

```go file=examples/N12/forms/forms.go region=robinfem
lo, hi := -32*h*h-1, 1.0
for RobinCount(h, n, hi) < k {
    hi *= 2
}
for hi-lo > tol {
    s := (lo + hi) / 2
    if RobinCount(h, n, s) >= k {
        hi = s
    } else {
        lo = s
    }
}
return hi
```

Với $h = 10$ trị riêng đầu tiên là $6.90468$, và mã cho $6.92022$, $6.90856$, $6.90565$ và $6.90492$ với $N = 16, 32, 64, 128$: sai số giảm đi gần $4$ lần mỗi khi $N$ tăng gấp đôi.

::: check chk:qfrm-extensions
1. Chứng minh rằng dạng Krein của @ex:qfrm-krein-interval là $\int_0^1 |u'|^2 - |u(1) - u(0)|^2$ trên $D(A_K)$, và rằng dạng này $\ge 0$.
2. Vì sao điều kiện Neumann không xuất hiện trong miền xác định của dạng $q_N$, trong khi điều kiện Dirichlet xuất hiện trong miền xác định của $q_D$?
:::
