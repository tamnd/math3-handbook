---
title: "Tôpô phủ định kép"
source: content/F10-topos-theory/08-lawvere-tierney/08-lawt-double-negation.md
source_hash: "9f4e5e62"
translator: agent
reviewed_by: ""
---

Mỗi topos có toán tử $\neg\neg$ của @ex:lawt-not-not. Các bó của nó tạo thành một topos Boole, và nó cho topos con nhỏ nhất giữ lại vật rỗng. Trên một không gian, nó giữ lại các tập mở chính quy, và trên một tập sắp thứ tự bộ phận, nó cho tôpô trù mật mà phép cưỡng bức dùng.

::: definition def:lawt-double-negation (Tôpô phủ định kép) {lean="none: chương này không có liên kết với Lean"}
Toán tử $\neg\neg \colon \Omega \to \Omega$ là **tôpô phủ định kép** của $\mathcal{E}$. Một topos con $\mathsf{Sh}_j(\mathcal{E})$ là *trù mật* nếu vật đầu $0$ là một $j$-bó.
:::

Theo @prop:etop-internal-heyting, $\chi_{\neg A} = \neg \chi_A$, nên bao đóng của $A \le X$ đối với $\neg\neg$ là $\neg\neg A$, tính trong đại số Heyting $\operatorname{Sub}(X)$. Ta dùng ba sự kiện đúng trong mỗi đại số Heyting $H$. Thứ nhất, $a \le \neg\neg a$, vì $a \wedge \neg a \le 0$. Thứ hai, $\neg$ đảo ngược thứ tự, nên $\neg\neg\neg a \le \neg a$, và sự kiện thứ nhất áp dụng cho $\neg a$ cho $\neg\neg\neg a = \neg a$. Thứ ba, $\neg (a \vee b) = \neg a \wedge \neg b$: vì $x \wedge {-}$ là một liên hợp trái, nó bảo toàn các hợp, nên $x \wedge (a \vee b) = 0$ khi và chỉ khi $x \wedge a = 0$ và $x \wedge b = 0$.

::: theorem thm:lawt-double-negation (Phủ định kép cho một topos Boole) {lean="none: chương này không có liên kết với Lean"}
1. Topos $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ là Boole.
2. Với một bó $S$, các vật con của nó trong $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ là các phần tử chính quy $A = \neg\neg A$ của $\operatorname{Sub}(S)$. Các giao và các phủ định là các giao và các phủ định của $\operatorname{Sub}(S)$, và hợp của $A$ và $B$ là $\neg\neg (A \vee B)$.
:::

::: proof
Phép bao hàm là một liên hợp phải, nên nó bảo toàn các đơn cấu. Vậy các vật con của $S$ trong topos các bó là các vật con trong $\mathcal{E}$ mà là bó. Theo phần 3 và phần 4 của @prop:lawt-sheaf-facts, đây là các vật con đóng, tức là các $A$ với $\neg\neg A = A$.

Giao $A \wedge B$ là một tích thớ, và các giới hạn của các bó là các bó, nên nó là giao trong cả hai tập sắp thứ tự bộ phận. Theo sự kiện thứ hai, $\neg A$ là chính quy. Với một $C$ chính quy, $C \wedge A = 0$ khi và chỉ khi $C \le \neg A$, nên $\neg A$ là phủ định trong các phần tử chính quy. Cho $A, B$ là chính quy. Với một $C$ chính quy, $A \vee B \le C$ kéo theo $\neg\neg (A \vee B) \le \neg\neg C = C$, và $\neg\neg (A \vee B)$ là chính quy. Vậy $\neg\neg (A \vee B)$ là cận trên chính quy nhỏ nhất của $A$ và $B$. Điều này chứng minh phần 2.

Với phần 1, theo sự kiện thứ ba và $A \wedge \neg A = 0$,
$$ \neg\neg (A \vee \neg A) = \neg (\neg A \wedge \neg\neg A) = \neg 0 = S . $$
Vậy $A$ có phần bù $\neg A$ trong topos các bó, như @def:etop-boolean yêu cầu.
:::

Chứng minh này là phần hữu hạn của @prop:gtop-regular-elements, thực hiện trong $\operatorname{Sub}(S)$, mà không nhất thiết là một khung. Với $\mathcal{E}$ Boole, $\neg\neg = 1_\Omega$ theo @thm:etop-boolean-forms, và định lý cho lại $\mathcal{E}$. Với topos tầm thường, nó cho topos tầm thường, và topos này là Boole.

## Topos con trù mật nhỏ nhất

::: proposition prop:lawt-dense (Các topos con trù mật) {lean="none: chương này không có liên kết với Lean"}
Với một toán tử $j$ trên $\mathcal{E}$, các điều kiện sau là tương đương.

1. $\mathsf{Sh}_j(\mathcal{E})$ là trù mật.
2. $j \bot = \bot$.
3. $j \le \neg\neg$.

Vậy $\mathsf{Sh}_{\neg\neg}(\mathcal{E})$ là topos con trù mật nhỏ nhất của $\mathcal{E}$.
:::

::: proof
Ánh xạ $\bot \colon 1 \to \Omega$ phân loại $0 \le 1$, nên (2) nói rằng $0$ đóng trong $1$. Vật $1$ là một bó, vì nó là giới hạn của biểu đồ rỗng (@prop:lawt-sheaf-facts). Nếu $0$ là một bó, thì nó đóng trong vật tách $1$ theo phần 4. Nếu $0$ đóng trong $1$, thì nó là một bó theo phần 3. Vậy (1) $\Leftrightarrow$ (2).

