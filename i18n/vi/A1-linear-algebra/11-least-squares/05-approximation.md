---
title: Xấp xỉ hàm số
source: content/A1-linear-algebra/11-least-squares/05-approximation.md
source_hash: "95c51a50"
translator: agent
reviewed_by: ""
---

Một cảm biến ghi một tín hiệu tuần hoàn 32 lần trong mỗi chu kỳ. Bạn muốn mô tả tín hiệu bằng một vài sóng, gồm một hằng số cộng với một số số hạng $\cos jt$ và $\sin jt$, và muốn mô tả gần với 32 giá trị đo nhất. Đây là một bài toán bình phương tối thiểu với $2n + 1$ hệ số chưa biết. Ma trận của nó có một tính chất đặc biệt: các cột trực giao với nhau, nên hệ phương trình chuẩn có dạng đường chéo, và mỗi hệ số chỉ là một tích vô hướng.

## Các mẫu như những vectơ

Cố định một số tự nhiên $N \ge 3$ và $N$ thời điểm cách đều $t_k = 2\pi k/N$ với $k = 0, 1, \dots, N - 1$ trong một chu kỳ $[0, 2\pi)$. Một hàm số $f$ có chu kỳ $2\pi$ cho vectơ các mẫu của nó
$$ \mathbf{f} = (f(t_0), f(t_1), \dots, f(t_{N-1})) \quad\text{thuộc } \mathbb{R}^N . $$
Ký hiệu $\mathbf{c}_j$ và $\mathbf{s}_j$ là các vectơ mẫu của $\cos jt$ và $\sin jt$. Khi đó $\mathbf{c}_0 = \mathbf{1}$ là vectơ có mọi thành phần bằng 1. Một đa thức lượng giác
$$ p(t) = A_0 + \sum_{j=1}^{n} (A_j \cos jt + B_j \sin jt) $$
có vectơ mẫu $A_0\mathbf{c}_0 + \sum_j (A_j\mathbf{c}_j + B_j\mathbf{s}_j)$. Vậy $p$ tốt nhất theo nghĩa bình phương tối thiểu được cho bởi hình chiếu của $\mathbf{f}$ lên bao tuyến tính của $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \dots, \mathbf{c}_n, \mathbf{s}_n$. Ở Chương 10, các hàm số $1, \cos x, \sin x, \dots$ trực giao với nhau đối với một tích trong cho bởi tích phân (@ex:orth-orthonormal-lists). Các mẫu của chúng cũng trực giao với nhau, đối với tích vô hướng thông thường của $\mathbb{R}^N$.

Chứng minh dựa trên một sự kiện về các điểm cách đều nhau trên một đường tròn.

::: lemma lem:lsq-sum-zero (Tổng trên một vòng trọn)
Cho $m$ là một số tự nhiên với $0 < m < N$. Khi đó
$$ \sum_{k=0}^{N-1} \cos(m t_k) = 0 \qquad\text{và}\qquad \sum_{k=0}^{N-1} \sin(m t_k) = 0 . $$
:::

::: proof
Đặt $\mathbf{z}_k = (\cos m t_k, \sin m t_k)$, một điểm của đường tròn đơn vị ở góc $m t_k = 2\pi mk/N$, và đặt $\mathbf{S} = \mathbf{z}_0 + \dots + \mathbf{z}_{N-1}$. Phép quay $R$ một góc $\theta = 2\pi m/N$ đưa $\mathbf{z}_k$ tới $\mathbf{z}_{k+1}$, và đưa $\mathbf{z}_{N-1}$ tới điểm ở góc $2\pi m$, tức là $\mathbf{z}_0$. Vậy $R$ hoán vị các điểm, và $R\mathbf{S} = \mathbf{S}$, tức là $(R - I)\mathbf{S} = \mathbf{0}$. Ma trận $R - I$ có định thức $(\cos\theta - 1)^2 + \sin^2\theta = 2 - 2\cos\theta$. Định thức này khác 0, vì $0 < \theta < 2\pi$. Vậy $R - I$ khả nghịch, và $\mathbf{S} = \mathbf{0}$. Hai thành phần của $\mathbf{S}$ chính là hai tổng.
:::

