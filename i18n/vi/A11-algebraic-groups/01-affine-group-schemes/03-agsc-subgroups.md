---
title: "Hạt nhân và hạt nhân Frobenius"
source: content/A11-algebraic-groups/01-affine-group-schemes/03-agsc-subgroups.md
source_hash: "4c687ed0"
translator: agent
reviewed_by: ""
---

Một hạt nhân có thể có một điểm duy nhất trên mọi trường và có một đại số lớn. Các hạt nhân của Frobenius là nguồn chính của các nhóm như vậy.

## Hạt nhân

Một *đồng cấu* $\varphi \colon G \to H$ giữa các lược đồ nhóm afin là một họ các đồng cấu nhóm $\varphi(R) \colon G(R) \to H(R)$ tự nhiên theo $R$. Theo phần 3 của @thm:tnag-hopf, có đúng một đồng cấu đại số Hopf $\varphi^* \colon \mathcal{O}(H) \to \mathcal{O}(G)$ với $\varphi(R)(g) = g \circ \varphi^*$ với mọi $R$ và $g$. Với một lược đồ nhóm afin $G$, ta viết $I_G = \ker \varepsilon$ để chỉ iđêan các hàm triệt tiêu tại $e$.

::: proposition prop:agsc-kernel (Hạt nhân của một đồng cấu) {lean="none: Mathlib has no kernels of group schemes"}
Cho $\varphi \colon G \to H$ là một đồng cấu giữa các lược đồ nhóm afin, và cho $J$ là iđêan của $\mathcal{O}(G)$ sinh bởi $\varphi^*(I_H)$. Khi đó hàm tử $\ker \varphi$, với $(\ker \varphi)(R) = \ker \varphi(R)$, là lược đồ nhóm con đóng $V(J)$ của $G$. Vậy $\mathcal{O}(\ker \varphi) = \mathcal{O}(G)/J$. Nếu $h_1, \dots, h_m$ sinh ra iđêan $I_H$, thì $\varphi^*(h_1), \dots, \varphi^*(h_m)$ sinh ra $J$.
:::

::: proof
Viết $A = \mathcal{O}(G)$ và $B = \mathcal{O}(H)$. Phần tử trung hòa của $H(R)$ là ánh xạ $b \mapsto \varepsilon_H(b) \cdot 1$. Vậy $g \in G(R)$ nằm trong $\ker \varphi(R)$ khi và chỉ khi $g(\varphi^*(b)) = \varepsilon_H(b)$ với mọi $b \in B$. Vì $\varphi^*(1) = 1$, điều này nói rằng $g(\varphi^*(b - \varepsilon_H(b))) = 0$ với mọi $b$. Các phần tử $b - \varepsilon_H(b)$ chính là các phần tử của $I_H$. Vậy $g \in \ker \varphi(R)$ khi và chỉ khi $g$ triệt tiêu trên $\varphi^*(I_H)$, tức là trên $J$.

Vậy $(\ker \varphi)(R) = V(J)(R)$, và tập này là một nhóm con của $G(R)$, vì nó là hạt nhân của một đồng cấu nhóm. Theo @lem:agsc-closed-subgroup, $V(J)$ là một lược đồ nhóm con đóng với đại số $A/J$. Nếu $I_H = \sum_i Bh_i$, thì $\varphi^*(I_H) \subseteq \sum_i A\varphi^*(h_i)$, nên các phần tử $\varphi^*(h_i)$ sinh ra $J$.
:::

Nếu $x_1, \dots, x_m$ sinh ra $A$, thì các phần tử $x_i - \varepsilon(x_i)$ sinh ra $I_G$: với $f = P(x_1, \dots, x_m)$ trong $I_G$, phần tử $f - P(\varepsilon(x_1), \dots, \varepsilon(x_m))$ nằm trong iđêan của chúng, và $P(\varepsilon(x_1), \dots, \varepsilon(x_m)) = \varepsilon(f) = 0$.

::: example ex:agsc-artin-schreier (Một hạt nhân là nhóm hằng $\mathbb{Z}/p$)
Cho $\operatorname{char} k = p > 0$ và $\varphi(r) = r^p - r$ trên $\mathbb{G}_a$. Khi đó $\varphi^*(x) = x^p - x$, nên $\mathcal{O}(\ker \varphi) = k[x]/(x^p - x)$ với $x$ nguyên thủy. Vì $x^p - x = \prod_{a \in \mathbb{F}_p}(x - a)$, định lý phần dư Trung Hoa cho $k[x]/(x^p - x) \cong k^{\mathbb{F}_p}$, với $x \mapsto \sum_a a e_a$. Ánh xạ này tương thích với $\Delta$:
$$ \Delta\Big(\sum_a a e_a\Big) = \sum_{b, c} (b + c) e_b \otimes e_c = \Big(\sum_b be_b\Big) \otimes 1 + 1 \otimes \Big(\sum_c ce_c\Big) . $$
Vậy $\ker \varphi$ là nhóm hằng $\mathbb{Z}/p$ của mục 9 của @prop:agsc-examples.
:::

