---
title: "Một bộ lọc biết học"
source: content/C6-signal-processing/04-filters/08-fltr-lms.md
source_hash: "f4c92f43"
translator: agent
reviewed_by: ""
---

Bộ lọc Wiener cần các hiệp phương sai. Trong một điện thoại có loa ngoài, ta không biết chúng. Giọng nói $x$ từ đầu dây bên kia phát ra từ loa, đi qua căn phòng và vào micrô dưới dạng một tiếng vọng. Ta biết $x$ và tín hiệu micrô $d$. Với các hệ số của căn phòng, ta có thể tính tiếng vọng và trừ nó đi. Ta để một bộ lọc học các hệ số đó.

## Mỗi mẫu một bước

Ở đây mọi số đều là số thực. Ta gom $L$ mẫu đầu vào cuối cùng vào cột $x_n = (x[n], x[n-1], \dots, x[n-L+1])^{\mathsf T}$. Một bộ lọc với các hệ số $h \in \mathbb{R}^L$ cho đầu ra $h^{\mathsf T} x_n$. Ta muốn làm cho $f(h) = \frac12\, \mathbb{E}\, (d[n] - h^{\mathsf T} x_n)^2$ nhỏ. Gradient của $f$ là $-\mathbb{E}\big[ (d[n] - h^{\mathsf T} x_n)\, x_n \big]$, và ta không tính được trung bình này. Hạ gradient ngẫu nhiên thay một trung bình bằng một mẫu (@def:sgd-method), ở đây là mẫu hiện tại.

