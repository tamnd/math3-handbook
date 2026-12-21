---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/solutions.md
source_hash: "1b9ee790"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:indr-opening
1. Các phần tử $1$, $(1\ 2)$ và $(1\ 2\ 3)$ của $S_3$ nằm trong các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ của $S_4$. Vậy $\operatorname{Res}\chi_3 = 3, 1, 0$. Đây là đặc trưng của $S_3$ trên $\{1, 2, 3\}$, tức là $1 + \chi$.
2. Một đặc trưng tuyến tính là một đồng cấu $G \to \mathbb{C}^{\times}$. Thu hẹp của nó về $H$ là một đồng cấu $H \to \mathbb{C}^{\times}$, nên nó là một đặc trưng tuyến tính của $H$.
3. Vì $|G| = 2|H|$ và $\langle \chi, \chi \rangle = 1$,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\Bigl(|G| - \sum_{g \notin H}|\chi(g)|^2\Bigr) = 2 - \frac{1}{|H|}\sum_{g \notin H}|\chi(g)|^2. $$
Nếu $\chi(g) \ne 0$ với một $g \notin H$ nào đó, thì chuẩn nhỏ hơn $2$. Nó là một số nguyên dương, nên nó bằng $1$, và $\operatorname{Res}\chi$ bất khả quy theo @thm:chor-irreducibility.
:::

::: answer chk:indr-induced
1. Lớp của $(1\ 2)(3\ 4)$ có $3$ phần tử, tất cả đều nằm trong $V_4$. Vậy giá trị tại đó là $\frac{24}{4 \cdot 3} \cdot 3 = 6$. Giá trị tại $1$ là $6$, và các lớp khác không giao với $V_4$. Vậy $\operatorname{Ind}1 = 6, 0, 6, 0, 0$, tức là $1 + \operatorname{sgn} + 2\chi_2$.
2. Nếu $H$ chuẩn tắc và $g \notin H$, thì $x^{-1}gx \notin H$ với mọi $x$. Vậy mỗi số hạng $\psi^{\circ}(x^{-1}gx)$ bằng $0$.
3. Không. Bậc của $\operatorname{Ind}\psi$ là $2\psi(1)$, một số chẵn.
:::

::: answer chk:indr-reciprocity
1. Cạnh duy nhất tại $\bar\lambda$ đi tới $\chi$, nên $\operatorname{Ind}\bar\lambda = \chi$. Công thức theo lớp cho $2$ tại $1$, $\frac{6}{3 \cdot 2}(\omega^2 + \omega) = -1$ tại $r$, và $0$ tại các phép phản xạ.
2. Nếu $\psi = \psi_1 + \psi_2$ với các đặc trưng $\psi_1$ và $\psi_2$, thì $\operatorname{Ind}\psi = \operatorname{Ind}\psi_1 + \operatorname{Ind}\psi_2$ là tổng của hai đặc trưng, nên nó khả quy.
3. Mọi đặc trưng bất khả quy $\mu$ của $G$ đều tuyến tính. Theo luật thuận nghịch, $\langle \operatorname{Ind}\lambda, \mu \rangle_G = \langle \lambda, \operatorname{Res}\mu \rangle_H$, bằng $1$ nếu $\operatorname{Res}\mu = \lambda$ và bằng $0$ trong trường hợp còn lại. Vậy $\operatorname{Ind}\lambda$ là tổng của các $\mu$ với $\operatorname{Res}\mu = \lambda$, và bậc $[G : H]$ của nó là số lượng của chúng.
:::

