---
title: R[x] là một UFD
source: content/A4-rings/05-polynomial-rings/06-pring-ufd.md
source_hash: "a041c959"
translator: agent
reviewed_by: ""
---

Vành $\mathbb{Z}[x]$ không phải một PID, vì iđêan $(2, x)$ không phải iđêan chính (@exr:pring-two-x). Vậy chuỗi của Chương 4, từ miền Euclid tới PID tới UFD, không thể chỉ ra rằng $\mathbb{Z}[x]$ có phân tích duy nhất. Bổ đề Gauss cho một chứng minh trực tiếp. Nó dùng được cho $R[x]$ trên mọi UFD $R$, và bằng quy nạp cho các đa thức nhiều biến.

Như trước, $R$ là một UFD và $K = \operatorname{Frac} R$. Theo @cor:ufd-polynomial-field, $K[x]$ là một PID, nên nó là một UFD, và các phần tử bất khả quy của nó là nguyên tố (@prop:ufd-ufd-irreducible-prime). Chứng minh chuyển sự kiện này từ $K[x]$ xuống $R[x]$.

## Các phần tử bất khả quy của R[x]

::: proposition prop:pring-irreducibles (Các phần tử bất khả quy của R[x])
Một phần tử của $R[x]$ bất khả quy khi và chỉ khi nó thuộc một trong hai loại:

1. một hằng số $p \in R$ bất khả quy trong $R$;
2. một đa thức nguyên bản có bậc ít nhất là $1$ bất khả quy trong $K[x]$.

Mỗi phần tử thuộc cả hai loại đều nguyên tố trong $R[x]$.
:::

::: proof
Cho $f$ bất khả quy trong $R[x]$. Nếu $\deg f = 0$, thì $f = p \in R$. Một phân tích $p = ab$ trong $R$ cũng là một phân tích trong $R[x]$, và các phần tử khả nghịch của $R[x]$ là các phần tử khả nghịch của $R$ (@prop:pring-units). Vậy $p$ bất khả quy trong $R$. Nếu $\deg f \geq 1$, viết $f = \operatorname{cont}(f) f_1$. Nhân tử $f_1$ không khả nghịch, vì nó có bậc ít nhất là $1$. Vậy $\operatorname{cont}(f)$ khả nghịch, và $f$ là nguyên bản. Khi đó $f$ bất khả quy trong $K[x]$ theo @prop:pring-irreducible-over-fraction-field.

Ngược lại, cho $p \in R$ bất khả quy trong $R$, và cho $p = gh$ trong $R[x]$. Tổng các bậc bằng $0$ (@prop:pring-degree), nên $g$ và $h$ thuộc $R$, và một trong hai là phần tử khả nghịch. Các phần tử loại 2 bất khả quy trong $R[x]$ theo @prop:pring-irreducible-over-fraction-field.

Bây giờ ta chỉ ra rằng mỗi phần tử là nguyên tố. Cho $p \in R$ bất khả quy. Nó nguyên tố trong $R$ theo @prop:ufd-ufd-irreducible-prime. Một hằng số chia hết một đa thức trong $R[x]$ khi và chỉ khi nó chia hết nội dung. Nếu $p \mid gh$ trong $R[x]$, thì $p$ chia hết $\operatorname{cont}(gh) \sim \operatorname{cont}(g) \operatorname{cont}(h)$ (@prop:pring-content-product). Vậy $p$ chia hết $\operatorname{cont}(g)$ hoặc $\operatorname{cont}(h)$, và khi đó $p \mid g$ hoặc $p \mid h$.

Cho $f$ thuộc loại 2, và cho $f \mid gh$ trong $R[x]$. Khi đó $f \mid gh$ trong $K[x]$, ở đó $f$ bất khả quy và do đó nguyên tố. Vậy $f$ chia hết $g$ hoặc $h$ trong $K[x]$, chẳng hạn $g$. Vì $f$ nguyên bản, $f$ chia hết $g$ trong $R[x]$ theo @lem:pring-divides-primitive.
:::

::: lean prop:pring-irreducibles
:::

Trong $\mathbb{Z}[x]$ các phần tử bất khả quy là các số nguyên tố $\pm 2, \pm 3, \pm 5, \dots$ và các đa thức nguyên bản bất khả quy trên $\mathbb{Q}$, chẳng hạn $x + 1$, $2x + 3$ và $x^2 + 1$. Đa thức $2x + 2$ không thuộc loại nào.

## Định lý

::: theorem thm:pring-ufd (R[x] là một UFD)
Nếu $R$ là một UFD, thì $R[x]$ là một UFD.
:::

::: proof
Vành $R[x]$ là một miền nguyên (@prop:pring-degree). Theo @prop:ufd-prime-criterion và @prop:pring-irreducibles, chỉ cần chỉ ra rằng mọi phần tử khác không và không khả nghịch $f$ của $R[x]$ là một tích các phần tử bất khả quy.

Viết $f = c f_1$ với $c = \operatorname{cont}(f)$ và $f_1$ nguyên bản. Nếu $c$ không khả nghịch, nó là một tích các phần tử bất khả quy của $R$, và chúng bất khả quy trong $R[x]$. Còn lại là phân tích $f_1$ khi $\deg f_1 \geq 1$. Ta dùng quy nạp theo bậc. Nếu $f_1$ bất khả quy, ta xong. Trong trường hợp ngược lại $f_1 = gh$ với $g$ và $h$ không khả nghịch. Không nhân tử nào là hằng số: một nhân tử hằng chia hết mọi hệ số của $f_1$, nên nó khả nghịch, vì $f_1$ nguyên bản. Vậy $g$ và $h$ có bậc ít nhất là $1$ và nhỏ hơn $\deg f_1$. Cả hai đều nguyên bản, vì một phần tử nguyên tố chia hết mọi hệ số của $g$ thì chia hết mọi hệ số của $f_1$. Theo quy nạp, $g$ và $h$ là tích các phần tử bất khả quy, và $f_1$ cũng vậy.
:::

