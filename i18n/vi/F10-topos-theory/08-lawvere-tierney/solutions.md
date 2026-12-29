---
title: "Lời giải"
source: content/F10-topos-theory/08-lawvere-tierney/solutions.md
source_hash: "9d076e68"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lawt-opening
Với $W = \mathbb{R} \setminus \mathbb{Z}$, phần bù $\mathbb{Z}$ có phần trong rỗng, nên $\neg W = \varnothing$ và $\neg\neg W = \mathbb{R}$. Với $W = (0, 1) \cup (2, 3)$, ta có $\neg W = (-\infty, 0) \cup (1, 2) \cup (3, \infty)$, và $\neg\neg W$ là phần trong của $[0, 1] \cup [2, 3]$, tức là $W$. Vậy chỉ tập thứ hai bằng phủ định kép của nó.
:::

::: answer chk:lawt-operators
Nếu $A$ trù mật và đóng, thì $A = \overline{A} = X$. Trong $\mathsf{Sh}(\mathbb{R})$, bao đóng của $U$ trong $1$ là $\neg\neg U = \operatorname{int} \overline{U} = (0, 1)$. Bao đóng trong vật con $(0, 1)$ là $(0, 1) \cap \neg\neg U = (0, 1)$, nên $U$ trù mật trong $(0, 1)$. Nó không đóng trong $1$, vì $\neg\neg U \ne U$.
:::

::: answer chk:lawt-grothendieck
Một đỉnh nằm trong bao đóng khi toán tử tại $V$ gửi giá trị chân lý của đỉnh ấy đến sàng cực đại. Một cạnh nằm trong bao đóng khi toán tử tại $E$ gửi giá trị chân lý của cạnh ấy đến $1$. Với $1_\Omega$, bao đóng là $B$. Với $\neg\neg$, một cạnh vào bao đóng khi cả hai đầu của nó nằm trong $B$; cạnh duy nhất như vậy là $g$, nên bao đóng là $B$. Với $v \vee {-}$, mỗi đỉnh đều vào bao đóng, và các cạnh vẫn là các cạnh của $B$: bao đóng có $a, b, c$ và $g$. Với $\top \, !_\Omega$, bao đóng là $X$. Vậy $B$ đóng đối với $1_\Omega$ và đối với $\neg\neg$.
:::

::: answer chk:lawt-sheaves
Bao đóng của $0$ trong $u$ là $u_u \vee 0 = u \times u = u$, vì $u$ là vật dưới cuối. Vậy $0 \rightarrowtail u$ trù mật. Một bó $F$ có tính chất mở rộng đối với đơn cấu này, nên phép hạn chế $\mathcal{E}(u, F) \to \mathcal{E}(0, F)$ là một song ánh, và vế phải có một phần tử.
:::

::: answer chk:lawt-associated
Với $v \vee {-}$, mỗi sàng trên $V$ đi đến sàng cực đại, nên đường chéo đóng chứa mỗi cặp đỉnh, và $u$ và $v$ trở thành bằng nhau. Trên $E$ chỉ sàng $1$ đi đến $1$, nên hai cạnh chỉ trở thành bằng nhau khi chúng bằng nhau. Vậy $I_G$ có một đỉnh và ba khuyên. Một đồ thị có một đỉnh là một bó đối với $v \vee {-}$ (Mục 8.4), nên $\mathbf{a} G = I_G$, với kích thước $(1, 3)$.
:::

::: answer chk:lawt-sheaf-topos
Trên $V$ cả hai sàng đều đi đến sàng cực đại, nên chỉ sàng cực đại là đóng. Trên $E$ các sàng đóng là $st$ và $1$. Nguồn và đích của một sàng $S$ trên $E$ là các kéo lùi của nó dọc theo $s$ và $t$, và cả hai đều cực đại với $st$ và với $1$. Vậy $\Omega_j$ có một đỉnh và hai khuyên.
:::

