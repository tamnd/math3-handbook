---
title: "Các topos con mở và đóng"
source: content/F10-topos-theory/08-lawvere-tierney/09-lawt-subtoposes.md
source_hash: "51b92ccb"
translator: agent
reviewed_by: ""
---

Một không gian $X$ có hai loại không gian con mà mỗi tập mở $U$ cho: chính $U$ và phần bù đóng $X \setminus U$ của nó. Một topos có cùng hai loại topos con như vậy với mỗi vật con $u$ của $1$. Chúng đến từ hai toán tử của @ex:lawt-u-or. Mục này chỉ ra rằng chúng giao nhau tại topos con tầm thường và có hợp là toàn bộ topos, và nó liệt kê mọi topos con của một topos tiền bó hữu hạn.

::: definition def:lawt-open-closed (Các topos con mở và đóng) {lean="none: chương này không có liên kết với Lean"}
Cho $u$ là một vật con của $1$ trong một topos $\mathcal{E}$. **Topos con mở** của $u$ là $\mathsf{Sh}_{u \Rightarrow -}(\mathcal{E})$, và **topos con đóng** của $u$ là $\mathsf{Sh}_{u \vee -}(\mathcal{E})$.
:::

Với một không gian $X$ và một tập mở $U$, phần 1 của @prop:lawt-open-closed cho topos lát cắt của $\mathsf{Sh}(X)$ trên $\mathsf{y}(U)$ làm topos con mở. @exr:lawt-point xét topos con đóng của phần bù của một điểm đóng.

## Các giao và các hợp của các toán tử

::: lemma lem:lawt-meet (Giao của hai toán tử) {lean="none: chương này không có liên kết với Lean"}
Với các toán tử $j$ và $k$, ánh xạ $j \wedge k = \wedge (j, k) \colon \Omega \to \Omega$ là một toán tử, với bao đóng $\overline{A}^j \wedge \overline{A}^k$. Nó là toán tử lớn nhất nằm dưới $j$ và $k$, và $\mathsf{Sh}_{j \wedge k}(\mathcal{E})$ là topos con nhỏ nhất chứa $\mathsf{Sh}_j(\mathcal{E})$ và $\mathsf{Sh}_k(\mathcal{E})$.
:::

::: proof
Cho $c(A) = \overline{A}^j \wedge \overline{A}^k$. Khi đó $A \le c(A)$, và $c$ bảo toàn các giao và giao hoán với $f^{-1}$, vì mỗi bao đóng và $\wedge$ đều như vậy. Vì các bao đóng bảo toàn các giao và là lũy đẳng,
$$ \overline{c(A)}^j \wedge \overline{c(A)}^k = \overline{A}^j \wedge \overline{\overline{A}^k}^j \wedge \overline{\overline{A}^j}^k \wedge \overline{A}^k = c(A) , $$
vì $\overline{A}^k \le \overline{\overline{A}^k}^j$ và $\overline{A}^j \le \overline{\overline{A}^j}^k$. Vậy $c$ là một toán tử bao đóng phổ dụng. Theo @prop:etop-internal-heyting, $\chi_{c(A)} = \wedge (j \chi_A, k \chi_A)$, nên toán tử của nó là $j \wedge k$ (@thm:lawt-closure). Thứ tự của các toán tử so sánh các bao đóng, nên $j \wedge k$ là cận dưới lớn nhất. Khẳng định cuối cùng suy ra từ @lem:lawt-order.
:::

::: proposition prop:lawt-open-closed (Các phần mở và đóng) {lean="none: chương này không có liên kết với Lean"}
Cho $u$ là một vật con của $1$ trong $\mathcal{E}$.

1. Cấu xạ hình học $(u^\ast, \Pi_u) \colon \mathcal{E}/u \to \mathcal{E}$ là một phép nhúng với toán tử $u \Rightarrow {-}$. Vậy $\mathcal{E}/u$ tương đương với topos con mở của $u$.
2. Một vật là bó đối với $u \Rightarrow {-}$ và đối với $u \vee {-}$ thì là vật cuối.
3. $(u \Rightarrow {-}) \wedge (u \vee {-}) = 1_\Omega$, nên hai topos con có hợp là $\mathcal{E}$.
:::

