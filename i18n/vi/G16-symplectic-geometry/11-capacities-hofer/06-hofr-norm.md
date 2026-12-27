---
title: "Chuẩn Hofer"
source: content/G16-symplectic-geometry/11-capacities-hofer/06-hofr-norm.md
source_hash: "b6b2c662"
translator: agent
reviewed_by: ""
---

Một dung lượng đo các tập. Mục này bắt đầu đo các ánh xạ. Kích thước của một vi phôi Hamilton là cận dưới đúng của tổng dao độ trên các hàm Hamilton sinh ra nó. Các quy tắc của @prop:hflw-group-rules làm cho kích thước này thành một chuẩn trên nhóm, và chuẩn này cho một khoảng cách không đổi khi nhân bên trái hay bên phải.

## Độ dài và chuẩn

Cho $(M, \omega)$ là một đa tạp symplectic, và cho $H$ là một hàm Hamilton có giá compact, như trong @sec:hflw-time. Vậy $H$ là trơn trên $[0, 1] \times M$, và nó bằng $0$ ở ngoài $[0, 1] \times K$ với một tập compact $K$. Nếu $M$ là đa tạp đóng, thì mọi hàm trơn $H$ đều được phép. Với một hàm $f$ trên $M$ là hằng ở ngoài một tập compact, *dao độ* là
$$ \operatorname{osc} f = \max f - \min f . $$ {#eq:hofr-osc}
Dao độ không đổi nếu ta cộng một hằng số vào $f$, và $\operatorname{osc}(f \circ \psi) = \operatorname{osc} f$ với mỗi song ánh $\psi$ của $M$.

Cho $o(t) = \operatorname{osc} H_t$. Hàm $H$ liên tục đều trên tập compact $[0, 1] \times K$, và nó bằng $0$ ở ngoài tập này. Vậy $\max H_t$ và $\min H_t$ liên tục theo $t$, và $o$ cũng vậy. Nếu $M$ không phải là đa tạp đóng, thì $H_t$ nhận giá trị $0$ ở ngoài $K$, nên $\max H_t \ge 0 \ge \min H_t$.

::: definition def:hofr-hofer-norm (Độ dài Hofer và chuẩn Hofer) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
*Độ dài Hofer* của một hàm Hamilton $H$ có giá compact là
$$ L(H) = \int_0^1 \operatorname{osc} H_t \, dt . $$ {#eq:hofr-length}
**Chuẩn Hofer** của $\varphi \in \operatorname{Ham}(M)$ là cận dưới đúng của $L(H)$ trên mọi $H$ có giá compact và có $\varphi_H = \varphi$. Ta viết nó là $\lVert \varphi \rVert$.
:::

Số $L(H)$ là độ dài của đường $\varphi_H^t$ theo kích thước $\operatorname{osc}$ trên các hàm Hamilton, tức là trên các vận tốc của đường này. Vậy $\lVert \varphi \rVert$ là cận dưới đúng của độ dài các đường Hamilton từ ánh xạ đồng nhất đến $\varphi$.

::: example ex:hofr-autonomous (Một hàm không phụ thuộc vào thời gian)
Cho $F$ là một hàm trơn trên $M$ có giá compact, và cho $\varphi = \varphi_F$ là ánh xạ tại thời điểm $1$ của dòng của nó. Đường hằng $H_t = F$ cho $\lVert \varphi \rVert \le \operatorname{osc} F$. Cho $M = \mathbb{R}^2$, và cho $F = g(\pi|z|^2)$ với $g$ giảm, $g(u) = 1 - u$ với $u \le \frac12$, và $g(u) = 0$ với $u \ge 1$. Như trong @sec:hofr-hofer-zehnder, dòng quay đường tròn $\pi|z|^2 = u$ với tốc độ góc $-2\pi g'(u)$. Với $u < \frac12$ tốc độ này là $2\pi$, nên $\varphi$ là ánh xạ đồng nhất trên đĩa $\pi|z|^2 < \frac12$. Và $\lVert \varphi \rVert \le 1$.
:::

Cận trên là nửa dễ. Một cận dưới cho $\lVert \varphi \rVert$ là một phát biểu về tất cả các hàm Hamilton sinh ra $\varphi$. @sec:hofr-energy cho các cận dưới đầu tiên.

## Các quy tắc

::: proposition prop:hofr-norm-rules (Các quy tắc cho chuẩn Hofer) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi, \chi \in \operatorname{Ham}(M)$, và cho $\psi$ là một vi phôi symplectic của $M$. Khi đó
$$ \lVert \varphi\chi \rVert \le \lVert \varphi \rVert + \lVert \chi \rVert , \qquad \lVert \varphi^{-1} \rVert = \lVert \varphi \rVert , \qquad \lVert \psi^{-1}\varphi\psi \rVert = \lVert \varphi \rVert , $$ {#eq:hofr-norm-rules}
và $\lVert \mathrm{id} \rVert = 0$.
:::

::: proof
Cho $\varphi = \varphi_H$ và $\chi = \varphi_K$. Theo @eq:hflw-rules tích $\varphi\chi$ là ánh xạ tại thời điểm $1$ của dòng của $G_t = H_t + K_t \circ (\varphi_H^t)^{-1}$. Với mỗi $t$ ta có $\max G_t \le \max H_t + \max K_t$ và $\min G_t \ge \min H_t + \min K_t$. Vậy $\operatorname{osc} G_t \le \operatorname{osc} H_t + \operatorname{osc} K_t$, và $L(G) \le L(H) + L(K)$. Do đó $\lVert \varphi\chi \rVert \le L(H) + L(K)$. Lấy cận dưới đúng theo $H$ rồi theo $K$.

Ánh xạ ngược $\varphi^{-1}$ là ánh xạ tại thời điểm $1$ của dòng của $-H_t \circ \varphi_H^t$, và $\psi^{-1}\varphi\psi$ là ánh xạ tại thời điểm $1$ của dòng của $H_t \circ \psi$. Cả hai hàm có cùng dao độ với $H_t$ tại mỗi thời điểm. Vậy $\lVert \varphi^{-1} \rVert \le \lVert \varphi \rVert$ và $\lVert \psi^{-1}\varphi\psi \rVert \le \lVert \varphi \rVert$. Áp dụng các bất đẳng thức này cho $\varphi^{-1}$, và cho $\psi^{-1}\varphi\psi$ với $\psi^{-1}$. Điều này cho các bất đẳng thức ngược lại. Hàm $H = 0$ sinh ra ánh xạ đồng nhất.
:::

::: definition def:hofr-hofer-metric (Khoảng cách Hofer) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
**Khoảng cách Hofer** của $\varphi, \chi \in \operatorname{Ham}(M)$ là $d(\varphi, \chi) = \lVert \varphi^{-1}\chi \rVert$.
:::

::: corollary cor:hofr-bi-invariant (Khoảng cách này song bất biến) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Khoảng cách Hofer có tính đối xứng, nó thỏa mãn bất đẳng thức tam giác, và $d(\varphi, \varphi) = 0$. Với $\theta \in \operatorname{Ham}(M)$ ta có $d(\theta\varphi, \theta\chi) = d(\varphi, \chi) = d(\varphi\theta, \chi\theta)$.
:::

::: proof
Tính đối xứng là quy tắc cho ánh xạ ngược: $(\varphi^{-1}\chi)^{-1} = \chi^{-1}\varphi$. Quy tắc cho tích cho $d(\varphi, \kappa) = \lVert (\varphi^{-1}\chi)(\chi^{-1}\kappa) \rVert \le d(\varphi, \chi) + d(\chi, \kappa)$. Các nhân tử bên trái triệt tiêu: $(\theta\varphi)^{-1}\theta\chi = \varphi^{-1}\chi$. Với các nhân tử bên phải, $(\varphi\theta)^{-1}\chi\theta = \theta^{-1}(\varphi^{-1}\chi)\theta$, và ta áp dụng quy tắc cho các ánh xạ liên hợp.
:::

Hệ quả không nói rằng $d(\varphi, \chi) > 0$ với $\varphi \ne \chi$. Đây là phần khó. Với $M = \mathbb{R}^{2n}$ nó suy ra từ bất đẳng thức năng lượng và dung lượng của @sec:hofr-energy, mà Hofer đã chứng minh khi ông đưa ra chuẩn này [@hofer1990]. Với mọi đa tạp symplectic đó là một định lý của Lalonde và McDuff [@lalondemcduff1995], được phát biểu trong @sec:hofr-energy.

Việc chọn dao độ là quan trọng. Chuẩn Hofer dùng các giá trị lớn nhất của $H_t$. Eliashberg và Polterovich đã hỏi điều gì xảy ra nếu thay vào đó ta dùng chuẩn $L^p$ $(\int |H_t|^p \omega_0^n)^{1/p}$ trên $\mathbb{R}^{2n}$. Với mỗi $1 \le p < \infty$ câu trả lời là phủ định: kết quả không phải là một mêtric [@eliashbergpolterovich1993].

## Các hàm Hamilton bằng không ở đầu và ở cuối

Chứng minh trong @sec:hofr-energy dán một đường các ánh xạ với các đường hằng, và nó cần một hàm Hamilton bằng $0$ ở gần các thời điểm $0$ và $1$. Nó cũng cần $\operatorname{osc} K_t$ nhỏ hơn một số cố định với mỗi $t$, chứ không chỉ tính trung bình. Quy tắc cuối của @eq:hflw-rules, phép đổi thời gian, cho cả hai điều này.

::: lemma lem:hofr-flat-time (Bằng không ở đầu và ở cuối) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Cho $\varphi \in \operatorname{Ham}(M)$, và cho $\delta > 0$. Có một hàm Hamilton $K$ có giá compact sao cho $\varphi_K = \varphi$, $K_t = 0$ với $t$ gần $0$ và gần $1$, và $\operatorname{osc} K_t < \lVert \varphi \rVert + \delta$ với mọi $t \in [0, 1]$.
:::

::: proof
Chọn $H$ với $\varphi_H = \varphi$ và $L(H) < \lVert \varphi \rVert + \frac{\delta}{2}$.

*Bằng không ở đầu và ở cuối.* Cho $\rho_1 \colon [0, 1] \to [0, 1]$ là trơn với $\rho_1' \ge 0$, $\rho_1 = 0$ gần $0$ và $\rho_1 = 1$ gần $1$. Một ánh xạ như vậy có được từ hàm bậc thang trơn của @lem:pou-step. Theo @eq:hflw-rules hàm $G_t = \rho_1'(t) H_{\rho_1(t)}$ sinh ra đường $\varphi_H^{\rho_1(t)}$, nên $\varphi_G = \varphi$. Nó bằng $0$ gần $t = 0$ và $t = 1$. Vì $\rho_1' \ge 0$, phép thế $u = \rho_1(t)$ cho
$$ L(G) = \int_0^1 \rho_1'(t)\, o\bigl(\rho_1(t)\bigr) \, dt = \int_0^1 o(u) \, du = L(H) , \qquad o(u) = \operatorname{osc} H_u . $$ {#eq:hofr-flat-length}

*Tốc độ đều.* Cho $o_1(u) = \operatorname{osc} G_u$. Nó liên tục, và nó bằng $0$ gần $u = 0$ và $u = 1$. Cho $\delta' = \frac{\delta}{6}$. Theo định lý Weierstrass (@thm:weierstrass-approximation) có một đa thức $p$ với $|p - o_1 - 2\delta'| < \delta'$ trên $[0, 1]$. Vậy $o_1 + \delta' < p < o_1 + 3\delta'$, và $p > 0$. Cho
$$ P = \int_0^1 p(u)\,du , \qquad \tau(u) = \frac{1}{P}\int_0^u p(v)\,dv , \qquad \rho_2 = \tau^{-1} . $$ {#eq:hofr-even-speed}
Ánh xạ $\tau$ là một song ánh trơn của $[0, 1]$ với $\tau' = p/P > 0$, nên $\rho_2$ là trơn với $\rho_2' = P/p(\rho_2)$. Cho $K_t = \rho_2'(t) G_{\rho_2(t)}$. Khi đó $\varphi_K = \varphi_G = \varphi$, và $K_t = 0$ gần $t = 0$ và $t = 1$, vì $\rho_2(0) = 0$ và $\rho_2(1) = 1$. Với $u = \rho_2(t)$,
$$ \operatorname{osc} K_t = \frac{P\, o_1(u)}{p(u)} < P < L(G) + 3\delta' < \lVert \varphi \rVert + \tfrac{\delta}{2} + \tfrac{\delta}{2} . $$ {#eq:hofr-even-bound}
Bất đẳng thức thứ nhất đúng vì $o_1 < p$. Bất đẳng thức thứ hai đúng vì $p < o_1 + 3\delta'$ và $\int_0^1 o_1 = L(G)$.
:::

Bước thứ hai làm cho tốc độ của đường trở nên đều. Một đường đi nhanh trong một thời gian ngắn và đi chậm trong một thời gian dài có cùng độ dài với một đường có tốc độ không đổi. Phép đổi thời gian trải độ dài ra toàn bộ khoảng thời gian.

::: check chk:hofr-norm
1. Cho $M$ là đa tạp đóng, và cho $H_t = F + c(t)$ với một hàm trơn $c$ chỉ phụ thuộc vào $t$. Chứng tỏ rằng $\varphi_H = \varphi_F$ và $L(H) = L(F)$.
2. Dùng @prop:hofr-norm-rules để chứng tỏ $\lVert \varphi^k \rVert \le |k|\,\lVert \varphi \rVert$ với mỗi số nguyên $k$.
3. Trong @ex:hofr-autonomous, cho $\widehat F = F - 1$. Vì sao $\widehat F$ không được phép trên $\mathbb{R}^2$, dù nó sinh ra cùng một dòng?
:::
