---
title: "Số hạng thứ n"
source: content/S20-sequences-and-series/04-geometric-sequences/02-gsq-nth-term.md
source_hash: "4f3a2715"
translator: agent
reviewed_by: ""
---

Để đi từ số hạng đầu tới số hạng thứ $n$ của một cấp số nhân, ta bước $n - 1$ bước, và mỗi bước nhân với $r$. Điều này cho một công thức cho mọi số hạng.

::: theorem thm:gsq-nth (Số hạng thứ n)
Cấp số nhân có số hạng đầu $a_1$ và công bội $r$ có số hạng thứ $n$ là
$$ a_n = a_1 r^{n-1} \quad \text{với mọi } n \ge 1. $$
Tổng quát hơn, $a_n = a_m r^{n-m}$ với mọi $m, n \ge 1$.
:::

::: proof
Với $n = 1$, công thức nói rằng $a_1 = a_1 r^0$, và điều này đúng. Nếu công thức đúng với một $n$ nào đó thì $a_{n+1} = r a_n = r \cdot a_1 r^{n-1} = a_1 r^n$, đó là công thức với $n + 1$. Vậy nó đúng với mọi $n$; Chương 8 gọi đây là một chứng minh quy nạp. Với công thức thứ hai, $a_m r^{n-m} = a_1 r^{m-1} r^{n-m} = a_1 r^{n-1} = a_n$ theo các quy tắc của lũy thừa, kể cả khi $n < m$.
:::

Công thức này là quy tắc $Q_n = a b^n$ của S18 (@prop:dbl-formula), với một thay đổi: ta đếm các số hạng từ 1, nên số hạng đầu có số mũ 0. @fig:gsq-steps cho thấy cách đếm các thừa số.

::: figure fig:gsq-steps {fig=s20-gsq-steps width=0.9}
Từ $a_1$ đến $a_5$ có 4 mũi tên, mỗi mũi tên là “nhân $r$”. Vậy $a_5 = a_1 r^4$, và tổng quát $a_n = a_1 r^{n-1}$.
:::

::: example ex:gsq-terms (Số hạng từ công thức)
Tìm $a_8$ của mỗi dãy số. (a) $5, 15, 45, \dots$ (b) $64, -32, 16, \dots$

(a) $a_1 = 5$ và $r = 3$, nên $a_8 = 5 \cdot 3^7 = 10\,935$.

(b) $a_1 = 64$ và $r = -\frac12$, nên $a_8 = 64 \cdot \left(-\frac12\right)^7 = -\frac{64}{128} = -\frac12$.
:::

## Một dãy số từ hai số hạng

Hai số hạng của một cấp số cộng xác định nó. Với một cấp số nhân, câu trả lời phụ thuộc vào khoảng cách giữa hai số hạng.

::: proposition prop:gsq-two-terms (Hai số hạng)
Cho $m < n$, và cho $p \ne 0$ và $q \ne 0$ là các số. Một cấp số nhân có $a_m = p$ và $a_n = q$ có công bội $r$ với $r^{n-m} = \frac{q}{p}$. Nếu $n - m$ lẻ thì có đúng một dãy số như vậy. Nếu $n - m$ chẵn thì có hai dãy số khi $\frac{q}{p} > 0$, với công bội $r$ và $-r$, và không có dãy số nào khi $\frac{q}{p} < 0$.
:::

::: proof
Theo @thm:gsq-nth, $q = a_n = a_m r^{n-m} = p r^{n-m}$, nên $r^{n-m} = \frac{q}{p}$. Mỗi công bội $r$ là nghiệm của phương trình này cho một dãy số: số hạng đầu của nó là $a_1 = \frac{p}{r^{m-1}}$, và khi đó $a_m = p$ và $a_n = p r^{n-m} = q$. Với số mũ lẻ $k = n - m$, hàm số $r \mapsto r^k$ đồng biến và nhận mỗi giá trị thực đúng một lần, nên phương trình có đúng một nghiệm. Với số mũ chẵn, $r^k \ge 0$, và $r^k = (-r)^k$. Vậy không có nghiệm khi $\frac{q}{p} < 0$, và có hai nghiệm $\pm \sqrt[k]{q/p}$ khi $\frac{q}{p} > 0$.
:::

::: example ex:gsq-two-odd (Khoảng cách lẻ)
Một cấp số nhân có $a_2 = 12$ và $a_5 = -96$. Tìm $a_1$ và $r$.

Khoảng cách là $5 - 2 = 3$, nên $r^3 = \frac{-96}{12} = -8$ và $r = -2$. Khi đó $a_1 = \frac{12}{-2} = -6$. Dãy số là $-6, 12, -24, 48, -96, \dots$.
:::

::: example ex:gsq-two-even (Khoảng cách chẵn)
Một cấp số nhân có $a_3 = 18$ và $a_7 = 1458$. Tìm dãy số.

Khoảng cách là 4, nên $r^4 = \frac{1458}{18} = 81$, và $r = 3$ hoặc $r = -3$. Trong cả hai trường hợp, $a_1 = \frac{18}{r^2} = 2$. Hai dãy số là $2, 6, 18, 54, 162, \dots$ và $2, -6, 18, -54, 162, \dots$. @fig:gsq-two-answers biểu diễn cả hai.
:::

::: figure fig:gsq-two-answers {fig=s20-gsq-two-answers width=0.6}
Hai dãy số của @ex:gsq-two-even, với $n = 1$ đến 4. Chấm đặc: $r = 3$. Chấm rỗng: $r = -3$. Chúng trùng nhau tại $n = 1$ và $n = 3$, và trái dấu tại $n = 2$ và $n = 4$.
:::

