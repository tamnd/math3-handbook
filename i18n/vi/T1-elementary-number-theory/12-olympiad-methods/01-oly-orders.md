---
title: Cấp như một công cụ
source: content/T1-elementary-number-theory/12-olympiad-methods/01-oly-orders.md
source_hash: "c90bf1c0"
translator: agent
reviewed_by: ""
---

Nhiều bài toán hỏi những số nguyên tố nào chia hết $a^n - 1$ hoặc $a^n + 1$. Cấp trả lời câu hỏi này. Nhắc lại rằng nếu $p \nmid a$, cấp $d$ của $a$ modulo $p$ là số $d \geq 1$ nhỏ nhất với $a^d \equiv 1 \pmod p$ (@def:ord-order). Theo @prop:ord-divides, $p \mid a^n - 1$ khi và chỉ khi $d \mid n$, và theo định lý Fermat, $d \mid p - 1$.

::: proposition prop:oly-order-divides (Các số mũ chung)
Cho $p$ là một số nguyên tố và $a$ là một số nguyên.

1. Nếu $p \mid a^m - 1$ và $p \mid a^n - 1$, thì $p \mid a^{\gcd(m, n)} - 1$.
2. Nếu $p \mid a^n - 1$ và không có ước nguyên tố nào của $n$ nhỏ hơn $p$, thì $p \mid a - 1$.
:::

::: proof
Ở đây $p \nmid a$. Cho $d$ là cấp của $a$ modulo $p$. Trong phần 1, $d$ chia hết $m$ và $n$, nên nó chia hết $\gcd(m, n)$, và $a^{\gcd(m, n)} \equiv 1$. Trong phần 2, $d$ chia hết $n$ và $p - 1$. Khi đó mỗi ước nguyên tố của $d$ nhỏ hơn $p$ và chia hết $n$, mà không có số nguyên tố nào như thế. Vậy $d = 1$.
:::

::: lean prop:oly-order-divides
:::

Phần 2 với $p$ là ước nguyên tố nhỏ nhất của $n$ là dạng mà các bài toán dùng nhiều nhất. Sau đây là ví dụ đầu tiên.

::: proposition prop:oly-n-divides-2n (Không có $n > 1$ nào chia hết $2^n - 1$)
Nếu $n \geq 1$ và $n \mid 2^n - 1$, thì $n = 1$.
:::

::: proof
Giả sử $n > 1$, và cho $p$ là ước nguyên tố nhỏ nhất của $n$. Khi đó $p \mid 2^n - 1$, nên $p$ lẻ. Phần 2 của @prop:oly-order-divides cho $p \mid 2 - 1 = 1$, điều này sai.
:::

::: lean prop:oly-n-divides-2n
:::

Cũng chứng minh đó cho thấy rằng nếu $n > 1$ chia hết $a^n - 1$, thì ước nguyên tố nhỏ nhất của $n$ chia hết $a - 1$.

## Các ước nguyên tố của $a^n + 1$

Nếu $p$ là một số nguyên tố lẻ với $p \mid a^n + 1$, thì $p \mid a^{2n} - 1$ nhưng $p \nmid a^n - 1$. Vậy cấp $d$ chia hết $2n$ và không chia hết $n$, nghĩa là $d$ chứa toàn bộ lũy thừa của 2 trong $2n$. Chẳng hạn, một số nguyên tố $p \mid 2^{2^k} + 1$ có cấp $2^{k+1}$, nên $p \equiv 1 \pmod{2^{k+1}}$. Do đó các ước nguyên tố của $F_5 = 2^{32} + 1$ đều $\equiv 1 \pmod{64}$, và ước nhỏ nhất là $641 = 64 \cdot 10 + 1$.

Bài 3 của kỳ thi olympic năm 1990 hỏi mọi $n > 1$ với $n^2 \mid 2^n + 1$ [@imo1990]. Cấp cho bước đầu tiên. Ở đây $n$ lẻ, vì $2^n + 1$ lẻ. Cho $p$ là ước nguyên tố nhỏ nhất của $n$. Cấp $d$ của 2 modulo $p$ chia hết $2n$ và $p - 1$. Mỗi ước nguyên tố của $\gcd(2n, p - 1)$ nhỏ hơn $p$ và chia hết $2n$, nên nó là 2, và $p - 1$ chẵn trong khi $n$ lẻ, nên $\gcd(2n, p - 1) = 2$. Khi đó $d \mid 2$, nên $p \mid 2^2 - 1 = 3$, và $p = 3$. Mục tiếp theo tìm lũy thừa của 3, và @exr:oly-imo1990 kết thúc chứng minh: đáp số duy nhất là $n = 3$.

@fig:oly-orders vẽ cấp của 2 modulo các số nguyên tố dưới 200. Chúng chia hết $p - 1$, nên mỗi điểm nằm trên một đường $d = (p - 1)/j$.

::: figure fig:oly-orders {fig=t1-oly-orders width=0.8}
Cấp của 2 modulo mỗi số nguyên tố lẻ $p < 200$. Với 22 trong 45 số nguyên tố, cấp bằng $p - 1$, nên 2 là một căn nguyên thủy, và điểm nằm trên đường liền. Các điểm khác nằm trên các đường nét đứt $(p - 1)/2$ và $(p - 1)/3$ hoặc thấp hơn. Các cấp 3, 5, 9 và 7 của các số nguyên tố 7, 31, 73 và 127 là nhỏ, vì các số nguyên tố này chia hết $2^3 - 1$, $2^5 - 1$, $2^9 - 1$ và $2^7 - 1$.
:::

::: check chk:oly-orders
1. Tìm cấp của 3 modulo 7, và dùng nó để tìm mọi $n$ với $7 \mid 3^n - 1$.
2. Chứng tỏ rằng mọi ước nguyên tố $p$ của $2^7 - 1$ đều có $p \equiv 1 \pmod 7$.
3. Chứng tỏ rằng mọi ước nguyên tố lẻ của $3^{16} + 1$ đều $\equiv 1 \pmod{32}$.
:::
