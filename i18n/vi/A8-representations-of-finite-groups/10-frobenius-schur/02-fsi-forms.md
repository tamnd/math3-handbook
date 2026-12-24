---
title: "Dạng song tuyến tính bất biến"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/02-fsi-forms.md
source_hash: "430c716a"
translator: agent
reviewed_by: ""
---

## Các dạng mà nhóm giữ nguyên

Một dạng song tuyến tính $B$ trên một biểu diễn $V$ (A2, @def:form-bilinear) là *bất biến* nếu $B(gu, gv) = B(u, v)$ với mọi $g \in G$ và $u, v \in V$. Nếu trong một cơ sở $B(u, v) = u^{\mathsf T} M v$, thì điều này có nghĩa là $\rho(g)^{\mathsf T} M \rho(g) = M$ với mọi $g$.

Sau đây là hai ví dụ, và @fig:fsi-forms vẽ chúng. Cho $D_3$ tác động trên $\mathbb{C}^2$ bởi các ma trận nguyên
$$ \rho(r) = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
Khi đó $q(x, y) = x^2 - xy + y^2$ thỏa mãn $q(-y, x - y) = q(x, y) = q(y, x)$. Vậy dạng đối xứng $B$ với $B(u, u) = q(u)$ là bất biến, và nhóm giữ nguyên elip $q = 1$. Với $Q_8$ và các ma trận $\sigma$ của @sec:fsi-opening, hãy lấy dạng định thức $\delta(u, v) = u_1 v_2 - u_2 v_1$. Vì $\delta(Au, Av) = \det(A)\,\delta(u, v)$ và mỗi $\sigma(g)$ có định thức $1$, nên $\delta$ là bất biến, và nó thay phiên.

::: figure fig:fsi-forms {fig=a8-fsi-forms width=0.95}
Trái: các ma trận của $D_3$ giữ nguyên elip $x^2 - xy + y^2 = 1$ và hoán vị sáu điểm $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$. Phải: $\sigma(j)$ giữ nguyên diện tích định hướng $u_1 v_2 - u_2 v_1$ của hình bình hành dựng trên $u$ và $v$.
:::

## Biểu diễn tự đối ngẫu

Một dạng bất biến khác không liên kết $V$ với đối ngẫu $V^*$ của nó (@def:rgal-dual).

::: proposition prop:fsi-self-dual (Đặc trưng thực và tính tự đối ngẫu) {lean="none: chứng minh cần việc phân tích một biểu diễn thành các biểu diễn bất khả quy và việc đặc trưng xác định biểu diễn, phần này được để lại cho một lượt sau"}
Cho $V$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$ với đặc trưng $\chi$. Các điều sau là tương đương:

1. $\chi$ nhận giá trị thực;
2. $V \cong V^*$;
3. $V$ có một dạng song tuyến tính bất biến khác không.
:::

::: proof
Theo @prop:chor-constructions, $V^*$ có đặc trưng $\overline{\chi}$. Nếu $\chi$ thực, thì $V$ và $V^*$ có cùng đặc trưng, nên $V \cong V^*$ theo @cor:chor-determines. Nếu $V \cong V^*$, thì $\chi = \overline{\chi}$. Vậy 1 và 2 tương đương.

Một dạng $B$ chính là một ánh xạ tuyến tính $\beta : V \to V^*$, với $\beta(v)(w) = B(v, w)$. Theo @def:rgal-dual, $(g\beta(v))(w) = B(v, g^{-1}w)$. Vậy $\beta(gv) = g\beta(v)$ với mọi $g$ đúng khi $B(gv, w) = B(v, g^{-1}w)$, và với $w = gw'$ đây chính là tính bất biến của $B$. Vậy các dạng bất biến tương ứng với các ánh xạ đan xen $V \to V^*$. Đặc trưng $\overline{\chi}$ của $V^*$ có chuẩn $1$, nên $V^*$ bất khả quy (@thm:chor-irreducibility). Theo bổ đề Schur (A6, @thm:ssm-schur), một ánh xạ đan xen khác không $V \to V^*$ là một tương đương. Vậy 2 và 3 tương đương.
:::

Chứng minh cho ta nhiều hơn thế. Các dạng bất biến trên $V$ lập thành một không gian đẳng cấu với $\operatorname{Hom}_G(V, V^*)$.

::: proposition prop:fsi-form-type (Dạng bất biến đối xứng hoặc thay phiên) {lean="none: chứng minh cần các dạng song tuyến tính bất biến trên một biểu diễn bất khả quy và bổ đề Schur cho chúng, phần này dài và được để lại cho một lượt sau"}
Cho $V$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$. Các dạng song tuyến tính bất biến trên $V$ lập thành một không gian có số chiều $0$ hoặc $1$. Một dạng bất biến khác không thì không suy biến, và nó hoặc đối xứng hoặc thay phiên.
:::

::: proof
Không gian này đẳng cấu với $\operatorname{Hom}_G(V, V^*)$. Theo @prop:chor-hom-dim, số chiều của nó là $\langle \chi, \overline{\chi} \rangle$. Đặc trưng $\overline{\chi}$ có chuẩn $1$, nên nó bất khả quy (@thm:chor-irreducibility), và theo @thm:chor-orthogonality số chiều là $1$ nếu $\overline{\chi} = \chi$ và là $0$ trong trường hợp ngược lại. Với $B \ne 0$ bất biến, các $v$ với $B(v, \cdot) = 0$ lập thành một biểu diễn con khác $V$, nên $B$ không suy biến.

