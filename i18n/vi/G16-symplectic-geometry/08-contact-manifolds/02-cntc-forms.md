---
title: "Dạng tiếp xúc và trường Reeb"
source: content/G16-symplectic-geometry/08-contact-manifolds/02-cntc-forms.md
source_hash: "48e714f7"
translator: agent
reviewed_by: ""
---

G4 định nghĩa các dạng tiếp xúc trong số chiều $3$ (@def:frb-contact-form). Mục này mở rộng định nghĩa đó cho mọi số chiều lẻ. Một dạng tiếp xúc cho hai thứ: một trường siêu phẳng và một trường vectơ cắt ngang các siêu phẳng đó. Trường siêu phẳng vẫn giữ nguyên khi ta nhân dạng với một hàm, còn trường vectơ thì không.

## Các dạng tiếp xúc

Cho $\alpha$ là một 1-dạng trên một đa tạp $N$ có số chiều $2n + 1$, với $n \ge 0$. Tại một điểm mà $\alpha \ne 0$, hạt nhân $\xi = \ker\alpha$ là một siêu phẳng trong không gian tiếp xúc, có số chiều $2n$.

::: definition def:cntc-contact-form (Dạng tiếp xúc, số chiều lẻ bất kỳ) {lean="none: Mathlib has no differential forms on manifolds"}
Một *dạng tiếp xúc* trên $N$ là một 1-dạng $\alpha$ với $\alpha \wedge (d\alpha)^n \ne 0$ tại mỗi điểm. Trường siêu phẳng $\xi = \ker\alpha$ là một *cấu trúc tiếp xúc*, và $(N, \xi)$ là một *đa tạp tiếp xúc*.
:::

Với $n = 1$, đây là định nghĩa của G4. Với $n = 0$, nó nói rằng $\alpha$ không bằng không ở bất cứ đâu trên một đường cong, và khi đó $\xi = 0$.

::: lemma lem:cntc-nondegenerate (Điều kiện trên các siêu phẳng) {lean="none: Mathlib has no differential forms on manifolds"}
Dạng $\alpha$ là một dạng tiếp xúc khi và chỉ khi, tại mỗi điểm, $\alpha \ne 0$ và $d\alpha$ không suy biến trên $\xi$.
:::

::: proof
Cho $\alpha_x \ne 0$. Lấy $r$ với $\alpha_x(r) = 1$ và một cơ sở $v_1, \dots, v_{2n}$ của $\xi_x$. Trong giá trị của $\alpha \wedge (d\alpha)^n$ trên $(r, v_1, \dots, v_{2n})$, mọi số hạng có một thừa số $\alpha(v_i)$ đều bằng $0$, nên giá trị này là $(d\alpha)^n(v_1, \dots, v_{2n})$. Nếu $d\alpha$ suy biến trên $\xi_x$, ta chọn $v_1$ trong hạt nhân của nó, và giá trị là $0$. Nếu nó không suy biến, ta chọn một cơ sở symplectic (@thm:form-symplectic-basis). Khi đó $(d\alpha)^n$ bằng $n!$ lần tích của $2n$ đối vectơ đối ngẫu, sai khác một dấu, và nó khác $0$.
:::

Vậy mỗi siêu phẳng $\xi_x$ là một không gian vectơ symplectic. Các siêu phẳng này khác xa một phân lá hết mức có thể. Với một phân lá, $d\alpha$ bằng $0$ trên các siêu phẳng.

