---
title: "Điều mà nguyên lý Dirichlet che giấu"
source: content/N9-partial-differential-equations/08-energy-methods/03-pne-counterexample.md
source_hash: "4c117e00"
translator: agent
reviewed_by: ""
---

Riemann đã dùng nguyên lý này để chứng minh rằng tồn tại một hàm điều hòa với giá trị biên cho trước: hãy lấy hàm có tích phân Dirichlet nhỏ nhất. Lập luận này có hai lỗ hổng. Tích phân có thể vô hạn với mọi hàm có các giá trị biên đó. Còn nếu tích phân hữu hạn thì các giá trị của nó có một cận dưới đúng, nhưng không có gì bảo đảm rằng một hàm nào đó đạt được cận này.

## Dữ kiện liên tục với tích phân vô hạn

::: proposition prop:pne-hadamard (Ví dụ Hadamard) {lean="none: needs a series of harmonic functions on the disc with a nonintegrable Dirichlet integral, a computation with Fourier series of the boundary not done here"}
Cho $B$ là đĩa đơn vị, và cho $g(\theta) = \sum_{n=1}^\infty n^{-2} \sin(n! \, \theta)$ trên biên của nó.

1. Hàm $g$ liên tục. Hàm $u(r, \theta) = \sum_{n=1}^\infty n^{-2} \, r^{n!} \sin(n! \, \theta)$ liên tục trên $\bar B$, điều hòa trong $B$, và bằng $g$ trên $\partial B$.
2. Với $0 < \rho < 1$, tích phân Dirichlet của $u$ trên đĩa $r < \rho$ bằng $\pi \sum_{n=1}^\infty n! \, n^{-4} \rho^{2 \cdot n!}$, và số này dần tới $\infty$ khi $\rho \to 1$.
3. Mọi $v \in C(\bar B) \cap C^1(B)$ với $v = g$ trên $\partial B$ đều có $D(v) = \infty$.
:::

::: proof
*Phần 1.* Với mọi $r \le 1$, giá trị tuyệt đối của các số hạng không vượt quá $n^{-2}$. Vậy cả hai chuỗi hội tụ đều, và các tổng liên tục. Mỗi số hạng là hàm điều hòa, vì nó là phần ảo của $n^{-2} (x + iy)^{n!}$. Một giới hạn đều của các hàm điều hòa có tính chất giá trị trung bình, nên nó là hàm điều hòa (@thm:plp-converse).

*Phần 2.* Khi $r \le \rho$, các chuỗi đạo hàm hội tụ đều. Các hàm $\sin m\theta$ với các $m$ khác nhau trực giao trên $(0, 2\pi)$, và các hàm $\cos m\theta$ cũng vậy. Vậy tích phân bằng tổng các tích phân của từng số hạng, và theo phép tính trong @ex:pne-disc, số hạng $r^m \sin m\theta$ cho $\pi m \rho^{2m}$. Với mỗi $N$, tổng không nhỏ hơn tổng của $N$ số hạng đầu, và tổng này dần tới $\pi \sum_{n \le N} n! \, n^{-4}$ khi $\rho \to 1$. Số này lớn tùy ý, vì $n! \, n^{-4} \to \infty$.