::: answer chk:lawt-factorization
Bao đóng của $U$ là tập mở $V$ lớn nhất với $V \cap \mathbb{Z} = U \cap \mathbb{Z}$, tức là $\mathbb{R} \setminus (\mathbb{Z} \setminus U)$. Vậy $U$ đóng khi và chỉ khi phần bù của nó là một tập các số nguyên. Tập $\mathbb{R} \setminus \{\tfrac12\}$ chứa $\mathbb{Z}$, nên bao đóng của nó là $\mathbb{R}$, và nó trù mật. Các tập mở đóng đối với toán tử này tương ứng với các tập con của $\mathbb{Z}$, tức là các tập mở của không gian rời rạc.
:::

::: answer chk:lawt-double-negation
Ánh xạ $\bot$ là sàng rỗng tại mỗi giai đoạn. Các toán tử $1_\Omega$ và $\neg\neg$ gửi nó đến chính nó, nên chúng cho các topos con trù mật. Với $v \vee {-}$ và với $\top \, !_\Omega$, sàng rỗng trên $V$ đi đến sàng cực đại, nên các topos con này không trù mật: trong chúng, đồ thị rỗng không phải là một bó.
:::

::: answer chk:lawt-subtoposes
Với $u = \{0, 1\}$, bốn sàng $\varnothing$, $\{0\}$, $\{0, 1\}$, $\{0, 1, 2\}$ đi đến $\varnothing$, $\{0\}$, $\{0, 1, 2\}$, $\{0, 1, 2\}$ qua $u \Rightarrow {-}$, và đến $\{0, 1\}$, $\{0, 1\}$, $\{0, 1\}$, $\{0, 1, 2\}$ qua $u \vee {-}$. Topos con mở là topos con của $X = \{0, 1\}$, và topos con đóng là topos con của $X = \{2\}$.
:::

## Bài tập

::: solution exr:lawt-implies
Đặt $c(A) = (u_X \Rightarrow A)$. Vì $A \wedge u_X \le A$, ta có $A \le c(A)$. Phép liên hợp cho $x \le (a \Rightarrow (a \Rightarrow b))$ khi và chỉ khi $x \wedge a \le b$, nên $u_X \Rightarrow (u_X \Rightarrow A) = u_X \Rightarrow A$. Hàm tử $u_X \Rightarrow {-}$ là một liên hợp phải, nên nó bảo toàn các giao. Theo phần 3 của @prop:etop-internal-heyting, $f^{-1}$ bảo toàn $\Rightarrow$, và $f^{-1}(u_X) = u_Y$. Vậy $c$ là một toán tử bao đóng phổ dụng. Theo @thm:lawt-closure và phần 1 của @prop:etop-internal-heyting, toán tử của nó là $p \mapsto (\chi_u \, ! \Rightarrow p)$, và toán tử này thỏa mãn ba quy tắc.
:::

::: solution exr:lawt-or-empty
Bao đóng của $0$ trong $X$ là $u_X \vee 0 = u_X$. Vậy $0$ đóng trong $X$ khi và chỉ khi $X \times u \cong 0$. Với $X = 1$, điều này chỉ xảy ra khi $u = 0$.
:::

::: solution exr:lawt-two-values
Các quy tắc nói rằng $j(1) = 1$, $j j = j$ và $j(p \wedge q) = j p \wedge j q$. Vì $j(1) = 1$, chỉ còn $j(0)$ là tự do. Nếu $j(0) = 0$, thì $j$ là ánh xạ đồng nhất. Nếu $j(0) = 1$, thì $j$ là ánh xạ hằng $1$. Cả hai đều thỏa mãn các quy tắc. Ánh xạ thứ nhất cho chính $\mathsf{Set}$, và ánh xạ thứ hai cho topos con tầm thường, trong đó chỉ các tập một điểm là bó.
:::

::: solution exr:lawt-dense-graphs
Theo bảng của @ex:lawt-graph-operators, $\neg\neg$ giữ cố định mỗi sàng trên $V$, và trên $E$ nó chỉ gửi $st$ và $1$ đến $1$. Vậy một đỉnh nằm trong $\overline{A}$ khi và chỉ khi nó nằm trong $A$, và một cạnh nằm trong $\overline{A}$ khi và chỉ khi cả hai đầu của nó nằm trong $A$. Vậy $\overline{A} = X$ khi và chỉ khi $A$ chứa mỗi đỉnh của $X$.
:::

