---
title: "Các hàm đơn điệu"
source: content/N6-measure/10-differentiation/07-ldiff-monotone.md
source_hash: "89c07ca7"
translator: agent
reviewed_by: ""
---

Một hàm tăng có thể có không quá đếm được bước nhảy, và nó có thể tăng trên một tập có độ đo không, như hàm Cantor. Lebesgue đã chứng minh rằng nó vẫn khả vi hầu khắp nơi. Ta chứng minh điều đó bằng các độ đo: đạo hàm của $F$ là mật độ của độ đo $\mu_F$, và phần kỳ dị của $\mu_F$ không thêm gì vào đạo hàm.

::: proposition prop:ldiff-measure-derivative (Đạo hàm của các độ đo trên đường thẳng)
Cho $\nu$ là một độ đo Borel trên $\mathbb{R}$, hữu hạn trên các tập bị chặn, với phân tích Lebesgue $\nu = g \cdot m + \lambda$, trong đó $\lambda \perp m$ (@thm:radn-lebesgue-decomposition, @thm:radn-radon-nikodym). Khi đó với hầu hết mọi $x$,
$$ \lim_{k \to \infty} \frac{\nu(E_k)}{m(E_k)} = g(x) $$
với mọi dãy các tập Borel $E_k$ co lại đều về $x$.
:::

::: proof
Ở đây $g \ge 0$ khả tích địa phương, vì $\nu$ hữu hạn trên các tập bị chặn. Theo @prop:ldiff-nicely, $\int_{E_k} g / m(E_k) \to g(x)$ tại mỗi điểm Lebesgue của $g$. Nếu $E_k \subseteq B(x, r_k)$ với $m(E_k) \ge \kappa \, m(B(x, r_k))$, thì $\lambda(E_k) / m(E_k) \le \lambda(B(x, r_k)) / (2 \kappa r_k)$. Vậy chỉ cần chứng tỏ rằng $\lambda(B(x, r)) / 2r \to 0$ khi $r \to 0$ với hầu hết mọi $x$.

Có một tập có độ đo không $Z$ với $\lambda(\mathbb{R} \setminus Z) = 0$. Cố định $\alpha > 0$ và một khoảng mở bị chặn $J$, và cho $F_\alpha$ là tập các $x \in J \setminus Z$ với $\limsup_{r \to 0} \lambda(B(x, r)) / 2r > \alpha$. Cho $\varepsilon > 0$. Theo @thm:omeas-stieltjes và @thm:omeas-extension, $\lambda = \mu_H$ với một hàm tăng liên tục phải $H$, và $\lambda(J \setminus Z) = 0$ là cận dưới đúng của $\sum_i (H(b_i) - H(a_i))$ trên các phủ của $J \setminus Z$ bằng các khoảng $(a_i, b_i]$. Lấy một phủ như vậy với tổng nhỏ hơn $\varepsilon$, và mở rộng mỗi $(a_i, b_i]$ thành $(a_i, b_i + \eta_i)$ với $H(b_i + \eta_i) - H(b_i) < 2^{-i} \varepsilon$. Hợp của chúng, cắt lại vào $J$, là một tập mở $U \supseteq J \setminus Z$ với $\lambda(U) < 2\varepsilon$.

Mỗi $x \in F_\alpha$ là tâm của một hình cầu $B(x, r) \subseteq U$ với $r \le 1$ và $\lambda(B(x, r)) > 2 \alpha r$. Phần 2 của @thm:ldiff-vitali-lemma cho các hình cầu rời nhau $B_1, B_2, \dots$ trong số đó, có bán kính $r_i$, với $F_\alpha \subseteq \bigcup_i 5B_i$. Vậy
$$ m^*(F_\alpha) \le \sum_i 10 r_i \le \frac{5}{\alpha} \sum_i \lambda(B_i) \le \frac{5}{\alpha} \lambda(U) < \frac{10 \varepsilon}{\alpha} . $$
Vậy $F_\alpha$ có độ đo không. Hợp của $Z$ và của các tập $F_\alpha$ với $\alpha = 1, \frac12, \dots$ và $J = (-j, j)$ có độ đo không, và ở ngoài nó $\lambda(B(x, r)) / 2r \to 0$.
:::

Chứng minh trên $\mathbb{R}^n$ cũng vậy khi $\lambda$ chính quy ngoài. Chương 12 chứng tỏ rằng mọi độ đo Borel trên $\mathbb{R}^n$ hữu hạn trên các tập bị chặn đều chính quy ngoài.

