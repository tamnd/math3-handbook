---
title: "Nón pháp tuyến"
source: content/G14-cohomology-of-schemes/13-chern-classes/03-chrn-normal-cone.md
source_hash: "9fb5038d"
translator: agent
reviewed_by: ""
---

## Các nón và các phép nhúng chính quy

Ta muốn cắt các chu trình của $X$ bằng một lược đồ con đóng $Z$. Trước hết ta thay $X$ bằng một nón trên $Z$. Theo @cor:chrn-vector-bundle, một nón trong một phân thớ vectơ có một lớp trên $Z$.

::: definition def:chrn-normal-cone (Nón pháp tuyến) {lean="none: Mathlib có các dãy chính quy dưới tên RingTheory.Sequence.IsRegular, nhưng không có nón pháp tuyến"}
Cho $Z$ là một lược đồ con đóng của $X$ với bó iđêan $\mathcal{I}$. **Nón pháp tuyến của lược đồ con đóng** $Z$ là lược đồ $C_ZX = \operatorname{Spec}_Z\bigoplus_{n \geq 0}\mathcal{I}^n/\mathcal{I}^{n+1}$ trên $Z$. Phép nhúng $Z \to X$ là một **phép nhúng chính quy** có đối chiều $d \geq 0$ nếu với mỗi $z \in Z$, có một dãy chính quy có độ dài $d$ trong $\mathcal{O}_{X,z}$ sinh ra $\mathcal{I}_z$.
:::

::: lemma lem:chrn-regular (Nón của một phép nhúng chính quy) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{I}$ là bó iđêan của một phép nhúng chính quy $Z \to X$ có đối chiều $d$. Khi đó $\mathcal{I}/\mathcal{I}^2$ tự do địa phương hạng $d$, và $\bigoplus_n\mathcal{I}^n/\mathcal{I}^{n+1} = \operatorname{Sym}(\mathcal{I}/\mathcal{I}^2)$. Vậy $C_ZX$ là không gian toàn phần của bó pháp $\mathcal{N}_{Z/X} = (\mathcal{I}/\mathcal{I}^2)^\vee$ (@def:cohb-normal).
:::