::: proof
Viết $u_T = T \times u$, như trong @ex:lawt-u-or. Vì $u \rightarrowtail 1$ là một đơn cấu, một ánh xạ $T \to u$ là duy nhất nếu nó tồn tại, và khi đó phép chiếu $u_T \to T$ là một đẳng cấu. Vậy $\mathcal{E}/u$ là phạm trù con đầy của các vật có một ánh xạ đến $u$.

1. Cho $Y$ là một vật trên $u$. Các ánh xạ $T \to u^\ast \Pi_u Y$ trên $u$ tương ứng với các ánh xạ $T \to \Pi_u Y$ với $T$ trên $u$, do đó tương ứng với các ánh xạ $u_T \cong T \to Y$ trên $u$. Theo bổ đề Yoneda, đối đơn vị $u^\ast \Pi_u Y \to Y$ là một đẳng cấu, và $\Pi_u$ là đầy đủ và trung thành (@thm:adj-reflective). Với toán tử, cho $A \le X$. Tương tự, các ánh xạ $T \to \Pi_u u^\ast X$ tương ứng với các ánh xạ $u_T \to X$, nên $\Pi_u u^\ast X \cong X^u$, và $\eta_X \colon X \to X^u$ là chuyển vị của phép chiếu $u_X \to X$. Một vật con $B \le X$ nằm trong $\overline{A} = \eta_X^{-1}(\Pi_u u^\ast A)$ khi và chỉ khi phép chiếu $u_B \to X$ phân tích qua $A$, tức là khi $B \wedge u_X \le A$. Vậy $\overline{A} = (u_X \Rightarrow A)$, và toán tử là $u \Rightarrow {-}$ theo @prop:etop-internal-heyting. Khẳng định thứ hai suy ra từ @thm:lawt-embedding.
2. Cho $F$ là một bó đối với cả hai toán tử, và cho $T$ là một vật. Bao đóng của $u_T$ trong $T$ đối với $u \Rightarrow {-}$ là $u_T \Rightarrow u_T = T$, nên $u_T$ là trù mật. Bao đóng của $0$ trong $u_T$ đối với $u \vee {-}$ là $u_{u_T} \vee 0 = u_T$, nên $0$ trù mật trong $u_T$. Theo điều kiện bó, các ánh xạ $T \to F$ tương ứng với các ánh xạ $u_T \to F$, và các ánh xạ này tương ứng với các ánh xạ $0 \to F$. Có đúng một ánh xạ như vậy, nên $F$ là vật cuối.
3. Trong một đại số Heyting, $p \le (u \Rightarrow p) \wedge (u \vee p)$. Theo tính phân phối,
$$ (u \Rightarrow p) \wedge (u \vee p) = \bigl( (u \Rightarrow p) \wedge u \bigr) \vee \bigl( (u \Rightarrow p) \wedge p \bigr) \le p \vee p = p . $$
Vậy bao đóng của @lem:lawt-meet là ánh xạ đồng nhất, và toán tử giao là $1_\Omega$.
:::

Phần 2 nói rằng hai topos con giao nhau tại topos con tầm thường: một topos con nằm trong cả hai chỉ có các vật cuối. Với $u = 1$, topos con mở là $\mathcal{E}$ và topos con đóng là tầm thường. Với $u = 0$ thì ngược lại. Trong topos tầm thường, cả hai đều là toàn bộ topos. @exr:lawt-glue cho thấy cách mỗi vật được dán từ hai phần của nó. @fig:lawt-open-closed tính cả hai toán tử trên một xích.

::: figure fig:lawt-open-closed {fig=f10-lawt-open-closed width=0.9}
Các toán tử $u \Rightarrow {-}$ và $u \vee {-}$ với xích $0 < 1 < 2$ và $u = \{0\}$, như các ánh xạ trên bốn sàng trên $2$. Topos con mở là $\mathsf{PSh}(\{0\})$ và topos con đóng là $\mathsf{PSh}(\{1, 2\})$. Chương trình tính cả hai toán tử, kiểm tra bảng của @ex:lawt-chain, và kiểm tra rằng giao của chúng là toán tử đồng nhất.
:::

