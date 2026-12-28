---
title: "Các lớp Chern"
source: content/G14-cohomology-of-schemes/13-chern-classes/02-chrn-chern-classes.md
source_hash: "a2e8ce22"
translator: agent
reviewed_by: ""
---

## Không gian các đường thẳng trong một phân thớ

Cho $\mathcal{E}$ là một phân thớ hạng $e \geq 1$ trên $X$. [[projective-bundle|Phân thớ xạ ảnh]] $\mathbb{P}(\mathcal{E})$ của nó là không gian các thương khả nghịch của $\mathcal{E}$. Ta muốn có các đường thẳng trong $\mathcal{E}$, nên ta lấy $P = \mathbb{P}(\mathcal{E}^\vee)$ với phép chiếu $p : P \to X$. Theo @def:fop-projective-bundle, một cấu xạ $T \to P$ trên $t : T \to X$ là một thương khả nghịch của $t^\ast\mathcal{E}^\vee$. Đối ngẫu của nó là một bó con khả nghịch của $t^\ast\mathcal{E}$, và bó con này là một hạng tử trực tiếp địa phương. Trên chính $P$ ta được dãy khớp
$$ 0 \to \mathcal{O}(-1) \to p^\ast\mathcal{E} \to \mathcal{Q} \to 0 $$ {#eq:chrn-tautological}
với một phân thớ $\mathcal{Q}$ hạng $e - 1$. Trên một tập mở mà ở đó $\mathcal{E}$ tự do, $P$ là tích với $\mathbb{P}^{e-1}$. Vậy $p$ riêng và phẳng với số chiều tương đối $e - 1$. Với một cấu xạ $f : X' \to X$, lược đồ $\mathbb{P}(f^\ast\mathcal{E}^\vee)$ là $P \times_X X'$, và các bó $\mathcal{O}(-1)$ trùng nhau. Gọi $\mathcal{O}(1)$ là đối ngẫu của $\mathcal{O}(-1)$. Ta viết $\xi \cap {\cdot}$ thay cho $c_1(\mathcal{O}(1)) \cap {\cdot}$ và viết $\xi^m$ cho lũy thừa thứ $m$ của nó.

::: definition def:chrn-segre (Các lớp Segre) {lean="none: được để lại cho một lượt sau"}
Với $i \in \mathbb{Z}$ và $\alpha \in A_k(X)$, **lớp Segre** thứ $i$ của $\mathcal{E}$ cho ta
$$ s_i(\mathcal{E}) \cap \alpha = p_\ast(\xi^{e-1+i} \cap p^\ast\alpha) \in A_{k-i}(X) . $$ {#eq:chrn-segre}
Với $e - 1 + i < 0$, nó bằng $0$.
:::

::: proposition prop:chrn-segre (Các quy tắc cho các lớp Segre) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{E}$ và $\mathcal{F}$ là các phân thớ có hạng dương trên $X$, và $\alpha \in A_k(X)$.

1. Nếu $f : X' \to X$ riêng và $\alpha' \in A_k(X')$ thì $f_\ast(s_i(f^\ast\mathcal{E}) \cap \alpha') = s_i(\mathcal{E}) \cap f_\ast\alpha'$.
2. Nếu $f : X' \to X$ phẳng và có số chiều tương đối không đổi thì $f^\ast(s_i(\mathcal{E}) \cap \alpha) = s_i(f^\ast\mathcal{E}) \cap f^\ast\alpha$.
3. Ta có $s_i(\mathcal{E}) \cap \alpha = 0$ với $i < 0$, và $s_0(\mathcal{E}) \cap \alpha = \alpha$.
4. Các toán tử $s_i(\mathcal{E})$ và $s_j(\mathcal{F})$ giao hoán với nhau, và chúng giao hoán với $c_1(\mathcal{L})$ cho mọi bó khả nghịch $\mathcal{L}$.
5. Với một bó khả nghịch $\mathcal{L}$, ta có $s_i(\mathcal{L}) \cap \alpha = (-1)^ic_1(\mathcal{L})^i \cap \alpha$ với $i \geq 0$.
:::

::: proof
Ta tính trên phân thớ xạ ảnh rồi đẩy kết quả xuống $X$. Gọi $p' : P' \to X'$ và $f' : P' \to P$ là các phép chiếu của $P' = P \times_X X'$, và gọi $\xi'$ là toán tử tương ứng của $P'$.

1. Theo @prop:chgr-chern-rules và phần 3 của @thm:chgr-pull-back
$$ f_\ast p'_\ast(\xi'^m \cap p'^\ast\alpha') = p_\ast f'_\ast(\xi'^m \cap p'^\ast\alpha') = p_\ast(\xi^m \cap f'_\ast p'^\ast\alpha') = p_\ast(\xi^m \cap p^\ast f_\ast\alpha') . $$

