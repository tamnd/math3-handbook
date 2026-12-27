---
title: "Bài tập"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/exercises.md
source_hash: "f89c1239"
translator: agent
reviewed_by: ""
---

::: exercise exr:hske-sum {level=1}
Cho $K$ là toán tử với nhân $x + y$ trên $[0, 1]^2$.

1. Tìm mọi trị riêng khác 0 của $K$. Các giá trị kỳ dị của nó là gì?
2. Kiểm tra rằng $\sum s_n^2 = \lVert k \rVert^2$.
:::

::: exercise exr:hske-bridge {level=1}
Cho $k(x, y) = \min(x, y) - xy$ trên $[0, 1]^2$.

1. Viết $k$ thành một chuỗi theo các hàm $\sin n \pi x \, \sin n \pi y$. Vì sao chuỗi này hội tụ tại mỗi điểm?
2. Đặt $x = y = \frac12$. Bạn được tổng nào?
:::

::: exercise exr:hske-cosine {level=1}
Cho $k(x, y) = \cos(x - y)$.

1. Hạng của nhân này trên một đoạn có độ dài dương là bao nhiêu?
2. Tìm các giá trị kỳ dị của $k$ trên $[0, 2\pi]^2$.
3. Tìm vô hạn xấp xỉ tốt nhất có hạng 1 của $k$ trên $[0, 2\pi]^2$.
:::

::: exercise exr:hske-gram {level=1}
Cho $V$ là toán tử lấy tích phân trên $L^2[0, 1]$.

1. Tìm nhân của $V^* V$ và nhân của $V V^*$.
2. Với cả hai nhân, lấy tích phân của $k(x, x)$ trên $[0, 1]$. Vì sao hai số này phải bằng nhau?
:::

::: exercise exr:hske-min-error {level=2}
Cho $E_N$ là sai số trong $L^2([0, 1]^2)$ của xấp xỉ tốt nhất của $\min(x, y)$ bằng một tổng của $N$ tích.

1. Chỉ ra rằng $\frac{1}{\sqrt3 \, \pi^2 (N + \frac12)^{3/2}} \le E_N \le \frac{1}{\sqrt3 \, \pi^2 N^{3/2}}$ với $N \ge 1$.
2. Suy ra rằng $E_N \le 10^{-6}$ khi và chỉ khi $N \ge 1507$.
:::

::: exercise exr:hske-circle {level=2}
Cho $c \in L^2[0, 1]$ được kéo dài thành một hàm có chu kỳ 1, với các hệ số Fourier $\hat c(n) = \int_0^1 c(t) e^{-2 \pi i n t} \, dt$. Đặt $k(x, y) = c(x - y)$ trên $[0, 1]^2$.

1. Chỉ ra rằng các trị riêng khác 0 của $K$ là các số $\hat c(n) \ne 0$, $n \in \mathbb{Z}$, và các giá trị kỳ dị là các số $|\hat c(n)| > 0$, xếp theo thứ tự giảm dần.
2. Khi nào $K$ tự liên hợp?
3. Tìm các giá trị kỳ dị với $c(t) = t - \frac12$, $0 \le t < 1$. So sánh giới hạn của $n s_n$ với @eq:hske-jump.
:::

::: exercise exr:hske-abs {level=2}
Cho $K$ có nhân $|x - y|$ trên $[-1, 1]^2$.

1. Dùng @thm:hske-smooth, chỉ ra rằng $n^{3/2} s_n(K) \to 0$.
2. Dùng $|x - y| = 2 (x - y)_+ - (x - y)$ và toán tử $W f(x) = \int_{-1}^x f(y) \, dy$ để chỉ ra rằng $s_{2n+1}(K) \le \frac{8}{(n - \frac12)^2 \pi^2}$ với $n \ge 1$.
:::

::: exercise exr:hske-equality {level=2}
1. Cho $A$ là một ma trận chuẩn tắc với các phần tử phức. Chỉ ra rằng $|\mu_1 \cdots \mu_n| = s_1 \cdots s_n$ với mọi $n$.
2. Với $0 < c < 1$, đặt
$$ A = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & c \end{pmatrix} . $$
Với những $c$ nào thì có dấu bằng trong @eq:hske-weyl khi $n = 2$? Ma trận $A$ có chuẩn tắc không?
:::

::: exercise exr:hske-picard-volterra {level=2}
Xét $V f = g$ trên $[0, 1]$, với $(V f)(x) = \int_0^x f(y) \, dy$ và $g \in L^2[0, 1]$.

1. Chỉ ra rằng $N(V^*) = \{0\}$. Chỉ ra rằng $\sum_n \omega_n^2 |\langle \tilde e_n, g \rangle|^2 < \infty$ khi và chỉ khi $g$ bằng hầu khắp nơi một hàm liên tục tuyệt đối với $g(0) = 0$ và $g' \in L^2[0, 1]$. Giá trị của tổng là gì?
2. Tính các số hạng của tổng với $g = 1$ và với $g = x$.
:::

