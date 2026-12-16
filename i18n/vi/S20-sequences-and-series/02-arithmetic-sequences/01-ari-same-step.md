---
title: "Các dãy số có cùng một bước"
source: content/S20-sequences-and-series/02-arithmetic-sequences/01-ari-same-step.md
source_hash: "545dff46"
translator: agent
reviewed_by: ""
---

Hãy nhìn bốn dãy số sau và các hiệu giữa hai số hạng liền nhau của chúng.

| dãy số | các hiệu |
|---|---|
| $3, 7, 11, 15, 19, \dots$ | $4, 4, 4, 4, \dots$ |
| $50, 45, 40, 35, \dots$ | $-5, -5, -5, \dots$ |
| $6, 6, 6, 6, \dots$ | $0, 0, 0, \dots$ |
| $1, 4, 9, 16, \dots$ | $3, 5, 7, \dots$ |

Trong ba dãy đầu, mỗi số hạng bằng số hạng đứng trước cộng với một số cố định: cộng 4, cộng $-5$, cộng 0. Các số chính phương ở hàng cuối không có tính chất này. Các hiệu của chúng tăng dần, như @fig:ari-hops cho thấy.

::: figure fig:ari-hops {fig=s20-ari-hops width=0.95}
Hai dãy số dưới dạng các bước nhảy trên trục số. (a) Dãy $3, 7, 11, 15, 19$ mỗi lần nhảy cùng một bước bằng 4. (b) Các số chính phương $1, 4, 9, 16$ nhảy các bước 3, 5 và 7.
:::

## Định nghĩa

::: definition def:ari-sequence (Cấp số cộng)
Một dãy số $a_1, a_2, a_3, \dots$ là một **cấp số cộng** nếu có một số $d$ sao cho
$$ a_{n+1} = a_n + d \quad \text{với mọi } n \ge 1. $$
Số $d$ là **công sai** của dãy số.
:::

Ở S8, bạn đã gọi “cộng $d$” là một [[step-rule|quy tắc bước]]. Một cấp số cộng là một dãy số có quy tắc bước “cộng $d$”, trong đó $d$ như nhau ở mọi bước. Nó được xác định bởi hai số: số hạng đầu $a_1$, cho biết ta bắt đầu từ đâu, và công sai $d$, cho biết ta di chuyển thế nào. Công sai là $d = a_{n+1} - a_n$ với $n$ bất kỳ, nên nó có thể dương, âm hoặc bằng 0.

Theo ngôn ngữ của Chương 1, một dãy số là cấp số cộng khi và chỉ khi dãy hiệu của nó là dãy không đổi. Điều này cho ta một phép thử: tính các hiệu, và kiểm tra rằng chúng đều bằng cùng một số. Một phép thử với vài số hạng chỉ có thể cho thấy một dãy số không phải là cấp số cộng. Để chứng tỏ nó là cấp số cộng, ta phải biết một quy tắc cho mọi số hạng.

::: example ex:ari-tests (Bốn phép thử)
Dãy số nào sau đây là cấp số cộng?

(a) $2, 5, 8, 11, 14, \dots$ với $a_n = 3n - 1$. (b) $\frac12, \frac56, \frac76, \frac32, \dots$ với $a_n = \frac{2n + 1}{6}$. (c) $1, 2, 4, 8, \dots$ với $a_n = 2^{n-1}$. (d) $10, 7.5, 5, 2.5, \dots$ với $a_n = 12.5 - 2.5n$.

(a) $a_{n+1} - a_n = 3(n + 1) - 1 - (3n - 1) = 3$ với mọi $n$. Đây là cấp số cộng với $d = 3$.

(b) $a_{n+1} - a_n = \frac{2n + 3}{6} - \frac{2n + 1}{6} = \frac26 = \frac13$. Đây là cấp số cộng với $d = \frac13$.

(c) Các hiệu là $1, 2, 4, \dots$, nên $a_2 - a_1 = 1$ và $a_3 - a_2 = 2$. Hai hiệu này không bằng nhau, nên dãy số không phải là cấp số cộng. Nó là một cấp số nhân, chủ đề của Chương 4.

(d) $a_{n+1} - a_n = -2.5$. Đây là cấp số cộng với $d = -2.5$.
:::

Trong (a), (b) và (d), ta không so sánh vài hiệu. Ta đã tính $a_{n+1} - a_n$ với chữ $n$, nên kết quả đúng với mọi $n$.

