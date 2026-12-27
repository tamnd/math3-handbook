---
title: "Những ứng dụng đầu tiên"
source: content/G5-algebraic-topology/02-fundamental-group/06-fgrp-applications.md
source_hash: "58e3ed37"
translator: agent
reviewed_by: ""
---

Nhóm $\pi_1(S^1) \cong \mathbb{Z}$ và các quy tắc cho đồng cấu cảm sinh đã giải quyết được một số câu hỏi cũ. Mục này chứng minh rằng đĩa không có phép co rút nào lên biên của nó, định lý điểm bất động Brouwer trong mặt phẳng, và định lý cơ bản của đại số. Nó chỉ ra rằng các mặt cầu $S^n$ với $n \ge 2$ là đơn liên, điều này phân biệt mặt phẳng với không gian, và nó chứng minh định lý Borsuk-Ulam cho $S^2$.

## Không có phép co rút

::: corollary cor:fgrp-no-retraction (Không có phép co rút của đĩa)
Không có phép co rút nào của $D^2$ lên đường tròn biên $S^1$ của nó.
:::

::: proof
Cho $i \colon S^1 \to D^2$ là phép nhúng và giả sử $r \colon D^2 \to S^1$ là một phép co rút. Khi đó $r_* i_* = \mathrm{id}$ trên $\pi_1(S^1, (1, 0)) \cong \mathbb{Z}$, theo @sec:fgrp-functor. Nhưng $i_*$ đi vào $\pi_1(D^2, (1, 0))$, nhóm này tầm thường theo @ex:fgrp-convex. Vậy $r_* i_*$ tầm thường, trong khi $\mathbb{Z}$ không phải nhóm tầm thường.
:::

::: lean cor:fgrp-no-retraction
:::

Điều này giải quyết ba khẳng định của các tập trước. G1 phát biểu sau định lý Tietze (@thm:ury-tietze) rằng ánh xạ đồng nhất của $S^1$ không mở rộng được thành một ánh xạ từ $D^2$ lên $S^1$. F6 phát biểu rằng phép nhúng $S^1 \to D^2$ là một đơn cấu của $\mathsf{Top}$ không chẻ. Chương 1 phát biểu rằng $S^1$ không phải là một co rút của $D^2$. Theo @prop:htpy-nullhomotopic-extends, ánh xạ đồng nhất của $S^1$ không đồng luân không, điều mà @thm:fgrp-circle cũng đã cho.

## Điểm bất động

::: theorem thm:fgrp-brouwer (Định lý điểm bất động Brouwer trong mặt phẳng) {lean="none: chứng minh cần phép co rút của đĩa lên biên của nó dọc theo các tia, và chứng minh này dài"}
Mỗi ánh xạ $g \colon D^2 \to D^2$ có một điểm bất động, tức một điểm $x$ với $g(x) = x$.
:::

::: proof
Giả sử $g(x) \ne x$ với mọi $x$. Với $x \in D^2$ đặt $u(x) = (x - g(x)) / |x - g(x)|$, và cho $r(x)$ là điểm mà tia từ $g(x)$ qua $x$ rời khỏi đĩa (@fig:fgrp-brouwer). Vậy $r(x) = x + \lambda u(x)$, trong đó $\lambda \ge 0$ là nghiệm của $|x + \lambda u(x)|^2 = 1$, tức là $\lambda^2 + 2 \lambda \, x \cdot u(x) + |x|^2 - 1 = 0$. Vì $|x| \le 1$, phương trình bậc hai này có nghiệm
$$ \lambda(x) = -x \cdot u(x) + \sqrt{(x \cdot u(x))^2 + 1 - |x|^2} \ \ge 0 , $$
nghiệm này phụ thuộc liên tục vào $x$. Vậy $r \colon D^2 \to S^1$ liên tục. Cho $|x| = 1$. Khi đó $x \cdot (x - g(x)) = 1 - x \cdot g(x) \ge 0$, vì $|g(x)| \le 1$, nên $x \cdot u(x) \ge 0$ và $\lambda(x) = 0$. Do đó $r(x) = x$ trên $S^1$, và $r$ là một phép co rút, mâu thuẫn với @cor:fgrp-no-retraction.
:::

