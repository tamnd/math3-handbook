---
title: "Đổi giai đoạn"
source: content/F10-topos-theory/01-presheaf-categories/09-pshf-change-of-base.md
source_hash: "d8cf386f"
translator: agent
reviewed_by: ""
---

Một đồ thị có một tập các đỉnh. Đây là một hàm tử từ các đồ thị vào các tập hợp, và nó đến từ phép bao hàm của một giai đoạn $V$ vào hai giai đoạn $V$ và $E$. Mục này chỉ ra rằng mỗi hàm tử giữa các phạm trù giai đoạn cho ba hàm tử giữa các thế giới tập biến thiên, mỗi hàm tử liên hợp với hàm tử kế tiếp.

## Các đỉnh của một đồ thị

Cho $U$ đưa một đồ thị $X$ tới tập các đỉnh $X(V)$ của nó. Một tập $S$ cho hai đồ thị có tập đỉnh $S$. Đồ thị rời rạc $D(S)$ không có cạnh nào. Đồ thị đầy đủ $K(S)$ có một cạnh từ $a$ tới $b$ với mỗi cặp $(a, b) \in S \times S$, nên có một khuyên tại mỗi đỉnh. Một ánh xạ đồ thị $D(S) \to X$ cũng chính là một hàm $S \to X(V)$, vì không có cạnh nào phải ánh xạ. Một ánh xạ đồ thị $X \to K(S)$ cũng chính là một hàm $u \colon X(V) \to S$. Cạnh $e$ phải đi tới cạnh $(u(e \cdot s), u(e \cdot t))$, và lựa chọn này đúng là một ánh xạ đồ thị. Vậy
$$ \operatorname{Hom}(D(S), X) \cong \operatorname{Hom}(S, U(X)) , \qquad \operatorname{Hom}(X, K(S)) \cong \operatorname{Hom}(U(X), S) , $$
một cách tự nhiên theo $S$ và $X$. Theo ngôn ngữ của F6, $D \dashv U \dashv K$ (@def:adj-adjunction).

## Ba hàm tử liên hợp

Cho $f \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử giữa các phạm trù nhỏ. Một tiền bó $Q$ trên $\mathcal{D}$ cho tiền bó $f^* Q = Q \circ f^{\mathrm{op}}$ trên $\mathcal{C}$, với $(f^* Q)(c) = Q(fc)$ và $y \cdot g = y \cdot f(g)$. Trong ví dụ trên, $f$ là phép bao hàm của $V$ và $f^* = U$. Ta viết $a$ và $h$ cho các mũi tên của $\mathcal{D}$.

::: theorem thm:pshf-change-of-base (Đổi giai đoạn) {lean="none: Mathlib có các mở rộng Kan của các tiền bó trong CategoryTheory.Functor.KanExtension, và chương này không có liên kết với Lean"}
Cho $f \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử giữa các phạm trù nhỏ. Hàm tử $f^* \colon \mathsf{PSh}(\mathcal{D}) \to \mathsf{PSh}(\mathcal{C})$ có một liên hợp trái $f_!$ và một liên hợp phải $f_*$, vậy $f_! \dashv f^* \dashv f_*$. Với một tiền bó $P$ trên $\mathcal{C}$ và một vật $d$ của $\mathcal{D}$,
$$ f_! P(d) = \Bigl( \coprod_{c} P(c) \times \mathcal{D}(d, fc) \Bigr) \Big/ \sim , \qquad f_* P(d) = \operatorname{Hom}(f^* \mathsf{y}(d), P) . $$
Ở đây $\sim$ là quan hệ tương đương sinh bởi $(x \cdot g, a) \sim (x, f(g) a)$ với $g \colon c' \to c$, $x \in P(c)$ và $a \colon d \to fc'$. Phép hạn chế theo $h \colon d' \to d$ là $[x, a] \cdot h = [x, ah]$ trong $f_! P$ và $\beta \cdot h = \beta \circ f^* \mathsf{y}(h)$ trong $f_* P$.
:::