(3) $\Rightarrow$ (2): $j \bot \le \neg\neg \bot = \bot$. (2) $\Rightarrow$ (3): cho $A \le X$. Bao đóng bảo toàn các giao và làm lớn mỗi vật con, nên
$$ \overline{A} \wedge \neg A \le \overline{A} \wedge \overline{\neg A} = \overline{A \wedge \neg A} = \overline{0} . $$
Vì $X \times {-}$ là một liên hợp trái, $X \times 0 \cong 0$, nên $0 \le X$ là kéo lùi của $0 \le 1$. Bao đóng giao hoán với kéo lùi (@thm:lawt-closure), nên $\overline{0} \le X$ là kéo lùi của bao đóng của $0$ trong $1$, mà bao đóng này là $0$ theo (2). Vậy $\overline{A} \le \neg\neg A$ với mỗi $A$, và $j \le \neg\neg$. Khẳng định cuối cùng suy ra từ @lem:lawt-order.
:::

Topos con tầm thường của $\top \, !_\Omega$ là trù mật chỉ khi $\mathcal{E}$ tầm thường, vì khi đó $\top = \bot$.

## Các tập sắp thứ tự bộ phận, các đồ thị và mặt phẳng

::: example ex:lawt-poset-not-not (Phủ định kép trên một tập sắp thứ tự bộ phận)
Cho $P$ là một tập sắp thứ tự bộ phận và $p \in P$. Trong $\mathsf{PSh}(P)$, các vật con của $\mathsf{y}(p)$ là các sàng trên $p$ (@def:pshf-sieve), như trong Mục 1.4. Với một sàng $S$, tập $\{ q \le p : \text{không có } r \le q \text{ nào nằm trong } S \}$ là một sàng không giao $S$, và mỗi sàng không giao $S$ đều nằm trong nó. Vậy nó là $\neg S$. Theo @thm:lawt-grothendieck, $S$ phủ $p$ đối với $\neg\neg$ khi $\neg\neg S$ là cực đại, tức là khi $\neg S = \varnothing$. Điều này nói rằng mỗi $q \le p$ có một $r \le q$ nào đó nằm trong $S$. Vậy $\neg\neg$ là tôpô trù mật của @def:gtop-dense. Các vật con của $1$ là các tập dưới $U$ của $P$, và các $\neg\neg$-bó trong số đó là các tập dưới chính quy $U = \neg\neg U$. Chúng tạo thành một đại số Boole đầy đủ (@prop:gtop-regular-elements). Các tập dưới là các tập mở của một tôpô trên $P$, và đại số này là đại số $\operatorname{RO}(P)$ các tập mở chính quy của tập sách F9.
:::

::: example ex:lawt-graphs-not-not (Phủ định kép trên các đồ thị)
Với $\neg\neg$ trên các đồ thị, ngoài các sàng cực đại, chỉ có sàng $\{s, t\}$ trên $E$ là phủ (@ex:lawt-graph-operators). Một họ tương thích trên $\{s, t\}$ trong một đồ thị $F$ là một cặp đỉnh $(x, y)$, và một phần tử dán là một cạnh từ $x$ đến $y$. Vậy $F$ là một bó khi và chỉ khi có đúng một cạnh từ mỗi đỉnh đến mỗi đỉnh, kể cả một khuyên tại mỗi đỉnh. Một đồ thị như vậy được xác định bởi tập các đỉnh của nó, nên $\mathsf{Sh}_{\neg\neg} \simeq \mathsf{Set}$, một topos Boole. Đồ thị rỗng là một bó, như @prop:lawt-dense dự đoán.
:::

@fig:lawt-slit cho thấy bao đóng của một tập mở của mặt phẳng đối với $\neg\neg$.

::: example ex:lawt-slit (Bao chính quy của một đĩa có khe)
Cho $D$ là đĩa đơn vị mở trong $\mathbb{R}^2$, cho $L = [0, 1) \times \{0\}$ là một khe, và cho $D'$ là đĩa đóng có tâm $(-1/2, 0)$ và bán kính $1/4$. Cho $U = D \setminus (L \cup D')$. Trong $\mathsf{Sh}(\mathbb{R}^2)$, $\neg U$ là phần trong của phần bù của $U$. Khe không có điểm trong nào, và mỗi điểm của đường tròn đơn vị đều ở gần các điểm của $U$. Vậy $\neg U = (\mathbb{R}^2 \setminus \overline{D}) \cup \operatorname{int} D'$. Phần bù của nó là $\overline{D} \setminus \operatorname{int} D'$, có phần trong là
$$ \neg\neg U = D \setminus D' . $$
Bao đóng lấp khe, vốn không có phần trong, và giữ lại lỗ $D'$, vốn có phần trong.
:::

::: figure fig:lawt-slit {fig=f10-lawt-slit width=0.8}
Đĩa có khe $U$ ở bên trái và bao chính quy $\neg\neg U$ của nó ở bên phải. Khe được lấp vào, và đĩa đóng $D'$ vẫn ở ngoài. Chương trình tính $\neg U$ và $\neg\neg U$ như các phần trong của phần bù trên một lưới. Nó kiểm tra rằng $\neg\neg U$ không chứa điểm lưới nào của $D'$ và chứa mỗi điểm lưới của khe nằm xa đường tròn đơn vị.
:::

::: check chk:lawt-double-negation
Những toán tử nào trong bốn toán tử trên các đồ thị của @ex:lawt-graph-operators cho các topos con trù mật? Hãy dùng điều kiện 2 của @prop:lawt-dense.
:::