::: figure fig:fgrp-brouwer {fig=g5-fgrp-brouwer width=0.6}
Phép co rút dựng từ một ánh xạ $g$ của đĩa không có điểm bất động. Tia từ $g(x)$ qua $x$ gặp đường tròn biên tại $r(x)$. Một điểm $y$ trên đường tròn là ảnh $r(y)$ của chính nó, nên $r$ sẽ co rút đĩa lên đường tròn.
:::

Định lý đúng cho mỗi không gian đồng phôi với $D^2$. Với hình vuông $Q = [-1, 1]^2$, viết $\mu(x) = \max(|x_1|, |x_2|)$ và đặt $\varphi(x) = (|x| / \mu(x)) \, x$ với $x \ne 0$, và $\varphi(0) = 0$. Khi đó $\varphi$ gửi $D^2$ lên $Q$, với nghịch đảo $\psi(y) = (\mu(y) / |y|) \, y$. Cả hai ánh xạ đều liên tục tại $0$, vì $|\varphi(x)| \le \sqrt{2} \, |x|$ và $|\psi(y)| \le |y|$. Với một ánh xạ $g \colon Q \to Q$, ánh xạ $\psi \circ g \circ \varphi$ của $D^2$ có một điểm bất động $x$, và khi đó $\varphi(x)$ là một điểm bất động của $g$. Hãy khuấy một tách cà phê rồi để nó lắng lại: nếu mỗi điểm của bề mặt di chuyển liên tục tới một điểm của bề mặt, thì có một điểm nằm đúng chỗ cũ của nó. Trong chiều $1$, một ánh xạ $g \colon [0, 1] \to [0, 1]$ có một điểm bất động theo định lý giá trị trung gian, áp dụng cho $g(x) - x$, hàm này $\ge 0$ tại $0$ và $\le 0$ tại $1$. Chương 7 chứng minh định lý cho $D^n$ bằng đồng điều.

Một co rút không cần đến phép đồng phôi. Cho $C \subseteq \mathbb{R}^2$ compact, lồi và khác rỗng. Mỗi $x \in \mathbb{R}^2$ có một điểm gần nhất $\nu(x)$ trong $C$, vì $C$ compact. Điểm này duy nhất: nếu $y \ne y'$ trong $C$ đều ở khoảng cách nhỏ nhất $d$ tới $x$, thì trung điểm $m$ của chúng nằm trong $C$ và $|x - m|^2 = d^2 - \frac14 |y - y'|^2 < d^2$. Với mỗi $k \in C$ ta có $(x - \nu(x)) \cdot (k - \nu(x)) \le 0$, vì nếu không thì các điểm $\nu(x) + t (k - \nu(x))$ của $C$ với $t > 0$ nhỏ sẽ gần $x$ hơn. Áp dụng điều này cho $x$ với $k = \nu(y)$ và cho $y$ với $k = \nu(x)$, rồi cộng hai kết quả. Ta được $|\nu(x) - \nu(y)|^2 \le (x - y) \cdot (\nu(x) - \nu(y)) \le |x - y| \, |\nu(x) - \nu(y)|$, nên $|\nu(x) - \nu(y)| \le |x - y|$ và $\nu$ liên tục. Giờ cho $g \colon C \to C$ là một ánh xạ, và cho $D$ là một đĩa đóng chứa $C$. Ánh xạ $g \circ \nu \colon D \to D$ có một điểm bất động $x$ theo định lý, vì $D$ đồng phôi với $D^2$. Điểm $x = g(\nu(x))$ nằm trong $C$, nên $\nu(x) = x$ và $g(x) = x$. Vậy mỗi ánh xạ từ một tập lồi compact trong mặt phẳng vào chính nó có một điểm bất động.

::: example ex:fgrp-positive-matrix (Một vectơ riêng dương)
Cho $M$ là một ma trận $3 \times 3$ có các phần tử dương. Tam giác $\Delta = \{ x \in \mathbb{R}^3 : x_1, x_2, x_3 \ge 0, \ x_1 + x_2 + x_3 = 1 \}$ compact và lồi, và nó nằm trong một mặt phẳng, một bản sao của $\mathbb{R}^2$. Với $x \in \Delta$ vectơ $M x$ có các phần tử dương. Vậy $g(x) = M x / ((M x)_1 + (M x)_2 + (M x)_3)$ là một ánh xạ từ $\Delta$ vào $\Delta$, và nó có một điểm bất động $x$. Khi đó $M x = \kappa x$ với $\kappa = (M x)_1 + (M x)_2 + (M x)_3 > 0$, và $x = M x / \kappa$ có các phần tử dương. Vậy $M$ có một trị riêng dương với một vectơ riêng có mọi phần tử đều dương. Đây là một phần của định lý Perron và Frobenius, mà A2 chứng minh cho các ma trận $n \times n$ bằng đại số tuyến tính (@thm:man-perron-frobenius).
:::

