---
title: "Khai triển theo hàm riêng"
source: content/N4-ordinary-differential-equations/08-sturm-liouville/06-strm-expansion.md
source_hash: "da108ce1"
translator: agent
reviewed_by: ""
---

Một ma trận đối xứng cỡ $n$ có một cơ sở trực chuẩn gồm các vectơ riêng, và mỗi vectơ là tổng các thành phần của nó dọc theo chúng. Với một bài toán Sturm-Liouville chính quy, các hàm riêng đã chuẩn hóa $\varphi_1, \varphi_2, \dots$ tạo thành một hệ trực chuẩn vô hạn đối với $\langle \cdot , \cdot \rangle_w$. Mục này chứng minh rằng chúng là đầy đủ: mọi hàm liên tục là tổng các thành phần $\langle f, \varphi_k \rangle_w \varphi_k$ của nó, theo nghĩa trung bình, và theo nghĩa đều khi $f$ đủ trơn. Công cụ là hàm Green của Chương 7, thứ biến toán tử vi phân thành một toán tử tích phân compact. Mọi hàm trong mục này đều là hàm thực.

## Toán tử Green

Ta có thể giả sử rằng $0$ không phải là một trị riêng, và thậm chí $\lambda_1 > 0$. Thật vậy, thay $q$ bằng $q + c w$ với một hằng số $c$ biến phương trình thành $L y + c w y = (\lambda + c) w y$. Phép thay này giữ nguyên các hàm riêng và dịch mỗi trị riêng đi $c$, và với $c > -\lambda_1$ mọi trị riêng sau khi dịch đều dương. Khi đó bài toán $L y = g$ với các điều kiện @eq:strm-conditions có đúng một nghiệm với mỗi $g$ liên tục, theo @thm:bvp-alternative. Theo @prop:bvp-green-symmetric, áp dụng cho toán tử $-L = (p y')' - q y$ ở dạng @eq:bvp-self-adjoint, nghiệm đó là
$$ y(t) = \int_a^b G(t, s) \, g(s) \, ds $$
với một nhân liên tục $G(t, s) = G(s, t)$ trên hình vuông $[a, b]^2$.

::: proposition prop:strm-green-compact (Toán tử Green)
Cho $\lambda_1 > 0$, và với một hàm liên tục $f$ trên $[a, b]$ đặt
$$ K f(t) = \int_a^b G(t, s) \, f(s) \, w(s) \, ds . $$ {#eq:strm-green-operator}
Khi đó:

1. $y = K f$ là nghiệm của $L y = w f$ với các điều kiện @eq:strm-conditions. Vậy $K \varphi = \mu \varphi$ với $\mu \ne 0$ và $\varphi \ne 0$ xảy ra đúng khi $\varphi$ là một hàm riêng với trị riêng $1/\mu$, và $K f = 0$ chỉ khi $f = 0$.
2. $K$ đối xứng: $\langle K f, g \rangle_w = \langle f, K g \rangle_w$.
3. Có một hằng số $M$ với $\max |K f| \le M \| f \|_w$, và mọi dãy $f_n$ với $\| f_n \|_w \le 1$ có một dãy con mà với nó $K f_n$ hội tụ đều trên $[a, b]$.
:::

::: proof
Phần thứ nhất là công thức nghiệm với $g = w f$. Nếu $K f = 0$ thì $w f = L(K f) = 0$, và $f = 0$ vì $w > 0$. Phần thứ hai suy ra từ định lý Fubini và $G(t, s) = G(s, t)$: cả hai vế đều bằng $\int\!\!\int G(t, s) f(s) g(t) w(s) w(t) \, ds \, dt$.

Với phần thứ ba, áp dụng @thm:cip-cauchy-schwarz cho tích trong có trọng của $G(t, \cdot)$ và $f$:
$$ \begin{gathered} |K f(t)| \le \Big( \int_a^b G(t, s)^2 \, w(s) \, ds \Big)^{1/2} \| f \|_w , \\[6pt] |K f(t) - K f(t')| \le \Big( \int_a^b \big( G(t, s) - G(t', s) \big)^2 w(s) \, ds \Big)^{1/2} \| f \|_w . \end{gathered} $$
Chặn thứ nhất cho $M$. Vì $G$ liên tục đều trên hình vuông, tích phân thứ hai nhỏ khi $|t - t'|$ nhỏ, đều theo $s$. Vậy các hàm $K f_n$ bị chặn và đồng liên tục, và @thm:asc-arzela-ascoli cho dãy con cần tìm.
:::

