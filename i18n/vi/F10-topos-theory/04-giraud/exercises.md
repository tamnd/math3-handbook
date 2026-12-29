---
title: "Bài tập"
source: content/F10-topos-theory/04-giraud/exercises.md
source_hash: "2160894d"
translator: agent
reviewed_by: ""
---

::: exercise exr:gira-kernel-four {level=1}
Cho $q \colon \{1, 2, 3, 4\} \to \{a, b\}$ gửi $1, 2, 3$ đến $a$ và $4$ đến $b$. Liệt kê cặp hạt nhân của $q$ dưới dạng một tập các cặp, và kiểm tra rằng $q$ là bộ đối cân bằng của nó.
:::

::: exercise exr:gira-pointed {level=1}
Trong phạm trù các tập có điểm gốc, tổng của $X$ và $Y$ là tổng nêm $X \vee Y$, tức là hợp rời trong đó hai điểm gốc được đồng nhất. Chỉ ra rằng hai phép nhúng là các đơn cấu và rằng tích thớ của chúng là vật đầu. Sau đó chỉ ra rằng các tổng không ổn định: hãy kéo lùi tổng $1 \vee 1$ theo một ánh xạ $X \to 1$.
:::

::: exercise exr:gira-preorder {level=1}
Cho $\mathcal{E}$ là một tiền thứ tự thỏa mãn (G2) và có một vật cuối $1$. Chỉ ra rằng hai phép nhúng $1 \to 1 \sqcup 1$ bằng nhau, rằng $1$ là vật đầu, và rằng mỗi vật là vật đầu. Từ đó suy ra rằng $\mathcal{E}$ tương đương với phạm trù có một vật và một mũi tên.
:::

::: exercise exr:gira-zero-object {level=2}
Cho $\mathcal{E}$ có một vật không $0$ và các tổng nhỏ ổn định. Chỉ ra rằng mỗi vật $A$ là một tổng của hai bản sao của chính nó, với cả hai phép nhúng đều bằng $1_A$. Dùng các ánh xạ $A \to 0 \to A$ để suy ra rằng $A \cong 0$.
:::

::: exercise exr:gira-cring {level=2}
Trong $\mathsf{CRing}$, tổng của $A$ và $B$ là $A \otimes_{\mathbb{Z}} B$ (@exr:lim-cring-coproduct). Chỉ ra rằng tổng của $\mathbb{Q}$ và $\mathbb{Q}$ là $\mathbb{Q}$ với cả hai phép nhúng là ánh xạ đồng nhất, và rằng tổng của $\mathbb{Z}/2$ và $\mathbb{Z}/3$ là vành không. Trong mỗi trường hợp, phần nào của @def:gira-disjoint không thỏa mãn?
:::

::: exercise exr:gira-set-op {level=2}
Chỉ ra rằng $\mathsf{Set}^{\mathrm{op}}$ không phải là một topos Grothendieck. Tìm vật đầu của nó, và chỉ ra rằng vật đầu ấy không ngặt.
:::

::: exercise exr:gira-groups {level=2}
Chỉ ra rằng mỗi quan hệ tương đương nội tại $R \subseteq G \times G$ trong phạm trù các nhóm là cặp hạt nhân của ánh xạ thương $G \to G/N$, với $N = \{ g : (g, 1) \in R \}$. Điều kiện nào của Giraud không thỏa mãn cho các nhóm?
:::

::: exercise exr:gira-graph-generators {level=2}
Quyết định xem tập nào trong các tập sau sinh.

1. Trong topos các đồ thị: $\{\mathsf{y}(V)\}$, $\{\mathsf{y}(E)\}$, $\{\mathsf{y}(V), \mathsf{y}(E)\}$ và $\{\mathsf{y}(V) \sqcup \mathsf{y}(E)\}$. Chỉ ra rằng không có tập một phần tử nào sinh.
2. Trong topos các đồ thị phản xạ, tức là các tiền bó trên phạm trù có các vật $V$, $E$, các mũi tên $s, t \colon V \to E$ và $r \colon E \to V$ với $r s = r t = 1_V$: tập $\{\mathsf{y}(E)\}$.
3. Với một nhóm $G$: tập $\{G\}$ trong topos các $G$-tập.
:::