::: example ex:fgrp-vector-field (Một trường vectơ hướng ra ngoài)
Cho $v \colon D^2 \to \mathbb{R}^2$ là một ánh xạ với $x \cdot v(x) > 0$ với mỗi $x \in S^1$, để $v$ hướng ra ngoài trên biên. Khi đó $v(x) = 0$ với một $x \in D^2$ nào đó. Giả sử không phải vậy. Khi đó $u = v / |v|$ gửi $D^2$ vào $S^1$, nên thu hẹp của nó lên $S^1$ mở rộng được tới $D^2$, và nó đồng luân không theo @prop:htpy-nullhomotopic-extends. Với $x \in S^1$ và $t \in I$ ta có $x \cdot ((1 - t) x + t u(x)) = (1 - t) + t \, x \cdot u(x) > 0$, nên $(1 - t) x + t u(x) \ne 0$. Do đó
$$ H(x, t) = \frac{(1 - t) x + t u(x)}{|(1 - t) x + t u(x)|} $$
là một đồng luân trên $S^1$ từ ánh xạ đồng nhất tới $u$. Vậy ánh xạ đồng nhất của $S^1$ đồng luân không, điều mà @thm:fgrp-circle loại trừ. Điều tương tự đúng khi $v$ hướng vào trong, áp dụng cho $-v$. Chương 8 chứng minh bằng bậc của các ánh xạ giữa các mặt cầu rằng một mặt cầu chiều chẵn không có trường vectơ tiếp xúc nào khác không.
:::

## Định lý cơ bản của đại số

::: corollary cor:fgrp-algebra (Định lý cơ bản của đại số)
Mỗi đa thức $g(z) = z^n + c_{n-1} z^{n-1} + \dots + c_1 z + c_0$ với hệ số phức và $n \ge 1$ có một nghiệm trong $\mathbb{C}$.
:::

::: proof
Giả sử $g$ không có nghiệm. Với $\rho \ge 0$ đặt $\gamma_\rho(s) = g(\rho e^{2\pi i s})$, một vòng trong $\mathbb{C} \setminus \{ 0 \}$. Cho $R > 1$ và $R > |c_0| + \dots + |c_{n-1}|$. Ánh xạ $(s, t) \mapsto \gamma_{tR}(s) / |\gamma_{tR}(s)|$ thỏa điều kiện của @lem:fgrp-degree-homotopy, nên $\deg \gamma_R = \deg \gamma_0 = 0$, vì $\gamma_0$ là hằng. Giờ đặt $g_t(z) = z^n + t (c_{n-1} z^{n-1} + \dots + c_0)$ với $t \in I$. Với $|z| = R$,
$$ |c_{n-1} z^{n-1} + \dots + c_0| \le (|c_{n-1}| + \dots + |c_0|) R^{n-1} < R^n = |z^n| , $$
nên $g_t$ không có nghiệm trên đường tròn $|z| = R$. Lại theo @lem:fgrp-degree-homotopy, vòng $\gamma_R = g_1(R e^{2\pi i s})$ có cùng bậc với $g_0(R e^{2\pi i s}) = R^n e^{2\pi i n s}$, tức là $\deg \omega_n = n$. Vậy $n = 0$, mâu thuẫn.
:::

::: lean cor:fgrp-algebra
:::

Chứng minh này đếm số lần ảnh của một đường tròn bán kính lớn quấn quanh $0$. S23 giải thích định lý theo cùng cách đó, nhưng không chứng minh hết các bước (@thm:fta-fundamental). N5 chứng minh nó bằng định lý Liouville.

## Mặt cầu và số chiều của không gian