## Một số có phải là một số hạng không?

Một số $x$ là một số hạng của dãy số khi $a_1 r^{n-1} = x$ với một số tự nhiên $n \ge 1$.

::: example ex:gsq-is-term (Có phải là một số hạng không?)
1536 và 1000 có phải là số hạng của $3, 6, 12, 24, \dots$ không?

Ở đây $a_n = 3 \cdot 2^{n-1}$. Từ $3 \cdot 2^{n-1} = 1536$ ta được $2^{n-1} = 512 = 2^9$, nên $n = 10$, và 1536 là số hạng thứ 10. Từ $3 \cdot 2^{n-1} = 1000$ ta được $2^{n-1} = \frac{1000}{3}$, không phải số tự nhiên. Một lũy thừa $2^k$ với $k \ge 0$ là một số tự nhiên, nên 1000 không phải là một số hạng.
:::

## Số hạng đầu tiên vượt qua một mức

[[logarithm|Lôgarit]] tìm ra một số mũ. Vì vậy nó cho ta biết khi nào các số hạng của một cấp số nhân lần đầu vượt qua một mức.

::: example ex:gsq-million (Vượt qua một triệu)
Số hạng đầu tiên của $3, 6, 12, \dots$ lớn hơn một triệu là số hạng nào?

Ta cần $3 \cdot 2^{n-1} > 10^6$, tức là $2^{n-1} > \frac{10^6}{3}$. Lôgarit cơ số 10 là hàm số đồng biến, nên bất đẳng thức giữ nguyên chiều: $(n - 1) \log 2 > 6 - \log 3$. Chia cho $\log 2 > 0$: $n - 1 > \frac{6 - \log 3}{\log 2} \approx 18.35$. Số tự nhiên $n$ đầu tiên với $n > 19.35$ là $n = 20$. Kiểm tra: $a_{19} = 3 \cdot 2^{18} = 786\,432$ và $a_{20} = 1\,572\,864$.
:::

Quả bóng mở đầu xuống dưới 1 cm theo cùng cách đó, với một cái bẫy.

::: example ex:gsq-ball-cm (Dưới 1 cm)
Sau lần nảy nào thì quả bóng lên cao chưa tới 1 cm?

Sau lần nảy thứ $k$, quả bóng lên cao $h_k = 2 \cdot 0.75^k$ m. Ta cần $2 \cdot 0.75^k < 0.01$, tức là $0.75^k < 0.005$. Lấy lôgarit: $k \log 0.75 < \log 0.005$. Bây giờ $\log 0.75 \approx -0.1249$ là số âm. Chia cho một số âm thì bất đẳng thức đổi chiều: $k > \frac{\log 0.005}{\log 0.75} \approx 18.42$. Vậy lần nảy đầu tiên như vậy là lần nảy thứ 19. Kiểm tra: $h_{18} \approx 0.0113$ m và $h_{19} \approx 0.0085$ m.
:::

::: pitfall pit:gsq-log-sign (Lôgarit của một tỉ số nhỏ hơn 1)
Với $0 < r < 1$, $\log r$ là số âm, nên chia cho nó thì bất đẳng thức đổi chiều. Nếu bạn quên, ví dụ trên cho $k < 18.42$, như thể các lần nảy đầu là các lần nảy thấp.
:::

## Lôgarit biến tỉ số thành bước

Lôgarit biến tích thành tổng. Vì vậy nó biến một cấp số nhân thành một cấp số cộng.

::: proposition prop:gsq-log (Lôgarit của một cấp số nhân)
Cho $a_n$ là một cấp số nhân có các số hạng dương và công bội $r$. Khi đó $\log a_n$ là một cấp số cộng với công sai $\log r$. Ngược lại, nếu $b_n$ là một cấp số cộng với công sai $d$ thì $10^{b_n}$ là một cấp số nhân với công bội $10^d$.
:::

::: proof
Các số hạng dương, nên các lôgarit tồn tại, và $\log a_{n+1} - \log a_n = \log \frac{a_{n+1}}{a_n} = \log r$ với mọi $n$. Ngược lại, $\frac{10^{b_{n+1}}}{10^{b_n}} = 10^{b_{n+1} - b_n} = 10^d$ với mọi $n$, và không có lũy thừa nào của 10 bằng 0.
:::

@fig:gsq-log-line cho thấy điều này với $a_n = 3 \cdot 2^{n-1}$. Các điểm $(n, \log a_n)$ nằm trên một đường thẳng có hệ số góc $\log 2 \approx 0.301$, như Chương 2 đã tìm ra cho mọi cấp số cộng.

::: figure fig:gsq-log-line {fig=s20-gsq-log-line width=0.65}
Các điểm $(n, \log a_n)$ với $a_n = 3 \cdot 2^{n-1}$ và $n = 1$ đến 20. Chúng nằm trên một đường thẳng có hệ số góc $\log 2 \approx 0.301$, đường thẳng này cắt mức $\log 10^6 = 6$ giữa $n = 19$ và $n = 20$.
:::

::: check chk:gsq-nth-term
1. Tìm $a_6$ của cấp số nhân $\frac{1}{4}, \frac12, 1, \dots$.
2. Một cấp số nhân có $a_4 = 40$ và $a_6 = 10$. Tìm các công bội và các số hạng đầu có thể có.
3. Một cấp số nhân có $a_1 = 5$ và $a_3 = -20$. Vì sao không có dãy số nào như vậy?
4. Số hạng đầu tiên của $1, 1.1, 1.21, \dots$ lớn hơn 100 là số hạng nào?
:::
