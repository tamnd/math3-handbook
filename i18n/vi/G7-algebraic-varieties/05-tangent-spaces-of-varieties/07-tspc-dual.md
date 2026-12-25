---
title: "Đường cong đối ngẫu và tính trơn tổng quát"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/07-tspc-dual.md
source_hash: "2609be5b"
translator: agent
reviewed_by: ""
---


## Đường cong của các tiếp tuyến

Khi một điểm chạy dọc theo một đường cong trong $\mathbb{P}^2$, tiếp tuyến của nó chạy dọc theo một đường cong trong mặt phẳng đối ngẫu $\check{\mathbb{P}}^2$.

::: definition def:tspc-dual (Đa tạp đối ngẫu)
Cho $X \subsetneq \mathbb{P}^n$ là một đa tạp xạ ảnh bất khả quy. Ta gọi **đa tạp đối ngẫu** $X^* \subseteq \check{\mathbb{P}}^n$ là bao đóng của tập mọi siêu phẳng chứa $\mathbb{T}_pX$ với một điểm trơn $p$ nào đó của $X$. Nếu $X$ là một đường cong trong $\mathbb{P}^2$ thì ta gọi $X^*$ là **đường cong đối ngẫu**.
:::

::: lean def:tspc-dual
:::

Các siêu phẳng xấu trong chứng minh của @thm:tspc-bertini là các điểm của $X^*$. Với một đường conic ta có thể tìm $X^*$ bằng một ma trận. Trong đặc số khác $2$, viết dạng toàn phương là $v^{\mathsf{T}}Av$ với một ma trận đối xứng $A$. Các đạo hàm của dạng này tại $v$ là các phần tử của $2Av$. Nếu chúng bằng $0$ thì cũng có $v^{\mathsf{T}}Av = 0$. Vậy dạng này là trơn khi và chỉ khi $A$ khả nghịch, và khi đó đường conic là bất khả quy (@thm:pvar-quadrics).

::: proposition prop:tspc-dual-conic (Đối ngẫu của một đường conic) {lean="none: the dual of a conic needs the tangent lines of a conic and the closure in the dual plane, a computation with Projectivization that Mathlib does not give as a short proof"}
Cho $\operatorname{char} k \ne 2$, và cho $C = \{ [v] \in \mathbb{P}^2 : v^{\mathsf{T}}Av = 0 \}$ với một ma trận đối xứng khả nghịch $A$. Khi đó
$$ C^* = \{ [w] \in \check{\mathbb{P}}^2 : w^{\mathsf{T}}A^{-1}w = 0 \} , $$
và $C^{**} = C$.
:::

::: proof
Vectơ $2Av$ của các đạo hàm riêng tại $v$ khác $0$. Vậy tiếp tuyến tại $[v]$ có vectơ hệ số $w = Av$. Ánh xạ $[v] \mapsto [Av]$ là một đẳng cấu $\mathbb{P}^2 \to \check{\mathbb{P}}^2$, và $w^{\mathsf{T}}A^{-1}w = v^{\mathsf{T}}Av$. Vậy tập các tiếp tuyến là đường conic ở vế phải, và nó đã đóng sẵn. Ma trận của $C^*$ là $A^{-1}$, vậy ma trận của $C^{**}$ là $A$.
:::

Phương trình $C^{**} = C$ có một ý nghĩa hình học (@fig:tspc-dual). Các điểm $q$ của $\mathbb{P}^2$ là các đường thẳng của mặt phẳng đối ngẫu. Một đường thẳng như thế tiếp xúc với $C^*$ khi và chỉ khi $q$ nằm trên $C$. Vậy một đường conic được xác định bởi các tiếp tuyến của nó.

::: figure fig:tspc-dual {fig=g7-tspc-dual width=0.95}
Đường conic $x^2 + 4y^2 = 1$ và đối ngẫu $u^2 + v^2/4 = 1$ của nó, trong đó $(u, v)$ là đường thẳng $ux + vy = 1$. Ba tiếp tuyến ở bên trái là ba điểm ở bên phải. Hai tiếp tuyến đi qua $q$ cho hai điểm trên đường thẳng ứng với $q$.
:::

Để tính với các số nguyên hoặc trong một trường hữu hạn ta dùng ma trận phụ hợp $\operatorname{adj} A$ thay cho $A^{-1} = \operatorname{adj} A/\det A$. Nó cho cùng một đường conic.

