---
title: Vành các thương
source: content/A4-rings/03-domains-fractions/07-idom-localization.md
source_hash: "e3114017"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{Q}$ nghịch đảo mọi số nguyên khác không. Ta cũng có thể chỉ nghịch đảo một số trong chúng. Các phân số $a/2^k$ với $a$ nguyên và $k \geq 0$ tạo thành một vành: tổng hoặc tích của hai phân số như vậy lại là một phân số như vậy. Các phân số $a/b$ với $b$ lẻ cũng tạo thành một vành. Các vành này nằm giữa $\mathbb{Z}$ và $\mathbb{Q}$. Mục này là cái nhìn đầu tiên về phép dựng, mà A7 phát triển cho mọi vành giao hoán.

## Tập nhân

Một tập các mẫu số phải đóng với phép nhân, vì $\frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st}$.

::: definition def:idom-multiplicative-set (Tập nhân)
Cho $R$ là một vành giao hoán. Một **tập nhân** của $R$ là một tập con $S$ của $R$ với $1 \in S$ và $st \in S$ với mọi $s$ và $t$ trong $S$.
:::

::: lean def:idom-multiplicative-set
:::

::: example ex:idom-multiplicative-sets (Các tập nhân)
1. Các lũy thừa $1, f, f^2, \dots$ của một phần tử $f$. Với $f = 2$ trong $\mathbb{Z}$ đây là các số $2^k$.
2. Tập $R \setminus \{0\}$, khi $R$ là một miền nguyên. Đây chính là định nghĩa của một miền nguyên.
3. Phần bù $R \setminus P$ của một iđêan nguyên tố $P$. Nó chứa $1$ vì $P \neq R$. Nếu $s, t \notin P$ thì $st \notin P$, theo định nghĩa của iđêan nguyên tố.
4. Với một số nguyên tố $p$, các số nguyên mà $p$ không chia hết. Đây là trường hợp $P = p\mathbb{Z}$ của ví dụ trước.
5. Nhóm các phần tử khả nghịch $R^{\times}$.
:::

## Vành S⁻¹R

Trong phần còn lại của mục này, $R$ là một miền nguyên và $S$ là một tập nhân với $0 \notin S$. Ta lấy các mẫu số trong $S$ bên trong trường $\operatorname{Frac} R$.

::: definition def:idom-ring-of-fractions (Vành các thương)
Cho $R$ là một miền nguyên và $S$ là một tập nhân của $R$ với $0 \notin S$. **Vành các thương** của $R$ với mẫu số trong $S$ là tập
$$ S^{-1}R = \Big\{ \frac{a}{s} : a \in R, \ s \in S \Big\} \subseteq \operatorname{Frac} R . $$
:::

::: lean def:idom-ring-of-fractions
:::

::: proposition prop:idom-ring-of-fractions (Vành các thương là vành)
Tập $S^{-1}R$ là một vành con của $\operatorname{Frac} R$ chứa $R$, và mọi phần tử của $S$ đều khả nghịch trong $S^{-1}R$.
:::

::: proof
Nó chứa $1 = 1/1$, và $a = a/1$ với mọi $a$ trong $R$. Với $a/s$ và $b/t$ trong $S^{-1}R$,
$$ \frac{a}{s} - \frac{b}{t} = \frac{at - bs}{st}, \qquad \frac{a}{s} \cdot \frac{b}{t} = \frac{ab}{st} , $$
và $st \in S$. Vậy $S^{-1}R$ là một vành con theo @prop:rng-subring-test. Với $s$ trong $S$, $1/s$ nằm trong $S^{-1}R$, và $s \cdot (1/s) = 1$.
:::

::: lean prop:idom-ring-of-fractions
:::

Một vành các thương là một miền nguyên, vì là vành con của một trường. Trường các thương của nó lại là $\operatorname{Frac} R$, vì mỗi $a/b$ với $b \neq 0$ là thương của $a$ và $b$ trong $S^{-1}R$.

::: example ex:idom-rings-of-fractions (Các vành các thương)
1. $S = \{1, 2, 4, \dots\}$ trong $\mathbb{Z}$ cho vành $\mathbb{Z}[\tfrac12]$ các phân số $a/2^k$. Các phần tử khả nghịch của nó là các số $\pm 2^k$ với $k \in \mathbb{Z}$.
2. $S = \mathbb{Z} \setminus p\mathbb{Z}$ cho vành $\mathbb{Z}_{(p)}$ các phân số $a/b$ với $p \nmid b$. Với $p = 3$ nó chứa $\tfrac12$ và $\tfrac57$, nhưng không chứa $\tfrac13$.
3. $S = R \setminus \{0\}$ cho $S^{-1}R = \operatorname{Frac} R$.
4. $S = R^{\times}$ cho $S^{-1}R = R$, vì $a/u = au^{-1}$ đã nằm trong $R$.
5. Với một iđêan nguyên tố $P$ của $R$, $S = R \setminus P$ cho một vành $R_P$, địa phương hóa của $R$ tại $P$. Vậy $\mathbb{Z}_{(p)}$ là địa phương hóa của $\mathbb{Z}$ tại $p\mathbb{Z}$.
:::

