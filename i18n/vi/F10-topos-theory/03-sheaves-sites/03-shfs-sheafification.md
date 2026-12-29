---
title: "Bó hóa"
source: content/F10-topos-theory/03-sheaves-sites/03-shfs-sheafification.md
source_hash: "e749c643"
translator: agent
reviewed_by: ""
---

Mục này áp dụng phép dựng cộng hai lần. Kết quả $\mathbf{a} P = P^{++}$ là một bó, và $P \to \mathbf{a} P$ là ánh xạ tốt nhất từ $P$ vào một bó. Sau đó ta tìm các ánh xạ mà $\mathbf{a}$ biến thành đẳng cấu: đó là các ánh xạ đơn ánh địa phương và toàn ánh địa phương.

## Bó liên kết

::: lemma lem:shfs-plus-universal (Các ánh xạ vào một bó phân tích qua phép dựng cộng) {lean="none: Mathlib có điều này dưới tên CategoryTheory.GrothendieckTopology.plusLift, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó và $F$ là một bó trên một site. Với mỗi ánh xạ $\varphi \colon P \to F$ có đúng một ánh xạ $\psi \colon P^+ \to F$ với $\psi \eta_P = \varphi$.
:::

::: proof
Theo @thm:shfs-plus, $\eta_F \colon F \to F^+$ là một đẳng cấu. Đặt $\psi = \eta_F^{-1} \varphi^+$. Theo phần 4 của @lem:shfs-plus-presheaf, $\psi \eta_P = \eta_F^{-1} \varphi^+ \eta_P = \eta_F^{-1} \eta_F \varphi = \varphi$.

Cho $\psi'$ là một ánh xạ thứ hai với $\psi' \eta_P = \varphi$, và cho $z = [S, x] \in P^+(c)$. Với $f \in S$, phần 3 của @lem:shfs-plus-presheaf cho $\psi'(z) \cdot f = \psi'(z \cdot f) = \psi'(\eta_P(x_f)) = \varphi(x_f)$. Điều này cũng đúng với $\psi$. Vậy $\psi(z)$ và $\psi'(z)$ trùng nhau trên sàng phủ $S$, và chúng bằng nhau vì $F$ là tách.
:::

::: theorem thm:shfs-sheafification (Bó hóa) {lean="none: Mathlib có hàm tử này dưới tên CategoryTheory.presheafToSheaf và phép liên hợp của nó dưới tên CategoryTheory.sheafificationAdjunction, và chương này không có liên kết với Lean"}
Cho $(\mathcal{C}, J)$ là một site. Với một tiền bó $P$, đặt $\mathbf{a} P = P^{++}$, và đặt $\eta = \eta_{P^+} \eta_P \colon P \to \mathbf{a} P$.

1. $\mathbf{a} P$ là một bó. Với mỗi bó $F$ và mỗi ánh xạ $\varphi \colon P \to F$ có đúng một ánh xạ $\psi \colon \mathbf{a} P \to F$ với $\psi \eta = \varphi$.
2. $\mathbf{a}$ là một hàm tử $\mathsf{PSh}(\mathcal{C}) \to \mathsf{Sh}(\mathcal{C}, J)$ và là một liên hợp trái của phép bao hàm $i$. Với mỗi bó $F$, đơn vị $F \to \mathbf{a} F$ là một đẳng cấu, nên $\mathsf{Sh}(\mathcal{C}, J)$ là một phạm trù con phản xạ.
3. Giới hạn trong $\mathsf{PSh}(\mathcal{C})$ của một biểu đồ các bó là một bó.
4. $\mathbf{a}$ bảo toàn các giới hạn hữu hạn.
:::

Bó $\mathbf{a} P$ là **bó liên kết** của $P$, và $\mathbf{a}$ là *phép bó hóa*. F6 dựng bó liên kết của một tiền bó trên một không gian bằng các mầm (@thm:shv-sheafification). Trên các tập mở của một không gian, cả hai phép dựng đều có tính chất của phần 1, nên chúng trùng nhau sai khác một đẳng cấu duy nhất.

::: proof
Kế hoạch là suy ra phần 1 từ hai bước cộng và phần 2 từ các mũi tên phổ dụng. Với phần 4, $P \mapsto P^+$ bảo toàn các giới hạn hữu hạn, vì $P^+(c)$ là một đối giới hạn lọc.

1. Theo @thm:shfs-plus, $P^+$ là tách, nên $P^{++}$ là một bó. Cho $\varphi \colon P \to F$. Theo @lem:shfs-plus-universal có đúng một $\varphi_1 \colon P^+ \to F$ với $\varphi_1 \eta_P = \varphi$, và đúng một $\psi \colon P^{++} \to F$ với $\psi \eta_{P^+} = \varphi_1$. Khi đó $\psi \eta = \varphi$. Nếu $\psi' \eta = \varphi$, thì $\psi' \eta_{P^+}$ là một ánh xạ $\varphi_1'$ với $\varphi_1' \eta_P = \varphi$. Vậy $\varphi_1' = \varphi_1$, và do đó $\psi' = \psi$.

2. Phần 1 nói rằng $\eta \colon P \to i \mathbf{a} P$ là một mũi tên phổ dụng từ $P$ tới $i$. Theo @thm:adj-universal-arrows, $P \mapsto \mathbf{a} P$ mở rộng theo đúng một cách thành một hàm tử liên hợp trái với $i$, với đơn vị $\eta$. Với một bó $F$, các ánh xạ $\eta_F$ và $\eta_{F^+}$ là các đẳng cấu theo @thm:shfs-plus, vì $F^+ \cong F$ là một bó. Vì $i$ là đầy đủ và trung thành, phạm trù con này là phản xạ (@def:adj-reflective).

3. Cho $D$ là một biểu đồ các bó $F_k$, và cho $L$ là giới hạn của nó trong $\mathsf{PSh}(\mathcal{C})$. Giới hạn này được tạo tại mỗi giai đoạn (@thm:lim-pointwise), nên ta có thể lấy $L(d)$ là tập các bộ tương thích $(u_k)_k$ với $u_k \in F_k(d)$ (@prop:lim-set). Cho $S$ phủ $c$. Một họ $(x_f)_{f \in S}$ cho $L$ là một bộ các họ $x^k$ cho các $F_k$. Họ này là tương thích khi và chỉ khi mỗi $x^k$ là tương thích. Vậy
$$ \operatorname{Match}(S, L) \cong \lim_k \operatorname{Match}(S, F_k) , $$
và song ánh này là tự nhiên theo $S$ và theo biểu đồ. Mỗi phép hạn chế $F_k(c) \to \operatorname{Match}(S, F_k)$ là một song ánh, và giới hạn của chúng là phép hạn chế $L(c) \to \operatorname{Match}(S, L)$. Vậy $L$ là một bó.

4. Cho $D \colon K \to \mathsf{PSh}(\mathcal{C})$ là một biểu đồ hữu hạn với giới hạn $L$. Công thức hiển thị trong phần 3 đúng với mọi tiền bó, với cùng chứng minh. Vậy tại mỗi giai đoạn $c$,
$$ \begin{aligned} L^+(c) &= \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, L) \cong \operatorname*{colim}_{S \in J(c)} \lim_{k \in K} \operatorname{Match}(S, D_k) \\ &\to \lim_{k \in K} \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, D_k) = \lim_{k \in K} D_k^+(c) . \end{aligned} $$
Mũi tên này là ánh xạ so sánh của @thm:lim-filtered-commute. Nó là một song ánh, vì $J(c)$ là nhỏ và lọc, và $K$ là hữu hạn. Nó là thành phần tại $c$ của ánh xạ chính tắc $L^+ \to \lim_k D_k^+$, nên ánh xạ này là một đẳng cấu (@thm:fnt-componentwise-iso). Do đó $(-)^+$ và $(-)^{++}$ bảo toàn các giới hạn hữu hạn. Theo phần 3, giới hạn của các bó $\mathbf{a} D_k$ trong $\mathsf{PSh}(\mathcal{C})$ là một bó, nên nó cũng là giới hạn của chúng trong phạm trù con đầy $\mathsf{Sh}(\mathcal{C}, J)$.
:::

