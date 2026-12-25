---
title: Các ví dụ
source: content/A6-modules/12-jacobson-radical/02-jrad-examples.md
source_hash: "d288edc4"
translator: agent
reviewed_by: ""
---

## Iđêan nil và iđêan lũy linh

::: definition def:jrad-nil-ideal (Iđêan nil và iđêan lũy linh)
Một iđêan trái $I$ của $R$ là một **iđêan nil** khi mỗi phần tử của $I$ đều lũy linh. Nó là một **iđêan lũy linh** khi $I^m = 0$ với một $m \geq 1$ nào đó, trong đó $I^m$ là tập các tổng của các tích $x_1 \cdots x_m$ với mọi $x_i \in I$.
:::

::: lean def:jrad-nil-ideal
:::

Một iđêan trái lũy linh là nil, vì $x^m \in I^m$. Điều ngược lại sai. Trong $R = k[x_1, x_2, \dots]/(x_1^2, x_2^3, x_3^4, \dots)$, cho $I$ là iđêan sinh bởi các $x_i$. Mỗi phần tử của $I$ là một đa thức theo hữu hạn phần tử lũy linh giao hoán với nhau, có hệ số tự do $0$, nên nó lũy linh. Nhưng $x_n^n \neq 0$ nằm trong $I^n$, nên $I^n \neq 0$ với mỗi $n$.

::: proposition prop:jrad-nil-in-radical (Các iđêan nil nằm trong căn)
Mỗi iđêan trái nil $I$ của $R$ nằm trong $J(R)$.
:::

::: proof
Cho $x \in I$ và $r \in R$. Khi đó $rx \in I$ lũy linh, nên $1 - rx$ khả nghịch theo @prop:jrad-unit-criterion. Theo @thm:jrad-characterizations, $x \in J(R)$.
:::

::: lean prop:jrad-nil-in-radical
:::

Trong một vành giao hoán, các phần tử lũy linh tạo thành một iđêan, nên chúng nằm trong $J(R)$.

## Số nguyên và vành địa phương

**Các số nguyên.** Các iđêan tối đại của $\mathbb{Z}$ là các $p\mathbb{Z}$, và $\bigcap_p p\mathbb{Z} = 0$. Vậy $J(\mathbb{Z}) = 0$. Tuy vậy $\mathbb{Z}$ không nửa đơn: mỗi iđêan $n\mathbb{Z} \neq 0$ chứa iđêan nhỏ hơn $2n\mathbb{Z}$, nên $\mathbb{Z}$ không có iđêan trái đơn nào. Một vành có căn bằng $0$ không nhất thiết nửa đơn.

**Các vành $\mathbb{Z}/n$.** Cho $n \geq 2$, và cho $r$ là tích của các số nguyên tố phân biệt $p$ chia hết $n$. Các iđêan tối đại của $\mathbb{Z}/n$ là các $p\mathbb{Z}/n$ với $p \mid n$, nên
$$ J(\mathbb{Z}/n) = \bigcap_{p \mid n} p\mathbb{Z}/n = r\mathbb{Z}/n . $$
Đây cũng là các phần tử lũy linh: $x$ lũy linh modulo $n$ đúng khi mọi ước nguyên tố của $n$ đều chia hết $x$. Vậy $J(\mathbb{Z}/n) = 0$ đúng khi $n$ không có ước chính phương. Với $n = 72$ ta có $r = 6$, $J^2 = (36)$, $J^3 = 0$ và $(\mathbb{Z}/72)/J \cong \mathbb{Z}/6$.

**Vành địa phương.** Cho $R$ là vành địa phương, với $\mathfrak{m}$ là tập các phần tử không khả nghịch (@def:flen-local-ring). Theo @prop:flen-local-ideal, $\mathfrak{m}$ là iđêan trái tối đại duy nhất, nên $J(R) = \mathfrak{m}$, và $R/J(R)$ là một vành chia. Ngược lại, cho $R/J(R)$ là một vành chia. Khi đó $R \neq 0$. Mỗi $u \notin J(R)$ có ảnh khả nghịch, nên $u$ khả nghịch theo @prop:jrad-unit-criterion. Hơn nữa $J(R)$ là một iđêan trái thực sự, nên nó không chứa phần tử khả nghịch nào. Vậy các phần tử không khả nghịch chính là $J(R)$, và tổng của hai phần tử không khả nghịch là không khả nghịch. Vậy $R$ là vành địa phương.

Vậy $J(k[[x]]) = (x)$, vì một chuỗi lũy thừa khả nghịch đúng khi hệ số tự do của nó khác $0$. Tương tự, $J(\mathbb{Z}_{(p)}) = p\mathbb{Z}_{(p)}$ và $J(\mathbb{Z}/p^k) = (p)$. Trong $k[[x]]$, căn không phải là nil: $x^m \neq 0$ với mỗi $m$.

## Ma trận tam giác

Cho $T_n(k)$ là vành các ma trận tam giác trên cấp $n \times n$ trên một trường $k$, và $N_n$ là tập các ma trận tam giác trên ngặt.

::: proposition prop:jrad-triangular (Căn của một vành tam giác) {lean="none: chứng minh cần vành các ma trận tam giác trên và một phép đếm các phần tử của các lũy thừa của phần tam giác trên ngặt, một phép tính dài mà Lean chưa có"}
$J(T_n(k)) = N_n$. Lũy thừa $N_n^i$ là tập các ma trận $a$ với $a_{jl} = 0$ trừ khi $l - j \geq i$, nên $N_n^n = 0$ và $\dim_k N_n^i = (n - i)(n - i + 1)/2$.
:::

