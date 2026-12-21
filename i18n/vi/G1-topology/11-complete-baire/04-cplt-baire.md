---
title: Định lý Baire bên ngoài không gian mêtric
source: content/G1-topology/11-complete-baire/04-cplt-baire.md
source_hash: "fc34a69d"
translator: agent
reviewed_by: ""
---

Điều kiện của @def:baire-space chỉ dùng các tập mở và các tập trù mật. Vậy nó có nghĩa trong mọi không gian tôpô, và từ nay một không gian tôpô là một [[baire-space|không gian Baire]] khi mỗi giao đếm được các tập mở trù mật là trù mật. Theo @cor:cplt-baire mỗi không gian khả mêtric đầy đủ là một không gian Baire. Lớp lớn thứ hai không có mêtric.

::: lemma lem:cplt-lch-closures (Bao đóng compact nhỏ)
Cho $X$ là một không gian Hausdorff compact địa phương, cho $W$ mở trong $X$ và cho $x \in W$. Khi đó có một tập mở $V$ với $x \in V$, $\overline{V}$ compact và $\overline{V} \subseteq W$.
:::

::: proof
Compact hóa một điểm $X^*$ là một không gian Hausdorff compact (@thm:tcpt-one-point), nên nó chuẩn tắc theo @thm:sax-compact-normal, và các điểm của nó là đóng. Tập $W$ mở trong $X^*$. Vậy có một tập mở $V$ của $X^*$ với $x \in V$ và bao đóng trong $X^*$ nằm trong $W$; ta có thể lấy $V \subseteq W$, nên $V$ mở trong $X$. Bao đóng của nó trong $X^*$ là một tập con đóng của một không gian compact, nên nó compact, và nó nằm trong $X$. Vậy nó cũng là bao đóng của $V$ trong $X$.
:::

::: lean lem:cplt-lch-closures
:::

::: theorem thm:cplt-baire-lch (Định lý Baire cho không gian compact địa phương)
Mỗi không gian Hausdorff compact địa phương là một không gian Baire.
:::

::: proof
Cho $U_1, U_2, \dots$ là các tập mở trù mật của $X$, và cho $W$ là một tập mở khác rỗng. Ta tìm một điểm của $\bigcap_n U_n$ trong $W$. Tập $W \cap U_1$ mở và khác rỗng, vì $U_1$ trù mật. Theo @lem:cplt-lch-closures có một tập mở khác rỗng $V_1$ với $\overline{V_1}$ compact và $\overline{V_1} \subseteq W \cap U_1$. Khi đã có $V_n$, tập $V_n \cap U_{n + 1}$ mở và khác rỗng, và ta chọn một tập mở khác rỗng $V_{n + 1}$ với $\overline{V_{n + 1}} \subseteq V_n \cap U_{n + 1}$ (@fig:cplt-baire-lch). Các tập đóng $\overline{V_n}$ khác rỗng và lồng nhau, và chúng nằm trong tập compact $\overline{V_1}$. Một họ hữu hạn các tập đó có giao là tập nhỏ nhất trong họ, tập này khác rỗng. Vậy theo @thm:tcpt-fip chúng có một điểm chung $p$. Khi đó $p \in \overline{V_1} \subseteq W$, và $p \in \overline{V_{n + 1}} \subseteq U_{n + 1}$ với mỗi $n$, và $p \in U_1$.
:::

::: lean thm:cplt-baire-lch
:::

::: figure fig:cplt-baire-lch {fig=g1-cplt-baire-lch width=0.75}
Chứng minh của @thm:cplt-baire-lch. Mỗi tập mở $V_{n + 1}$ có bao đóng compact nằm trong $V_n \cap U_{n + 1}$, trong đó tập mở trù mật $U_{n + 1}$ bỏ đi các đường cong vẽ trong hình. Tính compact thay cho tính đầy đủ: các bao đóng lồng nhau có một điểm chung $p$.
:::

Chứng minh này là chứng minh của @thm:baire-category với tính compact ở chỗ của tính đầy đủ. Hai lớp này khác nhau. Các không gian Hausdorff compact $[0, \omega_1]$ và $[0, 1]^{\mathbb{R}}$ là không gian Baire và không khả mêtric, còn không gian Ba Lan $\mathcal{N}$ không compact địa phương (@chk:cplt-polish). Sau đây là một ứng dụng của định lý trong các không gian không có mêtric.

::: proposition prop:cplt-countable-lch (Không gian compact địa phương đếm được)
Một không gian Hausdorff compact địa phương đếm được khác rỗng có một điểm cô lập. Một nhóm tôpô Hausdorff compact địa phương đếm được là rời rạc.
:::

::: proof
Cho $X = \{ x_1, x_2, \dots \}$. Mỗi điểm là đóng, vì $X$ là một không gian Hausdorff. Nếu không có điểm nào cô lập thì mỗi tập $X \setminus \{ x_n \}$ mở và trù mật, và giao của chúng rỗng. Điều này mâu thuẫn với @thm:cplt-baire-lch. Với một nhóm $G$, có một $\{ g \}$ mở. Với mỗi $h \in G$ ánh xạ $x \mapsto h g^{-1} x$ là một phép đồng phôi của $G$ biến $g$ thành $h$, nên $\{ h \}$ mở.
:::

::: lean prop:cplt-countable-lch
:::

Vậy $\mathbb{Q}$, vốn không có điểm cô lập, không compact địa phương, và nhóm $\mathbb{Q}/\mathbb{Z}$ với tôpô không gian con của đường tròn không compact địa phương. Không gian $\mathbb{Q}$ cũng không phải là không gian Baire: chứng minh trên áp dụng nguyên văn cho nó.

::: check chk:cplt-baire
1. Không gian $[0, \omega_1)$ có phải là một không gian Baire không? (Mỗi khoảng $[0, \alpha]$ với $\alpha < \omega_1$ là compact và mở.)
2. Chứng minh của @thm:cplt-baire-lch dùng việc các tập $U_n$ mở ở đâu?
3. Hãy cho một không gian Hausdorff compact đếm được có đúng một điểm không cô lập.
:::