Phần 4 dùng tính nhỏ của site cho đối giới hạn và cho @thm:lim-filtered-commute. Nó cần các giới hạn là hữu hạn: @exr:shfs-products chỉ ra rằng $\mathbf{a}$ không bảo toàn các tích vô hạn.

::: example ex:shfs-five (Một tập sắp thứ tự bộ phận có năm giai đoạn)
Cho $\mathcal{C}$ là tập sắp thứ tự bộ phận với các phần tử $y < d < x_1, x_2 < c$, trong đó $x_1$ và $x_2$ không so sánh được. Cho nó tôpô $J_X$ của @thm:gtop-finite-poset với $X = \{y, x_1, x_2\}$: một sàng trên $p$ phủ nếu nó chứa $X \cap {\downarrow} p$. Vậy các sàng phủ khác các sàng cực đại là $\{y\}$ trên $d$ và $\{y, d, x_1, x_2\}$ trên $c$.

Cho $P(y)$ có một phần tử và cho các giai đoạn khác có hai phần tử, $0$ và $1$, với các ánh xạ đồng nhất giữa $d$, $x_1$, $x_2$ và $c$. Sàng phủ nhỏ nhất tại $d$ là $\{y\}$, và $P(y)$ có một phần tử, nên $P^+(d)$ có một phần tử. Một họ trên $M_c = \{y, d, x_1, x_2\}$ có $x_{x_1} = x_d = x_{x_2}$. Vậy $P^+(c)$ có hai phần tử. Ở bước thứ hai, $P^+(d)$ có một phần tử, nên một họ cho $P^+$ trên $M_c$ là một cặp giá trị tùy ý tại $x_1$ và $x_2$. @fig:shfs-two-steps chỉ ra ba tiền bó.

