---
title: "Các số hạng triệt tiêu nhau đến mức nào?"
source: content/T3-analytic-number-theory/09-exponential-sums/01-anex-opening.md
source_hash: "f06f8218"
translator: agent
reviewed_by: ""
---

Một **tổng mũ** là một tổng có dạng
$$ S = \sum_{n \in I} a_n \, e(f(n)) $$ {#eq:anex-sum}
theo các số nguyên của một khoảng $I$, với các hệ số phức $a_n$ và một hàm thực $f$, gọi là *pha* của tổng. Thường thì mọi $a_n$ đều bằng 1. Khi đó mỗi số hạng có giá trị tuyệt đối 1, và $|S|$ không vượt quá số các số hạng. Đây là *cận tầm thường*.

## Ba độ lớn

Bảng sau đi tiếp ba chuyến đi của @fig:anex-opening với $\alpha = \frac{\sqrt 5 - 1}{2}$. Cột cuối lấy các số nguyên tố $p \le N$ với các trọng số $\log p$. Theo định lý số nguyên tố, cận tầm thường của nó vào khoảng $N$.

| $N$ | $\sqrt N$ | $\lvert \sum_{n \le N} e(n\alpha) \rvert$ | $\lvert \sum_{n \le N} e(n^2\alpha) \rvert$ | $\lvert \sum_{p \le N} \log p \; e(p\alpha) \rvert$ |
| --- | --- | --- | --- | --- |
| $10^3$ | 31.6 | 0.11 | 32.83 | 64.4 |
| $10^4$ | 100.0 | 0.94 | 45.97 | 167.2 |
| $10^5$ | 316.2 | 1.02 | 62.19 | 882.4 |

Tổng thứ nhất luôn bị chặn. Với tổng thứ hai, thương của nó với $\sqrt N$ là 1.038, 0.460 và 0.197. Tổng thứ ba lớn hơn, nhưng nó vẫn nhỏ so với $N$. Bây giờ thay $\alpha$ bằng $\frac13$. Một khối ba số hạng cho $1 + 2e(\frac13) = i\sqrt3$. Mọi khối đều chỉ về cùng một hướng, và với $N = 10^4$, tổng có độ lớn $5774 = 0.577 N$.

Trong chương này, một tổng chỉ lớn khi có một lý do, và lý do đó là một phân số có mẫu số nhỏ.

## Độ lớn thông thường là căn bậc hai

Giá trị trung bình theo $\alpha$ cho biết một tổng như vậy lớn đến mức nào với hầu hết các $\alpha$.

::: proposition prop:anex-mean-square (Trung bình bình phương)
Cho $m_1, \dots, m_N$ là các số nguyên khác nhau và $a_1, \dots, a_N$ là các số phức. Khi đó
$$ \int_0^1 \Big|\sum_{n = 1}^N a_n \, e(m_n \alpha) \Big|^2 d\alpha = \sum_{n = 1}^N |a_n|^2 . $$ {#eq:anex-mean-square}
:::

::: proof
Bình phương này là $\sum_{n, k} a_n \overline{a_k} \, e((m_n - m_k) \alpha)$. Tích phân của $e(m\alpha)$ trên $[0, 1]$ bằng 1 với $m = 0$ và bằng 0 với mọi số nguyên $m$ khác. Chỉ còn lại các số hạng có $n = k$.
:::

Với $m_n = n^2$ và $a_n = 1$, trung bình của $|S|^2$ là $N$. Với các số nguyên tố có trọng số $\log p$, trung bình này là $\sum_{p \le N} \log^2 p$, tức là khoảng $N \log N$. Vậy ta không thể hy vọng có một cận nhỏ hơn $\sqrt N$ mà đúng với mọi $\alpha$. Một cận gần $\sqrt N$ thường chỉ là một giả thuyết.

## Bớt được một ít đã là đủ

Một cận như $|S| \le N^{0.99}$ trông rất yếu bên cạnh $\sqrt N$. Nhưng nó đã chứng minh được các định lý, vì trong nhiều bài toán, tổng này là một sai số còn số hạng chính có độ lớn $N$.

- Các số $x_1, x_2, \dots$ trải đều modulo 1 nếu $\frac1N \sum_{n \le N} e(h x_n) \to 0$ với mỗi số nguyên $h \neq 0$ (@sec:anex-primes). Bất kỳ cận $o(N)$ nào cũng đủ.
- Trong Chương 1, sai số trong tổng của $\tau(n)$ với $n \le x$ là $O(\sqrt x)$. Đó là một tổng gồm khoảng $\sqrt x$ số hạng $\{\frac xn\} - \frac12$. Ta sẽ đạt tới số mũ $\frac13$.
- Trên đường thẳng $\sigma = \frac12$, ta viết $\zeta(s)$ thành một tổng của $n^{-1/2} e({-\frac{t}{2\pi}} \log n)$ với $n \le t$. Cận tầm thường cho $O(t^{1/2})$, và ta sẽ đạt tới $t^{1/6} \log t$.

::: check chk:anex-opening
1. Hãy tìm $\sum_{n \le N} e(\frac n4)$ với $N = 100$ và với $N = 102$.
2. Trung bình của $|S|^2$ theo $\alpha$ là $N$. Có thể có $|S(\alpha)| \le 1$ với mọi $\alpha$ trong $[0, 1]$ khi $N \ge 2$ không?
:::