Đặt $B^{\mathsf t}(u, v) = B(v, u)$. Khi đó $B^{\mathsf t}$ cũng bất biến, nên $B^{\mathsf t} = cB$ với một vô hướng $c$. Áp dụng điều này hai lần cho $B = c^2 B$, nên $c = \pm 1$. Nếu $c = 1$, thì $B$ đối xứng. Nếu $c = -1$, thì $B(v, v) = -B(v, v)$, nên $B(v, v) = 0$, và $B$ thay phiên (A2, @def:form-alternating).
:::

Định lý tiếp theo cho thấy dấu của dạng quyết định kiểu.

## Dạng đối xứng cho ma trận thực

Theo @thm:msk-invariant-inner-product, $V$ có một tích trong Hermite bất biến $\langle \cdot , \cdot \rangle$, tuyến tính theo biến thứ hai. Một ánh xạ $J : V \to V$ là *phản tuyến tính* nếu $J(u + v) = Ju + Jv$ và $J(cv) = \overline{c}\,Jv$.

::: theorem thm:fsi-real-realizable (Dạng thực và cấu trúc quaternion) {lean="none: chứng minh cần các dạng song tuyến tính bất biến trên một biểu diễn bất khả quy và bổ đề Schur cho chúng, phần này dài và được để lại cho một lượt sau"}
Cho $V$ là một biểu diễn bất khả quy của $G$ trên $\mathbb{C}$ có đặc trưng nhận giá trị thực, và cho $B$ là một dạng song tuyến tính bất biến khác không trên $V$.

1. $V$ có kiểu thực đúng khi $B$ đối xứng.
2. Nếu $B$ thay phiên, thì có một ánh xạ phản tuyến tính $J : V \to V$ giao hoán với mọi $\rho(g)$ và có $J^2 = -1$. Khi $i$, $j$ và $k$ tác động như $i$, $J$ và $iJ$, $V$ là một môđun trái trên $\mathbb{H}$, và mỗi $\rho(g)$ là $\mathbb{H}$-tuyến tính.
:::

::: proof
Với $v \in V$, ánh xạ $w \mapsto B(v, w)$ là tuyến tính. Vậy có duy nhất một vectơ $Jv$ với $\langle Jv, w \rangle = B(v, w)$ với mọi $w$. Vì tích trong tuyến tính liên hợp theo biến thứ nhất, $J$ là phản tuyến tính. Vì cả hai dạng đều bất biến,
$$ \langle J(gv), w \rangle = B(v, g^{-1}w) = \langle Jv, g^{-1}w \rangle = \langle gJv, w \rangle , $$
nên $J$ giao hoán với $G$. Vì $B$ không suy biến, $J$ là đơn ánh. Ánh xạ $J^2$ tuyến tính và giao hoán với $G$, nên $J^2 = \lambda$ là một vô hướng theo A6, @prop:ssm-schur-closed.

Cho $B$ đối xứng. Khi đó $\langle Jv, Jv \rangle = B(v, Jv) = B(Jv, v) = \langle J^2 v, v \rangle = \overline{\lambda}\langle v, v \rangle$, nên $\lambda > 0$. Thay $B$ bởi $\lambda^{-1/2}B$ ta được $J^2 = 1$. Không gian con thực $W = \{v : Jv = v\}$ được $G$ giữ nguyên. Mỗi $v$ bằng $u + iu'$ với $u = \frac{1}{2}(v + Jv)$ và $u' = \frac{1}{2i}(v - Jv)$, và cả hai đều nằm trong $W$. Nếu $v \in W \cap iW$, thì $Jv = v$ và $Jv = -v$, nên $v = 0$. Vậy một cơ sở thực của $W$ là một cơ sở phức của $V$, và trong cơ sở đó mỗi $\rho(g)$ là một ma trận thực. Vậy $V$ có kiểu thực.

Ngược lại, cho $V$ có kiểu thực, với các ma trận thực $\rho(g)$. Khi đó $M = \frac{1}{|G|}\sum_g \rho(g)^{\mathsf T}\rho(g)$ là thực, đối xứng và xác định dương, và $u^{\mathsf T} M v$ là một dạng đối xứng bất biến khác không. Theo @prop:fsi-form-type nó là một bội của $B$, nên $B$ đối xứng. Điều này chứng minh phần 1.

Cho $B$ thay phiên. Bây giờ $\langle Jv, Jv \rangle = B(v, Jv) = -B(Jv, v) = -\overline{\lambda}\langle v, v \rangle$, nên $\lambda < 0$. Sau khi đổi tỉ lệ, $J^2 = -1$. Tính phản tuyến tính cho $Ji = -iJ$, nên $(iJ)^2 = i(Ji)J = -i^2 J^2 = -1$. Đây là các hệ thức $i^2 = j^2 = k^2 = ijk = -1$ của $\mathbb{H}$. Mỗi $\rho(g)$ giao hoán với $i$ và với $J$, nên nó là $\mathbb{H}$-tuyến tính.
:::

Vậy $\psi$ của $Q_8$, vốn có kiểu quaternion, có một dạng bất biến thay phiên. Đó là dạng $\delta$ ở trên. Với các ma trận $\sigma$, ánh xạ $J(z_1, z_2) = (-\overline{z_2}, \overline{z_1})$ có $J^2 = -1$ và giao hoán với $\sigma(i)$, $\sigma(j)$ và $\sigma(k)$.

::: check chk:fsi-forms
1. Hãy chứng tỏ rằng ma trận đơn vị là ma trận của một dạng bất biến đối với biểu diễn $\rho$ của $D_4$ trong @sec:fsi-opening.
2. Hãy chứng tỏ rằng một biểu diễn bậc $1$ có đặc trưng thực có dạng bất biến $B(u, v) = uv$.
3. Vì sao một biểu diễn bất khả quy kiểu phức không có dạng song tuyến tính bất biến khác không nào?
:::