::: answer chk:indr-permutation
1. Phần tử $(1\ 2)$ giữ cố định $\{\{1, 2\}, \{3, 4\}\}$ và đổi chỗ hai cặp $\{\{1, 3\}, \{2, 4\}\}$ và $\{\{1, 4\}, \{2, 3\}\}$. Vậy nhóm con ổn định có $2$ quỹ đạo, và hạng bằng $2$ theo @prop:indr-rank.
2. Nhóm con ổn định của một điểm là tầm thường, nên nó có $n$ quỹ đạo trên $C_n$, và hạng bằng $n$. Ngoài ra $\pi = n, 0, \dots, 0$ và $\langle \pi, \pi \rangle = n^2/n = n$.
3. Nhóm tác động bắc cầu trên $n(n - 1)$ cặp có thứ tự gồm hai điểm phân biệt. Theo định lý quỹ đạo và nhóm con ổn định, cỡ của một quỹ đạo chia hết $|G|$.
:::

::: answer chk:indr-tables
1. Lớp của $(1\ 2)(3\ 4)$ không giao với $C_3$. Lớp của $(1\ 2\ 3)$ trong $A_4$ có $4$ phần tử và chỉ giao với $C_3$ tại $(1\ 2\ 3)$, nên giá trị tại đó là $\frac{12}{3 \cdot 4} = 1$, và điều tương tự đúng với $(1\ 3\ 2)$. Vậy $\operatorname{Ind}1 = 4, 0, 1, 1 = 1 + \psi$.
2. Nhóm con $\langle i \rangle$ abel và có chỉ số $2$, nên mỗi bậc nhiều nhất bằng $2$. Với $8 = \sum \chi(1)^2$ và $5$ lớp, các bậc là $1, 1, 1, 1, 2$.
3. Cả hai đều bằng $4$ tại $1$ và bằng $0$ ngoài $T$. Trên các phép tịnh tiến, các giá trị bằng $\frac{20}{5 \cdot 4}$ nhân với tổng của $\zeta^{2b}$ trên $b \ne 0$, tức là $\zeta^2 + \zeta^4 + \zeta + \zeta^3 = -1$.
:::

::: answer chk:indr-artin-brauer
1. Trong $E = C \times P$, nhân tử cyclic $C$ giao hoán với $C$ và với $P$, nên nó nằm trong tâm. Tâm của $S_3$ là tầm thường, nên $C = 1$ và $S_3 = P$ sẽ là một $p$-nhóm. Nhưng $|S_3| = 6$.
2. Tại $1, g, g^2, g^3$, $\theta_{C_4} = 0, 4, 0, 4$, và $2 - 2\lambda_2 = 2 - 2, 2 + 2, 2 - 2, 2 + 2$.
3. $\operatorname{Ind}$ biến một đặc trưng thành một đặc trưng, đó là đặc trưng của biểu diễn cảm sinh, và nó tuyến tính. Vậy nó biến một hiệu của hai đặc trưng thành một hiệu của hai đặc trưng.
:::

::: answer chk:indr-functions
1. Với $H = G$, $f(x) = \sigma(x)f(1)$, nên $f$ được xác định bởi $f(1)$, và mỗi $w \in W$ cho một hàm $f$ như vậy. Ngoài ra $(g \cdot f)(1) = f(g) = \sigma(g)f(1)$, nên $f \mapsto f(1)$ giao hoán với $G$.
2. $\dim F = [G : H]\dim W = 3$.
3. Một $f$ bất động có $f(xg) = f(x)$ với mọi $x, g$, nên nó là hằng số, và các hằng số nằm trong $F$. Không gian các vectơ bất động có số chiều $1 = \langle \pi, 1 \rangle$.
:::

## Bài tập

::: solution exr:indr-c3-trivial
Giá trị tại $1$ là $2$. Tại $r$, lớp $\{r, r^2\}$ nằm trong $C_3$, và giá trị là $\frac{6}{3 \cdot 2}(1 + 1) = 2$. Tại các phép phản xạ, giá trị là $0$. Vậy $\operatorname{Ind}1 = 2, 0, 2 = 1 + \operatorname{sgn}$. Trong @fig:indr-reciprocity, các cạnh tại $1 \in \operatorname{Irr}(C_3)$ đi tới $1$ và $\operatorname{sgn}$.
:::

