---
title: "Phủ và tác động"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/02-hfib-coverings.md
source_hash: "060ec09c"
translator: agent
reviewed_by: ""
---

Trong @ex:scir-double của Chương 8, một họ trên $S^1$ có thớ $\mathbf{2}$, và phép vận chuyển dọc theo $\mathrm{loop}$ đổi chỗ hai điểm. Họ này được xác định bởi hai dữ liệu: thớ trên $\mathrm{base}$, và việc vòng làm gì với thớ đó. Trong mục này, ta chỉ ra điều tương tự cho mỗi họ tập hợp trên một kiểu $A$ là $0$-liên thông và có điểm gốc. Thớ trên điểm gốc là một tập hợp, và mỗi vòng tác động lên nó bằng phép vận chuyển. Ngược lại, một tập hợp có tác động của $\pi_1(A)$ cho một họ tập hợp trên $A$.

## Phủ và tác động

Nhắc lại từ @thm:ntyp-type-of-types rằng $\mathcal{U}_i^{\leq 0} := \sum_{X : \mathcal{U}_i} \mathrm{isSet}(X)$ là kiểu của các tập hợp trong $\mathcal{U}_i$. Ta viết $X$ cho một phần tử $(X, \sigma)$.

::: definition def:hfib-covering (Phủ của một kiểu) {lean="none: Lean's types are sets up to the proof irrelevant equality of Prop, so a family of sets over a higher type has no counterpart there"}
Cho $A : \mathcal{U}_i$. Một **phủ của một kiểu** $A$ là một họ tập hợp $P : A \to \mathcal{U}_i^{\leq 0}$. Kiểu của các phủ của $A$ là $\mathrm{Cov}(A) := (A \to \mathcal{U}_i^{\leq 0})$, một kiểu của $\mathcal{U}_{i+1}$. Một ánh xạ giữa các phủ $P \to P'$ là một họ $h : \prod_{a : A} (P(a) \to P'(a))$.
:::

Trong G5, một phủ là một ánh xạ $p : \tilde X \to X$ với một điều kiện địa phương (@def:covr-covering). Ở đây ta không cần điều kiện nào: không gian toàn phần $\sum_{a : A} P(a)$ với phép chiếu thứ nhất đóng vai trò của $p$, và các thớ là tập hợp.

Cho $G$ là một nhóm trong $\mathcal{U}_i$, nghĩa là một tập hợp với một phép nhân, một phần tử đơn vị và các nghịch đảo thỏa mãn các luật của nhóm. Một $G$-tập là một tập hợp $X : \mathcal{U}_i$ với một tác động $m : G \to X \to X$ theo nghĩa của @def:act-action của A3. Ta viết $g \cdot x := m(g, x)$, và các luật là $1 \cdot x = x$ và $(gh) \cdot x = g \cdot (h \cdot x)$. Kiểu của các $G$-tập là
$$ \mathrm{Act}(G) := \sum_{X : \mathcal{U}_i} \mathrm{isSet}(X) \times \sum_{m : G \to X \to X} L(X, m), $$
trong đó $L(X, m)$ là tích của hai luật trên mọi $g, h : G$ và $x : X$. Mỗi $L(X, m)$ là một mệnh đề, theo các phần 4 và 3 của @thm:ntyp-closure, vì $X$ là một tập hợp. Một ánh xạ $e : X \to Y$ giữa các $G$-tập là đẳng biến nếu $e(g \cdot x) = g \cdot e(x)$ với mọi $g$ và $x$.

Bổ đề tiếp theo mô tả các đường trong $\mathrm{Act}(G)$. Ta phát biểu nó cho mỗi kiểu $G$ và mỗi họ mệnh đề $L$, vì @sec:hfib-universal dùng nó với $G := \mathbf{1}$.

::: lemma lem:hfib-action-paths (Các đường giữa các tập hợp có cấu trúc) {lean="none: univalence is false in Lean, so this description of paths in a type of structures has no counterpart there"}
Cho $G : \mathcal{U}_i$, và cho $L(X, m)$ là một mệnh đề với mỗi $X : \mathcal{U}_i$ và $m : G \to X \to X$. Định nghĩa $\mathrm{Act}(G)$ với $L$ này như trên. Với $\mathbf{X} \equiv (X, \sigma, m, l)$ và $\mathbf{Y} \equiv (Y, \sigma', n, l')$ trong $\mathrm{Act}(G)$, có một tương đương
$$ (\mathbf{X} = \mathbf{Y}) \ \simeq \ \sum_{e : X \simeq Y} \ \prod_{g : G} \prod_{x : X} e(m(g, x)) = n(g, e(x)) $$
đưa $\mathrm{refl}$ tới $(\mathrm{id}, \lambda g.\, \lambda x.\, \mathrm{refl})$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$ và tính ngoại diên của hàm.
:::

