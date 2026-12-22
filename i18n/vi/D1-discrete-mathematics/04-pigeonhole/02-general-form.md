---
title: Dạng tổng quát
source: content/D1-discrete-mathematics/04-pigeonhole/02-general-form.md
source_hash: "9d8e8b4e"
translator: agent
reviewed_by: ""
---

Nếu 13 vật được xếp vào 4 hộp, thì có một hộp nhận ít nhất hai vật, nhưng ta có thể nói nhiều hơn. Nếu mỗi hộp chứa nhiều nhất 3 vật, thì các hộp chứa tổng cộng nhiều nhất 12 vật. Vậy có một hộp chứa ít nhất 4 vật. Dạng tổng quát của nguyên lý làm cho phép đếm này chính xác. Nó cần một cách làm tròn lên một phân số.

::: definition def:pig-ceiling (Phần nguyên trên)
**Phần nguyên trên** $\lceil x \rceil$ của một số thực $x$ là số nguyên nhỏ nhất $c$ thỏa mãn $c \ge x$.
:::

::: lean def:pig-ceiling
:::

Như vậy $\lceil 13/4 \rceil = 4$, $\lceil 3 \rceil = 3$ và $\lceil -1.5 \rceil = -1$. Phần nguyên trên đi đôi với phần nguyên $\lfloor x \rfloor$, số nguyên lớn nhất không vượt quá $x$, mà F1 Chương 5 đã dùng. Từ định nghĩa suy ra ngay hai sự kiện: $\lceil x \rceil - 1 < x \le \lceil x \rceil$, và với số nguyên $c$, bất đẳng thức $c \ge x$ đúng khi và chỉ khi $c \ge \lceil x \rceil$.

::: theorem thm:pigeonhole-general (Nguyên lý chuồng bồ câu tổng quát)
Cho $f \colon A \to B$ là một hàm giữa các tập hữu hạn, với $\lvert A \rvert = m$ và $\lvert B \rvert = n \ge 1$. Khi đó có một $b \in B$ ứng với ít nhất $\lceil m/n \rceil$ phần tử $a$ thỏa mãn $f(a) = b$. Nói bằng lời: nếu $m$ vật được xếp vào $n$ hộp, thì có một hộp nhận ít nhất $\lceil m/n \rceil$ vật.
:::

::: proof
Như trong chứng minh của @thm:pigeonhole, các thớ $A_b$ thỏa mãn $m = \sum_{b \in B} \lvert A_b \rvert$. Giả sử mỗi thớ có $\lvert A_b \rvert \le \lceil m/n \rceil - 1$. Vì $\lceil m/n \rceil - 1 < m/n$, mỗi $\lvert A_b \rvert < m/n$, nên tổng của $n$ thớ nhỏ hơn $n \cdot m/n = m$. Điều này mâu thuẫn với $m = \sum_b \lvert A_b \rvert$. Vậy có một thớ với $\lvert A_b \rvert \ge \lceil m/n \rceil$.
:::

::: lean thm:pigeonhole-general
:::

Phát biểu vừa chứng minh là **nguyên lý chuồng bồ câu tổng quát**. Với $m = n + 1$, nó cho $\lceil (n+1)/n \rceil = 2$, tức là @thm:pigeonhole. Chặn này là tốt nhất: viết $m = qn + r$ với $0 \le r < n$, rồi xếp $q + 1$ vật vào $r$ hộp và $q$ vật vào mỗi hộp trong $n - r$ hộp còn lại. Khi đó không hộp nào chứa nhiều hơn $\lceil m/n \rceil$ vật, vì $\lceil m/n \rceil$ bằng $q + 1$ khi $r > 0$ và bằng $q$ khi $r = 0$.

Chứng minh chỉ dùng một ý: giá trị trung bình. Các $n$ số $\lvert A_b \rvert$ có trung bình là $m/n$, và có một số không nhỏ hơn trung bình. Điều này cũng đúng với các số thực.

::: proposition prop:pig-average (Có một số không nhỏ hơn trung bình)
Cho $x_1, \dots, x_n$ là các số thực có trung bình $\mu = (x_1 + \dots + x_n)/n$. Khi đó $x_i \ge \mu$ với một $i$ nào đó, và $x_j \le \mu$ với một $j$ nào đó.
:::

::: proof
Nếu $x_i < \mu$ với mọi $i$, thì $x_1 + \dots + x_n < n\mu = x_1 + \dots + x_n$, vô lý. Khẳng định thứ hai được chứng minh tương tự.
:::

::: lean prop:pig-average
:::

Nguyên lý tổng quát chính là @prop:pig-average cho các số nguyên: có một thớ có ít nhất $m/n$ phần tử, và vì số phần tử của nó là số nguyên, nó có ít nhất $\lceil m/n \rceil$ phần tử.

::: example ex:pig-months (Sinh nhật theo tháng)
Trong 100 người, có một tháng chứa sinh nhật của ít nhất $\lceil 100/12 \rceil = 9$ người. Vì $100 = 8 \cdot 12 + 4$, chặn này là tốt nhất: xếp 9 sinh nhật vào mỗi tháng trong 4 tháng và 8 sinh nhật vào mỗi tháng trong 8 tháng còn lại.
:::

::: example ex:pig-circle (Các số trên một vòng tròn)
Viết các số $1, 2, \dots, 10$ quanh một vòng tròn theo thứ tự bất kỳ. Khi đó có ba số kề nhau trên vòng tròn có tổng ít nhất bằng 17. Có 10 bộ ba số kề nhau, mỗi bộ bắt đầu tại một vị trí, và mỗi số thuộc đúng 3 bộ. Vậy 10 tổng của các bộ ba cộng lại bằng $3(1 + 2 + \dots + 10) = 165$, và trung bình của chúng là $16.5$. Theo @prop:pig-average, có một bộ ba có tổng ít nhất bằng $16.5$, và vì tổng là số nguyên, tổng đó ít nhất bằng 17.
:::

Trong @ex:pig-circle, các vật hoàn toàn không được xếp vào hộp nào. Chứng minh đếm một tổng theo hai cách, như phép đếm bằng hai cách của Chương 1, rồi lấy trung bình. Nhiều ứng dụng của nguyên lý có dạng này.

::: check chk:pig-general
1. Tính $\lceil 7/3 \rceil$, $\lceil 12/4 \rceil$, $\lceil 0.01 \rceil$ và $\lceil -2.7 \rceil$.
2. Một trường có 400 học sinh. Chứng minh rằng có ít nhất 2 em có cùng ngày sinh nhật, và năm nay có một thứ trong tuần là thứ của ngày sinh nhật của ít nhất 58 em.
3. Bạn phải rút bao nhiêu lá từ một bộ bài 52 lá, gồm 4 chất, mỗi chất 13 lá, để chắc chắn có 5 lá cùng chất?
:::
