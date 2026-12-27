---
title: "Nhiều hàm cùng lúc"
source: content/N24-integral-equations/08-riemann-hilbert/08-rhpr-matrix.md
source_hash: "4c15c906"
translator: agent
reviewed_by: ""
---

Cho $\Phi$ là một cột gồm $N$ hàm, và cho $G(t)$ là một ma trận $N \times N$ khả nghịch. Khi đó $\Phi^+ = G\Phi^-$ là một hệ, trong đó mỗi hàm ở phía này là một tổ hợp của mọi hàm ở phía kia. Lời giải của @sec:rhpr-homogeneous đã dùng một lôgarit của $G$ và quy tắc $e^{A + B} = e^A e^B$. Với ma trận, quy tắc này sai nếu $AB \ne BA$. Vì vậy không có công thức nào chỉ gồm một tích phân. Trong mục này, $\Gamma$ là đường tròn đơn vị.

## Phân tích thành nhân tử

Với $N = 1$, nghiệm chính tắc cho $G = X^+ \, t^\kappa \, \frac{1}{t^\kappa X^-}$. Nhân tử thứ nhất mở rộng được vào phía trong mà không có không điểm. Nhân tử cuối mở rộng được ra phía ngoài mà không có không điểm, kể cả ở vô cực. Dạng này có một dạng tương ứng cho ma trận.