Phần thứ ba là một dạng mạnh hơn của @thm:asc-integral-operator. Ở đó toán tử tác động trên $C[a, b]$ với chuẩn sup. Ở đây chuẩn yếu hơn $\| \cdot \|_w$ là đủ ở phía $f$. Điều này quan trọng, vì với một $f$ liên tục tổng quát, khai triển theo hàm riêng hội tụ theo $\| \cdot \|_w$, chứ không theo chuẩn sup.

## Tính đầy đủ

Trường hợp đối xứng hữu hạn chiều tìm các vectơ riêng như các điểm cực đại của $\langle K f, f \rangle$ trên mặt cầu đơn vị. Điều tương tự đúng với $K$, với tính compact của toán tử thay cho mặt cầu compact.

::: theorem thm:strm-expansion (Khai triển theo hàm riêng)
Cho $\varphi_1, \varphi_2, \dots$ là các hàm riêng của một bài toán Sturm-Liouville chính quy, chuẩn hóa bởi $\| \varphi_k \|_w = 1$, và với một hàm liên tục $f$ trên $[a, b]$ đặt $c_k = \langle f, \varphi_k \rangle_w$.

1. Nếu $c_k = 0$ với mọi $k$ thì $f = 0$.
2. Các tổng riêng $S_N f = \sum_{k \le N} c_k \varphi_k$ hội tụ tới $f$ theo chuẩn $\| \cdot \|_w$, và $\sum_k c_k^2 = \| f \|_w^2$.
3. Nếu $f$ thuộc lớp $C^2$ và thỏa các điều kiện @eq:strm-conditions thì $\sum_k c_k \varphi_k$ hội tụ tuyệt đối và đều tới $f$ trên $[a, b]$.
:::

::: proof
Dịch $q$ sao cho $\lambda_1 > 0$. Điều này không thay đổi các $\varphi_k$, và $K \varphi_k = \varphi_k / \lambda_k$ theo @prop:strm-green-compact.

Phần 1. Gọi $V$ là tập các hàm liên tục $f$ với $\langle f, \varphi_k \rangle_w = 0$ với mọi $k$. Với $f \in V$, $\langle K f, \varphi_k \rangle_w = \langle f, K \varphi_k \rangle_w = \langle f, \varphi_k \rangle_w / \lambda_k = 0$, nên $K$ ánh xạ $V$ vào $V$. Đặt
$$ m = \sup \big\{ |\langle K f, f \rangle_w| : f \in V , \ \| f \|_w = 1 \big\} , $$
một số hữu hạn theo chặn $M$. Với $f, g \in V$ có chuẩn $1$, tính đối xứng của $K$ cho $4 \langle K f, g \rangle_w = \langle K(f + g), f + g \rangle_w - \langle K(f - g), f - g \rangle_w \le m \big( \| f + g \|_w^2 + \| f - g \|_w^2 \big) = 4 m$. Với $g = K f / \| K f \|_w$, điều này cho thấy $\| K f \|_w \le m \| f \|_w$ trên $V$. Nếu $m = 0$ thì $K f = 0$ và do đó $f = 0$ với mỗi $f \in V$, và phần 1 đúng.