::: algorithm alg:tspc-dual (Đường conic đối ngẫu)
*Đầu vào:* một ma trận đối xứng $3 \times 3$ $A$ trên $\mathbb{F}_p$ với $p \ne 2$ và $\det A \ne 0$. *Đầu ra:* ma trận của đường conic đối ngẫu.

1. Tính chín phần bù đại số của $A$. Phần tử ở hàng $i$ và cột $j$ là phần bù đại số của $a_{ji}$.
:::

Hàm `mod` rút gọn theo modulo $p$.

```go file=examples/G7/tangent/tangent.go region=dual
var b [3][3]int
for i := range 3 {
    for j := range 3 {
        i1, i2 := (i+1)%3, (i+2)%3 // the other two rows
        j1, j2 := (j+1)%3, (j+2)%3 // the other two columns
        b[j][i] = mod(a[i1][j1]*a[i2][j2]-a[i1][j2]*a[i2][j1], p)
    }
}
return b
```

Các chỉ số modulo $3$ cho dấu của các phần bù đại số. Nếu áp dụng chương trình hai lần, ta được $\operatorname{adj}(\operatorname{adj} A) = \det(A) \cdot A$, và đó lại là đường conic $C$.

Trong đặc số $2$ mệnh đề này sai. Cho $F$ là một dạng toàn phương trơn theo ba biến và $C = V(F)$. Các đạo hàm của $F$ tại $v$ lập thành một vectơ $Bv$, trong đó $B$ đối xứng với các số không trên đường chéo, vì đạo hàm của $x^2$ là $0$. Một ma trận như thế cỡ $3$ có $\det B = 2b_{12}b_{13}b_{23} = 0$. Vậy có một vectơ $u \ne 0$ với $Bu = 0$. Khi đó $u^{\mathsf{T}}(Bv) = (Bu)^{\mathsf{T}}v = 0$ với mọi $v$: mọi tiếp tuyến đều đi qua điểm $[u]$. Vậy $C^*$ nằm trong một đường thẳng của $\check{\mathbb{P}}^2$, và không thể tìm lại $C$ từ nó. Với $xz = y^2$ tiếp tuyến tại $[a : b : c]$ là $cx + az = 0$, và điểm chung là $[0 : 1 : 0]$ (@fig:tspc-char2).

::: figure fig:tspc-char2 {fig=g7-tspc-char2 width=0.62}
Đường conic $xz = y^2$ trên trường $\mathbb{F}_4 = \{ 0, 1, \omega, \omega^2 \}$, trong bản đồ $z = 1$, với đường thẳng ở vô cực ở trên cùng. Nó có năm điểm. Năm tiếp tuyến tại các điểm ấy đi qua một điểm chung, không nằm trên đường conic.
:::

Trong đặc số $0$ đẳng thức $X^{**} = X$ đúng với mọi đa tạp xạ ảnh bất khả quy $X \subsetneq \mathbb{P}^n$ có $X \ne \emptyset$. Đó là định lý song đối ngẫu (@exr:tspc-biduality).

## Các thớ tổng quát

Cho $\varphi : X \to Y$ là một cấu xạ với $X$ trơn. Các thớ tổng quát có trơn không?

::: example ex:tspc-cusp-family (Một họ các điểm lùi)
Cho $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $\varphi(x, y) = y^2 - x^3$. Thớ trên $t$ là đường cong $y^2 = x^3 + t$, và iđêan của nó được sinh bởi $y^2 - x^3 - t$. Các đạo hàm là $-3x^2$ và $2y$.

- Nếu $\operatorname{char} k \ne 2, 3$ thì một điểm kỳ dị có $x = y = 0$, và khi đó $t = 0$. Vậy chỉ thớ trên $0$ là kỳ dị.
- Cho $\operatorname{char} k = 3$ và $\tau^3 = t$. Khi đó $x^3 + t = (x + \tau)^3$. Thớ là đường cong có điểm lùi $y^2 = (x + \tau)^3$ với điểm kỳ dị $(-\tau, 0)$, với mọi $t$.
- Cho $\operatorname{char} k = 2$ và $\tau^2 = t$. Khi đó $y^2 - t = (y - \tau)^2$. Thớ là đường cong có điểm lùi $(y - \tau)^2 = x^3$ với điểm kỳ dị $(0, \tau)$, với mọi $t$.

Vậy trong các đặc số $2$ và $3$ mọi thớ đều kỳ dị, mặc dù mặt phẳng là trơn.
:::

