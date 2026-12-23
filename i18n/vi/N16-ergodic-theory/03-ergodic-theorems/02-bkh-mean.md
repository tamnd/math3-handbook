---
title: "Định lý ergodic trung bình"
source: content/N16-ergodic-theory/03-ergodic-theorems/02-bkh-mean.md
source_hash: "b9adf132"
translator: agent
reviewed_by: ""
---

Toán tử $U_T f = f \circ T$ của $L^2(\mu)$ là tuyến tính và bảo toàn chuẩn, và $A_N f = \frac1N \sum_{n<N} U_T^n f$. Sự hội tụ trong $L^2$ không cần gì hơn thế. Cho $H$ là một không gian Hilbert và cho $U : H \to H$ tuyến tính với $\lVert Uf \rVert \le \lVert f \rVert$ cho mọi $f$. Ta gọi một $U$ như vậy là một toán tử co của $H$, và ở đây ta cũng viết $A_N f = \frac1N \sum_{n=0}^{N-1} U^n f$.

Hai loại vectơ thì dễ. Nếu $Uf = f$, thì $A_N f = f$. Nếu $f = g - Ug$, thì các số hạng ở giữa của tổng triệt tiêu nhau, và
$$ A_N f = \frac{g - U^N g}{N} , \qquad \lVert A_N f \rVert \le \frac{2 \lVert g \rVert}{N} . $$ {#eq:bkh-telescope}
Chứng minh sẽ cho thấy rằng các vectơ này lấp đầy $H$, nếu kể cả các giới hạn. Muốn vậy ta cần toán tử liên hợp $U^*$, thỏa mãn $\langle Uf, g \rangle = \langle f, U^*g \rangle$.

::: lemma lem:bkh-fixed (Các vectơ bất động của một toán tử co)
Với một toán tử co $U$ của $H$ và $f \in H$ ta có $Uf = f$ khi và chỉ khi $U^*f = f$.
:::

::: proof
Toán tử liên hợp có cùng chuẩn, nên nó là một toán tử co. Cho $Uf = f$. Khi đó
$$ \lVert U^*f - f \rVert^2 = \lVert U^*f \rVert^2 - 2 \operatorname{Re} \langle f, U^*f \rangle + \lVert f \rVert^2 \le 2 \lVert f \rVert^2 - 2 \operatorname{Re} \langle Uf, f \rangle = 0 . $$
Vì $U^{**} = U$, cùng lập luận ấy áp dụng cho $U^*$ cho ta chiều ngược lại.
:::

::: theorem thm:bkh-von-neumann (Định lý ergodic trung bình)
Cho $U$ là một toán tử co của một không gian Hilbert $H$, và cho $P$ là phép chiếu trực giao lên không gian con đóng $H^U = \{ f : Uf = f \}$. Khi đó $\lVert A_N f - Pf \rVert \to 0$ với mỗi $f \in H$. Sự hội tụ là đều theo thời điểm xuất phát: với mọi $M \ge 0$ và $N \ge 1$,
$$ \Big\lVert \frac1N \sum_{n=M}^{M+N-1} U^n f - Pf \Big\rVert \le \lVert A_N f - Pf \rVert . $$ {#eq:bkh-uniform}
:::

Đây là **định lý ergodic trung bình** của von Neumann.

::: proof
Cho $R = \{ g - Ug : g \in H \}$. Một vectơ $f$ trực giao với $R$ khi và chỉ khi $\langle g - Ug, f \rangle = \langle g, f - U^*f \rangle = 0$ cho mọi $g$, tức là khi $U^*f = f$. Theo @lem:bkh-fixed điều này có nghĩa là $Uf = f$. Vậy $R^\perp = H^U$, và $(H^U)^\perp = \overline{R}$ theo @prop:hilb-perp-perp.

Theo @thm:hilb-decomposition ta có thể viết $f = Pf + h$ với $h \in \overline{R}$. Khi đó $A_N f - Pf = A_N h$. Cho $\varepsilon > 0$ và chọn $r \in R$ với $\lVert h - r \rVert \le \varepsilon$. Toán tử $A_N$ là một trung bình của các toán tử co, nên $\lVert A_N h \rVert \le \varepsilon + \lVert A_N r \rVert$, và $A_N r \to 0$ theo @eq:bkh-telescope. Vậy $\limsup_N \lVert A_N h \rVert \le \varepsilon$ với mỗi $\varepsilon > 0$.

Vectơ trong @eq:bkh-uniform là $U^M(A_N f - Pf)$, và $U^M$ là một toán tử co.
:::

@fig:bkh-mean cho thấy phân tích này với một phép quay của $\mathbb{R}^3$.

::: figure fig:bkh-mean {fig=n16-bkh-mean width=0.9}
Một phép quay $U$ của $\mathbb{R}^3$ quanh trục $H^U$. Quỹ đạo của $f$ ở lại trên một đường tròn. Các trung bình $A_N f$ đi từ $f$ tới hình chiếu $Pf$ trên trục.
:::

Với một hệ và $U = U_T$, các vectơ bất động là các hàm bất biến trong $L^2$. Theo @lem:bkh-invariant chúng là các hàm của $L^2(X, \mathcal{I}, \mu)$, và phép chiếu lên không gian này là kỳ vọng có điều kiện (@thm:cexp-l2-projection). Vậy $A_N f \to \mathbb{E}[f \mid \mathcal{I}]$ trong $L^2$ với mỗi $f \in L^2$. Ánh xạ không nhất thiết khả nghịch, vì $U_T$ là một toán tử co trong mọi trường hợp.

::: corollary cor:bkh-lp (Định lý ergodic trung bình trong $L^p$)
Cho $1 \le p < \infty$ và $f \in L^p(\mu)$. Khi đó $\lVert A_N f - \mathbb{E}[f \mid \mathcal{I}] \rVert_p \to 0$. Trong một hệ ergodic, giới hạn là $\int f \, d\mu$.
:::

Chứng minh cắt $f$ ở một độ cao $K$ và dùng trường hợp $p = 2$ cho phần bị chặn. Đó là @exr:bkh-lp, có lời giải. Mệnh đề này sai với $p = \infty$. Với ánh xạ nhân đôi, $f = 1_{[1/2, 1)}$ và mỗi $N$, hàm $A_N f$ bằng $0$ trên khoảng $[0, 2^{-N})$ có độ đo dương, nên $\lVert A_N f - \frac12 \rVert_\infty = \frac12$.

## Các tổng luôn bị chặn

Tổng trong @eq:bkh-telescope không lớn lên theo $N$. Trong $L^2$ không có hàm nào khác có tính chất này.

::: definition def:bkh-coboundary (Đối bờ)
Một **đối bờ của hệ** là một hàm $f$ có $f = h \circ T - h$ hầu khắp nơi với một hàm đo được $h$. Ta nói rằng $f$ là một đối bờ trong $L^2$ nếu có một $h$ như vậy trong $L^2(\mu)$.
:::

Nếu $f = h \circ T - h$, thì $S_N f = h \circ T^N - h$.

::: proposition prop:bkh-coboundary (Các tổng bị chặn trong $L^2$)
Cho $f \in L^2(\mu)$. Các chuẩn $\lVert S_N f \rVert_2$ với $N \ge 1$ bị chặn khi và chỉ khi $f$ là một đối bờ trong $L^2$.
:::

::: proof
Nếu $f = h \circ T - h$ với $h \in L^2$, thì $\lVert S_N f \rVert_2 \le 2 \lVert h \rVert_2$.

Ngược lại, cho $\lVert S_N f \rVert_2 \le C$ với mọi $N$, và viết $U = U_T$. Gọi $H_0$ là bao đóng của bao tuyến tính của $f, Uf, U^2f, \dots$. Đó là một không gian Hilbert khả li, và $U H_0 \subseteq H_0$. Các trung bình $G_N = \frac1N \sum_{n=1}^{N} S_n f$ nằm trong $H_0$ và có chuẩn nhiều nhất là $C$.

Các ánh xạ $u \mapsto \langle u, G_N \rangle$ là một dãy bị chặn trong không gian đối ngẫu của $H_0$. Vì $H_0$ khả li, @prop:wtop-sequential cho một dãy con $(N_j)$ và một phiếm hàm tuyến tính bị chặn $\varphi$ với $\langle u, G_{N_j} \rangle \to \varphi(u)$ cho mỗi $u \in H_0$. Theo @thm:hilb-riesz-frechet có một $g \in H_0$ với $\varphi(u) = \langle u, g \rangle$. Gọi $V$ là thu hẹp của $U$ trên $H_0$, với toán tử liên hợp $V^*$ trên $H_0$. Khi đó
$$ \langle u, U G_{N_j} \rangle = \langle V^*u, G_{N_j} \rangle \to \langle V^*u, g \rangle = \langle u, Ug \rangle . $$
Vậy $\langle u, G_{N_j} - U G_{N_j} \rangle \to \langle u, g - Ug \rangle$ với mỗi $u \in H_0$. Mặt khác $U S_n f = S_{n+1} f - f$, và do đó
$$ G_N - U G_N = \frac1N \sum_{n=1}^{N} \big( S_n f - S_{n+1} f + f \big) = f - \frac{S_{N+1} f - f}{N} . $$
Số hạng cuối có chuẩn nhiều nhất là $\frac{C + \lVert f \rVert_2}{N}$, nên $G_N - U G_N \to f$ theo chuẩn. Hai giới hạn trùng nhau: $f = g - Ug$. Lấy $h = -g$.
:::

::: example ex:bkh-interval (Một khoảng mà phép quay đếm rất đều)
Cho $R_\alpha$ là phép quay theo một số vô tỉ $\alpha \in (0, 1)$ và $h(x) = x$ với $x \in [0, 1)$. Bước từ $x$ tới $R_\alpha x$ cộng thêm $\alpha$, và nó còn trừ đi $1$ nếu $x \ge 1 - \alpha$. Vậy $h \circ R_\alpha - h = \alpha - 1_{[1 - \alpha, 1)}$. Cho $J = [a, a + \alpha)$ là một khoảng nửa mở có độ dài $\alpha$ trên đường tròn. Nó là $[1 - \alpha, 1)$ được dời đi bởi một phép quay. Vậy số lần thăm $J$ thỏa mãn
$$ \lvert S_N 1_J(x) - N\alpha \rvert < 1 \qquad \text{với mọi } x \text{ và mọi } N , $$ {#eq:bkh-interval}
vì vế trái là $\lvert h(x') - h(R_\alpha^N x') \rvert$ với một điểm $x'$ nào đó.
:::

Với một khoảng có độ dài khác, các tổng có thể diễn biến theo cách khác. Cho $\alpha = \frac{\sqrt5 - 1}{2}$ và bắt đầu tại $x = 0$. Bảng sau ghi giá trị lớn nhất của $\lvert S_n 1_J(0) - n \, m(J) \rvert$ với $n \le N$, trong đó $J = [0, \ell)$.

| $\ell$ | $N = 10^2$ | $N = 10^4$ | $N = 10^6$ |
| --- | --- | --- | --- |
| $\alpha$ | $0.6099$ | $0.6180$ | $0.6180$ |
| $\frac12$ | $1.5$ | $2$ | $3$ |

Một bảng hữu hạn không thể cho thấy rằng hàng thứ hai không bị chặn. Nó cho thấy rằng hai hàng khác nhau.

::: check chk:bkh-mean
1. Cho $U$ là phép dịch $U(x_0, x_1, \dots) = (0, x_0, x_1, \dots)$ trên $\ell^2$. Tìm $H^U$ và giới hạn của $A_N f$.
2. Chứng minh của @lem:bkh-fixed dùng giả thiết $U$ là một toán tử co ở chỗ nào? Hãy thử ma trận có các hàng $(1, 1)$ và $(0, 1)$.
3. Hàm $e_k$ với $k \ne 0$ có phải là một đối bờ trong $L^2$ cho phép quay $R_\alpha$ với $\alpha$ vô tỉ hay không?
:::