## Cấu xạ Frobenius

Từ đây trở đi $\operatorname{char} k = p > 0$. Cho $G_0$ là một lược đồ nhóm afin trên $\mathbb{F}_p$ với $A_0 = \mathcal{O}(G_0)$. Khi đó $A = A_0 \otimes_{\mathbb{F}_p} k$ là một đại số Hopf trên $k$, với các ánh xạ của $A_0$ được mở rộng $k$-tuyến tính. Lược đồ nhóm của đại số này là $G = G_0 \otimes k$, với $G(R) = \operatorname{Hom}_{\mathbb{F}_p}(A_0, R)$. Các nhóm của @prop:agsc-examples có phương trình với hệ số nguyên có dạng này.

::: definition def:agsc-frobenius (Cấu xạ Frobenius, hạt nhân Frobenius) {lean="none: Mathlib has no Frobenius of a group scheme"}
Cho $G = G_0 \otimes k$ với $A = A_0 \otimes_{\mathbb{F}_p} k$. Ánh xạ $k$-tuyến tính $F \colon A \to A$ với $F(f \otimes c) = f^p \otimes c$ với $f \in A_0$ và $c \in k$ là *đối cấu xạ của Frobenius*. **Cấu xạ Frobenius của nhóm** $F_G \colon G \to G$ là $F_G(g) = g \circ F$. Với $r \geq 1$, hạt nhân $G_{(r)}$ của $F_G^r$ là **hạt nhân Frobenius của lược đồ nhóm** thứ $r$ của $G$.
:::

