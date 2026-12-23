---
title: "Chuỗi Fourier hội tụ tuyệt đối"
source: content/N8-fourier-analysis/03-l2-theory/05-ltwo-absolute.md
source_hash: "87b1acbf"
translator: agent
reviewed_by: ""
---

Khi $\sum_n |\hat f(n)| < \infty$, chuỗi Fourier hội tụ đều tới một hàm liên tục bằng $f$ hầu khắp nơi (@thm:fser-absolute-convergence). Các hàm $f$ như vậy tạo thành một đại số. Nếu $\sum |\hat f(n)|$ và $\sum |\hat g(n)|$ hữu hạn, thì $fg$ có các hệ số
$$ \widehat{fg}(n) = \sum_{m \in \mathbb{Z}} \hat f(m) \, \hat g(n - m) , \qquad \sum_n |\widehat{fg}(n)| \le \sum_m |\hat f(m)| \sum_k |\hat g(k)| , $$
theo phần 2 của @exr:ltwo-polarized, vì $f$ và $g$ nằm trong $L^2(\mathbb{T})$ (@exr:ltwo-algebra). Với chuẩn $\sum_n |\hat f(n)|$, đây là đại số Wiener, mà Chương 11 của N7 nghiên cứu như một đại số Banach.

@thm:ltwo-sobolev-embedding đặt $H^s(\mathbb{T})$ vào trong đại số Wiener khi $s > \frac12$. Tính liên tục là chưa đủ: có những hàm liên tục mà chuỗi Fourier phân kỳ tại một điểm (@thm:fejr-divergent), và các hàm đó không thể có $\sum |\hat f(n)| < \infty$. Một điều kiện trơn được phát biểu không cần đạo hàm là tính liên tục Hölder (@def:mcont-holder). Ta nói một hàm $f$ trên đường tròn là Hölder cấp $\alpha$ nếu $|f(x) - f(y)| \le C |x - y|^{\alpha}$ với mọi số thực $x, y$, trong đó $f$ được xem như một hàm tuần hoàn chu kỳ $2\pi$.

::: theorem thm:ltwo-bernstein (Định lý Bernstein về hội tụ tuyệt đối) {lean="none: Mathlib has no Bernstein theorem on absolute convergence for Hölder functions"}
Cho $\frac12 < \alpha \le 1$, và cho $f$ là Hölder cấp $\alpha$ trên đường tròn với hằng số $C$. Khi đó $\sum_{n \in \mathbb{Z}} |\hat f(n)| < \infty$, và chuỗi Fourier của $f$ hội tụ tuyệt đối và đều tới $f$.
:::

Đây là **định lý Bernstein về hội tụ tuyệt đối** [@bernstein1914]. Chứng minh chặn năng lượng của các hệ số trên các khối nhị phân $2^j \le |n| < 2^{j+1}$ bằng đẳng thức Parseval, rồi chuyển năng lượng thành một tổng các giá trị tuyệt đối bằng bất đẳng thức Cauchy-Schwarz.

::: proof
Với $h > 0$, đặt $g_h(\theta) = f(\theta + h) - f(\theta - h)$. Khi đó $|g_h| \le C (2h)^{\alpha}$ ở mọi nơi, và $\hat g_h(n) = (e^{inh} - e^{-inh}) \hat f(n) = 2 i \sin(nh) \hat f(n)$. Đẳng thức Parseval cho
$$ \sum_{n \in \mathbb{Z}} 4 \sin^2(nh) \, |\hat f(n)|^2 = \lVert g_h \rVert_2^2 \le C^2 (2h)^{2\alpha} . $$

Cố định $j \ge 0$ và gọi $B_j$ là tập các $n$ với $2^j \le |n| < 2^{j+1}$. Lấy $h = \pi / 2^{j+2}$. Với $n \in B_j$, $|n| h$ nằm trong $[\frac{\pi}{4}, \frac{\pi}{2})$, nên $\sin^2(nh) \ge \frac12$. Chỉ giữ lại các $n$ này, ta được
$$ \sum_{n \in B_j} |\hat f(n)|^2 \le \frac{C^2}{2} \Big( \frac{\pi}{2^{j+1}} \Big)^{2\alpha} . $$

Khối $B_j$ có $2^{j+1}$ phần tử, nên bất đẳng thức Cauchy-Schwarz cho
$$ \sum_{n \in B_j} |\hat f(n)| \le 2^{(j+1)/2} \Big( \sum_{n \in B_j} |\hat f(n)|^2 \Big)^{1/2} \le \frac{C \pi^{\alpha}}{\sqrt 2} \, 2^{(j+1)(1/2 - \alpha)} . $$
Vì $\alpha > \frac12$, vế phải là một cấp số nhân theo $j$ với công bội $2^{1/2 - \alpha} < 1$. Lấy tổng theo $j \ge 0$ rồi cộng thêm $|\hat f(0)|$, ta được $\sum_n |\hat f(n)| < \infty$. Chuỗi hội tụ tới $f$ tại mọi điểm theo @thm:fser-absolute-convergence, vì $f$ liên tục.
:::