::: theorem thm:rhpr-birkhoff (Phân tích Birkhoff) {lean="none: cuốn sách phát biểu định lý mà không chứng minh, và thư viện không có phân tích thành nhân tử nào cho hàm ma trận"}
Cho $0 < \alpha < 1$, và cho $G$ là một ma trận $N \times N$ có các phần tử thuộc $C^\alpha(\Gamma)$ và $\det G(t) \ne 0$ với mọi $t$. Khi đó có các số nguyên $\kappa_1 \ge \kappa_2 \ge \dots \ge \kappa_N$ và các ma trận $X^+$ và $X^-$ sao cho
$$ G(t) = X^+(t) \begin{pmatrix} t^{\kappa_1} & & \\ & \ddots & \\ & & t^{\kappa_N} \end{pmatrix} X^-(t) \qquad (|t| = 1) . $$ {#eq:rhpr-birkhoff}
Các phần tử của $X^+$ có mở rộng là các hàm liên tục Hölder khi $|z| \le 1$ và chỉnh hình khi $|z| < 1$, và $\det X^+(z) \ne 0$ khi $|z| \le 1$. Các phần tử của $X^-$ có mở rộng là các hàm liên tục Hölder khi $|z| \ge 1$, chỉnh hình khi $|z| > 1$ và tại $\infty$, và $\det X^-(z) \ne 0$ khi $|z| \ge 1$ và tại $\infty$.
:::

Ta dùng định lý này mà không chứng minh. Josip Plemelj [@plemelj1908a] và George Birkhoff [@birkhoff1913b] đã tìm ra các phân tích loại này trong các nghiên cứu của họ về phương trình vi phân. Dạng cho ma trận liên tục Hölder có trong [@muskhelishvili1977].

Một dạng @eq:rhpr-birkhoff là một **phân tích Birkhoff** của $G$, và các số nguyên $\kappa_1, \ldots, \kappa_N$ là **các chỉ số riêng** của $G$. Bạn hãy chú ý thứ tự của các nhân tử. Với $\Phi^+ = G\Phi^-$, nhân tử ứng với phía trong phải đứng bên trái. Một số cuốn sách đặt các nhân tử theo thứ tự ngược lại, và ở đó các chỉ số riêng có thể là những số khác.

Các nhân tử không duy nhất. Với $G = I$, mỗi ma trận hằng khả nghịch $X^+$ cùng với $X^- = (X^+)^{-1}$ đều dùng được. Nhưng các chỉ số riêng là duy nhất, vì chúng đếm các nghiệm.

::: proposition prop:rhpr-partial-indices (Các chỉ số riêng đếm các nghiệm) {lean="none: dựa trên thm:rhpr-homogeneous, mà thư viện không có"}
Cho $G$ có dạng @eq:rhpr-birkhoff, và cho $m \in \mathbb{Z}$. Các nghiệm của $\Phi^+ = G\Phi^-$ có $|\Phi(z)| \le M|z|^m$ khi $|z|$ lớn tạo thành một không gian có số chiều
$$ d(m) = \sum_{j=1}^N \max(\kappa_j + m + 1, \, 0) . $$ {#eq:rhpr-count}
Vậy các chỉ số riêng được $G$ xác định, không kể thứ tự của chúng. Nếu ta đòi hỏi $\Phi(\infty) = 0$ ($m = -1$), thì chỉ có nghiệm bằng không khi và chỉ khi mọi $\kappa_j \le 0$.
:::

::: proof
Đặt $u(z) = X^+(z)^{-1} \Phi(z)$ ở phía trong và $u(z) = X^-(z) \Phi(z)$ ở phía ngoài. Đây là một song ánh trên tập các cột gồm những hàm chỉnh hình ở phía trong và ở phía ngoài đường tròn và liên tục đến tận đường tròn từ cả hai phía. Các ma trận $X^-(z)$ và $X^-(z)^{-1}$ bị chặn gần $\infty$. Vậy $u$ và $\Phi$ có cùng cận $M|z|^m$ với các số $M$ khác nhau. Phương trình $\Phi^+ = G\Phi^-$ trở thành
$$ u_j^+ = t^{\kappa_j} \, u_j^- \qquad (j = 1, \ldots, N) . $$ {#eq:rhpr-uncoupled}
Đây là $N$ bài toán riêng lẻ. Theo @thm:rhpr-homogeneous, $u_j = X_j P_j$ với một đa thức $P_j$, trong đó $X_j = 1$ ở phía trong và $X_j = z^{-\kappa_j}$ ở phía ngoài. Cận trên nói rằng $\deg P_j \le \kappa_j + m$. Điều này cho $\max(\kappa_j + m + 1, 0)$ hằng số.

Hiệu $d(m) - d(m - 1)$ là số các $j$ có $\kappa_j \ge -m$. Vậy hàm $d$ xác định có bao nhiêu $\kappa_j$ bằng một số nguyên cho trước.
:::

Tổng của các chỉ số riêng là chỉ số của một hàm: $\kappa_1 + \dots + \kappa_N = \operatorname{wind} \det G$ (@exr:rhpr-determinant). Với $N = 1$, tổng này là chỉ số duy nhất. Với $N \ge 2$, tổng này không xác định từng số, và điều đó làm cho ma trận khó hơn. Theo @prop:rhpr-index, tổng không đổi khi $G$ thay đổi ít. Từng chỉ số riêng thì có thể thay đổi.

## Một ví dụ bằng số

::: example ex:rhpr-partial-indices (Các chỉ số riêng nhảy)
Cho $\varepsilon \in \mathbb{C}$ và
$$ G(t) = \begin{pmatrix} t & 0 \\ \varepsilon & \frac1t \end{pmatrix} . $$ {#eq:rhpr-triangular}
Khi đó $\det G = 1$, nên tổng của các chỉ số riêng bằng 0 với mỗi $\varepsilon$.

*Trường hợp $\varepsilon = 0$.* Ở đây $G$ là một ma trận đường chéo, và @eq:rhpr-birkhoff đúng với $X^+ = X^- = I$. Các chỉ số riêng là 1 và $-1$.

*Trường hợp $\varepsilon \ne 0$.* Bây giờ
$$ G(t) = \underbrace{\begin{pmatrix} t & 1 \\ \varepsilon & 0 \end{pmatrix}}_{X^+(t)} \; \underbrace{\begin{pmatrix} 1 & \frac{1}{\varepsilon t} \\ 0 & -\frac1\varepsilon \end{pmatrix}}_{X^-(t)} . $$ {#eq:rhpr-triangular-factors}
Tích này là $G$: các phần tử của tích là $t \cdot 1$, $\frac{t}{\varepsilon t} - \frac1\varepsilon = 0$, $\varepsilon$ và $\frac1t$. Nhân tử thứ nhất là một đa thức theo $t$ có định thức $-\varepsilon$, và nhân tử thứ hai là một đa thức theo $\frac1t$ có định thức $-\frac1\varepsilon$. Vậy cả hai chỉ số riêng đều bằng 0.

*Các nghiệm.* Với $\varepsilon = 0$, các nghiệm bị chặn ở vô cực là $\big( c_0 + c_1 z, \, 0 \big)$ ở phía trong và $\big( c_1 + \frac{c_0}{z}, \, 0 \big)$ ở phía ngoài. Khi $c_1 = 0$, chúng tiến tới 0 ở vô cực. Với $\varepsilon \ne 0$, các cột hằng $u = (u_1, u_2)$ cho các nghiệm
$$ \Phi(z) = \begin{pmatrix} u_1 z + u_2 \\ \varepsilon u_1 \end{pmatrix} \quad \text{ở phía trong} , \qquad \Phi(z) = \begin{pmatrix} u_1 + \frac{u_2}{z} \\ -\varepsilon u_2 \end{pmatrix} \quad \text{ở phía ngoài} . $$ {#eq:rhpr-triangular-solutions}
Trong cả hai trường hợp có hai hằng số. Nhưng với $\varepsilon \ne 0$, chỉ $u = 0$ cho $\Phi(\infty) = 0$. Một chương trình giải các phương trình tuyến tính đối với các hệ số Fourier (hàm `Count` của `examples/N24/rhp`) tìm được các số chiều $d(m)$ sau:

| $m$ | $-3$ | $-2$ | $-1$ | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- | --- |
| $\varepsilon = 0$ | 0 | 0 | 1 | 2 | 4 | 6 |
| $\varepsilon = 0.1$ và $\varepsilon = 1$ | 0 | 0 | 0 | 2 | 4 | 6 |

Các số này khớp với @eq:rhpr-count khi $\kappa_j = 1, -1$ và khi $\kappa_j = 0, 0$.
:::

Bước nhảy này được vẽ trong @fig:rhpr-partial. Phần bên phải của hình cho thấy cái giá phải trả khi $\varepsilon \ne 0$ nhỏ: một nhân tử lớn.

::: figure fig:rhpr-partial {fig=n24-rhpr-partial width=0.95}
Bên trái: các chỉ số riêng của ma trận @eq:rhpr-triangular theo $\varepsilon$. Chúng là 1 và $-1$ khi $\varepsilon = 0$ và bằng 0 với mọi giá trị khác. Bên phải: môđun lớn nhất của một phần tử của nhân tử $X^-$ trong @eq:rhpr-triangular-factors trên đường tròn. Số này là $\frac{1}{|\varepsilon|}$ khi $|\varepsilon| \le 1$.
:::

Ví dụ này có một hệ quả đối với các phương trình và các chương trình. Xét bài toán $\Phi^+ = G\Phi^- + g$ với $\Phi(\infty) = 0$. Trong các biến của chứng minh trên, bài toán này là $u_j^+ = t^{\kappa_j} u_j^- + (X^+)^{-1}g$ ở thành phần thứ $j$. Theo @thm:rhpr-nonhomogeneous, bài toán có đúng một nghiệm với mỗi $g$ liên tục Hölder khi và chỉ khi mọi $\kappa_j$ bằng 0. Với $\varepsilon = 0$, chỉ số của $\det G$ bằng 0, nhưng bài toán thuần nhất có một nghiệm khác không, và có một điều kiện đối với $g$. Với một hàm, chỉ số 0 là đủ để có đúng một nghiệm. Với nhiều hàm thì không đủ. Hơn nữa, với $\varepsilon \ne 0$ nhỏ, nghiệm tồn tại, nhưng theo @eq:rhpr-triangular-factors, nghiệm có thể có độ lớn cỡ $\frac{1}{|\varepsilon|}$. Một máy tính không biết chính xác $\varepsilon$ thì không thể phân biệt hai trường hợp.

## Đa thức trực giao

Cho $w > 0$ là một hàm trọng liên tục Hölder trên $\mathbb{R}$, giảm nhanh hơn mọi lũy thừa của $\frac{1}{|x|}$, chẳng hạn $e^{-x^2}$, và cho $n \ge 1$. Ta tìm một ma trận $Y(z)$ cỡ $2 \times 2$, chỉnh hình ở ngoài $\mathbb{R}$ và liên tục đến tận $\mathbb{R}$ từ cả hai phía, sao cho
$$ Y^+(x) = Y^-(x) \begin{pmatrix} 1 & w(x) \\ 0 & 1 \end{pmatrix} , \qquad Y(z) \begin{pmatrix} z^{-n} & 0 \\ 0 & z^n \end{pmatrix} \to I \quad (z \to \infty) . $$ {#eq:rhpr-fik}
Ở đây phía $+$ là nửa mặt phẳng trên. Ma trận của bước nhảy đứng bên phải, nên các hàng của $Y$ là các bài toán riêng lẻ. Athanassios Fokas, Alexander Its và Alexander Kitaev đã tìm ra rằng bài toán này có đúng một nghiệm. Phần tử $Y_{11}$ là đa thức $\pi_n(x) = x^n + \dots$ trực giao với mọi đa thức bậc nhỏ hơn đối với hàm trọng $w$ [@fokas1992].

Ta phát biểu điều này mà không chứng minh đầy đủ, nhưng ta có thể thấy tính trực giao đến từ đâu. Hàng thứ nhất nói rằng $Y_{11}$ không có bước nhảy. Đây là một hàm nguyên với $Y_{11} \sim z^n$, nên nó là một đa thức $\pi_n$. Khi đó $Y_{12}^+ - Y_{12}^- = \pi_n w$, nên
$$ Y_{12}(z) = \frac{1}{2\pi i} \int_{-\infty}^\infty \frac{\pi_n(x) \, w(x)}{x - z} \, dx . $$
Ta cần $z^n Y_{12}(z) \to 0$. Như trong @eq:rhpr-moment-series, điều này nói rằng $\int \pi_n(x) \, x^m \, w(x) \, dx = 0$ với $m = 0, \ldots, n - 1$. Ở đây chuỗi không nhất thiết hội tụ, nhưng $n$ số hạng đầu cùng với một số hạng sai số là đủ, vì mọi mômen của $w$ đều tồn tại. Vậy ở đây các điều kiện của @sec:rhpr-nonhomogeneous chính là tính trực giao. Trong bài toán @eq:rhpr-fik, số $n$ chỉ xuất hiện ở vô cực, và vì thế người ta dùng bài toán này để nghiên cứu $\pi_n$ khi $n$ lớn.

::: check chk:rhpr-matrix
1. Tìm các chỉ số riêng của ma trận đường chéo có các phần tử $\frac{2t - 1}{t + 3}$ và $\frac{1}{t^2}$.
2. Bài toán thuần nhất có bao nhiêu nghiệm với $\Phi(\infty) = 0$ nếu các chỉ số riêng là 2, 0 và $-3$? Hàm $g$ phải thỏa mãn bao nhiêu điều kiện?
3. Cho $G$ có các chỉ số riêng $\kappa_1, \ldots, \kappa_N$. Các chỉ số riêng của $t^k G(t)$ là gì?
:::
