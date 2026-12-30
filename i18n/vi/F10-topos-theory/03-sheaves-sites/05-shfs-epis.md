---
title: "Ánh xạ toàn ánh địa phương"
source: content/F10-topos-theory/03-sheaves-sites/05-shfs-epis.md
source_hash: "a090c157"
translator: agent
reviewed_by: ""
---

Trong các tiền bó, một ánh xạ là đơn cấu hoặc toàn cấu khi và chỉ khi nó là đơn ánh hoặc toàn ánh tại mỗi giai đoạn (@prop:pshf-mono-epi). Trong các bó, các đơn cấu vẫn như cũ, nhưng các toàn cấu là các ánh xạ toàn ánh địa phương của @def:shfs-local. Ngoài ra, một ánh xạ bó vừa là đơn cấu vừa là toàn cấu thì là một đẳng cấu.

## Hai ánh xạ trùng nhau trên một tiền bó con

Phép thử cho các toàn cấu dùng hai ánh xạ đi ra từ một bó, trùng nhau tại một phần tử khi và chỉ khi phần tử ấy nằm địa phương trong một tiền bó con cho trước.

::: lemma lem:shfs-glue-two (Hai bản sao dán theo một tiền bó con) {lean="none: Mathlib chứng minh tiêu chuẩn toàn cấu theo một con đường khác, và chương này không có liên kết với Lean"}
Cho $G$ là một bó và $A \subseteq G$ là một tiền bó con. Cho $P = G \sqcup_A G$ là đối tích thớ trong $\mathsf{PSh}(\mathcal{C})$ của phép bao hàm của $A$ với chính nó, với các ánh xạ $\iota_1, \iota_2 \colon G \to P$. Đặt $u_1 = \eta \iota_1$ và $u_2 = \eta \iota_2 \colon G \to \mathbf{a} P$. Khi đó với $y \in G(c)$,
$$ u_1(y) = u_2(y) \iff \{ f \colon y \cdot f \in A \} \text{ phủ } c . $$
:::