::: exercise exr:gira-countable {level=2}
Cho $\mathcal{E}$ là phạm trù các tập đếm được, hữu hạn hoặc vô hạn đếm được. Chỉ ra rằng $\mathcal{E}$ thỏa mãn (G1), (G3), (G4) và (G5), và rằng (G2) không thỏa mãn.
:::

::: exercise exr:gira-product {level=2}
Cho $(\mathcal{C}, J)$ và $(\mathcal{D}, K)$ là các site nhỏ. Hãy làm hợp rời $\mathcal{C} \sqcup \mathcal{D}$ thành một site, và chỉ ra rằng các bó trên nó tạo thành tích $\mathsf{Sh}(\mathcal{C}, J) \times \mathsf{Sh}(\mathcal{D}, K)$. Từ đó suy ra rằng tích của hai topos Grothendieck là một topos Grothendieck.
:::

::: exercise exr:gira-arrows {level=2}
Cho $\mathcal{E}$ là phạm trù các ánh xạ $A \to B$ giữa các tập, với các hình vuông giao hoán làm các ánh xạ. Chỉ ra rằng các vật $\varnothing \to 1$ và $1 \to 1$ sinh $\mathcal{E}$. Tìm site $\mathcal{C}_{\mathcal{G}}$ và tôpô $J_{\mathcal{G}}$ của nó, và so sánh với phần 2 của @ex:gira-localic.
:::

::: exercise exr:gira-graph-subterminal {level=2}
Tìm các đồ thị dưới cuối, và chỉ ra rằng chúng tạo thành một xích có ba phần tử. Tìm hai ánh xạ khác nhau giữa các đồ thị mà không ánh xạ nào từ một đồ thị dưới cuối tách được. Từ đó suy ra rằng topos các đồ thị không phải là topos locale.
:::

::: exercise exr:gira-slice-epi {level=2}
Cho $\mathcal{E}$ có các tích hữu hạn, và cho $X$ là một vật. Chỉ ra rằng một ánh xạ $h$ của $\mathcal{E}/X$ là một toàn cấu của $\mathcal{E}/X$ khi và chỉ khi nó là một toàn cấu của $\mathcal{E}$. Với một chiều, hãy so sánh hai ánh xạ $u, v \colon B \to Y$ qua các ánh xạ $(u, p)$ và $(v, p)$ từ $B$ đến $Y \times X$, trong đó $p \colon B \to X$ là ánh xạ cấu trúc.
:::

::: exercise exr:gira-colimit-generators {level=3}
Cho $\mathcal{E}$ là một topos Grothendieck với một tập sinh $\mathcal{G}$, và cho $X$ là một vật. Lấy phạm trù các cặp $(c, x)$ với $c \in \mathcal{G}$ và $x \colon c \to X$. Một mũi tên $(d, y) \to (c, x)$ là một mũi tên $k \colon d \to c$ sao cho $x k = y$. Cho $D$ là biểu đồ trên phạm trù này gửi $(c, x)$ đến $c$. Chỉ ra rằng các ánh xạ $x$ tạo thành một đối nón đối giới hạn của $D$ có đỉnh $X$. Hãy dùng @lem:gira-restricted-yoneda.
:::

::: exercise exr:gira-chaus-pretopos {level=3}
Chỉ ra rằng $\mathsf{CHaus}$ là một tiền topos (@def:gira-pretopos). Hãy dùng sự kiện rằng một toàn cấu giữa các không gian Hausdorff compact là toàn ánh. Hãy dùng cả sự kiện rằng thương của một không gian Hausdorff compact theo một quan hệ tương đương đóng là Hausdorff compact.
:::

::: exercise exr:gira-limits-direct {level=3}
Cho $\mathcal{E}$ thỏa mãn (G1) đến (G5), và cho $f, g \colon X \to Y$. Hãy dựng một bộ đối cân bằng của $f$ và $g$ mà không dùng @thm:gira-giraud, theo bốn bước.