::: lemma lem:tspc-generic-surjective (Toàn ánh tại một điểm tổng quát) {lean="none: Mathlib has no separable function fields of varieties and no differentials of morphisms of varieties, so this lemma has no statement there"}
Cho $\operatorname{char} k = 0$, và cho $\varphi : X \to Y$ là một cấu xạ trội giữa các đa tạp tựa xạ ảnh bất khả quy. Có một tập mở khác rỗng gồm các điểm trơn $p$ của $X$ sao cho $\varphi(p)$ là một điểm trơn của $Y$ và $d_p\varphi$ là toàn ánh.
:::

::: proof
Đặt $r = \dim X$ và $s = \dim Y$. Ta có thể thay $Y$ bằng một tập mở afin khác rỗng gồm các điểm trơn, và $X$ bằng một tập mở afin khác rỗng gồm các điểm trơn trong nghịch ảnh của nó. Ta xem $k(Y)$ là một trường con của $k(X)$ nhờ $\varphi^*$. Trong số các phần tử sinh của $k[Y]$ có một cơ sở siêu việt $t_1, \dots, t_s$ của $k(Y)$. Cùng với một số phần tử $t_{s + 1}, \dots, t_r$ của $k[X]$ nó trở thành một cơ sở siêu việt của $k(X)$. Cho $x_1, \dots, x_m$ là các tọa độ trên $X$. Mỗi $x_j$ là đại số trên $k(t_1, \dots, t_r)$. Cho $P_j(T_1, \dots, T_r, U)$ là một đa thức với $P_j(t_1, \dots, t_r, x_j) = 0$ trong $k(X)$ có bậc dương theo $U$, và cho bậc này nhỏ nhất có thể. Vì $\operatorname{char} k = 0$, đạo hàm $\partial P_j/\partial U$ không phải là đa thức không. Đặt $e_j = \partial P_j/\partial U(t_1, \dots, t_r, x_j)$. Nếu $\partial P_j/\partial U$ có bậc dương theo $U$ thì $e_j \ne 0$ trong $k(X)$, vì bậc của $P_j$ đã nhỏ nhất có thể. Nếu không thì nó là một đa thức khác không theo $T_1, \dots, T_r$. Khi đó $e_j \ne 0$, vì $t_1, \dots, t_r$ độc lập đại số.

Các điểm $p \in X$ với $e_j(p) \ne 0$ với mọi $j$ lập thành một tập mở khác rỗng. Cho $p$ là một điểm trong số đó, và cho $v \in T_pX$ là một vectơ với $d_pt_i(v) = 0$ với mọi $i$. Ta áp dụng $d_p$ cho $P_j(t_1, \dots, t_r, x_j) = 0$ và được $e_j(p) \, d_px_j(v) = 0$. Vậy mọi tọa độ của $v$ đều bằng $0$. Do đó $r$ dạng tuyến tính $d_pt_1, \dots, d_pt_r$ trên không gian $r$ chiều $T_pX$ không có không điểm chung nào ngoài $0$, và chúng độc lập tuyến tính. Với $i \le s$ ta có $d_pt_i = d_{\varphi(p)}t_i \circ d_p\varphi$ theo quy tắc dây chuyền. Vậy $d_p\varphi$ có hạng ít nhất là $s$. Và $s = \dim T_{\varphi(p)}Y$, vì $\varphi(p)$ là trơn.
:::

Đặc số $0$ chỉ vào cuộc ở một chỗ: đạo hàm $\partial P_j/\partial U$ khác $0$. Với ánh xạ Frobenius $x \mapsto t = x^p$ hệ thức là $P(T, U) = U^p - T$, và $\partial P/\partial U = 0$.

::: theorem thm:tspc-generic-smooth (Tính trơn tổng quát) {lean="none: Mathlib has no morphisms of varieties with differentials and no theorem on the dimension of fibres, so generic smoothness has no statement there"}
Cho $\operatorname{char} k = 0$. Cho $\varphi : X \to Y$ là một cấu xạ trội giữa các đa tạp tựa xạ ảnh bất khả quy, với $X$ trơn, $r = \dim X$ và $s = \dim Y$. Có một tập mở khác rỗng $V \subseteq Y$ gồm các điểm trơn của $Y$ sao cho với mọi $q \in V$ thớ $\varphi^{-1}(q)$ là khác rỗng và trơn, có số chiều thuần $r - s$. Tại mỗi điểm $p$ của một thớ như thế $d_p\varphi$ là toàn ánh, với hạt nhân $T_p\varphi^{-1}(q)$.
:::