::: proof
Đối tích thớ được tạo tại mỗi giai đoạn. Trong các tập hợp, đối tích thớ của một đơn ánh $A(c) \to G(c)$ với chính nó là hai bản sao của $G(c)$, dán với nhau theo $A(c)$. Vậy $\iota_1(y) = \iota_2(y')$ khi và chỉ khi $y = y' \in A(c)$, và $\iota_i(y) = \iota_i(y')$ chỉ khi $y = y'$.

Theo @lem:shfs-unit-local, $\eta(p) = \eta(p')$ kéo theo $p$ và $p'$ trùng nhau trên một sàng phủ. Ngược lại, nếu chúng trùng nhau trên một sàng phủ, thì $\eta(p)$ và $\eta(p')$ cũng vậy, và khi đó chúng bằng nhau vì $\mathbf{a} P$ là tách. Do đó $u_1(y) = u_2(y)$ khi và chỉ khi $\iota_1(y \cdot f) = \iota_2(y \cdot f)$ với mỗi $f$ trong một sàng phủ nào đó. Tức là sàng $\{ f \colon y \cdot f \in A \}$ chứa một sàng phủ, nên nó phủ theo @prop:gtop-saturation.
:::

## Đơn cấu và toàn cấu

::: theorem thm:shfs-epi (Đơn cấu và toàn cấu của các bó) {lean="none: Mathlib có hai phần dưới tên CategoryTheory.Sheaf.Hom.mono_iff_presheaf_mono và CategoryTheory.Sheaf.isLocallySurjective_iff_epi, và chương này không có liên kết với Lean"}
Cho $\varphi \colon F \to G$ là một ánh xạ bó trên một site $(\mathcal{C}, J)$.

1. $\varphi$ là một đơn cấu trong $\mathsf{Sh}(\mathcal{C}, J)$ khi và chỉ khi $\varphi$ là đơn ánh tại mỗi giai đoạn.
2. $\varphi$ là một toàn cấu trong $\mathsf{Sh}(\mathcal{C}, J)$ khi và chỉ khi $\varphi$ là toàn ánh địa phương.
:::

::: proof
1. Một ánh xạ đơn ánh tại mỗi giai đoạn là một đơn cấu trong các tiền bó, nên cũng là một đơn cấu trong các bó. Ngược lại, cho $\varphi$ là một đơn cấu, và cho $x, x' \in F(c)$ với $\varphi(x) = \varphi(x')$. Theo bổ đề Yoneda (@thm:yon-lemma) và @thm:shfs-sheafification, các ánh xạ bó $\mathbf{a} \mathsf{y}(c) \to F$ tương ứng với các phần tử của $F(c)$. Với các ánh xạ $\tilde{x}$ và $\tilde{x}'$ ứng với $x$ và $x'$, cả $\varphi \tilde{x}$ lẫn $\varphi \tilde{x}'$ đều là ánh xạ ứng với $\varphi(x) = \varphi(x')$. Vì $\varphi$ là một đơn cấu, $\tilde{x} = \tilde{x}'$, và $x = x'$.

2. Cho $\varphi$ là toàn ánh địa phương, và cho $\alpha, \beta \colon G \to H$ là các ánh xạ bó với $\alpha \varphi = \beta \varphi$. Cho $y \in G(c)$. Với $f$ trong sàng phủ $\{ f \colon y \cdot f \in \varphi(F) \}$, viết $y \cdot f = \varphi(x)$. Khi đó $\alpha(y) \cdot f = \alpha \varphi(x) = \beta \varphi(x) = \beta(y) \cdot f$. Vì $H$ là tách, $\alpha(y) = \beta(y)$. Vậy $\varphi$ là một toàn cấu.

   Ngược lại, cho $\varphi$ là một toàn cấu. Áp dụng @lem:shfs-glue-two cho ảnh $A = \varphi(F)$, một tiền bó con của $G$. Với $x \in F(c)$, $\iota_1 \varphi(x) = \iota_2 \varphi(x)$, vì $\varphi(x) \in A$. Vậy $u_1 \varphi = u_2 \varphi$, và $u_1 = u_2$ vì $\varphi$ là một toàn cấu. Theo bổ đề, sàng $\{ f \colon y \cdot f \in \varphi(F) \}$ phủ $c$ với mỗi $y \in G(c)$. Vậy $\varphi$ là toàn ánh địa phương.
:::

Phần 1 thử bằng $\mathbf{a} \mathsf{y}(c)$, vì $\mathsf{y}(c)$ không nhất thiết là một bó. Với một tôpô dưới chính tắc, $\mathsf{y}(c)$ là đủ.

::: corollary cor:shfs-balanced (Đơn cấu là bộ cân bằng) {lean="none: Mathlib có các phạm trù cân bằng dưới tên CategoryTheory.Balanced, và chương này không có liên kết với Lean"}
1. Mỗi đơn cấu $m \colon A \to F$ trong $\mathsf{Sh}(\mathcal{C}, J)$ là một bộ cân bằng của hai ánh xạ $F \to Q$.
2. Một ánh xạ bó vừa là đơn cấu vừa là toàn cấu thì là một đẳng cấu.
:::

::: proof
1. Theo @thm:shfs-epi, ta có thể lấy $A$ là một tiền bó con của $F$, với $m$ là phép bao hàm. Cho $u_1, u_2 \colon F \to Q = \mathbf{a}(F \sqcup_A F)$ là các ánh xạ của @lem:shfs-glue-two. Các bộ cân bằng của các bó được tạo tại mỗi giai đoạn (@prop:shfs-limits-colimits). Vậy bộ cân bằng của $u_1$ và $u_2$ là tiền bó con gồm các $y$ mà với chúng $S = \{ f \colon y \cdot f \in A \}$ phủ. Điều này đúng với $y \in A(c)$, vì khi đó $S$ là cực đại. Ngược lại, cho $S$ phủ $c$. Họ tương thích $(y \cdot f)_{f \in S}$ cho bó $A$ có một phần tử dán $a \in A(c)$. Trong $F$, cả $a$ lẫn $y$ đều là phần tử dán của họ này, nên $y = a \in A(c)$. Do đó bộ cân bằng là $A$.

2. Cho $m$ vừa là đơn cấu vừa là toàn cấu. Theo phần 1, $m$ là một bộ cân bằng của một cặp $u_1, u_2$ nào đó. Khi đó $u_1 m = u_2 m$, nên $u_1 = u_2$, vì $m$ là một toàn cấu. Bộ cân bằng của một ánh xạ với chính nó là ánh xạ đồng nhất, nên $m$ là một đẳng cấu.
:::

## Ánh xạ mũ trên một đường tròn

Ví dụ tiêu chuẩn về một toàn cấu bó không là toàn ánh tại mỗi giai đoạn là ánh xạ mũ. Cho $X = S^1 = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$. Với tập mở $U \subseteq X$, cho $C(U, \mathbb{C})$ và $C(U, \mathbb{C}^\times)$ là các hàm liên tục trên $U$ nhận giá trị trong $\mathbb{C}$ và trong $\mathbb{C} \setminus \{0\}$. Cả hai đều là các bó trên $\mathsf{Open}(X)$, và $f \mapsto \exp \circ f$ là một ánh xạ $\exp \colon C(-, \mathbb{C}) \to C(-, \mathbb{C}^\times)$.

::: example ex:shfs-exp (Toàn cấu nhưng không là toàn ánh)
Ánh xạ $\exp$ là toàn ánh địa phương, nên nó là một toàn cấu bó theo @thm:shfs-epi. Nó không là toàn ánh tại $X$.

*Toàn ánh địa phương.* Cho $g \in C(U, \mathbb{C}^\times)$ và $x \in U$. Theo tính liên tục, một lân cận mở $V \subseteq U$ của $x$ được ánh xạ vào đĩa tâm $g(x)$ bán kính $\lvert g(x) \rvert$. Trên $V$, hàm $w \mapsto \lambda + \operatorname{Log}(g(w) / g(x))$ là một lôgarit liên tục của $g$, với một $\lambda$ cố định sao cho $e^\lambda = g(x)$ và với $\operatorname{Log}$ là lôgarit chính trên nửa mặt phẳng phải. Vậy sàng các $V$ mà trên đó $g$ có một lôgarit phủ $U$. F6 dùng cùng lập luận này trên $\mathbb{C} \setminus \{0\}$ (@prop:shv-exponential).

*Không là toàn ánh.* Cho $z \in C(X, \mathbb{C}^\times)$ là phép bao hàm, và giả sử $\exp \circ f = z$. Đặt $h(t) = f(e^{it}) - it$ với $t \in [0, 2 \pi]$. Khi đó $e^{h(t)} = 1$, nên $h$ là liên tục với giá trị trong $2 \pi i \mathbb{Z}$, và nó là hằng. Nhưng $h(2 \pi) = f(1) - 2 \pi i = h(0) - 2 \pi i$, mâu thuẫn.
:::

@fig:shfs-exponential-map chỉ ra hai cung với các lôgarit của $z$. Chúng trùng nhau trên một phần của phần giao và sai khác $2 \pi i$ trên phần còn lại, nên chúng không dán được.

::: figure fig:shfs-exponential-map {fig=f10-shfs-exponential-map width=0.95}
Đường tròn với các cung $U_1 = S^1 \setminus \{-1\}$ và $U_2 = S^1 \setminus \{1\}$. Trên $U_1$, lôgarit của $z$ là $i t$ với $t \in (-\pi, \pi)$, và trên $U_2$ nó là $i t$ với $t \in (0, 2 \pi)$. Trên nửa trên của phần giao chúng trùng nhau, và trên nửa dưới chúng sai khác $2 \pi i$. Chương trình kiểm tra cả hai lôgarit và hai hiệu tại các điểm mẫu.
:::

::: check chk:shfs-epis
1. Với tôpô tầm thường, những ánh xạ bó nào là toàn cấu?
2. Ánh xạ $\exp$ của @ex:shfs-exp có là toàn ánh tại một cung mở $U \neq X$ không? Nó có là đơn ánh tại một tập mở khác rỗng nào không?
3. Một ánh xạ bó vừa là đơn cấu vừa là toàn cấu thì là song ánh tại mỗi giai đoạn. Vì sao @ex:shfs-exp không mâu thuẫn với điều này?
:::
