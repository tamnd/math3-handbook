---
title: "Một bộ sưu tập"
source: content/P8-high-dimensional-probability/02-random-vectors/04-rvd-gallery.md
source_hash: "1e953fd9"
translator: agent
reviewed_by: ""
---

Năm phân phối đẳng hướng sẽ trở lại trong các chương sau. Chúng khác nhau ở đuôi của các hình chiếu, mà mục tiếp theo sẽ đo.

Phân phối thứ nhất là phân phối đều trên mặt cầu. Gọi $\sigma$ là độ đo mặt của N6 trên $S^{n-1}$ (@def:cvar-surface-measure). Ta viết $\sigma_{n-1} = \sigma / \sigma(S^{n-1})$ cho độ đo xác suất đều trên mặt cầu, và $\theta$ cho một điểm ngẫu nhiên có phân phối này. Theo @thm:cvar-polar, $\sigma_{n-1}$ bất biến dưới các phép quay: $Q\theta$ có cùng phân phối với $\theta$ với mọi ma trận trực giao $Q$. Bổ đề sau thu được phân phối này từ các vectơ Gauss.

::: lemma lem:rvd-direction (Độ dài và hướng của một vectơ Gauss) {lean="none: Mathlib có độ đo mặt nhưng không có tính độc lập"}
Hướng $g / \lvert g \rvert$ của một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$ có phân phối đều trên $S^{n-1}$, và độc lập với độ dài $\lvert g \rvert$.
:::

::: proof
Cho $f : S^{n-1} \to [0, \infty)$ và $h : (0, \infty) \to [0, \infty)$ là các hàm Borel. Biến cố $g = 0$ có xác suất $0$. Mật độ của $g$ chỉ phụ thuộc vào $\lvert x \rvert$, nên trong tọa độ cực (@thm:cvar-polar) tích phân là một tích:
$$ \mathbb{E} \Big[ f\Big( \frac{g}{\lvert g \rvert} \Big) h(\lvert g \rvert) \Big] = \int_{S^{n-1}} f \, d\sigma \cdot \int_0^\infty h(r) \, \frac{r^{n-1} e^{-r^2/2}}{(2\pi)^{n/2}} \, dr = \int_{S^{n-1}} f \, d\sigma_{n-1} \cdot \int_0^\infty h(r) \, p_n(r) \, dr , $$
với mật độ $p_n$ của @eq:rvd-length-density. Với $h = 1$, đẳng thức này cho phân phối của $g / \lvert g \rvert$, còn dạng tích cho tính độc lập.
:::

::: proposition prop:rvd-gallery (Các phân phối đẳng hướng) {lean="none: một danh sách ví dụ"}
Các vectơ ngẫu nhiên sau trong $\mathbb{R}^n$ là đẳng hướng:

1. $\sqrt n \, \theta$ với $\theta$ có phân phối đều trên $S^{n-1}$;
2. một điểm ngẫu nhiên của hình lập phương $\{-1, 1\}^n$, với các tọa độ là những dấu ngẫu nhiên độc lập;
3. vectơ Gauss chuẩn tắc $g$;
4. $\sqrt n \, e_J$, trong đó $e_1, \ldots, e_n$ là một cơ sở trực chuẩn và $J$ có phân phối đều trên $\{1, \ldots, n\}$;
5. $\sqrt{N/A} \, u_J$, trong đó $u_1, \ldots, u_N \in \mathbb{R}^n$ thỏa mãn $\sum_{i=1}^N u_i u_i^{\mathsf T} = A I_n$ với $A > 0$, và $J$ có phân phối đều trên $\{1, \ldots, N\}$.
:::

