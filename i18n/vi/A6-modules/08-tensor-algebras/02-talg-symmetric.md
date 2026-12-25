---
title: Đại số đối xứng
source: content/A6-modules/08-tensor-algebras/02-talg-symmetric.md
source_hash: "33cd430c"
translator: agent
reviewed_by: ""
---

## Làm cho các chữ cái giao hoán

Để làm cho các phần tử của $M$ giao hoán, cho $I$ là iđêan hai phía (@def:rng-ideal) của $T(M)$ sinh bởi các phần tử $x \otimes y - y \otimes x$ với $x, y \in M$. Là một môđun, $I$ được sinh bởi các tích
$$ u \otimes (x \otimes y - y \otimes x) \otimes v , $$ {#eq:talg-ideal-span}
với $u$ và $v$ thuần. Các tích này thuần nhất có bậc ít nhất là $2$, nên $I$ là tổng của các phần $I_k = I \cap T^k(M)$ của nó, và $I_0 = I_1 = 0$.

::: definition def:talg-symmetric-algebra (Đại số đối xứng)
**Đại số đối xứng** của một môđun $M$ là $S(M) = T(M)/I$. Ta viết $x_1 x_2 \cdots x_k$ cho lớp của $x_1 \otimes \dots \otimes x_k$. Phần bậc $k$ là $S^k(M) = T^k(M)/I_k$, nên
$$ S(M) = \bigoplus_{k \geq 0} S^k(M) , \qquad S^0(M) = R , \qquad S^1(M) = M . $$
:::

::: lean def:talg-symmetric-algebra
:::

Các phần tử của $M$ giao hoán với nhau và sinh ra $S(M)$, nên $S(M)$ giao hoán. Với một không gian vectơ $V$, $S^k(V)$ là lũy thừa đối xứng của @def:wedge-symmetric-power.

## Đa thức

::: theorem thm:talg-polynomials (Đại số đối xứng và đa thức)
1. Cho $A$ là một $R$-đại số giao hoán và $f: M \to A$ là một ánh xạ tuyến tính. Có đúng một đồng cấu đại số $S(M) \to A$ trùng với $f$ trên $M$.
2. Cho $M$ là môđun tự do có cơ sở $e_1, \dots, e_n$. Khi đó $S(M) \cong R[x_1, \dots, x_n]$, với $e_i \mapsto x_i$, và $S^k(M)$ là tự do có hạng $\binom{n+k-1}{k}$.
:::

::: proof
1. Cho $F: T(M) \to A$ là đồng cấu của @thm:talg-universal. Khi đó $F(x \otimes y - y \otimes x) = f(x)f(y) - f(y)f(x) = 0$, vì $A$ giao hoán. Vậy $I \subseteq \ker F$, và $F$ cho một đồng cấu $S(M) \to A$ như trong @prop:rquo-universal. Đồng cấu này duy nhất, vì $M$ sinh ra $S(M)$.
2. Phần 1 cho $\Phi: S(M) \to R[x_1, \dots, x_n]$ với $\Phi(e_i) = x_i$, và @prop:pring-universal, áp dụng một lần cho mỗi biến, cho $\Psi$ theo chiều ngược lại với $\Psi(x_i) = e_i$. Cả hai ánh xạ hợp đều giữ cố định các phần tử sinh, nên chúng là ánh xạ đồng nhất. $\Phi$ biến $S^k(M)$ lên không gian sinh bởi các đơn thức $x_1^{a_1} \cdots x_n^{a_n}$ với $\sum a_i = k$. Một đơn thức như vậy là một hàng gồm $k$ ngôi sao và $n - 1$ vạch ngăn, nên có $\binom{n+k-1}{k}$ đơn thức như vậy.
:::

::: lean thm:talg-polynomials
:::

Vậy $S(R^n)$ là vành đa thức mà không cần chọn biến (@fig:talg-symmetric).

::: figure fig:talg-symmetric {fig=a6-talg-symmetric width=0.9}
(a) Các đơn thức $x^a y^b$ của $S(R^2)$ dưới dạng các điểm lưới; đường chéo $a + b = k$ là một cơ sở của $S^k$. (b) Bốn từ của $T^2(R^2)$ cho ba phần tử của $S^2(R^2)$.
:::

## Một môđun có xoắn

::: example ex:talg-sym-z2 (Đại số đối xứng của $\mathbb{Z}/2$ trên $\mathbb{Z}$)
Cho $R = \mathbb{Z}$ và $M = \mathbb{Z}/2$, sinh bởi $e = 1$. Theo @prop:tnsm-cyclic-groups và quy nạp, $T^k(M) \cong \mathbb{Z}/2$ được sinh bởi $e^{\otimes k}$ với $k \geq 1$. Vậy
$$ T(\mathbb{Z}/2) = \mathbb{Z} \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \dots , $$
với $e^{\otimes p} e^{\otimes q} = e^{\otimes (p+q)}$. Mỗi phần tử của $M$ là $0$ hoặc $e$, nên luôn có $x \otimes y - y \otimes x = 0$, $I = 0$ và $S(\mathbb{Z}/2) = T(\mathbb{Z}/2)$. Iđêan $(2x)$ chứa các đa thức có hệ số tự do $0$ và mọi hệ số đều chẵn. Vậy $n \notin (2x)$ với $n \neq 0$ và $x^k \notin (2x)$, và $\mathbb{Z}[x]/(2x) = \mathbb{Z} \oplus \bigoplus_{k \geq 1} (\mathbb{Z}/2)\, x^k$. Vậy $e^{\otimes k} \mapsto x^k$ là một đẳng cấu $S(\mathbb{Z}/2) \cong \mathbb{Z}[x]/(2x)$. Vành này không phải là một miền nguyên.
:::

Tổng quát, nếu $M$ có các phần tử sinh $e_i$ và ma trận trình bày $(a_{ij})$, thì $S(M) = R[x_1, \dots, x_n]/(\sum_i a_{ij} x_i)_j$ (@exr:talg-presented-symmetric).

::: check chk:talg-symmetric
1. Tìm hạng của $S^3(\mathbb{Z}^2)$ và $S^3(\mathbb{Z}^3)$, và liệt kê một cơ sở của mỗi môđun.
2. Khai triển $(x + y)^3$ trong $S(\mathbb{Z}^2)$, và so sánh với câu trả lời của bạn cho @chk:talg-tensor-algebra.
3. Mô tả $S(\mathbb{Z}/3)$ trên $\mathbb{Z}$ như một thương của $\mathbb{Z}[x]$.
:::
