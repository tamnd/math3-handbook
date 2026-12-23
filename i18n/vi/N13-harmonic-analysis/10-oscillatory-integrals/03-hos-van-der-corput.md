---
title: "Bổ đề van der Corput"
source: content/N13-harmonic-analysis/10-oscillatory-integrals/03-hos-van-der-corput.md
source_hash: "f0f612fe"
translator: agent
reviewed_by: ""
---

## Một cận từ một đạo hàm

Hằng số trong @thm:hos-nonstationary phụ thuộc vào nhiều đạo hàm của $\varphi$. Nếu pha có các tham số, một cận với một hằng số cố định có thể có giá trị hơn một sự giảm nhanh. Trên đường thẳng chỉ cần một cận dưới của một đạo hàm.

::: theorem thm:hos-van-der-corput (Bổ đề van der Corput) {lean="none: new; Mathlib has no van der Corput lemma"}
Cho $k \ge 1$, và cho $\varphi \colon [a, b] \to \mathbb{R}$ có $k$ đạo hàm liên tục với $|\varphi^{(k)}| \ge 1$ trên $[a, b]$. Nếu $k = 1$, giả sử thêm rằng $\varphi'$ đơn điệu. Khi đó
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, dx \Big| \le c_k \, \lambda^{-1/k} , \qquad c_k = 5 \cdot 2^{k-1} - 2 \qquad (\lambda > 0) . $$
:::

Vậy $c_1 = 3$, $c_2 = 8$ và $c_3 = 18$. Không có điều gì khác về $\varphi$ và $[a, b]$ ảnh hưởng đến cận. Đây là **bổ đề van der Corput**. Với $k \ge 2$ chứng minh cắt bỏ một khoảng ngắn mà trên đó đạo hàm cấp $k - 1$ nhỏ (@fig:hos-van-der-corput).

::: figure fig:hos-van-der-corput {fig=n13-hos-van-der-corput width=0.8}
Bước từ $k = 1$ đến $k = 2$ cho một pha có $\varphi'' \ge 1$. Trên khoảng độ dài $2\delta$ quanh điểm thấp nhất $c$ (tô màu) ta chặn tích phân bởi $2\delta$. Ở ngoài khoảng này $|\varphi'| \ge \delta$, và ta áp dụng trường hợp $k = 1$.
:::

::: proof
*Trường hợp $k = 1$.* Hàm $\varphi'$ liên tục và không bao giờ bằng $0$, nên nó chỉ có một dấu. Do đó $g = \frac{1}{\varphi'}$ đơn điệu với $|g| \le 1$, và biến phân của nó là $|g(b) - g(a)| \le 1$. Đặt $H = \frac{1}{i\lambda} \, e^{i\lambda\varphi}$. Khi đó $H' = \varphi' \, e^{i\lambda\varphi}$ và $|H| = \frac1\lambda$. Theo @thm:bv-parts cho phần thực và phần ảo của $H$
$$ \int_a^b e^{i\lambda\varphi} \, dx = \int_a^b g \, H' \, dx = g(b) H(b) - g(a) H(a) - \int_a^b H \, dg . $$
Mỗi số hạng trong ba số hạng này không quá $\frac1\lambda$. Ta được $c_1 = 3$.

*Từ $k$ đến $k + 1$.* Cho $|\varphi^{(k+1)}| \ge 1$. Ta có thể giả sử $\varphi^{(k+1)} \ge 1$, vì $-\varphi$ cho tích phân liên hợp phức. Khi đó $\varphi^{(k)}$ tăng, và $\varphi^{(k)}(x) - \varphi^{(k)}(y) \ge x - y$ với $x \ge y$. Gọi $c$ là điểm của $[a, b]$ mà tại đó $|\varphi^{(k)}|$ nhỏ nhất. Hoặc $\varphi^{(k)}(c) = 0$, hoặc $c$ là một đầu mút và $\varphi^{(k)}$ chỉ có một dấu trên $[a, b]$. Trong cả hai trường hợp $|\varphi^{(k)}(x)| \ge |x - c|$ với mọi $x \in [a, b]$.

Cho $\delta > 0$. Các điểm của $[a, b]$ có $|x - c| \ge \delta$ tạo thành không quá hai khoảng, và ở đó $|\varphi^{(k)}| \ge \delta$. Trên mỗi khoảng ấy ta áp dụng trường hợp $k$ cho pha $\frac\varphi\delta$ với tham số $\lambda\delta$. Khi $k = 1$ hàm $\varphi'$ đơn điệu, như trường hợp này đòi hỏi. Phần còn lại của $[a, b]$ có độ dài không quá $2\delta$, và ở đó ta dùng $|e^{i\lambda\varphi}| = 1$. Tổng cộng, tích phân trên $[a, b]$ không quá $2 c_k \, (\lambda\delta)^{-1/k} + 2\delta$. Hai số hạng có cùng cấp khi $\delta = \lambda^{-1/(k+1)}$. Khi đó $\lambda\delta = \lambda^{k/(k+1)}$, và cả hai lũy thừa đều là $\lambda^{-1/(k+1)}$. Vậy trường hợp $k + 1$ đúng với $c_{k+1} = 2 c_k + 2$.