::: proposition prop:fgrp-sphere (Các mặt cầu là đơn liên) {lean="none: thư viện này chưa phát biểu kết quả này"}
Với $n \ge 2$ mặt cầu $S^n$ là đơn liên.
:::

Chứng minh là @exr:fgrp-sphere. Một vòng tránh một điểm $N$ của $S^n$ nằm trong $S^n \setminus \{ N \}$, không gian này đồng phôi với $\mathbb{R}^n$ nhờ phép chiếu nổi trong chứng minh của @prop:tcpt-sphere. Vậy nó đồng luân đường với một vòng hằng theo @ex:fgrp-convex. Nhưng có những vòng đi qua mọi điểm của $S^2$, các đường cong lấp đầy không gian, mà ta không dựng ở đây. Vậy trước hết phải đẩy vòng ra khỏi một điểm. Chia $I$ theo @thm:cpt-lebesgue-number thành các mảnh mà mỗi mảnh được gửi vào một bán cầu mở. Trong một bán cầu, thay mỗi mảnh bằng cung của một đường tròn lớn có cùng hai đầu. Phép chiếu xuyên tâm của bán cầu lên một mặt phẳng tiếp xúc gửi các cung này thành các đoạn thẳng, nên mỗi lần thay là một đồng luân đường. Vòng mới nằm trên hữu hạn đường tròn lớn. Với $n \ge 2$ chúng không phủ kín $S^n$, nên vòng mới tránh một điểm (@fig:fgrp-sphere-loop). Với mệnh đề này, mặt cầu $S^2$, xuyến và đường tròn có các nhóm $1$, $\mathbb{Z}^2$ và $\mathbb{Z}$, nên không có hai không gian nào trong số đó tương đương đồng luân với nhau, theo @thm:fgrp-homotopy-invariance.

::: figure fig:fgrp-sphere-loop {fig=g5-fgrp-sphere-loop width=0.85}
Một vòng trên $S^2$ được đẩy ra khỏi một điểm. (a) Một vòng tại $x_0$ đi qua điểm $N$. (b) Vòng sau khi mỗi mảnh ngắn được thay bằng một cung của một đường tròn lớn. Vòng mới tránh $N$, và nó co lại về $x_0$ trong $S^2 \setminus \{ N \}$, không gian này đồng phôi với mặt phẳng.
:::

::: corollary cor:fgrp-plane-not-space (Mặt phẳng không phải là không gian) {lean="none: chứng minh cần tính đơn liên của các mặt cầu, mà thư viện này chưa phát biểu"}
Với $n \ge 3$ mặt phẳng $\mathbb{R}^2$ không đồng phôi với $\mathbb{R}^n$.
:::

::: proof
Cho $h \colon \mathbb{R}^2 \to \mathbb{R}^n$ là một phép đồng phôi, và đặt $y = h(0)$. Khi đó $h$ thu hẹp thành một phép đồng phôi từ $\mathbb{R}^2 \setminus \{ 0 \}$ lên $\mathbb{R}^n \setminus \{ y \}$. Theo @prop:htpy-punctured-space và @thm:fgrp-homotopy-invariance, không gian thứ nhất có nhóm $\pi_1(S^1) \cong \mathbb{Z}$ và không gian thứ hai có nhóm $\pi_1(S^{n-1})$, nhóm này tầm thường theo @prop:fgrp-sphere, vì $n - 1 \ge 2$. Các không gian đồng phôi có các nhóm đẳng cấu, theo @sec:fgrp-functor, nên điều này không thể xảy ra.
:::

Điều này giữ lời hứa của G1 sau @prop:tcon-r-r2 và của N3 sau @ex:mcon-line-plane: các điểm cắt phân biệt $\mathbb{R}$ với $\mathbb{R}^2$, và nhóm cơ bản của không gian bị thủng phân biệt $\mathbb{R}^2$ với $\mathbb{R}^n$. Bỏ một điểm khỏi $\mathbb{R}^m$ và $\mathbb{R}^n$ với $3 \le m < n$ để lại các không gian đơn liên trong cả hai trường hợp. Chương 7 phân biệt chúng bằng đồng điều.

## Borsuk-Ulam cho mặt cầu

Một ánh xạ $h \colon S^1 \to S^1$ là lẻ khi $h(-z) = -h(z)$ với mọi $z$.