@fig:idom-tower cho thấy $\mathbb{Z}_{(3)}$ nằm giữa $\mathbb{Z}$ và $\mathbb{Q}$, bên cạnh hai miền nguyên và trường các thương của chúng. @fig:idom-localization cho thấy các phân số của $\mathbb{Z}_{(3)}$ có mẫu số nhỏ.

::: figure fig:idom-tower {fig=a4-idom-tower width=0.9}
Bên trái: $\mathbb{Z} \subset \mathbb{Z}_{(3)} \subset \mathbb{Q}$. Ở giữa: $\mathbb{Z}[i] \subset \mathbb{Q}(i)$. Bên phải: $F[x] \subset F(x)$. Mỗi ô chứa một phần tử mà vành bên dưới nó không chứa. Các ô được tô màu là các trường.
:::

::: figure fig:idom-localization {fig=a4-idom-localization width=0.9}
Các phân số tối giản $a/b$ trong $[0, 2]$, với mẫu số $b = 1, \dots, 9$ ở hàng $b$. Các điểm đặc nằm trong $\mathbb{Z}_{(3)}$. Các điểm rỗng, ở các hàng $b = 3, 6, 9$, thì không.
:::

## Vành Z_(p)

Vành $\mathbb{Z}_{(p)}$ là vành các thương đơn giản nhất sau $\mathbb{Q}$. Các iđêan của nó dễ liệt kê. Mỗi phần tử khác không của $\mathbb{Z}_{(p)}$ có dạng tối giản $a/b$, với $p \nmid b$. Ta có thể viết $a = p^k a'$ với $k \geq 0$ và $p \nmid a'$, và khi đó
$$ \frac{a}{b} = p^k \cdot \frac{a'}{b} . $$ {#eq:idom-zp-form}
Nhân tử thứ hai là một phần tử khả nghịch của $\mathbb{Z}_{(p)}$, với nghịch đảo $b/a'$.

::: proposition prop:idom-local (Vành Z_(p) có một iđêan tối đại)
Cho $p$ là một số nguyên tố. Các phần tử khả nghịch của $\mathbb{Z}_{(p)}$ là các phân số tối giản $a/b$ với $p \nmid a$. Tập $M = p\mathbb{Z}_{(p)}$ các phần tử không khả nghịch là một iđêan, và nó là iđêan tối đại duy nhất của $\mathbb{Z}_{(p)}$.
:::

::: proof
Nếu $p \nmid a$ thì $b/a$ nằm trong $\mathbb{Z}_{(p)}$, và nó là nghịch đảo của $a/b$. Nếu $p \mid a$ và $(a/b)(c/e) = 1$ với $p \nmid e$ thì $ac = be$, nên $p$ chia hết $be$, và $p \mid b$ hoặc $p \mid e$ theo bổ đề Euclid. Điều này sai. Vậy các phần tử không khả nghịch là $0$ và các phần tử với $k \geq 1$ trong @eq:idom-zp-form, chúng tạo thành tập $M = p\mathbb{Z}_{(p)}$. Tập này là một iđêan chính. Một iđêan $I \neq \mathbb{Z}_{(p)}$ không chứa phần tử khả nghịch nào, nên $I \subseteq M$. Vậy $M$ tối đại, và mọi iđêan khác toàn bộ vành đều nằm trong $M$. Vậy $M$ là iđêan tối đại duy nhất.
:::

::: lean prop:idom-local
:::

Một vành giao hoán có đúng một iđêan tối đại được gọi là vành địa phương. Địa phương hóa $R_P$ luôn là vành địa phương, với iđêan tối đại $P R_P$, như A7 chỉ ra. @exr:idom-zp-ideals chỉ ra rằng các iđêan của $\mathbb{Z}_{(p)}$ tạo thành xích
$$ \mathbb{Z}_{(p)} \supset p\mathbb{Z}_{(p)} \supset p^2\mathbb{Z}_{(p)} \supset \dots \supset (0) . $$
Trong $\mathbb{Z}$ mỗi số nguyên tố cho một iđêan tối đại. Trong $\mathbb{Z}_{(p)}$ các số nguyên tố khác đã trở thành khả nghịch, và chỉ còn lại $p$. Phép địa phương hóa giữ lại một số nguyên tố và quên các số còn lại. Đây là lý do A7 dùng nó để nghiên cứu một vành theo từng số nguyên tố một.

::: check chk:idom-localization
1. Những tập nào trong các tập $\{1, 3, 9, 27, \dots\}$, $\{1\} \cup 2\mathbb{Z}$, tập các số nguyên lẻ, và $\{1, 2, 3\}$ là tập nhân của $\mathbb{Z}$?
2. $\tfrac{10}{21}$ có nằm trong $\mathbb{Z}_{(3)}$ không? Trong $\mathbb{Z}_{(5)}$ không? Nó có khả nghịch trong vành nào không?
3. Viết $\tfrac{18}{5}$ dưới dạng $p^k u$ của @eq:idom-zp-form trong $\mathbb{Z}_{(3)}$.
:::
