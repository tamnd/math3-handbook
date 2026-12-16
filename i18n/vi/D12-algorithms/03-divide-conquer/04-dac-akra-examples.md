---
title: "Dùng định lý"
source: content/D12-algorithms/03-divide-conquer/04-dac-akra-examples.md
source_hash: "f7866b4d"
translator: agent
reviewed_by: ""
---

Để dùng @thm:dac-akra-bazzi, hãy tìm số mũ $p$, tính tích phân, và nhân với $x^p$. Số mũ thường được tìm bằng một dự đoán, như $p = 1$, và dấu của $\varphi(p) - 1$ cho biết $p$ thực nằm ở phía nào của dự đoán. Với $g(x) = x^c$, tích phân chia thành ba trường hợp, và đó là ba trường hợp của định lý thợ.

::: example ex:dac-median-recurrence
Trung vị của các trung vị: $T(x) = T(x/5) + T(7x/10) + x$. Tại $p = 1$, $\varphi(1) = \frac15 + \frac{7}{10} = \frac{9}{10} < 1$, và $\varphi$ giảm, nên $p < 1$. Một nghiệm số cho $p \approx 0.840$. Khi đó
$$
\int_1^x \frac{u}{u^{p+1}} \, du = \int_1^x u^{-p} \, du = \frac{x^{1-p} - 1}{1 - p} ,
$$
và $x^p (1 + (x^{1-p} - 1)/(1 - p)) = \Theta(x)$. Vậy $T(x) = \Theta(x)$. Chứng minh của @thm:srt-linear-select trong Chương 2 cần một dự đoán $T(n) \le Cn$ và một phép quy nạp. Định lý cho bậc mà không cần dự đoán, và giá trị chính xác của $p$ không quan trọng, chỉ có sự kiện $p < 1$ là quan trọng.
:::

::: example ex:dac-third-recurrence
$T(x) = T(x/3) + T(2x/3) + x$. Ở đây $\varphi(1) = \frac13 + \frac23 = 1$, nên $p = 1$, và
$$
\int_1^x \frac{u}{u^2} \, du = \ln x .
$$
Vậy $T(x) = \Theta(x(1 + \ln x)) = \Theta(x \log x)$. Trong cây đệ quy, các lá nằm ở các độ sâu từ $\log_3 x$ đến $\log_{3/2} x$. Các mức cho đến độ sâu $\log_3 x$ là đầy và mỗi mức có công việc $x$, và không mức nào có nhiều hơn. Vậy ở đây cây cho cùng một bậc, nhưng với phần lớn các hệ thức truy hồi có các phần không bằng nhau, các mức không đơn giản như vậy.
:::

::: example ex:dac-master-case
Một phần, $T(x) = aT(x/b) + x^c$ với $a \ge 1$, $b > 1$ và $c \ge 0$. Ở đây $a b^{-p} = 1$, nên $p = \log_b a$. Tích phân là $\int_1^x u^{c-p-1} \, du$. Nếu $c < p$, nó nhiều nhất là $1/(p - c)$, và $T(x) = \Theta(x^p)$. Nếu $c = p$, nó bằng $\ln x$, và $T(x) = \Theta(x^p \log x)$. Nếu $c > p$, nó bằng $(x^{c-p} - 1)/(c - p)$, và $T(x) = \Theta(x^c)$. Đây là ba trường hợp của @thm:master-theorem, giờ cho mọi $x$ thực và mọi $c \ge 0$ thực.
:::

Với các $g$ khác, tích phân cho các kết quả mà định lý thợ không thể cho. Với $T(x) = 2T(x/2) + x/(1 + \ln x)$, ta có $p = 1$, và $\int_1^x du/(u(1 + \ln u)) = \ln(1 + \ln x)$, nên $T(x) = \Theta(x \log \log x)$.

::: pitfall pit:dac-akra-limits (Khi định lý không áp dụng được)
Định lý cần một số cố định $k$ phần, các tỉ lệ hằng $b_i < 1$, các hệ số $a_i > 0$ và một hàm $g$ có tăng trưởng đa thức. Nó không nói gì về các hệ thức truy hồi sau:

1. $T(n) = T(n - 1) + n$, trường hợp xấu nhất của sắp xếp nhanh: phần $n - 1$ không phải là một tỉ lệ hằng của $n$, và $T(n) = \Theta(n^2)$ bằng một tổng.
2. $T(n) = \sqrt{n} \, T(\sqrt{n}) + n$: số phần tăng theo $n$. Đặt $S(n) = T(n)/n$; khi đó $S(n) = S(\sqrt{n}) + 1$, và $T(n) = \Theta(n \log \log n)$.
3. $T(n) = 2T(n/2) + 2^n$: $g$ tăng quá nhanh. Ở đây $T(n) = \Theta(2^n)$, vì gốc chiếm ưu thế.
4. $T(n) = 2T(n/2) - n$: $g$ âm, và $T$ cũng có thể âm.
:::

::: check chk:dac-akra-examples
1. Giải $T(x) = 2T(x/4) + \sqrt{x}$.
2. Giải $T(x) = T(x/2) + T(x/4) + T(x/8) + x$.
3. Giải $T(x) = 3T(x/3) + x \ln x$.
:::