Giai đoạn $d$ đóng vai trò của tập rỗng trong @ex:shfs-two-points: hai phần tử của nó trùng nhau trên $\{y\}$, và lỗi này che đi các lát cắt còn thiếu tại $c$. Vậy cần hai bước ngay cả khi không có sàng phủ rỗng.
:::

::: figure fig:shfs-two-steps {fig=f10-shfs-two-steps width=0.95}
Tiền bó của @ex:shfs-five trên tập sắp thứ tự bộ phận $y < d < x_1, x_2 < c$, với số phần tử tại mỗi giai đoạn. Bên trái: $P$, với các kích thước $1, 2, 2, 2, 2$ tại $y, d, x_1, x_2, c$. Ở giữa: $P^+$, trong đó hai phần tử tại $d$ trở thành một. Bên phải: $P^{++}$, trong đó $c$ có bốn phần tử, mỗi phần tử ứng với một cặp giá trị tại $x_1$ và $x_2$. Các giai đoạn của $X$ được tô màu. Chương trình tính các kích thước từ các họ trên các sàng phủ.
:::

::: example ex:shfs-graphs (Bó liên kết của một đồ thị)
Cho $G$ là đồ thị với các đỉnh $u$ và $v$ và ba cạnh $u \to v$, $u \to v$ và $v \to v$. Nó là một tiền bó trên phạm trù $\mathbb{G}$ của Mục 2.6, với các kích thước $(2, 3)$ tại $(V, E)$. Gói chương trình tính $\mathbf{a} G$ cho bốn tôpô của bảng ở mục đó.

1. *Tôpô 1.* Mỗi đồ thị là một bó, và $\mathbf{a} G = G$, với các kích thước $(2, 3)$.
2. *Tôpô 2.* Một bó có một cạnh cho mỗi cặp đỉnh. $G^+(V) = G(V)$, và $G^+(E)$ là tập các cặp đỉnh, vì sàng phủ nhỏ nhất trên $E$ là $\{s, t\}$. Vậy $\mathbf{a} G$ có các đỉnh $u$ và $v$ và bốn cạnh $u \to u$, $u \to v$, $v \to u$ và $v \to v$. Một bước gộp hai cạnh từ $u$ tới $v$ và thêm hai cạnh.
3. *Tôpô 3.* Sàng rỗng phủ $V$, và chỉ sàng cực đại phủ $E$. Vậy $\mathbf{a} G$ là một đỉnh với ba khuyên, với các kích thước $(1, 3)$.
4. *Tôpô 4.* Mọi sàng đều phủ, và $\mathbf{a} G$ là đồ thị có một đỉnh và một khuyên.
:::