::: lean lem:lsq-sum-zero
:::

Tổng các sin cũng bằng 0 khi $m = 0$, và khi $-N < m < 0$, vì $\sin(-x) = -\sin x$ và $\cos(-x) = \cos x$, tổng các côsin cũng bằng 0.

::: proposition prop:discrete-fourier (Các sin và côsin lấy mẫu trực giao với nhau)
Cho $N \ge 3$, và cho $j$ và $l$ là các số tự nhiên với $0 \le j, l < N/2$. Khi đó các vectơ $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \mathbf{c}_2, \mathbf{s}_2, \dots$ có chỉ số nhỏ hơn $N/2$ trực giao với nhau, và
$$ \mathbf{c}_0 \cdot \mathbf{c}_0 = N, \qquad \mathbf{c}_j \cdot \mathbf{c}_j = \mathbf{s}_j \cdot \mathbf{s}_j = \frac{N}{2} \quad (1 \le j < N/2) . $$
:::

::: proof
Các công thức biến tích thành tổng của lượng giác cho
$$ \begin{aligned} \mathbf{c}_j \cdot \mathbf{c}_l &= \tfrac12 \sum_k \bigl(\cos((j - l)t_k) + \cos((j + l)t_k)\bigr), \\ \mathbf{s}_j \cdot \mathbf{s}_l &= \tfrac12 \sum_k \bigl(\cos((j - l)t_k) - \cos((j + l)t_k)\bigr), \\ \mathbf{s}_j \cdot \mathbf{c}_l &= \tfrac12 \sum_k \bigl(\sin((j + l)t_k) + \sin((j - l)t_k)\bigr). \end{aligned} $$
Vì $j$ và $l$ nhỏ hơn $N/2$, các số $j + l$ và $j - l$ nằm thực sự giữa $-N$ và $N$. Theo @lem:lsq-sum-zero và nhận xét sau nó, mỗi tổng các sin bằng 0, nên $\mathbf{s}_j \cdot \mathbf{c}_l = 0$. Mỗi tổng các côsin bằng 0, trừ khi hệ số nhân với $t_k$ trong đó bằng 0, và khi đó tổng bằng $N$. Với $j \neq l$, cả $j - l$ lẫn $j + l$ đều khác 0, nên $\mathbf{c}_j \cdot \mathbf{c}_l = \mathbf{s}_j \cdot \mathbf{s}_l = 0$. Với $j = l \ge 1$, chỉ có $j - l$ bằng 0, và ta được $N/2$. Với $j = l = 0$, cả hai đều bằng 0, và $\mathbf{c}_0 \cdot \mathbf{c}_0 = N$.
:::

::: lean prop:discrete-fourier
:::

## Hệ số Fourier

::: definition def:fourier-coefficient (Hệ số Fourier)
Cho $\mathbf{f}$ là vectơ các mẫu của $f$ tại $N$ thời điểm $t_k$. Các **hệ số Fourier** rời rạc của nó là
$$ a_0 = \frac{1}{N}\,\mathbf{f} \cdot \mathbf{c}_0, \qquad a_j = \frac{2}{N}\,\mathbf{f} \cdot \mathbf{c}_j, \qquad b_j = \frac{2}{N}\,\mathbf{f} \cdot \mathbf{s}_j \qquad (1 \le j < N/2) . $$
:::

::: lean def:fourier-coefficient
:::

Vậy $a_0$ là trung bình của các mẫu. Mỗi hệ số chính là hệ số $(\mathbf{f} \cdot \mathbf{v})/(\mathbf{v} \cdot \mathbf{v})$ của hình chiếu của $\mathbf{f}$ lên đường thẳng đi qua một trong các vectơ trực giao $\mathbf{v}$.

