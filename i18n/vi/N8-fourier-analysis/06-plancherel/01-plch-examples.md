---
title: "Hai tích phân"
source: content/N8-fourier-analysis/06-plancherel/01-plch-examples.md
source_hash: "c955325e"
translator: agent
reviewed_by: ""
---

Chương 5 đã tính các biến đổi của hàm hộp $\chi = \mathbf{1}_{[-1/2, 1/2]}$ và của $e^{-|x|}$ (@ex:ftr-four).

Hàm hộp có $\hat \chi(\xi) = \frac{\sin \pi \xi}{\pi \xi}$. @sec:ftr-table viết hàm tam giác $\max(1 - |x|, 0)$ thành $\chi * \chi$ và áp dụng phép nghịch đảo Fourier tại $x = 0$. Kết quả là @eq:ftr-sinc-square, tức là
$$ \int_{-\infty}^{\infty} \Big( \frac{\sin \pi \xi}{\pi \xi} \Big)^2 d\xi = 1 = \int_{-\infty}^{\infty} \chi(x)^2 \, dx . $$ {#eq:plch-box}

Hàm $e^{-|x|}$ có biến đổi $\frac{2}{1 + 4\pi^2 \xi^2}$, và $\int e^{-2|x|} \, dx = 1$. Phép đổi biến $t = 2\pi \xi$, rồi $t = \tan u$, cho
$$ \int_{-\infty}^{\infty} \frac{4 \, d\xi}{(1 + 4\pi^2 \xi^2)^2} = \frac{2}{\pi} \int_{-\infty}^{\infty} \frac{dt}{(1 + t^2)^2} = \frac{2}{\pi} \int_{-\pi/2}^{\pi/2} \cos^2 u \, du = 1 . $$ {#eq:plch-exp}
Vậy $\int \frac{d\xi}{(1 + 4\pi^2 \xi^2)^2} = \frac14$. Trong cả hai ví dụ $\lVert \hat f \rVert_2 = \lVert f \rVert_2$. Với chuỗi Fourier đây là đẳng thức Parseval của Chương 3 (@thm:ltwo-parseval-fejer). Mục 6.2 chứng minh nó trên đường thẳng cho mọi hàm Schwartz.

## Một hàm thuộc $L^2$ nhưng không thuộc $L^1$

Cho $s(x) = \frac{\sin \pi x}{\pi x}$, với $s(0) = 1$. Vì $s(x)^2 \le \min(1, \frac{1}{\pi^2 x^2})$, hàm $s$ nằm trong $L^2(\mathbb{R})$, và $\int s^2 = 1$ theo @eq:plch-box. Nó không khả tích. Với $k \ge 1$ và $x \in [k, k+1]$ ta có $|s(x)| \ge \frac{|\sin \pi x|}{\pi (k + 1)}$, và $\int_k^{k+1} |\sin \pi x| \, dx = \frac{2}{\pi}$. Do đó
$$ \int_0^N |s(x)| \, dx \ge \frac{2}{\pi^2} \sum_{k=1}^{N-1} \frac{1}{k + 1} , $$
và chuỗi điều hòa phân kỳ. Bằng số, $\int_{-R}^{R} |s| = 2.1057$, $3.0389$ và $3.9721$ với $R = 10$, $100$ và $1000$. Mỗi thừa số $10$ trong $R$ cộng thêm khoảng $\frac{4}{\pi^2} \ln 10 = 0.9332$.

Vậy tích phân $\int s(x) e^{-2\pi i x \xi} \, dx$ không hội tụ tuyệt đối với bất kỳ $\xi$ nào, và @def:ftr-fourier-transform không định nghĩa biến đổi của $s$. Tuy vậy, @prop:ftr-dirichlet-integral đã nghịch đảo hàm hộp: các tích phân của $s(x) e^{2\pi i x \xi}$ trên $[-R, R]$ dần tới $\chi(\xi)$ với $|\xi| \ne \frac12$. Vì $s$ chẵn, điều tương tự đúng cho $e^{-2\pi i x \xi}$. Biến đổi của $s$ đáng lẽ phải là $\chi$.

Cho $s_R = s \, \mathbf{1}_{[-R, R]}$, một hàm khả tích. Phần lẻ của $s(x) e^{-2\pi i x \xi}$ có tích phân $0$, và $\sin \pi x \cos 2\pi x \xi = \frac12 \big( \sin \pi (1 + 2\xi) x + \sin \pi (1 - 2\xi) x \big)$. Với $\int_{-R}^{R} \frac{\sin \pi a x}{\pi x} \, dx = \frac{2}{\pi} \operatorname{Si}(\pi a R)$ cho $a$ thực, trong đó $\operatorname{Si}(y) = \int_0^y \frac{\sin t}{t} \, dt$ là hàm lẻ, ta được
$$ \hat s_R(\xi) = \frac{1}{\pi} \Big( \operatorname{Si}\big(\pi R (1 + 2\xi)\big) + \operatorname{Si}\big(\pi R (1 - 2\xi)\big) \Big) . $$ {#eq:plch-truncated}

Khi $R \to \infty$, $\operatorname{Si}(\pi R (1 \pm 2\xi))$ dần tới $\pm\frac{\pi}{2}$ hoặc $0$ theo tích phân Dirichlet, và $\hat s_R \to \chi$ tại mỗi $\xi \ne \pm\frac12$. Sự hội tụ không đều, như @fig:plch-truncation cho thấy: giống như với chuỗi Fourier trong Chương 2 (@thm:fejr-gibbs), đỉnh gần bước nhảy dần tới $\frac12 + \frac{1}{\pi} \operatorname{Si}(\pi) = 1.0895$, chứ không tới $1$. Khoảng cách trong $L^2$ tốt hơn. Tính từ @eq:plch-truncated, $\lVert \hat s_R - \chi \rVert_2 = 0.2237$, $0.1125$ và $0.0563$ với $R = 2$, $8$ và $32$. Mục 6.3 chứng tỏ rằng khoảng cách này bằng $\lVert s - s_R \rVert_2$, vốn dần tới $0$.

::: figure fig:plch-truncation {fig=n8-plch-truncation width=0.95}
Các biến đổi $\hat s_R$ của các hàm cắt $\frac{\sin \pi x}{\pi x}$ trên $[-R, R]$, với $R = 2$ và $R = 8$, cùng hàm hộp $\chi$ vẽ nét đứt. Gần $\xi = \pm \frac12$ chúng vượt quá hàm hộp; với $R = 8$ đỉnh là $1.0962$, tại $\xi = 0.4375$.
:::

## Kế hoạch của chương

Mục 6.2 chứng minh $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ cho các hàm Schwartz. Mục 6.3 mở rộng phép biến đổi lên $L^2(\mathbb{R}^n)$, nơi $s$ có biến đổi $\chi$. Các Mục 6.4 đến 6.7 bàn về các hàm Hermite, các tích, biến đổi Hilbert và $L^p$ với $p \ne 2$.

::: check chk:plch-examples
1. $e^{-|x|}$ có thuộc $L^1(\mathbb{R})$ và có thuộc $L^2(\mathbb{R})$ không? Còn $\frac{1}{1 + |x|}$?
2. Từ @eq:plch-truncated, tìm $\hat s_R(0)$ và giới hạn của nó khi $R \to \infty$.
3. Vì sao $\lVert \hat s_R - \chi \rVert_2$ với $R = 32$ gần bằng một nửa giá trị của nó với $R = 8$?
:::
