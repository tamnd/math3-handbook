---
title: "Bước nhảy trong hai cơ sở"
source: content/C6-signal-processing/09-sparse-representations/02-sprs-approximation.md
source_hash: "ff42dff4"
translator: agent
reviewed_by: ""
---

Nhiều tín hiệu trơn trừ tại một vài bước nhảy. Một hàng của một bức ảnh nhảy tại các cạnh của các vật thể. Ta so sánh tốc độ giảm của sai số trong cơ sở Haar và trong cơ sở Fourier.

Một xấp xỉ tốt nhất $f_k$ của $f \in L^2[0,1]$ trong một cơ sở trực chuẩn giữ $k$ hệ số có độ lớn lớn nhất, như trong @sec:sprs-opening. Hệ Haar là một cơ sở trực chuẩn của $L^2[0,1]$ (@prop:hilb-haar-complete). Hàm $\psi_{j,l}$ của nó có độ cao $2^{j/2}$ trên nửa bên trái của khoảng $[l 2^{-j}, (l+1) 2^{-j})$ và $-2^{j/2}$ trên nửa bên phải.

::: proposition prop:sprs-piecewise (Hàm có bước nhảy) {lean="none: the best k-term Haar approximation of a function with jumps needs the Haar basis of L^2 of the interval as an orthonormal basis, which Mathlib does not have"}
Cho $f : [0,1) \to \mathbb{R}$ có hữu hạn bước nhảy, và giả sử $f$ là hàm Lipschitz trên mỗi khoảng giữa chúng.