::: proof
Gọi vế phải là $\mathrm{Eq}(\mathbf{X}, \mathbf{Y})$. Theo quy nạp đường có gốc, có một ánh xạ $(\mathbf{X} = \mathbf{Y}) \to \mathrm{Eq}(\mathbf{X}, \mathbf{Y})$ đưa $\mathrm{refl}$ tới $(\mathrm{id}, \lambda g.\, \lambda x.\, \mathrm{refl})$. Theo @thm:eqvt-fundamental-identity, chỉ cần chỉ ra rằng $T := \sum_{\mathbf{Y}} \mathrm{Eq}(\mathbf{X}, \mathbf{Y})$ co rút được. Sắp xếp lại các thành phần của $T$:
$$ T \ \simeq \ \sum_{(Y, e) : \sum_{Y} (X \simeq Y)} \ \sum_{\sigma' : \mathrm{isSet}(Y)} \ \sum_{n} \ L(Y, n) \times \prod_{g, x} e(m(g, x)) = n(g, e(x)) . $$
Đáy $\sum_{Y : \mathcal{U}_i} (X \simeq Y)$ co rút được với tâm $(X, \mathrm{id})$, theo @lem:uafe-equivalences-contractible. Vậy phần 1 của @lem:hits-contract-base cho
$$ T \ \simeq \ \mathrm{isSet}(X) \times \sum_{n : G \to X \to X} L(X, n) \times \prod_{g, x} m(g, x) = n(g, x) . $$
Theo tính ngoại diên của hàm, $\prod_{g, x} (m(g, x) = n(g, x))$ tương đương với $\prod_{g} (m(g) = n(g))$. Vậy phần 2 của @lem:hits-contract-base, với $E := G$, chỉ ra rằng kiểu của các cặp gồm $n$ và đồng luân này co rút được, với tâm $(m, \mathrm{refl})$. Áp dụng phần 1 của chính bổ đề đó một lần nữa, ta được $T \simeq \mathrm{isSet}(X) \times L(X, m)$. Cả hai nhân tử đều là mệnh đề (@lem:ntyp-isprop-prop) và có các phần tử $\sigma$ và $l$, nên $T$ co rút được.
:::

## Sự phân loại

Cho $A : \mathcal{U}_i$ là một kiểu $0$-liên thông với một điểm $a_0$, và đặt $G := \pi_1(A, a_0) \equiv \lVert a_0 = a_0 \rVert_0$, một nhóm theo phần 1 của @prop:scir-groups. Phép nhân của nó là $\lvert p \rvert_0 \cdot \lvert q \rvert_0 = \lvert p \bullet q \rvert_0$ và phần tử đơn vị của nó là $1 := \lvert \mathrm{refl}_{a_0} \rvert_0$.

Phép vận chuyển cho một tác động của các vòng lên thớ, nhưng là từ bên phải. Phần 1 của @prop:pths-transport-laws nói rằng vận chuyển dọc theo $p \bullet q$ là vận chuyển dọc theo $p$ trước rồi dọc theo $q$ sau. Ta muốn một tác động trái, nên ta vận chuyển dọc theo vòng nghịch đảo. Ta chọn quy ước này một lần, ở đây, cho cả chương.

Để đi ngược từ một tác động về một họ, ta cần một thớ trên mỗi $a : A$. Một điểm của thớ trên $a$ phải là một điểm $x$ của $X$ cùng với một cách $s$ để đi từ $a_0$ tới $a$. Hai cặp như thế cho cùng một điểm khi vòng tạo bởi hai cách đi của chúng đưa điểm này tới điểm kia. Với $s, t : \lVert a_0 = a \rVert_0$, định nghĩa $c(s, t) : G$ nhờ đệ quy trên phép chặt cụt, đi vào tập hợp $G$, với
$$ c(\lvert p \rvert_0, \lvert q \rvert_0) := \lvert q \bullet p^{-1} \rvert_0 . $$

::: theorem thm:hfib-coverings (Phân loại các phủ) {lean="none: Mathlib has covering maps of spaces as IsCoveringMap but no classification; univalence is false in Lean, so families of types have no such description there"}
Cho $A : \mathcal{U}_i$ là một kiểu $0$-liên thông, cho $a_0 : A$ và $G := \pi_1(A, a_0)$.

1. Với một phủ $P$ của $A$, quy tắc $\lvert p \rvert_0 \cdot x := \mathrm{transport}^P(p^{-1}, x)$ là một tác động của $G$ lên $P(a_0)$. Gọi $\Phi(P) : \mathrm{Act}(G)$ là $P(a_0)$ với tác động này.
2. Với một $G$-tập $X$ và $a : A$, đặt $R_a((x, s), (y, t)) := (y = c(s, t) \cdot x)$, và đặt
$$ \Psi(X)(a) := \bigl(X \times \lVert a_0 = a \rVert_0\bigr) / R_a . $$
3. Ánh xạ $\Phi : \mathrm{Cov}(A) \to \mathrm{Act}(G)$ là một tương đương, và $\Psi$ là một nghịch đảo của nó.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm.
:::

::: proof
Kế hoạch của chứng minh có năm bước. Các bước 1 và 2 chỉ ra rằng $\Phi$ và $\Psi$ được xác định tốt. Bước 3 tính phép vận chuyển trong $\Psi(X)$. Bước 4 cho một đường $\Phi(\Psi(X)) = X$ nhờ @lem:hfib-action-paths. Bước 5 cho một đường $\Psi(\Phi(P)) = P$: ta dựng một ánh xạ giữa các phủ, kiểm tra rằng nó là một tương đương trên $a_0$, rồi dùng giả thiết $A$ là $0$-liên thông.

Bước 1. Ánh xạ $p \mapsto \mathrm{transport}^P(p^{-1}, -)$ đi từ $a_0 = a_0$ tới $P(a_0) \to P(a_0)$, một tập hợp theo phần 4 của @thm:ntyp-closure. Vậy đệ quy trên phép chặt cụt (@def:trnc-n) định nghĩa tác động, với $\lvert p \rvert_0 \cdot x \equiv \mathrm{transport}^P(p^{-1}, x)$. Luật đơn vị đúng theo một phán đoán, vì $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. Với luật của phép nhân, các luật nghịch đảo và phần 1 của @prop:pths-transport-laws cho
$$ \mathrm{transport}^P\bigl((p \bullet q)^{-1}, x\bigr) = \mathrm{transport}^P\bigl(p^{-1}, \mathrm{transport}^P(q^{-1}, x)\bigr) . $$
Một luật cho mọi phần tử của $G$ là một mệnh đề, nên chỉ cần xét trường hợp $g \equiv \lvert p \rvert_0$, $h \equiv \lvert q \rvert_0$, theo quy tắc quy nạp của @def:trnc-n.

Bước 2. Mỗi $R_a(-, -)$ là một mệnh đề, vì $X$ là một tập hợp. Vậy $\Psi(X)(a)$ là một thương tập hợp theo nghĩa của @def:trnc-quotient, và là một tập hợp. Ở đây quan hệ $R_a$ không nhất thiết phải là một quan hệ tương đương.

Bước 3. Đặt $Q := \Psi(X)$. Với $r : a = b$, $x : X$ và $p : a_0 = a$, có một đường
$$ \mathrm{transport}^Q\bigl(r, [(x, \lvert p \rvert_0)]\bigr) = [(x, \lvert p \bullet r \rvert_0)] . $$ {#eq:hfib-transport-quotient}
Ta dùng quy nạp đường có gốc theo $r$. Với $r \equiv \mathrm{refl}_a$, cả hai vế đều là $[(x, \lvert p \rvert_0)]$, vì $p \bullet \mathrm{refl} \equiv p$.

Bước 4. Trên $a_0$, ta có $c(s, t) = t \cdot s^{-1}$ trong $G$, trước hết với $s \equiv \lvert p \rvert_0$ và $t \equiv \lvert q \rvert_0$, rồi với mọi $s, t$ nhờ quy nạp trên phép chặt cụt. Định nghĩa $u : X \to Q(a_0)$ bởi $u(x) := [(x, 1)]$. Định nghĩa $v : Q(a_0) \to X$ bởi $v([(x, s)]) := s^{-1} \cdot x$, nhờ phần 2 của @prop:trnc-quotient-induction. Quy tắc này tôn trọng $R_{a_0}$: nếu $y = (t s^{-1}) \cdot x$ thì $t^{-1} \cdot y = s^{-1} \cdot x$. Bây giờ $v(u(x)) = 1 \cdot x = x$. Ngoài ra $u(v([(x, s)])) = [(s^{-1} \cdot x, 1)]$, và đó là $[(x, s)]$ theo đường $q$ của @def:trnc-quotient, vì $s^{-1} \cdot x = (1 \cdot s^{-1}) \cdot x$ là một phần tử của $R_{a_0}((x, s), (s^{-1} \cdot x, 1))$. Khẳng định $u(v(z)) = z$ là một mệnh đề, nên phần 1 của @prop:trnc-quotient-induction cho nó với mọi $z$. Vậy $u$ là một tương đương. Nó đẳng biến: với $g \equiv \lvert p \rvert_0$, @eq:hfib-transport-quotient cho
$$ g \cdot u(x) \equiv \mathrm{transport}^Q\bigl(p^{-1}, [(x, 1)]\bigr) = [(x, \lvert \mathrm{refl} \bullet p^{-1} \rvert_0)] = [(x, g^{-1})] , $$
và $[(x, g^{-1})] = [(g \cdot x, 1)] \equiv u(g \cdot x)$, vì $g \cdot x = (1 \cdot (g^{-1})^{-1}) \cdot x$. Quy nạp trên phép chặt cụt theo $g$ cho khẳng định với mọi $g$. Vậy @lem:hfib-action-paths cho một đường $\Phi(\Psi(X)) = X$.

Bước 5. Cho $P$ là một phủ, $X := \Phi(P)$ và $Q := \Psi(X)$. Với $a : A$, định nghĩa $\tau_a : Q(a) \to P(a)$ bởi $\tau_a([(x, \lvert p \rvert_0)]) := \mathrm{transport}^P(p, x)$. Ánh xạ này được xác định tốt: $P(a)$ là một tập hợp, và nếu $y = \lvert q \bullet p^{-1} \rvert_0 \cdot x$ thì $y = \mathrm{transport}^P(p \bullet q^{-1}, x)$ theo các luật nghịch đảo. Vậy phần 1 của @prop:pths-transport-laws cho
$$ \mathrm{transport}^P(q, y) = \mathrm{transport}^P(p \bullet q^{-1} \bullet q, x) = \mathrm{transport}^P(p, x) . $$
Trên $a_0$, ánh xạ $\tau_{a_0}$ trùng với ánh xạ $v$ của bước 4: $v([(x, \lvert p \rvert_0)]) = \lvert p^{-1} \rvert_0 \cdot x \equiv \mathrm{transport}^P((p^{-1})^{-1}, x)$, và $(p^{-1})^{-1} = p$. Mỗi kiểu đường của tập hợp $P(a_0)$ là một mệnh đề, nên $\tau_{a_0} \sim v$ nhờ quy nạp trên thương. Theo bước 4 và @lem:eqvt-homotopic-equivalence, $\tau_{a_0}$ là một tương đương.

Bây giờ đặt $E(a) := \mathrm{biinv}(\tau_a)$, một họ mệnh đề theo phần 2 của @thm:uafe-equivalence-property. Kiểu $A$ là $0$-liên thông, nên ánh xạ $\hat a_0 : \mathbf{1} \to A$ là $(-1)$-liên thông theo @prop:trnc-point-connected. Phần 1 của @thm:trnc-connected-induction với $n = -1$ biến phần tử của $E(a_0)$ thành một phần tử của $\prod_{a : A} E(a)$. Vậy mỗi $\tau_a$ là một tương đương. Tiên đề đơn trị cho $\mathcal{U}_i$ cho ta các đường $Q(a) = P(a)$ trong $\mathcal{U}_i$, @prop:ntyp-subtype-paths biến chúng thành các đường trong $\mathcal{U}_i^{\leq 0}$, và tính ngoại diên của hàm cho $\Psi(\Phi(P)) = P$.

Các bước 4 và 5 chỉ ra rằng $\Psi$ là một nghịch đảo của $\Phi$ với hai đồng luân, nên $\Phi$ là một tương đương.
:::

Do đó, theo định lý và @lem:hfib-action-paths, các đường giữa hai phủ là các tương đương đẳng biến giữa các thớ của chúng trên $a_0$. Nói riêng, hai phủ bằng nhau theo nghĩa tồn tại thuần túy khi và chỉ khi các thớ của chúng đẳng cấu như các $G$-tập theo nghĩa tồn tại thuần túy. Tập hợp các phủ sai khác quan hệ này là $\lVert \mathrm{Cov}(A) \rVert_0$, theo @thm:trnc-paths với $n = -1$.

::: check chk:hfib-coverings

1. Vì sao tác động ở phần 1 dùng $p^{-1}$ mà không dùng $p$?
2. Trên $a_0$, phần tử nào của $\Psi(X)(a_0)$ tương ứng với $x : X$?
3. Chứng minh dùng giả thiết $A$ là $0$-liên thông ở chỗ nào?
:::