## Các đẳng cấu địa phương

::: definition def:shfs-local (Ánh xạ đơn ánh địa phương và ánh xạ toàn ánh địa phương) {lean="none: Mathlib có các khái niệm này dưới tên CategoryTheory.Presheaf.IsLocallyInjective và CategoryTheory.Presheaf.IsLocallySurjective, và chương này không có liên kết với Lean"}
Cho $\varphi \colon P \to Q$ là một ánh xạ tiền bó trên một site $(\mathcal{C}, J)$.

1. $\varphi$ là **toàn ánh địa phương** nếu với mỗi $c$ và mỗi $y \in Q(c)$, sàng $\{ f \colon y \cdot f \in \varphi(P) \}$ phủ $c$.
2. $\varphi$ là *đơn ánh địa phương* nếu với mỗi $c$ và mọi $x, x' \in P(c)$ với $\varphi(x) = \varphi(x')$, sàng $\{ f \colon x \cdot f = x' \cdot f \}$ phủ $c$.
:::

Cả hai tập đều là sàng, vì $y \cdot f = \varphi(x)$ cho $y \cdot fg = \varphi(x \cdot g)$, và $x \cdot f = x' \cdot f$ cho $x \cdot fg = x' \cdot fg$. Một ánh xạ toàn ánh, hoặc đơn ánh, tại mỗi giai đoạn là toàn ánh địa phương, hoặc đơn ánh địa phương.

::: lemma lem:shfs-unit-local (Đơn vị là song ánh địa phương) {lean="none: Mathlib có phần 2 dưới dạng các thể hiện cho CategoryTheory.toSheafify trong tệp Sites/LocallyBijective, và chương này không có liên kết với Lean"}
1. Nếu $\varphi \colon P \to Q$ và $\psi \colon Q \to R$ là đơn ánh địa phương và toàn ánh địa phương, thì $\psi \varphi$ cũng vậy.
2. Với mỗi tiền bó $P$, các ánh xạ $\eta_P \colon P \to P^+$ và $\eta \colon P \to \mathbf{a} P$ là đơn ánh địa phương và toàn ánh địa phương.
:::

::: proof
1. Cho $z \in R(c)$. Sàng $S = \{ f \colon z \cdot f \in \psi(Q) \}$ phủ $c$. Với $f \in S$, chọn $y_f$ với $\psi(y_f) = z \cdot f$. Sàng $T_f = \{ g \colon y_f \cdot g \in \varphi(P) \}$ phủ. Với $g \in T_f$ ta có $z \cdot fg = \psi(y_f \cdot g) \in \psi \varphi(P)$. Sàng $\{ fg : f \in S, \ g \in T_f \}$ phủ theo @prop:gtop-saturation, nên $\psi \varphi$ là toàn ánh địa phương.

Cho $\psi \varphi(x) = \psi \varphi(x')$. Vì $\psi$ là đơn ánh địa phương, $S = \{ f \colon \varphi(x) \cdot f = \varphi(x') \cdot f \}$ phủ. Với $f \in S$ ta có $\varphi(x \cdot f) = \varphi(x' \cdot f)$, nên $T_f = \{ g \colon x \cdot fg = x' \cdot fg \}$ phủ. Như trên, $\{ h \colon x \cdot h = x' \cdot h \}$ phủ $c$.

2. Theo phần 2 của @lem:shfs-plus-presheaf, $\eta_P(x) = \eta_P(x')$ khi và chỉ khi các họ $(x \cdot f)_f$ và $(x' \cdot f)_f$ trùng nhau trên một sàng phủ. Vậy $\eta_P$ là đơn ánh địa phương. Với $z = [S, x]$ và $f \in S$, phần 3 cho $z \cdot f = \eta_P(x_f)$. Vậy sàng các $f$ với $z \cdot f$ nằm trong ảnh chứa $S$, và nó phủ. Phần 1 áp dụng cho $\eta = \eta_{P^+} \eta_P$.
:::

::: lemma lem:shfs-local-bijection (Ánh xạ song ánh địa phương và bó) {lean="none: Mathlib có một dạng của điều này trong tệp Sites/LocallyBijective, và chương này không có liên kết với Lean"}
Cho $\varphi \colon P \to Q$ là đơn ánh địa phương và toàn ánh địa phương, và cho $F$ là một bó. Khi đó mỗi ánh xạ $\gamma \colon P \to F$ bằng $\alpha \varphi$ với đúng một ánh xạ $\alpha \colon Q \to F$.
:::

::: proof
Với $y \in Q(c)$, cho $S_y = \{ f \colon y \cdot f \in \varphi(P) \}$, sàng này phủ $c$.

*Tính duy nhất.* Cho $\alpha \varphi = \beta \varphi$. Với $f \in S_y$, viết $y \cdot f = \varphi(x)$. Khi đó $\alpha(y) \cdot f = \alpha \varphi(x) = \beta \varphi(x) = \beta(y) \cdot f$. Vì $F$ là tách, $\alpha(y) = \beta(y)$.

*Sự tồn tại.* Trước hết, $\varphi(x) = \varphi(x')$ kéo theo $\gamma(x) = \gamma(x')$: khi đó $x$ và $x'$ trùng nhau trên một sàng phủ, nên $\gamma(x)$ và $\gamma(x')$ cũng vậy, và $F$ là tách. Bây giờ cho $y \in Q(c)$. Với $f \in S_y$, đặt $z_f = \gamma(x)$ với một $x$ tùy ý thỏa mãn $\varphi(x) = y \cdot f$. Giá trị này không phụ thuộc vào $x$ theo bước thứ nhất. Nếu $\varphi(x) = y \cdot f$, thì $\varphi(x \cdot g) = y \cdot fg$, nên $z_f \cdot g = \gamma(x \cdot g) = z_{fg}$. Vậy $(z_f)$ là một họ tương thích trên $S_y$. Cho $\alpha(y)$ là phần tử dán của nó.