Ví dụ đầu tiên là *dạng tiếp xúc chuẩn* trên $\mathbb{R}^{2n+1}$ với các tọa độ $(q, p, z)$,
$$ \alpha_0 = dz - \sum_{i=1}^n p_i \, dq_i , \qquad d\alpha_0 = \sum_{i=1}^n dq_i \wedge dp_i = \omega_0 . $$ {#eq:cntc-standard}
Hạt nhân được sinh bởi các vectơ $\partial_{q_i} + p_i\partial_z$ và $\partial_{p_i}$, nên nó chiếu đẳng cấu lên không gian của các $(q, p)$, nơi $\omega_0$ không suy biến. @fig:cntc-planes cho thấy trường hợp $n = 1$.

::: figure fig:cntc-planes {fig=g16-cntc-planes width=0.9}
Các mặt phẳng của $dz - p\,dq$ tại các điểm của mặt phẳng $z = 0$. Mỗi mặt phẳng chứa hướng của $p$. Độ dốc của nó theo hướng của $q$ là $p$, nên các mặt phẳng xoay khi $p$ tăng. Chúng không thay đổi theo $q$ và $z$.
:::

Cùng công thức này dùng được trên $T^*Q \times \mathbb{R}$ với mỗi đa tạp $Q$ có số chiều $n$. Dạng này là $dz - \lambda$, trong đó $\lambda$ là dạng chính tắc của $T^*Q$. Không gian này được gọi là $J^1Q$, không gian các 1-jet, vì một hàm $f$ trên $Q$ cho các điểm $(x, df_x, f(x))$: các đạo hàm cấp một và giá trị của nó.

Nếu $f$ là một hàm không có không điểm thì $f\alpha$ có cùng hạt nhân với $\alpha$, và
$$ (f\alpha) \wedge \big(d(f\alpha)\big)^n = f^{n+1} \, \alpha \wedge (d\alpha)^n , $$ {#eq:cntc-rescale}
vì các số hạng có $df \wedge \alpha$ triệt tiêu sau khi nhân với $\alpha$. Vậy việc là một dạng tiếp xúc là một tính chất của $\xi$. Ngược lại, hai 1-dạng có cùng hạt nhân $\xi$ tại mỗi điểm thì khác nhau bởi một thừa số $f$ như vậy.

Trong chương này, một cấu trúc tiếp xúc luôn là hạt nhân của một dạng trên toàn bộ đa tạp. Các sách gọi những cấu trúc như vậy là *đối định hướng được* (coorientable), vì dạng này chỉ ra một phía dương của mỗi siêu phẳng. Điều kiện địa phương không buộc điều này phải đúng. Nếu ta không để ý đầu nào của chiếc giày trượt là mũi giày thì góc nằm trong $\mathbb{R}/\pi\mathbb{Z}$. Ở đó các mặt phẳng của @eq:cntc-skate-form vẫn có nghĩa, nhưng $\alpha$ đổi dấu khi $\theta$ tăng thêm $\pi$. Một dạng trên toàn không gian sẽ là $f\alpha$ với $f(\theta + \pi) = -f(\theta)$, nên $f$ sẽ có một không điểm.

$(2n + 1)$-dạng trong định nghĩa cho $N$ một định hướng. Ta nói rõ điều này khi định hướng là quan trọng.

## Trường Reeb

::: definition def:cntc-reeb (Trường vectơ Reeb) {lean="none: Mathlib has no differential forms on manifolds"}
**Trường vectơ Reeb** của một dạng tiếp xúc $\alpha$ là trường vectơ $R$ với
$$ \alpha(R) = 1 , \qquad i_Rd\alpha = 0 . $$ {#eq:cntc-reeb}
:::

::: lemma lem:cntc-reeb (Trường Reeb tồn tại) {lean="none: Mathlib has no differential forms on manifolds"}
Có đúng một trường như vậy, và nó trơn. Dòng của nó giữ nguyên $\alpha$.
:::

::: proof
Tại mỗi điểm, xét ánh xạ tuyến tính $v \mapsto d\alpha(v, \cdot) + \alpha(v)\,\alpha$ từ không gian tiếp xúc đến đối ngẫu của nó. Nếu ảnh của $v$ là $0$ thì giá trị của ảnh này trên $v$ cho $\alpha(v)^2 = 0$. Vậy $v \in \xi$ và $d\alpha(v, \cdot) = 0$, và $v = 0$ theo @lem:cntc-nondegenerate. Vậy ánh xạ này là một đẳng cấu. Một vectơ thỏa mãn @eq:cntc-reeb được ánh xạ đến $\alpha$, nên có nhiều nhất một vectơ như vậy.

Cho $R$ là nghịch ảnh của $\alpha$. Nó phụ thuộc trơn vào điểm. Giá trị trên $R$ cho $\alpha(R)^2 = \alpha(R)$. Nếu $\alpha(R)$ bằng $0$ thì $R \in \xi$ và $d\alpha(R, \cdot) = \alpha$ sẽ bằng không trên $\xi$. Khi đó $R$ sẽ là $0$, trái với $\alpha \ne 0$. Vậy $\alpha(R) = 1$, và $d\alpha(R, \cdot) = \alpha - \alpha = 0$. Theo công thức Cartan (@thm:dfm-cartan), $L_R\alpha = d(\alpha(R)) + i_Rd\alpha = 0$.
:::

Trường Reeb của $\alpha_0$ là $\partial_z$. Trường Reeb của dạng của chiếc giày trượt là vectơ đơn vị chỉ sang bên phải của lưỡi giày, $\sin\theta \, \partial_x - \cos\theta \, \partial_y$. Với một hằng số $c \ne 0$, trường Reeb của $c\alpha$ là $\frac1cR$. Với một hàm $f$, điều kiện $i_Rd(f\alpha) = 0$ có chứa $df$, và nói chung trường Reeb mới có hướng khác. @sec:cntc-darboux cho công thức.

::: example ex:cntc-sphere (Mặt cầu đơn vị)
Trên $\mathbb{C}^{n+1}$ cho $\alpha_z(v) = \frac12\langle iz, v\rangle$. Trong tọa độ, đây là $\frac12\sum_j(q_j \, dp_j - p_j \, dq_j)$, nên $d\alpha = \omega_0$. Hạn chế nó lên mặt cầu đơn vị $S^{2n+1}$. Hạt nhân $\xi_z$ là tập mọi $v$ trực giao với $z$ và với $iz$. Đó là một không gian con phức, và $\omega_0(v, iv) = |v|^2$ là dương với $v \ne 0$ trong nó. Vậy $d\alpha$ không suy biến trên $\xi_z$, và $\alpha$ là một dạng tiếp xúc.

Trường $R(z) = 2iz$ tiếp xúc với mặt cầu. Ta có $\alpha(R) = |iz|^2 = 1$, và $\omega_0(2iz, v) = \langle -2z, v\rangle = 0$ với mỗi vectơ tiếp xúc $v$. Vậy $R$ là trường Reeb, và dòng của nó là $z \mapsto e^{2it}z$. Mỗi quỹ đạo là đóng với chu kỳ $\pi$, bằng diện tích của đĩa đơn vị.
:::

::: example ex:cntc-torus (Các mặt phẳng xoay trên xuyến)
Trên $T^3 = \mathbb{R}^3/\mathbb{Z}^3$, với mỗi số nguyên $k \ge 1$, lấy
$$ \alpha_k = \cos(2\pi kz) \, dx + \sin(2\pi kz) \, dy , \qquad \alpha_k \wedge d\alpha_k = -2\pi k \, dx \wedge dy \wedge dz . $$ {#eq:cntc-torus}
Vậy $\alpha_k$ là một dạng tiếp xúc, và nó cho $T^3$ định hướng ngược với $dx \wedge dy \wedge dz$. Các mặt phẳng chứa $\partial_z$. Chúng xoay $k$ vòng khi $z$ chạy một lần quanh đường tròn, như trong @fig:cntc-torus. Trường Reeb là $\cos(2\pi kz) \, \partial_x + \sin(2\pi kz) \, \partial_y$. Nó tiếp xúc với mỗi mặt xuyến $z = c$, và là hằng trên đó. Nếu độ dốc là hữu tỉ thì các quỹ đạo trên mặt xuyến này là đóng. Nếu độ dốc là vô tỉ thì mỗi quỹ đạo trù mật trong mặt xuyến (@prop:sie-dense-line). Cả hai loại mặt xuyến đều tồn tại với mỗi $k$.
:::

::: figure fig:cntc-torus {fig=g16-cntc-torus width=0.95}
Các mặt phẳng trên $T^3$ dọc theo đường tròn của $z$, nhìn theo hướng của $z$, nên mỗi mặt phẳng là một đường thẳng. Mũi tên tại mỗi điểm là trường Reeb. (a) $k = 1$: một vòng đầy đủ. (b) $k = 2$: hai vòng đầy đủ.
:::

## Dòng trắc địa

Cho $Q$ là một đa tạp với một [[riemannian-metric|mêtric Riemann]]. Trong tọa độ, $\lvert p\rvert^2 = \sum_{i,j} g^{ij}(x)\,p_i\,p_j$ là bình phương độ dài của một đối vectơ. Các đối vectơ có độ dài $1$ tạo thành *phân thớ đối tiếp xúc đơn vị* $S^*Q$ trong $T^*Q$. Đó là mức $H = \frac12$ của $H = \frac12\lvert p\rvert^2$. Một điểm của $S^*Q$ là một điểm của $Q$ cùng với một hướng.

::: proposition prop:cntc-geodesic (Dòng trắc địa là một dòng Reeb) {lean="none: Mathlib has no cotangent bundles with their canonical form"}
Cho $\dim Q \ge 1$. Hạn chế $\alpha$ của $\lambda$ lên $S^*Q$ là một dạng tiếp xúc. Trường Reeb của nó là hạn chế của $X_H$.
:::

::: proof
Cho $r = \sum_i p_i\partial_{p_i}$ là trường xuyên tâm trong các thớ. Vì $H$ là bậc hai theo $p$, $dH(r) = 2H = 1$ trên $S^*Q$. Vậy $S^*Q$ là một mức chính quy, và $X_H$ tiếp xúc với nó. Trong tọa độ, $X_H$ có các thành phần theo $q$ là $\partial H/\partial p_i$, và do đó
$$ \lambda(X_H) = \sum_i p_i\frac{\partial H}{\partial p_i} = 2H = 1 . $$ {#eq:cntc-lambda-xh}
Ta có $d\lambda = -\omega$, nên $i_{X_H}d\lambda = -dH$, và dạng này bằng $0$ trên các vectơ tiếp xúc của $S^*Q$. Vậy $X_H$ thỏa mãn @eq:cntc-reeb.

Còn phải chứng tỏ rằng $\alpha$ là một dạng tiếp xúc. Dạng $\omega$ trên siêu phẳng $T_x(S^*Q)$ có hạt nhân $\ell_x$, là một đường thẳng, và $X_H(x)$ sinh ra nó (@prop:hflw-characteristics). Theo @eq:cntc-lambda-xh, đường thẳng này không nằm trong $\ker\alpha$. Vậy một vectơ trong $\ker\alpha$ trực giao với $\ker\alpha$ đối với $d\alpha$ thì trực giao với toàn bộ $T_x(S^*Q)$. Nó nằm trong $\ell_x \cap \ker\alpha = 0$. Vậy $d\alpha$ không suy biến trên $\ker\alpha$, và ta áp dụng được @lem:cntc-nondegenerate.
:::

Các đường cong của $X_H$ chiếu xuống thành các đường trắc địa của $Q$ với tốc độ $1$ (@sec:darb-tubular). Trong C8, cũng các đường cong đó là các chuyển động tự do, và chúng là dừng đối với độ dài (@prop:varp-free-motion). Vậy các quỹ đạo đóng của trường Reeb là các đường trắc địa đóng của $Q$ cùng với một chiều, và chu kỳ là độ dài.

Với xuyến phẳng $T^2 = \mathbb{R}^2/\mathbb{Z}^2$, các đối vectơ đơn vị là $p = (\cos\varphi, \sin\varphi)$. Vậy $S^*T^2 = T^2 \times S^1$, và
$$ \alpha = \cos\varphi \, dx + \sin\varphi \, dy . $$ {#eq:cntc-flat-torus}
Với $\varphi = 2\pi z$, đây là dạng $\alpha_1$ của @ex:cntc-torus. Các đường trắc địa là các đường thẳng. Một đường thẳng khép kín đúng khi hướng của nó là hướng của một vectơ nguyên $(a, b) \ne 0$. Với $a$ và $b$ không có ước chung, độ dài là $\sqrt{a^2 + b^2}$.

::: check chk:cntc-forms
1. Chứng tỏ rằng $dz + p \, dq$ và $dz - p \, dq$ là các dạng tiếp xúc trên $\mathbb{R}^3$ cho các định hướng ngược nhau.
2. Tìm trường Reeb của $e^z(dz - p \, dq)$. Ở đâu nó là một bội của $\partial_z$?
3. Những đường trắc địa đóng nào của xuyến phẳng có độ dài nhỏ hơn $2$?
4. Cho $n \ge 1$. Vì sao không có dạng tiếp xúc nào với $\alpha = dg$ với một hàm $g$?
:::
