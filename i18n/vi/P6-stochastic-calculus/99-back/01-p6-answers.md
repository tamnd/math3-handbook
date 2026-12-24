---
title: Đáp án bài kiểm tra
source: content/P6-stochastic-calculus/99-back/01-p6-answers.md
source_hash: "aa72dae2"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:p6-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc ghi tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $\mathbb{E}[X \mid X + Y] = \frac{X + Y}{2}$. Sai số $X - \frac{X + Y}{2} = \frac{X - Y}{2}$ có bình phương trung bình $\frac12$. Cặp $(X - Y, X + Y)$ có phân phối Gauss với hiệp phương sai 0, nên $X - Y$ độc lập với $X + Y$, và phép chiếu lên không gian các hàm của $X + Y$ chính là phép chiếu lên không gian tuyến tính sinh bởi nó. (P3, các Mục 9.2 và 9.7.)
2. Gọi $S$ là bước ngẫu nhiên và $\tau$ là thời điểm dừng. Vì $S_n$ là một martingale và $\lvert S_{n \wedge \tau} \rvert \le 5$, phép dừng tùy chọn cho $5p - 3(1 - p) = 0$, nên $p = \frac38$. Vì $S_n^2 - n$ là một martingale, $\mathbb{E}[\tau] = \mathbb{E}[S_\tau^2] = 25 \cdot \frac38 + 9 \cdot \frac58 = 15$. (P3, các Mục 10.2 và 10.5.)
3. $\mathbb{E}[\xi_{n+1}] = 1$ và $\xi_{n+1}$ độc lập với $\xi_1, \ldots, \xi_n$, nên $\mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = M_n$. Hầu chắc chắn có một $\xi_k$ nào đó bằng 0, và khi đó $M_n = 0$ với mọi $n$ về sau, nên $M_n \to 0$. Vì $\mathbb{E}[M_n] = 1$ với mọi $n$ nhưng giới hạn có trung bình 0, sự hội tụ không xảy ra trong $L^1$, và martingale không khả tích đều. (P3, các Mục 11.3 và 11.4.)
4. $\operatorname{Var}(B_1 + B_2) = 1 + 2 + 2 \cdot 1 = 5$. Viết $B_2 = B_1 + (B_2 - B_1)$ với một số gia độc lập có phương sai 1: $\mathbb{E}[B_2^2 \mid \mathcal{F}_1] = B_1^2 + 1$. Cũng phép tính ấy cho thấy $B_t^2 - t$ là một martingale, nên $c = 1$. (P3, các Mục 13.2 và 13.6.)
5. $\operatorname{Var}(X_t) = t(1 - t)$ và $\operatorname{Cov}(X_s, X_t) = s - st - st + st = s(1 - t)$ với $s \le t$. Đó là cầu Brown từ 0 đến 0 trên $[0, 1]$. (P4, Mục 9.5.)
6. $\mathbb{E}\big[(B_t - B_s)^4\big] = 3(t - s)^2$. Định lý với các số mũ $4$ và $1 + 1$ cho một bản sửa đổi liên tục Hölder với mọi cấp nhỏ hơn $\frac14$. Mômen cấp $2m$ là $c_m (t - s)^m$, cho mọi cấp nhỏ hơn $\frac{m - 1}{2m}$, và do đó mọi cấp nhỏ hơn $\frac12$. (P4, Mục 10.3.)
7. $n$ bình phương độc lập với nhau, mỗi bình phương có trung bình $\frac1n$ và phương sai $\frac{2}{n^2}$, nên $\mathbb{E}[Q_n] = 1$ và $\operatorname{Var}(Q_n) = \frac2n$. Theo bất đẳng thức Chebyshev, $\mathbb{P}(\lvert Q_{2^j} - 1 \rvert > \varepsilon) \le \frac{2}{2^j \varepsilon^2}$, và tổng của các cận này theo $j$ là hữu hạn. Bổ đề Borel-Cantelli cho giới hạn hầu chắc chắn. (P4, Mục 11.8.)
8. $\mathbb{P}(B_\tau = 2) = \frac13$ từ martingale $B_t$, và $\mathbb{E}[\tau] = 1 \cdot 2 = 2$ từ martingale $B_t^2 - t$. Định lý dừng tùy chọn cho các martingale liên tục áp dụng được cho $\tau \wedge n$, rồi cho $n \to \infty$ bằng hội tụ bị chặn và hội tụ đơn điệu. (P4, Mục 12.4.)
9. $\mathbb{P}\big(\max_{0 \le s \le 1} B_s \ge 1\big) = 2\,\mathbb{P}(B_1 \ge 1) = 2\big(1 - \Phi(1)\big) \approx 0.3173$. (P4, Mục 12.6.)
10. Hàm $h(y) = 1/\lvert y \rvert$ điều hòa ở ngoài điểm 0 trong $\mathbb{R}^3$. Công thức Dynkin trên các vỏ cầu giữa hai bán kính 1 và $R$, với $R \to \infty$, cho xác suất $\frac{1}{\lvert x \rvert} = \frac12$. Với $f(y) = \lvert y \rvert^2$ và $\frac12 \Delta f = 3$, thời gian thoát trung bình khỏi hình cầu bán kính 3 là $\frac{9 - 4}{3} = \frac53$. (P4, Mục 12.7.)
11. Hình chiếu là $t - \frac16$, vì $t^2 - t + \frac16$ trực giao với $1$ và với $t$. Bình phương chuẩn của hiệu này là $\frac{1}{180}$. (N7, Mục 2.3.)
12. $g = \mathbf{1}_{[0, 1/2]}$, và chuẩn của $\varphi$ là $\lVert g \rVert = \frac{1}{\sqrt{2}}$. Đây là định lý Riesz-Fréchet. (N7, Mục 2.4.)
13. $\langle 1, e_k \rangle = \frac{\sqrt{2}\,(1 - \cos k\pi)}{k\pi}$, bằng $\frac{2\sqrt{2}}{k\pi}$ với $k$ lẻ và bằng 0 với $k$ chẵn. Đẳng thức Parseval cho $1 = \sum_{k \text{ lẻ}} \frac{8}{k^2\pi^2}$, nên $\sum_{k \text{ lẻ}} \frac{1}{k^2} = \frac{\pi^2}{8}$. (N7, các Mục 2.5 và 2.6.)
14. Tích phân là $e^{\theta^2/2}$, hàm sinh mômen của phân phối chuẩn tắc. Với $\lvert \theta \rvert \le a$, giá trị tuyệt đối của đạo hàm $x e^{\theta x}\varphi(x)$ của hàm dưới dấu tích phân không vượt quá $\lvert x \rvert e^{a\lvert x \rvert}\varphi(x)$, một hàm khả tích. Vậy định lý về đạo hàm của tích phân phụ thuộc tham số, vốn dựa trên hội tụ trội, cho đạo hàm $\int x e^{\theta x}\varphi(x)\,dx = \theta e^{\theta^2/2}$. (N6, các Mục 6.4 và 6.5.)
15. Một dãy con hội tụ về $f$ hầu chắc chắn, nhưng cả dãy thì không nhất thiết. Dãy máy chữ gồm các hàm chỉ thị của $[\frac{j}{2^k}, \frac{j+1}{2^k}]$, với $k = 0, 1, \ldots$ và $j = 0, \ldots, 2^k - 1$, có các chuẩn $L^2$ bằng $2^{-k/2} \to 0$, và mỗi $t$ thuộc vô hạn đoạn trong số đó và nằm ngoài vô hạn đoạn. (N6, Mục 8.5.)
