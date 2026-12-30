---
title: "Bài tập"
source: content/F10-topos-theory/07-geometric-morphisms/exercises.md
source_hash: "af61eddd"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmor-constant-inverse {level=1}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học giữa các topos Grothendieck, và cho $S$ là một tập. Chỉ ra rằng $f^\ast(\coprod_S 1) \cong \coprod_S 1$. Từ đó suy ra rằng, với một ánh xạ liên tục $h$, ảnh ngược $h^{-1}$ gửi một bó hằng đến một bó hằng.
:::

::: exercise exr:gmor-points-slice-set {level=1}
Cho $I$ là một tập. Hãy dùng @prop:gmor-slice-maps và @prop:gmor-to-sets để chỉ ra rằng các điểm của $\mathsf{Set}/I$ tương ứng với các phần tử của $I$, và rằng giữa hai điểm khác nhau không có phép biến đổi nào.
:::

::: exercise exr:gmor-finite-discrete {level=1}
Cho $m$ và $n$ là các tập hữu hạn với tôpô rời rạc. Hãy dùng @prop:gmor-frames để chỉ ra rằng, sai khác đẳng cấu, các cấu xạ hình học $\mathsf{Sh}(m) \to \mathsf{Sh}(n)$ tương ứng với các hàm $m \to n$.
:::

::: exercise exr:gmor-indiscrete {level=1}
Cho $X = \{p, q\}$ với các tập mở chỉ gồm $\varnothing$ và $X$. Chỉ ra rằng $\mathsf{Sh}(X) \simeq \mathsf{Set}$, rằng, sai khác đẳng cấu, $\mathsf{Sh}(X)$ chỉ có một điểm, và rằng $X$ không sober.
:::

::: exercise exr:gmor-composite {level=2}
Cho $g \colon \mathcal{G} \to \mathcal{F}$ và $f \colon \mathcal{F} \to \mathcal{E}$ là các cấu xạ hình học. Chỉ ra rằng $g^\ast f^\ast$ và $f_\ast g_\ast$ tạo thành một cấu xạ hình học $f g$. Với một ánh xạ liên tục $h \colon X \to Y$ và $x \in X$, chỉ ra rằng, sai khác đẳng cấu, hợp thành của $h$ với điểm thớ tại $x$ là điểm thớ tại $h(x)$.
:::

::: exercise exr:gmor-presheaf-test {level=2}
Cho $\mathcal{C}$ là một phạm trù nhỏ, với tôpô trong đó chỉ các sàng cực đại là phủ. Hãy kiểm tra trực tiếp phần 2 của @prop:gmor-enough-points cho lớp các điểm $\operatorname{ev}_d$, không dùng phần 1.
:::

::: exercise exr:gmor-finite-poset {level=2}
Cho $P$ là một tập sắp thứ tự bộ phận hữu hạn. Chỉ ra rằng mỗi bộ lọc của $P$ có một phần tử nhỏ nhất. Từ đó suy ra rằng $\mathsf{Pt}(\mathsf{PSh}(P)) \simeq P^{\mathrm{op}}$.
:::

::: exercise exr:gmor-monoid-points {level=2}
Cho $M = (\mathbb{N}, +)$; khi đó $\mathsf{PSh}(M)$ là topos các tập có một ánh xạ vào chính nó. Một hàm tử $A \colon M \to \mathsf{Set}$ là một tập $T$ với ánh xạ $\sigma = A(1) \colon T \to T$.

1. Chỉ ra rằng $A$ là phẳng khi và chỉ khi $T \neq \varnothing$, hai phần tử bất kỳ có dạng $\sigma^m z$ và $\sigma^n z$, và từ $\sigma^m t = \sigma^n t$ suy ra $m = n$.
2. Chỉ ra rằng một ánh xạ $\sigma$ như vậy là đơn ánh, và rằng $(T, \sigma)$ đẳng cấu với $\mathbb{N}$ hoặc với $\mathbb{Z}$, với $\sigma(k) = k + 1$.
3. Tìm mọi phép biến đổi giữa hai điểm này.
:::

::: exercise exr:gmor-discrete-flat {level=2}
Cho $\mathcal{C}$ là một phạm trù rời rạc trên một tập $I$. Hãy dùng các điều kiện lọc để tìm các hàm tử phẳng $\mathcal{C} \to \mathsf{Set}$, và so sánh với @exr:gmor-points-slice-set.
:::

::: exercise exr:gmor-lean-stalk {level=2 lean=true}
Thớ của bó dưới cuối $\mathsf{y}(U)$ tại $x$ khác rỗng khi và chỉ khi $x$ nằm trong một tập mở $V \subseteq U$ nào đó. Trong Lean với Mathlib, hãy chứng minh `(∃ V : Opens X, x ∈ V ∧ V ≤ U) ↔ x ∈ U` với `U : Opens X`.
:::

::: exercise exr:gmor-finite-sober {level=2}
Chỉ ra rằng một không gian hữu hạn là sober khi và chỉ khi các điểm khác nhau có các bao đóng khác nhau. Cho một ví dụ về một không gian hữu hạn không sober.
:::

