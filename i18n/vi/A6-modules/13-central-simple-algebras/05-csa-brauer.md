---
title: Nhóm Brauer
source: content/A6-modules/13-central-simple-algebras/05-csa-brauer.md
source_hash: "8306aed4"
translator: agent
reviewed_by: ""
---

Mỗi đại số đơn tâm là $M_n(D)$ với một đại số chia tâm $D$. Nếu ta quên cỡ $n$, tích tensor trở thành một luật nhóm trên các đại số chia này, đó là nhóm Brauer của $k$.

## Tương đương Brauer

Với một đại số $A$, vành ma trận $M_m(A)$ đẳng cấu với $A \otimes M_m(k)$, qua $a \otimes E_{rs} \mapsto aE_{rs}$, ma trận có $a$ tại vị trí $(r, s)$. Ma trận khối cho $M_m(M_r(D)) \cong M_{mr}(D)$.

::: definition def:csa-brauer-equivalence (Tương đương Brauer)
Hai đại số đơn tâm $A$ và $B$ trên $k$ là **tương đương Brauer với nhau** khi $M_m(A) \cong M_n(B)$ với các $m, n \geq 1$ nào đó. Ta viết $[A]$ cho lớp của $A$.
:::

::: lean def:csa-brauer-equivalence
:::