::: solution exr:lawt-implication
Các bao đóng bảo toàn các giao, nên $\overline{A \Rightarrow B} \wedge \overline{A} = \overline{(A \Rightarrow B) \wedge A} \le \overline{B}$, vì $(A \Rightarrow B) \wedge A \le B$ và phép lấy bao đóng là đơn điệu. Phép liên hợp cho khẳng định. Trong $\mathsf{Sub}(1) = \mathsf{Open}(\mathbb{R})$, lấy $A = u$ và $B = \varnothing$. Khi đó $A \Rightarrow B = \operatorname{int}(\mathbb{R} \setminus u) = (-\infty, 0)$, và bao đóng của nó là $u \cup (-\infty, 0) = \mathbb{R} \setminus \{0\}$. Nhưng $\overline{A} \Rightarrow \overline{B} = u \Rightarrow u = \mathbb{R}$. Với $\neg\neg$, hai vế luôn bằng nhau, vì $\neg\neg (a \Rightarrow b) = \neg\neg a \Rightarrow \neg\neg b$ trong mỗi đại số Heyting.
:::

::: solution exr:lawt-closed-union
Nếu $A$ và $B$ đóng, thì $\overline{A \wedge B} = \overline{A} \wedge \overline{B} = A \wedge B$. Ta có $\neg (0, 1) = (-\infty, 0) \cup (1, \infty)$, và $\neg\neg (0, 1) = (0, 1)$. Cũng vậy, $(1, 2)$ đóng. Hợp $W = (0, 1) \cup (1, 2)$ có $\neg W = (-\infty, 0) \cup (2, \infty)$ và $\neg\neg W = (0, 2) \ne W$.
:::

::: solution exr:lawt-separated-graph
Các sàng phủ đối với $\neg\neg$ là các sàng cực đại và sàng $\{s, t\}$ trên $E$. Một họ tương thích trên $\{s, t\}$ trong một đồ thị $P$ là một cặp đỉnh $(x, y)$, không có điều kiện nào, vì chỉ các mũi tên đồng nhất kết thúc tại $V$. Một phần tử dán là một cạnh từ $x$ đến $y$. Vậy $P$ tách khi và chỉ khi nó có nhiều nhất một cạnh từ mỗi đỉnh đến mỗi đỉnh. Đồ thị $P$ có một đỉnh và không có cạnh nào là tách và không phải là một bó. Đơn cấu $P \rightarrowtail 1$ vào đồ thị có một đỉnh và một khuyên là trù mật theo @exr:lawt-dense-graphs, và $1$ là một bó. Vậy phép hạn chế dọc theo đơn cấu này là một song ánh $\mathcal{E}(1, F) \to \mathcal{E}(P, F)$ với mỗi bó $F$, và $1$ có tính chất phổ dụng của $\mathbf{a} P$ (@thm:lawt-associated-sheaf). Vậy $\mathbf{a} P$ là đồ thị có một đỉnh và một khuyên.
:::

::: solution exr:lawt-omega-graphs
Trên $V$ cả hai sàng đều đóng. Trên $E$ các sàng đóng là $0$, $s$, $t$ và $1$, vì chỉ $st$ di chuyển. Nguồn của một sàng $S$ trên $E$ là kéo lùi của nó dọc theo $s$, và kéo lùi này cực đại khi và chỉ khi $s \in S$; đích cực đại khi và chỉ khi $t \in S$. Vậy cạnh $0$ đi từ sàng rỗng đến chính nó, và $s$ đi từ sàng cực đại đến sàng rỗng. Cạnh $t$ đi theo chiều ngược lại, và $1$ là một khuyên tại sàng cực đại. Đây là đồ thị có hai đỉnh và một cạnh từ mỗi đỉnh đến mỗi đỉnh. Qua $\mathsf{Sh}_{\neg\neg} \simeq \mathsf{Set}$ theo các đỉnh, nó là $\{0, 1\}$.
:::