::: exercise exr:gmor-cofinite-sober {level=2}
Cho $Z$ là một tập vô hạn với tôpô đối hữu hạn, và cho $Z^+ = Z \cup \{ \omega \}$ với các tập mở là $\varnothing$ và các tập $U \cup \{ \omega \}$, trong đó $U \subseteq Z$ là tập mở khác rỗng. Chỉ ra rằng $Z^+$ là một không gian sober và rằng $\mathsf{Sh}(Z^+) \simeq \mathsf{Sh}(Z)$.
:::

::: exercise exr:gmor-nno {level=2}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học giữa các topos Grothendieck. Chỉ ra rằng $f^\ast$ gửi một vật số tự nhiên đến một vật số tự nhiên. Hãy dùng @prop:etop-nno-grothendieck.
:::

::: exercise exr:gmor-torsor-section {level=2}
Cho $T$ là một $G$-torsor trái trong một topos Grothendieck, và cho $t \colon 1 \to T$. Chỉ ra rằng ánh xạ $\Delta G \to T$ có thành phần $g \cdot t$ trên hạng tử $g$ là một đẳng cấu torsor. Hãy kéo lùi $m$ theo $(t, 1) \colon T \to T \times T$.
:::

::: exercise exr:gmor-retracts {level=3}
Cho $\mathcal{C}$ có hữu hạn mũi tên, và cho $A \colon \mathcal{C} \to \mathsf{Set}$ là phẳng.

1. Chỉ ra rằng $|A(d)|$ không vượt quá số mũi tên của $\mathcal{C}$, nên $\operatorname{el}(A)$ là hữu hạn.
2. Chỉ ra rằng $A$ là một co rút của một hàm tử biểu diễn được $\mathcal{C}(c, -)$.

Phép thử `TestRetracts` trong `examples/F10/points` kiểm tra phần 2 trên các phạm trù nhỏ, trong đó có vị nhóm $\{1, e\}$ với $e e = e$.
:::

::: exercise exr:gmor-binary-words {level=3}
Cho $P$ là các từ nhị phân với tôpô trù mật của @ex:gtop-binary-words và @def:gtop-dense. Chỉ ra rằng các hàm tử phẳng $P \to \mathsf{Set}$ là các tập các tiền tố của một từ hữu hạn hoặc vô hạn, rằng không hàm tử nào trong số đó là liên tục, và rằng $\mathsf{Sh}(P)$ không tầm thường. Vậy $\mathsf{Sh}(P)$ không có điểm nào.
:::

::: exercise exr:gmor-circle-conjugacy {level=3}
Cho $G$ là một nhóm.

1. Chỉ ra rằng một $G$-torsor trên một khoảng mở có một phần tử toàn cục.
2. Phủ $S^1$ bằng hai cung mở $U_1$ và $U_2$ có giao gồm hai thành phần $W_+$ và $W_-$. Chỉ ra rằng các lớp đẳng cấu của các $G$-torsor trên $S^1$ tương ứng với các lớp liên hợp của $G$.
3. Có bao nhiêu torsor cho nhóm tầm thường, cho $\mathbb{Z}/2$ và cho nhóm đối xứng $S_3$?
:::

::: exercise exr:gmor-zariski-points {level=4 source=maclanemoerdijk1992}
Lấy site Zariski trên $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ của @prop:gtop-zariski-basis. Bài tập này chứng minh rằng topos của nó có đủ điểm, không dùng @thm:gmor-deligne.

1. Với một vành địa phương $L$, chỉ ra rằng $R \mapsto \mathsf{CRing}(R, L)$ là một hàm tử phẳng liên tục, nên là một điểm. Hãy dùng phủ rỗng của vành không.
2. Với một sàng $S$ trên $R$, cho $F$ là tập các $f$ có $R \to R[1/f]$ nằm trong $S$. Chỉ ra rằng $S$ phủ khi và chỉ khi $F$ sinh ra iđêan đơn vị.
3. Nếu $S$ không phủ, lấy một iđêan nguyên tố $\mathfrak{p}$ chứa $F$. Chỉ ra rằng $R \to R_{\mathfrak{p}}$ không phân tích qua một mũi tên nào của $S$. Hãy dùng sự kiện rằng một vành có trình bày hữu hạn là compact: các ánh xạ của nó vào một đối giới hạn lọc phân tích qua một giai đoạn, và hai ánh xạ vào một giai đoạn mà trùng nhau trong đối giới hạn thì trùng nhau tại một giai đoạn về sau.
4. Kết luận bằng @prop:gmor-enough-points.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao một điểm của một topos đi từ $\mathsf{Set}$ vào topos đó, mà không đi theo chiều ngược lại.
2. Một không gian sober được khôi phục từ các bó của nó. Một không gian không sober mất gì, và nó được gì, từ topos của nó?
3. Topos các $G$-tập có đúng một điểm, với $G$ là nhóm các phép đối xứng. Điều này nói gì về sự khác nhau giữa một topos và một không gian?
4. Định lý Deligne cần các phủ hữu hạn. Chứng minh dùng chúng ở đâu, và $\mathrm{RO}(\mathbb{R})$ phá vỡ chứng minh ở đâu?
5. Dự án: Hãy mở rộng gói `examples/F10/points` để tìm mọi điểm của các tiền bó trên một phạm trù hữu hạn và các phép biến đổi giữa chúng.