Giả sử $m > 0$, và chọn $f_n \in V$ với $\| f_n \|_w = 1$ và $\langle K f_n, f_n \rangle_w \to \mu$, trong đó $|\mu| = m$. Theo @prop:strm-green-compact, ta có thể giả sử rằng $K f_n \to g$ đều. Khi đó
$$ \| K f_n - \mu f_n \|_w^2 = \| K f_n \|_w^2 - 2 \mu \langle K f_n, f_n \rangle_w + \mu^2 \le 2 m^2 - 2 \mu \langle K f_n, f_n \rangle_w \to 0 . $$
Vậy $\mu f_n \to g$ theo $\| \cdot \|_w$, và $\| g \|_w = |\mu| = m > 0$. Chặn $M$ cho $K(\mu f_n) \to K g$ đều, trong khi $K(\mu f_n) = \mu K f_n \to \mu g$. Do đó $K g = \mu g$ với $g \ne 0$, và $g$ là một hàm riêng với trị riêng $1/\mu$. Ngoài ra $\langle g, \varphi_k \rangle_w = \lim \mu \langle f_n, \varphi_k \rangle_w = 0$ với mọi $k$. Nhưng theo @thm:strm-oscillation và @prop:strm-simple, $g$ là một bội của một $\varphi_j$ nào đó, và $\langle g, \varphi_j \rangle_w = 0$ buộc $g = 0$. Mâu thuẫn này cho thấy $m = 0$.

Phần 3. Đặt $h = L f / w$, một hàm liên tục. Theo phần 1 của @prop:strm-green-compact, $f = K h$, và $c_k = \langle K h, \varphi_k \rangle_w = \langle h, \varphi_k \rangle_w / \lambda_k = d_k / \lambda_k$. Theo @prop:cip-bessel, $\sum_k d_k^2 \le \| h \|_w^2$. Với $t$ cố định, các hệ số của $G(t, \cdot)$ là $\langle G(t, \cdot), \varphi_k \rangle_w = K \varphi_k(t) = \varphi_k(t) / \lambda_k$, và bất đẳng thức Bessel một lần nữa cho
$$ \sum_k \frac{\varphi_k(t)^2}{\lambda_k^2} \le \int_a^b G(t, s)^2 \, w(s) \, ds \le M^2 . $$
Theo bất đẳng thức Cauchy-Schwarz cho tổng, $\sum_{k \ge N} |c_k \varphi_k(t)| \le \big( \sum_{k \ge N} d_k^2 \big)^{1/2} M$, và vế phải dần tới $0$ đều theo $t$. Vậy chuỗi hội tụ tuyệt đối và đều tới một hàm liên tục $u$. Lấy tích phân từng số hạng cho $\langle u, \varphi_k \rangle_w = c_k$, nên $u - f$ thuộc $V$, và $u = f$ theo phần 1.

Phần 2. Tổng $S_N f$ là hình chiếu trực giao của $f$ lên không gian sinh bởi $\varphi_1, \dots, \varphi_N$, nên nó là điểm của không gian đó gần $f$ nhất (@thm:best-approximation), và $\| f - S_N f \|_w^2 = \| f \|_w^2 - \sum_{k \le N} c_k^2$. Cho $\varepsilon > 0$. Có một hàm $u$ thuộc lớp $C^2$, triệt tiêu gần $a$ và gần $b$, với $\| f - u \|_w < \varepsilon$: lấy một đa thức gần $f$ theo chuẩn sup theo @thm:sw-weierstrass. Rồi nhân nó với một hàm lớp $C^2$ có giá trị trong $[0, 1]$, bằng $0$ gần các đầu mút và bằng $1$ bên ngoài hai khoảng ngắn ở các đầu mút. Một hàm $u$ như vậy thỏa mọi điều kiện @eq:strm-conditions, nên $S_N u \to u$ đều theo phần 3. Với $N$ lớn,
$$ \| f - S_N f \|_w \le \| f - S_N u \|_w \le \| f - u \|_w + \| u - S_N u \|_w < 2 \varepsilon . $$
Vậy $\| f - S_N f \|_w \to 0$, và công thức ở trên cho $\sum_k c_k^2 = \| f \|_w^2$.
:::

Chuỗi $\sum_k c_k \varphi_k$ là **khai triển theo hàm riêng** của $f$, và phần 2 là đẳng thức Parseval cho nó. Với $-y'' = \lambda y$ trên $[0, 1]$ với các điều kiện Dirichlet, $\varphi_k = \sqrt2 \sin k\pi t$, và định lý cho sự hội tụ của chuỗi Fourier sin mà Chương 7 đã giả thiết trong @ex:bvp-sine-series. Với các điều kiện Neumann, nó cho chuỗi cosin. Các điều kiện tuần hoàn không tách, và các trị riêng của chúng không nhất thiết đơn, nhưng một chứng minh tương tự vẫn đúng cho chúng. N8 nghiên cứu chuỗi Fourier theo cách riêng của chúng.