::: solution exr:lawt-boolean
Nếu $A$ đóng đối với $j$, thì $\neg\neg A \le \overline{A}^j = A$, nên $A$ chính quy. Cho $S$ là một $j$-bó. Như trong @thm:lawt-double-negation, các vật con của nó trong $\mathsf{Sh}_j(\mathcal{E})$ là các vật con đóng đối với $j$, với phép giao của $\operatorname{Sub}(S)$, phần tử nhỏ nhất $\overline{0}^j$ và phép hợp $\overline{A \vee B}^j$. Cho $A$ đóng đối với $j$ và $C = \overline{\neg A}^j$. Khi đó $A \wedge C = \overline{A \wedge \neg A}^j = \overline{0}^j$. Vì $j \ge \neg\neg$ và phép lấy bao đóng là lũy đẳng và đơn điệu, ta có $\overline{D}^j = \overline{\overline{D}^j}^j \ge \overline{\neg\neg D}^j$ với mỗi $D$. Với $D = A \vee C \ge A \vee \neg A$, điều này cho $\overline{A \vee C}^j \ge \overline{\neg\neg (A \vee \neg A)}^j = S$, theo phép tính trong chứng minh của @thm:lawt-double-negation. Vậy $C$ là một phần bù của $A$, và $\mathsf{Sh}_j(\mathcal{E})$ là topos Boole.
:::

::: solution exr:lawt-point
Điểm này có $p^\ast F = F_x$, và $p_\ast S$ là bó với $p_\ast S(V) = S$ khi $x \in V$ và là một tập một điểm trong trường hợp còn lại. Một ánh xạ $\psi \colon F \to p_\ast S$ là một họ các ánh xạ $F(V) \to S$ với $V \ni x$ tương thích với phép hạn chế, tức là một ánh xạ $F_x \to S$. Vậy $p^\ast \dashv p_\ast$. Vì $p_\ast p^\ast 1 = 1$, đơn vị tại $1$ là một đẳng cấu, và bao đóng của $U$ trong $1$ là $p_\ast p^\ast U$. Nếu $x \in U$, thì $p^\ast U = 1$ và bao đóng là $X$. Nếu $x \notin U$, thì $p^\ast U = \varnothing$, và $p_\ast \varnothing (V)$ rỗng khi $x \in V$ và có một điểm trong trường hợp còn lại. Một tập mở không chứa $x$ khi và chỉ khi nó không giao $\overline{\{x\}}$. Vậy bao đóng là hợp của các tập mở không chứa $x$, tức là $X \setminus \overline{\{x\}}$. Nếu $\{x\}$ đóng, thì $u \cup U$ là $X$ khi $x \in U$ và là $X \setminus \{x\}$ trong trường hợp còn lại. Đây là cùng một bao đóng trong $1$.
:::

::: solution exr:lawt-discrete
Cho $h \colon X_d \to X$ là ánh xạ đồng nhất. Với $y \in X_d$, hợp thành của $h$ với điểm thớ tại $y$ là điểm thớ tại $h(y) = y$ (@exr:gmor-composite). Vậy thớ của $h^\ast F$ tại $y$ là $F_y$, tự nhiên theo $F$. Nếu $h^\ast \varphi = h^\ast \psi$ với $\varphi, \psi \colon F \to G$, thì $\varphi_y = \psi_y$ với mỗi $y$. Các thớ tách các ánh xạ trong $\mathsf{Sh}(X)$, như Mục 7.7 chỉ ra, nên $\varphi = \psi$. Vậy $h^\ast$ trung thành.
:::

