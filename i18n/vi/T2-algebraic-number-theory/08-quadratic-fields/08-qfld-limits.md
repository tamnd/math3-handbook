---
title: "Nơi các đồng dư dừng lại"
source: content/T2-algebraic-number-theory/08-quadratic-fields/08-qfld-limits.md
source_hash: "3351eb7c"
translator: agent
reviewed_by: ""
---

Với $n = 5$, các số nguyên tố $x^2 + ny^2$ được cho bởi một đồng dư. Với $n = 14$, giống chính có hai lớp, lớp của $x^2 + 14y^2$ và lớp của $2x^2 + 7y^2$. Một đồng dư tinh hơn có tách được chúng không?

## Cùng các thặng dư

::: proposition prop:qfld-same-residues (Các dạng cùng giống nhận cùng các thặng dư) {lean="none: mệnh đề dùng các giống của các dạng toàn phương nhị phân, mà Mathlib không có"}
Cho $f$ và $g$ là các dạng trong cùng một giống, và cho $N \geq 1$. Với mỗi giá trị $f(x, y)$ có một giá trị $g(x_1, y_1) \equiv f(x, y) \pmod N$.
:::

::: proof
Cho $f$ là dạng của iđêan $\mathfrak{a}$. Theo @thm:qfld-genus, lớp của $g$ là $[\mathfrak{a}]^+([\mathfrak{c}]^+)^2$ với một iđêan $\mathfrak{c}$ nào đó. Dạng của $\mathfrak{c}$ có một giá trị dương nguyên tố cùng nhau với $N$, theo lập luận cho $d$ trong @sec:qfld-genus. Vậy theo @lem:qfld-values, ta có thể lấy $\mathfrak{c} \subseteq \mathcal{O}_K$ với $k = \operatorname{N}\mathfrak{c}$ nguyên tố cùng nhau với $N$. Lớp của $\mathfrak{c}$ nghịch đảo với lớp của $\mathfrak{c}'$, nên $g$ tương đương với dạng của $\mathfrak{b} = \mathfrak{a}\mathfrak{c}/\mathfrak{c}'$. Iđêan này có chuẩn $\operatorname{N}\mathfrak{a}$, và nó chứa $\mathfrak{a}\mathfrak{c} \supseteq \mathfrak{a}\mathfrak{c}\mathfrak{c}' = k\mathfrak{a}$.

Cho $kl \equiv 1 \pmod N$ và cho $\xi \in \mathfrak{a}$ là phần tử với $f(x, y) = \operatorname{N}(\xi)/\operatorname{N}\mathfrak{a}$. Khi đó $kl\xi$ nằm trong $\mathfrak{b}$. Vậy $g$ nhận giá trị $\operatorname{N}(kl\xi)/\operatorname{N}\mathfrak{b} = (kl)^2f(x, y) \equiv f(x, y) \pmod N$.
:::

Vậy nếu một đồng dư cho thấy một giá trị nào đó của $f$ không phải giá trị của $g$ thì $f$ và $g$ thuộc các giống khác nhau. Theo nghĩa này, lý thuyết giống là toàn bộ câu trả lời của các đồng dư.

## Các số nguyên tố trong cùng một lớp modulo 56

Mệnh đề nói về mọi giá trị. Với các số nguyên tố và môđun $56$ thì một bảng là đủ. Mỗi thặng dư của giống chính ứng với những số nguyên tố thuộc cả hai dạng.

| $p$ modulo $56$ | $1$ | $9$ | $15$ | $23$ | $25$ | $39$ |
|---|---|---|---|---|---|---|
| số nguyên tố nhỏ nhất $x^2 + 14y^2$ | $281$ | $233$ | $127$ | $23$ | $137$ | $151$ |
| số nguyên tố nhỏ nhất $2x^2 + 7y^2$ | $113$ | $401$ | $71$ | $79$ | $193$ | $263$ |

Vậy không đồng dư nào modulo $56$ tách được các số nguyên tố của hai dạng. Không số nguyên tố nào có cả hai dạng, vì lớp của hai dạng khác nhau và mỗi lớp là nghịch đảo của chính nó (@lem:qfld-values).

Có một điều khác tách được chúng. Một số nguyên tố $p \neq 2, 7$ có dạng $x^2 + 14y^2$ khi và chỉ khi
$$ \left(\frac{-14}{p}\right) = 1 \quad\text{và}\quad (x^2 + 1)^2 \equiv 8 \pmod p \ \text{ có nghiệm.} $$ {#eq:qfld-fourteen}
Điều kiện thứ nhất nói rằng $p$ phân rã trong $K$. Điều kiện thứ hai hỏi về một nghiệm của một đa thức bậc $4$ modulo $p$. Đây là một định lý của lý thuyết trường các lớp, và ta phát biểu nó mà không chứng minh [@cox2013]. Ta chỉ thử nó. Với $p = 23$ ta có $8 \equiv 10^2$ và $10 - 1 = 3^2$, nên $x = 3$ là một nghiệm. Với $p = 79$, các căn bậc hai của $8$ là $\pm 18$. Các số $17$ và $-19$ không phải bình phương modulo $79$, nên không có nghiệm. Điều này khớp với $23 = 3^2 + 14$ và $79 = 2 \cdot 6^2 + 7$.

::: check chk:qfld-limits
1. Các số nguyên tố $71$ và $127$ thuộc cùng một lớp modulo $56$. Tìm dạng của chúng.
2. Thử @eq:qfld-fourteen với $p = 71$.
3. Với $d = -20$, chứng tỏ rằng hai dạng thuộc các giống khác nhau không nhận chung thặng dư nào modulo $20$ mà nguyên tố cùng nhau với $20$. Vì sao điều này không mâu thuẫn với @prop:qfld-same-residues?
:::