::: theorem thm:lsq-best-trigonometric (Đa thức lượng giác tốt nhất)
Cho $1 \le n < N/2$. Trong mọi đa thức lượng giác $p$ có bậc không quá $n$, tổng bình phương $\sum_k (f(t_k) - p(t_k))^2$ nhỏ nhất với
$$ p(t) = a_0 + \sum_{j=1}^{n} (a_j \cos jt + b_j \sin jt) , $$
trong đó các hệ số là các hệ số Fourier của $\mathbf{f}$, và tổng nhỏ nhất bằng
$$ \lVert \mathbf{f} \rVert^2 - N a_0^2 - \frac{N}{2}\sum_{j=1}^{n} (a_j^2 + b_j^2) . $$
:::

::: proof
Vectơ mẫu của $p$ chạy khắp bao tuyến tính $W$ của $2n + 1$ vectơ $\mathbf{c}_0, \mathbf{c}_1, \mathbf{s}_1, \dots, \mathbf{c}_n, \mathbf{s}_n$, và theo @prop:discrete-fourier các vectơ này trực giao với nhau và khác không. Theo @prop:orth-projection-formula, áp dụng cho các vectơ này sau khi chia cho độ dài của chúng, hình chiếu của $\mathbf{f}$ lên $W$ là tổng các số hạng $\frac{\mathbf{f} \cdot \mathbf{v}}{\mathbf{v} \cdot \mathbf{v}}\,\mathbf{v}$, và các hệ số này là $a_0$, $a_j$ và $b_j$. Theo @thm:best-approximation, hình chiếu $\mathbf{p}$ là điểm của $W$ gần nhất. Vì $\mathbf{f} - \mathbf{p}$ trực giao với $\mathbf{p}$ nên $\lVert \mathbf{f} - \mathbf{p} \rVert^2 = \lVert \mathbf{f} \rVert^2 - \lVert \mathbf{p} \rVert^2$, và $\lVert \mathbf{p} \rVert^2$ là tổng bình phương độ dài của các số hạng trực giao, tức là $N a_0^2 + \frac{N}{2}\sum (a_j^2 + b_j^2)$.
:::

::: lean thm:lsq-best-trigonometric
:::

Các cột của ma trận bình phương tối thiểu trực giao với nhau, nên $A^{\mathsf T}A$ là ma trận đường chéo, và giải hệ phương trình chuẩn chỉ cần một phép chia cho mỗi ẩn. Còn một lợi ích thứ hai. Khi bạn thêm các số hạng bậc $n + 1$, các hệ số có bậc không quá $n$ vẫn giữ nguyên. Với các cột không trực giao, chẳng hạn các lũy thừa $1, t, t^2, \dots$ của @sec:fitting, mỗi cột mới làm thay đổi mọi hệ số cũ.

::: example ex:lsq-square-wave (Một sóng vuông)
Cho $f$ là sóng vuông nhận giá trị $1$ trên $(0, \pi)$, $-1$ trên $(\pi, 2\pi)$ và $0$ tại $0$ và $\pi$, và lấy $N = 32$. Khi đó $\lVert \mathbf{f} \rVert^2 = 30$, vì có hai mẫu bằng 0. Hàm số này lẻ, $f(-t) = -f(t)$, và các mẫu ghép thành từng cặp sao cho mỗi $a_j$ bằng 0. Nó cũng thỏa mãn $f(t + \pi) = -f(t)$, điều này làm cho mỗi $b_j$ với $j$ chẵn bằng 0. Các hệ số còn lại là
$$ b_1 = 1.269, \qquad b_3 = 0.412, \qquad b_5 = 0.234, \qquad b_7 = 0.152 . $$
Theo @thm:lsq-best-trigonometric, tổng bình phương sai số khi lấy các số hạng tới $\sin t$, tới $\sin 3t$ và tới $\sin 7t$ lần lượt là $30 - 16 b_1^2 = 4.23$, rồi $1.51$, rồi $0.27$. @fig:fourier-square-wave vẽ ba đa thức lượng giác đó.
:::

