---
title: Iđêan nguyên tố và iđêan tối đại
source: content/A4-rings/02-quotient-rings/04-rquo-prime-maximal.md
source_hash: "f063a3a5"
translator: agent
reviewed_by: ""
---

Từ đây tới cuối chương, mọi vành đều [[commutative-ring|giao hoán]]. Ta hỏi một thương là loại vành nào. Hai câu trả lời quan trọng nhất: một thương không có ước của không, và một thương là một trường. Trong cả hai trường hợp, một tính chất của iđêan quyết định câu trả lời.

Một vành giao hoán $R$ là một miền nguyên nếu $1 \neq 0$ trong $R$ và $ab = 0$ kéo theo $a = 0$ hoặc $b = 0$. Vậy một miền nguyên là một vành giao hoán với $1 \neq 0$ và không có [[zero-divisor|ước của không]]. Các vành $\mathbb{Z}$, $\mathbb{Z}[i]$ và $F[x]$ trên một trường $F$ là miền nguyên, và mọi trường đều là miền nguyên: nếu $ab = 0$ và $a \neq 0$ thì $b = a^{-1}ab = 0$. Chương 3 nghiên cứu miền nguyên một cách chi tiết.

## Hai loại iđêan

::: definition def:rquo-prime-ideal (Iđêan nguyên tố)
Một iđêan $P$ của một vành giao hoán $R$ là một **iđêan nguyên tố** nếu $P \neq R$, và $ab \in P$ kéo theo $a \in P$ hoặc $b \in P$ với mọi $a$, $b$ trong $R$.
:::

::: lean def:rquo-prime-ideal
:::

::: definition def:rquo-maximal-ideal (Iđêan tối đại)
Một iđêan $M$ của một vành giao hoán $R$ là một **iđêan tối đại** nếu $M \neq R$ và các iđêan $J$ duy nhất với $M \subseteq J \subseteq R$ là $J = M$ và $J = R$.
:::

::: lean def:rquo-maximal-ideal
:::

::: theorem thm:rquo-prime-maximal (Iđêan nguyên tố và iđêan tối đại qua thương của chúng)
Cho $I$ là một iđêan của một vành giao hoán $R$.

1. $I$ là nguyên tố khi và chỉ khi $R/I$ là một miền nguyên.
2. $I$ là tối đại khi và chỉ khi $R/I$ là một trường.
:::

::: proof
1. Trong $R/I$ ta có $\bar 1 \neq \bar 0$ khi và chỉ khi $1 \notin I$, tức là khi $I \neq R$. Một lớp $\bar a$ bằng không khi và chỉ khi $a \in I$, và $\bar a \bar b = \overline{ab}$. Vậy điều kiện “$\bar a \bar b = \bar 0$ kéo theo $\bar a = \bar 0$ hoặc $\bar b = \bar 0$” chính là điều kiện “$ab \in I$ kéo theo $a \in I$ hoặc $b \in I$”.
2. Theo @thm:rquo-correspondence, các iđêan của $R/I$ tương ứng với các iđêan của $R$ chứa $I$. Chính iđêan $I$ tương ứng với iđêan không, và $R$ tương ứng với toàn bộ $R/I$. Vậy $I$ là tối đại khi và chỉ khi $R/I \neq \{\bar 0\}$ và $R/I$ không có iđêan nào khác ngoài $\{\bar 0\}$ và $R/I$. Theo @thm:rng-field-ideals, điều này xảy ra khi và chỉ khi $R/I$ là một trường.
:::

::: lean thm:rquo-prime-maximal
:::

@exr:rquo-prime-maximal-proof yêu cầu một chứng minh thứ hai cho phần 2, dùng các phần tử thay cho định lý tương ứng.

::: proposition prop:rquo-maximal-is-prime (Iđêan tối đại là nguyên tố)
Trong một vành giao hoán, mọi iđêan tối đại đều là nguyên tố.
:::

::: proof
Nếu $M$ là tối đại thì $R/M$ là một trường, nên nó là một miền nguyên, và $M$ là nguyên tố theo @thm:rquo-prime-maximal.
:::

::: lean prop:rquo-maximal-is-prime
:::

::: corollary cor:rquo-zn-field (Khi nào các số nguyên modulo n tạo thành một trường)
Cho $n \geq 2$. Vành $\mathbb{Z}/n$ là một trường khi và chỉ khi nó là một miền nguyên, khi và chỉ khi $n$ là số nguyên tố.
:::

::: proof
Với $n$ nguyên tố, $n\mathbb{Z}$ là tối đại, nên $\mathbb{Z}/n$ là một trường. Với $n = ab$ và $1 < a, b < n$, các lớp $\bar a$ và $\bar b$ khác không nhưng $\bar a \bar b = \bar 0$, nên $\mathbb{Z}/n$ không phải là một miền nguyên.
:::

::: lean cor:rquo-zn-field
:::

## Các iđêan nguyên tố của các số nguyên