Cho $A \cong M_r(D)$ và $B \cong M_s(D')$ với các đại số chia $D$ và $D'$. Nếu $M_m(A) \cong M_n(B)$ thì $M_{mr}(D) \cong M_{ns}(D')$, và $D \cong D'$ theo tính duy nhất trong @thm:artw-wedderburn. Ngược lại, nếu $D \cong D'$ thì $M_s(A) \cong M_{rs}(D) \cong M_r(B)$. Vậy $A$ và $B$ tương đương Brauer với nhau đúng khi chúng có các đại số chia đẳng cấu. Điều này cho thấy tương đương Brauer là một quan hệ tương đương, và mỗi lớp chứa đúng một đại số chia, sai khác một đẳng cấu. Chẳng hạn, $[M_n(k)] = [k]$ và $[M_n(\mathbb{H})] = [\mathbb{H}]$.

::: theorem thm:csa-brauer-group (Nhóm Brauer) {lean="none: Mathlib chỉ có nhóm Brauer như một tập các lớp mà không có luật nhóm"}
Các lớp đại số đơn tâm trên $k$ tạo thành một nhóm abel $\operatorname{Br}(k)$ với
$$ [A][B] = [A \otimes B], \qquad 1 = [k], \qquad [A]^{-1} = [A^{\mathrm{op}}] . $$
:::

Ta gọi $\operatorname{Br}(k)$ là **nhóm Brauer** của $k$, theo tên bài báo năm 1929 của Brauer [@brauer1929].

::: proof
Đại số $A \otimes B$ là đại số đơn tâm theo @thm:csa-tensor. Tích xác định tốt: nếu $M_m(A) \cong M_{m'}(A')$ thì
$$ M_m(A \otimes B) \cong M_m(k) \otimes A \otimes B \cong M_m(A) \otimes B \cong M_{m'}(A') \otimes B \cong M_{m'}(A' \otimes B) , $$
và tương tự với $B$. Các ánh xạ $(a \otimes b) \otimes c \mapsto a \otimes (b \otimes c)$, $a \otimes b \mapsto b \otimes a$ và $a \otimes 1 \mapsto a$ là các đẳng cấu đại số, theo @lem:csa-commuting; chúng là song ánh vì các ánh xạ không gian vectơ tương ứng là song ánh. Vậy tích có tính kết hợp và giao hoán, và $[k]$ là phần tử đơn vị. Theo @prop:csa-opposite, $[A][A^{\mathrm{op}}] = [M_N(k)] = [k]$.
:::

@fig:csa-brauer cho thấy các đại số của hai lớp trên $\mathbb{R}$.

**Trường đóng đại số.** Nếu $k$ đóng đại số, chứng minh của @cor:artw-closed cho thấy $k$ là đại số chia duy nhất trên $k$. Vậy $\operatorname{Br}(k) = 0$. Chẳng hạn $\operatorname{Br}(\mathbb{C}) = 0$.

**Đại số quaternion.** Trong $(a, b)_k$, phép liên hợp $x \mapsto \bar x$ là một đẳng cấu $(a, b)_k \to (a, b)_k^{\mathrm{op}}$, theo @prop:csa-quaternion-norm. Vậy $[(a, b)_k]^{-1} = [(a, b)_k]$, và mỗi đại số quaternion có cấp $1$ hoặc $2$ trong $\operatorname{Br}(k)$. Cấp của nó là $1$ đúng khi $(a, b)_k \cong M_2(k)$.

## Định lý Frobenius

Trong định lý tiếp theo, $D$ không nhất thiết là tâm trên $\mathbb{R}$.

::: theorem thm:csa-frobenius (Định lý Frobenius) {lean="none: định lý Frobenius về các đại số chia thực không có trong Mathlib"}
Mỗi đại số chia trên $\mathbb{R}$ đẳng cấu với $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{H}$.
:::

Chương 11 đã phát biểu định lý này trong @sec:artw-artin-wedderburn, và Frobenius chứng minh nó năm 1878 [@frobenius1878]. Chứng minh tìm các quaternion thuần ảo bên trong $D$.

::: proof
**Mỗi phần tử là số thực hoặc có bậc $2$.** Cho $x \in D$. Vành $\mathbb{R}[x]$ giao hoán, không có ước của không và hữu hạn chiều, nên nó là một trường, như trong chứng minh của @cor:artw-closed. Vậy đa thức tối tiểu của $x$ trên $\mathbb{R}$ bất khả quy. Theo [[fundamental-theorem-of-algebra|định lý cơ bản của đại số]], nó có bậc $1$ hoặc $2$ (@sec:irrt-eisenstein).

**Tập $V$.** Đặt $V = \{ x \in D : x^2 \in \mathbb{R} \text{ và } x^2 \leq 0 \}$. Nếu $x \notin \mathbb{R}$, đa thức tối tiểu của nó là $t^2 + \beta t + \gamma$ với $\beta^2 < 4\gamma$. Khi đó $y = x + \beta/2$ có $y^2 = \beta^2/4 - \gamma < 0$, nên $y \in V$. Ngoài ra $\mathbb{R} \cap V = 0$. Vậy $D = \mathbb{R} + V$, và tổng là trực tiếp một khi $V$ là một không gian con.

**$V$ là một không gian con.** Nó đóng với phép nhân với số thực. Cho $x, y \in V$ độc lập tuyến tính. Khi đó $1, x, y$ độc lập tuyến tính. Thật vậy, nếu không thì $y = \alpha + \beta x$. Nếu $\beta = 0$ thì $y \in \mathbb{R} \cap V = 0$. Nếu $\beta \neq 0$ thì $y^2 = \alpha^2 + 2\alpha\beta x + \beta^2 x^2$ buộc $\alpha = 0$. Cả hai trường hợp đều mâu thuẫn với tính độc lập của $x$ và $y$. Bây giờ $x + y \notin \mathbb{R}$ và $x - y \notin \mathbb{R}$, nên $(x + y)^2 = p(x + y) + q$ và $(x - y)^2 = r(x - y) + s$ với $p, q, r, s \in \mathbb{R}$. Tổng của hai vế trái là $2x^2 + 2y^2 \in \mathbb{R}$. Vậy $(p + r)x + (p - r)y \in \mathbb{R}$, suy ra $p = r = 0$. Khi đó $(x + y)^2 = q$. Nếu $q \geq 0$ thì $(x + y - \sqrt q)(x + y + \sqrt q) = 0$, nên $x + y = \pm\sqrt q \in \mathbb{R}$, điều này sai. Vậy $q < 0$ và $x + y \in V$.

**Một tích trong.** Với $x, y \in V$, $xy + yx = (x + y)^2 - x^2 - y^2 \in \mathbb{R}$. Vậy $\langle x, y \rangle = -\frac{1}{2}(xy + yx)$ là một dạng song tuyến tính đối xứng trên $V$, và $\langle x, x \rangle = -x^2 > 0$ với $x \neq 0$. Các phần tử trực giao của $V$ phản giao hoán với nhau.

**Ba trường hợp.** Nếu $V = 0$ thì $D = \mathbb{R}$. Nếu $\dim V = 1$ thì $V = \mathbb{R}i$ với $i^2 = -1$, và $D \cong \mathbb{C}$. Cho $\dim V \geq 2$, và lấy $i, j \in V$ trực chuẩn. Khi đó $i^2 = j^2 = -1$ và $ji = -ij$, nên @lem:csa-quaternion-maps cho một đồng cấu $\mathbb{H} = (-1, -1)_{\mathbb{R}} \to D$. Nó là đơn ánh, vì $\mathbb{H}$ đơn. Ảnh của nó có cơ sở $1, i, j, ij$, với $ij \in V$ trực giao với $i$ và $j$, vì $(ij)^2 = -1$ và $i(ij) = -j = -(ij)i$, và tương tự với $j$. Giả sử có $e \in V$ với $e \neq 0$ trực giao với $i$, $j$ và $ij$. Khi đó $e$ phản giao hoán với $i$ và $j$, nên $e(ij) = -iej = (ij)e$. Nó cũng phản giao hoán với $ij$, nên $2e(ij) = 0$ và $e = 0$. Vậy $V$ có cơ sở $i, j, ij$, và $D \cong \mathbb{H}$.
:::

## Nhóm Brauer của trường số thực

Theo @thm:csa-frobenius, các đại số chia tâm trên $\mathbb{R}$ là $\mathbb{R}$ và $\mathbb{H}$. Trường $\mathbb{C}$ không là tâm trên $\mathbb{R}$. Vậy $\operatorname{Br}(\mathbb{R})$ có hai phần tử, $[\mathbb{R}]$ và $[\mathbb{H}]$, và
$$ \operatorname{Br}(\mathbb{R}) \cong \mathbb{Z}/2 . $$ {#eq:csa-br-r}
Hệ thức $[\mathbb{H}]^2 = 1$ nói rằng $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{H} \cong M_4(\mathbb{R})$. Vì $x \mapsto \bar x$ là một đẳng cấu $\mathbb{H} \to \mathbb{H}^{\mathrm{op}}$, @prop:csa-opposite cho đẳng cấu này một cách tường minh: $p \otimes q$ đi tới ánh xạ tuyến tính thực $x \mapsto px\bar q$ của $\mathbb{H} = \mathbb{R}^4$.

::: figure fig:csa-brauer {fig=a6-csa-brauer width=0.95}
Các đại số đơn tâm trên $\mathbb{R}$ sai khác một đẳng cấu, xếp thành hai hàng. Lớp $[\mathbb{R}]$ chứa $M_n(\mathbb{R})$ có số chiều $n^2$, và lớp $[\mathbb{H}]$ chứa $M_n(\mathbb{H})$ có số chiều $4n^2$. Tích tensor cộng các lớp trong $\mathbb{Z}/2$: $\mathbb{H} \otimes \mathbb{H} \cong M_4(\mathbb{R})$.
:::

Vậy một đại số đơn tâm thực là $M_n(\mathbb{R})$ hoặc $M_n(\mathbb{H})$, và một đại số quaternion thực $(a, b)_{\mathbb{R}}$ là $\mathbb{H}$ khi $a < 0$ và $b < 0$, và là $M_2(\mathbb{R})$ trong các trường hợp còn lại (@exr:csa-real-quaternions).

::: check chk:csa-brauer
1. Lớp nào trong $\operatorname{Br}(\mathbb{R})$ chứa $\mathbb{H} \otimes \mathbb{H} \otimes \mathbb{H}$, và số chiều của nó là bao nhiêu?
2. Vì sao $\mathbb{C}$ không nằm trong $\operatorname{Br}(\mathbb{R})$?
3. Có phải $M_2(\mathbb{H}) \cong M_4(\mathbb{R})$ không?
:::
