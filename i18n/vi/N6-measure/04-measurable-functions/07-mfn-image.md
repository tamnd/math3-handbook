---
title: Độ đo ảnh
source: content/N6-measure/04-measurable-functions/07-mfn-image.md
source_hash: "b56eaa72"
translator: agent
reviewed_by: ""
---

Một ánh xạ đo được mang một độ đo từ không gian này sang không gian khác. Ta đo một tập trong không gian mới bằng độ đo của nghịch ảnh của nó. Mục này bắt đầu với ánh xạ bình phương trên $[0, 1]$, rồi đưa ra định nghĩa, và kết thúc với hàm phân phối của một hàm đo được.

## Ánh xạ bình phương

Cho $T(x) = x^2$ trên $[0, 1]$, với độ đo Lebesgue $m$ trên $[0, 1]$. Chọn ngẫu nhiên một điểm $x$, một cách đều, và xét $y = x^2$. $y$ rơi vào đâu? Với $0 \le t \le 1$,
$$ \{ x \in [0, 1] : x^2 \le t \} = [0, \sqrt{t}] , $$
nên $y \le t$ trên một tập có độ đo $\sqrt{t}$. Định nghĩa $\nu(B) = m(T^{-1}(B))$ với các tập Borel $B \subseteq [0, 1]$. Khi đó với $0 < a < b \le 1$,
$$ \nu([a, b]) = \sqrt{b} - \sqrt{a} = \int_a^b \frac{dy}{2 \sqrt{y}} . $$
Vậy $\nu$ có mật độ $\frac{1}{2 \sqrt{y}}$, lớn ở gần $0$. Bốn phần tư của $[0, 1]$ đi tới các khoảng $[0, \frac{1}{16}]$, $[\frac{1}{16}, \frac14]$, $[\frac14, \frac{9}{16}]$ và $[\frac{9}{16}, 1]$. Mỗi khoảng có $\nu$-độ đo $\frac14$, và khoảng đầu tiên ngắn nhất. @fig:mfn-image minh họa điều này.

::: figure fig:mfn-image {fig=n6-mfn-image width=0.95}
Trái: đồ thị của $y = x^2$ trên $[0, 1]$. Bốn phần tư của trục $x$ đi tới bốn khoảng của trục $y$, mỗi khoảng có $\nu$-độ đo $\frac14$. Phải: mật độ $\frac{1}{2\sqrt{y}}$ của $\nu$, với cùng bốn khoảng đó. Mỗi dải dưới đường cong có diện tích $\frac14$.
:::

## Định nghĩa

::: definition def:mfn-image (Độ đo ảnh)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo, $(Y, \mathcal{B})$ là một không gian đo được, và $T : X \to Y$ là một ánh xạ đo được. **Độ đo ảnh** của $\mu$ qua $T$ là
$$ T_*\mu(B) = \mu(T^{-1}(B)), \qquad B \in \mathcal{B} . $$
Các tên gọi khác là độ đo đẩy tới của $\mu$ và phân phối của $T$.
:::

Tập $T^{-1}(B)$ thuộc $\mathcal{A}$ vì $T$ đo được, nên định nghĩa có nghĩa. Trong ví dụ trên, $\nu = T_*m$.

::: proposition prop:mfn-image-measure
Trong @def:mfn-image, $T_*\mu$ là một độ đo trên $(Y, \mathcal{B})$ với $T_*\mu(Y) = \mu(X)$. Nếu $S : Y \to Z$ là một ánh xạ đo được thứ hai thì $(S \circ T)_*\mu = S_*(T_*\mu)$.
:::

::: proof
Trước hết $T_*\mu(\varnothing) = \mu(\varnothing) = 0$ và $T_*\mu(Y) = \mu(X)$. Nếu $B_1, B_2, \dots$ là các tập rời nhau trong $\mathcal{B}$ thì các nghịch ảnh của chúng rời nhau, và nghịch ảnh của hợp là hợp của các nghịch ảnh. Vậy
$$ T_*\mu\Big(\bigcup_n B_n\Big) = \mu\Big(\bigcup_n T^{-1}(B_n)\Big) = \sum_n \mu(T^{-1}(B_n)) = \sum_n T_*\mu(B_n) . $$
Với khẳng định cuối, $(S \circ T)^{-1}(C) = T^{-1}(S^{-1}(C))$ với mỗi $C$.
:::

Sau đây là bốn ví dụ trên $\mathbb{R}$, với độ đo Lebesgue $m$.