2. Vì các lý do đó, $f^\ast p_\ast(\xi^m \cap p^\ast\alpha) = p'_\ast f'^\ast(\xi^m \cap p^\ast\alpha) = p'_\ast(\xi'^m \cap p'^\ast f^\ast\alpha)$.

3. Cho $\alpha = [V]$. Theo phần 1, áp dụng cho phép nhúng của $V$, ta có thể lấy $X = V$, có số chiều $k$. Với $i < 0$, lớp này nằm trong $A_{k-i}(V) = 0$. Với $i = 0$, nó nằm trong $A_k(V) = \mathbb{Z}[V]$, nên nó là $m[V]$. Theo phần 2, ta có thể tính $m$ trên một tập mở khác rỗng mà ở đó $\mathcal{E}$ tự do. Khi đó $P = V \times \mathbb{P}^{e-1}$, và $\mathcal{O}(1)$ đến từ $\mathbb{P}^{e-1}$. Phép chiếu lên $\mathbb{P}^{e-1}$ là phẳng, nên $\xi^{e-1} \cap [P]$ là kéo lùi của $c_1(\mathcal{O}(1))^{e-1} \cap [\mathbb{P}^{e-1}] = [L_0]$. Đó là $[V \times L_0]$ với một điểm hữu tỉ $L_0$, và phép đẩy tới biến nó thành $[V]$. Vậy $m = 1$.

4. Gọi $q : Q \to X$ là không gian các đường thẳng trong $\mathcal{F}$, với lớp $\eta$, và $r : P \times_X Q \to X$. Theo các quy tắc đã dùng ở phần 1 và phần 2, $s_i(\mathcal{E}) \cap (s_j(\mathcal{F}) \cap \alpha) = r_\ast(\xi^a \cap \eta^b \cap r^\ast\alpha)$ với $a = \operatorname{rk}\mathcal{E} - 1 + i$ và $b = \operatorname{rk}\mathcal{F} - 1 + j$, trong đó ta dùng các kéo lùi của $\xi$ và $\eta$. Theo @thm:chgr-commute, ta có thể đổi chỗ chúng. Tương tự, $c_1(p^\ast\mathcal{L})$ giao hoán với $\xi$.

5. Ở đây $P = X$ và $\mathcal{O}(-1) = \mathcal{L}$. Vậy $\xi = c_1(\mathcal{L}^\vee) = -c_1(\mathcal{L})$.
:::

