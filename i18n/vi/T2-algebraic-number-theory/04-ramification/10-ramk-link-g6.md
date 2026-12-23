---
title: "Liên kết: các phủ rẽ nhánh"
source: content/T2-algebraic-number-theory/04-ramification/10-ramk-link-g6.md
source_hash: "7ee60294"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của G6 Mặt Riemann. Các chương sau không phụ thuộc vào nó. Từ “phân nhánh” đến từ lý thuyết các mặt, và công thức $\sum e_if_i = [L : K]$ có một công thức song sinh ở đó.

## Điểm và nguyên tố {#sec:ramk-link-branched link=G6}

Xét ánh xạ $x$ từ mặt $y^2 = x$ tới mặt phẳng của $x$. Trên một điểm $x = a \neq 0$ có hai điểm, $y = \pm\sqrt a$. Trên $x = 0$ có một điểm, và ở đó ánh xạ trông giống $y \mapsto y^2$, nên bội của nó là $2$ (@def:brc-multiplicity). Điểm $0$ là một điểm rẽ nhánh (@def:brc-branch-point).

Trong đại số, cùng ánh xạ đó là phép nhúng của vành đa thức $\mathbb{C}[x]$ vào $\mathbb{C}[y]$ với $x = y^2$. Một điểm $a$ của mặt phẳng là iđêan nguyên tố $(x - a)$. Với $a \neq 0$ nó sinh ra trong $\mathbb{C}[y]$ tích $(y - \sqrt a)(y + \sqrt a)$ của hai iđêan nguyên tố khác nhau, và $(x) = (y)^2$. Vậy bội của ánh xạ tại một điểm là số mũ của một iđêan nguyên tố, đúng như trong @def:ramk-ef.

Bây giờ hãy đặt $\mathbb{Z} \subseteq \mathbb{Z}[i]$ bên cạnh nó. Số nguyên tố $p$ là một điểm của đáy. Trên $5 = (2 + i)(2 - i)$ có hai điểm, và trên $2$ có một điểm với $e = 2$, vì $(2) = (1 + i)^2$. Có một khác biệt. Trên $3$ có một điểm với $e = 1$, là nguyên tố $(3)$, và trường thặng dư của nó lớn hơn, với $f = 2$ (@fig:ramk-branched). Trên $\mathbb{C}$ điều này không thể xảy ra, vì mọi trường thặng dư $\mathbb{C}[y]/(y - b)$ là $\mathbb{C}$, và $\mathbb{C}$ không có mở rộng hữu hạn nào lớn hơn.

::: figure fig:ramk-branched {fig=t2-ramk-branched width=0.95}
Bên trái: các điểm thực của $y^2 = x$ trên đường thẳng của $x$, và hai điểm $y = \pm i$ trên $x = -1$ là các điểm rỗng. Hai lá gặp nhau trên $0$. Bên phải: các nguyên tố của $\mathbb{Z}[i]$ trên $2, 3, 5, 7, 11, 13$. Các lá gặp nhau trên $2$, nơi $e = 2$. Chúng cũng nối nhau tại các điểm rỗng lớn trên $3$, $7$ và $11$, nhưng ở đó $e = 1$ và $f = 2$.
:::

Hai lý thuyết giống nhau ở các chỗ sau.

| | phủ rẽ nhánh $X \to Y$ bậc $n$ | mở rộng $K \subseteq L$ bậc $n$ |
| --- | --- | --- |
| ở dưới | điểm của $Y$ | nguyên tố $\mathfrak{p}$ của $K$ |
| ở trên | các điểm của thớ | các nguyên tố $\mathfrak{P}$ trên $\mathfrak{p}$ |
| số địa phương | bội $e_p$ | $e(\mathfrak{P}/\mathfrak{p})$ và $f(\mathfrak{P}/\mathfrak{p})$ |
| tổng | $\sum e_p = n$ với $X$ và $Y$ compact (@thm:brc-degree) | $\sum ef = n$ (@thm:ramk-fundamental) |
| ngoại lệ | hữu hạn điểm rẽ nhánh, nếu $Y$ compact | hữu hạn nguyên tố phân nhánh |
| trọng số của chúng | $e_p - 1$ | số mũ của $\mathfrak{P}$ trong $\mathfrak{D}_{L/K}$ |

Hàng cuối so sánh hai công thức. Công thức Riemann-Hurwitz (@thm:brc-riemann-hurwitz) là
$$ 2g(X) - 2 = n\,(2g(Y) - 2) + \sum_{p \in X}(e_p - 1) . $$
Với các trường số, @cor:ramk-tower nói, sau khi lấy lôgarit, rằng
$$ \log\lvert d_L \rvert = n\log\lvert d_K \rvert + \log\operatorname{N}\mathfrak{D}_{L/K} . $$ {#eq:ramk-log-tower}
Vậy $\log\lvert d_K \rvert$ đóng vai trò của $2g - 2$, và iđêan sai phân đóng vai trò của các điểm phân nhánh. Trên $\mathbb{C}$ trọng số luôn là $e_p - 1$, vì đặc số của trường thặng dư là $0$. @thm:ramk-different-exponent cho thấy các trường số khác đi ở đâu, cụ thể là tại các nguyên tố mà đặc số của trường thặng dư chia hết $e$.

Mặt cầu không có phủ không phân nhánh nào bậc $n \geq 2$ mà liên thông. Theo công thức, phủ đó sẽ cần $2g(X) - 2 = -2n \leq -4$. Cũng như vậy, $\mathbb{Q}$ không có mở rộng không phân nhánh nào bậc $n \geq 2$, như Chương 5 chứng minh. Trong phép so sánh này, $\mathbb{Q}$ là mặt cầu.
