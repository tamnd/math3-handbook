---
title: Phần tử bất khả quy và phần tử nguyên tố
source: content/A4-rings/04-factorization-domains/02-ufd-irreducible.md
source_hash: "fe6bdbf3"
translator: agent
reviewed_by: ""
---

F1 định nghĩa số nguyên tố theo hai cách, và hóa ra hai cách này trùng nhau. Một số nguyên tố $p$ không có ước nào ngoài $\pm 1$ và $\pm p$, và bổ đề Euclid nói rằng $p \mid ab$ kéo theo $p \mid a$ hoặc $p \mid b$. Trong một miền nguyên tổng quát, hai tính chất này khác nhau, và mỗi tính chất có tên riêng.

## Hai định nghĩa

::: definition def:ufd-irreducible (Phần tử bất khả quy)
Một phần tử $p$ của một miền nguyên $R$ là một **phần tử bất khả quy** khi $p$ khác không và không khả nghịch, và $p = ab$ kéo theo $a$ hoặc $b$ khả nghịch.
:::

::: lean def:ufd-irreducible
:::

::: definition def:ufd-prime (Phần tử nguyên tố)
Một phần tử $p$ của một miền nguyên $R$ là một **phần tử nguyên tố** khi $p$ khác không và không khả nghịch, và $p \mid ab$ kéo theo $p \mid a$ hoặc $p \mid b$.
:::

::: lean def:ufd-prime
:::

Vậy một phần tử bất khả quy chỉ có các phân tích tầm thường $p = u \cdot (u^{-1}p)$. Trong $\mathbb{Z}$ các phần tử bất khả quy là các số $\pm p$ với $p$ nguyên tố, và theo @thm:euclid-lemma chúng cũng là các phần tử nguyên tố. Trong $F[x]$ các phần tử bất khả quy là các [[irreducible-polynomial|đa thức bất khả quy]] của A2, và @lem:minp-euclid chỉ ra rằng chúng cũng nguyên tố. Cả hai tính chất đều truyền sang các phần tử liên kết (@exr:ufd-associate-of-prime).

Các phần tử nguyên tố tương ứng với các iđêan nguyên tố của Chương 2.

::: proposition prop:ufd-prime-ideal (Phần tử nguyên tố và iđêan nguyên tố)
Một phần tử khác không $p$ của một miền nguyên $R$ là nguyên tố khi và chỉ khi iđêan chính $(p)$ là một iđêan nguyên tố.
:::

::: proof
Theo @def:rquo-prime-ideal, $(p)$ là nguyên tố khi $(p) \neq R$, và $ab \in (p)$ kéo theo $a \in (p)$ hoặc $b \in (p)$. Mà $(p) \neq R$ có nghĩa là $p$ không khả nghịch, và $x \in (p)$ có nghĩa là $p \mid x$. Vậy hai điều kiện nói cùng một điều.
:::

::: lean prop:ufd-prime-ideal
:::

::: proposition prop:ufd-prime-irreducible (Một phần tử nguyên tố là bất khả quy)
Trong một miền nguyên, mọi phần tử nguyên tố đều bất khả quy.
:::

::: proof
Cho $p$ nguyên tố và $p = ab$. Khi đó $p \mid ab$, nên $p \mid a$ hoặc $p \mid b$. Giả sử $p \mid a$, tức là $a = pc$. Khi đó $p = pcb$, và giản ước $p \neq 0$ cho $cb = 1$. Vậy $b$ khả nghịch. Trường hợp $p \mid b$ tương tự.
:::

::: lean prop:ufd-prime-irreducible
:::

Chiều ngược lại sai. Chuẩn tìm ra phản ví dụ.

## Vành các số a + b√−5

Trong $R = \mathbb{Z}[\sqrt{-5}]$ chuẩn là $N(a + b\sqrt{-5}) = a^2 + 5b^2$. Nó có tính nhân, và các phần tử khả nghịch là $1$ và $-1$, các phần tử có chuẩn 1 (@prop:idom-units-norm). Nếu $x = yz$, thì $N(x) = N(y) N(z)$, nên chuẩn biến một phân tích trong $R$ thành một phân tích của một số nguyên dương.