## Một khai triển cho sợi dây biến thiên

Với sợi dây của @ex:strm-euler, các hàm riêng $y_k = \sqrt{1 + t} \sin\big( k\pi \ln(1 + t) / \ln 2 \big)$ có $\| y_k \|_w^2 = \frac{\ln 2}{2}$, nhờ phép đổi biến $s = \ln(1 + t)/\ln 2$. @fig:strm-expansion cho thấy khai triển của hàm lều $f(t) = \min(t, 1 - t)$, với các hệ số $c_k = \langle f, y_k \rangle_w / \| y_k \|_w^2$. Bốn hệ số đầu tiên là $0.3279$, $-0.0436$, $-0.0266$ và $0.0188$. Khác với chuỗi sin của hàm lều, các hệ số chẵn không bằng $0$, vì các hàm riêng không đối xứng qua $t = \frac12$. Sai số lớn nhất của các tổng riêng là $0.113$ với $N = 1$, $0.063$ với $N = 3$ và $0.014$ với $N = 15$, luôn đạt tại điểm gãy. Hàm lều có một điểm gãy, nên nó không thuộc lớp $C^2$ và phần 3 không áp dụng được. Dù vậy sự hội tụ vẫn là đều, như với chuỗi sin của hàm lều trong @exr:bvp-fourier-tent.

::: figure fig:strm-expansion {fig=n4-strm-expansion width=1.0}
Hàm lều $f(t) = \min(t, 1 - t)$ (màu xám) và các tổng riêng của khai triển của nó theo các hàm riêng của sợi dây $-y'' = \lambda y / (1 + t)^2$ với $y(0) = y(1) = 0$, với $N = 1$ (chấm chấm), $3$ (nét đứt) và $15$ (nét liền). Các sai số lớn nhất là $0.113$, $0.063$ và $0.014$, và sai số theo chuẩn $\| \cdot \|_w$ với $N = 15$ nhỏ hơn $0.003$.
:::

## Giải phương trình bằng khai triển

Khai triển chéo hóa $L$, như một cơ sở gồm các vectơ riêng chéo hóa một ma trận đối xứng. Cho $\lambda$ không phải là trị riêng và cho $g$ liên tục. Nếu $y$ là nghiệm của $L y - \lambda w y = w g$ với các điều kiện, thì đồng nhất thức Lagrange cho $\langle y, \varphi_k \rangle_w (\lambda_k - \lambda) = \langle g, \varphi_k \rangle_w$, nên
$$ y = \sum_k \frac{\langle g, \varphi_k \rangle_w}{\lambda_k - \lambda} \, \varphi_k . $$ {#eq:strm-resolvent}
Cũng vậy, phương trình nhiệt $c(t) u_\tau = (k(t) u_t)_t$ của một thanh với các điều kiện đầu mút @eq:strm-conditions có nghiệm $u(t, \tau) = \sum_k a_k e^{-\lambda_k \tau} \varphi_k(t)$, trong đó $a_k$ là các hệ số của nhiệt độ ban đầu đối với trọng $c$. Mỗi mode tắt dần với tốc độ riêng của nó, và khi thời gian lớn, mode thứ nhất, mode không có không điểm nào, trội hơn các mode khác. Đây là phương pháp tách biến, và N9 xây dựng trên nó.

::: check chk:strm-expansion
1. Tại sao có thể dịch $q$ thành $q + c w$ mà không thay đổi các hàm riêng?
2. Tìm các hệ số của $f = \sin \pi t + 3 \sin 2\pi t$ theo các hàm riêng $\sqrt2 \sin k\pi t$ của sợi dây Dirichlet.
3. Với bài toán có $\lambda_1 > 0$, các trị riêng của toán tử $K$ là gì?
:::
