---
title: "Bổ đề Wiener"
source: content/N7-functional-analysis/11-banach-algebras/01-gelf-examples.md
source_hash: "0d7fb77b"
translator: agent
reviewed_by: ""
---

Mục này đặt ra câu hỏi ở phần mở đầu. Mục định nghĩa đại số các chuỗi Fourier hội tụ tuyệt đối, tính bằng tay một nghịch đảo trong đó, và phác thảo cách phần còn lại của chương trả lời câu hỏi trong trường hợp tổng quát.

## Đại số Wiener

Cho $c = (c_n)_{n \in \mathbb{Z}}$ là một dãy với $\sum_n |c_n| < \infty$. Chuỗi $f(t) = \sum_n c_n e^{i n t}$ hội tụ đều trên $\mathbb{R}$, vì $|c_n e^{i n t}| = |c_n|$. Vậy $f$ liên tục và tuần hoàn với chu kỳ $2 \pi$. Lấy tích phân từng số hạng:
$$ \frac{1}{2 \pi} \int_0^{2 \pi} f(t) \, e^{-i k t} \, dt = c_k \qquad (k \in \mathbb{Z}) . $$
Vậy $f$ xác định các hệ số của nó, và đó là các [[fourier-coefficient|hệ số Fourier]] của nó. Đại số $W$ gồm các hàm $f$ như vậy, với chuẩn $\lVert f \rVert_W = \sum_n |c_n|$, được gọi là **đại số Wiener**. Vì $|f(t)| \le \sum_n |c_n|$, chuẩn cực đại thỏa mãn $\lVert f \rVert_\infty \le \lVert f \rVert_W$.

Mỗi [[trigonometric-polynomial|đa thức lượng giác]] đều nằm trong $W$. Mỗi hàm liên tục tuần hoàn chu kỳ $2 \pi$ có đạo hàm liên tục cũng vậy, nhưng ta không cần điều này. Hàm $f(t) = \sum_{n \ge 1} n^{-2} \cos (n t)$ nằm trong $W$, với $\lVert f \rVert_W = 2 \sum_{n \ge 1} \frac{1}{2 n^2} = \frac{\pi^2}{6}$.

## Tích

