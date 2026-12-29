---
title: "Bài tập"
source: content/F10-topos-theory/03-sheaves-sites/exercises.md
source_hash: "f8970a64"
translator: agent
reviewed_by: ""
---

::: exercise exr:shfs-one-step-glue {level=1}
Trên không gian rời rạc $X = \{p, q\}$, cho $P(\varnothing) = \{0, 1\}$, và cho $P$ có một phần tử tại $\{p\}$, tại $\{q\}$ và tại $X$. Chỉ ra rằng $P$ không tách và rằng $P^+$ là một bó.
:::

::: exercise exr:shfs-chain-two {level=1}
Cho $\mathcal{C}$ là xích $0 < 1$, và cho $P$ là một tiền bó với $P(0) = \{a, b\}$, $P(1) = \{u, v, w\}$ và phép hạn chế $u, v \mapsto a$, $w \mapsto b$. Với mỗi tôpô trong bốn tôpô $J_X$ của @thm:gtop-finite-poset, hãy tìm $\mathbf{a} P$ và các kích thước của nó tại $(0, 1)$.
:::

::: exercise exr:shfs-epi-extreme {level=1}
Tìm các toàn cấu bó đối với tôpô tầm thường và đối với tôpô trong đó mọi sàng đều phủ.
:::

::: exercise exr:shfs-closed-all {level=1}
Giả sử mọi sàng đều phủ. Tìm các sàng đóng và bó $\Omega_J$. So sánh với các bó của @exr:gtop-all-cover.
:::

::: exercise exr:shfs-irreducible {level=2}
Cho $X$ là một không gian và $A$ là một tập có ít nhất hai phần tử. Cho $P(U) = A$ với mỗi tập mở khác rỗng $U$, cho $P(\varnothing)$ có một phần tử, và cho các phép hạn chế giữa các tập khác rỗng là các ánh xạ đồng nhất. Chỉ ra rằng $P$ là tách. Chỉ ra rằng $P$ là một bó khi và chỉ khi hai tập mở khác rỗng bất kỳ của $X$ giao nhau. Điều gì sai nếu $P(\varnothing) = A$?
:::

::: exercise exr:shfs-roots-of-unity {level=2}
Trên site Zariski, cho $\mu_2(R) = \{ x \in R : x^2 = 1 \}$, và cho $U(R)$ là tập các phần tử khả nghịch, như trong @exr:gtop-units. Chỉ ra rằng $\mu_2$ là biểu diễn được, nên là một bó. Dùng vành $\mathbb{F}_3 = \mathbb{Z}/(3)$ để chỉ ra rằng $u \mapsto u^2$ không là một toàn cấu bó $U \to U$.
:::

::: exercise exr:shfs-connected-sum {level=2}
Cho $F$ và $G$ là các bó trên một không gian $X$. Với tập mở $U$, cho $Q(U)$ là tập các bộ ba $(V, s, t)$ với $V$ vừa mở vừa đóng trong $U$, $s \in F(V)$ và $t \in G(U \setminus V)$. Chỉ ra rằng $Q$ là đối tích của $F$ và $G$ trong $\mathsf{Sh}(X)$. Suy ra rằng các lát cắt toàn cục của nó là $F(X) \sqcup G(X)$ nếu $X$ liên thông và khác rỗng.
:::

::: exercise exr:shfs-omega-two-points {level=2}
Với mỗi tôpô trong ba tôpô trên tập $\{p, q\}$, sai khác phép đồng phôi (rời rạc, Sierpiński và thô), hãy tìm số phần tử của $\Omega_J$ tại mỗi tập mở.
:::

::: exercise exr:shfs-square-roots {level=2}
Trên đường tròn $S^1 \subseteq \mathbb{C}$, cho $F(U)$ là tập các ánh xạ liên tục $g \colon U \to \mathbb{C}$ với $g(z)^2 = z$ với mỗi $z \in U$. Chỉ ra rằng $F$ là một bó, rằng $F \to 1$ là một toàn cấu bó, và rằng $F(S^1)$ là rỗng.
:::