::: proof
(1) Phép đổi dấu một tọa độ và phép đổi chỗ hai tọa độ là các ánh xạ trực giao, nên chúng giữ nguyên phân phối của $\theta$. Phép thứ nhất cho $\mathbb{E}[\theta_i \theta_j] = -\mathbb{E}[\theta_i \theta_j] = 0$ với $i \ne j$. Phép thứ hai cho $\mathbb{E}[\theta_i^2] = \mathbb{E}[\theta_j^2]$, và tổng của $n$ số này là $\mathbb{E} \lvert \theta \rvert^2 = 1$. Vậy mỗi số là $\frac1n$.

(2), (3) Các tọa độ độc lập, có kỳ vọng $0$ và phương sai $1$.

(5) $\mathbb{E}[u_J u_J^{\mathsf T}] = \frac1N \sum u_i u_i^{\mathsf T} = \frac AN I_n$.

(4) Đây là (5) với $N = n$ và $A = 1$, vì $\sum e_i e_i^{\mathsf T} = I_n$.
:::

@fig:rvd-gallery cho thấy năm phân phối trong mặt phẳng. Trong số chiều $n$, hình lập phương có $2^n$ điểm, còn cơ sở chỉ có $n$ điểm.

::: figure fig:rvd-gallery {fig=p8-rvd-gallery width=1.0 panels=5}
Năm phân phối đẳng hướng trong mặt phẳng. Mỗi đường tròn nét đứt có bán kính $\sqrt2$. (a) Đường tròn bán kính $\sqrt2$. (b) Hình lập phương của các dấu. (c) Một mẫu Gauss với hai đường mức của mật độ. (d) Cơ sở nhân với $\sqrt2$. (e) Ba vectơ với các góc $120$ độ.
:::

Nếu $N > n$ trong (5) và không có $u_i$ nào bằng $0$ thì các $u_i$ không trực giao từng đôi. Nhưng khi áp dụng cho $x$, đồng nhất thức $\sum u_i u_i^{\mathsf T} = A I_n$ cho
$$ \sum_{i=1}^N \langle x, u_i \rangle \, u_i = A x , \qquad \sum_{i=1}^N \langle x, u_i \rangle^2 = A \lvert x \rvert^2 , $$ {#eq:rvd-frame}
nên các tích với những $u_i$ xác định $x$, giống như các tọa độ trong một cơ sở. Trong xử lý tín hiệu, một họ như vậy được gọi là một khung chặt. Khi $N > n$, các sai số trong các tích triệt tiêu nhau một phần, và thường có thể khôi phục một tích đã mất (@exr:rvd-frame).

::: example ex:rvd-triangle (Một tam giác đều)
Đặt $u_k = (\cos \frac{2\pi k}{3}, \sin \frac{2\pi k}{3})$ với $k = 0, 1, 2$, là các vectơ đơn vị của @fig:rvd-frame. Khi đó
$$ \sum_{k=0}^{2} u_k u_k^{\mathsf T} = \begin{pmatrix} 1 + \frac14 + \frac14 & 0 \\ 0 & 0 + \frac34 + \frac34 \end{pmatrix} = \frac32 \, I_2 . $$
Ở đây $N = 3$ và $A = \frac32$, nên $\sqrt2 \, u_J$ đẳng hướng. Trong trường hợp tổng quát, phép lấy vết cho $n A = \sum \lvert u_i \rvert^2$.
:::

::: figure fig:rvd-frame {fig=p8-rvd-frame width=0.9 panels=2}
(a) Ba vectơ đơn vị với các góc bằng nhau. (b) Vectơ $x = (1.2, 0.9)$ thu được từ ba tích của nó: các mũi tên $\frac23 \langle x, u_k \rangle u_k$, đặt nối tiếp nhau, kết thúc tại $x$.
:::

::: check chk:rvd-gallery
1. Trong năm phân phối, những phân phối nào có các tọa độ độc lập trong mọi số chiều?
2. Bốn vectơ $\pm e_1, \pm e_2$ trong mặt phẳng có thỏa mãn đồng nhất thức trong (5) không? Với $A$ nào?
3. Phân phối của $\theta$ với $n = 1$ là gì?
:::