Không thể hạ số mũ $\frac12$ [@katznelson2004, Chapter I]. Đa thức Rudin-Shapiro $P_k$ có $2^k$ hệ số bằng $\pm 1$, tại các chỉ số $0, \dots, 2^k - 1$, và cận trên đúng không quá $2^{(k+1)/2}$. Vậy $e^{i 2^k \theta} P_k(\theta)$ có $2^k$ hệ số của nó tại các chỉ số dương của khối $B_k$. Đặt $f = \sum_{k \ge 0} 2^{-k} e^{i 2^k \theta} P_k$. Bất đẳng thức Bernstein $\lVert p' \rVert_\infty \le m \lVert p \rVert_\infty$, với các đa thức lượng giác $p$ bậc $m$, chặn đạo hàm của các số hạng. Nhờ nó, $f$ là Hölder cấp $\frac12$, trong khi $\sum |\hat f(n)| = \sum_k 1 = \infty$.

Hàm $f(\theta) = |\theta|^{0.6}$ trên $[-\pi, \pi]$ là Hölder cấp $0.6$, vì $|x^{0.6} - y^{0.6}| \le |x - y|^{0.6}$ (@ex:mcont-powers). Nó không có đạo hàm tại $0$. Các hệ số của nó có cấp $|n|^{-1.6}$, nên nó nằm trong $H^s(\mathbb{T})$ đúng khi $s < 1.1$, và @thm:ltwo-sobolev-embedding cũng áp dụng được. Với $n \ne 0$, tích phân từng phần cho
$$ \hat f(n) = -\frac{0.6}{\pi n} \int_0^{\pi} \theta^{-0.4} \sin(n\theta) \, d\theta < 0 , $$
vì $\theta^{-0.4}$ giảm và tích phân là một tổng các thùy có dấu luân phiên và độ lớn giảm dần. Tại $\theta = 0$, chuỗi cho $\sum_n \hat f(n) = f(0) = 0$, nên
$$ \sum_{n \in \mathbb{Z}} |\hat f(n)| = 2 \hat f(0) = \frac{2}{2\pi} \int_{-\pi}^{\pi} |\theta|^{0.6} \, d\theta = \frac{\pi^{0.6}}{0.8} \approx 2.4843 . $$
@fig:ltwo-holder so sánh các tổng riêng này với các tổng riêng của sóng vuông, vốn tăng như $\frac{2}{\pi} \log N$.

::: figure fig:ltwo-holder {fig=n8-ltwo-holder width=0.95}
(a) Hàm $|\theta|^{0.6}$ trên $[-\pi, \pi]$, Hölder cấp $0.6$. (b) Các tổng riêng $\sum_{|n| \le N} |\hat f(n)|$ với $N$ tới $1000$, trên trục $N$ theo thang lôgarit. Với $|\theta|^{0.6}$, chúng tăng tới $\pi^{0.6}/0.8 \approx 2.4843$ (nét đứt). Với sóng vuông, chúng tăng không bị chặn, như $\frac{2}{\pi} \log N$.
:::

Đại số Wiener có một tính chất nghịch đảo mà Wiener đã chứng minh trong công trình của ông về các định lý Tauber [@wiener1932]. Nếu $\sum |\hat f(n)| < \infty$ và $f(\theta) \ne 0$ với mọi $\theta$, thì $1/f$ cũng có chuỗi Fourier hội tụ tuyệt đối. Đây là bổ đề Wiener. Các hệ số của $1/f$ không có công thức hữu hạn theo các $\hat f(n)$, nên không thể ước lượng trực tiếp. Chứng minh của Gelfand [@gelfand1941] tìm các iđêan tối đại của đại số Wiener, chính là các phép lấy giá trị tại điểm, và được trình bày ở Chương 11 của N7. @exr:ltwo-wiener-inverse kiểm tra bổ đề với $2 + \cos \theta$.

::: check chk:ltwo-absolute
1. Tính các hệ số của $e_1 \cdot (1 + e_{-1})$ bằng công thức tích chập, và kiểm tra chúng bằng cách khai triển tích.
2. Sóng tam giác là Hölder cấp $1$. @thm:ltwo-bernstein cho ta điều gì về nó, và công thức $|\hat f(n)| = \frac{2}{\pi n^2}$ cho điều gì?
3. Giả thiết nào của @thm:ltwo-bernstein không thỏa mãn với sóng vuông?
:::
