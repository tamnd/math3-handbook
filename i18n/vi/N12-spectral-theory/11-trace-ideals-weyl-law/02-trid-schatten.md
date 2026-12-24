---
title: "Các lớp Schatten"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/02-trid-schatten.md
source_hash: "a3ef6496"
translator: agent
reviewed_by: ""
---

Cho $\mathcal{H}$ là một không gian Hilbert khả li và $A$ là một toán tử compact trên đó. Ta liệt kê các giá trị kỳ dị $s_1(A) \ge s_2(A) \ge \cdots$ của nó như trong @def:cst-singular-values và đặt $s_n(A) = 0$ khi có ít hơn $n$ giá trị. Áp dụng @thm:cst-min-max cho $A^* A$, toán tử có thương Rayleigh là $\lVert Ax \rVert^2 / \lVert x \rVert^2$, ta được
$$ s_n(A) = \max_{\dim E = n} \; \min_{x \in E, \, \lVert x \rVert = 1} \lVert A x \rVert . $$ {#eq:trid-max-min}
Nếu $A^* A$ có ít hơn $n$ trị riêng dương thì mọi $E$ có số chiều $n$ đều cắt $\ker A$ ngoài $0$, và cả hai vế bằng $0$.

::: definition def:trid-schatten (Lớp Schatten)
Cho $1 \le p < \infty$. **Lớp Schatten** $\mathcal{S}_p$ là tập các toán tử compact $A$ có $\sum_n s_n(A)^p < \infty$, và $\lVert A \rVert_{\mathcal{S}_p} = (\sum_n s_n(A)^p)^{1/p}$.
:::

Vậy $\mathcal{S}_1$ là lớp vết (@def:cst-trace-class), và $\mathcal{S}_2$ là lớp Hilbert-Schmidt với $\lVert A \rVert_{\mathcal{S}_2} = \lVert A \rVert_{HS}$ (@prop:cst-hs-compact). Ta viết $\mathcal{S}_\infty$ cho các toán tử compact với chuẩn toán tử, tức là $s_1$. Với $p < p'$, các bất đẳng thức $s_n^{p'} \le s_1^{p' - p} s_n^p$ và $s_1 \le \lVert A \rVert_{\mathcal{S}_p}$ cho $\lVert A \rVert_{\mathcal{S}_{p'}} \le \lVert A \rVert_{\mathcal{S}_p}$, nên $\mathcal{S}_p \subset \mathcal{S}_{p'}$. Các lớp này còn được gọi là các **iđêan vết** (@thm:trid-ideal). Với các ma trận, $\lVert A \rVert_{\mathcal{S}_p}$ là chuẩn Schatten của C3.

::: example ex:trid-volterra (Toán tử Volterra)
Toán tử Volterra $J f(x) = \int_0^x f(y) \, dy$ trên $L^2[0, 1]$ có các giá trị kỳ dị $s_k(J) = \frac{2}{(2k - 1)\pi}$ (@exr:trid-volterra). Vậy $J \in \mathcal{S}_p$ đúng khi $p > 1$: nó là một toán tử Hilbert-Schmidt không thuộc lớp vết. Ngoài ra $\lVert J \rVert_{\mathcal{S}_2}^2 = \frac{4}{\pi^2} \sum_k \frac{1}{(2k - 1)^2} = \frac12$, bằng tích phân của bình phương nhân $\mathbf{1}_{y < x}$ của nó. @fig:trid-singular-values so sánh nó với một nhân thuộc lớp vết.
:::

::: figure fig:trid-singular-values {fig=n12-trid-singular-values width=0.95}
Các giá trị kỳ dị $s_k$ theo $k$ trên thang lôgarit ở cả hai trục, giá trị chính xác (đường thẳng) và giá trị từ các ma trận cỡ $400$ (chấm). (a) Toán tử Volterra, hệ số góc $-1$. (b) Nhân $\min(x, y) - xy$ của N7, với $s_k = 1/(k^2 \pi^2)$ và hệ số góc $-2$.
:::

Hai quy tắc suy ra từ @eq:trid-max-min. Với $B$ và $C$ bị chặn,
$$ s_n(BAC) \le \lVert B \rVert \, s_n(A) \, \lVert C \rVert . $$ {#eq:trid-sn-ideal}
Với $B$, chỉ cần $\lVert BAx \rVert \le \lVert B \rVert \lVert Ax \rVert$. Với $C$, cho $E$ có số chiều $n$. Nếu $C$ không đơn ánh trên $E$ thì giá trị nhỏ nhất ứng với $AC$ là $0$. Nếu $C$ đơn ánh trên $E$ thì $CE$ có số chiều $n$, và một vectơ đơn vị $y = Cx$ trong $CE$ với $\lVert Ay \rVert \le s_n(A)$ cho $\lVert ACx \rVert \le s_n(A) \lVert C \rVert \lVert x \rVert$.

::: theorem thm:trid-ky-fan (Bất đẳng thức Ky Fan)
Cho $A$ và $B$ compact và $k \ge 1$. Khi đó
$$ \sum_{n \le k} s_n(A) = \sup \Big| \sum_{n \le k} \langle y_n, A x_n \rangle \Big| , $$ {#eq:trid-ky-fan-sup}
trong đó $(x_n)$ và $(y_n)$ chạy trên các họ trực chuẩn gồm $k$ vectơ, và
$$ \sum_{n \le k} s_n(A + B) \le \sum_{n \le k} s_n(A) + \sum_{n \le k} s_n(B) . $$ {#eq:trid-ky-fan}
:::

::: proof
Viết $Ax = \sum_m s_m \langle e_m, x \rangle \tilde e_m$ theo @thm:cst-schmidt. Cách chọn $x_n = e_n$, $y_n = \tilde e_n$ cho tổng $\sum_{n \le k} s_n$ (nếu $A$ có hạng $r < k$, lấy $x_n \in \ker A$ với $n > r$). Đảo lại, $\sum_{n \le k} \langle y_n, A x_n \rangle = \sum_m s_m c_m$ với $c_m = \sum_{n \le k} \langle e_m, x_n \rangle \langle y_n, \tilde e_m \rangle$. Đặt $a_m = \sum_n |\langle e_m, x_n \rangle|^2$ và $b_m = \sum_n |\langle \tilde e_m, y_n \rangle|^2$. Theo bất đẳng thức Bessel (@prop:hilb-bessel) đối với $m$, $\sum_m a_m \le k$ và $\sum_m b_m \le k$; đối với $n$, $a_m \le 1$ và $b_m \le 1$. Với bất đẳng thức Cauchy-Schwarz, $w_m = |c_m| \le \sqrt{a_m b_m} \le \frac12 (a_m + b_m)$. Vậy $0 \le w_m \le 1$ và $\sum_m w_m \le k$, và vì các $s_m$ giảm nên
$$ \sum_m s_m w_m - \sum_{m \le k} s_m = \sum_{m \le k} s_m (w_m - 1) + \sum_{m > k} s_m w_m \le s_k \Big( \sum_m w_m - k \Big) \le 0 . $$
Điều này chứng minh @eq:trid-ky-fan-sup. Vế phải của @eq:trid-ky-fan-sup có tính cộng tính dưới theo $A$, và đó là @eq:trid-ky-fan.
:::

Đây là **bất đẳng thức Ky Fan** [@fan1951] cho các chuẩn Ky Fan của C3 (@fig:trid-ky-fan). Để chuyển từ các tổng riêng sang các lũy thừa bậc $p$, ta dùng một bổ đề về dãy số.

::: figure fig:trid-ky-fan {fig=n12-trid-ky-fan width=0.95}
Hai ma trận thực ngẫu nhiên $8 \times 8$. (a) Các giá trị kỳ dị của $A$, $B$ và $A + B$. (b) Các tổng riêng của $s_n(A + B)$ (nét liền) nằm dưới các tổng riêng của $s_n(A) + s_n(B)$ (nét đứt).
:::

::: lemma lem:trid-majorization (Tổng riêng và hàm lồi)
Cho $x_1 \ge \cdots \ge x_N$ và $y_1, \ldots, y_N$ là các số thực, với $\sum_{n \le k} x_n \le \sum_{n \le k} y_n$ khi $k = 1, \ldots, N$. Cho $\varphi$ là hàm lồi và không giảm trên một khoảng không có điểm lớn nhất và chứa mọi $x_n$ và $y_n$. Khi đó $\sum_{n \le N} \varphi(x_n) \le \sum_{n \le N} \varphi(y_n)$.
:::

::: proof
Đặt $g_n = \varphi'_+(x_n)$, đạo hàm bên phải, là hệ số góc của một đường thẳng tựa của $\varphi$ tại $x_n$. Khi đó $g_n \ge 0$, và $g_1 \ge \cdots \ge g_N$ vì $\varphi'_+$ không giảm và các $x_n$ giảm, và $\varphi(y_n) \ge \varphi(x_n) + g_n (y_n - x_n)$. Với $D_k = \sum_{n \le k} (x_n - y_n) \le 0$ và phép lấy tổng từng phần,
$$ \sum_{n \le N} \big( \varphi(x_n) - \varphi(y_n) \big) \le \sum_{n \le N} g_n (x_n - y_n) = \sum_{k < N} (g_k - g_{k + 1}) D_k + g_N D_N \le 0 . $$
:::

::: theorem thm:trid-ideal (Các lớp Schatten là các iđêan)
Cho $1 \le p < \infty$. Khi đó $\mathcal{S}_p$ là một không gian vectơ và $\lVert \cdot \rVert_{\mathcal{S}_p}$ là một chuẩn trên đó. Nếu $A \in \mathcal{S}_p$ và $B, C$ bị chặn thì $BAC \in \mathcal{S}_p$ và $\lVert BAC \rVert_{\mathcal{S}_p} \le \lVert B \rVert \lVert A \rVert_{\mathcal{S}_p} \lVert C \rVert$.
:::

::: proof
Khẳng định thứ hai là @eq:trid-sn-ideal được nâng lên lũy thừa $p$ rồi lấy tổng. Theo @eq:trid-max-min, $s_n(cA) = |c| s_n(A)$, và $\lVert A \rVert_{\mathcal{S}_p} = 0$ chỉ khi $A = 0$. Cho $A, B \in \mathcal{S}_p$. Theo @eq:trid-ky-fan, @lem:trid-majorization áp dụng được cho $x_n = s_n(A + B)$ và $y_n = s_n(A) + s_n(B)$ với $\varphi(s) = s^p$ trên $[0, \infty)$. Theo bất đẳng thức Minkowski (@thm:lsp-minkowski) cho các dãy,
$$ \Big( \sum_{n \le N} s_n(A + B)^p \Big)^{1/p} \le \Big( \sum_{n \le N} \big( s_n(A) + s_n(B) \big)^p \Big)^{1/p} \le \lVert A \rVert_{\mathcal{S}_p} + \lVert B \rVert_{\mathcal{S}_p} . $$
Cho $N \to \infty$. Vậy $A + B \in \mathcal{S}_p$ và có bất đẳng thức tam giác.
:::

::: lemma lem:trid-horn (Bất đẳng thức Horn)
Với $A$, $B$ compact và mọi $k$, $\prod_{n \le k} s_n(AB) \le \prod_{n \le k} s_n(A) s_n(B)$.
:::

::: proof
Trước hết, với $C$ compact, $\prod_{n \le k} s_n(C) = \sup |\det M|$ với $M = (\langle y_i, C x_j \rangle)_{i, j \le k}$ trên các họ trực chuẩn $(x_j)$, $(y_i)$. Các cặp Schmidt cho một $M$ chéo có định thức này. Với các họ bất kỳ, $M = Y^* C X$ với các phép đẳng cự $X, Y \colon \mathbb{C}^k \to \mathcal{H}$. Vậy $s_n(M) \le s_n(C)$ theo @eq:trid-sn-ideal, vì bất đẳng thức này đúng với cùng chứng minh cho các ánh xạ giữa hai không gian Hilbert. Ngoài ra $|\det M| = \prod_n s_n(M)$ theo phân tích cực (@thm:spec-polar). Bây giờ cho $C = AB$. Chọn một họ trực chuẩn $(z_l)_{l \le k}$ có không gian sinh chứa $B x_1, \ldots, B x_k$. Khi đó $\langle y_i, ABx_j \rangle = \sum_l \langle y_i, A z_l \rangle \langle z_l, B x_j \rangle$, một tích của hai ma trận $k \times k$, và
$$ |\det (\langle y_i, AB x_j \rangle)| = |\det (\langle y_i, A z_l \rangle)| \, |\det (\langle z_l, B x_j \rangle)| \le \prod_{n \le k} s_n(A) \prod_{n \le k} s_n(B) . $$
Lấy cận trên đúng.
:::

::: theorem thm:trid-holder (Bất đẳng thức Hölder cho các lớp Schatten)
Cho $1 \le p, q, r < \infty$ với $\frac1r = \frac1p + \frac1q$. Nếu $A \in \mathcal{S}_p$ và $B \in \mathcal{S}_q$ thì $AB \in \mathcal{S}_r$ và $\lVert AB \rVert_{\mathcal{S}_r} \le \lVert A \rVert_{\mathcal{S}_p} \lVert B \rVert_{\mathcal{S}_q}$.
:::

::: proof
Cho $N$ là một số có $s_N(AB) > 0$. Theo @lem:trid-horn, mọi $s_n(A) s_n(B)$ với $n \le N$ đều dương, và @lem:trid-majorization áp dụng được cho $x_n = \log s_n(AB)$, $y_n = \log (s_n(A) s_n(B))$ và $\varphi(x) = e^{rx}$. Với bất đẳng thức Hölder (@thm:lsp-holder) cho các số mũ $p/r$ và $q/r$,
$$ \sum_{n \le N} s_n(AB)^r \le \sum_{n \le N} s_n(A)^r s_n(B)^r \le \Big( \sum_n s_n(A)^p \Big)^{r/p} \Big( \sum_n s_n(B)^q \Big)^{r/q} . $$
Cho $N$ tăng tới hạng của $AB$ hoặc tới vô cùng.
:::

Khi $p = q = 2$: tích của hai toán tử Hilbert-Schmidt thuộc lớp vết.

::: check chk:trid-schatten
1. Với những $p$ nào thì toán tử chéo có các phần tử $k^{-1/2}$ thuộc $\mathcal{S}_p$?
2. Chứng minh rằng $\lVert A \rVert \le \lVert A \rVert_{\mathcal{S}_p}$ với mọi $p$.
:::
