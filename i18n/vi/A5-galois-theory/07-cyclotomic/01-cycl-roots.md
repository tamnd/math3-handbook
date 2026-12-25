---
title: Các căn của đơn vị trong một trường
source: content/A5-galois-theory/07-cyclotomic/01-cycl-roots.md
source_hash: "e39fed32"
translator: agent
reviewed_by: ""
---

S23 đã vẽ các căn bậc $n$ của đơn vị trong $\mathbb{C}$ như các đỉnh của một đa giác đều $n$ cạnh. Mục này xét chúng trong một trường bất kỳ. Số các căn phụ thuộc vào đặc số, và nhóm mà chúng tạo thành luôn là cyclic.

## Nhóm các căn của đơn vị

Cho $F$ là một trường và $n \geq 1$. Một [[root-of-unity|căn bậc $n$ của đơn vị]] trong $F$ là một phần tử $a$ với $a^n = 1$. Tích và nghịch đảo của các phần tử như vậy lại là các căn bậc $n$ của đơn vị, nên chúng tạo thành một nhóm con của $F^\times$.

::: proposition prop:cycl-roots-cyclic (Các căn của đơn vị tạo thành một nhóm cyclic)
Cho $F$ là một trường và $n \geq 1$. Các căn bậc $n$ của đơn vị trong $F$ tạo thành một nhóm cyclic, và cấp của nó chia hết $n$.

1. Nếu đặc số của $F$ không chia hết $n$ và $x^n - 1$ phân rã trên $F$, thì nhóm có đúng $n$ phần tử.
2. Nếu $F$ có đặc số $p$ và $n = p^k m$ với $p \nmid m$, thì các căn bậc $n$ của đơn vị chính là các căn bậc $m$ của đơn vị.
:::

::: proof
Các nghiệm của $x^n - 1$ trong $F$ có không quá $n$ phần tử, nên chúng tạo thành một nhóm con hữu hạn của $F^\times$. Nhóm con này cyclic theo @prop:fab-field-cyclic. Cho $m$ là cấp của nó và $g$ là một phần tử sinh. Khi đó $g$ có cấp $m$ và $g^n = 1$, nên $m \mid n$.

1. Đạo hàm của $x^n - 1$ là $nx^{n-1}$, và $n \neq 0$ trong $F$. Nghiệm duy nhất có thể có của nó là 0, mà 0 không là nghiệm của $x^n - 1$. Theo @thm:sepn-multiple-root, $x^n - 1$ không có nghiệm bội. Nó phân rã trên $F$, nên nó có $n$ nghiệm phân biệt trong $F$.
2. Nhờ ánh xạ Frobenius, $x^n - 1 = (x^m - 1)^{p^k}$ trong $F[x]$. Vậy $a^n = 1$ đúng khi $a^m = 1$.
:::

::: lean prop:cycl-roots-cyclic
:::

Trong $\mathbb{C}$, nhóm này sinh bởi $\zeta_n = e^{2\pi i/n}$, và các phần tử của nó là các lũy thừa $\zeta_n^k$ với $0 \leq k < n$. Trong $\mathbb{F}_{13}$, các căn bậc mười hai của đơn vị là cả mười hai phần tử khác không, và 2 sinh ra chúng. Các căn bậc bốn của đơn vị trong $\mathbb{F}_{13}$ là $1, 5, 12, 8$, các lũy thừa của 5. Trong $\mathbb{R}$ chỉ có $1$ và $-1$ là căn của đơn vị, vì $x^n - 1$ không phân rã trên $\mathbb{R}$ khi $n \geq 3$.

## Các căn nguyên thủy của đơn vị

Một căn bậc $n$ của đơn vị $\zeta$ là một [[primitive-root-of-unity|căn nguyên thủy]] bậc $n$ của đơn vị khi cấp của nó trong $F^\times$ đúng bằng $n$. Khi đó $1, \zeta, \dots, \zeta^{n-1}$ phân biệt, và chúng là tất cả các căn bậc $n$ của đơn vị trong $F$.

Giả sử đặc số không chia hết $n$ và $x^n - 1$ phân rã trên $F$. Nhóm các căn bậc $n$ là cyclic cấp $n$. Theo @cor:cos-generators, nó có $\varphi(n)$ phần tử sinh, nên $F$ có đúng $\varphi(n)$ căn nguyên thủy bậc $n$ của đơn vị. Nếu $\zeta$ là một trong số đó, thì các căn còn lại là các $\zeta^a$ với $\gcd(a, n) = 1$.