::: proof
Ánh xạ $f : T_n(k) \to k^n$ giữ lại đường chéo là một đồng cấu vành toàn ánh với hạt nhân $N_n$, nên $N_n$ là một iđêan hai phía. Tích $ab$ của $a \in N_n^i$ và $b \in N_n$ có các phần tử $(ab)_{jl} = \sum_m a_{jm} b_{ml}$, và một số hạng khác không chỉ khi $m - j \geq i$ và $l - m \geq 1$. Vậy các phần tử của $ab$ bằng không trừ khi $l - j \geq i + 1$. Ngược lại $E_{jl} = E_{j,j+1} E_{j+1,l}$, nên bằng quy nạp theo $i$, mỗi $E_{jl}$ với $l - j \geq i$ nằm trong $N_n^i$. Số các vị trí với $l - j \geq i$ là $(n - i) + (n - i - 1) + \dots + 1$. Nói riêng $N_n^n = 0$, nên $N_n \subseteq J(T_n(k))$ theo @prop:jrad-nil-in-radical.

Các iđêan tối đại của $k^n$ là hạt nhân của $n$ ánh xạ tọa độ, và giao của chúng là $0$, nên $J(k^n) = 0$. Theo @prop:jrad-quotient, $f(J(T_n(k))) \subseteq J(k^n) = 0$, nên $J(T_n(k)) \subseteq \ker f = N_n$.
:::

Với $T_4(k)$, căn $J$ có số chiều $6$, $J^2$ có số chiều $3$, $J^3 = k E_{14}$ và $J^4 = 0$ (@fig:jrad-triangular). Các thương $T_4(k)/J$, $J/J^2$, $J^2/J^3$ và $J^3$ có số chiều $4$, $3$, $2$ và $1$.

::: figure fig:jrad-triangular {fig=a6-jrad-triangular width=0.95}
Các lũy thừa của căn $J$ của $T_4(k)$. Các chấm tô màu nhấn là các vị trí có thể khác không: $6$ trong $J$, $3$ trong $J^2$ và $1$ trong $J^3$. Mỗi lũy thừa mất đi đường chéo gần đường chéo chính nhất, và $J^4 = 0$.
:::

## Đại số nhóm của nhóm cyclic

Cho $k$ là một trường có đặc số $p$, và cho $C_n = \langle g \rangle$. Theo @def:lmod-group-algebra, $k[C_n] \cong k[t]/(t^n - 1)$, với $t = g$. Viết $n = p^a m$ với $p \nmid m$, và $q = p^a$. Vì $(u - 1)^p = u^p - 1$ trong đặc số $p$, ta được $t^n - 1 = (t^m - 1)^q$.

::: proposition prop:jrad-group-algebra (Căn của đại số nhóm cyclic) {lean="none: chứng minh cần đại số nhóm của một nhóm cyclic như một thương của một vành đa thức và một phân tích thành nhân tử trong đặc số p, một lập luận dài mà Lean chưa có"}
Cho $\operatorname{char} k = p$ và $n = qm$ như trên, và cho $h = t^m - 1$. Khi đó $J(k[C_n]) = (h)$, lũy thừa $J^i$ là $(h^i)$, và $J^i/J^{i+1}$ có số chiều $m$ với $0 \leq i < q$. Vậy $J^q = 0$ và $J^{q-1} \neq 0$. Nói riêng $J(\mathbb{F}_p[C_p]) = (g - 1)$.
:::

::: proof
Cho $A = k[t]/(h^q)$ và $I = (h)$. Khi đó $I^i = (h^i)$, và $I^q = 0$, nên $I \subseteq J(A)$ theo @prop:jrad-nil-in-radical. Thương là $A/I \cong k[t]/(h)$. Đạo hàm $h' = mt^{m-1}$ khác $0$, vì $m \neq 0$ trong $k$, và $\gcd(h, h') = 1$. Vậy $h$ không có nhân tử lặp, và $k[t]/(h)$ là một tích các trường theo @thm:rcrt-crt. Căn của nó bằng $0$, như với $k^n$ ở trên. Theo @prop:jrad-quotient, ảnh của $J(A)$ trong $A/I$ là $0$, nên $J(A) = I$. Cuối cùng, $(h^i)/(h^q)$ có số chiều $qm - im$, nên mỗi tầng $J^i/J^{i+1}$ có số chiều $m$.
:::

Với $\mathbb{F}_3[C_3]$, căn $J$ có cơ sở $g - 1$, $(g - 1)^2$, và $J^2$ được sinh bởi $(g - 1)^2 = 1 + g + g^2$, tổng các phần tử của nhóm. Mỗi tầng có số chiều $1$ (@fig:jrad-group-algebra). Với $\mathbb{F}_2[C_6]$, ta có $q = 2$ và $m = 3$: căn là $(g^3 - 1)$, với hai tầng có số chiều $3$.

::: figure fig:jrad-group-algebra {fig=a6-jrad-group-algebra width=0.8}
Chuỗi căn của $\mathbb{F}_3[C_3]$, với $J = (g - 1)$. Đại số có số chiều $3$, căn $J$ có số chiều $2$ và $J^2$, sinh bởi $1 + g + g^2$, có số chiều $1$. Mỗi bước xuống bớt đi một chiều, và $J^3 = 0$.
:::

::: check chk:jrad-examples
1. Hãy tìm $J(\mathbb{Z}/45)$ và $m$ nhỏ nhất với $J^m = 0$.
2. Hãy tìm số chiều của $J$ và $J^2$ với $T_3(k)$.
3. Hãy tìm $J(\mathbb{F}_5[C_{10}])$ và số chiều của các tầng của nó.
:::