::: theorem thm:chrn-projective-bundle (Các nhóm Chow của một phân thớ xạ ảnh) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{E}$ là một phân thớ hạng $e \geq 1$ trên $X$ và $P = \mathbb{P}(\mathcal{E}^\vee)$. Với mỗi $k$, ánh xạ
$$ \theta : \bigoplus_{i=0}^{e-1} A_{k-e+1+i}(X) \to A_k(P), \qquad (\alpha_i) \mapsto \sum_{i=0}^{e-1}\xi^i \cap p^\ast\alpha_i , $$ {#eq:chrn-projective-bundle}
là một đẳng cấu.
:::

::: proof
*Đơn ánh.* Cho $\beta = \theta(\alpha_i)$, và gọi $l$ là chỉ số lớn nhất có $\alpha_l \neq 0$. Khi đó
$$ p_\ast(\xi^{e-1-l} \cap \beta) = \sum_{i \leq l}s_{i-l}(\mathcal{E}) \cap \alpha_i = \alpha_l $$ {#eq:chrn-triangle}
theo phần 3 của @prop:chrn-segre. Vậy $\beta \neq 0$.

*Toàn ánh, với $\mathcal{E}$ tự do.* Cho $P = X \times \mathbb{P}^{e-1}$. Ta dùng quy nạp theo $e$. Với $e = 1$, ta có $P = X$. Cho $e > 1$ và gọi $j : H \to P$ là ước $x_{e-1} = 0$. Nó là $X \times \mathbb{P}^{e-2}$ với một phép chiếu $p_H$ xuống $X$. Phần bù của nó là $X \times \mathbb{A}^{e-1}$. Cho $\beta \in A_k(P)$. Theo @prop:chgr-affine-bundle, có $\alpha_0 \in A_{k-e+1}(X)$ sao cho $\beta$ và $p^\ast\alpha_0$ trùng nhau trên phần bù. Theo @prop:chgr-excision và theo giả thiết quy nạp
$$ \beta - p^\ast\alpha_0 = j_\ast\Bigl(\sum_{i=0}^{e-2}\xi^i \cap p_H^\ast\alpha'_i\Bigr) = \sum_{i=0}^{e-2}\xi^i \cap j_\ast p_H^\ast\alpha'_i . $$
Với một đa tạp con $V$ của $X$, lược đồ $p_H^{-1}(V)$ là ước $x_{e-1} = 0$ trong $p^{-1}(V)$. Vậy phần 4 của @prop:chgr-chern-rules cho ta
$$ j_\ast p_H^\ast\alpha' = \xi \cap p^\ast\alpha' $$ {#eq:chrn-hyperplane}
với mọi $\alpha'$, và $\beta$ nằm trong ảnh của $\theta$.

*Toàn ánh, trong trường hợp tổng quát.* Ánh xạ $\theta$ tương thích với phép đẩy tới riêng và với phép thu hẹp vào các tập mở. Nếu khẳng định sai thì có một lược đồ con đóng tối tiểu của $X$ mà trên đó khẳng định sai cho thu hẹp của $\mathcal{E}$. Ta gọi lược đồ con này là $X$. Nó không rỗng. Cho $U \subseteq X$ là một tập mở khác rỗng với $\mathcal{E}|_U$ tự do, và $Z = X \setminus U$. Cho $\beta \in A_k(P)$. Trên $U$, lớp này là $\theta_U(\alpha^U_i)$, và theo phép cắt bỏ, các $\alpha^U_i$ là thu hẹp của các lớp $\alpha_i$ trên $X$. Vậy $\beta - \theta(\alpha_i)$ đến từ $A_k(p^{-1}(Z))$, và ở đó nó đến từ các lớp trên $Z$.
:::

Nói riêng, $p^\ast$ là đơn ánh.

## Từ Segre đến Chern

Theo @prop:chrn-segre, tổng $s(\mathcal{E}) = 1 + s_1(\mathcal{E}) + s_2(\mathcal{E}) + \dots$ gồm các toán tử giao hoán với nhau. Toán tử $s_i(\mathcal{E})$ hạ số chiều đi $i$, nên trên một lớp cho trước, tổng này là hữu hạn. Do đó $s(\mathcal{E})$ có một nghịch đảo.

::: definition def:chrn-chern (Các lớp Chern) {lean="none: được để lại cho một lượt sau"}
*Lớp Chern toàn phần* của $\mathcal{E}$ là $c(\mathcal{E}) = 1 + c_1(\mathcal{E}) + c_2(\mathcal{E}) + \dots = s(\mathcal{E})^{-1}$. **Lớp Chern trong nhóm Chow** thứ $i$ là đồng cấu $c_i(\mathcal{E}) \cap {\cdot} : A_k(X) \to A_{k-i}(X)$. Vậy $c_0 = 1$, $c_1 = -s_1$, $c_2 = s_1^2 - s_2$ và cứ như vậy. Với một phân thớ hạng $0$, ta đặt $c = 1$.
:::

Các toán tử $c_i(\mathcal{E})$ là các đa thức theo các $s_j(\mathcal{E})$. Vậy chúng thỏa mãn các quy tắc 1, 2 và 4 của @prop:chrn-segre. Với một bó khả nghịch, phần 5 cho ta $c(\mathcal{L}) = 1 + c_1(\mathcal{L})$, trong đó $c_1(\mathcal{L})$ có nghĩa như trước.

::: example ex:chrn-ruled (Một mặt kẻ)
Cho $X = \mathbb{P}^1$ và $\mathcal{E} = \mathcal{O} \oplus \mathcal{O}(a)$. Mặt $P = \mathbb{P}(\mathcal{E}^\vee)$ có một thớ $F$ trên mỗi điểm. Phân thớ con $\mathcal{O}(a)$ là một đường thẳng trong mỗi thớ của $\mathcal{E}$ và cho ta một lát cắt $\sigma$ (@fig:chrn-projective-bundle). Theo @thm:chrn-projective-bundle, $A_1(P)$ tự do với cơ sở $\xi \cap [P]$, $[F]$. Phép chiếu $\mathcal{O}(-1) \to p^\ast\mathcal{E} \to \mathcal{O}$ là một lát cắt của $\mathcal{O}(1)$, và các không điểm của nó là $\sigma$. Vậy $\xi \cap [P] = [\sigma]$, và $[\sigma]$ cùng $[F]$ là một cơ sở.

Trên $\sigma$, bó $\mathcal{O}(-1)$ là $\mathcal{O}(a)$. Vậy $\xi^2 \cap [P]$ có bậc $-a$, như trong @prop:rrsf-ruled với $\deg\mathcal{E}^\vee = -a$. Do đó $\deg(s_1(\mathcal{E}) \cap [X]) = -a$ và $\deg(c_1(\mathcal{E}) \cap [X]) = a$.
:::

::: figure fig:chrn-projective-bundle {fig=g14-chrn-projective-bundle width=0.85}
Một mặt kẻ trên một đường thẳng. Lát cắt $\sigma$ và một thớ $F$ là một cơ sở của nhóm $A_1$. Mỗi thớ gặp $\sigma$ tại một điểm.
:::

## Công thức tổng

::: lemma lem:chrn-nowhere-zero (Một lát cắt không có không điểm) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{F}$ là một phân thớ trên $Y$ với một bộ lọc $0 = \mathcal{F}_0 \subset \mathcal{F}_1 \subset \dots \subset \mathcal{F}_e = \mathcal{F}$ có các thương $\mathcal{M}_j = \mathcal{F}_j/\mathcal{F}_{j-1}$ khả nghịch. Cho $s$ là một lát cắt của $\mathcal{F}$ khác $0$ tại mọi điểm của $Y$. Khi đó $c_1(\mathcal{M}_1) \cap \dots \cap c_1(\mathcal{M}_e) \cap \alpha = 0$ với mỗi lớp $\alpha$ trên $Y$.
:::

::: proof
Ta dùng quy nạp theo $e$. Với $e = 0$, ta có $\mathcal{F} = 0$. Một lát cắt của $0$ bằng không tại mỗi điểm, nên $Y$ rỗng. Cho $e \geq 1$. Theo công thức chiếu, ta có thể lấy $\alpha = [Y]$ với một đa tạp $Y$. Gọi $\bar s$ là ảnh của $s$ trong $\mathcal{M}_e$.

Nếu $\bar s = 0$ thì $s$ là một lát cắt của $\mathcal{F}_{e-1}$ không có không điểm. Theo giả thiết quy nạp, tích của các lớp còn lại, không kể $c_1(\mathcal{M}_e)$, bằng $0$ trên $[Y]$, và $c_1(\mathcal{M}_e)$ giao hoán với tích đó.

Nếu $\bar s \neq 0$, gọi $i : Z \to Y$ là lược đồ không điểm của nó, tức là một ước Cartier hữu hiệu hoặc rỗng. Khi đó $c_1(\mathcal{M}_e) \cap [Y] = i_\ast[Z]$. Trên $Z$, lát cắt $s$ nằm trong $\mathcal{F}_{e-1}$ và không có không điểm. Vậy theo công thức chiếu đối với $i$ và giả thiết quy nạp, tích cần xét bằng $0$.
:::

::: lemma lem:chrn-split (Các phân thớ có một bộ lọc) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{E}$ là một phân thớ trên $X$ với một bộ lọc gồm các phân thớ có các thương $\mathcal{L}_1, \dots, \mathcal{L}_e$ khả nghịch. Khi đó $c(\mathcal{E}) = \prod_{j=1}^{e}(1 + c_1(\mathcal{L}_j))$.
:::

::: proof
Cho $e \geq 1$. Phép nhúng $\mathcal{O}(-1) \to p^\ast\mathcal{E}$ trên $P$ là một lát cắt của $p^\ast\mathcal{E} \otimes \mathcal{O}(1)$ không có không điểm. Phân thớ này có một bộ lọc với các thương $p^\ast\mathcal{L}_j \otimes \mathcal{O}(1)$, và lớp Chern thứ nhất của chúng là $\xi + c_1(p^\ast\mathcal{L}_j)$. Gọi $\sigma_i$ là đa thức đối xứng sơ cấp thứ $i$ theo các $c_1(\mathcal{L}_j)$. Theo @lem:chrn-nowhere-zero, $\sum_{i=0}^{e}\xi^{e-i} \cap p^\ast(\sigma_i \cap \alpha) = 0$ với mọi lớp $\alpha$ trên $X$. Cho $m \geq 1$. Ta áp dụng $\xi^{m-1}$ và $p_\ast$. Vì $m - 1 + e - i = e - 1 + (m - i)$ nên ta được $\sum_{i=0}^{e}s_{m-i}(\mathcal{E})\sigma_i = 0$. Với $s_0 = 1$ và $s_i = 0$ khi $i < 0$, điều này nói rằng $s(\mathcal{E}) \cdot \sum_i\sigma_i = 1$.
:::

::: lemma lem:chrn-flag (Kéo lùi về trường hợp có bộ lọc) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{E}_1, \dots, \mathcal{E}_r$ là các phân thớ trên $X$. Có một cấu xạ riêng $f : X' \to X$, phẳng và có số chiều tương đối không đổi, sao cho $f^\ast$ là đơn ánh trên mọi nhóm Chow và mỗi $f^\ast\mathcal{E}_i$ có một bộ lọc gồm các phân thớ với các thương khả nghịch.
:::

::: proof
Ta có thể bỏ qua các phân thớ hạng $0$. Trên $P = \mathbb{P}(\mathcal{E}_1^\vee)$, phân thớ $p^\ast\mathcal{E}_1$ có bó con khả nghịch $\mathcal{O}(-1)$ với thương $\mathcal{Q}$ có hạng nhỏ hơn hạng của $\mathcal{E}_1$ một đơn vị, và $p^\ast$ là đơn ánh theo @thm:chrn-projective-bundle. Ta lặp lại điều này với $\mathcal{Q}$, rồi với kéo lùi của $\mathcal{E}_2$, và cứ như vậy. Qua phép kéo lùi, một bộ lọc vẫn là một bộ lọc.
:::

::: theorem thm:chrn-whitney (Công thức tổng Whitney) {lean="none: được để lại cho một lượt sau"}
Cho $0 \to \mathcal{E}' \to \mathcal{E} \to \mathcal{E}'' \to 0$ là một dãy khớp các phân thớ trên $X$. Khi đó
$$ c(\mathcal{E}) = c(\mathcal{E}')\,c(\mathcal{E}'') . $$ {#eq:chrn-whitney}
Đây là **công thức tổng Whitney**. Nếu $\mathcal{E}$ có hạng $e$ thì $c_i(\mathcal{E}) = 0$ với $i > e$.
:::

::: proof
Lấy $f : X' \to X$ như trong @lem:chrn-flag cho $\mathcal{E}'$ và $\mathcal{E}''$. Các lớp Chern tương thích với $f^\ast$, và $f^\ast$ là đơn ánh. Vậy ta có thể giả sử rằng $\mathcal{E}'$ và $\mathcal{E}''$ có các bộ lọc như vậy. Kết hợp lại, ta được một bộ lọc của $\mathcal{E}$ có các thương là các thương của $\mathcal{E}'$ và các thương của $\mathcal{E}''$. Theo @lem:chrn-split, cả hai vế là tích của các $1 + c_1$ của các thương này. Tích đó không có phần nào có bậc lớn hơn $e$.
:::

Phương pháp của chứng minh này là nguyên lý chẻ. Để chứng minh một đồng nhất thức giữa các lớp Chern, ta có thể viết $c(\mathcal{E}) = \prod_j(1 + x_j)$ với $x_j = c_1(\mathcal{L}_j)$. Các $x_j$ là các *nghiệm Chern*. Các nghiệm của $\mathcal{E}^\vee$ là các $-x_j$, nên $c_i(\mathcal{E}^\vee) = (-1)^ic_i(\mathcal{E})$. Ta cũng có $c_1(\mathcal{E}) = c_1(\det\mathcal{E})$, vì $\det\mathcal{E}$ là tích của các $\mathcal{L}_j$.

Trên $P$, công thức tổng áp dụng cho @eq:chrn-tautological dẫn tới $c(\mathcal{Q})(1 - \xi) = c(p^\ast\mathcal{E})$. Vì $\mathcal{Q}$ có hạng $e - 1$ nên ta được
$$ 0 = c_e(\mathcal{Q}) = \sum_{i=0}^{e}c_i(p^\ast\mathcal{E})\,\xi^{e-i} . $$ {#eq:chrn-grothendieck}
Theo @thm:chrn-projective-bundle, phương trình này xác định các $c_i(\mathcal{E}) \cap \alpha$. Grothendieck đã định nghĩa các lớp Chern bằng phương trình này [@grothendieck1958b, Mục 3].

::: example ex:chrn-tangent (Bó tiếp xúc của không gian xạ ảnh)
Cho $X$ trơn trên $K$. Bó tiếp xúc của nó là $\mathcal{T}_X = \Omega_{X/K}^\vee$. Đối ngẫu của dãy Euler (@thm:smo-euler) là $0 \to \mathcal{O} \to \mathcal{O}(1)^{n+1} \to \mathcal{T}_{\mathbb{P}^n} \to 0$. Vậy $c(\mathcal{T}_{\mathbb{P}^n}) = (1 + h)^{n+1}$ với $h = c_1(\mathcal{O}(1))$. Bậc của $c_n(\mathcal{T}_{\mathbb{P}^n}) \cap [\mathbb{P}^n]$ là $n + 1$. Theo @prop:chrn-zeros dưới đây, đó là bậc của lược đồ không điểm của một lát cắt chính quy. Vậy đó là số không điểm của một trường vectơ có hữu hạn không điểm. Mỗi không điểm $P$ được đếm cùng với bội của nó và với bậc $[\kappa(P) : K]$. @fig:chrn-fields cho thấy trường hợp $n = 2$.
:::

## Không gian toàn phần

Cho $\mathcal{E}$ có hạng $e \geq 1$. *Không gian toàn phần* của $\mathcal{E}$ là $E = \operatorname{Spec}_X\operatorname{Sym}\mathcal{E}^\vee$ với $\pi : E \to X$ (@thm:qcoh-relative-spec). Các lát cắt của nó trên $X$ là các lát cắt của $\mathcal{E}$. Về mặt địa phương, nó là $U \times \mathbb{A}^e$.

::: corollary cor:chrn-vector-bundle (Các phân thớ vectơ) {lean="none: được để lại cho một lượt sau"}
Cho $E$ là không gian toàn phần của một phân thớ hạng $e$ trên $X$. Ánh xạ $\pi^\ast : A_k(X) \to A_{k+e}(E)$ là một đẳng cấu với mỗi $k$.
:::

::: proof
Ánh xạ này là toàn ánh theo @prop:chgr-affine-bundle. Gọi $q : \bar E \to X$ là không gian các đường thẳng trong $\mathcal{E} \oplus \mathcal{O}_X$. Phép chiếu $\mathcal{O}(-1) \to \mathcal{O}$ lên hạng tử thứ hai là một lát cắt $t$ của $\mathcal{O}(1)$. Các không điểm của nó là các đường thẳng trong $\mathcal{E}$, nên chúng tạo thành ước $j : H = \mathbb{P}(\mathcal{E}^\vee) \to \bar E$. Nếu $t$ không có không điểm trên $T$ thì đường thẳng là đồ thị của một đồng cấu $\mathcal{O}_T \to \mathcal{E}_T$. Vậy $\bar E \setminus H = E$.

Cho $\pi^\ast\alpha = 0$. Theo phép cắt bỏ và @thm:chrn-projective-bundle cho $H$, ta có $q^\ast\alpha = j_\ast\sum_{i<e}\xi^i \cap p^\ast\alpha_i$. Như trong @eq:chrn-hyperplane, lớp này là $\sum_{i<e}\xi^{i+1} \cap q^\ast\alpha_i$. Hạng của $\mathcal{E} \oplus \mathcal{O}_X$ là $e + 1$, nên định lý áp dụng cho $\bar E$ dẫn tới $\alpha = 0$.
:::

::: lemma lem:chrn-zero-section (Lát cắt không) {lean="none: được để lại cho một lượt sau"}
Cho $s_0 : X \to E$ là lát cắt không của một phân thớ $\mathcal{E}$ hạng $e$. Với $\alpha \in A_k(X)$, ta có $s_{0\ast}\alpha = \pi^\ast(c_e(\mathcal{E}) \cap \alpha)$ trong $A_k(E)$.
:::

::: proof
Gọi $z : X \to \bar E$ là lát cắt không trong $\bar E$. Gọi $\mathcal{Q}$ là thương của $q^\ast(\mathcal{E} \oplus \mathcal{O}_X)$ theo $\mathcal{O}(-1)$, một phân thớ hạng $e$. Như trong @eq:chrn-grothendieck, ta có $c_e(\mathcal{Q}) = \sum_{i=0}^{e}c_i(q^\ast\mathcal{E})\,\xi^{e-i}$. Ta chỉ ra rằng $z_\ast\alpha = c_e(\mathcal{Q}) \cap q^\ast\alpha$ trong $A_k(\bar E)$. Theo @eq:chrn-triangle, một lớp $\beta$ trong $A_k(\bar E)$ bằng $0$ nếu $q_\ast(\xi^m \cap \beta) = 0$ với $0 \leq m \leq e$. Vậy ta so sánh các phép đẩy tới này.

Đường thẳng tại một điểm của $z(X)$ là hạng tử $\mathcal{O}_X$. Vậy $z^\ast\mathcal{O}(1)$ tầm thường và $\xi \cap z_\ast\alpha = 0$. Các giá trị ứng với $z_\ast\alpha$ là $\alpha$ khi $m = 0$ và $0$ khi $m > 0$. Lớp kia có các giá trị
$$ \sum_{i=0}^{e}q_\ast(\xi^{e+m-i} \cap q^\ast(c_i(\mathcal{E}) \cap \alpha)) = \sum_{i=0}^{e}s_{m-i}(\mathcal{E} \oplus \mathcal{O}_X)\,c_i(\mathcal{E}) \cap \alpha . $$
Vì $c(\mathcal{E} \oplus \mathcal{O}_X) = c(\mathcal{E})$ nên đây là phần bậc $m$ của $s(\mathcal{E})c(\mathcal{E}) = 1$, áp dụng cho $\alpha$. Vậy các giá trị trùng nhau.

Bây giờ ta thu hẹp vào $E$. Ở đó $\mathcal{O}(1)$ tầm thường, vì $t$ không có không điểm. Vậy $c_e(\mathcal{Q})$ trở thành $c_e(\pi^\ast\mathcal{E})$, và $z_\ast\alpha$ trở thành $s_{0\ast}\alpha$.
:::

## Các không điểm của một lát cắt

Gọi $f_1, \dots, f_e$ là các tọa độ của một lát cắt $s$ của $\mathcal{E}$ trong một cơ sở địa phương. Lát cắt này là *chính quy* nếu chúng là một dãy chính quy trong $\mathcal{O}_{X,x}$ tại mỗi điểm $x$ của lược đồ không điểm $Z(s)$ của nó. Điều này không phụ thuộc vào cơ sở, vì $\mathcal{O}_{X,x}$ là Noether và địa phương. Với $e = 1$, đây là điều kiện thông thường.

::: proposition prop:chrn-zeros (Lớp của các không điểm) {lean="none: được để lại cho một lượt sau"}
Cho $X$ có số chiều thuần $k$, và $s$ là một lát cắt chính quy của một phân thớ $\mathcal{E}$ hạng $e$. Khi đó $Z(s)$ rỗng hoặc có số chiều thuần $k - e$, và $c_e(\mathcal{E}) \cap [X] = [Z(s)]$ trong $A_{k-e}(X)$.
:::

Với $e = 1$, đây là phần 4 của @prop:chgr-chern-rules. Chứng minh cho mọi $e$ nằm ở cuối Mục 13.3. Không có chứng minh nào trước chỗ đó dùng mệnh đề này. Chỉ có @ex:chrn-tangent và @ex:chrn-27 dùng nó. Nếu $X$ là Cohen-Macaulay và $Z(s)$ có số chiều thuần $k - e$ thì $s$ chính quy theo phần 3 của @prop:sdua-cm-rules.

## Các đường thẳng trên một mặt bậc ba

::: example ex:chrn-27 (Hai mươi bảy)
Cho $K$ đóng đại số. Trên $G = \operatorname{Gr}(2, 4)$, gọi $\mathcal{S} \subset \mathcal{O}^4$ là phân thớ con phổ dụng hạng $2$ và đặt $c_i = c_i(\mathcal{S}^\vee)$. Dạng bậc ba $F$ cho ta một lát cắt $s_F$ của $\mathcal{E} = \operatorname{Sym}^3\mathcal{S}^\vee$. Các không điểm của nó là các mặt phẳng $W \subset K^4$ với $F|_W = 0$, nên chúng là các đường thẳng trên mặt $S$.

*Lớp cần tìm.* Gọi $a, b$ là các nghiệm của $\mathcal{S}^\vee$. Một bộ lọc của $\mathcal{S}^\vee$ cho ta một bộ lọc của $\mathcal{E}$, và các nghiệm của $\mathcal{E}$ là $3a, 2a + b, a + 2b, 3b$. Vậy $c_4(\mathcal{E}) = 9ab(2a^2 + 5ab + 2b^2) = 9c_2(2c_1^2 + c_2)$.

*Hai con số.* Một dạng tuyến tính $l \neq 0$ trên $K^4$ là một lát cắt của $\mathcal{S}^\vee$. Các không điểm của nó là các đường thẳng trong mặt phẳng $l = 0$, nên chúng tạo thành một $\Pi = \operatorname{Gr}(2, 3)$ có đối chiều $2$. Lược đồ trơn $G$ là chính quy (@thm:smo-regular), nên nó là Cohen-Macaulay theo nhận xét sau @def:sdua-cohen-macaulay. Do đó $c_2 \cap [G] = [\Pi]$ theo @prop:chrn-zeros. Một dạng tuyến tính thứ hai cho ta một lát cắt trên $\Pi$ có lược đồ không điểm là một điểm rút gọn, tức là đường thẳng chung của hai mặt phẳng. Vậy $\deg(c_2^2 \cap [G]) = 1$. Trên $\Pi$, ta có $0 \to \mathcal{S} \to \mathcal{O}^3 \to \mathcal{L} \to 0$ với $\mathcal{L}$ khả nghịch. Theo @def:fop-projective-bundle, $\Pi$ là $\mathbb{P}(\mathcal{O}^3) = \mathbb{P}^2$ với $\mathcal{L} = \mathcal{O}(1)$. Vậy $c_1(\mathcal{S}^\vee) = c_1(\mathcal{L})$ trên $\Pi$, và $\deg(c_1^2c_2 \cap [G]) = 1$. Con số cần tìm là $\deg(c_4(\mathcal{E}) \cap [G]) = 9(2 \cdot 1 + 1) = 27$.

*Các đường thẳng.* Cho $S$ trơn và $L$ là một đường thẳng trên $S$. Một vectơ tiếp xúc của $Z(s_F)$ tại $L$ là một họ trên $K[\varepsilon]$ gồm các đường thẳng nằm trên $S$. Đó là một biến dạng của $L$ trong $S$, và theo @prop:cohb-hilbert-tangent, các biến dạng này là các phần tử của $H^0(L, \mathcal{N}_{L/S})$. Theo @ex:cohb-line-on-cubic, $\mathcal{N}_{L/S} \cong \mathcal{O}_L(-1)$, nên nhóm này bằng $0$. Do đó $Z(s_F)$ gồm hữu hạn điểm rút gọn. Đối chiều của nó là $4$, nên $s_F$ chính quy, và $S$ chứa đúng $27$ đường thẳng. Đây là @thm:cubs-27, trong mọi đặc số.
:::

Gói Go `examples/G14/chern` thực hiện các phép tính như vậy, ở đây cho mọi $d$ cùng một lúc.

```go file=examples/G14/chern/chern.go region=sym
// Sym returns the total Chern class of Sym^d E for E of rank 2.
// The roots ua + vb and va + ub with u + v = d come in pairs.
func Sym(d int) Poly {
    c := Poly{{0, 0}: 1}
    for u := 0; 2*u <= d; u++ {
        v := d - u
        f := Poly{{0, 0}: 1, {1, 0}: int64(d), {2, 0}: int64(u * v), {0, 1}: int64((u - v) * (u - v))}
        if u == v {
            f = Poly{{0, 0}: 1, {1, 0}: int64(u)}
        }
        c = c.Mul(f)
    }
    return c
}
```

::: check chk:chrn-chern-classes

1. Biểu diễn $s_2(\mathcal{E})$ và $s_3(\mathcal{E})$ theo $c_1, c_2$ với $\mathcal{E}$ có hạng $2$.
2. Lớp $c_3(\mathcal{T}_{\mathbb{P}^3})$ có bậc nào, và $c_2(\mathcal{T}_{\mathbb{P}^3}) \cap [\mathbb{P}^3]$ là lớp nào?
3. Một dạng toàn phương trên $K^4$ cho ta một lát cắt của $\operatorname{Sym}^2\mathcal{S}^\vee$ trên $\operatorname{Gr}(2, 4)$. Tính $c_3$, và bậc của $c_1c_3$. So sánh với các đường thẳng trên $x_0x_3 = x_1x_2$.
:::