1. Cho $R_0$ là ảnh (@lem:gira-image) của ánh xạ $X \sqcup X \sqcup Y \to Y \times Y$ bằng $(f, g)$, $(g, f)$ và đường chéo trên ba hạng tử.
2. Cho $R_{n+1}$ là ảnh của $R_n \times_Y R_n \to Y \times Y$, hợp thành của $R_n$ với chính nó.
3. Cho $R$ là ảnh của $\coprod_n R_n \to Y \times Y$. Chỉ ra rằng $R$ là một quan hệ tương đương nội tại. Hãy dùng (G4) để so sánh $R \times_Y R$ với các mảnh $R_n \times_Y R_m$.
4. Chỉ ra rằng thương của $R$ do (G3) cho là một bộ đối cân bằng của $f$ và $g$.
:::

::: exercise exr:gira-adjoint-sheaf {level=4 source=artingrothendieckverdier1972}
Bài tập này chứng minh @cor:gira-adjoint mà không dùng định lý hàm tử liên hợp đặc biệt, theo con đường của SGA 4, Exposé IV, 1.4 và 1.5. Cho $\mathcal{E}$ là một topos Grothendieck với một tập sinh $\mathcal{G}$, cho $\mathcal{D}$ là nhỏ địa phương, và cho $F \colon \mathcal{E} \to \mathcal{D}$ bảo toàn các đối giới hạn nhỏ.

1. Cho $S$ là một sàng trên $c$ trong $\mathcal{C}_{\mathcal{G}}$ là toàn cấu đồng thời. Chỉ ra rằng $c$ là đối giới hạn của các nguồn của các mũi tên của $S$, lấy trên $S$ xem như một phạm trù. Hãy phủ các tích thớ $\operatorname{dom} f \times_c \operatorname{dom} g$ bằng các vật sinh.
2. Với một vật $D$ của $\mathcal{D}$, chỉ ra rằng $c \mapsto \mathcal{D}(F c, D)$ là một bó trên $(\mathcal{C}_{\mathcal{G}}, J_{\mathcal{G}})$.
3. Dùng @thm:gira-giraud để tìm một vật $G D$ sao cho $\mathcal{E}(c, G D) \cong \mathcal{D}(F c, D)$, tự nhiên theo $c \in \mathcal{G}$. Dùng @exr:gira-colimit-generators để mở rộng điều này thành $\mathcal{E}(X, G D) \cong \mathcal{D}(F X, D)$ với mỗi vật $X$. Chỉ ra rằng song ánh này tự nhiên theo $X$, và kết luận bằng đối ngẫu của @thm:adj-universal-arrows.
:::

::: exercise exr:gira-lean-disjoint {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng mỗi đối tích của một họ các kiểu là rời, dưới dạng một thể hiện của `CategoryTheory.Limits.CoproductDisjoint`. Hãy dùng `Cofan.inj_injective_of_isColimit` và `Cofan.eq_of_inj_apply_eq_of_isColimit` của tệp `Limits/Types/Coproducts`.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao các nhóm abel không phải là một topos. Hãy bắt đầu với đường chéo của $\mathbb{Z} \oplus \mathbb{Z}$, và nói rõ nó không đạt phép thử nào trong hai phép thử của Mục 4.1.
2. Các điều kiện của Giraud đòi hỏi các tổng và các thương, nhưng không đòi hỏi các bộ đối cân bằng của các cặp bất kỳ. Vì sao đây là một lựa chọn hợp lý? Hãy thảo luận với @exr:gira-limits-direct.
3. Một topos có một tập sinh gồm các vật dưới cuối thực chất là một locale (Mục 4.8). Một topos chỉ có một vật sinh, như topos các $G$-tập, có gì mà một không gian không có?
4. Dự án: Hãy mở rộng gói `examples/F10/quotients` để tính tổng của hai đồ thị hữu hạn và kéo lùi của một tổng theo một ánh xạ. Hãy kiểm tra trên các ví dụ nhỏ rằng các tổng của các đồ thị là rời và ổn định, như @prop:gira-sums nói.
