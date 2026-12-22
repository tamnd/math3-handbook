---
title: "Bài tập"
source: content/A9-lie-algebras/01-lie-algebras/exercises.md
source_hash: "cf06c988"
translator: agent
reviewed_by: ""
---

::: exercise exr:lalg-cross-basis {level=1}
Tính ba số hạng của đồng nhất thức Jacobi cho tích có hướng trên $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ và trên $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$. Giải thích vì sao @prop:lalg-jacobi-basis làm cho phép thử đầu là đủ.
:::

::: exercise exr:lalg-b2-table {level=1}
Trong $\mathfrak{b}_2$ lấy cơ sở $a = E_{11}$, $n = E_{12}$, $d = E_{22}$.

1. Viết bảng đầy đủ các móc $[u, v]$ với $u, v \in \{a, n, d\}$.
2. Liệt kê các hằng số cấu trúc khác không trong cơ sở $x_1 = a$, $x_2 = n$, $x_3 = d$.
3. Tìm đại số dẫn xuất $[\mathfrak{b}_2, \mathfrak{b}_2]$ và tâm $Z(\mathfrak{b}_2)$.
:::

::: exercise exr:lalg-dimensions {level=1}
Dùng @prop:lalg-classical-dimensions để tìm số chiều của $\mathfrak{so}_n$ và của $\mathfrak{sp}_{2n}$ với $n = 2$, $3$ và $4$. Kiểm tra rằng $\mathfrak{so}_5$ và $\mathfrak{sp}_4$ có cùng số chiều, và $\mathfrak{so}_6$ và $\mathfrak{sl}_4$ cũng vậy.
:::

::: exercise exr:lalg-dual-module {level=1}
Cho $\mathfrak{gl}_n$ tác động lên $V = k^n$ bằng phép nhân ma trận, và lên $V^*$ bằng $(x\varphi)(v) = -\varphi(xv)$, như trong @prop:lalg-new-modules.

1. Chứng minh rằng ma trận của $x$ trên $V^*$ trong cơ sở đối ngẫu là $-x^{\mathsf T}$.
2. Kiểm tra rằng $x \mapsto -x^{\mathsf T}$ là một đồng cấu $\mathfrak{gl}_n \to \mathfrak{gl}_n$, còn $x \mapsto x^{\mathsf T}$ thì không với $n = 2$ khi đặc số của $k$ khác $2$.
:::

::: exercise exr:lalg-dim-two {level=2}
Cho một chứng minh thứ hai của @prop:lalg-dim-two bằng đại số dẫn xuất. Cho $L$ có số chiều $2$ và không abel.

1. Chứng minh rằng $[L, L]$ là một đường thẳng $ky$.
2. Chọn $x$ sao cho $x, y$ là một cơ sở. Chứng minh rằng $[x, y] = cy$ với $c \ne 0$.
3. Thay $x$ bằng một bội của nó để được $[x, y] = y$.
4. Dùng số chiều của $[L, L]$ để chứng minh lại rằng $L$ không đẳng cấu với đại số abel.
:::

::: exercise exr:lalg-so3-cross {level=2}
Cho một chứng minh thứ hai của $\widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}]$ trong @prop:lalg-so3-cross từ $\hat{\mathbf{v}} \mathbf{u} = \mathbf{v} \times \mathbf{u}$ và @eq:lalg-cross-jacobi. Chỉ ra rằng cả hai ma trận đưa mọi $\mathbf{u}$ đến $(\mathbf{v} \times \mathbf{w}) \times \mathbf{u}$.
:::

::: exercise exr:lalg-derived-gl {level=2}
1. Chứng minh rằng $[\mathfrak{sl}_n, \mathfrak{sl}_n] = \mathfrak{sl}_n$ với $n \ge 3$ trên mọi trường. Dùng $[E_{ij}, E_{jl}] = E_{il}$ với $i$, $j$, $l$ khác nhau.
2. Chứng minh rằng $[\mathfrak{sl}_2, \mathfrak{sl}_2] = \mathfrak{sl}_2$ khi đặc số của $k$ khác $2$, và rằng nó là đường thẳng $kh$ trong đặc số $2$.
3. Chứng minh rằng $Z(\mathfrak{sl}_n)$ là $0$ khi đặc số không chia hết $n$, và là $kI$ khi đặc số chia hết. Hãy xem chứng minh của @prop:lalg-derived-gl dùng các đơn vị $E_{ij}$ nào.
:::