::: lean thm:pring-ufd
:::

Chứng minh cũng cho biết cách phân tích $f$ trong $R[x]$. Phân tích nội dung trong $R$, và phân tích phần nguyên bản trong $K[x]$. Sau đó điều chỉnh các nhân tử trên $K$ thành các đa thức nguyên bản trên $R$, như trong @prop:pring-irreducible-over-fraction-field.

::: example ex:pring-ufd-factor (Một phân tích trong Z[x])
Cho $f = 4x^4 - 4$. Nội dung của nó là $4 = 2 \cdot 2$, và phần nguyên bản của nó là $x^4 - 1 = (x - 1)(x + 1)(x^2 + 1)$. Nhân tử bậc hai có bậc $2$ và không có nghiệm hữu tỉ, vì $x^2 + 1 > 0$, nên nó bất khả quy trên $\mathbb{Q}$. Vậy
$$ 4x^4 - 4 = 2 \cdot 2 \cdot (x - 1)(x + 1)(x^2 + 1) $$
là phân tích của $f$ thành các phần tử bất khả quy của $\mathbb{Z}[x]$. Một phân tích khác, chẳng hạn $(-2) \cdot 2 \cdot (1 - x)(x + 1)(x^2 + 1)$, chỉ khác nó bởi các phần tử khả nghịch $\pm 1$ và thứ tự các nhân tử.
:::

## Nhiều biến

Vì $R[x, y] = R[x][y]$ (@sec:pring-several), định lý lại áp dụng được.

::: corollary cor:pring-z-ufd (Các vành đa thức là UFD)
Nếu $R$ là một UFD, thì $R[x_1, \dots, x_n]$ là một UFD với mọi $n$. Đặc biệt, $\mathbb{Z}[x_1, \dots, x_n]$ và $F[x_1, \dots, x_n]$ với một trường $F$ là các UFD. Các vành $\mathbb{Z}[x]$ và $F[x, y]$ là các UFD không phải PID.
:::

::: proof
Dùng quy nạp theo $n$, với $R[x_1, \dots, x_n] = R[x_1, \dots, x_{n-1}][x_n]$ và @thm:pring-ufd. Vành $\mathbb{Z}$ là một UFD theo F1, và một trường là một UFD không có phần tử khác không và không khả nghịch nào. Các iđêan $(2, x)$ của $\mathbb{Z}[x]$ và $(x, y)$ của $F[x, y]$ không phải iđêan chính (@exr:pring-two-x và @prop:pring-not-principal).
:::

::: lean cor:pring-z-ufd
:::

@fig:pring-hierarchy đặt các vành này vào chuỗi của Chương 4. Trong một UFD không phải PID, ước chung lớn nhất vẫn tồn tại, nhưng đẳng thức Bézout có thể không đúng. Trong $\mathbb{Z}[x]$, $\gcd(2, x) = 1$, nhưng $1$ không thuộc iđêan $(2, x)$, nên $1 \neq 2g + xh$ với mọi $g$ và $h$ trong $\mathbb{Z}[x]$.

::: figure fig:pring-hierarchy {fig=a4-pring-hierarchy width=0.85}
Chuỗi các lớp miền nguyên của Chương 4, với các vành đa thức được đặt vào. Trái: các lớp lồng nhau, với $\mathbb{Z}$ và $F[x]$ trong số các miền Euclid, và $\mathbb{Z}[x]$ và $F[x, y]$ trong số các UFD không phải PID. Phải: các mũi tên mà @thm:pring-ufd vẽ từ một UFD $R$ tới $R[x]$ và từ $R[x]$ tới $R[x, y]$.
:::

::: example ex:pring-circle (Một đa thức bất khả quy hai biến)
Cho $f = x^2 + y^2 - 1$ trong $\mathbb{R}[x, y] = \mathbb{R}[x][y]$. Như một đa thức theo $y$ trên $R = \mathbb{R}[x]$, nó là monic, nên nguyên bản. Nó có bậc $2$ theo $y$, nên nó khả quy trên $K = \mathbb{R}(x)$ khi và chỉ khi nó có một nghiệm $y = r$ trong $K$, tức là khi $1 - x^2 = r^2$. Một nghiệm như vậy sẽ thuộc $R$, theo @cor:pring-rational-roots. Nhưng $1 - x^2 = (1 - x)(1 + x)$ có hai nhân tử bất khả quy khác nhau, mỗi nhân tử có số mũ $1$, nên nó không phải một bình phương trong UFD $\mathbb{R}[x]$. Vậy $f$ bất khả quy trong $\mathbb{R}[x, y]$, và iđêan $(x^2 + y^2 - 1)$ là nguyên tố.
:::

::: check chk:pring-ufd
1. Phân tích $6x^2 - 6$ thành các phần tử bất khả quy của $\mathbb{Z}[x]$.
2. Phần tử nào trong $3$, $3x$, $3x + 3$ và $3x + 1$ bất khả quy trong $\mathbb{Z}[x]$?
3. Chỉ ra rằng $x - y$ bất khả quy trong $\mathbb{Q}[x, y]$.
:::