::: proof
Phép hạn chế của $f_! P$ được định nghĩa tốt, vì $(x \cdot g, ah) \sim (x, f(g) a h)$. Các quy tắc của nó đúng vì phép hợp thành có tính kết hợp. Phép hạn chế của $f_* P$ là phép hợp thành với một ánh xạ, nên nó cũng tuân theo các quy tắc.

Liên hợp trái. Cho $Q$ là một tiền bó trên $\mathcal{D}$. Với một ánh xạ $\gamma \colon f_! P \to Q$, hãy gán $\alpha_c(x) = \gamma_{fc}[x, 1_{fc}]$. Với một ánh xạ $\alpha \colon P \to f^* Q$, hãy gán $\gamma_d[x, a] = \alpha_c(x) \cdot a$. Điều này được định nghĩa tốt, vì tính tự nhiên của $\alpha$ cho
$$ \alpha_{c'}(x \cdot g) \cdot a = \bigl(\alpha_c(x) \cdot f(g)\bigr) \cdot a = \alpha_c(x) \cdot f(g) a . $$
Ngoài ra $\gamma$ giao hoán với phép hạn chế, vì $\gamma_d[x, a] \cdot h = \alpha_c(x) \cdot ah = \gamma_{d'}[x, ah]$. Hai phép gán là ngược của nhau: $\gamma_{fc}[x, 1] \cdot a = \gamma_d([x, 1] \cdot a) = \gamma_d[x, a]$, và $\alpha_c(x) \cdot 1 = \alpha_c(x)$. Ánh xạ $\alpha$ dựng từ $\gamma$ là tự nhiên, vì $[x \cdot g, 1] = [x, f(g)] = [x, 1] \cdot f(g)$.

Liên hợp phải. Một phần tử của $f^* \mathsf{y}(d)$ tại giai đoạn $c$ là một mũi tên $a \colon fc \to d$. Với một ánh xạ $\alpha \colon f^* Q \to P$, hãy gán ánh xạ $\beta$ với
$$ \beta_d(q)_c(a) = \alpha_c(q \cdot a) \qquad \text{với } q \in Q(d) . $$
Với $g \colon c' \to c$ ta được $\beta_d(q)_{c'}(a f(g)) = \alpha_{c'}((q \cdot a) \cdot f(g)) = \alpha_c(q \cdot a) \cdot g$, nên $\beta_d(q)$ là một ánh xạ giữa các tiền bó. Ngoài ra $\beta_{d'}(q \cdot h)_c(a) = \alpha_c(q \cdot ha) = \beta_d(q)_c(ha)$, và điều này nói rằng $\beta$ giao hoán với phép hạn chế. Với một ánh xạ $\beta \colon Q \to f_* P$, hãy gán $\alpha_c(q) = \beta_{fc}(q)_c(1_{fc})$. Tính tự nhiên của $\beta$ cho $\beta_{fc}(q \cdot a) = \beta_d(q) \circ f^* \mathsf{y}(a)$, và do đó
$$ \beta_{fc}(q \cdot a)_c(1_{fc}) = \beta_d(q)_c(a) . $$
Điều này chỉ ra rằng hai phép gán là ngược của nhau. Cùng đẳng thức ấy với $a = f(g)$, cùng với tính tự nhiên của $\beta_{fc}(q)$, chỉ ra rằng $\alpha$ là tự nhiên.

Mỗi song ánh được cho bởi một công thức giao hoán với các ánh xạ $P \to P'$ và $Q \to Q'$. Vậy các song ánh là tự nhiên, và chúng là các phép liên hợp.
:::

Theo @thm:kan-adjoint, $f_!$ và $f_*$ là mở rộng Kan trái và mở rộng Kan phải theo $f^{\mathrm{op}}$. Công thức cho $f_! P(d)$ là đối giới hạn của công thức theo điểm (@thm:kan-pointwise), viết tường minh cho các tập hợp nhờ @prop:lim-set.

::: example ex:pshf-vertices (Lại nói về các đỉnh của một đồ thị)
Cho $i$ là phép bao hàm của phạm trù có một vật $V$ vào $\mathbb{G}$, và cho $S$ là một tập. Không có mũi tên nào $E \to V$, và $1_V$ là mũi tên duy nhất $V \to V$. Vậy $i_! S$ có tập đỉnh $S$ và không có cạnh nào: $i_! S = D(S)$. Với $i_* S$, tiền bó $i^* \mathsf{y}(V)$ là một điểm, và $i^* \mathsf{y}(E)$ là tập $\{s, t\}$. Vậy $i_* S$ có tập đỉnh $S$ và các cạnh $\beta \colon \{s, t\} \to S$, với nguồn $\beta(s)$ và đích $\beta(t)$. Đây là $K(S)$.
:::

## Phần tử toàn cục và thành phần liên thông

Hàm tử đơn giản nhất là $p \colon \mathcal{C} \to 1$, đi vào phạm trù có một vật $\ast$ và chỉ có mũi tên đồng nhất của nó. Một tiền bó trên $1$ là một tập hợp.

::: proposition prop:pshf-global (Tiền bó hằng, phần tử toàn cục, thành phần liên thông) {lean="none: Mathlib có hàm tử hằng và các hàm tử giới hạn và đối giới hạn, nhưng không có ba hàm tử này trong một phát biểu, và chương này không có liên kết với Lean"}
Cho $p \colon \mathcal{C} \to 1$. Khi đó $p^*$ là hàm tử $\Delta$ đưa một tập $S$ tới tiền bó hằng với $\Delta S(c) = S$ và $x \cdot g = x$. Liên hợp phải của nó là $\Gamma(P) = \operatorname{Hom}(1, P)$, tập các phần tử toàn cục. Liên hợp trái của nó là
$$ \pi_0(P) = \Bigl( \coprod_c P(c) \Bigr) \Big/ \sim , $$
trong đó $\sim$ là quan hệ tương đương sinh bởi $x \cdot g \sim x$. Vậy $\pi_0 \dashv \Delta \dashv \Gamma$.
:::

::: proof
Hàm tử $p^*$ là $\Delta$ theo định nghĩa. Tiền bó $p^* \mathsf{y}(\ast)$ có một phần tử tại mỗi giai đoạn, nên nó là $1$, và @thm:pshf-change-of-base cho $p_* P = \operatorname{Hom}(1, P)$. Mỗi tập $1(\ast, p c)$ có một phần tử, nên công thức cho $p_! P$ trở thành công thức cho $\pi_0$.
:::

Với các đồ thị, $\Delta S$ có tập đỉnh $S$ và một khuyên tại mỗi đỉnh. Một phần tử toàn cục là một đỉnh cùng một khuyên, nên $\Gamma(X)$ là tập các khuyên của $X$. Hai phần tử của $X$ tương đương với nhau đối với $\pi_0$ khi có một đường gồm các cạnh nối chúng, theo hướng nào cũng được. Vậy $\pi_0(X)$ là tập các thành phần liên thông của $X$. Với một $G$-tập, $\Gamma$ cho các điểm bất động và $\pi_0$ cho các quỹ đạo. Với xích $[n]$, giai đoạn $n - 1$ là vật cuối, nên $\mathsf{y}(n - 1) = 1$ và $\Gamma(P) = P(n - 1)$, tức ngày đầu tiên. Mỗi phần tử tương đương với hạn chế của nó về giai đoạn $0$. Ánh xạ $x \mapsto x \cdot (0 \to c)$ chỉ ra rằng không có hai phần tử nào của $P(0)$ tương đương với nhau. Vậy $\pi_0(P) = P(0)$, tức ngày cuối cùng.

Các hàm tử này là những ví dụ đầu tiên về ánh xạ giữa các thế giới. Chương 7 lấy $f^* \dashv f_*$ làm mô hình của một cấu xạ hình học.

::: check chk:pshf-change-of-base
1. Với phép bao hàm của $E$ vào $\mathbb{G}$, hãy mô tả $i^* X$ và $i_* S$ với một tập $S$.
2. Hãy tính $\pi_0$, $\Delta$ và $\Gamma$ cho sổ tên của Mục 1.1.
3. Vì sao $\Gamma$ bảo toàn các tích và $\pi_0$ bảo toàn các đối tích? Hãy dùng @thm:adj-preserves-limits.
:::