::: exercise exr:hske-tikhonov-unique {level=2}
Cho $C \subset L^2(I)$ là một tập lồi đóng khác rỗng, chẳng hạn tập tất cả các hàm $f \ge 0$. Cho $\alpha > 0$ và cho $\Phi_\alpha$ như trong @eq:hske-tikhonov-functional.

1. Chỉ ra rằng với mọi $f, h \in L^2(I)$,
$$ \frac12 \Phi_\alpha(f) + \frac12 \Phi_\alpha(h) - \Phi_\alpha \Big( \frac{f + h}{2} \Big) = \frac14 \lVert K (f - h) \rVert^2 + \frac\alpha4 \lVert f - h \rVert^2 . $$
2. Suy ra rằng $\Phi_\alpha$ có đúng một điểm cực tiểu trên $C$.
3. Cho $k = 1$ trên $[0, 1]^2$ và $g = -1$. Tìm điểm cực tiểu trên $L^2[0, 1]$ và điểm cực tiểu trên tập tất cả các hàm $f \ge 0$.
:::

::: exercise exr:hske-landweber {level=2}
Cho $\lVert K \rVert < 1$ và $g \in L^2(J)$. Đặt $f_0 = 0$ và $f_{m+1} = f_m + K^* (g - K f_m)$.

1. Chỉ ra rằng $f_m = \sum_n \frac{1 - (1 - s_n^2)^m}{s_n} \langle \tilde e_n, g \rangle \, e_n$.
2. Giả sử $K f = g$ có nghiệm. Chỉ ra rằng $f_m \to f^\dagger$.
3. Bây giờ xuất phát từ $g^\delta$ với $\lVert g^\delta - g \rVert \le \delta$. Chỉ ra rằng kết quả $f_m^\delta$ thỏa mãn $\lVert f_m^\delta - f_m \rVert \le \sqrt m \, \delta$. Có thể chọn $m$ như một hàm của $\delta$ bằng cách nào?
:::

::: exercise exr:hske-one-plus-xy {level=2}
Cho $K$ có nhân $1 + xy$ trên $[0, 1]^2$.

1. Tìm hai trị riêng khác 0 và các hàm riêng của chúng. Hàm riêng nào dương?
2. Tính các cận của @prop:hske-iteration với $f = 1$ và $n = 0, 1$.
:::

