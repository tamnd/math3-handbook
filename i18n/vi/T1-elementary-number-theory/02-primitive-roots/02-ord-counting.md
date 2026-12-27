---
title: Đếm theo cấp
source: content/T1-elementary-number-theory/02-primitive-roots/02-ord-counting.md
source_hash: "8f3d7bc3"
translator: agent
reviewed_by: ""
---

Modulo một số nguyên tố $p$, có bao nhiêu phần tử khả nghịch có mỗi cấp? Câu trả lời đến từ một đẳng thức đếm của Gauss và từ cận của Lagrange cho số nghiệm của một đa thức.

::: theorem thm:ord-sum-phi (Tổng của phi theo các ước)
Với mọi $n \geq 1$,
$$
\sum_{d \mid n} \varphi(d) = n,
$$
trong đó tổng chạy theo các ước dương $d$ của $n$.
:::

::: proof
Viết mỗi phân số trong $n$ phân số $\frac{1}{n}, \frac{2}{n}, \dots, \frac{n}{n}$ dưới dạng tối giản $\frac{j}{d}$. Mẫu số $d$ của nó chia hết $n$, và $1 \leq j \leq d$ với $\gcd(j, d) = 1$. Ngược lại, mỗi cặp $(d, j)$ như vậy đến từ đúng một phân số, cụ thể là $\frac{k}{n}$ với $k = jn/d$. Vậy $n$ phân số được đếm lại khi ta đếm, với mỗi ước $d$ của $n$, $\varphi(d)$ số $j$ nguyên tố cùng nhau với $d$.
:::

::: lean thm:ord-sum-phi
:::

@fig:ord-sum-phi cho thấy chứng minh với $n = 12$: $1 + 1 + 2 + 2 + 2 + 4 = 12$.

::: figure fig:ord-sum-phi {fig=t1-ord-sum-phi width=0.95}
Mười hai phân số $\frac{k}{12}$ ở dạng tối giản, xếp theo mẫu số $d$ của chúng. Cột của $d$ chứa $\varphi(d)$ phân số $\frac{j}{d}$ với $\gcd(j, d) = 1$, và sáu cột chứa $1 + 1 + 2 + 2 + 2 + 4 = 12$ phân số.
:::

Bây giờ ta đếm các phần tử khả nghịch có một cấp cho trước modulo một số nguyên tố.

::: proposition prop:ord-count-of-order-d (Các phần tử khả nghịch có mỗi cấp modulo p)
Cho $p$ là một số nguyên tố và $d$ là một ước của $p - 1$. Khi đó có đúng $\varphi(d)$ phần tử khả nghịch modulo $p$ có cấp $d$.
:::

::: proof
Cho $N(d)$ là số các phần tử khả nghịch cấp $d$. Mỗi phần tử khả nghịch có một cấp chia hết $p - 1$, theo @prop:ord-divides, nên
$$
\sum_{d \mid p - 1} N(d) = p - 1.
$$
Ta chỉ ra $N(d) \leq \varphi(d)$ với mỗi $d$. Nếu $N(d) = 0$, điều này hiển nhiên. Trong trường hợp còn lại, cho $a$ có cấp $d$. $d$ phần tử khả nghịch $1, a, \dots, a^{d-1}$ khác nhau, và mỗi phần tử là một nghiệm của $x^d - 1$, vì $(a^i)^d = (a^d)^i \equiv 1$. Theo @thm:zn-lagrange, $x^d - 1$ có nhiều nhất $d$ nghiệm modulo $p$, nên đây là mọi nghiệm của nó. Một phần tử khả nghịch cấp $d$ là một nghiệm, nên nó là một lũy thừa $a^k$ với $0 \leq k < d$. Theo @prop:ord-order-of-power, $a^k$ có cấp $d$ khi và chỉ khi $\gcd(k, d) = 1$. Vậy trong trường hợp này $N(d) = \varphi(d)$.

Bây giờ $N(d) \leq \varphi(d)$ với mỗi $d$, và theo @thm:ord-sum-phi cả hai tổng theo các ước của $p - 1$ đều bằng $p - 1$. Vậy $N(d) = \varphi(d)$ với mọi $d$.
:::

Modulo 13 các ước của 12 là 1, 2, 3, 4, 6 và 12. Hàng của 13 trong @fig:ord-orders-table có một phần tử khả nghịch cấp 1 và một phần tử cấp 2 (phần tử 12). Nó có hai phần tử cấp 3 (3 và 9), hai phần tử cấp 4 (5 và 8), hai phần tử cấp 6 (4 và 10) và bốn phần tử cấp 12 (2, 6, 7 và 11). Các số đếm này là $\varphi(1), \varphi(2), \varphi(3), \varphi(4), \varphi(6)$ và $\varphi(12)$.

::: pitfall pit:ord-composite-count (Phép đếm cần một số nguyên tố)
Chứng minh đã dùng cận của Lagrange, cận này chỉ đúng modulo một số nguyên tố. Modulo 8 cận đó sai: $x^2 \equiv 1$ có bốn nghiệm 1, 3, 5, 7. Vậy ba phần tử khả nghịch có cấp 2, không phải $\varphi(2) = 1$, và không phần tử khả nghịch nào có cấp $4 = \varphi(8)$. Modulo một hợp số $n$, số các phần tử khả nghịch cấp $d$ phụ thuộc vào sự phân tích của $n$, và @sec:ord-which-n tính số đó.
:::

::: check chk:ord-counting
1. Hãy kiểm tra @thm:ord-sum-phi với $n = 20$.
2. Có bao nhiêu phần tử khả nghịch modulo 31 có cấp 5? Cấp 6? Cấp 7?
3. Hãy liệt kê các phần tử khả nghịch cấp 2 modulo 15, và so sánh số lượng của chúng với $\varphi(2)$.
:::