::: definition def:fltr-lms (Thuật toán bình phương trung bình nhỏ nhất)
Cho $\mu > 0$ là bước, và cho $h_0 \in \mathbb{R}^L$. **Thuật toán bình phương trung bình nhỏ nhất**, hay thuật toán LMS, tính với $n = 0, 1, 2, \dots$
$$ e[n] = d[n] - h_n^{\mathsf T} x_n , \qquad h_{n+1} = h_n + \mu\, e[n]\, x_n . $$ {#eq:fltr-lms}
:::

::: lean def:fltr-lms
:::

::: algorithm alg:fltr-lms (Bộ lọc biết học)
**Đầu vào:** đầu vào $x$, tín hiệu mong muốn $d$, số $L$ các hệ số và bước $\mu$.

1. $h \leftarrow 0$
2. với mỗi thời điểm $n$: $e[n] \leftarrow d[n] - \sum_{k=0}^{L-1} h[k]\, x[n-k]$, với $x[n - k] = 0$ khi $n < k$
3. sau đó $h[k] \leftarrow h[k] + \mu\, e[n]\, x[n-k]$ với $0 \le k < L$

**Đầu ra:** các sai số $e$ và các hệ số cuối cùng $h$.
:::

Chương trình là `examples/C6/filters/lms.go`. Mỗi mẫu tốn $2L + 1$ phép nhân. Trong điện thoại, đầu ra là $e$.

## Bước có thể lớn đến đâu?

Phân tích sẽ gọn nếu các cặp $(x_n, d[n])$ độc lập với các $n$ khác nhau. Với một bộ lọc thực tế, điều này không đúng, vì $x_n$ và $x_{n+1}$ có chung $L - 1$ mẫu. Kết quả vẫn mô tả tốt các bước nhỏ.

::: proposition prop:fltr-lms-mean (Trung bình của các hệ số) {lean="none: the mean of the LMS taps needs the independence of the data from the past taps and the expectation of a recursion of random vectors, which has no short proof from Mathlib"}
Cho các cặp $(x_n, d[n])$, $n \ge 0$, độc lập và cùng phân phối, với các moment bậc hai hữu hạn. Cho $R = \mathbb{E}\, [x_n x_n^{\mathsf T}]$ xác định dương, và đặt $h^* = R^{-1}\, \mathbb{E}\, [d[n]\, x_n]$. Với một điểm bắt đầu cố định $h_0$, các hệ số của @eq:fltr-lms thỏa mãn
$$ \mathbb{E}\, h_n - h^* = (I - \mu R)^n\, (h_0 - h^*) . $$ {#eq:fltr-lms-mean}
Vậy $\mathbb{E}\, h_n \to h^*$ với mọi điểm bắt đầu $h_0$ khi và chỉ khi $0 < \mu < \frac{2}{\lambda_{\max}}$, trong đó $\lambda_{\max}$ là trị riêng lớn nhất của $R$.
:::

Theo @eq:fltr-wiener, vectơ $h^*$ là bộ lọc Wiener với các hệ số $0, \dots, L-1$.

::: proof
Viết bước này thành $h_{n+1} = h_n + \mu\, d[n]\, x_n - \mu\, x_n x_n^{\mathsf T} h_n$. Các hệ số $h_n$ chỉ phụ thuộc vào các cặp có chỉ số nhỏ hơn $n$, nên chúng độc lập với $(x_n, d[n])$. Bằng quy nạp, $\mathbb{E}\, \lVert h_n \rVert < \infty$, vì $\mathbb{E}\, \lVert x_n x_n^{\mathsf T} h_n \rVert \le \mathbb{E}\, \lVert x_n \rVert^2\, \mathbb{E}\, \lVert h_n \rVert$. Trung bình của một tích các biến độc lập là tích của các trung bình (@thm:expectation-product-independent). Vậy
$$ \mathbb{E}\, h_{n+1} = \mathbb{E}\, h_n + \mu R h^* - \mu R\, \mathbb{E}\, h_n , $$
và đây là $\mathbb{E}\, h_{n+1} - h^* = (I - \mu R)(\mathbb{E}\, h_n - h^*)$.

Ma trận đối xứng $R$ có một cơ sở trực chuẩn gồm các vectơ riêng (@thm:spectral-real). Theo hướng của một vectơ riêng với trị riêng $\lambda > 0$, sai số được nhân với $1 - \mu\lambda$ ở mỗi bước. Mọi lũy thừa này dần đến $0$ khi và chỉ khi $\lvert 1 - \mu\lambda \rvert < 1$ với mọi trị riêng, tức là $0 < \mu\lambda < 2$.
:::

Với bước nhỏ, hướng chậm nhất là hướng có trị riêng nhỏ nhất. Trị riêng lớn nhất không vượt quá vết, $\lambda_{\max} \le L\, \mathbb{E}\, x[n]^2$. Vậy $\mu < \frac{2}{L\, \mathbb{E}\, x[n]^2}$ là một lựa chọn an toàn cho trung bình, và nó chỉ cần công suất của đầu vào.

## Trung bình là chưa đủ

Một trung bình có thể dần đến $0$ trong khi chính các giá trị lại tăng. Ta tính bình phương trung bình cho đầu vào trắng có phân phối chuẩn, với tính độc lập của @prop:fltr-lms-mean. Các thành phần của $x_n$ là các biến chuẩn tắc độc lập, nên $R = I$. Cho $d[n] = h^{*\mathsf T} x_n + v[n]$ với nhiễu $v[n]$ có trung bình $0$ và phương sai $\sigma^2$, độc lập với mọi thứ khác. Đặt $u_n = h_n - h^*$. Khi đó $u_{n+1} = (I - \mu\, x_n x_n^{\mathsf T}) u_n + \mu\, v[n]\, x_n$. Với một vectơ cố định $u$, ta có $\mathbb{E}\, (x_n^{\mathsf T} u)^2 = \lVert u \rVert^2$ và $\mathbb{E}\, \lVert x_n \rVert^2 (x_n^{\mathsf T} u)^2 = (L + 2) \lVert u \rVert^2$. Với trung bình thứ hai, hãy quay các trục sao cho $u$ nằm dọc theo trục thứ nhất. Sau đó dùng $\mathbb{E}\, z^4 = 3$ với biến chuẩn tắc $z$ và $\mathbb{E}\, z^2 = 1$ với $L - 1$ thành phần còn lại. Kết hợp lại
$$ \mathbb{E}\, \lVert u_{n+1} \rVert^2 = \big( 1 - 2\mu + (L + 2)\, \mu^2 \big)\, \mathbb{E}\, \lVert u_n \rVert^2 + \mu^2 \sigma^2 L . $$ {#eq:fltr-lms-square}
Thừa số chỉ nhỏ hơn $1$ khi $0 < \mu < \frac{2}{L + 2}$. Với $L = 8$, số này là $0.2$, trong khi @prop:fltr-lms-mean cho phép mọi bước dưới $2$.

Với một bước dưới $\frac{2}{L+2}$, bình phương trung bình của khoảng cách dần đến điểm bất động của @eq:fltr-lms-square,
$$ \frac{\mu\, \sigma^2 L}{2 - (L + 2)\, \mu} . $$ {#eq:fltr-lms-floor}
Vậy khi có nhiễu, các hệ số không bao giờ đứng yên. Một bước nhỏ học chậm và kết thúc gần $h^*$, còn một bước lớn thì ngược lại.

::: pitfall pit:fltr-lms-mean (Sự hội tụ của trung bình)
Cận $\frac{2}{\lambda_{\max}}$ là một phát biểu về $\mathbb{E}\, h_n$. Với đầu vào ở trên và một bước nằm giữa $\frac{2}{L+2}$ và $2$, các hệ số của một lần chạy có thể bùng nổ. Hãy dùng một bước nhỏ hơn $\frac{2}{L\, \mathbb{E}\, x[n]^2}$ vài lần.
:::

::: example ex:fltr-echo (Khử một tiếng vọng trong 500 bước)
Căn phòng có đường vọng $h^* = (0, 0, 0.5, 0, 0, -0.25, 0, 0.125)$: ba lần phản xạ sau 2, 5 và 7 mẫu. Đầu vào là nhiễu trắng có phân phối chuẩn với phương sai $1$, và điểm bắt đầu là $h_0 = 0$, cách $h^*$ một khoảng $0.573$. Khi không có nhiễu nào khác, khoảng cách $\lVert h_n - h^* \rVert$ trong một lần chạy là

| Số bước | $\mu = 0.02$ | $\mu = 0.1$ | $\mu = 0.4$ |
| --- | --- | --- | --- |
| 50 | $0.223$ | $0.0120$ | $2.0 \cdot 10^4$ |
| 100 | $0.0642$ | $5.6 \cdot 10^{-4}$ | $1.1 \cdot 10^9$ |
| 200 | $0.00783$ | $7.8 \cdot 10^{-8}$ | |
| 500 | $1.6 \cdot 10^{-5}$ | dưới $10^{-15}$ | |

Với $\mu = 0.02$, trung bình của sai số co lại với thừa số $0.98^{500} = 4.1 \cdot 10^{-5}$, đến khoảng cách $2.3 \cdot 10^{-5}$. Bước $0.4$ nằm dưới cận cho trung bình, nhưng trên $0.2$, và lần chạy bùng nổ.

Bây giờ một người thứ hai nói vào micrô. Ta mô hình hóa giọng nói này bằng nhiễu với độ lệch chuẩn $\sigma = 0.1$. Theo @eq:fltr-lms-floor, khoảng cách ổn định ở gần $\sqrt{0.00089} = 0.030$ với $\mu = 0.02$ và ở gần $\sqrt{0.008} = 0.089$ với $\mu = 0.1$. Các lần chạy trong @fig:fltr-lms phù hợp với những con số này.
:::

::: figure fig:fltr-lms {fig=c6-fltr-lms width=1}
Khoảng cách từ các hệ số đến đường vọng trên thang lôgarit. (a) Không có nhiễu, với các bước $0.02$, $0.1$ và $0.4$. (b) Có nhiễu với độ lệch chuẩn $0.1$ trong micrô, với các bước $0.02$ và $0.1$.
:::

Bộ lọc biết học không cần thiết kế. Trong một căn phòng thay đổi, chính các bước này giúp các hệ số bám theo sự thay đổi.

::: check chk:fltr-lms
1. Cho $L = 1$, $x[n] = 1$ và $d[n] = 3$ với mọi $n$. Viết ra $h_n$ với $h_0 = 0$. Với $\mu$ nào thì nó dần đến $3$, và $\mu$ nào là nhanh nhất?
2. Đầu vào to gấp đôi. Bạn phải thay đổi $\mu$ thế nào?
3. Vì sao bộ lọc biết học thất bại với đầu vào $x = 0$? Giả thiết nào của @prop:fltr-lms-mean bị vi phạm?
:::
