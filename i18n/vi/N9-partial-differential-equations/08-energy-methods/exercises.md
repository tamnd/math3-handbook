---
title: "Bài tập"
source: content/N9-partial-differential-equations/08-energy-methods/exercises.md
source_hash: "698cc229"
translator: agent
reviewed_by: ""
---

Nếu không nói gì khác, $U$ bị chặn với biên trơn, và các nghiệm thuộc lớp $C^2$ trên $\bar U \times [0, T]$ hoặc trên $\bar U$.

::: exercise exr:pne-sine-energy {level=1}
Một dây trên $[0, \pi]$ chuyển động theo $u = \sin x \cos t$. Hãy tính động năng, thế năng và tổng của chúng. Khi nào toàn bộ năng lượng là động năng?
:::

::: exercise exr:pne-insulated {level=1}
Cho $u_t = u_{xx}$ trên $[0, 1] \times [0, T]$ với $u_x = 0$ tại cả hai đầu. Hãy chứng tỏ rằng giá trị trung bình $m = \int_0^1 u \, dx$ là hằng số, rằng $\int_0^1 (u - m)^2 \, dx$ không tăng, và rằng $u$ được xác định bởi giá trị ban đầu của nó.
:::

::: exercise exr:pne-saddle {level=1}
Hãy tính tích phân Dirichlet của $u = x^2 - y^2$ trên đĩa đơn vị. Tìm một đa thức $v \ne u$ có cùng giá trị biên, và kiểm tra @eq:pne-pythagoras.
:::

::: exercise exr:pne-neumann-condition {level=1}
Cho $-\Delta u = f$ trong $U$ và $\partial_\nu u = b$ trên $\partial U$. Hãy chứng tỏ rằng $\int_U f \, dx + \int_{\partial U} b \, dS = 0$, và cho biết điều này có ý nghĩa gì đối với nhiệt.
:::

::: exercise exr:pne-robin {level=2}
Hãy chứng minh phần 3 của @prop:pne-elliptic. Chứng minh thất bại ở đâu nếu $U$ không liên thông?
:::

::: exercise exr:pne-klein-gordon {level=2}
Hãy tìm một năng lượng cho $u_{tt} - \Delta u + u = 0$, và chứng minh rằng có nhiều nhất một nghiệm với $u$ cho trước trên $\partial U \times [0, T]$ và $u$, $u_t$ cho trước tại $t = 0$.
:::

::: exercise exr:pne-heat-decay {level=2}
Hãy chứng minh @prop:pne-heat-decay.
:::

::: exercise exr:pne-density {level=2}
Một dây với hai đầu cố định có mật độ khối lượng liên tục $\rho(x) > 0$ trên $[0, L]$, nên $\rho \, u_{tt} = u_{xx}$. Hãy tìm năng lượng của nó và chứng minh tính duy nhất. Hãy chặn $\int_0^L u_t^2 \, dx$ và $\max_x |u|$ với mọi $t$ bằng năng lượng lúc ban đầu.
:::

::: exercise exr:pne-source {level=2}
Cho $u$ thuộc lớp $C^2$ trên $\bar U$ với $-\Delta u = f$, cho $\mathcal{A}$ như trong @thm:pne-dirichlet, và cho $J(v) = \frac12 D(v) - \int_U f v \, dx$. Hãy chứng tỏ rằng $J(v) = J(u) + \frac12 D(v - u)$ với mọi $v \in \mathcal{A}$.
:::

::: exercise exr:pne-equipartition {level=3}
Hãy chứng minh @prop:pne-equipartition. Bằng một ví dụ, hãy chứng tỏ rằng không thể làm thời điểm $R$ nhỏ hơn.
:::

::: exercise exr:pne-cubic {level=3}
Cho $\Omega$, $x_0$, $t_0$ như trong @thm:pne-cone, và cho $u$ thuộc lớp $C^2$ trên $\Omega \times [0, t_0]$ với $u_{tt} = \Delta u - u^3$ trong nón.

1. Hãy chứng tỏ rằng $\int_{B_{t_0 - t}} \big( \frac12 u_t^2 + \frac12 |\nabla u|^2 + \frac14 u^4 \big) \, dx$ không tăng.
2. Cho $\tilde u$ là một nghiệm khác như vậy, với $u = \tilde u$ và $u_t = \tilde u_t$ trên $\bar B_{t_0}$ tại $t = 0$. Hãy chứng tỏ rằng $u = \tilde u$ trong nón.
:::

::: exercise exr:pne-damped {level=3}
Hãy chứng minh @prop:pne-damped bằng hàm $F$ trong bài.
:::

::: exercise exr:pne-caccioppoli {level=3}
Cho $u$ điều hòa trên một tập mở chứa hình cầu đóng $\bar B(x_0, 2R)$ trong $\mathbb{R}^n$.

1. Hãy chứng minh bất đẳng thức Caccioppoli $\int_{B(x_0, R)} |\nabla u|^2 \, dx \le \frac{16}{R^2} \int_{B(x_0, 2R)} u^2 \, dx$. Hãy nhân $\Delta u = 0$ với $\eta^2 u$, trong đó $\eta \in C_c^\infty(B(x_0, 2R))$, $0 \le \eta \le 1$, $\eta = 1$ trên $B(x_0, R)$ và $|\nabla\eta| \le \frac2R$.
2. Hãy suy ra định lý Liouville: một hàm điều hòa bị chặn trên $\mathbb{R}^n$ là hằng số. Hãy áp dụng phần 1 cho các đạo hàm của $u$, lặp đi lặp lại.
:::