::: solution exr:indr-regular
Với $H = 1$, $\operatorname{Ind}1(g) = \sum_{x \in G}1^{\circ}(x^{-1}gx)$, bằng $|G|$ khi $g = 1$ và bằng $0$ trong trường hợp còn lại. Đây là $\chi_{\mathrm{reg}}$. Theo luật thuận nghịch, $\langle \operatorname{Ind}_1^G 1, \chi \rangle_G = \langle 1, \operatorname{Res}\chi \rangle_1 = \chi(1)$.
:::

::: solution exr:indr-s4-d4
Trong $S_4$, $r^2 = (1\ 3)(2\ 4)$ và $(1\ 2)(3\ 4)$ là tích của hai phép chuyển vị rời nhau, $r$ là một $4$-chu trình và $(1\ 3)$ là một phép chuyển vị. Vậy các thu hẹp là
$$ 1 \mapsto 1, \quad \operatorname{sgn} \mapsto 1, 1, -1, -1, 1 = \lambda_3, \quad \chi_2 \mapsto 2, 2, 0, 0, 2 = 1 + \lambda_3, $$
$$ \chi_3 \mapsto 3, -1, -1, 1, -1 = \rho + \lambda_2, \qquad \chi_3' \mapsto 3, -1, 1, -1, -1 = \rho + \lambda_1. $$
Luật thuận nghịch đọc cùng các bội đó từ phía $D_4$:
$$ \operatorname{Ind}1 = 1 + \chi_2, \quad \operatorname{Ind}\lambda_1 = \chi_3', \quad \operatorname{Ind}\lambda_2 = \chi_3, \quad \operatorname{Ind}\lambda_3 = \operatorname{sgn} + \chi_2, \quad \operatorname{Ind}\rho = \chi_3 + \chi_3'. $$
Các bậc là $3, 3, 3, 3, 6$, tức là $[S_4 : D_4] = 3$ nhân với các bậc trong $D_4$.
:::

::: solution exr:indr-gl2-lines
Mỗi đường thẳng của $\mathbb{F}_2^2$ có đúng một vectơ khác không, nên $3$ đường thẳng chính là $3$ vectơ khác không. Một ma trận giữ cố định tất cả các vectơ đó thì giữ cố định một cơ sở, nên nó là $I$, và tác động là trung thành. Vì $|\mathrm{GL}_2(\mathbb{F}_2)| = (4 - 1)(4 - 2) = 6$, tác động là một đẳng cấu lên $S_3$. Khi đó $\pi = 3, 1, 0$ và $\pi - 1 = 2, 0, -1 = \chi$.
:::

::: solution exr:indr-transitivity-modules
Định nghĩa $\Phi(g \otimes (h \otimes w)) = gh \otimes w$. Biểu thức này cân bằng trên $\mathbb{C}[K]$ trong tích tensor bên trong và trên $\mathbb{C}[H]$ trong tích tensor bên ngoài: $gh' \otimes (h \otimes w)$ và $g \otimes (h'h \otimes w)$ đều được biến thành $gh'h \otimes w$. Vậy $\Phi$ xác định tốt, và nó giao hoán với $G$. Ánh xạ $\Phi'(g \otimes w) = g \otimes (1 \otimes w)$ cũng xác định tốt, vì $gk \otimes (1 \otimes w) = g \otimes (k \otimes w) = g \otimes (1 \otimes kw)$. Khi đó $\Phi\Phi' = 1$, và $\Phi'\Phi(g \otimes (h \otimes w)) = gh \otimes (1 \otimes w) = g \otimes (h \otimes w)$. Với các đặc trưng, khẳng định này cũng suy ra từ @prop:indr-transitivity và @cor:chor-determines.
:::

