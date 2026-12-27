---
title: "Một chuỗi phân kỳ vẫn dùng để tính được"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/01-asxp-opening.md
source_hash: "d1075ad7"
translator: agent
reviewed_by: ""
---

## Một tích phân và chuỗi của nó

Với $x \ge 0$ đặt
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt . $$ {#eq:asxp-integral}
Đây là con số mà @sec:smby-borel gắn cho chuỗi $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ trong @eq:smby-factorial. Ở đây ta xuất phát từ tích phân. Chuỗi hình học gợi ý phép tính
$$ S(x) = \int_0^\infty e^{-t} \big( 1 - xt + x^2 t^2 - \cdots \big) \, dt = 1 - x + 2! \, x^2 - 3! \, x^3 + \cdots , $$ {#eq:asxp-euler-series}
vì $\int_0^\infty e^{-t} t^n \, dt = n!$. Phép tính này sai ở hai chỗ. Chuỗi hình học chỉ hội tụ với $t < \frac1x$, trong khi tích phân kéo dài đến vô cùng. Và kết quả phân kỳ với mỗi $x \ne 0$, vì thương $(n + 1) |x|$ của hai số hạng liên tiếp tiến tới vô cùng.

Các tổng riêng có dáng điệu thế nào? Gọi $s_N(x) = \sum_{n=0}^{N-1} (-1)^n n! \, x^n$ là tổng của $N$ số hạng đầu tiên. Tại $x = 0.1$, tích phân là $S(0.1) = 0.9156333394$, và bảng dưới đây cho $s_N - S$.

| Số số hạng $N$ | Tổng $s_N(0.1)$ | Sai số $s_N - S$ |
| --- | --- | --- |
| $1$ | $1$ | $8.44 \cdot 10^{-2}$ |
| $2$ | $0.9$ | $-1.56 \cdot 10^{-2}$ |
| $5$ | $0.9164$ | $7.67 \cdot 10^{-4}$ |
| $9$ | $0.91581920$ | $1.86 \cdot 10^{-4}$ |
| $10$ | $0.91545632$ | $-1.77 \cdot 10^{-4}$ |
| $11$ | $0.91581920$ | $1.86 \cdot 10^{-4}$ |
| $15$ | $0.91614811$ | $5.15 \cdot 10^{-4}$ |
| $20$ | $0.90761371$ | $-8.02 \cdot 10^{-3}$ |

Các số hạng đầu có ích, còn các số hạng về sau gây hại. @fig:asxp-terms cho thấy toàn bộ diễn biến trên thang lôgarit. Sai số giảm cho đến $N = 10$, rồi tăng mãi không dừng.

::: figure fig:asxp-terms {fig=n23-asxp-terms width=0.8}
Các chấm: sai số $|s_N(0.1) - S(0.1)|$ với $N = 1, \dots, 25$ trên thang lôgarit. Chấm đặc: $s_N$ quá lớn. Chấm rỗng: $s_N$ quá nhỏ. Đường cong: độ lớn $N! \cdot 0.1^N$ của số hạng bị bỏ đầu tiên. Số số hạng tốt nhất là $N = 10$.
:::

## Chuỗi nói lên điều gì

Sai số có một công thức chính xác. Với $u \ne -1$, tổng hình học hữu hạn là
$$ \frac{1}{1 + u} = \sum_{n=0}^{N-1} (-u)^n + \frac{(-u)^N}{1 + u} . $$ {#eq:asxp-geometric}
Ta đặt $u = xt$, nhân với $e^{-t}$ và lấy tích phân. Với $x \ge 0$ và $N \ge 0$, ta được
$$ S(x) - s_N(x) = (-x)^N \int_0^\infty \frac{t^N e^{-t}}{1 + xt} \, dt , \qquad |S(x) - s_N(x)| \le N! \, x^N . $$ {#eq:asxp-euler-remainder}

Hãy đọc cận này theo hai cách. Với $x$ cố định và $N \to \infty$, cận không nói gì, vì $N! \, x^N \to \infty$. Nhưng với $N$ cố định và $x \to 0$, cận nói rất nhiều: sai số không vượt quá một hằng số nhân với $x^N$. Một chuỗi hội tụ là một phát biểu về $N \to \infty$ với $x$ cố định. Chuỗi @eq:asxp-euler-series là một phát biểu về $x \to 0$ với mỗi $N$ cố định. Chính theo nghĩa này mà chuỗi thuộc về $S$, và mục tiếp theo biến điều đó thành một định nghĩa.

::: pitfall pit:asxp-more-terms (Thêm số hạng không có nghĩa là tốt hơn)
Với một chuỗi hội tụ, bạn có thể đạt độ chính xác bất kỳ bằng cách lấy thêm số hạng. Với một khai triển phân kỳ, điều này sai. Tại $x = 0.1$, không tổng riêng nào cách $S$ ít hơn $1.77 \cdot 10^{-4}$. Để được nhiều chữ số hơn, bạn cần một $x$ nhỏ hơn hoặc một phương pháp khác.
:::

::: check chk:asxp-opening
1. Tính $s_4(0.05)$ bằng tay. Từ @eq:asxp-euler-remainder ta biết gì về sai số?
2. Với $N$ nào thì cận $N! \cdot 0.2^N$ nhỏ nhất?
3. Hiệu $S(x) - s_2(x)$ dương hay âm với $x > 0$? Không tính $S$.
:::