::: solution exr:lawt-constant
Cho $f \ne g \colon S \to T$, với $f(s) \ne g(s)$, và cho $\iota_t \colon 1 \to \coprod_T 1$ là các ánh xạ vào các hạng tử. Khi đó $\gamma^\ast f \, \iota_s = \iota_{f(s)}$ và $\gamma^\ast g \, \iota_s = \iota_{g(s)}$. Các đối tích trong $\mathcal{E}$ là rời (@prop:gira-sums), nên kéo lùi của $\iota_{f(s)}$ và $\iota_{g(s)}$ là vật đầu. Nếu $\gamma^\ast f = \gamma^\ast g$, thì hai ánh xạ vào hạng tử này bằng nhau, và kéo lùi của chúng là $1$. Khi đó $1 \cong 0$, và mỗi vật $X$ có một ánh xạ $X \to 0$, nên $X \cong 0$ vì vật đầu $0$ là ngặt. Điều này làm cho $\mathcal{E}$ tầm thường, mà điều đó sai. Vậy $\gamma^\ast$ trung thành.
:::

::: solution exr:lawt-set-operators
Trong phạm trù rời rạc $I$ các mũi tên duy nhất là các mũi tên đồng nhất, nên các sàng trên $i$ là $\varnothing$ và $\{1_i\}$. Một tôpô phải chứa các sàng cực đại. Tính ổn định và tính bắc cầu đúng với mỗi cách chọn $\varnothing$ có phủ $i$ hay không, vì mọi kéo lùi đều dọc theo các mũi tên đồng nhất. Vậy các tôpô, và theo @thm:lawt-grothendieck cả các toán tử, tương ứng với các tập con $X = \{ i : \varnothing \text{ không phủ } i \}$. Một bó có một phần tử tại mỗi $i \notin X$ và một tập bất kỳ tại $i \in X$. Vậy topos con này tương đương với $\mathsf{Set}^X$.
:::

::: solution exr:lawt-join
Mỗi điều kiện trong ba điều kiện của một tôpô đều được bảo toàn qua phép giao, nên giao của mọi tôpô chứa $J$ và $K$ là tôpô nhỏ nhất như vậy, $J \vee K$. Một $(J \vee K)$-bó là một $J$-bó và một $K$-bó, vì $J, K \subseteq J \vee K$. Ngược lại, cho $F$ là một $J$-bó và một $K$-bó. Cho $L(c)$ là tập các sàng $S$ trên $c$ sao cho $F$ có phần tử dán duy nhất trên $h^\ast S$ với mỗi $h$ đi vào $c$. Khi đó $L$ chứa $J$ và $K$, vì các tôpô này ổn định, và $L$ chứa các sàng cực đại và ổn định. Ta chỉ ra tính bắc cầu. Cho $S \in L(c)$, và cho $R$ là một sàng trên $c$ với $f^\ast R \in L$ với mỗi $f \in S$. Thay $S$ và $R$ bằng $h^\ast S$ và $h^\ast R$, ta chỉ cần chỉ ra rằng $F$ có phần tử dán duy nhất trên $R$. Cho $(x_g)_{g \in R}$ là một họ tương thích.

*Tính duy nhất.* Nếu $x$ và $x'$ đều là phần tử dán của họ này, thì với $f \in S$, cả $x \cdot f$ và $x' \cdot f$ đều là phần tử dán của $(x_{f g})_{g \in f^\ast R}$, nên chúng bằng nhau. Khi đó $x = x'$ theo tính duy nhất trên $S$.

*Sự tồn tại.* Với $f \in S$, cho $y_f$ là phần tử dán của $(x_{f g})_{g \in f^\ast R}$. Với mỗi $k$, $y_f \cdot k$ là phần tử dán của họ trên $(f k)^\ast R$, nên $y_f \cdot k = y_{f k}$. Vậy $(y_f)$ là một họ tương thích trên $S$, với một phần tử dán $x$. Cho $g \in R$. Với $k \in g^\ast S$, ta có $(x \cdot g) \cdot k = y_{g k}$. Sàng $(g k)^\ast R$ là cực đại, nên $y_{g k} = x_{g k} = x_g \cdot k$. Vậy $x \cdot g$ và $x_g$ khớp nhau trên $g^\ast S \in L$, và chúng bằng nhau. Vậy $L$ là một tôpô, $J \vee K \subseteq L$, và $F$ là một $(J \vee K)$-bó.
:::

