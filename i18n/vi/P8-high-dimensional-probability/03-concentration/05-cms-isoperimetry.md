---
title: "Bài toán đẳng chu"
source: content/P8-high-dimensional-probability/03-concentration/05-cms-isoperimetry.md
source_hash: "ad71cb9b"
translator: agent
reviewed_by: ""
---

Trong các tập có độ đo $\frac12$, tập nào có các lân cận nhỏ nhất? Câu trả lời cho ta hàm tập trung. Với mặt cầu và với không gian Gauss, câu trả lời đã được biết. Ta phát biểu hai định lý mà không chứng minh; @exr:cms-two-point chứng minh định lý thứ nhất.

::: theorem thm:cms-sphere-isoperimetry (Định lý đẳng chu trên mặt cầu) {lean="none: không có trong Mathlib"}
Cho $n \ge 2$, cho $u \in \mathbb{R}^n$ là một vectơ đơn vị, cho $A \subseteq S^{n-1}$ là một tập Borel với $0 < \sigma_{n-1}(A) < 1$, và cho $B = \{ \xi : \langle \xi, u \rangle \ge s \}$ có cùng độ đo với $A$. Khi đó $\sigma_{n-1}(A_t) \ge \sigma_{n-1}(B_t)$ với mọi $t > 0$.
:::

Ở đây $s \in (-1, 1)$, và $B$ là một chỏm cầu khi $s \ge 0$, là phần bù của một chỏm cầu mở khi $s < 0$. Paul Lévy tìm ra định lý này, và Erhard Schmidt chứng minh nó một cách đầy đủ [@schmidt1948; @levy1951]. Với không gian Gauss, các tập tốt nhất là các nửa không gian.

::: theorem thm:cms-gauss-isoperimetry (Bất đẳng thức đẳng chu Gauss) {lean="none: không có trong Mathlib"}
Cho $A \subseteq \mathbb{R}^n$ là một tập Borel với $\gamma^n(A) = \Phi(a)$, trong đó $a \in \mathbb{R}$. Khi đó $\gamma^n(A_t) \ge \Phi(a + t)$ với mọi $t > 0$.
:::

Đây là **bất đẳng thức đẳng chu Gauss** của Borell và của Sudakov cùng Tsirelson [@borell1975; @sudakovtsirelson1974]. Với nửa không gian $\{ x_1 \le a \}$, dấu bằng xảy ra, vì lân cận của nó là $\{ x_1 < a + t \}$. Các chứng minh ban đầu xuất phát từ @thm:cms-sphere-isoperimetry trong số chiều cao và chiếu mặt cầu lên $\mathbb{R}^n$ như trong @thm:rvd-maxwell. @fig:cms-isoperimetry so sánh ba tập có độ đo $\frac12$.

::: figure fig:cms-isoperimetry {fig=p8-cms-isoperimetry width=1.0 panels=3}
Ba tập trong mặt phẳng với $\gamma^2(A) = \frac12$ (màu đậm) và các lân cận $A_{1/2}$ của chúng (màu nhạt). (a) Nửa mặt phẳng $x_1 \le 0$: $\gamma^2(A_{1/2}) = \Phi(\frac12) = 0.691$. (b) Dải $\lvert x_1 \rvert \le 0.674$: $0.760$. (c) Hai nửa mặt phẳng $\lvert x_1 \rvert \ge 0.674$: $0.861$. Các đường màu xám là hai trục, và hai đường tròn nét đứt có bán kính $1$ và $2$.
:::

Tên gọi này xuất phát từ biên. Với một tập có biên trơn và với $t$ nhỏ, độ đo của $A_t \setminus A$ xấp xỉ bằng $t$ nhân với một độ lớn có trọng số của biên. Vậy trong các tập như thế có cùng độ đo, nửa không gian có biên nhỏ nhất, giống như hình tròn trong mặt phẳng khi cho trước diện tích.

## Các tập có một nửa độ đo

::: proposition prop:cms-half-measure (Lân cận của các tập lớn) {lean="none: cần các định lý đẳng chu"}
Cho $t > 0$.

1. Nếu $A \subseteq \mathbb{R}^n$ là một tập Borel với $\gamma^n(A) \ge \frac12$ thì $\gamma^n(A_t) \ge \Phi(t) \ge 1 - \frac12 e^{-t^2/2}$.
2. Nếu $n \ge 2$ và $A \subseteq S^{n-1}$ là một tập Borel với $\sigma_{n-1}(A) \ge \frac12$ thì $\sigma_{n-1}(A_t) \ge 1 - e^{-nt^2/4}$.
:::