::: exercise exr:lalg-heisenberg-center {level=2}
Cho $L$ là đại số Heisenberg với cơ sở $x, y, z$.

1. Chứng minh rằng $Z(L) = [L, L] = kz$.
2. Cả $L$ và $\mathfrak{b}_2$ đều có tâm và đại số dẫn xuất có số chiều $1$. Chứng minh rằng chúng không đẳng cấu.
:::

::: exercise exr:lalg-der-two {level=2}
Cho $L$ có cơ sở $x, y$ với $[x, y] = y$. Chứng minh rằng $\operatorname{Der} L$ có số chiều $2$ và mọi phép suy dẫn là trong.
:::

::: exercise exr:lalg-gl-split {level=2}
1. Cho đặc số của $k$ không chia hết $n$. Chứng minh rằng ánh xạ $\mathfrak{gl}_n \to \mathfrak{sl}_n \times k$, $x \mapsto \left(x - \tfrac{1}{n}(\operatorname{tr} x) I, \ \operatorname{tr} x\right)$, là một đẳng cấu đại số Lie, với $k$ abel.
2. Cho $k$ có đặc số $2$. Dùng các đại số dẫn xuất để chứng minh rằng $\mathfrak{gl}_2 \not\cong \mathfrak{sl}_2 \times k$.
:::

::: exercise exr:lalg-sl2-simple {level=3}
Cho một chứng minh thứ hai của @thm:lalg-sl2-simple bằng các vectơ riêng của $\operatorname{ad} h$.

1. Cho đặc số của $k$ khác $2$. Chứng minh rằng $\operatorname{ad} h$ có các vectơ riêng $e$, $h$, $f$ với ba trị riêng khác nhau $2$, $0$, $-2$.
2. Cho $I$ là một iđêan và $x = ae + bh + cf \in I$. Tính $[h, x]$ và $[h, [h, x]]$. Chứng minh rằng $ae$, $bh$ và $cf$ nằm trong $I$.
3. Suy ra rằng một iđêan khác không chứa $e$, $h$ hoặc $f$, rồi suy ra nó là $\mathfrak{sl}_2$.
4. Bây giờ cho đặc số bằng $2$. Chứng minh rằng $x = e$, $y = f$, $z = h$ thỏa mãn các móc của đại số Heisenberg.
:::

::: exercise exr:lalg-so4 {level=3}
Cho một chứng minh thứ hai rằng $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$ trên $\mathbb{C}$. Cho $W = M_2(\mathbb{C})$.

1. Với $(a, b) \in \mathfrak{sl}_2 \times \mathfrak{sl}_2$ và $M \in W$ đặt $\rho(a, b)M = aM - Mb$. Chứng minh rằng $\rho$ là một biểu diễn của $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ trên $W$.
2. Đặt $\beta(M, N) = \operatorname{tr} M \operatorname{tr} N - \operatorname{tr}(MN)$. Chứng minh rằng $\beta$ là một dạng song tuyến tính đối xứng không suy biến, với $\beta(M, M) = 2 \det M$.
3. Với các ma trận $2 \times 2$, $\operatorname{adj} N = (\operatorname{tr} N) I - N$ và $N \operatorname{adj} N = (\operatorname{adj} N) N = (\det N) I$. Chứng minh rằng $\beta(M, N) = \operatorname{tr}(M \operatorname{adj} N)$, rồi chứng minh rằng $\beta(\rho(a, b)M, M) = 0$ với mọi $M$.
4. Suy ra rằng $\rho$ là một đẳng cấu từ $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ lên $\mathfrak{so}(W, \beta)$, và rằng đại số này là một bản sao của $\mathfrak{so}_4$.
:::

::: exercise exr:lalg-heisenberg-der {level=3}
Cho $L$ là đại số Heisenberg với cơ sở $x, y, z$. Chứng minh rằng $\operatorname{Der} L$ có số chiều $6$ và các phép suy dẫn trong tạo thành một không gian con có số chiều $2$. Sau đó chứng minh rằng ánh xạ đưa $D$ đến ánh xạ mà nó cảm sinh trên $L/kz$ là toàn ánh lên $\mathfrak{gl}_2$, với hạt nhân là các phép suy dẫn trong.
:::

::: exercise exr:lalg-so3-sl2r {level=3}
Chứng minh rằng các đại số Lie thực $\mathfrak{so}_3$ và $\mathfrak{sl}_2(\mathbb{R})$ không đẳng cấu.