::: solution exr:indr-push-pull-modules
Đặt $\Phi(g \otimes (w \otimes v)) = (g \otimes w) \otimes gv$. Với $h \in H$, $gh \otimes (w \otimes v)$ và $g \otimes (hw \otimes hv)$ đều được biến thành $(gh \otimes w) \otimes ghv$, nên $\Phi$ xác định tốt. Nó giao hoán với $G$: phần tử $g'$ biến $g \otimes (w \otimes v)$ thành $g'g \otimes (w \otimes v)$, và $\Phi$ biến phần tử này thành $(g'g \otimes w) \otimes g'gv = g'\bigl((g \otimes w) \otimes gv\bigr)$. Nó là toàn ánh, vì $(g_i \otimes w) \otimes v = \Phi(g_i \otimes (w \otimes g_i^{-1}v))$. Hai vế có cùng số chiều $[G : H]\dim W\dim V$, nên $\Phi$ là một đẳng cấu. Dạng đặc trưng của nó là @prop:indr-push-pull.
:::

::: solution exr:indr-rank-reciprocity
Phần tử $g$ giữ cố định $\pi_X(g)\pi_Y(g)$ điểm của $X \times Y$. Các giá trị là số nguyên, nên $\langle \pi_X, \pi_Y \rangle = \frac{1}{|G|}\sum_g \pi_X(g)\pi_Y(g)$, và theo bổ đề Burnside đây là số quỹ đạo trên $X \times Y$. Với $\pi_X = \operatorname{Ind}_H^G 1$, luật thuận nghịch cho $\langle 1, \operatorname{Res}\pi_Y \rangle_H$, tức là số quỹ đạo của $H$ trên $Y$. Với các điểm và các cạnh của $S_4$, $\frac{1}{24}(4 \cdot 6 + 6 \cdot 2 \cdot 2) = 2$. Nhóm con ổn định $S_3$ của điểm $4$ có hai quỹ đạo trên các cạnh: "các cạnh đi qua $4$" và "các cạnh không đi qua $4$".
:::

::: solution exr:indr-dihedral
Hoán tử $srs^{-1}r^{-1} = r^{-2}$ sinh ra $\langle r^2 \rangle$, một nhóm con chuẩn tắc, và $D_n/\langle r^2 \rangle$ có cấp $4$ với mọi bình phương đều tầm thường. Vậy bốn đặc trưng tuyến tính biến $r$ và $s$ thành $\pm 1$ một cách độc lập, theo @prop:rgal-linear-abelianization. Theo Mục 5.5, $\operatorname{Ind}\lambda_k$ có chuẩn $1$ đúng khi $2k \not\equiv 0$, tức là khi $k \ne 0, n/2$. Với $1 \le k < l \le n/2 - 1$, luật thuận nghịch cho $\langle \operatorname{Ind}\lambda_k, \operatorname{Ind}\lambda_l \rangle = \langle \lambda_k, \lambda_l + \lambda_{-l} \rangle = 0$, vì $k \not\equiv \pm l$. Vậy $n/2 - 1$ đặc trưng bậc $2$ này đôi một phân biệt. Vì $4 + 4(n/2 - 1) = 2n$, danh sách là đầy đủ theo @cor:chor-sum-squares.
:::

::: solution exr:indr-affine-p
Các phép tịnh tiến tạo thành một nhóm con chuẩn tắc $T \cong C_p$ với $F/T \cong (\mathbb{Z}/p)^{\times}$, nhóm cyclic cấp $p - 1$. Liên hợp $x \mapsto x + b$ bởi $x \mapsto cx$ cho $x \mapsto x + cb$, nên các phép tịnh tiến không tầm thường tạo thành một lớp, và các hoán tử lấp đầy $T$. Vậy $F$ có $p - 1$ đặc trưng tuyến tính. Một ánh xạ $x \mapsto ax + b$ với $a \ne 1$ có điểm bất động $b/(1 - a)$ và liên hợp với $x \mapsto ax$. Tâm hóa tử của nó là $\{x \mapsto a'x\}$, nên lớp của nó có $p$ phần tử, đó là các ánh xạ $x \mapsto ax + b$. Điều này cho $1 + 1 + (p - 2) = p$ lớp, và thêm một đặc trưng bất khả quy nữa, có bậc $d$ với $p(p - 1) = (p - 1) + d^2$, nên $d = p - 1$. Đặt $\theta(x \mapsto x + b) = \zeta^b$ với $\zeta = e^{2\pi i/p}$. Khi đó $\operatorname{Ind}_T\theta$ bằng $p - 1$ tại $1$, bằng $\frac{p(p - 1)}{p(p - 1)}\sum_{b \ne 0}\zeta^b = -1$ trên các phép tịnh tiến, và bằng $0$ ở những chỗ khác. Chuẩn của nó là $\frac{(p - 1)^2 + (p - 1)}{p(p - 1)} = 1$.
:::

::: solution exr:indr-q8
Các lớp là $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ và $\{\pm k\}$. Nhóm thương $Q_8/\{\pm 1\}$ có cấp $4$ và mọi bình phương trong đó đều tầm thường, nên nó là $V_4$. Bốn đặc trưng của nó cho $1, 1, \pm 1, \pm 1, \pm 1$, với tích của ba giá trị cuối bằng $1$. Đặt $\lambda(i) = i$ trên $\langle i \rangle$. Công thức theo lớp cho $\operatorname{Ind}\lambda = 2, -2, 0, 0, 0$: tại $-1$ giá trị là $\frac{8}{4 \cdot 1}\lambda(-1) = -2$, và tại $\pm i$ giá trị là $\frac{8}{4 \cdot 2}(i - i) = 0$. Chuẩn của nó là $\frac{1}{8}(4 + 4) = 1$, và $4 + 4 = 8$ hoàn tất bảng.
:::

::: solution exr:indr-compute
Phép kiểm thử `TestS5Pairs` trong `examples/A8/induce/induce_test.go` làm việc này. Nó mở rộng mỗi hoán vị của các điểm lên $10$ cặp, dựng $S_5$ bằng `Closure`, và gọi `PermRank` trên các điểm và trên các cặp. Trên các lớp có kiểu chu trình $1^5$, $2\,1^3$, $3\,1^2$, $2^2\,1$, $4\,1$, $3\,2$ và $5$, với các cỡ $1, 10, 20, 15, 30, 20, 24$, các cặp cho $\pi = 10, 4, 1, 2, 0, 1, 0$, và
$$ \langle \pi, \pi \rangle = \tfrac{1}{120}(100 + 160 + 20 + 60 + 20) = 3. $$
Với $\chi_4 = 4, 2, 1, 0, 0, -1, -1$, ta có $\langle \pi, \chi_4 \rangle = \frac{1}{120}(40 + 80 + 20 - 20) = 1$. Vậy $\chi_5 = \pi - 1 - \chi_4 = 5, 1, -1, 1, -1, 1, 0$, với chuẩn $\frac{1}{120}(25 + 10 + 20 + 15 + 30 + 20) = 1$. Phép kiểm thử xác nhận rằng $1$, $\chi_4$ và $\chi_5$ trực chuẩn. Với $A_5$, phép kiểm thử `TestA5SixPoints` tìm $6$ nhóm con cấp $5$, cho $A_5$ tác động trên chúng bằng phép liên hợp, và tìm được hạng $2$, nên tác động là bắc cầu kép theo @thm:indr-doubly-transitive.
:::

::: solution exr:indr-lean-char-tensor
```lean
import Mathlib.RepresentationTheory.Character

example {k G V W : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [AddCommGroup W] [Module k W] [FiniteDimensional k V] [FiniteDimensional k W]
    (ρ : Representation k G V) (σ : Representation k G W) (g : G) :
    (ρ.tprod σ).character g = ρ.character g * σ.character g := by
  rw [Representation.char_tensor, Pi.mul_apply]
```
Bổ đề `Representation.char_tensor` phát biểu đẳng thức giữa các hàm, $\chi_{\rho \otimes \sigma} = \chi_\rho \cdot \chi_\sigma$. `Pi.mul_apply` tính giá trị của tích hai hàm tại $g$.
:::

::: solution exr:indr-doubly-transitive-commutant
Gọi $P_g$ là ma trận hoán vị của $g$. Khi đó $(P_gTP_g^{-1})_{gx, gy} = T_{x, y}$, nên $T$ giao hoán với mọi $P_g$ đúng khi $T_{gx, gy} = T_{x, y}$. Một ma trận $T$ như vậy là hằng trên mỗi quỹ đạo của $G$ trên $X \times X$. Các ma trận chỉ thị của $r$ quỹ đạo tạo thành một cơ sở, nên không gian này có số chiều $r$. Theo @prop:chor-hom-dim, số chiều này là $\dim \operatorname{End}_G(\mathbb{C}X) = \langle \pi, \pi \rangle$.
:::

::: solution exr:indr-artin-span
Cho $\varphi$ là một hàm lớp với $\langle \varphi, \operatorname{Ind}_A\lambda \rangle_G = 0$ với mọi $A$ và $\lambda$ như vậy. Theo luật thuận nghịch, $\langle \operatorname{Res}_A\varphi, \lambda \rangle_A = 0$ với mỗi đặc trưng tuyến tính $\lambda$ của $A$. Các đặc trưng này là một cơ sở của các hàm lớp của $A$ (@thm:chor-basis và @thm:rgal-abelian-degree-one), nên $\operatorname{Res}_A\varphi = 0$. Mỗi $g$ nằm trong nhóm con cyclic $\langle g \rangle$, nên $\varphi(g) = 0$. Phần bù trực giao của không gian sinh bằng $0$, nên không gian sinh là toàn bộ các hàm lớp.
:::

::: solution exr:indr-function-character
Các lớp kề $Hg_i^{-1}$ phủ $G$ và không giao nhau, nên $F = \bigoplus_i F_i$, và $f \mapsto f(g_i^{-1})$ đồng nhất $F_i$ với $W$. Hàm $g \cdot f$ có giá nằm trong $(\text{support of } f)g^{-1}$, nên $g$ biến $F_i$ thành $F_j$ với $Hg_i^{-1}g^{-1} = Hg_j^{-1}$, tức là $gg_iH = g_jH$. Chỉ các $F_i$ với $g_i^{-1}gg_i \in H$ mới đóng góp vào vết. Với chúng,
$$ (g \cdot f)(g_i^{-1}) = f\bigl((g_i^{-1}gg_i)g_i^{-1}\bigr) = \sigma(g_i^{-1}gg_i)f(g_i^{-1}), $$
nên vết trên $F_i$ là $\psi(g_i^{-1}gg_i)$. Tổng là $\sum_i \psi^{\circ}(g_i^{-1}gg_i) = \operatorname{Ind}\psi(g)$.
:::

::: solution exr:indr-normal-restriction
Với $h \in H$, mọi $x^{-1}hx$ đều nằm trong $H$. Viết $x = g_iy$ với $y \in H$. Khi đó
$$ \operatorname{Ind}\psi(h) = \frac{1}{|H|}\sum_i\sum_{y \in H}\psi(y^{-1}g_i^{-1}hg_iy) = \sum_i \psi(g_i^{-1}hg_i) = \sum_i \psi^{g_i}(h). $$
Mỗi $\psi^g$ là một đặc trưng bất khả quy của $H$, có cùng chuẩn với $\psi$, và $\psi^{gy} = \psi^g$ với $y \in H$. Vậy, theo luật thuận nghịch, $\langle \operatorname{Ind}\psi, \operatorname{Ind}\psi \rangle = \langle \psi, \sum_i \psi^{g_i} \rangle$ là số lớp kề $gH$ với $\psi^g = \psi$. Nó bằng $1$ đúng khi $\psi^g \ne \psi$ với mọi $g \notin H$. Trong $D_n$, $\lambda_k^s = \lambda_{-k}$, khác $\lambda_k$ đúng khi $2k \not\equiv 0$. Trong $F_{20}$, phép liên hợp bởi $x \mapsto ax$ biến $\theta$ thành $b \mapsto \zeta^{b/a}$, khác $\theta$ khi $a \ne 1$.
:::

::: solution exr:indr-brauer-reduction
1. $V$ đóng với phép cộng và phép lấy phần tử đối. Với $\chi \in R(G)$, @prop:indr-push-pull cho $\chi \cdot \operatorname{Ind}_E\varphi = \operatorname{Ind}_E(\varphi \cdot \operatorname{Res}\chi)$, và $\varphi \cdot \operatorname{Res}\chi \in R(E)$.
2. Một nhóm cyclic $A$ là sơ cấp với mọi số nguyên tố $p$: nó là tích của $p$-nhóm con Sylow của nó với một nhóm cyclic có cấp nguyên tố cùng nhau với $p$. Chứng minh của @thm:indr-artin viết $|G| \cdot 1 = \sum_A \operatorname{Ind}_A\theta_A$ với $\theta_A \in R(A)$.
3. Không có số nguyên tố $p$ nào chia hết đồng thời $|G|$ và mọi $m_p$, vì $p \nmid m_p$ khi $p$ chia hết $|G|$. Vậy tồn tại các số nguyên $a$ và $b_p$ với $a|G| + \sum_p b_pm_p = 1$, và $1 = a|G| \cdot 1 + \sum_p b_pm_p \cdot 1 \in V$. Một iđêan chứa $1$ thì bằng $R(G)$.
4. Mỗi $\varphi \in R(E)$ là một tổ hợp nguyên của các đặc trưng bất khả quy của $E$, mỗi đặc trưng có dạng $\operatorname{Ind}_{E'}^E\lambda$. Một nhóm con $E'$ của một nhóm sơ cấp là sơ cấp. Theo @prop:indr-transitivity, $\operatorname{Ind}_E^G\operatorname{Ind}_{E'}^E\lambda = \operatorname{Ind}_{E'}^G\lambda$. Vậy mỗi đặc trưng của $G$ là một tổ hợp nguyên như trong @thm:indr-brauer. Phần khó của chứng minh Brauer là sự tồn tại của các $m_p$ [@serre1977, Chapter 10].
:::

::: solution exr:indr-frobenius-1898
1. Với $\chi \in \operatorname{Irr}(G)$, $\langle \operatorname{Ind}\psi, \chi \rangle = \langle \psi, \operatorname{Res}\chi \rangle_H$ là một số nguyên lớn hơn hoặc bằng $0$, vì cả hai đều là đặc trưng của $H$ (@cor:chor-multiplicity). Theo @thm:chor-basis, $\operatorname{Ind}\psi = \sum_\chi \langle \operatorname{Ind}\psi, \chi \rangle\chi$, và đây là một đặc trưng có bậc $[G : H]\psi(1) > 0$.
2. $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H = \frac{1}{|H|}\bigl(|G| - \sum_{g \notin H}|\chi(g)|^2\bigr) = [G : H] - \frac{1}{|H|}\sum_{g \notin H}|\chi(g)|^2$. Dấu bằng xảy ra đúng khi $\chi(g) = 0$ với mọi $g \notin H$.
3. $\chi_2 = 2, 0, 2, -1, 0$ bằng $0$ tại các hoán vị lẻ. Thu hẹp $\lambda + \bar\lambda$ của nó có chuẩn $2 = [S_4 : A_4]$.
:::
