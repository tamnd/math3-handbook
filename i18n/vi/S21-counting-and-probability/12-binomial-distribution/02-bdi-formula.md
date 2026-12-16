---
title: "Công thức nhị thức"
source: content/S21-counting-and-probability/12-binomial-distribution/02-bdi-formula.md
source_hash: "054595b2"
translator: agent
reviewed_by: ""
---

Trong 4 lần gieo một con xúc xắc, khả năng ra đúng 2 mặt 6 là bao nhiêu? Dãy $SFFS$ có xác suất $\frac{25}{1296}$, theo @ex:bdi-sequence. Nhưng hai mặt 6 có thể xuất hiện ở các vị trí khác, và mỗi cách chọn vị trí cho một dãy khác. Để tìm xác suất ra 2 mặt 6, ta đếm các dãy này.

## Đếm các dãy

Một dãy $n$ kết quả có $k$ lần thành công được xác định bởi tập $k$ vị trí của các lần thành công. Vậy số dãy như vậy là số tập con có $k$ phần tử của $n$ vị trí, tức là [[binomial-coefficient-school|hệ số nhị thức]] $\binom{n}{k}$ của @def:cmb-combination. @fig:bdi-sequences cho thấy 16 dãy với $n = 4$.

::: figure fig:bdi-sequences {fig=s21-bdi-sequences width=0.95}
16 dãy của 4 phép thử, xếp thành các cột theo số lần thành công $k$. Các cột có $\binom{4}{k} = 1, 4, 6, 4, 1$ dãy. Với một con xúc xắc và mặt 6 là thành công, mỗi dãy trong cột $k$ có xác suất $\left(\frac{1}{6}\right)^k \left(\frac{5}{6}\right)^{4-k}$. Hàng cuối cùng cho xác suất tổng cộng của mỗi cột.
:::

::: theorem thm:bdi-formula (Công thức nhị thức)
Gọi $X$ là số lần thành công trong $n$ phép thử Bernoulli với xác suất thành công $p$, và cho $q = 1 - p$. Khi đó với $k = 0, 1, \dots, n$,
$$ P(X = k) = \binom{n}{k} p^k q^{n-k}. $$
:::

::: proof
Biến cố $X = k$ là tập các dãy có $k$ lần thành công. Có $\binom{n}{k}$ dãy như vậy, và các dãy khác nhau là các kết quả khác nhau, nên các biến cố này xung khắc. Theo @thm:bdi-sequence, mỗi dãy có xác suất $p^k q^{n-k}$. Cộng $\binom{n}{k}$ xác suất bằng nhau đó.
:::

::: definition def:bdi-binomial (Phân phối nhị thức) {lean="none: the school form of PMF.binomial for n trials with the success probability p"}
Phân phối của @thm:bdi-formula là **phân phối nhị thức** với các tham số $n$ và $p$. Ta viết $\operatorname{Bin}(n, p)$ cho nó, và ta nói rằng $X$ có phân phối $\operatorname{Bin}(n, p)$.
:::

::: example ex:bdi-four (Số mặt 6 trong bốn lần gieo)
Gieo một con xúc xắc 4 lần, và gọi $X$ là số mặt 6. Khi đó $X$ có phân phối $\operatorname{Bin}(4, \frac{1}{6})$, và
$$ P(X = k) = \binom{4}{k} \frac{5^{4-k}}{6^4} = \binom{4}{k} \frac{5^{4-k}}{1296}. $$

| $k$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $P(X = k)$ | $\frac{625}{1296}$ | $\frac{500}{1296}$ | $\frac{150}{1296}$ | $\frac{20}{1296}$ | $\frac{1}{1296}$ |

Các tử số có tổng $625 + 500 + 150 + 20 + 1 = 1296$. Hai mặt 6 xuất hiện với xác suất $\frac{150}{1296} \approx 0.116$, gấp sáu lần xác suất của một dãy $SFFS$.
:::

