---
title: Tích chập
source: content/C1-numerical-analysis/05-trigonometric-fft/04-tgi-convolution.md
source_hash: "3a4c74da"
translator: agent
reviewed_by: ""
---

Nhân $a(x) = 1 + 2x + 3x^2$ với $b(x) = 4 + 5x$. Hệ số của $x^{j}$ trong tích là $\sum_m a_m b_{j - m}$, một tổng trên mọi cách viết $j$ thành $m + (j - m)$:
$$ (1 + 2x + 3x^2)(4 + 5x) = 4 + 13x + 22x^2 + 15x^3 . $$
Với nhân $b = (\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$, cùng tổng đó là một trung bình trượt của một tín hiệu $a$. Nó là tích chập của $a$ và $b$. Với các danh sách độ dài $L$ và $M$, nó có độ dài $L + M - 1$ và tốn $LM$ phép nhân. Mục này tính nó bằng ba FFT.

## Tích chập vòng

Phép biến đổi coi đầu vào của nó là tuần hoàn, nên đối tác tự nhiên của nó là một dạng tuần hoàn của tổng trên.

::: definition def:tgi-circular-convolution (Tích chập vòng)
**Tích chập vòng** của $a, b \in \mathbb{C}^{N}$ là vectơ $a \circledast b \in \mathbb{C}^{N}$ với các phần tử
$$ (a \circledast b)_j = \sum_{m = 0}^{N - 1} a_m \, b_{(j - m) \bmod N}, \qquad j = 0, \dots, N - 1 . $$
:::

::: lean def:tgi-circular-convolution
:::

Chỉ số của $b$ quay vòng qua cuối vectơ. Với $N = 4$, $(a \circledast b)_0 = a_0 b_0 + a_1 b_3 + a_2 b_2 + a_3 b_1$. Phép nhân này giao hoán, vì phép thế $m \mapsto j - m$ đổi vai trò của $a$ và $b$. Ở dạng ma trận, $a \circledast b = C b$, trong đó $C$ là ma trận tuần hoàn có cột $m$ là $a$ dịch vòng xuống $m$ vị trí.

Ta viết $\hat{a}$ cho biến đổi không chuẩn hóa của $a$, như trong @eq:tgi-coefficients.

::: theorem thm:tgi-convolution (Định lý tích chập)
Với $a, b \in \mathbb{C}^{N}$, biến đổi của tích chập vòng là tích từng phần tử của các biến đổi:
$$ \widehat{a \circledast b}_k = \hat{a}_k \, \hat{b}_k, \qquad k = 0, \dots, N - 1 . $$ {#eq:tgi-convolution}
:::

::: proof
Đặt $l = (j - m) \bmod N$. Khi $j$ chạy qua $0, \dots, N - 1$ với $m$ cố định thì $l$ cũng vậy, và $\omega^{-jk} = \omega^{-mk} \omega^{-lk}$ vì $j \equiv m + l \pmod N$. Vậy
$$ \widehat{a \circledast b}_k = \sum_{j} \sum_{m} a_m b_{(j - m) \bmod N} \, \omega^{-jk} = \sum_{m} a_m \omega^{-mk} \sum_{l} b_l \, \omega^{-lk} = \hat{a}_k \hat{b}_k . $$
:::

::: lean thm:tgi-convolution
:::

Kết quả này là **định lý tích chập**. Cùng với @prop:tgi-inverse, nó cho một thuật toán: biến đổi $a$ và $b$, nhân các biến đổi theo từng phần tử, rồi biến đổi ngược lại. Với $N = 2^{p}$, đó là ba FFT và $N$ tích, khoảng $\frac{3}{2} N \log_2 N + N$ phép nhân phức so với $N^{2}$ cho tổng. Theo ngôn ngữ ma trận, cơ sở Fourier chéo hóa mọi ma trận tuần hoàn, và $\hat{a}$ liệt kê các trị riêng của nó.

## Tích chập tuyến tính bằng phép đệm số không

Tích đa thức là một tích chập tuyến tính, không có quay vòng. Tích chập vòng trộn phần cuối của kết quả vào phần đầu. @fig:tgi-convolution cho thấy cả hai với một tín hiệu 16 mẫu và trung bình trượt.

::: figure fig:tgi-convolution {fig=c1-tgi-convolution width=0.95}
(a) Một tín hiệu $a$ độ dài 16, với $a_j = 1$ khi $j = 10, \dots, 15$, và nhân $b = (\frac{1}{4}, \frac{1}{4}, \frac{1}{4}, \frac{1}{4})$ (màu nhấn). (b) Tích chập vòng độ dài 16: ba giá trị cuối của tín hiệu đã làm trơn, $\frac{3}{4}, \frac{1}{2}, \frac{1}{4}$, đã quay vòng về $j = 0, 1, 2$. (c) Tích chập tuyến tính độ dài 19, tính bằng cách đệm số không đến độ dài 32: các giá trị đó đứng tại $j = 16, 17, 18$.
:::

Cách khắc phục là làm cho các vectơ đủ dài để không có gì chạm đến phần cuối.

::: proposition prop:tgi-zero-padding (Đệm số không)
Cho $a$ có độ dài $L$ và $b$ có độ dài $M$, và cho $N \ge L + M - 1$. Mở rộng cả hai bằng các số không đến độ dài $N$; đây là phép **đệm số không**. Khi đó $L + M - 1$ phần tử đầu tiên của tích chập vòng của các vectơ đã đệm là tích chập tuyến tính $\sum_m a_m b_{j - m}$ của $a$ và $b$, và các phần tử còn lại bằng không.
:::

::: proof
Cố định $j$ với $0 \le j \le N - 1$. Một số hạng $a_m b_{(j - m) \bmod N}$ với $m \ge L$ bằng không. Với $m < L$ và $m > j$, chỉ số $(j - m) \bmod N = N + j - m$ ít nhất là $N - L + 1 \ge M$, nên $b$ đã đệm bằng không ở đó. Các số hạng còn lại có $0 \le j - m$, không có quay vòng, và chúng là các số hạng của tích chập tuyến tính. Với $j \ge L + M - 1$, mỗi số hạng đó có $j - m \ge M$, nên tất cả đều triệt tiêu.
:::

::: lean prop:tgi-zero-padding
:::

Hàm Go đệm đến lũy thừa nhỏ nhất của 2 mà ít nhất bằng $L + M - 1$ rồi gọi tích chập vòng:

```go file=examples/C1/fourier/fourier.go region=convolve
m := len(a) + len(b) - 1
n := 1
for n < m {
    n *= 2 // the padded length: a power of 2 that is at least m
}
pa, pb := make([]float64, n), make([]float64, n)
copy(pa, a)
copy(pb, b)
return Circular(pa, pb)[:m]
```

Với hai danh sách độ dài 1000, tổng cần $10^{6}$ phép nhân, còn cách dùng FFT cần khoảng $3.6 \cdot 10^{4}$. Với một nhân có 4 giá trị, tổng trực tiếp rẻ hơn.

## Số nguyên dài

Một số nguyên là một đa thức được tính giá trị tại cơ số của nó: $123 = 3 + 2 \cdot 10 + 1 \cdot 10^{2}$. Để nhân các số nguyên, lấy tích chập các chữ số của chúng, chữ số ít ý nghĩa nhất trước, rồi nhớ sang hàng trên. Với $123 \times 45$, tích chập của $(3, 2, 1)$ và $(5, 4)$ là $(15, 22, 13, 4)$. Nhớ từ trái sang cho các chữ số $5$, $22 + 1 = 23 \to 3$, $13 + 2 = 15 \to 5$ và $4 + 1 = 5$, nên $123 \times 45 = 5535$.

Hàm Go `Multiply` dùng các khối 3 chữ số thập phân, cơ số 1000, lấy tích chập các khối bằng FFT, làm tròn mỗi phần tử đến số nguyên gần nhất rồi nhớ sang hàng trên. Với các số có $n$ chữ số, phương pháp ở trường tốn $O(n^{2})$ tích chữ số, còn phương pháp FFT tốn $O(n \log n)$ phép toán dấu phẩy động. Phép thử của gói so sánh nó với gói `math/big` của Go với các số có đến 10,000 chữ số. Schönhage và Strassen [@schonhage1971] làm cho phương pháp trở nên chính xác bằng số học modulo $2^{K} + 1$ thay cho số phức, với chi phí $O(n \log n \log \log n)$ phép toán bit. Harvey và van der Hoeven [@harvey2021] đạt được $O(n \log n)$.

::: pitfall pit:tgi-convolution-rounding
FFT tính tích chập của các số nguyên trong dấu phẩy động, và phương pháp chỉ chính xác nếu mọi phần tử được làm tròn đến đúng số nguyên, tức là nếu sai số của nó dưới $\frac{1}{2}$. Các phần tử tăng như $n B^{2}$ với $n$ khối trong cơ số $B$, và sai số làm tròn của chúng tăng theo. Với hai số ngẫu nhiên có 10,000 chữ số trong cơ số 1000, mỗi số có $3334$ khối, các phần tử đạt khoảng $8 \cdot 10^{8}$ và các sai số đo được vào khoảng $2 \cdot 10^{-7}$. Trong cơ số $10^{6}$, cùng các số đó cho các phần tử gần $4 \cdot 10^{14}$ và sai số $0.14$, quá gần $\frac{1}{2}$, và các số dài hơn một chút làm cho phép làm tròn thất bại. Hãy kiểm tra độ lớn trước khi chọn cơ số.
:::

::: check chk:tgi-convolution
1. Tính $(1, 0, 0, 0) \circledast b$ và $(0, 1, 0, 0) \circledast b$ với $b = (b_0, b_1, b_2, b_3)$.
2. Biến đổi của $(1, 0, \dots, 0)$ là gì, và @eq:tgi-convolution nói gì về nó?
3. Hàm Go chọn $N$ nào cho các danh sách độ dài 100 và 29?
:::