Các iđêan của $\mathbb{Z}$ là các tập $n\mathbb{Z}$ với $n \geq 0$. Iđêan $\{0\}$ là nguyên tố, vì $\mathbb{Z}/\{0\} \cong \mathbb{Z}$ là một miền nguyên, nhưng không tối đại, vì $\{0\} \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$. Iđêan $\mathbb{Z}$ không là nguyên tố cũng không là tối đại. Với $n \geq 2$, iđêan $n\mathbb{Z}$ là nguyên tố khi và chỉ khi nó là tối đại, khi và chỉ khi $n$ là số nguyên tố. Vậy các iđêan nguyên tố của $\mathbb{Z}$ là $(0)$ và các iđêan $(p)$, và các iđêan tối đại là các iđêan $(p)$ (@fig:rquo-spec-z).

::: figure fig:rquo-spec-z {fig=a4-rquo-spec-z width=0.9}
Các iđêan nguyên tố của $\mathbb{Z}$. Iđêan $(0)$ ở trên cùng, và các iđêan tối đại $(2), (3), (5), \dots, (19)$ ở hàng dưới cùng. Một đường nối $(0)$ với mỗi $(p)$, vì $(0) \subseteq (p)$. Không có đường nào nối hai iđêan $(p)$ và $(q)$.
:::

## Nguyên tố nhưng không tối đại

Trong $\mathbb{Z}$, iđêan nguyên tố duy nhất không tối đại là $(0)$. Trong các vành lớn hơn thì có nhiều hơn.

::: example ex:rquo-zx-chain (Một xích iđêan nguyên tố trong $\mathbb{Z}[x]$)
Phép lấy giá trị tại $0$ ánh xạ $\mathbb{Z}[x]$ lên $\mathbb{Z}$, và hạt nhân của nó là $(x)$: một đa thức có hệ số tự do $0$ bằng $x$ nhân một đa thức. Vậy $\mathbb{Z}[x]/(x) \cong \mathbb{Z}$. Đây là một miền nguyên nhưng không phải là một trường, nên $(x)$ là nguyên tố nhưng không tối đại.

Tiếp theo, cho $\varphi : \mathbb{Z}[x] \to \mathbb{F}_2$ là $\varphi(f) = \overline{f(0)}$, phép lấy giá trị tại $0$ theo sau bởi phép rút gọn modulo 2. Nó là toàn ánh, và hạt nhân của nó là tập các $f$ có hệ số tự do chẵn. Mỗi $f$ như vậy bằng $f(0) + xg$ với $f(0) = 2k$, nên nó thuộc iđêan $(2, x)$. Ngược lại, $2$ và $x$ thuộc hạt nhân. Vậy $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$, và $(2, x)$ là tối đại.

Vành $\mathbb{Z}[x]$ là một miền nguyên, nên $(0)$ cũng là nguyên tố. Điều này cho một xích ba iđêan nguyên tố,
$$ (0) \subsetneq (x) \subsetneq (2, x), $$
với các thương $\mathbb{Z}[x]$, $\mathbb{Z}$ và $\mathbb{F}_2$ (@fig:rquo-prime-chain). @exr:rquo-2x-not-principal chỉ ra rằng $(2, x)$ không phải là một [[principal-ideal|iđêan chính]].
:::

::: figure fig:rquo-prime-chain {fig=a4-rquo-prime-chain width=0.9}
Bên trái: xích các iđêan nguyên tố $(0) \subset (x) \subset (2, x)$ của $\mathbb{Z}[x]$. Bên phải: thương theo mỗi iđêan, lần lượt là $\mathbb{Z}[x]$, $\mathbb{Z}$ và $\mathbb{F}_2$. Chỉ thương cuối cùng là một trường, nên chỉ $(2, x)$ là tối đại.
:::

Trên một trường $F$, iđêan $(x - a)$ của $F[x]$ là tối đại theo @ex:rquo-evaluation, và @sec:rquo-adjoin tìm mọi iđêan tối đại của $F[x]$.

## Nghịch ảnh

Theo @prop:rquo-image-preimage, nghịch ảnh của một iđêan là một iđêan. Nghịch ảnh của một iđêan nguyên tố là nguyên tố (@exr:rquo-preimage-prime). Nghịch ảnh của một iđêan tối đại không nhất thiết là tối đại: phép nhúng $\mathbb{Z} \to \mathbb{Q}$ kéo iđêan tối đại $(0)$ của trường $\mathbb{Q}$ về $(0)$, vốn không tối đại trong $\mathbb{Z}$.

::: pitfall pit:rquo-whole-ring (Toàn bộ vành không phải là nguyên tố)
Các định nghĩa đòi hỏi $P \neq R$ và $M \neq R$. Không có quy tắc này, vành không $R/R$ sẽ được tính là một miền nguyên và là một trường, và các định lý sẽ sai. Quy tắc này khớp với quy ước rằng 1 không phải là số nguyên tố. Tương tự, $(0)$ chỉ là nguyên tố trong một miền nguyên: trong $\mathbb{Z}/6$ ta có $\bar 2 \cdot \bar 3 = \bar 0$, nên $(\bar 0)$ không phải là nguyên tố.
:::

::: check chk:rquo-prime-maximal
1. Iđêan nào trong các iđêan $(4)$, $(7)$ và $(0)$ của $\mathbb{Z}$ là nguyên tố? Iđêan nào là tối đại?
2. $(x)$ có tối đại trong $\mathbb{Q}[x]$ không? Nó có tối đại trong $\mathbb{Z}[x]$ không?
3. Tìm các iđêan nguyên tố của $\mathbb{Z}/12$.
4. $(3, x)$ có tối đại trong $\mathbb{Z}[x]$ không?
:::