*Phần 3.* Với $m \ge 1$, đặt $b_m(r) = \frac1\pi \int_0^{2\pi} v(r, \theta) \sin m\theta \, d\theta$. Hàm này liên tục trên $[0, 1]$ với $b_m(0) = 0$, và $b_m(1)$ là hệ số sin của $g$. Khi $0 < r < 1$ ta có $b_m' = \frac1\pi \int_0^{2\pi} v_r \sin m\theta \, d\theta$, và tích phân từng phần cho $m b_m = \frac1\pi \int_0^{2\pi} v_\theta \cos m\theta \, d\theta$. Theo bất đẳng thức Bessel, với mỗi $M$,
$$ \int_0^{2\pi} \Big( v_r^2 + \frac{v_\theta^2}{r^2} \Big) r \, d\theta \ge \pi \sum_{m=1}^{M} \Big( r \, b_m'^2 + \frac{m^2 b_m^2}{r} \Big) \ge \pi \sum_{m=1}^M 2m \, b_m b_m' = \pi \sum_{m=1}^M m \, (b_m^2)' . $$
Lấy tích phân trên $\varepsilon < r < 1 - \varepsilon$ rồi cho $\varepsilon \to 0$. Vậy
$$ D(v) \ge \pi \sum_{m=1}^{M} m \, b_m(1)^2 . $$ {#eq:pne-fourier-bound}
Với $M = N!$, vế phải bằng $\pi \sum_{n \le N} n! \, n^{-4}$, và đại lượng này không bị chặn.
:::

@fig:pne-hadamard cho thấy hàm $g$ và sự tăng của tích phân.

::: figure fig:pne-hadamard {fig=n9-pne-hadamard width=0.95}
(a) Các tổng riêng của $g$ với $3$ và với $5$ số hạng khi $0 \le \theta \le \pi$. Các số hạng sau đó làm tổng thay đổi ít hơn $\sum_{n > 5} n^{-2} < 0.182$. (b) Tích phân Dirichlet trên cả đĩa của tổng riêng gồm $N$ số hạng của $u$, chia cho $\pi$, với $N = 1, \dots, 10$, trên thang logarit.
:::

Vậy bài toán Dirichlet với $g$ có nghiệm, nhưng nguyên lý Dirichlet không tìm được nghiệm đó. Hadamard đã công bố lập luận này với các tần số $2^{2p}$ và các hệ số $2^{-p}$ [@hadamard1906b]. Hàm $g$ liên tục, nhưng đồ thị của nó gồ ghề đến mức một màng căng trên nó sẽ cần năng lượng vô hạn.

## Một cận dưới đúng không đạt được

Weierstrass đã chỉ ra lỗ hổng thứ hai. Đặt $J(v) = \int_{-1}^1 x^2 v'(x)^2 \, dx$ với mọi $v$ lớp $C^1$ trên $[-1, 1]$ có $v(-1) = 0$ và $v(1) = 1$. Các hàm tăng từ $0$ lên $1$ trong một lớp mỏng quanh $x = 0$ làm cho $J(v)$ nhỏ tùy ý, vì ở đó $x^2$ nhỏ. Vậy cận dưới đúng bằng $0$. Nhưng $J(v) = 0$ buộc $v' = 0$, và khi đó $v(-1) = v(1)$. @exr:pne-weierstrass có phép tính này, cùng một bất đẳng thức mà nhờ nó Hilbert đã lấp lỗ hổng cho tích phân Dirichlet.

## Giá trị nhỏ nhất trong không gian năng lượng

Ngày nay người ta lấp lỗ hổng bằng một không gian đầy đủ. Cho $U$ bị chặn, mở và khác rỗng, với biên tùy ý. Không gian năng lượng $V(U)$ của @def:psv-energy gồm các giới hạn của các hàm thử, và với $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$ nó là một không gian Hilbert, nhờ bất đẳng thức Poincaré (@prop:psv-poincare). Trong không gian đó, $D(v) = D(v, v)$.

::: theorem thm:pne-weak (Năng lượng nhỏ nhất) {lean="none: Mathlib has no Sobolev space H^1_0 with the Riesz representation of the Dirichlet form"}
Cho $U$ bị chặn, mở và khác rỗng, và cho $f \in L^2(U)$. Với $v \in V(U)$, đặt $J(v) = \frac12 D(v) - \int_U f v \, dx$.

1. Có đúng một $u \in V(U)$ sao cho $D(u, v) = \int_U f v \, dx$ với mọi $v \in V(U)$.
2. Với mọi $v \in V(U)$ ta có $J(v) = J(u) + \frac12 D(v - u)$. Vậy $J$ có giá trị nhỏ nhất trên $V(U)$, và $u$ là hàm duy nhất đạt giá trị đó.
3. Hàm $u$ giải $-\Delta u = f$ theo nghĩa
$$ -\int_U u \, \Delta\psi \, dx = \int_U f \psi \, dx \qquad \text{với mọi } \psi \in C_c^\infty(U) . $$ {#eq:pne-weak}
:::

::: proof
Kế hoạch: xem $\int_U f v \, dx$ như một phiếm hàm trên một không gian Hilbert, rồi biểu diễn nó.

*Phần 1.* Ánh xạ $\ell(v) = \int_U f v \, dx$ tuyến tính trên $V(U)$. Theo bất đẳng thức Cauchy-Schwarz và @eq:psv-poincare, $|\ell(v)| \le \lVert f \rVert \lVert v \rVert \le \frac d\pi \lVert f \rVert D(v)^{1/2}$, trong đó $U$ nằm giữa hai mặt phẳng song song cách nhau $d$. Vậy $\ell$ bị chặn. Theo định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), có đúng một $u \in V(U)$ sao cho $D(u, v) = \ell(v)$ với mọi $v$.

*Phần 2.* Đặt $\varphi = v - u \in V(U)$. Khi đó $J(u + \varphi) = J(u) + D(u, \varphi) - \ell(\varphi) + \frac12 D(\varphi)$, và hai số hạng ở giữa triệt tiêu nhau. Nếu $D(\varphi) = 0$ thì $\varphi = 0$ theo @eq:psv-poincare.

*Phần 3.* Các hàm thử thuộc $V(U)$. Với $v = \psi$, phần 1 cho $\int_U \nabla u \cdot \nabla\psi \, dx = \int_U f \psi \, dx$. Theo @eq:psv-gradient, với $\partial_i \psi$ thay cho $\psi$, vế trái bằng $-\int_U u \, \Delta\psi \, dx$.
:::

Đây là sự tồn tại, cho mọi tập mở bị chặn. Cái giá phải trả là một ý nghĩa yếu hơn. Ta không khẳng định rằng $u$ có đạo hàm cấp hai, hay rằng $u(x) \to 0$ tại mỗi điểm biên. Giá trị $0$ trên $\partial U$ chỉ nằm trong mệnh đề $u \in V(U)$. Nếu $f = 0$ trên một tập mở $W \subseteq U$ thì $u$ là hàm điều hòa ở đó sau khi được sửa trên một tập có độ đo không, theo bổ đề Weyl (@thm:plp-weyl). Ta cũng tìm lại được nghiệm cổ điển: cho $u_0 \in C^2(U) \cap C(\bar U)$ với $-\Delta u_0 = f$, $u_0 = 0$ trên $\partial U$ và $D(u_0) < \infty$. Khi đó $u_0 \in V(U)$ theo @prop:psv-classical. Tích phân từng phần cho $D(u_0, \psi) = \int_U f \psi \, dx$ với các hàm thử $\psi$, và qua giới hạn, đẳng thức này đúng với mọi $v \in V(U)$. Vậy $u_0 = u$.

Giá trị biên đi vào qua một hàm đã biết. Cho $G$ thuộc lớp $C^2$ trên $\bar U$, và cho $w$ là nghiệm trong $V(U)$ ứng với nguồn $\Delta G$. Khi đó $D(w, \varphi) = -D(G, \varphi)$ với mọi $\varphi \in V(U)$, và như trong @eq:pne-expand, hàm $G + w$ có tích phân Dirichlet nhỏ nhất trong lớp $G + V(U)$. Vậy với giá trị biên hiểu theo nghĩa yếu hơn này, kế hoạch của Riemann thành công ngay khi có một hàm $G$ như vậy mang các giá trị biên cho trước.

::: check chk:pne-counterexample
1. Với những $s > 0$ nào thì hàm $\sum_{k=1}^\infty 2^{-sk} \, r^{2^k} \cos(2^k \theta)$ có tích phân Dirichlet hữu hạn trên đĩa đơn vị?
2. Cho $f = 1$ và $U = (0, 1)$. Hãy tìm $u$ và giá trị nhỏ nhất của $J$.
3. Chứng minh của @thm:pne-weak dùng tính đầy đủ của $V(U)$ ở đâu?
:::