::: theorem thm:ldiff-monotone (Định lý Lebesgue về các hàm đơn điệu)
1. Cho $F : [a, b] \to \mathbb{R}$ tăng. Khi đó $F$ khả vi hầu khắp nơi, $F' \ge 0$ khả tích, và
$$ \int_a^b F'(x) \, dx \le F(b) - F(a) . $$ {#eq:ldiff-monotone}
2. Mỗi $F \in BV[a, b]$ khả vi hầu khắp nơi, với $F' \in L^1[a, b]$.
:::

::: proof
Trước hết cho $F$ liên tục phải. Đặt $F = F(a)$ bên trái $a$ và $F = F(b)$ bên phải $b$, và viết $\mu_F = g \cdot m + \lambda$ như trong @prop:ldiff-measure-derivative. Với $h_k \downarrow 0$ các khoảng $(x, x + h_k]$ và $(x - h_k, x]$ co lại đều về $x$ (@sec:ldiff-nicely), và $\mu_F$ cho chúng các khối lượng $F(x + h_k) - F(x)$ và $F(x) - F(x - h_k)$. Vậy với hầu hết mọi $x$ cả hai thương sai phân một phía đều dần tới $g(x)$, và $F'(x) = g(x)$. Ngoài ra $\int_a^b g \le \mu_F((a, b]) = F(b) - F(a)$.

Với một hàm tăng $F$ tổng quát, cho $G(x) = F(x^+)$ với $a \le x < b$, và $G(b) = F(b)$. Khi đó $G$ tăng và liên tục phải, nên $G$ khả vi hầu khắp nơi. Ngoài ra $F(y^-) = G(y^-)$ và $F(y) \le G(y)$, nên
$$ G(y^-) \le F(y) \le G(y) \qquad (a < y < b) . $$
Cho $x$ là một điểm mà $F$ liên tục, nên $F(x) = G(x)$, và $G$ khả vi. Mọi điểm, trừ một tập có độ đo không, đều là những điểm như vậy, vì $F$ chỉ có không quá đếm được bước nhảy (@thm:bv-jumps). Với $\varepsilon > 0$ cho trước, $|G(z) - G(x) - G'(x)(z - x)| \le \varepsilon |z - x|$ với $z$ gần $x$, và cho $z \uparrow y$ ta được cùng cận đó cho $G(y^-)$. Vậy $F(y)$ nằm giữa hai số cách $G(x) + G'(x)(y - x)$ không quá $\varepsilon |y - x|$, và $F'(x) = G'(x)$. Khi đó $\int_a^b F' \le G(b) - G(a) \le F(b) - F(a)$, vì $G(a) \ge F(a)$.

Phần 2 suy ra từ phần 1 và @thm:bv-jordan, vì $F = F(a) + F_+ - F_-$ với $F_+$ và $F_-$ tăng.
:::

Bất đẳng thức @eq:ldiff-monotone có thể ngặt vì hai lý do: các bước nhảy và một phần kỳ dị liên tục. Với hàm Cantor, $\int_0^1 c' = 0 < 1$. @fig:ldiff-monotone cho thấy các bước nhảy của @ex:bv-jumps. Theo @thm:ldiff-ftc, đẳng thức trong @eq:ldiff-monotone đúng trên mọi khoảng khi và chỉ khi $F$ liên tục tuyệt đối.

::: figure fig:ldiff-monotone {fig=n6-ldiff-monotone width=0.95}
Bên trái: hàm tăng $F(x) = \frac{x}{2} + \sum 2^{-j}$ của @ex:bv-jumps, tổng lấy trên các $j \ge 2$ với $\frac1j \le x$ (màu mực), và tích phân $\frac{x}{2}$ của đạo hàm của nó (màu nhấn). Bên phải: các thương sai phân $(F(x + h) - F(x)) / h$ với $h = 0.01$. Chúng bằng $\frac12$ trừ trên các khoảng ngắn bên trái các bước nhảy, nơi chúng lớn (bị cắt ở $6$). Vậy $F' = \frac12$ hầu khắp nơi, và $\int_0^1 F' = \frac12 < 1 = F(1) - F(0)$.
:::

::: check chk:ldiff-monotone
1. Cho $F = \mathbf{1}_{[1/2, 1]}$ trên $[0, 1]$. Tìm $F'$ hầu khắp nơi, và so sánh $\int_0^1 F'$ với $F(1) - F(0)$.
2. Cho $F(x) = x + c(x)$ trên $[0, 1]$, với hàm Cantor $c$. Tìm $\int_0^1 F'$.
3. Trong chứng minh của @prop:ldiff-measure-derivative, vì sao ta dùng phần 2 của @thm:ldiff-vitali-lemma mà không dùng phần 1?
:::