::: proof
Ta có thể thay $Y$ bằng tập mở các điểm trơn của nó và $X$ bằng nghịch ảnh. Cho $W \subseteq X$ là tập các điểm $p$ mà hạng của $d_p\varphi$ nhỏ hơn $s$.

*$W$ là đóng.* Có thể kiểm tra điều này trong các tập mở afin, với $X \subseteq \mathbb{A}^m$ và $\varphi$ cho bởi các đa thức. Cho $J(p)$ là ma trận của @eq:tspc-kernel cho $X$, và cho $M(p)$ là ma trận @eq:tspc-jacobian của $\varphi$. Hạt nhân của $d_p\varphi$ là hạt nhân chung của $J(p)$ và $M(p)$. Vậy $d_p\varphi$ có hạng nhỏ hơn $s$ khi và chỉ khi ma trận với các hàng của $J(p)$ và $M(p)$ có hạng nhỏ hơn $m - r + s$. Đó là một điều kiện trên các định thức con.

*Không thành phần nào của $W$ trội lên $Y$.* Cho $W'$ là một thành phần của $W$, và giả sử $\varphi(W')$ trù mật trong $Y$. Theo @lem:tspc-generic-surjective cho $W' \to Y$ có một điểm $p \in W'$ sao cho $T_pW' \to T_{\varphi(p)}Y$ là toàn ánh. Ánh xạ này là thu hẹp của $d_p\varphi$ trên $T_pW' \subseteq T_pX$. Vậy $d_p\varphi$ là toàn ánh, và hạng của nó là $s$. Điều này mâu thuẫn với $p \in W$.

*Tập $V$.* Theo @thm:vdim-fibres có một tập mở khác rỗng mà trên đó các thớ là khác rỗng và có số chiều thuần $r - s$. Ta bỏ khỏi nó bao đóng của ảnh của hữu hạn thành phần của $W$, và gọi phần còn lại là $V$. Cho $q \in V$, $F = \varphi^{-1}(q)$ và $p \in F$. Khi đó $p \notin W$, vậy $d_p\varphi$ là toàn ánh và hạt nhân của nó có số chiều $r - s$. Theo @eq:tspc-dim-bound và @prop:tspc-fibre,
$$ r - s = \dim_p F \le \dim T_pF \le \dim \ker d_p\varphi = r - s . $$
Vậy $F$ trơn tại $p$, và $T_pF$ là hạt nhân.
:::

@fig:tspc-generic so sánh đặc số $0$ với @ex:tspc-cusp-family.

::: figure fig:tspc-generic {fig=g7-tspc-generic width=0.95}
Bên trái: các thớ $x^2 + y^2 = t$ trong đặc số $0$. Chỉ thớ trên $0$ là kỳ dị. Bên phải: trên $\overline{\mathbb{F}}_2$ mọi thớ của $y^2 - x^3$ đều là đường cong có điểm lùi, được vẽ phác. Tập $W$ là đường thẳng $x = 0$, và nó trội lên đáy.
:::

Trong ví dụ với đặc số $2$ vi phân của $\varphi$ là $(x^2, 0)$. Nó là toàn ánh tại một điểm tổng quát, vậy kết luận của bổ đề đúng với mặt phẳng. Nhưng $W$ là đường thẳng $x = 0$, và $\varphi$ là ánh xạ Frobenius $y \mapsto y^2$ trên đó. Vậy bổ đề sai với $W$.

Trong đặc số $0$ ta có thể dùng @thm:tspc-generic-smooth để dời các đa tạp vào vị trí hoành. Cho $X$ và $Y$ là các đa tạp con trơn của $\mathbb{P}^n$ và $g$ là một ma trận tổng quát trong $\mathrm{GL}_{n + 1}(k)$. Khi đó $gX$ và $Y$ cắt nhau hoành. Định lý này của Kleiman là @exr:tspc-kleiman.

::: check chk:tspc-dual
1. Tìm đường cong đối ngẫu của đường conic $xz = y^2$ trong đặc số $\ne 2$, và kiểm tra rằng tiếp tuyến tại $[1 : 1 : 1]$ cho một điểm trên đó.
2. Đa tạp đối ngẫu của một điểm của $\mathbb{P}^n$ là gì, và đa tạp đối ngẫu của một đường thẳng trong $\mathbb{P}^2$ là gì?
3. Cho $\varphi : \mathbb{A}^2 \to \mathbb{A}^1$, $\varphi(x, y) = xy$. Tìm tập $W$ của chứng minh và $V$ lớn nhất có thể, trong mọi đặc số.
:::
