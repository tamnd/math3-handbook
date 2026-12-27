---
title: "Bốn loại không gian con"
source: content/G16-symplectic-geometry/01-linear-algebra/02-slin-subspaces.md
source_hash: "717f5b2f"
translator: agent
reviewed_by: ""
---

Một tích trong đối xử như nhau với mọi mặt phẳng qua $0$. Một dạng symplectic thì không: nó là một dạng diện tích trên mặt phẳng của $q_1$ và $p_1$, và bằng không trên mặt phẳng của $q_1$ và $q_2$. Mục này phân loại mọi không gian con. Điều mới ở đây, so với A2, là một cơ sở hợp với một không gian con. Trong mục này $(V, \omega)$ là một không gian vectơ symplectic có số chiều $2n$.

## Phần bù đối với dạng

::: definition def:slin-complement (Phần bù symplectic) {lean="none: for a symplectic form this is BilinForm.orthogonal in Mathlib, and math3-lean has no tie for it yet"}
**Phần bù symplectic** của một không gian con $W \subseteq V$ là
$$ W^\omega = \{ v \in V : \omega(v, w) = 0 \text{ với mọi } w \in W \} . $$ {#eq:slin-complement}
:::

::: proposition prop:slin-complement (Các quy tắc cho phần bù) {lean="none: planned for the Lean file of this chapter"}
Cho $W$ và $U$ là các không gian con của $V$. Khi đó

1. $\dim W + \dim W^\omega = 2n$ và $W^{\omega\omega} = W$;
2. nếu $U \subseteq W$, thì $W^\omega \subseteq U^\omega$;
3. $(U + W)^\omega = U^\omega \cap W^\omega$ và $(U \cap W)^\omega = U^\omega + W^\omega$.
:::

::: proof
Ánh xạ $V \to W^*$ đưa $v$ đến $\omega(v, \cdot)|_W$ có hạt nhân $W^\omega$. Nó là toàn ánh: một hàm tuyến tính trên $W$ mở rộng được lên $V$, và mỗi hàm tuyến tính trên $V$ là $\omega(v, \cdot)$ với một $v$ nào đó. Vậy $2n = \dim W^\omega + \dim W$. Mỗi $w \in W$ thỏa mãn $\omega(w, v) = 0$ với mọi $v \in W^\omega$, nên $W \subseteq W^{\omega\omega}$. Cả hai có số chiều $2n - \dim W^\omega$, nên chúng bằng nhau.

Quy tắc 2 và nửa đầu của quy tắc 3 suy ra từ định nghĩa. Với nửa sau, áp dụng nửa đầu cho $U^\omega$ và $W^\omega$. Ta được $(U^\omega + W^\omega)^\omega = U \cap W$, và phần bù của hai vế chính là khẳng định.
:::

Khác với phần bù trực giao, $W^\omega$ có thể cắt $W$. Một đường thẳng $W$ thỏa mãn $W \subset W^\omega$ nếu $n \ge 1$, vì $\omega(v, v) = 0$. Các trường hợp cực đoan có tên riêng.

::: definition def:slin-subspaces (Bốn loại không gian con) {lean="none: Mathlib has no names for isotropic, coisotropic, symplectic and Lagrangian subspaces"}
Một không gian con $W$ của $V$ là

- một **không gian con đẳng hướng của không gian symplectic** nếu $W \subseteq W^\omega$, tức là nếu $\omega$ bằng không trên $W$;
- một **không gian con đối đẳng hướng** (coisotropic) nếu $W^\omega \subseteq W$;
- một **không gian con Lagrange** nếu $W = W^\omega$;
- một không gian con symplectic nếu $W \cap W^\omega = 0$, tức là nếu hạn chế của $\omega$ trên $W$ không suy biến.
:::

Theo @prop:slin-complement, một không gian con đẳng hướng có số chiều nhiều nhất là $n$, và một không gian con đối đẳng hướng có số chiều ít nhất là $n$. Một không gian con đẳng hướng là không gian con Lagrange khi và chỉ khi số chiều của nó là $n$. Phần bù của một không gian con đẳng hướng là đối đẳng hướng, và phần bù của một không gian con symplectic là symplectic. Trong $\mathbb{R}^{2n}$, không gian con $p = 0$, mà ta viết là $\mathbb{R}^n$, là một không gian con Lagrange, và không gian con $q = 0$ cũng vậy.

::: example ex:slin-graphs (Đồ thị của các ma trận đối xứng)
Cho $A$ là một ma trận thực $n \times n$ và $L = \{ (x, Ax) : x \in \mathbb{R}^n \}$. Khi đó $\omega_0((x, Ax), (y, Ay)) = \langle x, Ay \rangle - \langle Ax, y \rangle$. Vậy $L$ là một không gian con Lagrange khi và chỉ khi $A$ đối xứng.
:::

@fig:slin-subspaces cho thấy mọi loại không gian con của $\mathbb{R}^4$. Một mặt phẳng là một không gian con Lagrange hoặc symplectic, vì một dạng thay phiên trên một mặt phẳng hoặc bằng không, hoặc không suy biến.

::: figure fig:slin-subspaces {fig=g16-slin-subspaces width=0.9}
Các loại không gian con của $\mathbb{R}^4$, xếp theo số chiều. Mỗi hình vuông nhỏ thay cho một cơ sở symplectic $e_1, f_1$ (hàng trên) và $e_2, f_2$ (hàng dưới), và các ô được tô sinh ra không gian con. Một mũi tên nối một loại không gian con với loại của phần bù symplectic của nó.
:::

## Một cơ sở hợp với một không gian con

Hạn chế của $\omega$ trên $W$ có một hạng chẵn $2k$ và có hạt nhân $W \cap W^\omega$ với một số chiều $r$ nào đó, nên $\dim W = 2k + r$. Hai số này là các bất biến duy nhất của $W$.

::: theorem thm:slin-adapted-basis (Các cơ sở symplectic hợp với một không gian con) {lean="none: Mathlib has no symplectic bases adapted to a subspace"}
Cho $W \subseteq V$ là một không gian con, cho $\omega|_W$ có hạng $2k$, và cho $r = \dim(W \cap W^\omega)$. Khi đó $k + r \le n$, và $V$ có một cơ sở symplectic $e_1, \dots, e_n, f_1, \dots, f_n$ với
$$ W = \operatorname{span}(e_1, \dots, e_{k+r}, f_1, \dots, f_k) , \qquad W^\omega = \operatorname{span}(e_{k+1}, \dots, e_n, f_{k+r+1}, \dots, f_n) . $$ {#eq:slin-adapted}
Mỗi cơ sở symplectic của $W$ đối với dạng $\omega|_W$ mở rộng được thành một cơ sở như vậy của $V$. Nếu $W'$ là một không gian con thứ hai có cùng số chiều và cùng hạng, thì có một đẳng cấu symplectic của $V$ biến $W$ thành $W'$.
:::

::: proof
Theo @thm:form-symplectic-basis, không gian $W$ có một cơ sở $e_1, \dots, e_k, f_1, \dots, f_k, z_1, \dots, z_r$ là symplectic đối với $\omega|_W$, và các $z_j$ sinh ra $W \cap W^\omega$. Cho $S$ là bao tuyến tính của các $e_i$ và $f_i$. Nó là một không gian con symplectic, nên $S \cap S^\omega = 0$, và các số chiều cho $V = S \oplus S^\omega$. Không gian $V' = S^\omega$ là symplectic, có số chiều $2(n - k)$, và nó chứa các vectơ $z_j$. Chúng sinh ra một không gian con đẳng hướng.

Ta khẳng định rằng các vectơ độc lập $z_1, \dots, z_r$ của một không gian symplectic $V'$ với $\omega(z_i, z_j) = 0$ là các vectơ $e$ đầu tiên của một cơ sở symplectic của $V'$. Ta quy nạp theo $r$, và với $r = 0$ khẳng định này là @thm:form-symplectic-basis. Cho $r \ge 1$. Có một hàm tuyến tính trên $V'$ nhận giá trị $1$ tại $z_1$ và $0$ tại $z_2, \dots, z_r$. Nó có dạng $\omega(\cdot, f)$ với $f \in V'$, vì $\omega$ không suy biến. Mặt phẳng $S_1$ của $z_1$ và $f$ là symplectic, và các vectơ $z_2, \dots, z_r$ nằm trong không gian symplectic $V' \cap S_1^\omega$. Theo giả thiết quy nạp, không gian này có một cơ sở symplectic bắt đầu bằng chúng. Cùng với $z_1$ và $f$, đó là cơ sở mà ta muốn.

Khẳng định này cho một cơ sở symplectic của $V'$ có dạng $e_{k+1} = z_1, \dots, e_{k+r} = z_r, e_{k+r+1}, \dots, e_n, f_{k+1}, \dots, f_n$. Vậy $k + r \le n$, và cùng với cơ sở của $S$ ta có một cơ sở symplectic của $V$. Công thức thứ nhất của @eq:slin-adapted đúng. Các vectơ ở vế phải của công thức thứ hai trực giao với $W$ đối với $\omega$, và có $(n - k) + (n - k - r) = 2n - \dim W$ vectơ như vậy. Vậy chúng sinh ra $W^\omega$.

Với phát biểu cuối, lấy các cơ sở hợp với $W$ và với $W'$, có cùng $k$ và $r$. Ánh xạ tuyến tính đưa cơ sở thứ nhất đến cơ sở thứ hai là symplectic, và nó biến $W$ thành $W'$.
:::

Vậy $W$ là đẳng hướng nếu $k = 0$, đối đẳng hướng nếu $k + r = n$, là không gian con Lagrange nếu $k = 0$ và $r = n$, và là symplectic nếu $r = 0$. Nếu $W$ đẳng hướng, thì $W \subseteq \operatorname{span}(e_1, \dots, e_n)$. Vậy mỗi không gian con đẳng hướng nằm trong một không gian con Lagrange.

::: example ex:slin-coordinate-planes (Một không gian con không thuộc loại nào trong bốn loại)
Trong $\mathbb{R}^6$ cho $W$ được sinh bởi các vectơ của $q_1$, $p_1$ và $q_2$. Ở đây $k = 1$, $r = 1$ và $n = 3$. Phần bù là bao tuyến tính của các vectơ của $q_2$, $q_3$ và $p_3$. Không điều kiện nào trong bốn điều kiện đúng. Điều này không thể xảy ra trong $\mathbb{R}^4$, nơi $k + r \le 2$.
:::

## Phép rút gọn

Một không gian con đối đẳng hướng $W$ có một không gian symplectic nhỏ hơn ở bên trong. Chương 6 dùng cùng bước này cho tập mức của một ánh xạ mômen.

::: proposition prop:slin-reduction (Phép rút gọn tuyến tính) {lean="none: planned for the Lean file of this chapter"}
Cho $W \subseteq V$ là đối đẳng hướng với $\dim W = 2n - r$. Khi đó $\bar\omega([v], [w]) = \omega(v, w)$ là một dạng symplectic hoàn toàn xác định trên $\bar V = W/W^\omega$, và $\dim \bar V = 2n - 2r$. Nếu $L \subseteq V$ là một không gian con Lagrange, thì ảnh của nó
$$ \bar L = (L \cap W + W^\omega)/W^\omega $$ {#eq:slin-reduced-lagrangian}
là một không gian con Lagrange của $\bar V$.
:::

::: proof
Nếu ta cộng các vectơ của $W^\omega$ vào $v, w \in W$, giá trị $\omega(v, w)$ không đổi. Nếu $\omega(v, w) = 0$ với mọi $w \in W$, thì $v \in W^\omega$ và $[v] = 0$. Vậy $\bar\omega$ hoàn toàn xác định và không suy biến. Theo @prop:slin-complement, $\dim W^\omega = r$, và điều này cho số chiều.

Dạng $\bar\omega$ bằng không trên $\bar L$, vì $\omega$ bằng không trên $L$. Số chiều của $\bar L$ là $\dim(L \cap W) - \dim(L \cap W^\omega)$, vì $L \cap W \cap W^\omega = L \cap W^\omega$. Theo quy tắc 3 và $L^\omega = L$, ta có $(L \cap W)^\omega = L + W^\omega$. Vậy $\dim(L \cap W) = 2n - \dim(L + W^\omega) = 2n - n - r + \dim(L \cap W^\omega)$. Điều này cho $\dim \bar L = n - r$, tức là một nửa của $\dim \bar V$.
:::

Chẳng hạn, cho $W$ là siêu phẳng $p_1 = 0$ của $\mathbb{R}^4$. Khi đó $W^\omega$ là đường thẳng của $q_1$, và $\bar V$ là mặt phẳng của $q_2$ và $p_2$. Hai không gian con Lagrange $q_1 = q_2 = 0$ và $p_1 = q_2 = 0$ đều được đưa đến đường thẳng của $p_2$.

::: check chk:slin-subspaces
1. Tìm phần bù symplectic của đường thẳng sinh bởi $(1, 0, 0, 1)$ trong $\mathbb{R}^4$ với thứ tự $(q_1, q_2, p_1, p_2)$.
2. Bao tuyến tính của $(1, 0, 0, 1)$ và $(0, 1, 1, 0)$ là một không gian con Lagrange hay symplectic?
3. Một không gian con $W$ của $\mathbb{R}^{10}$ có số chiều $5$, và $\omega_0|_W$ có hạng $2$. Tìm $\dim(W \cap W^\omega)$. Hạng có thể bằng $3$ hay không?
4. $\mathbb{R}^2$ có những loại không gian con nào?
:::