::: solution exr:lawt-glue
1. Theo phần 3 của @prop:lawt-open-closed, giao của hai toán tử là $1_\Omega$, và theo @lem:lawt-meet, bao đóng đối với giao ấy là $\overline{A}^{u \Rightarrow -} \wedge \overline{A}^{u \vee -}$. Vậy giao của hai bao đóng này là $A$. Trong $\mathsf{Sub}(1) = \mathsf{Open}(\mathbb{R})$, bao đóng thứ nhất là $u \Rightarrow A = \operatorname{int}((-\infty, 0] \cup (-1, 1)) = (-\infty, 1)$, và bao đóng thứ hai là $u \cup A = (-1, \infty)$. Giao của chúng là $(-1, 1) = A$.
2. Phép bao hàm của các bó đối với $u \Rightarrow {-}$ có toán tử $u \Rightarrow {-}$ (@thm:lawt-embedding). Vậy theo @lem:lawt-operator-of-morphism, bao đóng của $A \le B$ là tạo ảnh của $\mathbf{o} A$ qua $\eta^{\mathbf{o}}_B$. Do đó nếu $\mathbf{o}$ gửi $A \rightarrowtail B$ đến một đẳng cấu, thì $A$ trù mật trong $B$, và điều tương tự đúng với $\mathbf{c}$. Nếu cả hai hàm tử đều làm như vậy, thì $A = B$ theo phần 1. Bây giờ cho $K \rightarrowtail X \times X$ là cặp hạt nhân của $g$. Cả hai hàm tử đều bảo toàn các giới hạn hữu hạn, nên chúng gửi $K$ đến cặp hạt nhân của một đẳng cấu, tức là đường chéo. Khi đó cả hai gửi $\Delta_X \rightarrowtail K$ đến một đẳng cấu, nên $\Delta_X = K$, và $g$ là một đơn cấu. Bây giờ $g$ là một vật con của $Y$, và cả hai hàm tử gửi nó đến một đẳng cấu. Vậy $g$ là một đẳng cấu.
3. Cho $P$ là kéo lùi, với các phép chiếu $p$ đến $\mathbf{o} X$ và $q$ đến $\mathbf{c} X$. Theo tính tự nhiên của $\eta^{\mathbf{c}}$ tại $\eta^{\mathbf{o}}_X$, có một ánh xạ $g \colon X \to P$ với $p g = \eta^{\mathbf{o}}_X$ và $q g = \eta^{\mathbf{c}}_X$. Ta dùng phần 2. Theo phần 1 của @prop:lawt-open-closed và @thm:lawt-embedding, $\Pi_u$ là một tương đương của $\mathcal{E}/u$ với các bó đối với $u \Rightarrow {-}$. Vậy $\mathbf{o} \cong \Pi_u u^\ast$ (@thm:adj-unique), và $\mathbf{o} F \cong F^u$ với mỗi vật $F$. Cho $F$ là một bó đối với $u \vee {-}$. Các ánh xạ $T \to F^u$ tương ứng với các ánh xạ $T \times u \to F$. Đơn cấu $0 \rightarrowtail T \times u$ trù mật đối với $u \vee {-}$, nên có đúng một ánh xạ như vậy, và $\mathbf{o} F \cong 1$. Vậy $\mathbf{o}$ gửi hình vuông kéo lùi của $P$ đến một kéo lùi trên $1$ trong đó $\mathbf{o} \mathbf{c} X \cong 1$, và $\mathbf{o} p$ là một đẳng cấu. Ánh xạ $\mathbf{o} \eta^{\mathbf{o}}_X$ là một đẳng cấu (@thm:adj-reflective), nên $\mathbf{o} g$ cũng vậy. Tương tự, $\mathbf{c} \eta^{\mathbf{c}}_{\mathbf{o} X}$ là một đẳng cấu, nên kéo lùi $\mathbf{c} q$ của nó cũng vậy. Vì $\mathbf{c} \eta^{\mathbf{c}}_X = \mathbf{c} q \, \mathbf{c} g$ là một đẳng cấu, $\mathbf{c} g$ cũng vậy. Theo phần 2, $g$ là một đẳng cấu.
:::