::: proposition prop:ufd-sqrt-minus-five (Phân tích không duy nhất trong Z[√−5])
Trong $\mathbb{Z}[\sqrt{-5}]$ các phần tử $2$, $3$, $1 + \sqrt{-5}$ và $1 - \sqrt{-5}$ là bất khả quy, và không phần tử nào trong số chúng là nguyên tố. Phần tử $6$ có hai phân tích
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) , $$
và không nhân tử nào ở vế trái liên kết với một nhân tử ở vế phải.
:::

::: proof
Bốn phần tử có các chuẩn 4, 9, 6 và 6. Không phần tử nào có chuẩn 2 hoặc 3, vì $a^2 + 5b^2 \leq 3$ buộc $b = 0$, và khi đó $a^2 \in \{2, 3\}$ không có nghiệm nguyên (@fig:ufd-sqrt-minus-five).

Giả sử một trong bốn phần tử bằng $yz$ với cả hai nhân tử đều không khả nghịch. Khi đó $N(y) > 1$ và $N(z) > 1$, và $N(y) N(z)$ bằng 4, 9 hoặc 6. Vậy một trong hai số $N(y)$ và $N(z)$ bằng 2 hoặc 3, điều này không thể xảy ra. Vậy cả bốn phần tử đều bất khả quy.

Bây giờ $2$ chia hết $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Nhưng $2$ không chia hết nhân tử nào, vì $\tfrac12 (1 \pm \sqrt{-5})$ không thuộc $R$. Vậy $2$ không nguyên tố. Tương tự, $3$ chia hết tích nhưng không chia hết nhân tử nào, và $1 \pm \sqrt{-5}$ chia hết $2 \cdot 3$ nhưng không chia hết $2$ cũng không chia hết $3$, theo các chuẩn: $6 \nmid 4$ và $6 \nmid 9$. Cuối cùng, các phần tử liên kết có cùng chuẩn, và các chuẩn 4 và 9 khác 6.
:::

::: lean prop:ufd-sqrt-minus-five
:::

::: figure fig:ufd-sqrt-minus-five {fig=a4-ufd-sqrt-minus-five width=0.85}
Lưới $\mathbb{Z}[\sqrt{-5}]$ trong mặt phẳng, điểm $a + b\sqrt{-5}$ đặt tại $(a, b\sqrt 5)$. Các đường tròn có bán kính $\sqrt n$ với các chuẩn $n = 1, \dots, 9$. Các đường tròn liền chứa các điểm của lưới, và các đường tròn nét đứt không chứa điểm nào. Các đường tròn chuẩn 2 và 3 là nét đứt, nên các phần tử có chuẩn 4, 6 và 9 không thể tách.
:::

Vậy trong $\mathbb{Z}[\sqrt{-5}]$ một phần tử bất khả quy không nhất thiết nguyên tố, và phân tích thành các phần tử bất khả quy không duy nhất. Phần còn lại của chương tìm các điều kiện trên một miền nguyên để cả hai vấn đề biến mất.

::: pitfall pit:ufd-norm-not-prime (Chuẩn nguyên tố và phần tử nguyên tố)
Nếu $N(x)$ là một số nguyên tố, thì $x$ bất khả quy, vì chuẩn của một nhân tử thực sự sẽ là một ước thực sự của $N(x)$. Điều ngược lại sai: $3$ bất khả quy trong $\mathbb{Z}[\sqrt{-5}]$ với chuẩn 9, và trong $\mathbb{Z}[i]$ phần tử nguyên tố $3$ cũng có chuẩn 9.
:::

::: check chk:ufd-irreducible
1. $5$ có bất khả quy trong $\mathbb{Z}[i]$ không? $1 + 2i$ thì sao?
2. Chứng minh rằng $\sqrt{-5}$ bất khả quy và nguyên tố trong $\mathbb{Z}[\sqrt{-5}]$. Gợi ý: tính $\mathbb{Z}[\sqrt{-5}]/(\sqrt{-5})$.
3. $x$ có bất khả quy trong $\mathbb{Z}[x]$ không? $2x$ thì sao?
4. Tìm mọi phần tử có chuẩn 9 trong $\mathbb{Z}[\sqrt{-5}]$. Những phần tử nào trong số đó liên kết với $3$? Tìm một phân tích của $9$ khác $3 \cdot 3$.
:::