*Hằng số.* Ta có $5 - 2 = 3$ và $2 (5 \cdot 2^{k-1} - 2) + 2 = 5 \cdot 2^k - 2$.
:::

Nếu $|\varphi^{(k)}| \ge \mu > 0$, ta áp dụng bổ đề cho $\frac\varphi\mu$ và $\lambda\mu$, và cận là
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, dx \Big| \le c_k \, (\lambda\mu)^{-1/k} . $$ {#eq:hos-mu}
Với $k = 1$ bổ đề sai đối với một số $\varphi'$ không đơn điệu (@exr:hos-monotone).

::: example ex:hos-constant (Hằng số đối với $x^2$)
Với $\varphi(x) = x^2$ trên $[-1, 1]$ ta có $\varphi'' = 2$. Theo @eq:hos-mu, $\lambda^{1/2} |I(\lambda)| \le \frac{8}{\sqrt2} = 5.657$. Theo @eq:hos-fresnel, $\lambda^{1/2} |I(\lambda)| = 2 |F(\sqrt\lambda)|$. Tính toán cho thấy giá trị lớn nhất của nó là $2.379$, tại $\lambda = 2.30$. Giới hạn khi $\lambda \to \infty$ là $\sqrt\pi = 1.772$ (@fig:hos-constant).
:::

::: figure fig:hos-constant {fig=n13-hos-constant width=0.8}
Số $\lambda^{1/2} \, |I(\lambda)|$ với pha $x^2$ trên $[-1, 1]$. Nó lớn nhất tại $\lambda = 2.30$, với giá trị $2.379$, và dần tới $\sqrt\pi$ (nét đứt) với những sóng nhỏ dần.
:::

## Một biên độ

::: proposition prop:hos-amplitude (Bổ đề van der Corput với một biên độ) {lean="none: new; Mathlib has no van der Corput lemma"}
Cho $\varphi$ như trong @thm:hos-van-der-corput, và cho $g \colon [a, b] \to \mathbb{C}$ có biến phân bị chặn $V(g)$. Khi đó
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, g(x) \, dx \Big| \le c_k \, \lambda^{-1/k} \, \big( |g(b)| + V(g) \big) . $$
Nếu $g$ có đạo hàm liên tục, thì $V(g) = \int_a^b |g'| \, dx$.
:::

Chứng minh là @exr:hos-amplitude: ta lấy tích phân từng phần với $x \mapsto \int_a^x e^{i\lambda\varphi} \, dt$, và hàm này bị chặn nhờ bổ đề trên $[a, x]$. Chỉ giả thiết $g$ bị chặn thì không đủ. Với $g = e^{-i\lambda\varphi}$ không có gì triệt tiêu.

## Những khoảng vô hạn

Cho $k \ge 2$ và cho $\varphi$ trơn trên $\mathbb{R}$ với $\varphi^{(k)} \ge 1$. Tích phân của $e^{i\lambda\varphi}$ trên $\mathbb{R}$ hội tụ theo nghĩa tích phân suy rộng. Với $x \ge 0$ ta có $\varphi^{(k-1)}(x) \ge \varphi^{(k-1)}(0) + x$. Vậy với $u$ lớn và $v > u$ đạo hàm cấp $k - 1$ ít nhất là $\frac u2$ trên $[u, v]$, và nó đơn điệu. Theo @eq:hos-mu cho $k - 1$ tích phân trên $[u, v]$ không quá $c_{k-1} (\frac{\lambda u}{2})^{-1/(k-1)}$, và số này dần tới $0$ khi $u \to \infty$. Đầu kia cũng vậy. Cận $c_k \lambda^{-1/k}$ đúng trên mỗi khoảng, nên nó đúng cho giới hạn.

::: example ex:hos-airy-bound (Một cận cho hàm Airy)
Hàm Airy được định nghĩa bằng một tích phân suy rộng với mỗi số thực $x$:
$$ \operatorname{Ai}(x) = \frac1\pi \int_0^\infty \cos\big( \tfrac{t^3}{3} + xt \big) \, dt = \frac{1}{2\pi} \int_{-\infty}^\infty e^{i(t^3/3 + xt)} \, dt . $$ {#eq:hos-airy}
Pha có đạo hàm cấp ba bằng $2$, với mỗi $x$. Vậy tích phân hội tụ, và $|{\operatorname{Ai}(x)}| \le \frac{18}{2\pi} \, 2^{-1/3} < 2.28$ với mọi $x$. Pha có hai điểm tới hạn khi $x < 0$ và không có điểm nào khi $x > 0$. Bổ đề không nhận ra sự khác nhau này.
:::

::: check chk:hos-van-der-corput
1. Trong trường hợp $k = 1$ hãy chứng minh rằng $|g(a)| + |g(b)| + |g(b) - g(a)| = 2 \max(|g(a)|, |g(b)|)$. Từ đó ta được những hằng số $c_k$ nào?
2. Theo @eq:hos-mu ta có cận nào cho $\int_0^1 e^{i\lambda x^3} \, dx$?
3. Bổ đề trong trường hợp $k = 2$ có đúng cho $\varphi(x) = |x|$ trên $[-1, 1]$ không?
:::