::: lemma lem:fgrp-odd-degree (Các ánh xạ lẻ của đường tròn) {lean="none: phát biểu dùng bậc của một ánh xạ của đường tròn, mà thư viện này chưa định nghĩa"}
Một ánh xạ lẻ $h \colon S^1 \to S^1$ có bậc lẻ.
:::

::: proof
Cho $\tilde{f}$ là một phép nâng của $h \circ \omega_1$. Với $s \in [0, \frac12]$ ta có $\omega_1(s + \frac12) = -\omega_1(s)$, nên $p(\tilde{f}(s + \frac12)) = h(-\omega_1(s)) = -h(\omega_1(s)) = p(\tilde{f}(s) + \frac12)$. Do đó $\tilde{f}(s + \frac12) - \tilde{f}(s) - \frac12$ là một số nguyên với mỗi $s \in [0, \frac12]$. Nó phụ thuộc liên tục vào $s$, nên nó là một hằng số $k$, theo lập luận trong chứng minh của @lem:fgrp-unique-lift. Khi đó
$$ \deg h = \bigl( \tilde{f}(1) - \tilde{f}(\tfrac12) \bigr) + \bigl( \tilde{f}(\tfrac12) - \tilde{f}(0) \bigr) = (k + \tfrac12) + (k + \tfrac12) = 2k + 1 . $$
:::

::: theorem thm:fgrp-borsuk-ulam-two (Định lý Borsuk-Ulam cho mặt cầu) {lean="none: chứng minh cần sự kiện một ánh xạ lẻ của đường tròn có bậc lẻ, mà thư viện này chưa phát biểu"}
Với mỗi ánh xạ $f \colon S^2 \to \mathbb{R}^2$ có một điểm $x$ với $f(x) = f(-x)$.
:::

::: proof
Giả sử $f(x) \ne f(-x)$ với mọi $x$. Khi đó $g(x) = (f(x) - f(-x)) / |f(x) - f(-x)|$ là một ánh xạ $S^2 \to S^1$ với $g(-x) = -g(x)$. Thu hẹp $h$ của nó lên đường xích đạo $\{ (x_1, x_2, 0) \}$, một bản sao của $S^1$, là lẻ, nên $\deg h$ lẻ theo @lem:fgrp-odd-degree. Nhưng $h$ mở rộng được tới bán cầu trên, mà phép chiếu $(x_1, x_2, x_3) \mapsto (x_1, x_2)$ gửi đồng phôi lên $D^2$. Vậy $h$ đồng luân không theo @prop:htpy-nullhomotopic-extends, và bậc của nó bằng $0$ theo @lem:fgrp-degree-homotopy. Số không là số chẵn, mâu thuẫn.
:::

Cho nhiệt độ và áp suất không khí trên bề mặt Trái Đất phụ thuộc liên tục vào điểm. Khi đó ánh xạ $x \mapsto (\text{temperature}, \text{pressure})$ đi từ $S^2$ vào $\mathbb{R}^2$, nên tại mỗi thời điểm có hai điểm xuyên tâm đối có cùng nhiệt độ và cùng áp suất. Trong chiều $1$ điều tương tự đúng nhờ định lý giá trị trung gian. Với một ánh xạ $f \colon S^1 \to \mathbb{R}$, hàm $d(z) = f(z) - f(-z)$ có $d(-z) = -d(z)$. Vậy nó đổi dấu hoặc bằng $0$ trên một nửa đường tròn, và nó có một không điểm ở đó. Vậy trên đường xích đạo có hai điểm xuyên tâm đối có cùng nhiệt độ. Định lý cũng chỉ ra rằng không có tập con nào của mặt phẳng đồng phôi với $S^2$: một ánh xạ đơn ánh $S^2 \to \mathbb{R}^2$ sẽ có $f(x) \ne f(-x)$ với mọi $x$.

::: check chk:fgrp-applications
1. Mỗi ánh xạ từ hình vành khăn $1 \le |x| \le 2$ vào chính nó có điểm bất động không?
2. Trong chứng minh của @cor:fgrp-algebra cho $g(z) = z^2 + 1$, giá trị nào của $R$ dùng được?
3. Bước nào trong chứng minh của @cor:fgrp-plane-not-space thất bại với $\mathbb{R}^3$ và $\mathbb{R}^4$?
:::