::: pitfall pit:cycl-char-p (Không có căn nguyên thủy bậc p trong đặc số p)
Trong đặc số $p$, đa thức $x^p - 1$ bằng $(x - 1)^p$, nên 1 là nghiệm duy nhất của nó. Một trường có đặc số $p$ không có căn nguyên thủy bậc $p$ nào của đơn vị. Phép đếm $\varphi(n)$ cần $p \nmid n$.
:::

Mỗi căn bậc $n$ của đơn vị $a$ có một cấp $d$ nào đó, và $d$ chia hết $n$. Khi đó $a$ là một căn nguyên thủy bậc $d$ của đơn vị. Vậy các căn bậc $n$ của đơn vị chia thành các lớp, mỗi lớp ứng với một ước $d$ của $n$. Trong $\mathbb{C}$ với $n = 12$, các lớp có $\varphi(1), \varphi(2), \varphi(3), \varphi(4), \varphi(6), \varphi(12) = 1, 1, 2, 2, 2, 4$ phần tử. Tổng của chúng là 12, như @prop:cos-phi-sum nói.

## Các trường chia đường tròn

::: definition def:cycl-cyclotomic-field (Trường chia đường tròn)
Cho $n \geq 1$ và $\zeta_n = e^{2\pi i/n}$. **Trường chia đường tròn** cấp $n$ là $\mathbb{Q}(\zeta_n) \subset \mathbb{C}$.
:::

::: lean def:cycl-cyclotomic-field
:::

Tên gọi này có nghĩa là “chia đường tròn”, vì các căn $\zeta_n^k$ chia đường tròn đơn vị thành $n$ cung bằng nhau. Mỗi nghiệm của $x^n - 1$ là một lũy thừa của $\zeta_n$, nên $\mathbb{Q}(\zeta_n)$ là trường phân rã của $x^n - 1$ trên $\mathbb{Q}$. Đa thức $x^n - 1$ tách được, nên $\mathbb{Q}(\zeta_n)$ là Galois trên $\mathbb{Q}$ theo @thm:ftgt-galois-equiv. Mọi căn nguyên thủy bậc $n$ $\zeta$ đều sinh ra cùng một trường, vì $\zeta_n$ là một lũy thừa của $\zeta$.

::: example ex:cycl-small-fields (Các trường chia đường tròn đầu tiên)
1. $\mathbb{Q}(\zeta_1) = \mathbb{Q}(\zeta_2) = \mathbb{Q}$, vì $\zeta_1 = 1$ và $\zeta_2 = -1$.
2. $\zeta_3 = (-1 + \sqrt{-3})/2$, nên $\mathbb{Q}(\zeta_3) = \mathbb{Q}(\sqrt{-3})$.
3. $\zeta_4 = i$, nên $\mathbb{Q}(\zeta_4) = \mathbb{Q}(i)$.
4. $\zeta_6 = -\zeta_3^2$ và $\zeta_3 = \zeta_6^2$, nên $\mathbb{Q}(\zeta_6) = \mathbb{Q}(\zeta_3)$. Tổng quát, với $n$ lẻ, $-\zeta_n$ là một căn nguyên thủy bậc $2n$ của đơn vị, nên $\mathbb{Q}(\zeta_{2n}) = \mathbb{Q}(\zeta_n)$.
5. $\zeta_8 = (1 + i)/\sqrt 2$. Vậy $\zeta_8 + \zeta_8^{-1} = \sqrt 2$ và $\zeta_8^2 = i$, và $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$.
:::

Các bậc trong ví dụ là 1, 2, 2, 2 và 4, và trong mỗi trường hợp bậc đều là $\varphi(n)$. @sec:cycl-irreducible chứng minh rằng $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$ với mọi $n$.

::: check chk:cycl-roots
1. Liệt kê các căn nguyên thủy bậc tám của đơn vị trong $\mathbb{C}$, và các căn nguyên thủy bậc bốn của đơn vị trong $\mathbb{F}_{13}$.
2. $\mathbb{F}_{17}$ chứa bao nhiêu căn bậc $n$ của đơn vị với $n = 8$, $n = 12$ và $n = 17$?
3. Chứng tỏ rằng $\mathbb{Q}(\zeta_{10}) = \mathbb{Q}(\zeta_5)$.
:::