::: example ex:bdi-free-throws (Câu hỏi mở đầu)
Với 10 lần ném phạt và $p = 0.7$,
$$ P(X = 7) = \binom{10}{7} (0.7)^7 (0.3)^3 = 120 \cdot 0.0823543 \cdot 0.027 \approx 0.267. $$
Cầu thủ ném trúng ít nhất 8 lần với xác suất $P(X = 8) + P(X = 9) + P(X = 10) \approx 0.233 + 0.121 + 0.028 = 0.383$.
:::

## Các xác suất có tổng bằng 1

Tên của phân phối này đến từ định lý nhị thức của Chương 5. Các số $P(X = k)$ là các số hạng của khai triển $(q + p)^n$.

::: theorem thm:bdi-sum-one (Tổng bằng 1)
Với mọi $n \ge 1$ và mọi $p$ với $0 \le p \le 1$,
$$ \sum_{k=0}^{n} \binom{n}{k} p^k q^{n-k} = 1. $$
:::

::: proof
Đặt $a = q$ và $b = p$ trong @thm:bnt-binomial:
$$ \sum_{k=0}^{n} \binom{n}{k} q^{n-k} p^k = (q + p)^n = 1^n = 1. $$
:::

Với $p = \frac{1}{2}$, mỗi số hạng là $\binom{n}{k} \frac{1}{2^n}$, và định lý lại nói rằng hàng $n$ của tam giác Pascal có tổng bằng $2^n$, như trong @prop:bnt-row-sum.

## Ít nhất và nhiều nhất

Nhiều câu hỏi hỏi về ít nhất hoặc nhiều nhất $k$ lần thành công. Hãy cộng các số hạng của công thức, hoặc dùng quy tắc của phần bù khi phía bên kia có ít số hạng hơn.

::: example ex:bdi-pepys (Sáu, mười hai và mười tám con xúc xắc)
Trường hợp nào có khả năng nhất: ít nhất một mặt 6 với 6 con xúc xắc, ít nhất hai mặt 6 với 12 con xúc xắc, hay ít nhất ba mặt 6 với 18 con xúc xắc? Trong mỗi trường hợp, số mặt 6 trung bình bằng số được hỏi. Với 6 con xúc xắc,
$$ P(X \ge 1) = 1 - \left(\frac{5}{6}\right)^6 \approx 0.665. $$
Với 12 con xúc xắc, phần bù là 0 hoặc 1 mặt 6:
$$ P(X \ge 2) = 1 - \left(\frac{5}{6}\right)^{12} - 12 \cdot \frac{1}{6} \left(\frac{5}{6}\right)^{11} \approx 1 - 0.112 - 0.269 = 0.619. $$
Với 18 con xúc xắc, cùng cách làm đó với ba số hạng cho khoảng 0.597. Vậy lần đặt cược thứ nhất là tốt nhất. Samuel Pepys đã hỏi Isaac Newton câu hỏi này, và Newton đã đưa ra câu trả lời này [@mosteller1965].
:::

::: pitfall pit:bdi-coefficient (Hệ số bị quên)
Xác suất ra 2 mặt 6 trong 4 lần gieo không phải là $\left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^2 = \frac{25}{1296}$. Số đó là xác suất của một dãy, như $SSFF$. Biến cố “2 mặt 6” có $\binom{4}{2} = 6$ dãy, nên xác suất của nó là $\frac{150}{1296}$. Trước khi dùng $p^k q^{n-k}$, hãy hỏi xem các vị trí của các lần thành công có cố định không.
:::

::: check chk:bdi-formula
1. Tung năm đồng xu. Tìm xác suất ra đúng 3 mặt ngửa, và ra ít nhất 1 mặt ngửa.
2. Một bài kiểm tra có 8 câu hỏi, và một học sinh biết đáp án của mỗi câu với xác suất 0.9, một cách độc lập. Tìm xác suất để em biết cả 8 đáp án, và để em biết ít nhất 7 đáp án.
3. Lập bảng của $\operatorname{Bin}(3, 0.4)$, và kiểm tra rằng các xác suất có tổng bằng 1.
4. Khai triển $(q + p)^3$, và chứng minh rằng bốn số hạng của nó là bốn xác suất của $\operatorname{Bin}(3, p)$.
:::
