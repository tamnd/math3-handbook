---
title: "Hai cách phân tích số 6"
source: content/A7-commutative-algebra/10-valuations-dedekind/01-dede-opening.md
source_hash: "974612a2"
translator: agent
reviewed_by: ""
---

Trong vành $A = \mathbb{Z}[\sqrt{-5}]$, A4 đã thấy rằng
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) , $$ {#eq:dede-six}
với bốn nhân tử bất khả quy, và cả $2$ lẫn $3$ đều không liên kết với $1 \pm \sqrt{-5}$ (A4, @prop:ufd-sqrt-minus-five). Ta nhắc lại các iđêan đứng sau đẳng thức này, rồi nhìn chúng tại từng iđêan nguyên tố một.

## Bốn nhân tử iđêan

Cho $P = (2, 1 + \sqrt{-5})$, $Q = (3, 1 + \sqrt{-5})$ và $Q' = (3, 1 - \sqrt{-5})$. Dưới dạng các tập số (A4, @exr:ufd-3-sqrt-minus-five),
$$ P = \{a + b\sqrt{-5} : a \equiv b \bmod 2\}, \quad Q = \{a + b\sqrt{-5} : a \equiv b \bmod 3\}, \quad Q' = \{a + b\sqrt{-5} : a \equiv -b \bmod 3\} . $$
Chúng có chỉ số $2$, $3$ và $3$ trong $A$. Vậy các vành thương là các trường $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_3$, và ba iđêan này là tối đại. Theo A4, @ex:ufd-ideal-factorization,
$$ (2) = P^2, \qquad (3) = QQ', \qquad (1 + \sqrt{-5}) = PQ, \qquad (1 - \sqrt{-5}) = PQ' . $$ {#eq:dede-four-products}
Hai vế của @eq:dede-six cho cùng một tích các iđêan, $(6) = P^2QQ'$. Chúng chỉ nhóm tích này theo hai cách, là $(P^2)(QQ')$ và $(PQ)(PQ')$. Cả ba iđêan $P$, $Q$, $Q'$ đều không phải là iđêan chính. Chuẩn của một phần tử sinh của $P$ sẽ chia hết $N(2) = 4$ và $N(1 + \sqrt{-5}) = 6$. Với $Q$ và $Q'$, nó sẽ chia hết $N(3) = 9$ và $6$. Nó không phải là $1$, vì các iđêan này khác $A$. Vậy nó sẽ là $2$ hoặc $3$, nhưng không phần tử nào của $A$ có chuẩn $a^2 + 5b^2$ bằng $2$ hay $3$. Vậy cả ba iđêan này đều không thể xuất hiện trong một phân tích của các số.

## Từng iđêan nguyên tố một

Địa phương hóa tại $P$. Trong $A_P$, số $3$ khả nghịch, vì $3 \notin P$. Vậy
$$ 2 = \frac{(1 + \sqrt{-5})(1 - \sqrt{-5})}{3} $$
là một bội của $\pi = 1 + \sqrt{-5}$ trong $A_P$. Iđêan $PA_P$ được sinh bởi $2$ và $\pi$, nên $PA_P = (\pi)$. Iđêan $P$ không có phần tử sinh duy nhất nào, nhưng sau khi địa phương hóa thì nó có một. Ta có thể đi xa hơn:
$$ \pi^2 = -4 + 2\sqrt{-5} = 2(-2 + \sqrt{-5}) , $$
và $-2 + \sqrt{-5} \notin P$ là một phần tử khả nghịch của $A_P$. Vậy $2$ là một phần tử khả nghịch nhân với $\pi^2$, còn $1 - \sqrt{-5} = 2 - \pi$ là một phần tử khả nghịch nhân với $\pi$. Mỗi số nhận một số mũ tại $P$. Tại $Q$ và $Q'$ cũng như vậy, và các số mũ khớp với @eq:dede-four-products.

| Số mũ tại | $2$ | $3$ | $1 + \sqrt{-5}$ | $1 - \sqrt{-5}$ | $6$ |
| --- | --- | --- | --- | --- | --- |
| $P$ | 2 | 0 | 1 | 1 | 2 |
| $Q$ | 0 | 1 | 1 | 0 | 1 |
| $Q'$ | 0 | 1 | 0 | 1 | 1 |

Cột của $6$ là tổng các cột của $2$ và $3$, và cũng là tổng các cột của $1 + \sqrt{-5}$ và $1 - \sqrt{-5}$. Bảng này chứa kế hoạch của cả chương. Số mũ tại một iđêan nguyên tố là một định giá, và @sec:dede-valuation nghiên cứu các vành mà các định giá xác định. Các vành có số mũ nguyên là chủ đề của @sec:dede-dvr. @sec:dede-dedekind và @sec:dede-fractional ghép các số mũ tại mọi iđêan nguyên tố lại với nhau, và chứng minh rằng chúng xác định một iđêan. @sec:dede-class-group hỏi những bảng nào đến từ các số.

::: check chk:dede-opening
1. Tìm cột của $\sqrt{-5}$ và cột của $1 + 2\sqrt{-5}$ trong bảng.
2. Iđêan nào có cột $(1, 1, 1)$ và có số mũ $0$ tại mọi iđêan nguyên tố khác? Nó có phải là iđêan chính không?
3. Chứng minh rằng $QA_Q$ được sinh bởi $1 + \sqrt{-5}$.
:::
