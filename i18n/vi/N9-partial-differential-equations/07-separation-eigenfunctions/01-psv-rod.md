---
title: "Thanh và dây"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/01-psv-rod.md
source_hash: "4b85af8a"
translator: agent
reviewed_by: ""
---

## Các tích

Lấy một thanh $0 < x < L$ với cả hai đầu ở nhiệt độ $0$. Có nghiệm nào của $u_t = u_{xx}$ giữ hình dạng của nó và chỉ thay đổi độ lớn không? Đặt $u(x, t) = X(x) T(t)$, với $X$ và $T$ khác không. Khi đó $X T' = X'' T$, và tại nơi $u \ne 0$ ta có thể chia:
$$ \frac{T'(t)}{T(t)} = \frac{X''(x)}{X(x)} = -\lambda . $$ {#eq:psv-separated}
Vế trái không phụ thuộc vào $x$ và vế phải không phụ thuộc vào $t$, nên cả hai bằng cùng một hằng số, ta gọi là $-\lambda$. Một phương trình đạo hàm riêng đã trở thành hai phương trình vi phân thường, $-X'' = \lambda X$ và $T' = -\lambda T$. Hai đầu thanh đòi hỏi $X(0) = X(L) = 0$. Theo @prop:bvp-dirichlet-eigen, điều này buộc
$$ \lambda = \Big( \frac{k\pi}{L} \Big)^2 , \qquad X(x) = \sin \frac{k\pi x}{L} , \qquad k = 1, 2, 3, \dots , $$ {#eq:psv-rod-modes}
sai khác một hằng số nhân, và $T = e^{-\lambda t}$.

::: definition def:psv-separation (Phương pháp tách biến) {lean="none: an informal description of a method, not a definition to state"}
**Phương pháp tách biến** cho một phương trình tuyến tính với các điều kiện biên thuần nhất gồm hai phần. Trước hết, tìm mọi nghiệm là tích của các hàm có ít biến hơn. Sau đó, viết một nghiệm tổng quát thành một tổng, hữu hạn hay vô hạn, của các tích này.
:::

Hai phương trình mẫu còn lại của @sec:pcl-models cũng tách biến theo cùng cách, với cùng các hàm $X$.

- Với dây, $u_{tt} = c^2 u_{xx}$ cho $T'' = -c^2 \lambda T$, nên $T = a \cos \omega t + b \sin \omega t$ với $\omega = \frac{ck\pi}{L}$.
- Với tấm, $u_{xx} + u_{yy} = 0$ với $u = X(x) Y(y)$ cho $Y'' = \lambda Y$, nên $Y = a \cosh \frac{k\pi y}{L} + b \sinh \frac{k\pi y}{L}$.

Các tổng hữu hạn của các tích dễ kiểm tra. Công việc của chương này nằm ở phần thứ hai của phương pháp: dữ kiện nào là tổng của các tích, và tổng vô hạn có giải bài toán không?

## Nhiệt trong một thanh

Cho $g$ liên tục trên $[0, L]$ với $g(0) = g(L) = 0$. Ta tìm $u$ với
$$ u_t = u_{xx} \ \ (0 < x < L, \ t > 0) , \qquad u(0, t) = u(L, t) = 0 , \qquad u(x, 0) = g(x) . $$ {#eq:psv-rod}
Các hệ số sin của $g$ và chuỗi các tích là
$$ b_k = \frac2L \int_0^L g(x) \sin \frac{k\pi x}{L} \, dx , \qquad u(x, t) = \sum_{k=1}^\infty b_k \, e^{-(k\pi/L)^2 t} \sin \frac{k\pi x}{L} \quad (t > 0) . $$ {#eq:psv-rod-series}
Có một khó khăn tại $t = 0$. Chuỗi $\sum_k b_k \sin \frac{k\pi x}{L}$ của một hàm liên tục không nhất thiết hội tụ tại mọi điểm. Vậy ta không thể đặt $t = 0$ vào công thức. Nguyên lý cực đại giúp ta ở đây.

::: theorem thm:psv-rod (Nhiệt trong một thanh) {lean="none: Mathlib has no solution of the heat equation on an interval by a Fourier sine series with differentiation term by term"}
Cho $g$ liên tục trên $[0, L]$ với $g(0) = g(L) = 0$, và cho $u$ được xác định bởi @eq:psv-rod-series khi $t > 0$ và bởi $u(x, 0) = g(x)$.

1. Hàm $u$ có các đạo hàm liên tục mọi cấp trên $[0, L] \times (0, \infty)$. Các đạo hàm này có thể lấy từng số hạng, và $u_t = u_{xx}$. Ngoài ra $u = 0$ khi $x = 0$ và $x = L$.
2. Hàm $u$ liên tục trên $[0, L] \times [0, \infty)$.
3. Cho $T > 0$. Trong lớp các hàm liên tục trên $[0, L] \times [0, T]$ có $u_t$, $u_x$, $u_{xx}$ liên tục trên $(0, L) \times (0, T]$, bài toán @eq:psv-rod chỉ có nghiệm này. Nếu $u_1$ và $u_2$ ứng với các dữ kiện $g_1$ và $g_2$ thì $\max |u_1 - u_2| = \max |g_1 - g_2|$.
:::

::: proof
Kế hoạch như sau: lấy đạo hàm từng số hạng khi $t > 0$. Để có tính liên tục tại $t = 0$, ta xấp xỉ $g$ bằng các tổng hữu hạn của các hàm sin, vì với chúng không có gì phải nghi ngờ. Sau đó ta mang phép xấp xỉ sang các thời điểm sau bằng nguyên lý cực đại.

*Phần 1.* Ta có $|b_k| \le 2M$ với $M = \max |g|$. Cho $t \ge \tau > 0$. Mỗi đạo hàm của số hạng thứ $k$ không vượt quá $2M (k\pi/L)^m e^{-(k\pi/L)^2 \tau}$ với một $m$ nào đó, và tổng các số này theo $k$ là hữu hạn. Vậy chuỗi và mọi chuỗi đạo hàm của nó hội tụ đều trên $[0, L] \times [\tau, \infty)$, và được phép lấy đạo hàm từng số hạng. Mỗi số hạng giải phương trình và bằng $0$ tại cả hai đầu.

*Phần 2, xấp xỉ.* Thác triển $g$ thành một hàm lẻ trên $[-L, L]$, rồi thành một hàm $G$ trên $\mathbb{R}$ có chu kỳ $2L$. Vì $g(0) = g(L) = 0$ nên $G$ liên tục. Theo định lý Fejér (@thm:fejr-fejer, trên đường tròn có độ dài $2L$), các trung bình Fejér của $G$ hội tụ đều về $G$. Hàm $G$ lẻ, nên chuỗi Fourier của nó chỉ có các hàm sin, với các hệ số $b_k$. Các trung bình Fejér của nó là
$$ g_N(x) = \sum_{k=1}^{N} \Big( 1 - \frac{k}{N+1} \Big) b_k \sin \frac{k\pi x}{L} . $$ {#eq:psv-fejer}
Tổng hữu hạn $v_N(x, t) = \sum_{k \le N} \big( 1 - \frac{k}{N+1} \big) b_k \, e^{-(k\pi/L)^2 t} \sin \frac{k\pi x}{L}$ trơn trên $\mathbb{R}^2$. Nó giải phương trình truyền nhiệt với giá trị $0$ tại hai đầu và giá trị ban đầu $g_N$.

*Phần 2, chuyển sang các thời điểm sau.* Với mỗi $T > 0$, nguyên lý cực đại (@thm:pht-maximum) cho $v_N - v_M$ và $v_M - v_N$ cho ta
$$ \max_{[0, L] \times [0, T]} |v_N - v_M| \le \max_{[0, L]} |g_N - g_M| . $$
Vế phải dần tới $0$ khi $N, M \to \infty$. Vậy $v_N$ hội tụ đều trên $[0, L] \times [0, T]$, và giới hạn $v$ liên tục, với $v(x, 0) = \lim g_N(x) = g(x)$. Cố định $t > 0$ và $x$. Số hạng thứ $k$ của $v_N(x, t)$ dần tới số hạng thứ $k$ của @eq:psv-rod-series khi $N \to \infty$, và nó không vượt quá $2M e^{-(k\pi/L)^2 t}$ với mọi $N$. Tổng các chặn này hữu hạn, nên có thể lấy giới hạn từng số hạng, và $v(x, t) = u(x, t)$. Do đó $u = v$ liên tục.

*Phần 3.* Đây là @cor:pht-uniqueness-bounded với $U = (0, L)$, áp dụng cho $u_1$ và $u_2$. Cực đại ở vế trái ít nhất bằng cực đại ở vế phải, vì $t = 0$ cũng được tính.
:::

::: example ex:psv-ice (Một thanh có hai đầu trong nước đá)
Cho $L = 1$ và $g(x) = 4x(1 - x)$, sao cho nhiệt độ lớn nhất lúc đầu bằng $1$. Hai lần tích phân từng phần cho $b_k = \frac{32}{(k\pi)^3}$ với $k$ lẻ và $b_k = 0$ với $k$ chẵn. Nhiệt độ ở chính giữa là
$$ u\big( \tfrac12, t \big) = \frac{32}{\pi^3} \Big( e^{-\pi^2 t} - \frac{1}{27} e^{-9\pi^2 t} + \frac{1}{125} e^{-25\pi^2 t} - \cdots \Big) . $$
Tại $t = 0.1$, số hạng đầu bằng $0.38465$ và số hạng thứ hai vào khoảng $-5 \cdot 10^{-6}$. Vậy chỉ số hạng đầu là đáng kể, và điểm giữa đã nguội tới $0.01$ khi $e^{-\pi^2 t} = 0.01 \cdot \frac{\pi^3}{32}$, tức là tại $t = 0.470$. Trong @ex:pht-rod, nguyên lý cực đại cho chặn an toàn $t \ge 2.01$ mà không cần chuỗi. Với một thanh sắt dài $1$ m có hệ số khuếch tán $2.3 \cdot 10^{-5}$ m²/s, thời gian $0.470$ nghĩa là $0.470 / (2.3 \cdot 10^{-5}) = 20400$ giây, hay $5.7$ giờ.
:::

## Dây

Một dây có độ dài $L$ được giữ cố định ở cả hai đầu. Nó bắt đầu với độ lệch $g$ và vận tốc $h$:
$$ u_{tt} = c^2 u_{xx} , \qquad u(0, t) = u(L, t) = 0 , \qquad u(x, 0) = g(x) , \quad u_t(x, 0) = h(x) . $$ {#eq:psv-string}
Ở đây không có thừa số nào làm các số hạng nhỏ đi khi $k$ lớn, nên tính trơn phải đến từ dữ kiện.

::: proposition prop:psv-string (Dây với dữ kiện trơn) {lean="none: Mathlib has no solution of the wave equation on an interval by a Fourier sine series with differentiation term by term"}
Cho $g$ thuộc lớp $C^2$ và $h$ thuộc lớp $C^1$ trên $[0, L]$, với các điều kiện góc $g = g'' = h = 0$ tại $x = 0$ và $x = L$. Cho $a_k$ và $b_k$ là các hệ số sin của $g$ và $h$, và $\omega_k = \frac{ck\pi}{L}$. Khi đó chuỗi
$$ u(x, t) = \sum_{k=1}^\infty \Big( a_k \cos \omega_k t + \frac{b_k}{\omega_k} \sin \omega_k t \Big) \sin \frac{k\pi x}{L} $$ {#eq:psv-string-series}
hội tụ tuyệt đối và đều trên $[0, L] \times \mathbb{R}$, thuộc lớp $C^2$ ở đó, và giải @eq:psv-string.
:::

::: proof
Cho $G$ và $H$ là các thác triển lẻ của $g$ và $h$ với chu kỳ $2L$. Nhờ các điều kiện góc, $G$ thuộc lớp $C^2$ và $H$ thuộc lớp $C^1$ trên $\mathbb{R}$. Tích phân từng phần, hai lần với $g$ và một lần với $h$, cho thấy $k^2 a_k$ và $k b_k$ bị chặn. Vậy $\sum |a_k|$ và $\sum \frac{|b_k|}{\omega_k}$ hữu hạn, và @eq:psv-string-series hội tụ tuyệt đối và đều.

Một chuỗi Fourier hội tụ đều có tổng là chính hàm liên tục mà nó ứng với. Vậy $G(x) = \sum a_k \sin \frac{k\pi x}{L}$ trên $\mathbb{R}$. Cho $P$ là nguyên hàm của $H$ có trung bình trên một chu kỳ bằng $0$. Hàm này tuần hoàn vì $H$ lẻ, và $P(x) = -\sum b_k \frac{L}{k\pi} \cos \frac{k\pi x}{L}$. Bây giờ dùng $2 \sin A \cos B = \sin(A + B) + \sin(A - B)$ và $2 \sin A \sin B = \cos(A - B) - \cos(A + B)$ trong mỗi số hạng:
$$ u(x, t) = \frac{G(x + ct) + G(x - ct)}{2} + \frac{P(x + ct) - P(x - ct)}{2c} . $$ {#eq:psv-dalembert}
Vế phải thuộc lớp $C^2$. Hai lần đạo hàm theo $t$ cho $c^2$ nhân hai lần đạo hàm theo $x$. Tại $t = 0$ nó bằng $G$, và đạo hàm của nó theo $t$ bằng $P' = H$. Mỗi số hạng của chuỗi bằng $0$ tại hai đầu.
:::

Không thể bỏ các điều kiện góc. Một nghiệm lớp $C^2$ có $u_{tt} = 0$ tại hai đầu, nên tại đó $c^2 g'' = 0$. Công thức @eq:psv-dalembert là công thức d'Alembert: dây là tổng của hai sóng chạy sang phải và sang trái và dội lại từ hai đầu. Mỗi số hạng có tần số $\frac{\omega_k}{2\pi} = k \cdot \frac{c}{2L}$, một bội của tần số thấp nhất. Vậy mọi chuyển động của dây có chung chu kỳ $\frac{2L}{c}$, và ta nghe được một âm có cao độ rõ ràng.

## Các đầu khác, các thanh khác

Tại một đầu mút cách nhiệt, không có nhiệt chảy qua, nên $u_x = 0$. Với hai đầu mút cách nhiệt, các hàm là $\cos \frac{k\pi x}{L}$ với $k \ge 0$ (@prop:bvp-dirichlet-eigen), và @exr:psv-insulated giải trường hợp này. Với một thanh có chất liệu thay đổi từ điểm này sang điểm khác, phương trình là $w u_t = (p u_x)_x - q u$. Các tích dẫn tới một bài toán Sturm-Liouville chính quy
$$ -(p X')' + q X = \lambda w X $$
với các điều kiện tại cả hai đầu. Theo @thm:strm-expansion, các hàm riêng $\varphi_k$ của nó khai triển được mỗi hàm $g$ lớp $C^2$ thỏa mãn các điều kiện này, với sự hội tụ tuyệt đối và đều, và $u = \sum c_k e^{-\lambda_k t} \varphi_k(x)$.

::: check chk:psv-rod
1. Tìm mọi tích giải $u_t = u_{xx} - u$ trên $0 < x < \pi$ với $u = 0$ tại cả hai đầu.
2. Một thanh có độ dài $L$ cần thời gian $\tau$ để điểm giữa nguội từ $1$ xuống $0.01$. Một thanh có độ dài $2L$ cần bao lâu, với giá trị ban đầu có cùng hình dạng?
3. Chứng minh của @thm:psv-rod dùng $g(0) = g(L) = 0$ ở đâu?
4. Chuỗi @eq:psv-string-series có cho một nghiệm lớp $C^2$ với $g(x) = x(L - x)$ và $h = 0$ không?
:::