::: pitfall pit:ari-few-terms (Vài hiệu bằng nhau không chứng minh được gì)
Dãy số $a_n = n + (n - 1)(n - 2)(n - 3)(n - 4)$ bắt đầu bằng $1, 2, 3, 4$, với các hiệu $1, 1, 1$. Nhưng $a_5 = 5 + 4 \cdot 3 \cdot 2 \cdot 1 = 29$. Chương 1 đã cho thấy một đoạn đầu hữu hạn có thể tiếp tục theo nhiều cách. “Dãy số là cấp số cộng” là một khẳng định về mọi số hạng của nó. Một bảng các số hạng không chứng minh được điều đó, nhưng một công thức cho $a_{n+1} - a_n$ thì chứng minh được.
:::

## Các mẫu hình có cùng một bước

Nhiều mẫu hình tăng dần ở S8 là các cấp số cộng. @fig:ari-houses cho thấy các dãy nhà xếp bằng que diêm.

::: figure fig:ari-houses {fig=s20-ari-houses width=1}
Các dãy gồm 1, 2, 3 và 4 ngôi nhà xếp bằng que diêm. Hai nhà cạnh nhau chung một bức tường, nên mỗi nhà mới thêm 5 que diêm: một que sàn, một que trần, một que tường và hai que cho mái.
:::

::: example ex:ari-houses (Những ngôi nhà que diêm)
Một dãy $n$ ngôi nhà cần bao nhiêu que diêm?

Ngôi nhà đầu tiên cần 6 que diêm: 4 que cho hình vuông và 2 que cho mái. Mỗi nhà mới chung một bức tường với nhà trước nó, nên nó thêm $6 - 1 = 5$ que diêm. Các số đếm $6, 11, 16, 21, \dots$ là một cấp số cộng với $a_1 = 6$ và $d = 5$. Ở mục sau, ta chứng minh rằng số hạng thứ $n$ của nó là $5n + 1$. Một dãy 40 ngôi nhà cần 201 que diêm.
:::

Các cấp số cộng mới được tạo ra từ các cấp số cộng cũ bằng phép cộng và bằng phép nhân với một số.

::: proposition prop:ari-combine (Tổng và bội)
Cho $a_1, a_2, \dots$ là một cấp số cộng với công sai $d$, và $b_1, b_2, \dots$ là một cấp số cộng với công sai $e$. Cho $c$ là một số. Khi đó dãy $a_n + b_n$ là cấp số cộng với công sai $d + e$, và dãy $c \, a_n$ là cấp số cộng với công sai $cd$.
:::

::: proof
Với mọi $n \ge 1$,
$$ (a_{n+1} + b_{n+1}) - (a_n + b_n) = (a_{n+1} - a_n) + (b_{n+1} - b_n) = d + e, $$
và $c \, a_{n+1} - c \, a_n = c(a_{n+1} - a_n) = cd$. Cả hai hiệu đều như nhau với mọi $n$.
:::

Ví dụ, các số tự nhiên $1, 2, 3, \dots$ là một cấp số cộng với $d = 1$. Nhân với 2, chúng cho các số chẵn $2, 4, 6, \dots$, và các số lẻ $1, 3, 5, \dots$ là các số chẵn cộng với dãy không đổi $-1, -1, -1, \dots$. Các số chia cho 5 dư 2 là $2, 7, 12, 17, \dots$, với $d = 5$.

::: check chk:ari-same-step
1. Dãy nào sau đây là cấp số cộng? Hãy cho $d$ nếu có. (a) $9, 13, 17, 21, \dots$ với $a_n = 4n + 5$; (b) $1, -1, 1, -1, \dots$ với $a_n = (-1)^{n+1}$; (c) $0.2, 0.5, 0.8, 1.1, \dots$ với $a_n = 0.3n - 0.1$.
2. Viết năm số hạng đầu của cấp số cộng có $a_1 = 4$ và $d = -3$.
3. Một dãy số bắt đầu bằng $5, 10, 15$. Số hạng tiếp theo của nó có nhất thiết là 20 không? Hãy giải thích.
4. Dùng @prop:ari-combine: nếu $a_n$ là cấp số cộng với $d = 3$, thì công sai của $5 - 2a_n$ là bao nhiêu?
:::