Với $h \colon d \to c$, sàng $h^* S_y$ phủ $d$ và nằm trong $S_{y \cdot h}$. Với $g \in h^* S_y$, cả $\alpha(y) \cdot h \cdot g$ lẫn $\alpha(y \cdot h) \cdot g$ đều bằng $\gamma(x)$ với một $x$ thỏa mãn $\varphi(x) = y \cdot hg$. Vậy $\alpha(y) \cdot h = \alpha(y \cdot h)$, và $\alpha$ là một ánh xạ. Nếu $y = \varphi(x)$, thì $1_c \in S_y$ và $\alpha(y) = z_{1_c} = \gamma(x)$. Vậy $\alpha \varphi = \gamma$.
:::

::: proposition prop:shfs-local-iso (Các ánh xạ mà phép bó hóa biến thành đẳng cấu) {lean="none: Mathlib có các sự kiện liên quan, isLocallyInjective_presheafToSheaf_map_iff và isLocallySurjective_presheafToSheaf_map_iff, trong tệp Sites/LocallyBijective, và chương này không có liên kết với Lean"}
Cho $\varphi \colon P \to Q$ là một ánh xạ tiền bó trên một site $(\mathcal{C}, J)$.

1. $\mathbf{a} \varphi$ là một đẳng cấu khi và chỉ khi $\varphi$ là đơn ánh địa phương và toàn ánh địa phương.
2. Một sàng $S$ trên $c$ phủ $c$ khi và chỉ khi $\mathbf{a}$ biến phép bao hàm $S \to \mathsf{y}(c)$ thành một đẳng cấu.
:::