::: solution exr:lawt-no-map
Cho $\mathcal{O} = \mathsf{Open}(\mathbb{R})$ với tôpô phủ mở $J$; khi đó $\mathsf{Sh}(\mathbb{R}) = \mathsf{Sh}(\mathcal{O}, J)$. Hợp thành của hai phép bao hàm là một phép nhúng $f$ của $\mathcal{E} = \mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R}))$ vào $\mathsf{PSh}(\mathcal{O})$, với $f^\ast = \mathbf{a}_{\neg\neg} \mathbf{a}_J$. Theo @thm:lawt-embedding, $\mathcal{E}$ là $\mathsf{Sh}(\mathcal{O}, K)$ với tôpô $K$ của toán tử của $f$. Một đơn cấu trù mật đối với toán tử của một cấu xạ khi và chỉ khi $f^\ast$ gửi nó đến một đẳng cấu: một chiều là phần 2 của @lem:lawt-operator-of-morphism, và nếu $f^\ast A = f^\ast X$, thì $\overline{A} = \eta_X^{-1}(f_\ast f^\ast X) = X$. Vậy theo @thm:lawt-grothendieck, một sàng $S$ trên $U$ thuộc $K(U)$ khi và chỉ khi $f^\ast$ gửi $S \rightarrowtail \mathsf{y}(U)$ đến một đẳng cấu.

Đặt $W = \bigcup S$. Bao đóng đối với $J$ của $S$ trong $\mathsf{y}(U)$ là sàng của các $V \subseteq W$, tức là bó $\mathsf{y}(W)$. Vậy $\mathbf{a}_J$ gửi $S \rightarrowtail \mathsf{y}(U)$ đến $\mathsf{y}(W) \rightarrowtail \mathsf{y}(U)$. Trong $\mathsf{Sh}(\mathbb{R})$, các vật con của $\mathsf{y}(U)$ là các tập con mở của $U$, và bao đóng đối với $\neg\neg$ của $W$ trong $\mathsf{y}(U)$ là $U \cap \operatorname{int} \overline{W}$. Vậy $S \in K(U)$ khi và chỉ khi $U \subseteq \overline{W}$, tức là khi $\bigcup S$ trù mật trong $U$.

Cho $\mathcal{D} = B$, xem như một tập sắp thứ tự bộ phận con đầy của $\mathcal{O}$. Mỗi tập mở $U$ là hợp của các khoảng mở nằm trong nó, và các khoảng này chính quy, nên $\mathcal{D}$ trù mật đối với $K$. Với $V \in B$ và một sàng $S$ trên $V$ trong $B$, điều kiện $\langle S \rangle \in K(V)$ nghĩa là $V \subseteq \overline{\bigcup S}$, tức là $V \subseteq \operatorname{int} \overline{\bigcup S} = \neg\neg \bigcup S$. Vì $V$ chính quy và chứa $\bigcup S$, điều này nói rằng $V = \neg\neg \bigcup S$, tức là hợp của $S$ trong $B$ (@prop:gtop-regular-elements). Vậy $K_{\mathcal{D}}$ là tôpô hợp của @prop:gtop-join-topology, và @thm:shfs-comparison cho $\mathcal{E} \simeq \mathsf{Sh}(B)$. Đại số $B$ đầy đủ, là đại số Boole và không có nguyên tử nào (@ex:gtop-pointless). Theo @prop:gmor-no-points, $\mathsf{Sh}(B)$ không có điểm nào.
:::

::: solution exr:lawt-orthogonal
(a) Phần chứng minh tính duy nhất trong chứng minh của @thm:lawt-factorization chỉ dùng việc $s$ là một phép toàn ánh và việc $b_\ast$ bảo toàn các kéo lùi. Vậy bao đóng của $A \le X$ đối với $b s$ là $(\eta^b_X)^{-1}(b_\ast b^\ast A)$, và $j_{bs} = j_b$.