::: exercise exr:shfs-finite-space {level=2}
Cho $X$ là một không gian hữu hạn. Với $x \in X$, cho $U_x$ là giao của các tập mở chứa $x$. Chỉ ra rằng các tập $U_x$ tạo thành một cơ sở, và rằng tôpô cảm sinh trên tập sắp thứ tự bộ phận con đầy của $\mathsf{Open}(X)$ mà chúng tạo thành là tôpô tầm thường. Suy ra rằng $\mathsf{Sh}(X)$ tương đương với các tiền bó trên một tập sắp thứ tự bộ phận hữu hạn. Tìm tập sắp thứ tự bộ phận này cho không gian Sierpiński.
:::

::: exercise exr:shfs-nonempty-fininj {level=2}
Cho $\mathcal{C}$ là phạm trù con đầy của $\mathsf{FinInj}^{\mathrm{op}}$ trên các tập hữu hạn khác rỗng, như trong @ex:gtop-fininj.

1. Chỉ ra rằng $\mathcal{C}$ không có vật cuối.
2. Chỉ ra rằng $\mathcal{C}$ thỏa mãn điều kiện hình vuông.
3. Tìm vật cuối của $\mathsf{Sh}(\mathcal{C}, J)$ đối với tôpô nguyên tử $J$, và chỉ ra rằng nó không biểu diễn được.
4. Chỉ ra rằng $\mathsf{Sh}(\mathcal{C}, J)$ tương đương với $\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J)$, và tìm bó tương ứng với bó cuối.
:::

::: exercise exr:shfs-padic {level=2}
Cho nhóm cộng $\mathbb{Z}$ tôpô $p$-adic, trong đó các lớp kề của các nhóm con $p^j \mathbb{Z}$ tạo thành một cơ sở. Tìm các nhóm con mở và các $\mathbb{Z}$-tập liên tục bắc cầu. Mô tả một $\mathbb{Z}$-tập liên tục dưới dạng một tập với một hoán vị. Đếm các mũi tên từ $\mathbb{Z}/p^j$ tới $\mathbb{Z}/p^i$ trong $\mathcal{O}_{\mathbb{Z}}$.
:::

::: exercise exr:shfs-groupoid {level=2}
Cho $J$ là một tôpô trên một grupoit nhỏ $\mathcal{C}$. Chỉ ra rằng $P^+$ là một bó với mỗi tiền bó $P$, tức là một bước luôn là đủ. Mô tả $\mathbf{a} P$.
:::

::: exercise exr:shfs-lean-epi {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng một ánh xạ $\varphi$ giữa các bó nhận giá trị là kiểu là một toàn cấu nếu, với mỗi phần tử $s$ tại mỗi vật, sàng `Presheaf.imageSieve φ.hom s` phủ. Hãy dùng định lý `Sheaf.epi_of_isLocallySurjective'` của tệp `Sites/LocallySurjective`.
:::

::: exercise exr:shfs-image {level=3}
Cho $\varphi \colon F \to G$ là một ánh xạ bó, và cho $\varphi(F) \subseteq G$ là ảnh của nó tại mỗi giai đoạn.

1. Chỉ ra rằng $\varphi$ phân tích thành $F \to \overline{\varphi(F)} \to G$, một toàn cấu theo sau là một đơn cấu, và rằng $\overline{\varphi(F)}$ là bó con nhỏ nhất của $G$ mà $\varphi$ phân tích qua.
2. Cho $u_1, u_2 \colon G \to Q$ là hai ánh xạ vào đối tích thớ $Q$ của $\varphi$ với chính nó trong $\mathsf{Sh}(\mathcal{C}, J)$. Chỉ ra rằng bộ cân bằng của chúng là $\overline{\varphi(F)}$.
:::

::: exercise exr:shfs-products {level=3}
Cho $\mathcal{C}$ là tập sắp thứ tự bộ phận $\mathbb{N}$ với thứ tự đảo ngược, tức là có một mũi tên $n \to m$ nếu $n \ge m$.

1. Chỉ ra rằng $\mathcal{C}$ thỏa mãn điều kiện hình vuông. Với tôpô nguyên tử của nó, chỉ ra rằng $\mathbf{a} P(m) \cong \operatorname{colim}_{k} P(k)$ với mỗi $m$, và rằng $F \mapsto F(0)$ là một tương đương $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Set}$.
2. Với $i \in \mathbb{N}$, cho $P_i(n) = \{0, 1\}$ nếu $n < i$, và cho $P_i(n)$ có một phần tử nếu $n \ge i$. Chỉ ra rằng $\prod_i \mathbf{a} P_i$ có một phần tử tại mỗi giai đoạn, còn $\mathbf{a} \bigl( \prod_i P_i \bigr)$ thì không.
:::