1. Có một hằng số $C$ sao cho xấp xỉ tốt nhất của $f$ bằng $k$ số hạng Haar có sai số không vượt quá $\frac Ck$ với mọi $k \ge 1$.
2. Mở rộng $f$ thành hàm tuần hoàn với chu kỳ $1$, và cho $s_1, \dots, s_r$ là độ cao của các bước nhảy trong một chu kỳ. Khi đó tổng $f_K$ của các số hạng Fourier có tần số $|n| \le K$ thỏa mãn
$$ K \, \lVert f - f_K \rVert^2 \longrightarrow \frac{1}{2\pi^2} \sum_{l=1}^{r} s_l^2 \quad (K \to \infty) . $$ {#eq:sprs-fourier-jump}
:::

Vậy khi có bước nhảy, sai số Fourier giảm như $K^{-1/2}$ và không nhanh hơn. Hàm tuần hoàn cũng nhảy tại $0$ khi các giá trị của $f$ ở hai đầu khác nhau.

::: proof
Phần 1. Cho $|f| \le M$, cho $L$ là một hằng số Lipschitz cho mọi đoạn, và cho $J$ là số bước nhảy bên trong $(0,1)$. Nếu không có bước nhảy nào trong khoảng của $\psi_{j,l}$, hãy so sánh mỗi điểm $t$ của nửa bên trái với $t + 2^{-j-1}$:
$$ |\langle \psi_{j,l}, f \rangle| \le 2^{j/2} \cdot 2^{-j-1} \cdot L \, 2^{-j-1} = \tfrac14 L \, 2^{-3j/2} . $$ {#eq:sprs-smooth-coefficient}
Nếu có một bước nhảy trong khoảng, ta chỉ có $|\langle \psi_{j,l}, f \rangle| \le M 2^{j/2} \cdot 2^{-j} = M 2^{-j/2}$. Điều này xảy ra với nhiều nhất $J$ khoảng ở mỗi mức $j$.

Bây giờ cho $n \ge 0$. Giữ hằng số và mọi số hạng của các mức $j < n$. Đó là $2^n$ số hạng. Với $n \le j < 2n$, giữ cả các số hạng mà khoảng của chúng chứa một bước nhảy, nhiều nhất $nJ \le 2^n J$ số hạng. Tổng bình phương của các hệ số còn lại không vượt quá
$$ \sum_{j \ge n} 2^j \cdot \tfrac{1}{16} L^2 2^{-3j} + \sum_{j \ge 2n} J M^2 2^{-j} = \big( \tfrac{1}{12} L^2 + 2 J M^2 \big) 4^{-n} . $$ {#eq:sprs-haar-tail}
Vậy $(1 + J) 2^n$ số hạng là đủ để sai số không vượt quá $C_1 2^{-n}$. Với $k \ge 1 + J$, chọn $n$ sao cho $(1 + J) 2^n \le k < (1 + J) 2^{n+1}$. Khi đó $2^{-n} < \frac{2(1+J)}{k}$. Với $k < 1 + J$, sai số không vượt quá $\lVert f \rVert \le M \le M\frac{1+J}{k}$.

Phần 2. Cho $t_1, \dots, t_r$ là vị trí của các bước nhảy trong một chu kỳ. Giữa chúng $f$ liên tục tuyệt đối (@def:ldiff-absolutely-continuous) với đạo hàm $f'$ bị chặn. Tích phân từng phần trên mỗi đoạn, ta được với $n \ne 0$
$$ \hat f(n) = \int_0^1 f(t) e^{-2\pi i n t} \, dt = \frac{1}{2\pi i n} \Big( P(n) + \widehat{f'}(n) \Big) , \qquad P(n) = \sum_{l=1}^{r} s_l e^{-2\pi i n t_l} . $$ {#eq:sprs-parts}
Ở đây $s_l$ là giá trị ở bên phải $t_l$ trừ đi giá trị ở bên trái. Theo bất đẳng thức Bessel, $\widehat{f'}(n) \to 0$, nên $|P(n) + \widehat{f'}(n)|^2 = |P(n)|^2 + o(1)$. Trung bình của $|P(n)|^2$ trên $R$ số nguyên $n$ liên tiếp tiến đến $\sum_l s_l^2$ khi $R \to \infty$, vì các số hạng chéo $s_l s_m e^{-2\pi i n (t_l - t_m)}$ là các cấp số nhân có tổng bị chặn. Bằng phép tính tổng từng phần, ta có thể thay $|P(n)|^2$ bằng trung bình của nó trong tổng
$$ \lVert f - f_K \rVert^2 = \sum_{|n| > K} |\hat f(n)|^2 = \frac{1}{4\pi^2} \sum_{|n| > K} \frac{|P(n)|^2 + o(1)}{n^2} . $$
Vì $K \sum_{|n| > K} n^{-2} \to 2$, tích của $K$ và tổng này tiến đến $\frac{1}{2\pi^2} \sum_l s_l^2$.
:::

Một bước nhảy chạm vào một khoảng Haar ở mỗi mức, nên nó tốn một hệ số lớn cho mỗi mức. Các sóng sin trải ra trên cả đoạn, và bước nhảy ảnh hưởng đến tất cả chúng (@fig:sprs-jump).

::: example ex:sprs-step (Một bước nhảy trong hai cơ sở)
Cho $f = 1$ trên $[0, \frac13)$ và $f = 0$ trên $[\frac13, 1)$. Khi đó $\lVert f \rVert^2 = \frac13$, và số hạng hằng có hệ số $\frac13$. Ở mỗi mức $j$ có đúng một khoảng chứa $\frac13$. Bước nhảy chia khoảng này theo tỉ số $1 : 2$ hoặc $2 : 1$, vì $2^j \cdot \frac13$ có phần lẻ $\frac13$ hoặc $\frac23$. Trong cả hai trường hợp hệ số có độ lớn $2^{j/2} \cdot \frac13 2^{-j}$ và bình phương $\frac19 2^{-j}$. Vậy $k \ge 1$ số hạng tốt nhất là hằng số và các mức $0, \dots, k-2$, và $\lVert f - f_k \rVert^2 = \sum_{j \ge k - 1} \frac19 2^{-j} = \frac49 \, 2^{-k}$. Hàm này không có đoạn dốc nào, nên sai số giảm nhanh hơn $\frac1k$ nhiều. Với $k = 4, 8, 16$ bình phương của nó là $0.027778$, $0.0017361$ và $0.0000068$.

Trong cơ sở Fourier $|\hat f(n)|^2 = \frac{\sin^2(\pi n/3)}{\pi^2 n^2}$. Bình phương sai số với $|n| \le 4, 8, 16$, tức là với $9$, $17$ và $33$ số hạng, là $0.02275$, $0.01119$ và $0.00615$. Với hai bước nhảy có độ cao $1$, @eq:sprs-fourier-jump dự đoán $\frac{1}{\pi^2 K}$, và giá trị này là $0.00633$ với $K = 16$. Dùng các hệ số lớn nhất thay cho các tần số thấp nhất chỉ cải thiện hằng số, không cải thiện bậc: $17$ số hạng tốt nhất có bình phương sai số $0.00841$ thay cho $0.01119$.
:::

::: figure fig:sprs-jump {fig=c6-sprs-jump width=0.95}
Hàm có bước nhảy tại $\frac13$ với $8$ số hạng Haar (bên trái) và với $17$ số hạng Fourier (bên phải). Tổng Haar chỉ khác hàm này trên một khoảng có độ dài $\frac1{128}$.
:::

Với các đoạn trơn, bậc $\frac1k$ là bậc đúng. Hàm $f(t) = t$ cho dấu bằng trong @eq:sprs-smooth-coefficient với $L = 1$, và xấp xỉ tốt nhất của nó với $k = 2^n$ số hạng có sai số $\frac{1}{\sqrt{12} \, k}$. Cơ sở Haar không có đoạn dốc nào. Các sóng con có $p$ mômen triệt tiêu, như trong Chương 7, có các hệ số cỡ $2^{-j(p + 1/2)}$ ở nơi $f$ đủ trơn.

Trong một bức ảnh, một cạnh là một đường cong, và nó tốn nhiều hơn. Ở mức $j$ nó gặp khoảng $2^j$ hình vuông có cạnh $2^{-j}$, không phải một. Khi đó cùng cách đếm ấy cho sai số cỡ $k^{-1/2}$ với $k$ số hạng của một cơ sở Haar của hình vuông.

::: check chk:sprs-approximation
1. Những hệ số Haar nào của hàm có bước nhảy tại $\frac12$ khác $0$?
2. Một hàm có chu kỳ $1$ là hàm Lipschitz và không có bước nhảy. Phần 2 của @prop:sprs-piecewise nói gì?
3. Trong ví dụ mở đầu của chương, tín hiệu có các bước nhảy với độ cao $4.4$ và $5$ bên trong đoạn. Cơ sở Fourier còn thấy bước nhảy nào khác?
:::