(b) Đơn vị của $e a$ tại $X$ là $e_\ast(\eta^a_{e^\ast X}) \, \eta^e_X$. Cho $A \le X$. Ánh xạ $\eta^e_X$ gửi $\overline{A}^e$ vào $e_\ast e^\ast A$, và theo tính tự nhiên của $\eta^a$ tại $e^\ast A \rightarrowtail e^\ast X$, ánh xạ $e_\ast \eta^a_{e^\ast X}$ gửi $e_\ast e^\ast A$ vào $e_\ast a_\ast a^\ast e^\ast A$. Vậy $\overline{A}^e \le \overline{A}^{ea}$, và $j_e \le j_{ea}$.

(c) Một đẳng cấu giữa các cấu xạ giữ nguyên toán tử, nên $j_e \le j_{ea} = j_{bs} = j_b$. Theo @lem:lawt-order, mỗi $j_b$-bó là một $j_e$-bó, và $b_\ast$ nhận giá trị trong các $j_b$-bó (@lem:lawt-operator-of-morphism). Theo @thm:lawt-embedding, $e_\ast$ là một tương đương của $\mathcal{H}$ với các $j_e$-bó. Cho $\psi$ là một tương đương nghịch đảo, và đặt $d_\ast = \psi b_\ast$ và $d^\ast = b^\ast e_\ast$. Khi đó
$$ \mathcal{G}(b^\ast e_\ast H, G) \cong \mathcal{E}(e_\ast H, b_\ast G) \cong \mathcal{E}(e_\ast H, e_\ast \psi b_\ast G) \cong \mathcal{H}(H, \psi b_\ast G) , $$
vì $e_\ast$ đầy đủ và trung thành. Vậy $d^\ast \dashv d_\ast$, và $d^\ast$ bảo toàn các giới hạn hữu hạn, vì $e_\ast$ và $b^\ast$ bảo toàn chúng. Ta có $e_\ast d_\ast \cong b_\ast$, nên $e d \cong b$ theo @thm:adj-unique. Ngoài ra $e_\ast d_\ast s_\ast \cong b_\ast s_\ast \cong e_\ast a_\ast$, và $e_\ast$ đầy đủ và trung thành, nên $d_\ast s_\ast \cong a_\ast$ và $d s \cong a$.
:::

::: solution exr:lawt-lean
Ba trường của `Nucleus` ngoài hàm nói rằng nó bảo toàn các giao, rằng nó lũy đẳng, và rằng $a \le j a$. Hai trường đầu là các quy tắc của @def:lawt-topology. Trường thứ ba đứng ở chỗ của $j \top = \top$. Trên xích $0 < a < 1$, ánh xạ với $0, a \mapsto 0$ và $1 \mapsto 1$ có ba quy tắc của định nghĩa, nhưng $a \not\le j a$. Mathlib viết $\neg a$ là `aᶜ`. Các sự kiện $\neg\neg (a \wedge b) = \neg\neg a \wedge \neg\neg b$, $\neg\neg\neg a = \neg a$ và $a \le \neg\neg a$ là `compl_compl_inf_distrib`, `compl_compl_compl` và `le_compl_compl`. Các phần tử chính quy là các phần tử với `aᶜᶜ = a`. Chúng tôi đã biên dịch tệp này với Mathlib trên máy thử nghiệm của chúng tôi.

```lean
import Mathlib.Order.Nucleus
import Mathlib.Order.Heyting.Regular

/-- Double negation is a nucleus on each Heyting algebra. -/
def doubleNeg (H : Type*) [HeytingAlgebra H] : Nucleus H where
  toFun a := aᶜᶜ
  map_inf' a b := compl_compl_inf_distrib a b
  idempotent' a := le_of_eq (by rw [compl_compl_compl])
  le_apply' _ := le_compl_compl

/-- Its fixed points are the regular elements. -/
theorem doubleNeg_fixed {H : Type*} [HeytingAlgebra H] (a : H) :
    doubleNeg H a = a ↔ Heyting.IsRegular a :=
  Iff.rfl
```
:::