::: exercise exr:hske-hoelder {level=3}
Cho $k$ và $d = \frac{\partial^r k}{\partial x^r}$ như trong @thm:hske-smooth. Cho $0 < \alpha \le 1$ và $L \in L^2(I)$, và giả sử rằng $|d(x, y) - d(x', y)| \le L(y) \, |x - x'|^\alpha$ với mọi $x, x' \in [0, 1]$ và với hầu khắp $y$.

1. Chia $[0, 1]$ thành $N$ đoạn bằng nhau, và trên mỗi đoạn thay $d(\cdot, y)$ bằng giá trị trung bình của nó. Suy ra rằng $s_{2N}(D) \le \lVert L \rVert \, N^{-1/2 - \alpha}$.
2. Chỉ ra rằng $s_n(K) = O(n^{-r - 1/2 - \alpha})$.
:::

::: exercise exr:hske-tikhonov-order {level=3}
Cho $K$ có vô hạn giá trị kỳ dị, cho $f^\dagger \in N(K)^\perp$, và đặt $g = K f^\dagger$. Cho $\alpha(\delta) > 0$ là một quy tắc bất kỳ để chọn tham số. Giả sử rằng
$$ \sup \big\{ \lVert f_{\alpha(\delta)}^\delta - f^\dagger \rVert : \lVert g^\delta - g \rVert \le \delta \big\} = o(\delta^{2/3}) \qquad (\delta \to 0) . $$
Chỉ ra rằng $f^\dagger = 0$.

1. Lấy $g^\delta = g$, và chỉ ra rằng $\alpha \lVert f^\dagger \rVert \le (\alpha + \lVert K \rVert^2) \lVert f_\alpha - f^\dagger \rVert$. Nếu $f^\dagger \ne 0$, thì suy ra điều gì về $\alpha(\delta)$?
2. Lấy $\delta = s_j^3$ và $g^\delta = g + \delta \tilde e_j$.
:::

::: exercise exr:hske-schur {level=3}
Cho $T$ là một toán tử Hilbert-Schmidt trên một không gian Hilbert phức $H$, với các trị riêng khác 0 là $\mu_1, \mu_2, \dots$, mỗi trị riêng lặp lại theo bội đại số của nó.

1. Tìm các vectơ trực chuẩn $\varphi_1, \varphi_2, \dots$, mỗi vectơ ứng với một $\mu_j$, với $\langle \varphi_j, T \varphi_j \rangle = \mu_j$, sao cho $\varphi_1, \dots, \varphi_n$ sinh ra một không gian con bất biến với mỗi $n$.
2. Suy ra bất đẳng thức Schur $\sum_j |\mu_j|^2 \le \lVert T \rVert_{\mathrm{HS}}^2$ mà không dùng @thm:hske-weyl.
3. Chỉ ra rằng có dấu bằng khi và chỉ khi $T$ chuẩn tắc, tức là $T T^* = T^* T$.
:::

::: exercise exr:hske-heat {level=3}
Một thanh có độ dài $\pi$ có nhiệt độ $f(x)$ tại thời điểm 0, và hai đầu của thanh được giữ ở nhiệt độ 0. Vậy nhiệt độ $v(x, t)$ thỏa mãn $v_t = v_{xx}$, $v(0, t) = v(\pi, t) = 0$ và $v(\cdot, 0) = f$. Ta đo $g = v(\cdot, T)$ và muốn tìm $f$. Xem như đã biết công thức $v(x, t) = \sum_n e^{-n^2 t} \langle e_n, f \rangle e_n(x)$ với $e_n(x) = \sqrt{\frac2\pi} \sin nx$.

1. Viết bài toán này thành một phương trình loại một. Tìm nhân và các giá trị kỳ dị của nó.
2. Với những $g \in L^2(0, \pi)$ nào thì tồn tại một $f \in L^2(0, \pi)$?
3. Cho $T = 0.1$. Một sai số theo hướng $e_{10}$ tăng lên bao nhiêu lần? Sai số của dữ kiện có chuẩn $10^{-3}$. Ta có thể lấy bao nhiêu số hạng của chuỗi nếu mỗi số hạng riêng lẻ chỉ được phép cho một sai số không vượt quá $0.1$?
4. Hai điều kiện nguồn của @sec:hske-tikhonov nói gì về $f$?
:::

::: exercise exr:hske-power {level=4}
Cho $X$ và $\sigma$ như trong @thm:hske-jentzsch, và cho $k \ge 0$ liên tục trên $X \times X$. Giả sử rằng với một $p \ge 1$ nào đó, nhân $k_p$ của $K^p$ dương khắp nơi.

1. Chỉ ra rằng mọi khẳng định của @thm:hske-jentzsch đúng cho $K$.
2. Chỉ ra rằng điều này áp dụng được cho $k(x, y) = |x - y|$ trên $[-1, 1]$. Tìm trị riêng lớn nhất và hàm riêng dương của nó. (Tìm một hàm chẵn $u$ với $\rho u'' = 2u$.)
:::

::: exercise exr:hske-blur {level=2 compute=true}
Một bức ảnh gồm một dòng điểm bị một ống kính làm nhòe. Ảnh rõ nét là $f = 1$ trên $(0.3, 0.6)$ và $f = 0$ ở các chỗ còn lại của $[0, 1]$. Ảnh nhòe là $g = K f$ với nhân $\frac{1}{\sigma \sqrt{2\pi}} e^{-(x - y)^2 / (2\sigma^2)}$ và $\sigma = 0.05$. Dùng công thức trung điểm với 100 ô. Cộng vào mỗi giá trị trong 100 giá trị của $g$ một số ngẫu nhiên giữa $-\varepsilon$ và $\varepsilon$, với $\varepsilon = 0.1$, $0.01$ và $0.001$.

1. In ra một số giá trị kỳ dị. Có bao nhiêu giá trị kỳ dị lớn hơn sai số tương đối của dữ kiện?
2. Tính $f_\alpha^\delta$ với $\alpha = \delta$, với $\alpha = \delta^2$ và với $\alpha = 10^{-8}$. Cũng tìm sai số nhỏ nhất với $\alpha = 10^{q/4}$, $q = -32, \dots, 0$.
3. Vì sao sai số nhỏ nhất giảm chậm đến thế từ một $\varepsilon$ sang $\varepsilon$ tiếp theo?
:::

::: exercise exr:hske-lean-diagonal {level=2 lean=true}
Cho $d_0 \ge d_1 \ge \dots \ge d_{n-1} \ge 0$ là các số thực, đặt $T x = (d_i x_i)_i$ trên $\mathbb{R}^n$, và cho $N < n$. Chứng minh trong Lean:

1. Với mỗi ánh xạ tuyến tính $F \colon \mathbb{R}^n \to \mathbb{R}^n$ có ảnh với số chiều không vượt quá $N$, có một $x \ne 0$ với $d_N \lVert x \rVert \le \lVert T x - F x \rVert$.
2. Nếu $F x$ giữ các phần tử $d_i x_i$ với $i < N$ và thay các phần tử còn lại bằng 0, thì $\lVert T x - F x \rVert \le d_N \lVert x \rVert$ với mọi $x$.
:::

## Cùng trao đổi

1. Một máy ảnh di chuyển trong lúc phơi sáng, hoặc nó bị lệch nét. Trong hai bức ảnh, ảnh nào có thể sửa lại tốt hơn, và nhân có liên quan gì đến điều đó?
2. Một chương trình giải $K f = g$ với một lưới ngày càng mịn, và kết quả trở nên xấu hơn. Hãy giải thích điều này cho một người bạn mà không dùng từ “compact”.
3. Phương pháp Tikhonov luôn cho một câu trả lời. Bạn sẽ làm thế nào để biết có thể tin câu trả lời ấy hay không?
