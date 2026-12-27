---
title: Bổ đề Eisenstein
source: content/T1-elementary-number-theory/04-reciprocity/02-rcp-eisenstein.md
source_hash: "1693d93f"
translator: agent
reviewed_by: ""
---

Bổ đề Gauss tính $\left(\frac{a}{p}\right)$ dưới dạng $(-1)^{\mu}$, trong đó $\mu$ đếm các số dư lớn hơn $p/2$. Với $a$ lẻ, Eisenstein thay phép đếm $\mu$ bằng một tổng các phần nguyên, dễ nhìn thấy hơn trên một hình vẽ.

::: theorem thm:rcp-eisenstein (Bổ đề Eisenstein)
Cho $p$ là một số nguyên tố lẻ, $a$ là một số nguyên lẻ với $p \nmid a$, và $h = (p - 1)/2$. Khi đó
$$
\left(\frac{a}{p}\right) = (-1)^{T}, \qquad T = \sum_{k=1}^{h} \left\lfloor \frac{ka}{p} \right\rfloor.
$$
:::

::: lean thm:rcp-eisenstein
:::

Công thức này là **bổ đề Eisenstein**. Ở đây $\lfloor x \rfloor$ là phần nguyên của $x$, số nguyên lớn nhất $\leq x$.

::: proof
Thực hiện phép chia: $ka = p \lfloor ka/p \rfloor + r_k$ với $0 < r_k < p$. Như trong chứng minh của @thm:qres-gauss-lemma, đặt $s_k = r_k$ khi $r_k < p/2$ và $s_k = p - r_k$ khi $r_k > p/2$; trường hợp thứ hai xảy ra $\mu$ lần. Các $s_k$ là các số $1, \dots, h$ theo một thứ tự nào đó, nên $\sum_k s_k = \sum_k k$. Gọi $R$ là tổng các $r_k$ lớn hơn $p/2$. Khi đó
$$
\sum_{k=1}^{h} k = \sum_{k=1}^{h} s_k = \sum_{k=1}^{h} r_k - 2R + \mu p.
$$
Cộng các phép chia lại cho $a \sum k = pT + \sum r_k$. Trừ hai đẳng thức:
$$
(a - 1) \sum_{k=1}^{h} k = pT - \mu p + 2R.
$$
Vế trái chẵn, vì $a$ lẻ. Do đó, modulo 2, $0 \equiv T - \mu$, vì $p$ lẻ. Vậy $(-1)^{\mu} = (-1)^{T}$, và bổ đề Gauss cho khẳng định.
:::

Tổng $T$ có một hình ảnh. Số $\lfloor ka/p \rfloor$ đếm các số nguyên $y$ với $1 \leq y \leq ka/p$, tức là các điểm nguyên $(k, y)$ với $y \geq 1$ nằm trên hoặc dưới đường thẳng $y = ax/p$, phía trên $x = k$. Vậy $T$ là số điểm nguyên với $1 \leq x \leq h$ và $y \geq 1$ nằm dưới đường thẳng này. @fig:rcp-eisenstein cho thấy chúng với $p = 11$ và $a = 7$.

::: figure fig:rcp-eisenstein {fig=t1-rcp-eisenstein width=0.6}
Bổ đề Eisenstein với $p = 11$ và $a = 7$. Phía trên $x = k$, cột các điểm dưới đường thẳng $y = 7x/11$ có $\lfloor 7k/11 \rfloor$ điểm: 0, 1, 1, 2 và 3 với $k = 1, \dots, 5$. Vậy $T = 7$, và $\left(\frac{7}{11}\right) = -1$.
:::

::: example ex:rcp-eisenstein-13
Với $p = 13$ và $a = 5$, các phần nguyên $\lfloor 5k/13 \rfloor$ với $k = 1, \dots, 6$ là $0, 0, 1, 1, 1, 2$. Vậy $T = 5$ và $\left(\frac{5}{13}\right) = -1$. Điều này khớp với @fig:qres-gauss-lemma, ở đó $\mu = 3$: tính chẵn lẻ của $T$ và $\mu$ như nhau, dù các số khác nhau.
:::

Bổ đề cần $a$ lẻ. Với $a = 2$, mọi phần nguyên $\lfloor 2k/p \rfloor$ đều bằng 0, vì $2k < p$, nhưng 2 không là thặng dư modulo mọi số nguyên tố. Giá trị của $\left(\frac{2}{p}\right)$ có được từ bổ đề Gauss trong Chương 3.

::: check chk:rcp-eisenstein
1. Hãy tính $\left(\frac{3}{11}\right)$ bằng bổ đề Eisenstein.
2. Hãy tính $\left(\frac{11}{7}\right)$ bằng bổ đề Eisenstein, và so sánh với @fig:rcp-opening.
:::
