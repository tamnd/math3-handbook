---
title: "Liên hợp lồi"
source: content/C4-optimization/02-convex-functions/06-cvxf-conjugate.md
source_hash: "17b1709c"
translator: agent
reviewed_by: ""
---

Một hàm lồi là cận trên đúng của các hàm afin nằm dưới nó. Hàm liên hợp ghi lại các hàm afin này: với mỗi độ dốc $y$, nó cho đường thẳng cao nhất có độ dốc $y$ nằm dưới đồ thị. Đối ngẫu Lagrange ở Chương 4 và các phương pháp gần kề ở Chương 10 được xây dựng trên nó.

## Định nghĩa và các ví dụ đầu tiên

::: definition def:cvxf-conjugate (Liên hợp lồi)
Cho $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ chính thường. **Liên hợp lồi** của nó là
$$ f^*(y) = \sup_{x \in \operatorname{dom} f} \big( \langle y, x \rangle - f(x) \big) , \qquad y \in \mathbb{R}^n . $$ {#eq:cvxf-conjugate}
:::

::: lean def:cvxf-conjugate
:::

Hàm afin $x \mapsto \langle y, x \rangle - c$ nằm dưới $f$ khi và chỉ khi $c \ge \langle y, x \rangle - f(x)$ với mọi $x$, tức là khi $c \ge f^*(y)$. Vậy $-f^*(y)$ là tung độ gốc lớn nhất của một đường thẳng có độ dốc $y$ nằm dưới đồ thị của $f$, như trong @fig:cvxf-conjugate (a). Với mỗi $x$, hàm $y \mapsto \langle y, x \rangle - f(x)$ là afin, nên $f^*$ là một cận trên đúng của các hàm afin và lồi theo @prop:cvxf-supremum, ngay cả khi $f$ không lồi. Trên đồ thị của nó là giao của các nửa không gian đóng, nên nó đóng.

::: figure fig:cvxf-conjugate {fig=c4-cvxf-conjugate width=0.95}
(a) Hàm $e^x$ và đường thẳng có độ dốc $2$ tiếp xúc với nó tại $x = \log 2$. Đường thẳng cắt trục đứng tại $2 - 2 \log 2 \approx 0.614$, nên $f^*(2) = 2 \log 2 - 2 \approx -0.614$. (b) Hàm giếng đôi $(x^2 - 1)^2$ và song liên hợp của nó, hàm lồi lớn nhất nằm dưới nó: bằng $0$ trên $[-1, 1]$ và bằng hàm giếng đôi ở bên ngoài.
:::

Với một hàm lồi khả vi $f$ trên $\mathbb{R}^n$, hàm liên hợp là một phép tính của giải tích: cận trên đúng trong @eq:cvxf-conjugate đạt được tại nơi $\nabla f(x) = y$, nếu có một $x$ như vậy, theo @prop:cvxf-minimizers.

1. $f(x) = \frac12 \lVert x \rVert^2$. Cận trên đúng nằm tại $x = y$, và $f^*(y) = \frac12 \lVert y \rVert^2$. Đây là hàm duy nhất bằng liên hợp của chính nó (@exr:cvxf-self-conjugate).
2. $f(x) = \frac12 x^{\mathsf T} A x$ với $A$ đối xứng xác định dương. Cận trên đúng nằm tại $x = A^{-1} y$, và $f^*(y) = \frac12 y^{\mathsf T} A^{-1} y$.
3. $f(x) = e^x$ trên $\mathbb{R}$. Với $y > 0$, cận trên đúng nằm tại $x = \log y$, và $f^*(y) = y \log y - y$. Với $y = 0$ nó là $\sup_x (-e^x) = 0$, và với $y < 0$ nó là $+\infty$, vì $yx - e^x \to \infty$ khi $x \to -\infty$.
4. Hàm chỉ $\iota_C$ của một tập khác rỗng $C$ có $\iota_C^*(y) = \sup_{x \in C} \langle y, x \rangle$, hàm tựa của $C$ từ @sec:cvxf-operations.
5. Một chuẩn $\lVert \cdot \rVert$ có liên hợp là $\iota_B$, hàm chỉ của quả cầu đơn vị $B = \{ y : \lVert y \rVert_* \le 1 \}$ của chuẩn đối ngẫu $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle y, x \rangle$. Với chuẩn Euclid, chuẩn đối ngẫu là chính chuẩn đó; đối ngẫu của chuẩn 1 là chuẩn max (@exr:cvxf-norm-conjugate).
6. Hàm $\operatorname{lse}$ của @def:cvxf-log-sum-exp có liên hợp là $\sum_i y_i \log y_i$ trên đơn hình $\Delta_n$, với $0 \log 0 = 0$, và $+\infty$ ngoài đơn hình. Đây là số đối của entropy của vectơ xác suất $y$.

Định nghĩa cho ngay **bất đẳng thức Fenchel-Young**: với mọi $x$ và $y$,
$$ f(x) + f^*(y) \ge \langle x, y \rangle . $$ {#eq:cvxf-fenchel-young}
Với $f(x) = \frac12 x^2$, nó là $\frac12 x^2 + \frac12 y^2 \ge xy$. Với $f(x) = \lvert x \rvert^p / p$ và $p > 1$, liên hợp là $\lvert y \rvert^q / q$ với $\frac1p + \frac1q = 1$, và @eq:cvxf-fenchel-young là bất đẳng thức Young, $xy \le \frac{x^p}{p} + \frac{y^q}{q}$ với $x, y \ge 0$, một bước trong chứng minh bất đẳng thức Hölder.

::: proposition prop:cvxf-fenchel-young-equality (Dấu bằng trong Fenchel-Young)
Cho $f$ lồi và chính thường, và cho $x \in \operatorname{dom} f$. Khi đó $f(x) + f^*(y) = \langle x, y \rangle$ khi và chỉ khi $y \in \partial f(x)$.
:::

::: proof
Đẳng thức nói rằng $\langle y, x \rangle - f(x) \ge \langle y, z \rangle - f(z)$ với mọi $z$, tức là $f(z) \ge f(x) + \langle y, z - x \rangle$ với mọi $z$. Đây là @eq:cvxf-subgradient.
:::

::: lean prop:cvxf-fenchel-young-equality
:::

## Song liên hợp

Liên hợp của $f^*$ là *song liên hợp* $f^{**}$. Theo @eq:cvxf-fenchel-young, $\langle x, y \rangle - f^*(y) \le f(x)$ với mọi $y$, nên $f^{**} \le f$. Khi có một hàm afin nào đó nằm dưới $f$, hàm $f^{**}$ là cận trên đúng của mọi hàm afin như vậy. Với hàm giếng đôi của @fig:cvxf-conjugate (b), nó là bao lồi của hàm, tức hàm lồi lớn nhất nằm dưới $f$. Trên $[-1, 1]$ hàm giếng đôi nằm phía trên $0$, và đường nằm ngang $0$ là hàm afin tốt nhất nằm dưới $f$ ở đó. Một hàm là *đóng* khi trên đồ thị của nó là một tập đóng. Định lý Fenchel và Moreau nói rằng tính lồi và tính đóng chính là những gì $f^{**} = f$ cần.

::: theorem thm:cvxf-biconjugate (Fenchel-Moreau) {lean="none: Mathlib chỉ viết một hàm lồi đóng thành cận trên đúng của các ánh xạ afin khi miền của nó là đóng, nên dạng tổng quát cần thêm công sức"}
Cho $f$ chính thường, lồi và đóng. Khi đó $f^{**} = f$.
:::

::: proof
Ta biết $f^{**} \le f$. Giả sử $f^{**}(x_0) < f(x_0)$ với một $x_0$ nào đó, và chọn một số $r$ với $f^{**}(x_0) < r < f(x_0)$. Điểm $(x_0, r)$ không thuộc tập lồi đóng $\operatorname{epi} f$. Theo @thm:cvxs-separation trong $\mathbb{R}^{n+1}$, tồn tại $(a, \alpha)$ và một số $\beta$ với
$$ \langle a, x \rangle + \alpha s \le \beta < \langle a, x_0 \rangle + \alpha r \qquad \text{với mọi } (x, s) \in \operatorname{epi} f . $$
Vế trái vẫn không vượt quá $\beta$ khi $s$ tăng, nên $\alpha \le 0$.

Nếu $\alpha < 0$, chia cho $-\alpha$ và đặt $y = -a / \alpha$. Khi đó $\langle y, x \rangle - s \le \beta / (-\alpha) < \langle y, x_0 \rangle - r$ với mọi $(x, s) \in \operatorname{epi} f$. Với $s = f(x)$, điều này cho $f^*(y) < \langle y, x_0 \rangle - r$, nên $f^{**}(x_0) \ge \langle y, x_0 \rangle - f^*(y) > r$. Điều này mâu thuẫn với cách chọn $r$.

Nếu $\alpha = 0$ thì $\langle a, x \rangle \le \beta < \langle a, x_0 \rangle$ với mọi $x \in \operatorname{dom} f$, nên $x_0 \notin \operatorname{dom} f$. Vì $f^*$ chính thường, chọn $y_0$ với $f^*(y_0) < \infty$. Với $t > 0$, độ dốc $y_0 + t a$ cho
$$ f^*(y_0 + ta) = \sup_{x} \big( \langle y_0, x \rangle - f(x) + t \langle a, x \rangle \big) \le f^*(y_0) + t \sup_{x \in \operatorname{dom} f} \langle a, x \rangle . $$
Vậy $f^{**}(x_0) \ge \langle y_0 + ta, x_0 \rangle - f^*(y_0) - t \sup_{x \in \operatorname{dom} f} \langle a, x \rangle$. Hệ số của $t$ ít nhất là $\langle a, x_0 \rangle - \beta > 0$, nên $f^{**}(x_0) = +\infty$. Lại có $f^{**}(x_0) \ge r$, một mâu thuẫn.

Ta đã dùng việc $f^*$ chính thường. Vì $f$ chính thường nên $f^* > -\infty$. Để tìm $y_0$ với $f^*(y_0) < \infty$, hãy tách $(x_1, r)$ khỏi $\operatorname{epi} f$ với một điểm $x_1 \in \operatorname{dom} f$ và $r < f(x_1)$. Ở đây $\alpha = 0$ không thể xảy ra, vì $x_1 \in \operatorname{dom} f$, và trường hợp thứ nhất cho $y$ với $f^*(y) < \infty$.
:::

Theo @prop:cvxf-fenchel-young-equality và định lý, với $f$ chính thường, lồi và đóng,
$$ y \in \partial f(x) \iff x \in \partial f^*(y) . $$ {#eq:cvxf-inverse-subgradient}
Dưới vi phân của $f^*$ là ngược của dưới vi phân của $f$. Với $f = \frac12 x^{\mathsf T} A x$ và $A$ xác định dương, $\nabla f(x) = Ax$ và $\nabla f^*(y) = A^{-1} y$. Sự hoán đổi này cũng đổi chỗ hai hằng số của @sec:cvxf-strong-smooth. Một hàm lồi chính thường đóng $f$ là $\mu$-lồi mạnh, theo nghĩa $f - \frac{\mu}{2} \lVert x \rVert^2$ lồi, khi và chỉ khi $f^*$ khả vi và $\frac{1}{\mu}$-trơn [@rockafellar1998, Proposition 12.60]. Chương 4 dùng sự hoán đổi này để làm cho bài toán đối ngẫu của một bài toán lồi mạnh trở nên trơn.

## Phép biến đổi Legendre rời rạc

Trên máy tính, $f$ được biết tại các điểm $x_1 < \dots < x_n$, và cần tính liên hợp tại các độ dốc $s_1 < \dots < s_m$. Tính trực tiếp $\max_i (s_j x_i - f(x_i))$ với mỗi $j$ tốn $nm$ phép toán. Phương pháp của Lucet [@lucet1997] tốn $O(n + m)$. Cực đại theo $i$ đạt được tại một đỉnh của bao lồi dưới của các điểm $(x_i, f(x_i))$, tìm được trong một lượt bằng phương pháp của A. Andrew (@sec:cvxs-hulls). Khi độ dốc $s_j$ tăng, đỉnh tại đó đường thẳng có độ dốc $s_j$ chạm vào bao di chuyển sang phải. Vậy một con trỏ đi dọc theo bao trong khi $j$ chạy qua các độ dốc.

```go file=examples/C4/convfn/convfn.go region=legendre
// move right while the next edge of the hull is not steeper than s_j
for k+1 < len(h) && f[h[k+1]]-f[h[k]] <= sj*(x[h[k+1]]-x[h[k]]) {
    k++
}
g[j] = sj*x[h[k]] - f[h[k]] // the line of slope s_j through the vertex h_k lies below all the points
```

Hàm `Conjugate` của gói `convfn` chạy phương pháp này. Các phép kiểm thử của nó kiểm tra rằng liên hợp của các mẫu của $\frac12 x^2$ trên $[-5, 5]$ là $\frac12 s^2$ với sai số không quá $10^{-12}$, và rằng song liên hợp của hàm giếng đôi của @fig:cvxf-conjugate (b) là bao lồi của nó với sai số không quá $10^{-13}$.

::: check chk:cvxf-conjugate
Hãy tính liên hợp của $f(x) = \lvert x \rvert$ trên $\mathbb{R}$ và của $f(x) = -\log x$ với $x > 0$. Kiểm tra bất đẳng thức Fenchel-Young cho hàm thứ hai tại $x = 2$, $y = -1$.
:::
