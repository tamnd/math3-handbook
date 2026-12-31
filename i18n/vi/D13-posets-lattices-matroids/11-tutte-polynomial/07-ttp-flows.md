---
title: "Luồng"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/07-ttp-flows.md
source_hash: "ff98c17d"
translator: agent
reviewed_by: ""
---

Một luồng đặt một giá trị lên mỗi cạnh sao cho tại mỗi đỉnh, lượng vào bằng lượng ra. Các giá trị lấy từ một nhóm abel hữu hạn, và các luồng đáng quan tâm không có giá trị $0$ nào. Mục này đếm chúng bằng một giá trị của $T$ trên đường thẳng $x = 0$. Với các đồ thị phẳng đã vẽ, chúng đếm các cách tô màu các mặt.

## Luồng trong một nhóm

Cho $G$ là một đa đồ thị có một định hướng, như trong @sec:ttp-values: mỗi cạnh $e$ đi từ *đuôi* của nó đến *đầu* của nó, và một khuyên có cùng một đỉnh làm đuôi và đầu. Cho $\Gamma$ là một nhóm abel hữu hạn, viết theo lối cộng với $+$, và đặt $k = \lvert \Gamma \rvert$.

::: definition def:ttp-flow (Luồng) {lean="none: Mathlib has no orientations of multigraphs and no flows; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Một *$\Gamma$-luồng* trên $G$ là một ánh xạ $\varphi \colon E \to \Gamma$ sao cho với mọi đỉnh $v$, ta có
$$ \sum_{\text{đầu } v} \varphi(e) = \sum_{\text{đuôi } v} \varphi(e) , $$
trong đó các tổng chạy theo các cạnh có đầu $v$ và các cạnh có đuôi $v$. Một khuyên tại $v$ nằm trong cả hai tổng. Một luồng là một **luồng khác không khắp nơi** nếu $\varphi(e) \neq 0$ với mọi cạnh $e$. Ta viết $F(G; \Gamma)$ cho số $\Gamma$-luồng khác không khắp nơi.
:::

@fig:ttp-flow cho thấy một $\mathbb{Z}_4$-luồng khác không khắp nơi trên $K_4$. Nếu ta đảo chiều một cạnh $e$, thì ánh xạ đổi $\varphi(e)$ thành $-\varphi(e)$ và giữ nguyên các giá trị khác là một song ánh giữa các luồng của hai định hướng, và nó biến luồng khác không khắp nơi thành luồng khác không khắp nơi. Vậy $F(G; \Gamma)$ không phụ thuộc vào định hướng. Một khuyên có thể mang mọi giá trị, vì nó cộng giá trị của nó vào cả hai tổng.

::: figure fig:ttp-flow {fig=d13-ttp-flow width=0.85}
Bên trái: một $\mathbb{Z}_4$-luồng khác không khắp nơi trên $K_4$. Mỗi cạnh $ij$ với $i < j$ hướng từ $i$ đến $j$, và mang giá trị ghi bên cạnh nó. Tại đỉnh $2$, giá trị $1$ đi vào, và $2 + 3 \equiv 1 \pmod 4$ đi ra. Tại đỉnh $1$, các giá trị $1 + 1 + 2 \equiv 0$ đi ra và không có gì đi vào. Bên phải: một cách tô bốn mặt bằng các màu $0, 1, 2, 3$ của $\mathbb{Z}_4$. Giá trị của mỗi cạnh là màu ở bên trái của nó trừ màu ở bên phải của nó, khi ta đi theo hướng của cạnh.
:::

::: lemma lem:ttp-all-flows (Mọi luồng) {lean="none: Mathlib has no orientations of multigraphs and no flows; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Một đa đồ thị $H$ có tập cạnh $S$ có chính xác $k^{\lvert S \rvert - r(S)}$ $\Gamma$-luồng, trong đó $r$ là hàm hạng của $M(H)$.
:::

::: proof
Quy nạp theo số cạnh không là khuyên. Nếu mọi cạnh đều là khuyên, thì mọi ánh xạ $S \to \Gamma$ đều là luồng, và $r(S) = 0$. Trong trường hợp còn lại, cho $f$ là một cạnh từ $u$ đến $v$ với $u \ne v$. Với một ánh xạ $\varphi$ và một đỉnh $w$, gọi $\delta_w(\varphi)$ là tổng ở phía đầu trừ tổng ở phía đuôi tại $w$. Trong $H / f$, đỉnh được gộp có $\delta_u + \delta_v$, vì $f$ cộng $-\varphi(f)$ vào $\delta_u$ và cộng $\varphi(f)$ vào $\delta_v$. Các đỉnh khác giữ nguyên $\delta$ của chúng. Cho $\psi$ là một luồng trên $H / f$. Một ánh xạ $\varphi$ mở rộng $\psi$ là một luồng trên $H$ khi và chỉ khi $\delta_v(\varphi) = 0$, vì khi đó suy ra $\delta_u(\varphi) = 0$. Giá trị $\varphi(f)$ xuất hiện một lần trong $\delta_v(\varphi)$, nên có chính xác một giá trị của $\varphi(f)$ thỏa mãn. Vậy $H$ và $H / f$ có cùng số luồng. Bây giờ $H / f$ có ít hơn một cạnh, và theo @eq:mtd-graph-rank, hạng của nó là $r(S) - 1$, nên số mũ không đổi.
:::

::: theorem thm:ttp-flows (Đếm luồng) {lean="none: Mathlib has no flows and no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Với mọi đa đồ thị $G$ có tập cạnh $E$ và mọi nhóm abel hữu hạn $\Gamma$ cấp $k$, ta có
$$ F(G; \Gamma) = (-1)^{\lvert E \rvert - r(E)} \, T(G; 0, 1 - k) . $$
Vậy $F(G; \Gamma)$ chỉ phụ thuộc vào $M(G)$ và $k$.
:::

::: proof
Cho $U$ là tập gồm mọi luồng trên $G$, và với $e \in E$, cho $U_e$ là tập các luồng có $\varphi(e) = 0$. Với $D \subseteq E$, các luồng nằm trong mọi $U_e$ với $e \in D$ là các luồng của đa đồ thị $G \setminus D$ có tập cạnh $A = E \setminus D$, được mở rộng bằng $0$. Theo @lem:ttp-all-flows, có $k^{\lvert A \rvert - r(A)}$ luồng như vậy. Theo @thm:inclusion-exclusion, ta có
$$ F(G; \Gamma) = \sum_{A \subseteq E} (-1)^{\lvert E \setminus A \rvert} \, k^{\lvert A \rvert - r(A)} . $$
Trong @eq:ttp-tutte tại $x = 0$ và $y = 1 - k$, hạng tử của $A$ là $(-1)^{r(E) - r(A)} (-k)^{\lvert A \rvert - r(A)}$. Nhân với $(-1)^{\lvert E \rvert - r(E)}$, dấu là $(-1)^{\lvert E \rvert + \lvert A \rvert - 2 r(A)} = (-1)^{\lvert E \setminus A \rvert}$. Vậy hai tổng bằng nhau theo từng hạng tử.
:::

Vậy $\mathbb{Z}_4$ và $\mathbb{Z}_2 \times \mathbb{Z}_2$ cho cùng một số đếm, dù các luồng khác nhau. **Đa thức luồng** là $F(G, k) = (-1)^{\lvert E \rvert - r(E)} T(G; 0, 1 - k)$. Một cầu là một phần tử đối khuyên, nên $T(G)$ có thừa số $x$ và $F(G, k) = 0$: một đồ thị có cầu không có luồng khác không khắp nơi nào. Với $K_4$, vì $T(K_4; 0, y) = 2y + 3y^2 + y^3$, ta có
$$ F(K_4, k) = -(1 - k)(2 - k)(3 - k) = (k - 1)(k - 2)(k - 3) , $$
và công thức này cho $0$, $6$ và $24$ luồng với $k = 3, 4, 5$. Chương trình đếm trực tiếp các luồng của các đồ thị nhỏ trên mọi nhóm abel có cấp nhiều nhất $6$, với các định hướng ngẫu nhiên, và kết quả trùng khớp.

## Đồ thị phẳng đã vẽ

Với một đa đồ thị phẳng đã vẽ, một *cách tô màu mặt* với $k$ màu gán cho mỗi mặt một màu, sao cho hai phía của mỗi cạnh có màu khác nhau.

::: corollary cor:ttp-faces (Mặt và luồng) {lean="none: needs the faces of plane drawings, which Mathlib does not have"}
Cho $G$ là một đa đồ thị phẳng đã vẽ và liên thông. Khi đó số cách tô màu mặt của $G$ với $k$ màu là $k \, F(G, k)$.
:::

::: proof
Các cách tô màu mặt của $G$ là các cách tô màu đỉnh của đồ thị đối ngẫu $G^{*}$ của @def:kur-dual, được dựng cho các đa đồ thị phẳng đã vẽ như trong @sec:mdm-dual, nên số của chúng là $P(G^{*}, k)$. Như đã chỉ ra ở đó, $G^{*}$ liên thông, và theo @prop:mdm-plane-dual, $M(G^{*})$ đẳng cấu với $M(G)^{*}$, có hạng $\lvert E \rvert - r(E)$. Theo @eq:ttp-chromatic với $c = 1$ và @prop:ttp-duality, ta có
$$ P(G^{*}, k) = (-1)^{\lvert E \rvert - r(E)} \, k \, T(G^{*}; 1 - k, 0) = (-1)^{\lvert E \rvert - r(E)} \, k \, T(G; 0, 1 - k) = k \, F(G, k) . $$
:::

Một cầu của $G$ có cùng một mặt ở cả hai phía. Để thấy điều này, đặt hai đỉnh mới trên mỗi cạnh, như trong @sec:mdm-dual, và dùng phần 1 của @thm:kur-plane-facts. Vậy không có cách tô màu mặt nào, và cả hai vế đều bằng $0$. Một khuyên của $G$ có hai mặt khác nhau ở hai phía của nó, và cạnh đối ngẫu của nó là một cầu của $G^{*}$. Vậy một khuyên không ngăn cản việc tô màu mặt, và nó cũng không ngăn cản sự tồn tại của một luồng khác không khắp nơi. Nếu $G$ không có cầu, thì $G^{*}$ không có khuyên, và định lý bốn màu (@thm:four-color), áp dụng cho $G^{*}$ sau khi gộp các cạnh song song của nó, cho $F(G, 4) > 0$. Với các đồ thị không phẳng, năm 1954 Tutte đã phỏng đoán rằng với mọi đồ thị không có cầu, một nhóm cấp $5$ là đủ [@tutte1954b]. Bài tổng quan [@ellismonaghanmerino2011], một bản thảo năm 2008, coi đây là bài toán chưa giải được. Đồ thị Petersen cho thấy cấp $4$ là không đủ [@tutte1954b].

::: theorem thm:ttp-six-flows (Luồng trong nhóm cấp sáu) {lean="none: Mathlib has no orientations of multigraphs and no flows"}
Với mọi đa đồ thị $G$ không có cầu và mọi nhóm abel $\Gamma$ cấp $6$, ta có $F(G; \Gamma) > 0$.
:::

Bài tổng quan [@ellismonaghanmerino2011] cho biết Seymour đã chứng minh định lý này năm 1981, với nhóm $\mathbb{Z}_2 \times \mathbb{Z}_3$ [@seymour1981]. Sai khác một phép đẳng cấu, đây là nhóm abel duy nhất cấp $6$. Ta không chứng minh định lý này ở đây.

::: check chk:ttp-flows

1. Tính $F(C_n, k)$ từ $T(C_n)$, và giải thích đáp án bằng các luồng trên một chu trình.
2. Kiểm tra luật bảo toàn tại các đỉnh $3$ và $4$ trong @fig:ttp-flow.
3. Chu trình hai cạnh $C_2$ là một đồ thị phẳng đã vẽ có hai mặt. Đếm các cách tô màu mặt của nó với $k$ màu một cách trực tiếp, và bằng @cor:ttp-faces.
:::
