---
title: Đường cong siêu kỳ dị và đường cong thường
source: content/T4-elliptic-curves/06-curves-finite-fields/05-ecff-supersingular.md
source_hash: "8eadf2d8"
translator: agent
reviewed_by: ""
---

Các bảng của @sec:ecff-counting cho thấy hai đường cong có đúng $p + 1$ điểm tại một nửa số các số nguyên tố. Đây là những ví dụ đầu tiên của một lớp đường cong có hành vi khác biệt trong đặc số $p$.

## Định nghĩa

::: definition def:ecff-supersingular (Đường cong siêu kỳ dị và đường cong thường)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$, $q = p^k$, với vết Frobenius $a$. Khi đó $E$ là một **đường cong eliptic siêu kỳ dị** khi $p \mid a$, và là một **đường cong eliptic thường** trong trường hợp còn lại.
:::

Với số nguyên tố $q = p \ge 5$, chặn Hasse cho $|a_p| \le 2\sqrt{p} < p$, vì $p > 4$. Vậy $p \mid a_p$ chỉ khi $a_p = 0$: đường cong là siêu kỳ dị đúng khi $\#E(\mathbb{F}_p) = p + 1$. Với $p = 2$ và $p = 3$, các giá trị $a_p = \pm p$ cũng được phép. Đường cong $y^2 + y = x^3 - x$ có $a_3 = -3$, nên nó siêu kỳ dị tại 3, dù số điểm $7$ của nó khác $4$.

Còn có những cách mô tả khác. Viết $E[p]$ cho nhóm các điểm $P \in E(\overline{\mathbb{F}}_q)$ với $pP = O$. Khi đó $E$ là siêu kỳ dị đúng khi $E[p] = \{O\}$, và là thường đúng khi $E[p] \cong \mathbb{Z}/p$ [@silverman2009, Theorem V.3.1 and Exercise 5.10]. Chương 9 cho thấy các tự đồng cấu của một đường cong siêu kỳ dị có thể tạo thành một vành không giao hoán.

## Hai họ đường cong

::: proposition prop:ecff-x3-minus-x (Đường cong $y^2 = x^3 - x$ khi $p \equiv 3 \pmod 4$)
Cho $p$ là một số nguyên tố với $p \equiv 3 \pmod 4$, và $E$ là đường cong $y^2 = x^3 - x$ trên $\mathbb{F}_p$. Khi đó $\#E(\mathbb{F}_p) = p + 1$, nên $a_p = 0$ và $E$ là siêu kỳ dị.
:::

::: proof
Biệt thức bằng 64, nên $E$ là một đường cong eliptic trên $\mathbb{F}_p$ với $p$ lẻ. Đặt $f(x) = x^3 - x$ và $S = \sum_{x \in \mathbb{F}_p} \left(\frac{f(x)}{p}\right)$. Khi $x$ chạy khắp $\mathbb{F}_p$ thì $-x$ cũng vậy, nên $S = \sum_x \left(\frac{f(-x)}{p}\right)$. Mà $f(-x) = -f(x)$, và $\left(\frac{-1}{p}\right) = (-1)^{(p-1)/2} = -1$ theo @thm:qres-supplements, vì $(p - 1)/2$ lẻ. Theo @prop:qres-multiplicative,
$$ S = \sum_x \left(\frac{-1}{p}\right)\left(\frac{f(x)}{p}\right) = -S . $$
Vậy $S = 0$, và @prop:ecff-legendre-count cho $\#E(\mathbb{F}_p) = p + 1$.
:::

::: proposition prop:ecff-x3-plus-1 (Đường cong $y^2 = x^3 + 1$ khi $p \equiv 2 \pmod 3$)
Cho $p$ là một số nguyên tố với $p \equiv 2 \pmod 3$ và $p \ge 5$, và $E$ là đường cong $y^2 = x^3 + 1$ trên $\mathbb{F}_p$. Khi đó $\#E(\mathbb{F}_p) = p + 1$, nên $a_p = 0$ và $E$ là siêu kỳ dị.
:::

::: proof
Biệt thức bằng $-432 = -2^4 \cdot 3^3$, nên $E$ là một đường cong eliptic trên $\mathbb{F}_p$ với $p \ge 5$. Vì $p - 1 \equiv 1 \pmod 3$, hai số 3 và $p - 1$ nguyên tố cùng nhau. Vậy $x \mapsto x^3$ là đơn ánh trên nhóm cyclic $\mathbb{F}_p^\times$ cấp $p - 1$, và cùng với $0 \mapsto 0$ nó là một song ánh của $\mathbb{F}_p$. Do đó $u = x^3 + 1$ chạy khắp $\mathbb{F}_p$ đúng một lần khi $x$ chạy, và
$$ \sum_x \left(\frac{x^3 + 1}{p}\right) = \sum_{u \in \mathbb{F}_p} \left(\frac{u}{p}\right) = \frac{p - 1}{2} - \frac{p - 1}{2} = 0 , $$
theo @prop:qres-half. @prop:ecff-legendre-count cho $\#E(\mathbb{F}_p) = p + 1$.
:::

Tại các số nguyên tố còn lại, cả hai đường cong đều thường. Với $y^2 = x^3 - x$ và $p \equiv 1 \pmod 4$, viết $p = A^2 + B^2$ với $B$ chẵn và $A + B \equiv 1 \pmod 4$. Khi đó $a_p = 2A$, một công thức có từ thời Gauss [@irelandrosen1990, Chapter 18]. Vì $p$ không là số chính phương nên $A \ne 0$ và $a_p \ne 0$. Với $p = 13 = 3^2 + 2^2$ ta được $A = 3$ và $a_{13} = 6$, như trong bảng. @fig:ecff-supersingular cho thấy hai loại số nguyên tố.