Cho $f = \sum_k a_k e^{i k t}$ và $g = \sum_m b_m e^{i m t}$ nằm trong $W$. Chuỗi kép $\sum_{k, m} a_k b_m e^{i (k + m) t}$ hội tụ tuyệt đối, nên ta có thể nhóm các số hạng của nó theo $n = k + m$:
$$ f(t) g(t) = \sum_n d_n e^{i n t} , \qquad d_n = \sum_k a_k b_{n - k} . $$ {#eq:gelf-product}
Ở đây $\sum_n |d_n| \le \sum_n \sum_k |a_k| |b_{n - k}| = \sum_k |a_k| \sum_m |b_m|$. Vậy $f g \in W$ và
$$ \lVert f g \rVert_W \le \lVert f \rVert_W \, \lVert g \rVert_W . $$
Dãy $d$ là tích chập của các dãy $a$ và $b$. Vậy $W$ đóng với phép nhân, với một chuẩn tương thích với phép nhân. Đây là cấu trúc mà Mục 11.2 gọi là một đại số Banach.

## Bổ đề

Nếu $f \in W$ có một không điểm, thì $1/f$ thậm chí không xác định. Nếu $f$ không có không điểm, thì $1/f$ liên tục và tuần hoàn với chu kỳ $2 \pi$. Khẳng định rằng khi đó $1/f$ nằm trong $W$ được gọi là **bổ đề Wiener**. Điều này không hiển nhiên: một hàm liên tục tuần hoàn chu kỳ $2 \pi$ không nhất thiết nằm trong $W$, và công thức cho các hệ số của $1/f$ không cho cận nào cho tổng của chúng.

Wiener chứng minh bổ đề này năm 1932 [@wiener1932]. Trước hết ông chỉ ra rằng gần mỗi điểm, $1/f$ trùng với một hàm của $W$. Sau đó ông ghép các mảnh địa phương này lại bằng một phân hoạch đơn vị, và ông phải kiểm soát chuẩn $\lVert \cdot \rVert_W$ của mỗi mảnh. Mục 11.4 chứng minh bổ đề trong vài dòng, thành @thm:gelf-wiener.

## Một ví dụ

Cho $f(t) = 2 + \cos t$, nên $f$ có các hệ số $c_0 = 2$ và $c_{\pm 1} = \frac12$, và $1 \le f \le 3$. Đặt $z = e^{i t}$ và $r = 2 - \sqrt3 \approx 0.267949$. Vì $r + 1/r = 4$,
$$ 2 + \cos t = \frac{z^2 + 4 z + 1}{2 z} = \frac{(z + r)(z + 1/r)}{2 z} . $$
Phân tích thành phân thức đơn giản, với $1/r - r = 2 \sqrt3$, cho
$$ \frac{1}{2 + \cos t} = \frac{1}{\sqrt3} \Big( \frac{1}{1 + r z} - \frac{r}{z + r} \Big) . $$
Trên đường tròn $|z| = 1$, ta có $|r z| < 1$ và $|r / z| < 1$, nên cả hai số hạng đều là chuỗi hình học:
$$ \frac{1}{1 + r z} = \sum_{n \ge 0} (-r)^n z^n , \qquad - \frac{r}{z + r} = - \frac{r / z}{1 + r / z} = \sum_{n \ge 1} (-r)^n z^{-n} . $$
Do đó
$$ \frac{1}{2 + \cos t} = \frac{1}{\sqrt3} \sum_{n \in \mathbb{Z}} (-r)^{|n|} e^{i n t} . $$ {#eq:gelf-two-plus-cos}
Các hệ số là $\frac{1}{\sqrt3} \approx 0.577350$, $-\frac{r}{\sqrt3} \approx -0.154701$, $\frac{r^2}{\sqrt3} \approx 0.041452$, và cứ thế, với công bội $-r$. Đây là đường thẳng của @fig:gelf-opening. Tổng các môđun của chúng là
$$ \Big\lVert \frac{1}{f} \Big\rVert_W = \frac{1}{\sqrt3} \Big( 1 + \frac{2 r}{1 - r} \Big) = \frac{1}{\sqrt3} \cdot \frac{1 + r}{1 - r} = 1 , $$
vì $(1 + r)/(1 - r) = (3 - \sqrt3)/(\sqrt3 - 1) = \sqrt3$. Các dấu đan xen nhau, nên tổng này là giá trị của $1/f$ tại $t = \pi$, giá trị lớn nhất của nó.

Sự giảm theo cấp số nhân đến từ các không điểm $-r$ và $-1/r$ của $z^2 + 4 z + 1$. Chúng nằm ngoài đường tròn đơn vị, cách đường tròn một khoảng $1 - r$ ở phía trong và $1/r - 1$ ở phía ngoài. Một hàm có các không điểm gần đường tròn hơn sẽ cho một sự giảm chậm hơn.

## Kế hoạch của chương

Phép tính trên dùng dạng đặc biệt của $f$. Với một $f \in W$ tổng quát, không có phân thức đơn giản nào, và các hệ số của $1/f$ không có công thức. Chứng minh của Gelfand chỉ dùng đại số $W$ và chuẩn của nó. Mục 11.2 định nghĩa các đại số Banach và mở rộng phổ của Chương 8 cho chúng. Mục 11.3 nghiên cứu các đặc trưng, tức các ánh xạ tuyến tính khác không $\varphi$ với $\varphi(a b) = \varphi(a) \varphi(b)$. Mục 11.4 biến mỗi phần tử thành một hàm trên không gian các đặc trưng và chứng minh bổ đề Wiener. Các Mục 11.5 và 11.6 thêm một phép đối hợp, và áp dụng lý thuyết cho các toán tử chuẩn tắc trên một không gian Hilbert.

::: check chk:gelf-examples
1. Tìm các hệ số của $\cos^2 t$ và chuẩn của nó trong $W$.
2. Tìm một $f \in W$ với $\lVert f \rVert_\infty < \lVert f \rVert_W$.
3. Dùng @eq:gelf-two-plus-cos để tìm $\frac{1}{2 \pi} \int_0^{2 \pi} \frac{dt}{2 + \cos t}$.
:::