1. Với một đẳng cấu $\phi : L \to L'$, chứng minh rằng $\operatorname{ad} x$ và $\operatorname{ad} \phi(x)$ có cùng các trị riêng.
2. Nhận xét rằng $\operatorname{ad} h$ có trị riêng $2$ trong $\mathfrak{sl}_2(\mathbb{R})$.
3. Dùng @prop:lalg-so3-cross để chứng minh rằng trong $\mathfrak{so}_3$ không ánh xạ $\operatorname{ad} x$ nào có trị riêng thực khác $0$. Gợi ý: $\mathbf{v} \times \mathbf{w}$ trực giao với $\mathbf{w}$.
:::

::: exercise exr:lalg-dim-three {level=4 source=erdmannwildon2006}
Chứng minh rằng mọi đại số Lie $L$ có số chiều $3$ trên $\mathbb{C}$ đẳng cấu với đúng một trong các đại số sau.

1. Đại số abel.
2. Đại số Heisenberg.
3. Tích $L_2 \times \mathbb{C}$, trong đó $L_2$ có cơ sở $x, y$ với $[x, y] = y$.
4. Đại số với cơ sở $x, y, z$ và $[x, y] = y$, $[x, z] = y + z$, $[y, z] = 0$.
5. Đại số $L_a$ với cơ sở $x, y, z$ và $[x, y] = y$, $[x, z] = az$, $[y, z] = 0$, với $a \ne 0$. Ở đây $L_a \cong L_b$ khi và chỉ khi $b = a$ hoặc $b = 1/a$.
6. $\mathfrak{sl}_2$.

Hãy làm theo số chiều của $L' = [L, L]$. Với $\dim L' = 2$, trước hết chứng minh rằng $L'$ là abel, dùng $\operatorname{tr} \operatorname{ad}[u, v] = 0$ (@prop:lalg-adjoint). Với $\dim L' = 3$, chứng minh rằng $Z(L) = 0$ và một $\operatorname{ad} x$ nào đó có một trị riêng khác không.
:::

::: exercise exr:lalg-su2 {level=4 source=stillwell2008}
Cho $SU(2)$ là nhóm các ma trận phức $2 \times 2$ $g$ với $g^{*} g = I$ và $\det g = 1$, trong đó $g^{*}$ là chuyển vị liên hợp. Cho $\mathfrak{su}_2$ là không gian thực gồm các $x$ với $x^{*} = -x$ và $\operatorname{tr} x = 0$.

1. Chứng minh rằng $e^{tx} \in SU(2)$ với $x \in \mathfrak{su}_2$ và $t \in \mathbb{R}$, và rằng $\mathfrak{su}_2$ là một đại số Lie thực có số chiều $3$.
2. Cho $\sigma_1$, $\sigma_2$, $\sigma_3$ là các ma trận có các hàng $(0, 1), (1, 0)$, các hàng $(0, -i), (i, 0)$ và các hàng $(1, 0), (0, -1)$. Đặt $u_k = -\tfrac{i}{2} \sigma_k$. Chứng minh rằng $[u_1, u_2] = u_3$, $[u_2, u_3] = u_1$ và $[u_3, u_1] = u_2$.
3. Suy ra rằng $\mathfrak{su}_2 \cong \mathfrak{so}_3$ như các đại số Lie thực.
4. Chứng minh rằng $-I$ nằm trong tâm của $SU(2)$, còn tâm của $SO(3)$ là $\{I\}$. Vậy hai nhóm không đẳng cấu.
:::

::: exercise exr:lalg-sl3-compute {level=2 compute=true}
Dùng @alg:lalg-structure-constants để tính các hằng số cấu trúc của $\mathfrak{sl}_3$ trong cơ sở gồm sáu đơn vị $E_{ij}$ với $i \ne j$, tiếp theo là $h_1 = E_{11} - E_{22}$ và $h_2 = E_{22} - E_{33}$. Bao nhiêu trong số $64$ cặp có thứ tự có móc khác không, bao nhiêu trong số $512$ hằng số khác không, và những giá trị nào xuất hiện? Chạy @alg:lalg-jacobi trên bảng này.
:::

::: exercise exr:lalg-cross-lean {level=2 lean=true}
Trong Mathlib tích có hướng của hai vectơ `u v : Fin 3 → R` là `u ⨯₃ v`. Chứng minh đồng nhất thức Jacobi @eq:lalg-cross-jacobi ở dạng này bằng `jacobi_cross`.

```lean
import Mathlib

open Matrix

example (u v w : Fin 3 → ℝ) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 := by
  sorry
```
:::