::: figure fig:fourier-square-wave {fig=a1-fourier-square-wave width=1}
Các đa thức lượng giác tốt nhất cho 32 mẫu của một sóng vuông, với các số hạng tới $\sin t$, tới $\sin 3t$ và tới $\sin 7t$. Các chấm là các mẫu. Tổng bình phương sai số tại các mẫu là $4.23$, $1.51$ và $0.27$.
:::

Hình ảnh đứng sau phép tính chính là hình ảnh ở phần mở đầu của chương này, trong $\mathbb{R}^{32}$ thay cho $\mathbb{R}^3$. Các vectơ $\mathbf{s}_1/4$ và $\mathbf{s}_3/4$ trực chuẩn và sinh ra một mặt phẳng. Hình chiếu của $\mathbf{f}$ lên mặt phẳng đó có các tọa độ $\mathbf{f} \cdot \mathbf{s}_1/4 = 4b_1 = 5.08$ và $4b_3 = 1.65$, và phần dư có độ dài $\sqrt{1.51} \approx 1.23$. Ba số này đặt $\mathbf{f}$ vào một không gian 3 chiều, như @fig:fourier-projection cho thấy.

::: figure fig:fourier-projection {fig=a1-fourier-projection width=0.7}
Sóng vuông đã lấy mẫu $\mathbf{f}$ trong $\mathbb{R}^{32}$, vẽ theo ba hướng $\mathbf{s}_1/4$, $\mathbf{s}_3/4$ và phần dư. Hình chiếu của nó lên mặt phẳng của $\sin t$ và $\sin 3t$ đã lấy mẫu là $5.08\,\mathbf{s}_1/4 + 1.65\,\mathbf{s}_3/4$, và phần dư trực giao với mặt phẳng.
:::

Khi $N$ tăng, các tổng trong các hệ số trở thành tích phân. Tổng $\frac{2}{N}\sum_k f(t_k)\sin(j t_k)$ bằng $\frac{1}{\pi}$ nhân với một tổng Riemann của $f(t)\sin jt$ với bước $2\pi/N$, nên với một hàm số có ít bước nhảy, nó dần tới $\frac{1}{\pi}\int_0^{2\pi} f(t)\sin jt\,dt$. Với sóng vuông, giới hạn này là $4/(\pi j)$, tức là $1.273$, $0.424$, $0.255$ và $0.182$ với $j = 1, 3, 5, 7$. Các hệ số trong ví dụ nhỏ hơn một chút. Các giới hạn này là các hệ số Fourier cổ điển, tức là các hệ số của hình chiếu trong không gian các hàm số với tích trong của @ex:orth-orthonormal-lists. Giải tích nghiên cứu các tổng vô hạn ở các tập sau.

::: pitfall pit:lsq-aliasing
Các mẫu không phân biệt được một sóng nhanh với một sóng chậm. Với $N = 4$, các mẫu của $\sin 3t$ tại $0, \tfrac{\pi}{2}, \pi, \tfrac{3\pi}{2}$ là $(0, -1, 0, 1)$, cũng là các mẫu của $-\sin t$. Tổng quát hơn, $\cos((N - j)t)$ và $\cos jt$ có cùng các mẫu. Đó là lý do @prop:discrete-fourier dừng ở dưới $j = N/2$. Tại $j = N/2$ với $N$ chẵn, vectơ $\mathbf{s}_{N/2}$ là $\mathbf{0}$, còn $\mathbf{c}_{N/2} = (1, -1, 1, \dots)$ có bình phương độ dài bằng $N$, chứ không phải $N/2$.
:::

::: check chk:approximation
1. Với $N = 4$, viết các vectơ $\mathbf{c}_0$, $\mathbf{c}_1$ và $\mathbf{s}_1$, và kiểm tra rằng chúng trực giao với nhau.
2. Tìm các hệ số Fourier rời rạc $a_0$, $a_1$ và $b_1$ của các mẫu $\mathbf{f} = (1, 2, 3, 2)$ với $N = 4$.
3. Vì sao các hệ số cũ giữ nguyên khi bạn thêm một số hạng $\cos(n + 1)t$?
:::