::: exercise exr:pne-maxwell {level=3}
Trong chân không, điện trường $E$ và từ trường $B$ thỏa mãn $E_t = \operatorname{curl} B$ và $B_t = -\operatorname{curl} E$, với tốc độ ánh sáng bằng $1$. Cho $E$ và $B$ thuộc lớp $C^1$ trên $\Omega \times [0, t_0]$, với $\Omega \subseteq \mathbb{R}^3$ và nón như trong @thm:pne-cone. Hãy chứng tỏ rằng $E = B = 0$ trong nón nếu điều này đúng trên $\bar B_{t_0}$ tại $t = 0$. Hãy dùng $\operatorname{div}(E \times B) = B \cdot \operatorname{curl} E - E \cdot \operatorname{curl} B$.
:::

::: exercise exr:pne-weierstrass {level=4 source=hilbert1904b}
1. Với tích phân $J$ của Weierstrass trong @sec:pne-counterexample, đặt $v_\varepsilon(x) = \frac12 + \frac{\arctan(x/\varepsilon)}{2 \arctan(1/\varepsilon)}$. Hãy chứng tỏ rằng $J(v_\varepsilon) \le \frac{2\varepsilon}{\pi}$ khi $0 < \varepsilon \le 1$, và rằng không có hàm nào trong lớp này có $J(v) = 0$.
2. Cho $W$ thuộc lớp $C^1$ trên hình chữ nhật $[0, l] \times [0, l']$, với tích phân Dirichlet $D$. Hãy chứng minh bất đẳng thức Hilbert $\big| \int_0^l W(x, l') \, dx - \int_0^l W(x, 0) \, dx \big| \le D + \frac14 l l'$.
3. Trong lớp $\mathcal{A}$ của @thm:pne-dirichlet, cho $D(v_j)$ dần tới cận dưới đúng $d$ của $D$. Hãy chứng tỏ rằng $D(v_j - v_k) \to 0$ khi $j, k \to \infty$.

Trong bài báo của mình, Hilbert lấy một dãy cực tiểu hóa trên một mặt Riemann có hữu hạn tờ. Nhờ phần 2, ông chọn ra một dãy con mà tích phân của nó trên mọi hình chữ nhật có đỉnh hữu tỉ đều hội tụ. Từ các giới hạn đó, ông xây dựng một hàm điều hòa có bước nhảy cho trước khi đi qua một đường cong đóng.
:::

::: exercise exr:pne-friedrichs-lewy {level=4 source=friedrichslewy1928}
1. Cho $\varphi \in C^1[a, b]$ với $|\varphi'| < 1$. Cho $P = (x_1, t_1)$ là một điểm nằm phía trên đồ thị của $\varphi$, sao cho hai đường thẳng $|x - x_1| = t_1 - t$ đi qua $P$ cắt đồ thị ở phía dưới $P$. Gọi $G$ là miền đóng nằm giữa đồ thị và các đường thẳng này, và cho $u$ thuộc lớp $C^2$ trên một tập mở chứa $G$, với $u_{tt} = u_{xx}$. Hãy chứng tỏ rằng $u(P) = 0$ nếu $u = u_t = 0$ trên đồ thị. Hãy lấy tích phân của $2u_t (u_{tt} - u_{xx})$ trên $G$.
2. Cho $\alpha$, $\beta$, $\gamma$ liên tục trên tam giác đóng $|x - x_0| \le t_0 - t$, $t \ge 0$. Cho $u$ thuộc lớp $C^2$ trên một tập mở chứa tam giác đó, với $u_{tt} = u_{xx} + \alpha u_t + \beta u_x + \gamma u$ và $u = u_t = 0$ tại $t = 0$. Hãy chứng tỏ rằng $u = 0$ trong tam giác.

Friedrichs và Lewy chứng minh phần 1 bằng tích phân này. Họ cũng chứng minh tính duy nhất trong tam giác đặc trưng cho $a u_{tt} - b u_{xx} + c u_t + d u_x + e u = 0$, trong đó $a, b > 0$ và mọi hệ số đều có đạo hàm cấp một liên tục.
:::

::: exercise exr:pne-leapfrog-energy {level=2 compute=true}
Hãy tính năng lượng @eq:pne-leapfrog-energy cho dây được gảy trong @ex:pwv-plucked với $N = 100$ và giá trị ban đầu @eq:pwv-leapfrog-start. Lấy $\lambda = 0.9$, $1$ và $1.05$, và tối đa $10^5$ bước. Phần 1 của @prop:pne-leapfrog đúng cho cả ba trường hợp. Bạn thấy gì?
:::

::: exercise exr:pne-lean-energy {level=1 lean=true}
Trong Lean với Mathlib, cho `E : ℝ → ℝ` khả vi với `E 0 = 0`, `0 ≤ E t` với mọi `t`, và `deriv E t ≤ 0` khi `0 < t`. Hãy chứng minh rằng `E t = 0` khi `0 ≤ t`. Hãy dùng `antitoneOn_of_deriv_nonpos`.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một thanh quên đi trạng thái ban đầu của nó, còn một dây thì không.
- Dòng nhiệt có một quá khứ duy nhất, vậy mà bạn không thể tính được nó. Trên thực tế, tính duy nhất cho bạn điều gì?
- Vì sao những người xây dựng không làm các bộ giảm chấn của một tòa tháp cao mạnh nhất có thể?
- Dự án: hãy quay chậm một dây đàn guitar hoặc một sợi dây treo. Hãy đo xem biên độ của nó giảm thế nào, và tìm hệ số tắt dần $a$.