## Các tập sắp thứ tự bộ phận hữu hạn

::: corollary cor:lawt-finite-poset (Các topos con của một topos tiền bó hữu hạn) {lean="none: chương này không có liên kết với Lean"}
Cho $P$ là một tập sắp thứ tự bộ phận hữu hạn. Các topos con của $\mathsf{PSh}(P)$ tương ứng với các tập con $X$ của $P$, qua $X \mapsto \mathsf{Sh}(P, J_X) \simeq \mathsf{PSh}(X)$, và $X \subseteq Y$ khi và chỉ khi topos con thứ nhất nằm trong topos con thứ hai. Với một tập dưới $U$, topos con mở là topos con của $X = U$, và topos con đóng là topos con của $X = P \setminus U$.
:::

::: proof
Theo @cor:lawt-subtoposes-presheaves, các topos con tương ứng với các tôpô trên $P$. Theo @thm:gtop-finite-poset, đó là các $J_X$, và $X \subseteq Y$ khi và chỉ khi $J_Y \le J_X$. Theo @lem:lawt-order và @prop:lawt-sheaves-presheaves, điều này nói rằng topos con của $J_X$ nằm trong topos con của $J_Y$. Phép tương đương với $\mathsf{PSh}(X)$ là @ex:shfs-poset-dense.

Các tiền bó dưới cuối là các tập dưới $U$. Cho $S$ là một sàng trên $p$, tức là một tập dưới của ${\downarrow} p$, và cho $u_p = U \cap {\downarrow} p$. Theo @thm:lawt-grothendieck, $S$ phủ $p$ đối với một toán tử khi bao đóng của nó trong $\mathsf{y}(p)$ là cực đại. Với $u \Rightarrow {-}$, bao đóng này là $u_p \Rightarrow S$, và nó cực đại khi và chỉ khi $U \cap {\downarrow} p \subseteq S$. Vậy tôpô là $J_U$. Với $u \vee {-}$, bao đóng là $u_p \cup S$, và nó cực đại khi và chỉ khi $(P \setminus U) \cap {\downarrow} p \subseteq S$. Vậy tôpô là $J_{P \setminus U}$.
:::

Tính hữu hạn là cần thiết. Trên $P = \mathbb{N}$ với thứ tự đảo ngược, ${\downarrow} p = \{ n \ge p \}$, và mỗi sàng khác rỗng trên $p$ là trù mật dưới $p$. Nếu tôpô trù mật là $J_X$, thì $X \cap {\downarrow} p$ sẽ nằm trong mỗi tập $\{ n \ge k \}$, nên $X = \varnothing$. Nhưng sàng rỗng phủ đối với $J_\varnothing$ và không phủ đối với tôpô trù mật.

@fig:lawt-lattice vẽ tám topos con cho xích có ba phần tử.

::: figure fig:lawt-lattice {fig=f10-lawt-lattice width=0.85}
Tám topos con của các tiền bó trên xích $0 < 1 < 2$, như các tập con $X$ được sắp thứ tự theo quan hệ bao hàm. Các topos con mở có dạng $X = U$ với một tập dưới $U$, và các topos con đóng có dạng $X = P \setminus U$. Các tập con $\{1\}$ và $\{0, 2\}$ không mở, cũng không đóng. Chương trình tìm tám toán tử bằng phép tìm kiếm, ghép mỗi toán tử với một $J_X$, và kiểm tra những topos con nào mở và những topos con nào đóng.
:::

::: example ex:lawt-chain (Xích và tập sắp thứ tự bộ phận V)
Trên xích $0 < 1 < 2$, các tập dưới là $\varnothing$, $\{0\}$, $\{0, 1\}$ và $P$. Các topos con mở là bốn tập này, và các topos con đóng là $P$, $\{1, 2\}$, $\{2\}$ và $\varnothing$. Vậy sáu topos con là mở hoặc đóng, và $\{1\}$ và $\{0, 2\}$ không mở, cũng không đóng. Với $u = \{0\}$, tại giai đoạn $2$, hai toán tử tác động lên bốn sàng như sau.