::: proof
1. Đơn vị là tự nhiên, nên $\eta_Q \varphi = \mathbf{a} \varphi \, \eta_P$.

Cho $\varphi$ là đơn ánh địa phương và toàn ánh địa phương, khi đó $\eta_Q \varphi$ cũng vậy (@lem:shfs-unit-local). Theo @lem:shfs-local-bijection với $F = \mathbf{a} P$, có một ánh xạ $\beta \colon \mathbf{a} Q \to \mathbf{a} P$ với $\beta \eta_Q \varphi = \eta_P$. Khi đó $\beta \, \mathbf{a} \varphi \, \eta_P = \beta \eta_Q \varphi = \eta_P$, nên $\beta \, \mathbf{a} \varphi = 1$ theo tính duy nhất trong @thm:shfs-sheafification. Ngoài ra $\mathbf{a} \varphi \, \beta \, \eta_Q \varphi = \mathbf{a} \varphi \, \eta_P = \eta_Q \varphi$, giống như với ánh xạ đồng nhất của $\mathbf{a} Q$. Vậy $\mathbf{a} \varphi \, \beta = 1$ theo tính duy nhất trong @lem:shfs-local-bijection với $F = \mathbf{a} Q$.

Ngược lại, cho $\mathbf{a} \varphi$ là một đẳng cấu. Khi đó $\eta_Q \varphi = \mathbf{a} \varphi \, \eta_P$ là đơn ánh địa phương và toàn ánh địa phương, vì $\eta_P$ là như vậy. Nếu $\varphi(x) = \varphi(x')$, thì $\eta_Q \varphi(x) = \eta_Q \varphi(x')$, nên $x$ và $x'$ trùng nhau trên một sàng phủ. Cho $y \in Q(c)$. Sàng $S$ gồm các $f$ sao cho $\eta_Q(y) \cdot f = \eta_Q \varphi(x_f)$ với một $x_f$ nào đó, và sàng này phủ $c$. Với $f \in S$ ta có $\eta_Q(y \cdot f) = \eta_Q(\varphi(x_f))$. Vì $\eta_Q$ là đơn ánh địa phương, $T_f = \{ g \colon y \cdot fg = \varphi(x_f \cdot g) \}$ phủ. Vậy $\{ fg : f \in S, \ g \in T_f \}$ phủ, và $y \cdot h \in \varphi(P)$ với mỗi $h$ trong sàng ấy. Do đó $\varphi$ là toàn ánh địa phương.

2. Phép bao hàm là đơn ánh tại mỗi giai đoạn. Một phần tử của $\mathsf{y}(c)(d)$ là một mũi tên $g \colon d \to c$, và $g \cdot h = gh$ nằm trong $S$ khi và chỉ khi $h \in g^* S$. Vậy phép bao hàm là toàn ánh địa phương khi và chỉ khi $g^* S$ phủ với mỗi $g$, tức là, theo tính ổn định và trường hợp $g = 1_c$, khi và chỉ khi $S$ phủ. Phần 1 kết thúc chứng minh.
:::

Phần 2 nói rằng các bó xác định tôpô. Theo phần 1 của @thm:shfs-sheafification và @prop:gtop-matching-map, $\mathbf{a}$ biến $S \to \mathsf{y}(c)$ thành đẳng cấu khi và chỉ khi mỗi bó là một bó đối với $S$. Vậy hai tôpô có cùng các bó thì bằng nhau.

::: check chk:shfs-sheafification
1. Giả sử mọi sàng đều phủ. $\mathbf{a} P$ là gì?
2. Trong @ex:shfs-graphs, tìm một ánh xạ đồ thị là đơn ánh địa phương và toàn ánh địa phương đối với tôpô 2 nhưng không là một đẳng cấu.
3. Phép bao hàm của các hàm bị chặn $B$ vào các hàm liên tục $C$ trên đường thẳng có là toàn ánh địa phương không? $\mathbf{a} B$ là gì?
4. Vì sao chứng minh của @lem:shfs-local-bijection cần $F$ là tách ở bước chứng minh sự tồn tại?
:::