Ánh xạ $F$ là một đồng cấu $k$-đại số, vì $(f + f')^p = f^p + f'^p$ trong $A_0$. Với $f \in A_0$ có $\Delta(f) = \sum_j a_j \otimes b_j$ trong $A_0 \otimes A_0$, ta có
$$ \Delta(f^p) = \Delta(f)^p = \sum_j a_j^p \otimes b_j^p = (F \otimes F)(\Delta(f)) , $$
vì lũy thừa bậc $p$ có tính cộng tính trong vành $A_0 \otimes A_0$ có đặc số $p$. Ngoài ra $\varepsilon(f^p) = \varepsilon(f)^p = \varepsilon(f)$, vì $\varepsilon(f) \in \mathbb{F}_p$, và $S(f^p) = S(f)^p$. Vậy $F$ là một đồng cấu đại số Hopf, và $F_G$ là một đồng cấu theo phần 3 của @thm:tnag-hopf.

Trên các điểm, $f(F_G(g)) = g(f^p) = f(g)^p$ với $f \in A_0$: với $\mathrm{GL}_n$, cấu xạ này gửi $(g_{ij})$ đến $(g_{ij}^p)$.

Với mọi $G$ trên một trường có đặc số $p$, vẫn có một đồng cấu $G \to G^{(p)}$, là cấu xạ Frobenius tương đối, ở đó $\mathcal{O}(G^{(p)}) = A \otimes_k k$ với $k$ là một $k$-đại số qua $c \mapsto c^p$. Các hạt nhân của đồng cấu này có các tính chất dưới đây. Ta không dùng và không chứng minh điều này.

## Hạt nhân Frobenius

Cho $A_0$ được sinh bởi $x_1, \dots, x_m$, và đặt $y_i = x_i - \varepsilon(x_i)$ và $q = p^r$. Khi đó $F^r(y_i) = y_i^q$, vì $\varepsilon(x_i) \in \mathbb{F}_p$. Các phần tử $y_i$ sinh ra $I_G$, và $F^r(ay_i) = F^r(a)y_i^q$. Vậy theo @prop:agsc-kernel, iđêan của $G_{(r)}$ được sinh bởi $y_1^q, \dots, y_m^q$, và
$$ \mathcal{O}(G_{(r)}) = A/(y_1^q, \dots, y_m^q) . $$ {#eq:agsc-frobenius-kernel}

::: proposition prop:agsc-frobenius-kernel (Hạt nhân Frobenius) {lean="none: Mathlib has no Frobenius kernels"}
Cho $G = G_0 \otimes k$ với $\mathcal{O}(G_0)$ được sinh bởi $m$ phần tử, và cho $r \geq 1$.

1. $G_{(r)}$ là hữu hạn, và $\dim_k \mathcal{O}(G_{(r)}) \leq p^{rm}$.
2. $G_{(r)}(R) = \{e\}$ với mọi $k$-đại số rút gọn $R$, nói riêng với mọi trường chứa $k$.
3. $\mathcal{O}(\mathrm{GL}_{n,(r)}) \cong k[y_{ij}]/(y_{ij}^{p^r})$, ở đó $y_{ij} = x_{ij} - \delta_{ij}$, nên đại số này có số chiều $p^{rn^2}$.
:::

::: proof
1. Theo @eq:agsc-frobenius-kernel, ảnh của các đơn thức $y_1^{a_1} \cdots y_m^{a_m}$ với mọi $a_i < q$ sinh ra $\mathcal{O}(G_{(r)})$ như một không gian vectơ. Có $q^m = p^{rm}$ đơn thức như vậy.
2. Cho $g \in G_{(r)}(R)$. Khi đó $g(y_i)^q = 0$, nên $g(y_i) = 0$ vì $R$ không có phần tử lũy linh khác không. Vậy $g(x_i) = \varepsilon(x_i)$ với mọi $i$. Các phần tử $x_i$ sinh ra $A$, nên $g = e$.
3. Đại số của $\mathrm{GL}_n$ có các phần tử sinh $x_{ij}$ và $t$, với $\varepsilon(t) = 1$. Đặt $C = k[x_{ij}, t]/(t\det(x) - 1, y_{ij}^q, (t - 1)^q)$ và $B = k[y_{ij}]/(y_{ij}^q)$. Trong $B$ ta có $x_{ij}^q = y_{ij}^q + \delta_{ij} = \delta_{ij}$. Lũy thừa bậc $q$ là một đồng cấu vành, nên $\det(x)^q = \det(x_{ij}^q) = \det(1) = 1$. Vậy $\det(x)$ là một phần tử khả nghịch của $B$ với nghịch đảo $\det(x)^{q-1}$. Hơn nữa $(\det(x)^{q-1} - 1)^q = \det(x)^{q(q-1)} - 1 = 0$. Vậy $t \mapsto \det(x)^{q-1}$ xác định một ánh xạ $C \to B$. Ánh xạ $B \to C$ gửi $y_{ij}$ đến lớp của nó là nghịch đảo của ánh xạ này, vì $t = \det(x)^{-1}$ trong $C$. Các đơn thức theo các $y_{ij}$ với số mũ nhỏ hơn $q$ tạo thành một cơ sở của $B$, và có $q^{n^2}$ đơn thức như vậy.
:::

Vậy các trường không thấy $G_{(r)}$. Với $\mathbb{G}_a$ ta có $\mathcal{O}(\mathbb{G}_{a,(r)}) = k[x]/(x^{p^r})$, nên $\mathbb{G}_{a,(1)} = \alpha_p$. Với $\mathbb{G}_m$, $x$ khả nghịch modulo $(x - 1)^{p^r}$, nên ta có $k[x]/((x - 1)^{p^r}) = k[x]/(x^{p^r} - 1)$, nên $\mathbb{G}_{m,(r)} = \mu_{p^r}$. Các hạt nhân tạo thành một tháp $G_{(1)} \subseteq G_{(2)} \subseteq \cdots$, vì $F_G^r(g) = e$ kéo theo $F_G^{r+1}(g) = e$ (@fig:agsc-frobenius).

::: example ex:agsc-gl2-frobenius (Hạt nhân Frobenius của $\mathrm{GL}_2$)
Với $n = 2$ và $r = 1$, đại số là $k[y_{11}, y_{12}, y_{21}, y_{22}]$ với $y_{ij}^p = 0$, có số chiều $p^4$. Một điểm là một ma trận $1 + y$ có bốn phần tử $y_{ij}$ thỏa mãn $y_{ij}^p = 0$. Một ma trận như vậy khả nghịch, vì $\det(1 + y)^p = \det(1 + y^{(p)}) = 1$, ở đó $y^{(p)} = 0$ là ma trận của các $y_{ij}^p$. Tích $(1 + y)(1 + y')$ là $1 + z$ với $z_{ij} = y_{ij} + y'_{ij} + \sum_l y_{il}y'_{lj}$. Khi đó $z_{ij}^p = y_{ij}^p + y'^p_{ij} + \sum_l y_{il}^p y'^p_{lj} = 0$.
:::

::: figure fig:agsc-frobenius {fig=a11-agsc-frobenius width=0.8}
Các hạt nhân Frobenius $G_{(1)} \subseteq G_{(2)} \subseteq G_{(3)}$ bên trong $G$, mỗi hạt nhân có một điểm $e$ duy nhất trên mọi trường. Với $G = \mathrm{GL}_n$, đại số của $G_{(r)}$ có số chiều $p^{rn^2}$.
:::

## Tính các số chiều

Phương thức `FrobeniusKernel` của `examples/A11/hopf` thêm các hệ thức của @eq:agsc-frobenius-kernel, và `Dim` đếm các đơn thức chuẩn. Với $\mathrm{GL}_2$ và $r = 1$, các phép kiểm thử tìm được $16$, $81$ và $625$ trên $\mathbb{F}_2$, $\mathbb{F}_3$ và $\mathbb{F}_5$, và $256$ trên $\mathbb{F}_2$ với $r = 2$.

::: check chk:agsc-subgroups
1. Nhóm $\mathbb{Z}/p$ của @ex:agsc-artin-schreier có $p$ điểm trên $k$. Tại sao điều này không mâu thuẫn với phần 2 của @prop:agsc-frobenius-kernel?
2. $\mathbb{G}_{a,(2)}$ là nhóm con nào của $\mathbb{G}_a$, và đại số của nó có số chiều bằng bao nhiêu?
3. Chứng minh rằng $\alpha_p(R) \neq \{0\}$ với $R = k[x]/(x^2)$ và với mọi $p$.
:::
