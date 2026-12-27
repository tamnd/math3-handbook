---
title: "Mười số đếm và tổng của chúng"
source: content/P7-mathematical-statistics/01-models-sufficiency/01-smod-opening.md
source_hash: "bfe27e3f"
translator: agent
reviewed_by: ""
---

Trong mười giây một máy dò đã đếm được
$$ 4, \ 2, \ 5, \ 3, \ 6, \ 1, \ 4, \ 3, \ 5, \ 3 $$ {#eq:smod-counts}
hạt, tổng cộng $36$. Mô hình thường dùng nói rằng các số đếm $X_1, \ldots, X_{10}$ độc lập, mỗi số có phân phối Poisson với trung bình $\lambda$. Cường độ $\lambda > 0$ chưa biết. Ta viết $X = (X_1, \ldots, X_{10})$ và $S = X_1 + \cdots + X_{10}$.

Anna có mười số đếm. Ben chỉ có con số $36$. Anna có biết nhiều hơn Ben về cường độ không?

## Phân phối của các số đếm khi biết tổng

Với các số nguyên $x_1, \ldots, x_{10} \ge 0$ có tổng $s$, mô hình cho
$$ P_\lambda(X = x) = \prod_{i=1}^{10} e^{-\lambda} \frac{\lambda^{x_i}}{x_i!} = e^{-10\lambda} \, \frac{\lambda^s}{x_1! \cdots x_{10}!} . $$ {#eq:smod-poisson-joint}
Tổng $S$ có phân phối Poisson với trung bình $10\lambda$, nên $P_\lambda(S = s) = e^{-10\lambda} (10\lambda)^s / s!$. Chia số thứ nhất cho số thứ hai. Các nhân tử $e^{-10\lambda}$ và $\lambda^s$ triệt tiêu:
$$ P_\lambda(X = x \mid S = s) = \frac{s!}{x_1! \cdots x_{10}!} \, 10^{-s} . $$ {#eq:smod-given-sum}
Biểu thức này không chứa $\lambda$. Đó là phân phối đa thức của các số hạt trong mười hộp khi $s$ hạt rơi lần lượt từng hạt, mỗi hạt rơi vào mỗi hộp với xác suất $\frac1{10}$.

::: example ex:smod-split (Xác suất của mười số đếm)
Với các số đếm trong @eq:smod-counts và $s = 36$, @eq:smod-given-sum cho
$$ \frac{36!}{4! \, 2! \, 5! \, 3! \, 6! \, 1! \, 4! \, 3! \, 5! \, 3!} \cdot 10^{-36} = 1.44 \cdot 10^{-7} . $$
:::

## Ben tự tạo các số đếm

Ben có thể dùng @eq:smod-given-sum như một cái máy. Cậu dùng một bộ sinh số ngẫu nhiên để ném $36$ hạt vào mười hộp, và được mười số đếm mới $X' = (X_1', \ldots, X_{10}')$. Với mọi $\lambda$ và mọi $x$ có tổng $s$, ta có
$$ P_\lambda(X' = x) = P_\lambda(S = s) \, P_\lambda(X = x \mid S = s) = P_\lambda(X = x) . $$
Vậy $X'$ có cùng phân phối với $X$, dù $\lambda$ là gì. Ben không biết $\lambda$, và cậu không cần biết. Mỗi phương pháp mà Anna dùng trên các số đếm của mình đều dùng được cho Ben trên các số đếm mới của cậu, với cùng xác suất thành công và cùng xác suất sai lầm.

Lập luận này đúng bên trong mô hình. Nếu Anna nghi ngờ rằng các số đếm không phải là Poisson với cùng một cường độ, thì mười con số của cô giúp được cô, còn con số $36$ thì không. @sec:smod-computing biến điều này thành một kiểm định cho mô hình.

::: example ex:smod-tosses (Mười lần tung)
Một đồng xu có xác suất ra mặt ngửa $p$ chưa biết được tung mười lần, và có $7$ lần ngửa. Mỗi dãy trong $\binom{10}{7} = 120$ dãy có $7$ lần ngửa có xác suất $p^7 (1 - p)^3$. Vậy khi biết số lần ngửa, mỗi dãy trong số đó có xác suất $\frac{1}{120}$, với mọi $p$ thỏa mãn $0 < p < 1$. Để tạo một dãy mới, hãy xáo bảy lá bài ghi chữ H (ngửa) và ba lá bài ghi chữ T (sấp).
:::

::: check chk:smod-opening
1. Tìm $P_\lambda(X_1 = 4, X_2 = 2 \mid X_1 + X_2 = 6)$ cho hai số đếm Poisson độc lập có cùng trung bình.
2. Ben chỉ nhận được số đếm lớn nhất, là $6$. Hãy dùng hai số đếm nhận giá trị trong $\{0, 1\}$, mỗi số bằng $1$ với xác suất $p$, để giải thích vì sao số đếm lớn nhất không đủ để tạo các số đếm mới.
3. Máy dò đã bị dời đi sau năm giây, nên cường độ là $\lambda$ trước đó và $\lambda'$ sau đó. Bây giờ Ben cần hai con số nào?
:::