::: exercise exr:shfs-not-full {level=3}
Cho $\mathcal{C}$ là nhóm $\mathbb{Z}/2$ xem như một phạm trù có một vật, với tôpô tầm thường. Cho $\mathcal{D}$ có cùng vật ấy và chỉ có mũi tên đồng nhất của nó. Định nghĩa $\mathcal{D}_c$ và $J_{\mathcal{D}}$ bằng các công thức của @def:shfs-dense-subsite. Chỉ ra rằng $\mathcal{D}_c$ phủ, rằng $J_{\mathcal{D}}$ là một tôpô, và rằng phép hạn chế $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Sh}(\mathcal{D}, J_{\mathcal{D}})$ không là một tương đương. Sự kiện nào trong hai sự kiện trước @thm:shfs-comparison không đúng?
:::

::: exercise exr:shfs-one-step {level=4}
Bài tập này dựng $\mathbf{a} P$ trong một bước. Cho $P$ là một tiền bó trên một site $(\mathcal{C}, J)$. Ta nói rằng $x, x' \in P(d)$ là *bằng nhau địa phương* nếu chúng trùng nhau trên một sàng phủ của $d$. Một *họ địa phương* trên $c$ là một cặp $(S, x)$ gồm một sàng phủ $S$ và các phần tử $x_f \in P(\operatorname{dom} f)$ với $f \in S$, sao cho $x_f \cdot g$ và $x_{fg}$ bằng nhau địa phương với mọi $f \in S$ và mọi $g$. Đặt $(S, x) \approx (R, y)$ nếu $x_f$ và $y_f$ bằng nhau địa phương với mỗi $f$ trong một sàng phủ $T \subseteq S \cap R$ nào đó. Cho $L(c)$ là tập các lớp.

1. Chỉ ra rằng $\approx$ là một quan hệ tương đương, và rằng $[S, x] \cdot h = [h^* S, (x_{hg})_g]$ làm cho $L$ là một tiền bó.
2. Chỉ ra rằng $\lambda [S, x] = [S, (\eta(x_f))_f]$ là một ánh xạ $L \to P^{++}$ được định nghĩa tốt.
3. Chỉ ra rằng $\lambda$ là một song ánh tại mỗi giai đoạn. Để chứng minh tính toàn ánh, hãy viết một phần tử của $P^{++}(c)$ dưới dạng $[S, z]$ với $z_f = [R_f, w^f]$, và với mỗi $h$ trong $T = \{ fg : f \in S, g \in R_f \}$, hãy chọn một cách phân tích $h = fg$ như thế.

Các sàng mà trên đó hai phần tử bằng nhau địa phương đóng vai trò một tầng phủ thứ hai. Các siêu phủ (hypercovering) (Tag 01FX của Stacks project [@stacksproject2026]) mở rộng ý tưởng này tới mọi bậc.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao phép bó hóa cần hai bước. Hãy dùng tiền bó của @ex:shfs-two-points, và nói rõ mỗi bước sửa lỗi nào.
2. Một toàn cấu bó không nhất thiết là toàn ánh tại mỗi giai đoạn. Từ “toàn ánh” dùng cho các bó là sai, hay các giai đoạn làm ta hiểu lầm? Hãy thảo luận với ánh xạ mũ của @ex:shfs-exp và các căn bậc hai của @exr:shfs-square-roots.
3. Dự án: Hãy mở rộng gói `examples/F10/sheafify` để tính vật lũy thừa $F^P$ của hai bó hữu hạn theo công thức của @prop:shfs-exponential. Hãy kiểm tra trên bốn tôpô của site các đồ thị rằng nó là một bó và rằng nó có tính chất phổ dụng.