::: proof
1. Nếu $\gamma^n(A) = 1$ thì $A$ trù mật và $A_t = \mathbb{R}^n$. Nếu không, $\gamma^n(A) = \Phi(a)$ với $a \ge 0$, nên $\gamma^n(A_t) \ge \Phi(a + t) \ge \Phi(t)$. Với bất đẳng thức thứ hai, đặt $x = t + y$:
$$ 1 - \Phi(t) = \frac1{\sqrt{2\pi}} \int_0^\infty e^{-(t + y)^2/2} \, dy \le e^{-t^2/2} \, \frac1{\sqrt{2\pi}} \int_0^\infty e^{-y^2/2} \, dy = \frac12 e^{-t^2/2} . $$

2. Với $n \ge 2$, hàm $r \mapsto \sigma_{n-1}(A \cap \{ \xi_1 \le r \})$ liên tục, vì các tập $\{ \xi_1 = r \}$ có độ đo $0$. Vậy $A$ chứa một tập có độ đo đúng bằng $\frac12$, và ta có thể giả sử $\sigma_{n-1}(A) = \frac12$. Theo @thm:cms-sphere-isoperimetry, chỉ cần xét nửa mặt cầu $B = \{ \xi_1 \le 0 \}$.

Một điểm có $\xi_1 = \sin\varphi$ và $0 \le \varphi \le \frac\pi2$ tạo góc $\varphi$ với điểm gần nhất của $B$, nên khoảng cách từ nó đến $B$ là $2 \sin\frac\varphi2$. Nếu khoảng cách này ít nhất là $t$ thì $t \le \sqrt2$, và $\xi_1 = 2 \sin\frac\varphi2 \cos\frac\varphi2 \ge t \sqrt{1 - t^2/4}$, vì $\sin\varphi$ tăng trên $[0, \frac\pi2]$. Vậy với $t \le \sqrt2$, phần bù của $B_t$ nằm trong chỏm cầu với $\varepsilon = t\sqrt{1 - t^2/4}$, và @prop:cms-cap cho
$$ 1 - \sigma_{n-1}(B_t) \le \exp\Big( -\frac{nt^2}2 \Big( 1 - \frac{t^2}4 \Big) \Big) \le e^{-nt^2/4} . $$
Với $t > \sqrt2$, phần bù là tập rỗng.
:::

Vậy ta biết hàm tập trung của không gian Gauss: $\alpha(t) = 1 - \Phi(t)$ trong mọi số chiều, với dấu bằng đạt được ở các nửa không gian. Theo @prop:cms-equivalence, mỗi hàm $1$-Lipschitz $f$ trên $\mathbb{R}^n$ thỏa mãn $\mathbb{P}(f(g) \ge Mf + t) \le 1 - \Phi(t)$. Với hàm $f(x) = x_1$, dấu bằng xảy ra.

## So sánh với chứng minh bằng phép quay

@thm:cms-gauss cũng cho thông tin về các tập. Cho $\gamma^n(A) \ge \frac12$, đặt $f(x) = d(x, A)$ và $\kappa = \mathbb{E} f(g)$. Trên $A$ hàm $f$ bằng $0$, nên đuôi dưới cho $\frac12 \le \mathbb{P}(f(g) - \kappa \le -\kappa) \le e^{-2\kappa^2/\pi^2}$. Do đó $\kappa \le \pi \sqrt{\frac12 \log 2} < 1.85$, và đuôi trên cho
$$ 1 - \gamma^n(A_t) = \mathbb{P}(f(g) \ge t) \le \exp\Big( -\frac{2(t - 1.85)^2}{\pi^2} \Big) \qquad (t \ge 1.85) . $$ {#eq:cms-sets-from-rotation}
Tại $t = 4$, cận này là $0.39$, còn giá trị tốt nhất có thể, $1 - \Phi(4)$, là $3.2 \cdot 10^{-5}$. Chứng minh bằng phép quay cho đúng dạng, một đuôi Gauss không chứa số chiều, và phần lớn các ứng dụng trong cuốn này chỉ cần dạng đó.

::: check chk:cms-isoperimetry
1. Tính $\gamma^1(A_t)$ với $A = \{ \lvert x \rvert \ge a \}$, trong đó $\gamma^1(A) = \frac12$ và $t = a$.
2. Tìm $\sigma_{n-1}(A_t)$ với $t = \sqrt2$, nửa mặt cầu $A = \{ \xi_1 \le 0 \}$ và $n \ge 2$.
3. Vì sao cận trong phần 2 của mệnh đề có nhân tử $\frac14$ chứ không phải $\frac12$?
:::