1. Phép tịnh tiến. Cho $T(x) = x + c$. Khi đó $T^{-1}(B) = B - c$, và $m(B - c) = m(B)$ theo @prop:omeas-translate-line. Vậy $T_*m = m$: phép tịnh tiến không làm thay đổi độ đo Lebesgue.
2. Phép vị tự. Cho $T(x) = r x$ với $r \ne 0$. Khi đó $T^{-1}(B) = r^{-1} B$, nên $T_*m = |r|^{-1} m$. Ánh xạ $x \mapsto 2x$ trải khối lượng ra trên độ dài gấp đôi, nên mỗi tập nhận một nửa độ đo.
3. Một ánh xạ hằng. Nếu $T(x) = c$ với mọi $x$ và $\mu$ là một độ đo bất kỳ thì $T^{-1}(B)$ là $X$ khi $c \in B$ và là $\varnothing$ khi ngược lại. Vậy $T_*\mu = \mu(X) \, \delta_c$, một bội của [[dirac-measure|độ đo Dirac]] tại $c$.
4. Ánh xạ phân vị. Cho $F$ là một hàm phân phối và $G$ là hàm phân vị của nó trên $(0, 1)$. Theo @prop:omeas-quantile, $G^{-1}(B)$ là một tập Borel và $m(G^{-1}(B)) = \mu_F(B)$. Theo ngôn ngữ của chương này, $G$ là một ánh xạ đo được và $G_*m = \mu_F$. Vậy mỗi xác suất Borel trên $\mathbb{R}$ là một ảnh của độ đo Lebesgue trên $(0, 1)$.

## Hàm phân phối của một hàm

Cho $f$ là một hàm đo được trên $(X, \mathcal{A}, \mu)$. Hàm phân phối của $f$ là
$$ \lambda_f(t) = \mu\{ x : |f(x)| > t \}, \qquad t \ge 0 . $$
Nó là độ đo ảnh của $\mu$ qua $|f|$, lấy giá trị trên các nửa đường thẳng: $\lambda_f(t) = |f|_*\mu((t, \infty])$. Hàm $\lambda_f$ quên đi $f$ lớn ở đâu và chỉ giữ lại phần không gian có $|f|$ vượt trên mỗi mức là bao nhiêu. Chương 7 chứng minh công thức bánh nhiều tầng, công thức tính tích phân của $|f|$ chỉ từ $\lambda_f$.

Làm ví dụ, cho $\mu = m$ trên $[0, 1]$, và cho $f(x) = 2x$ trên $[0, \frac12]$, $f(x) = 1$ trên $[\frac12, \frac34]$ và $f(x) = 4x - 2$ trên $[\frac34, 1]$. Với $0 \le t < 1$, $f(x) > t$ đúng khi $x > \frac{t}{2}$, nên $\lambda_f(t) = 1 - \frac{t}{2}$. Với $1 \le t < 2$, $f(x) > t$ đúng khi $x > \frac{t + 2}{4}$, nên $\lambda_f(t) = \frac{2 - t}{4}$. Và $\lambda_f(t) = 0$ với $t \ge 2$. Tại $t = 1$ giá trị tụt từ $\frac12$ xuống $\frac14$. Độ lớn của bước nhảy là $\frac14 = m\{f = 1\}$, độ dài của mảnh phẳng của $f$. @fig:mfn-distribution cho thấy $f$ và $\lambda_f$.

::: figure fig:mfn-distribution {fig=n6-mfn-distribution width=0.95}
Trái: hàm $f$ trên $[0, 1]$, với một mảnh phẳng ở độ cao $1$ trên $[\frac12, \frac34]$. Phải: hàm phân phối của nó $\lambda_f(t) = m\{f > t\}$. Nó giảm, liên tục bên phải, và nhảy xuống $\frac14$ tại $t = 1$, độ cao của mảnh phẳng.
:::

::: proposition prop:mfn-distribution-function
Hàm $\lambda_f$ giảm và liên tục bên phải trên $[0, \infty)$. Nếu $\lambda_f(t_0) < \infty$ với một $t_0$ nào đó thì $\lambda_f(t) \to \mu\{|f| = \infty\}$ khi $t \to \infty$.
:::

::: proof
Nếu $s < t$ thì $\{|f| > t\} \subseteq \{|f| > s\}$, nên $\lambda_f(t) \le \lambda_f(s)$. Cố định $t$. Khi $n$ tăng, các tập $\{|f| > t + \frac1n\}$ tăng, và hợp của chúng là $\{|f| > t\}$. Theo tính liên tục từ dưới trong @thm:salg-continuity, $\lambda_f(t + \frac1n) \to \lambda_f(t)$. Vì $\lambda_f$ giảm, điều này cho tính liên tục bên phải. Với khẳng định cuối, các tập $\{|f| > n\}$ với $n \ge t_0$ giảm, tập đầu tiên có độ đo hữu hạn, và giao của chúng là $\{|f| = \infty\}$. Tính liên tục từ trên kết thúc chứng minh.
:::

Các bước nhảy của $\lambda_f$ đến từ các mảnh phẳng của $|f|$: $\lambda_f$ nhảy tại $t$ đúng khi $\mu\{|f| = t\} > 0$, và khi đó bước nhảy là $\mu\{|f| = t\}$ (@exr:mfn-distribution-jumps).

::: check chk:mfn-image
1. Cho $T(x) = 2x$ trên $[0, 1]$ với độ đo Lebesgue. Tìm $T_*m([0, 1])$ và $T_*m([1, 2])$.
2. Cho $\mu = \delta_0 + \delta_1$ trên $\mathbb{R}$ và $T(x) = x^2 - x$. Tìm $T_*\mu$.
3. Tìm $\lambda_f$ với $f = \mathbf{1}_{[0, 1]} + 2 \cdot \mathbf{1}_{[1, 4]}$ trên $\mathbb{R}$ với độ đo Lebesgue.
:::