::: figure fig:ecff-supersingular {fig=t4-ecff-supersingular width=0.9}
Vết $a_p = p + 1 - \#E(\mathbb{F}_p)$ của $y^2 = x^3 - x$ với 45 số nguyên tố lẻ $p < 200$. 24 số nguyên tố có $p \equiv 3 \pmod 4$ cho $a_p = 0$, nằm trên trục. 21 số nguyên tố có $p \equiv 1 \pmod 4$ cho các giá trị khác không nằm giữa hai đường cong $\pm 2\sqrt{p}$.
:::

## Mọi giá trị đều xuất hiện

Chặn Hasse chừa chỗ cho $2\lfloor 2\sqrt{p} \rfloor + 1$ số điểm trên $\mathbb{F}_p$. Deuring đã chứng minh rằng chặn này là ràng buộc duy nhất.

::: theorem thm:ecff-deuring (Định lý Deuring)
Cho $p$ là một số nguyên tố và $m$ là một số nguyên với $|m| \le 2\sqrt{p}$. Khi đó có một đường cong eliptic trên $\mathbb{F}_p$ có đúng $p + 1 - m$ điểm, tức là $a_p = m$.
:::

Deuring chứng minh định lý này bằng cách nâng các đường cong lên đặc số 0 và đếm các đường cong có phép nhân phức [@deuring1941]. Ta không chứng minh nó. Với $p = 101$, khoảng này là $[82, 122]$, và các đường cong $y^2 = x^3 + ax + b$ với $a, b \in \mathbb{F}_{101}$ cho đủ cả 41 số điểm (@fig:ecff-hasse-interval). Hai đầu mút xuất hiện ít nhất, mỗi đầu 25 lần, và số điểm ở giữa là 102 xuất hiện nhiều nhất. Năm 1969, William Waterhouse đã tìm ra những vết nào xuất hiện trên $\mathbb{F}_q$ với mọi lũy thừa nguyên tố $q$.

Trên $\mathbb{F}_5$, chặn này cho phép chín số điểm $2, \dots, 10$. 20 cặp $(a, b) \in \mathbb{F}_5^2$ với $4a^3 + 27b^2 \ne 0$ cho đủ tất cả các số đó.

| $\#E(\mathbb{F}_5)$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $a_5$ | 4 | 3 | 2 | 1 | 0 | $-1$ | $-2$ | $-3$ | $-4$ |
| số cặp $(a, b)$ | 1 | 2 | 3 | 2 | 4 | 2 | 3 | 2 | 1 |
| $f(x)$ của một đường cong $y^2 = f(x)$ | $x^3 + 2x$ | $x^3 + 4x + 2$ | $x^3 + x$ | $x^3 + 3x + 2$ | $x^3 + 1$ | $x^3 + 2x + 1$ | $x^3 + 4x$ | $x^3 + x + 1$ | $x^3 + 3x$ |

Các số điểm $N$ và $12 - N$ xuất hiện số lần như nhau. Lý do đúng với mọi $p \ge 5$, và ghép cặp $N$ với $2p + 2 - N$. Cố định một số không chính phương $d \in \mathbb{F}_p$, và cho $f(x) = x^3 + ax + b$ và $f_d(x) = x^3 + d^2 a x + d^3 b$. Khi đó $f_d(dx) = d^3 f(x)$, và $d^3$ không là số chính phương. Vậy $\left(\frac{f_d(dx)}{p}\right) = -\left(\frac{f(x)}{p}\right)$. Khi $x$ chạy khắp $\mathbb{F}_p$ thì $dx$ cũng vậy, và @eq:ecff-legendre-count biến vết $a_p$ của $y^2 = f(x)$ thành $-a_p$ của $y^2 = f_d(x)$. Vì $4(d^2a)^3 + 27(d^3b)^2 = d^6(4a^3 + 27b^2)$, ánh xạ $(a, b) \mapsto (d^2 a, d^3 b)$ là một song ánh của tập các cặp với $4a^3 + 27b^2 \neq 0$. Trên $\mathbb{F}_5$ với $d = 2$, đường cong $y^2 = x^3 + 2x$ trở thành $y^2 = x^3 + 3x$.

::: figure fig:ecff-hasse-interval {fig=t4-ecff-hasse-interval width=0.9}
Với mỗi số nguyên $N$ trong 41 số nguyên của khoảng Hasse $[82, 122]$ cho $p = 101$, số các cặp $(a, b) \in \mathbb{F}_{101}^2$ với $4a^3 + 27b^2 \ne 0$ sao cho $y^2 = x^3 + ax + b$ có $N$ điểm. Mọi cột đều dương. 10 100 cặp này cho 700 đường cong có 102 điểm, chính là các đường cong siêu kỳ dị.
:::

::: check chk:ecff-supersingular
1. Đường cong $y^2 = x^3 + 1$ có siêu kỳ dị trên $\mathbb{F}_{11}$ không? Trên $\mathbb{F}_{13}$ thì sao?
2. Những số điểm $\#E(\mathbb{F}_3)$ nào thuộc về các đường cong siêu kỳ dị trên $\mathbb{F}_3$?
3. Hãy tìm $a_{17}$ của $y^2 = x^3 - x$ từ $17 = A^2 + B^2$, và so sánh với bảng.
:::