::: proof
Cho $B$ là một vành địa phương Noether và $I$ là một iđêan có một dãy chính quy $f_1, \dots, f_d$ các phần tử sinh. Ta đặt $I^n = B$ với $n \leq 0$ và
$$ R = \bigoplus_{n \in \mathbb{Z}}I^n\lambda^{-n} \subseteq B[\lambda, \lambda^{-1}] . $$ {#eq:chrn-rees}
Khi đó $R/\lambda R = \bigoplus_{n \geq 0}I^n/I^{n+1}$. Cho $A = B[\lambda, T_1, \dots, T_d]$ và $g_j = \lambda T_j - f_j$. Ánh xạ $A/(g) \to R$ với $T_j \mapsto f_j\lambda^{-1}$ là toàn ánh. Ta chỉ ra rằng $\lambda$ không là ước của không trên $A/(g)$. Khi đó $A/(g)$ nằm trong địa phương hóa $B[\lambda, \lambda^{-1}]$ của nó, và $A/(g) = R$. Modulo $\lambda$, điều này cho ta $(B/I)[T_1, \dots, T_d] = \bigoplus_nI^n/I^{n+1}$, trong đó $T_j$ là lớp của $f_j$.

Chỉ cần xét địa phương hóa $A_{\mathfrak{m}}$ tại một iđêan nguyên tố $\mathfrak{m}$ chứa $\lambda$ và mọi $g_j$. Iđêan này chứa các $f_j$. Vành $(A/\lambda A)_{\mathfrak{m}}$ là một địa phương hóa của $B[T_1, \dots, T_d]$, nên nó phẳng trên $B$, và trong vành này $g_j = -f_j$. Do đó $\lambda, g_1, \dots, g_d$ là một dãy chính quy trong $A_{\mathfrak{m}}$. Ta chuyển $\lambda$ xuống cuối dãy nhờ khẳng định sau, áp dụng $d$ lần.

*Cho $M$ là một môđun hữu hạn sinh trên một vành địa phương Noether. Nếu $x, y$ trong iđêan tối đại là chính quy trên $M$ thì $y, x$ cũng vậy.* Cho $M[y] = \{u \in M : yu = 0\}$. Nếu $u \in M[y]$ thì $u \in xM$, viết $u = xu'$, và $xyu' = 0$ cho ta $u' \in M[y]$. Vậy $M[y] = xM[y]$, và môđun này bằng $0$ theo bổ đề Nakayama. Nếu $xu = yv$ thì $v = xv'$, nên $x(u - yv') = 0$ và $u \in yM$.
:::

::: example ex:chrn-node (Nón của một điểm nút)
Cho $\operatorname{char}K \neq 2$ và cho $X$ là đường cong $y^2 = x^2(x + 1)$, với gốc tọa độ $Z$. Theo @lem:hsam-lowest-form, dạng bậc thấp nhất của phương trình xác định nón. Vậy $C_ZX$ là $y^2 = x^2$, một cặp đường thẳng. Phép nhúng này không chính quy: nón không phải là một đường thẳng.
:::

## Phép biến dạng

Gọi $\lambda$ là tọa độ của $\mathbb{A}^1$. Với một lược đồ con đóng $Z \subseteq X$ có bó iđêan $\mathcal{I}$, đặt
$$ M = M_ZX = \operatorname{Spec}_X\bigoplus_{n \in \mathbb{Z}}\mathcal{I}^n\lambda^{-n} , \qquad \mathcal{I}^n = \mathcal{O}_X \text{ với } n \leq 0 . $$ {#eq:chrn-space}
Đây là **biến dạng về nón pháp tuyến** của $Z$ trong $X$ (@fig:chrn-deformation). Nó là một lược đồ trên $X \times \mathbb{A}^1$.

::: theorem thm:chrn-deformation (Biến dạng về nón pháp tuyến) {lean="none: được để lại cho một lượt sau"}

1. Hàm $\lambda$ không là ước của không trên $M$, và $M \to \mathbb{A}^1$ phẳng. Trên $\mathbb{A}^1 \setminus \{0\}$, lược đồ $M$ là $X \times (\mathbb{A}^1 \setminus \{0\})$. Thớ của nó tại $0$ là $C_ZX$.
2. Lược đồ $M$ là phần bù của biến đổi ngặt $\operatorname{Bl}_ZX$ của $X \times \{0\}$ trong phép nổ của $X \times \mathbb{A}^1$ theo $Z \times \{0\}$.
3. Nếu $X$ có số chiều thuần $k$ thì $M$ có số chiều thuần $k + 1$, và $C_ZX$ rỗng hoặc có số chiều thuần $k$.
:::

::: proof
Cho $X = \operatorname{Spec}B$ và $R$ như trong @eq:chrn-rees.

1. Vành $B[\lambda, \lambda^{-1}]$ tự do trên $K[\lambda, \lambda^{-1}]$. Vậy không có phần tử khác không nào của $K[\lambda]$ là ước của không trên $R$, và $M$ phẳng trên $\mathbb{A}^1$ (@prop:flm-curve). Các khẳng định khác là $R_\lambda = B[\lambda, \lambda^{-1}]$ và $R/\lambda R = \bigoplus_{n \geq 0}I^n/I^{n+1}$.

2. Cho $J = (I, \lambda) \subset B[\lambda]$. Ta dùng các mảnh $D_+(gt)$ của $\operatorname{Bl}_J$ từ @prop:prj-blow-up-pieces, với $g = \lambda$ và với các phần tử sinh $g = f$ của $I$, và dùng @prop:prj-strict cho biến đổi ngặt của $\lambda = 0$. Mảnh của $\lambda$ là $\operatorname{Spec}B[\lambda, I\lambda^{-1}] = \operatorname{Spec}R$. Biến đổi ngặt không gặp mảnh này, vì $\lambda$ bằng $0$ trên $X \times \{0\}$. Mảnh của $f$ có vành $B[\lambda][J/f] = B[I/f][\lambda/f]$, một vành đa thức theo $\lambda/f$ trên $B[I/f]$, vì $\lambda$ là một biến. Biến đổi ngặt là hạt nhân của $\lambda \mapsto 0$, nên phương trình của nó là $\lambda/f = 0$. Đây là phần bù của mảnh của $\lambda$.

3. Theo phần 1, tập mở $\lambda \neq 0$ gặp mỗi thành phần của $M$, và nó có số chiều thuần $k + 1$. Lược đồ $C_ZX$ là ước $\lambda = 0$ trong $M$. Vậy phần 4 của @prop:chgr-chern-rules áp dụng được.
:::

::: example ex:chrn-parabola (Một parabol và tiếp tuyến của nó)
Cho $X$ là parabol $y = x^2$ và $Z$ là gốc tọa độ. Với $x = \lambda u$ và $y = \lambda v$, phương trình là $v = \lambda u^2$. Với $\lambda \neq 0$, đây là một parabol, và với $\lambda = 0$, đó là tiếp tuyến $v = 0$. Với điểm nút trong @ex:chrn-node, ta được $v^2 = u^2(1 + \lambda u)$, và tại $\lambda = 0$ ta được hai đường thẳng.
:::

::: figure fig:chrn-deformation {fig=g14-chrn-deformation width=0.98}
Các thớ của $M \to \mathbb{A}^1$ cho parabol (hàng trên) và cho điểm nút (hàng dưới). Tại $\lambda = 0$, ta thấy nón pháp tuyến của gốc tọa độ.
:::

## Thu hẹp vào một ước

Ta muốn lấy thớ tại $0$ của một lớp trên $M$. Cho $i : D \to X$ là một ước Cartier hữu hiệu. Với một $k$-chu trình $\alpha$ trên $X$, gọi $i^\ast\alpha$ là lớp $D \cdot \alpha$ trong $A_{k-1}(D)$ của @def:chgr-divisor-product.

::: proposition prop:chrn-restriction (Thu hẹp vào một ước) {lean="none: được để lại cho một lượt sau"}

1. Nếu $\alpha \sim 0$ thì $i^\ast\alpha = 0$. Vậy $i^\ast : A_k(X) \to A_{k-1}(D)$ được xác định tốt.
2. Với $\beta \in A_k(D)$, ta có $i^\ast i_\ast\beta = c_1(\mathcal{O}_X(D)|_D) \cap \beta$.
3. Cho $W$ là một lược đồ con đóng của $X$ có số chiều thuần $k$ sao cho $D \cap W$ là một ước Cartier hữu hiệu trên $W$. Khi đó $i^\ast[W] = [D \cap W]$.
4. Cho $f : X' \to X$ là một cấu xạ sao cho $D' = f^{-1}(D)$ là một ước Cartier hữu hiệu trên $X'$, với $i' : D' \to X'$ và $g : D' \to D$. Nếu $f$ riêng thì $g_\ast i'^\ast = i^\ast f_\ast$. Nếu $f$ phẳng và có số chiều tương đối không đổi thì $i'^\ast f^\ast = g^\ast i^\ast$.
5. Với một bó khả nghịch $\mathcal{L}$ trên $X$, ta có $i^\ast(c_1(\mathcal{L}) \cap \alpha) = c_1(\mathcal{L}|_D) \cap i^\ast\alpha$.
:::

::: proof
Ở các phần 1 và 5, và ở trường hợp phẳng của phần 4, ta xét một đa tạp con và tách riêng trường hợp nó nằm trong $D$. Phần 3 so sánh các độ dài.

1. Cho $\alpha = \operatorname{div}_W(r)$ với $\dim W = k + 1$. Nếu $W \subseteq D$ thì $i^\ast\alpha = c_1(\mathcal{O}_X(D)|_D) \cap \alpha$ bằng $0$ theo phần 2 của @thm:chgr-commute. Nếu không thì $D_W = D \cap W$ là một ước Cartier hữu hiệu trên $W$. Gọi $D'$ là ước chính của $r$. Theo phần 1 của định lý đó, $D_W \cdot [D'] = c_1(\mathcal{O}_W(D')|_{D_W}) \cap [D_W]$ trong $A_{k-1}(D_W)$. Lớp này bằng $0$ vì $\mathcal{O}_W(D') \cong \mathcal{O}_W$.

2. Đây là định nghĩa cho các đa tạp con của $D$.

3. Gọi $V_j$ là các thành phần của $W$, và $[W] = \sum_jm_j[V_j]$. Không có $V_j$ nào nằm trong $D$. Cho $T \subseteq D \cap W$ là một đa tạp con có số chiều $k - 1$, và cho $a$ là một phương trình của $D$ trong $\mathcal{O} = \mathcal{O}_{W,T}$. Hệ số của $T$ trong $[D \cap W]$ là $\ell(\mathcal{O}/a\mathcal{O})$. Theo @lem:chgr-length, nó là $\sum_jm_j\operatorname{ord}_{V_j,T}(a)$, trong đó $\operatorname{ord}_{V_j,T}$ là cấp dọc theo $T$ trên $V_j$. Đây là hệ số trong $\sum_jm_j[D \cap V_j]$.

4. Trường hợp cấu xạ riêng là phần 3 của @lem:chgr-divisor-product. Trong trường hợp phẳng, cho $\alpha = [V]$. Nếu $V \subseteq D$ thì cả hai vế là $c_1(\mathcal{O}_{X'}(D')|_{D'}) \cap [f^{-1}(V)]$. Nếu không thì $D' \cap f^{-1}(V)$ là một ước Cartier hữu hiệu trên $f^{-1}(V)$, vì $f$ phẳng. Theo phần 3, vế trái là $[D' \cap f^{-1}(V)] = [g^{-1}(D \cap V)]$. Đây là vế phải theo @thm:chgr-pull-back.

5. Cho $\alpha = [V]$. Nếu $V \subseteq D$ thì ta dùng tính giao hoán của hai lớp Chern thứ nhất trên $D$. Nếu không, chọn một ước Cartier $D'$ trên $V$ sao cho $\mathcal{L}|_V \cong \mathcal{O}_V(D')$. Khi đó khẳng định là phần 1 của @thm:chgr-commute cho $D \cap V$ và $D'$ trên $V$.
:::

::: proposition prop:chrn-specialization (Phép đặc biệt hóa) {lean="none: được để lại cho một lượt sau"}
Cho $Z \subseteq X$ là một lược đồ con đóng. Có đúng một đồng cấu $\sigma : A_k(X) \to A_k(C_ZX)$ với $\sigma[W] = [C_{Z \cap W}W]$ cho mỗi lược đồ con đóng $W$ của $X$ có số chiều thuần $k$.
:::

::: proof
Các lớp của các đa tạp con là một hệ sinh, nên có nhiều nhất một đồng cấu như vậy. Cho $\operatorname{pr} : X \times (\mathbb{A}^1 \setminus \{0\}) \to X$, và gọi $i : C \to M$ là ước $\lambda = 0$ trong $M$, nên $C = C_ZX$. Với $\alpha \in A_k(X)$, có $\gamma \in A_{k+1}(M)$ mà thu hẹp vào $\lambda \neq 0$ là $\operatorname{pr}^\ast\alpha$ (@prop:chgr-excision). Ta gọi nó là một *lớp nâng* của $\alpha$ và đặt $\sigma(\alpha) = i^\ast\gamma$. Hai lớp nâng sai khác nhau một $i_\ast\beta$ với $\beta \in A_{k+1}(C)$. Bó $\mathcal{O}_M(C)$ tầm thường, nên $i^\ast i_\ast\beta = 0$ theo phần 2 của @prop:chrn-restriction. Do đó $\sigma$ được xác định tốt, và nó là một đồng cấu.

Với $W$, không gian $M_{Z \cap W}W$ là một lược đồ con đóng của $M$, vì $\bigoplus\mathcal{I}^n\lambda^{-n}$ được biến lên toàn bộ đại số tương ứng của $W$. Theo @thm:chrn-deformation, lớp của nó là một lớp nâng của $[W]$. Không gian này gặp $C$ theo $C_{Z \cap W}W$, nên phần 3 của @prop:chrn-restriction cho ta giá trị cần tìm.
:::

## Đồng cấu Gysin

Cho $i : Z \to X$ là một phép nhúng chính quy có đối chiều $d$ với bó pháp $\mathcal{N}$. Cho $f : X' \to X$ là một cấu xạ bất kỳ và $Z' = f^{-1}(Z)$, với bó iđêan $\mathcal{I}'$. Gọi $\pi' : N' \to Z'$ là không gian toàn phần của kéo lùi của $\mathcal{N}$ lên $Z'$. Với $d = 0$, cấu xạ $\pi'$ là một đẳng cấu. Kéo lùi của $\mathcal{I}/\mathcal{I}^2$ được biến lên toàn bộ $\mathcal{I}'/\mathcal{I}'^2$. Vậy $C_{Z'}X'$ là một lược đồ con đóng của $N'$.

::: theorem thm:chrn-gysin (Đồng cấu Gysin) {lean="none: được để lại cho một lượt sau"}
Có đúng một đồng cấu $i^! : A_k(X') \to A_{k-d}(Z')$ sao cho
$$ \pi'^\ast(i^![W]) = [C_{Z' \cap W}W] \quad\text{trong } A_k(N') $$ {#eq:chrn-gysin}
với mỗi lược đồ con đóng $W \subseteq X'$ có số chiều thuần $k$. Đó là **đồng cấu Gysin** của $i$. Với $X' = X$, ta viết $i^\ast$.

1. Cho $g : X'' \to X'$ là một cấu xạ và $g' : g^{-1}(Z') \to Z'$ là thu hẹp của nó. Nếu $g$ riêng thì $g'_\ast i^! = i^!g_\ast$. Nếu $g$ phẳng và có số chiều tương đối không đổi thì $g'^\ast i^! = i^!g^\ast$.
2. Nếu $i' : Z' \to X'$ cũng là một phép nhúng chính quy có đối chiều $d$ thì $i^! = i'^\ast$. Nếu hơn nữa $X'$ có số chiều thuần thì $i^![X'] = [Z']$.
3. Với $d = 1$, ánh xạ $i^\ast$ là phép thu hẹp vào ước $Z$ của @prop:chrn-restriction.
4. Với một phân thớ $\mathcal{E}$ trên $X'$, ta có $i^!(c_j(\mathcal{E}) \cap \alpha) = c_j(\mathcal{E}|_{Z'}) \cap i^!\alpha$.
:::

::: proof
Ánh xạ $\pi'^\ast : A_{k-d}(Z') \to A_k(N')$ là một đẳng cấu theo @cor:chrn-vector-bundle. Vậy $i^!$ là $\sigma$, tiếp theo là phép đẩy tới vào $N'$ và nghịch đảo của $\pi'^\ast$.

1. Cho $Z'' = g^{-1}(Z')$, $M' = M_{Z'}X'$ và $M'' = M_{Z''}X''$. Bó iđêan của $Z''$ được sinh bởi kéo lùi của $\mathcal{I}'$. Vậy $M''$ là một lược đồ con đóng của $M' \times_{X'} X''$, và nó có một cấu xạ $G$ đến $M'$. Nghịch ảnh của ước $\lambda = 0$ là $\lambda = 0$.

Nếu $g$ riêng thì $G$ cũng riêng. Với một lớp nâng $\gamma$ của $\alpha$, lớp $G_\ast\gamma$ là một lớp nâng của $g_\ast\alpha$, theo phần 3 của @thm:chgr-pull-back. Vậy $\sigma$ giao hoán với phép đẩy tới theo phần 4 của @prop:chrn-restriction. Cũng theo phần 3 đó, các ánh xạ $\pi'^\ast$ và $\pi''^\ast$ tương thích với phép đẩy tới, và ta suy ra khẳng định.

Nếu $g$ phẳng, cho $\alpha = [W]$ và $W'' = g^{-1}(W)$. Theo tính phẳng, $C_{Z'' \cap W''}W''$ là nghịch ảnh của $C_{Z' \cap W}W$ qua $N'' \to N'$. Vậy cả hai vế có cùng ảnh qua $\pi''^\ast$ theo @eq:chrn-gysin.

2. Kéo lùi của $\mathcal{I}/\mathcal{I}^2$ được biến lên toàn bộ $\mathcal{I}'/\mathcal{I}'^2$, và cả hai bó tự do địa phương hạng $d$. Một ánh xạ toàn ánh giữa hai bó như vậy là một đẳng cấu. Vậy $N'$ là không gian toàn phần ứng với $i'$, và $C_{Z'}X' = N' = \pi'^{-1}(Z')$. Nếu $X'$ có số chiều thuần $k$ thì $N'$ cũng vậy theo @thm:chrn-deformation. Do đó $Z'$ có số chiều thuần $k - d$, và $i^![X'] = [Z']$ theo @eq:chrn-gysin.

3. Cho $V \subseteq X$ là một đa tạp con có số chiều $k$. Theo phần 1, áp dụng cho phép nhúng của $V$, lớp $i^\ast[V]$ là ảnh của $i^![V]$ với $X' = V$. Theo @def:chgr-divisor-product, lớp $Z \cdot [V]$ cũng là ảnh của một lớp trên $Z \cap V$. Ta so sánh hai lớp này trong $A_{k-1}(Z \cap V)$. Nếu $V \not\subseteq Z$ thì cả hai là $[Z \cap V]$ theo phần 2. Nếu $V \subseteq Z$ thì $Z' = V$ và $C_VV = V$ là lát cắt không của $N'$. Theo @lem:chrn-zero-section, lớp của nó là $\pi'^\ast(c_1(\mathcal{N}|_V) \cap [V])$. Vậy $i^![V] = c_1(\mathcal{N}|_V) \cap [V]$. Đây là $Z \cdot [V]$ theo định nghĩa, vì $\mathcal{N} = \mathcal{O}_X(Z)|_Z$.

4. Cho $\mathcal{L}$ khả nghịch. Nếu $\gamma$ là một lớp nâng của $\alpha$ thì $c_1$ của kéo lùi của $\mathcal{L}$ cho ta một lớp nâng của $c_1(\mathcal{L}) \cap \alpha$. Vậy phần 5 của @prop:chrn-restriction cho ta khẳng định với $c_1(\mathcal{L})$. Các lớp Segre của $\mathcal{E}$ được tạo thành từ một phép kéo lùi phẳng, một số $c_1$ và một phép đẩy tới riêng, nên phần 1 cho ta khẳng định với chúng. Các $c_j$ là các đa thức theo các lớp này.
:::

::: proposition prop:chrn-self-intersection (Công thức tự giao) {lean="none: được để lại cho một lượt sau"}
Cho $i : Z \to X$ là một phép nhúng chính quy có đối chiều $d$ với bó pháp $\mathcal{N}$. Với $\alpha \in A_k(Z)$, ta có $i^\ast i_\ast\alpha = c_d(\mathcal{N}) \cap \alpha$.
:::

::: proof
Cho $\alpha = [V]$ với $V \subseteq Z$. Khi đó $Z \cap V = V$, và nón $C_VV = V$ nằm trong $N$ như ảnh của $V$ qua lát cắt không $s_0$. Vậy $\pi^\ast(i^\ast i_\ast[V]) = s_{0\ast}[V] = \pi^\ast(c_d(\mathcal{N}) \cap [V])$ theo @lem:chrn-zero-section.
:::

::: example ex:chrn-line (Một đường thẳng trên một mặt bậc ba)
Với một đường thẳng $L$ trên một mặt bậc ba trơn $S$, bó pháp là $\mathcal{O}_L(-1)$. Vậy $\deg i^\ast i_\ast[L] = -1$. Đây là số tự giao $L^2$. Các đường cong $C \neq L$ trên $S$ có $L \cdot C \geq 0$, nên $[L]$ không tương đương với một tổng các đường cong như vậy.
:::

## Lớp của các không điểm

::: proof
*Chứng minh của @prop:chrn-zeros.* Cho $Z = Z(s)$ và gọi $\pi : E \to X$ là không gian toàn phần của $\mathcal{E}$. Lát cắt $s$ là một toàn ánh $\mathcal{E}^\vee \to \mathcal{I}$. Với $v \mapsto s(v)\lambda^{-1}$ cho $v \in \mathcal{E}^\vee$, đại số $\operatorname{Sym}(\mathcal{E}^\vee)[\lambda]$ được biến lên toàn bộ $\bigoplus\mathcal{I}^n\lambda^{-n}$. Vậy $M = M_ZX$ là một lược đồ con đóng của $E \times \mathbb{A}^1$. Thớ của nó tại $\lambda = 1$ là $s(X)$, và thớ của nó tại $0$ là $C_ZX$. Vì $s$ chính quy nên $\mathcal{I}/\mathcal{I}^2$ có hạng $e$ theo @lem:chrn-regular. Vậy toàn ánh $\mathcal{E}^\vee|_Z \to \mathcal{I}/\mathcal{I}^2$ là một đẳng cấu, và $C_ZX = \pi^{-1}(Z)$. Lược đồ này có số chiều thuần $k$, nên $Z$ có số chiều thuần $k - e$.

Cho $W \subseteq E \times \mathbb{A}^1$ là một lược đồ con đóng có số chiều thuần $k + 1$ và phẳng trên $\mathbb{A}^1$, với các thớ $W_0$ và $W_1$. *Khi đó $[W_0] = [W_1]$ trong $A_k(E)$.* Thật vậy, theo @prop:chgr-affine-bundle, $[W]$ là kéo lùi của một $\gamma \in A_k(E)$ nào đó, và theo phần 3 của @prop:chrn-restriction, thu hẹp vào mỗi thớ là $\gamma$.

Với $W = M$, ta được $[s(X)] = [\pi^{-1}(Z)] = \pi^\ast[Z]$. Với $W$ là ảnh của $X \times \mathbb{A}^1$ qua $(x, \lambda) \mapsto (\lambda s(x), \lambda)$, ta được $[s(X)] = [s_0(X)]$. Lớp này là $\pi^\ast(c_e(\mathcal{E}) \cap [X])$ theo @lem:chrn-zero-section. Vì $\pi^\ast$ là đơn ánh nên ta suy ra khẳng định.
:::

::: check chk:chrn-normal-cone

1. Tìm nón pháp tuyến của điểm lùi $y^2 = x^3$ tại gốc tọa độ và chu trình của nón đó.
2. Cho $i : Z \to X$ là một điểm hữu tỉ của một đa tạp trơn $X$ có số chiều $d$. Với mỗi $k$, ánh xạ $i^\ast : A_k(X) \to A_{k-d}(Z)$ là ánh xạ nào?
3. Cho $L$ là một đường thẳng trên một mặt trơn $S$ có bậc $d$ trong $\mathbb{P}^3$. Tính $\deg i^\ast i_\ast[L]$.
:::