| sàng $S$ | $\varnothing$ | $\{0\}$ | $\{0, 1\}$ | $\{0, 1, 2\}$ |
|---|---|---|---|---|
| $u \Rightarrow S$ | $\varnothing$ | $\{0, 1, 2\}$ | $\{0, 1, 2\}$ | $\{0, 1, 2\}$ |
| $u \vee S$ | $\{0\}$ | $\{0\}$ | $\{0, 1\}$ | $\{0, 1, 2\}$ |

Trên tập sắp thứ tự bộ phận $V$ với $0 < 2$ và $1 < 2$, các tập dưới là $\varnothing$, $\{0\}$, $\{1\}$, $\{0, 1\}$ và $P$. Các topos con mở cho năm tập con, và các topos con đóng cho $P$, $\{1, 2\}$, $\{0, 2\}$, $\{2\}$ và $\varnothing$. Vậy cả tám topos con đều là mở hoặc đóng.
:::

Các hàm `Implies` và `Or` của gói Go tính cả hai toán tử trên một phạm trù hữu hạn bất kỳ, và phép thử `TestOpenOrClosed` xác nhận cả hai số đếm.

## Một topos con không có điểm

::: example ex:lawt-no-point (Phủ định kép trên đường thẳng)
Cho $\mathcal{E} = \mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R}))$ với phép bao hàm $i$. Nó là topos con trù mật nhỏ nhất (@prop:lawt-dense), nên $0$ và $1$ là các bó, và chúng khác nhau. Vậy $\mathcal{E}$ không tầm thường. Giả sử $p \colon \mathsf{Set} \to \mathcal{E}$ là một điểm. Khi đó $q = i p$ là một điểm của $\mathsf{Sh}(\mathbb{R})$. Theo @thm:gmor-points-space, nó có một tập đóng bất khả quy $C$, với $q^\ast \mathsf{y}(W) \cong \mathsf{y}(1)$ khi và chỉ khi $W$ giao $C$. Nếu $C$ có hai điểm $x \neq y$, thì các tập mở rời nhau $W \ni x$ và $W' \ni y$ sẽ cho $C = (C \setminus W) \cup (C \setminus W')$, với hai phần đóng nhỏ hơn. Một tập bất khả quy thì khác rỗng, nên $C = \{x\}$ với một $x$ nào đó. Cho $W = \mathbb{R} \setminus \{x\}$. Khi đó $\neg\neg W = \mathbb{R}$, nên $\mathsf{y}(W) \rightarrowtail 1$ là trù mật, và $\mathbf{a}$ gửi nó đến một đẳng cấu theo phần 2 của @lem:lawt-operator-of-morphism, vì $i$ có toán tử $\neg\neg$ (@thm:lawt-embedding). Vậy $q^\ast \mathsf{y}(W) = p^\ast \mathbf{a} \mathsf{y}(W) \cong 1$, nhưng $W$ không giao $C$. Đây là một mâu thuẫn, nên $\mathcal{E}$ không có điểm nào. Một không gian $Y$ cho $\mathsf{Sh}(Y)$ có một điểm với mỗi $y \in Y$, và $\mathsf{Sh}(\varnothing)$ là tầm thường. Vậy $\mathcal{E}$ không tương đương với $\mathsf{Sh}(Y)$ với bất kỳ không gian $Y$ nào. @exr:lawt-no-map cho một chứng minh thứ hai qua các tập mở chính quy.
:::

::: check chk:lawt-subtoposes
Trên xích $0 < 1 < 2$, cho $u = \{0, 1\}$. Hãy viết $u \Rightarrow S$ và $u \vee S$ với bốn sàng $S$ trên $2$, và tìm các tập con $X$ của topos con mở và của topos con đóng.
:::
