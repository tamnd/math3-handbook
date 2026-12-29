---
title: "Các cấu trúc chuyển được dọc theo các tương đương"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/08-uafe-structure.md
source_hash: "0c1aa249"
translator: agent
reviewed_by: ""
---

Một cấu trúc trên các kiểu là một họ $S : \mathcal{U}_i \to \mathcal{U}_j$. Chẳng hạn, $S(X) := X \to X \to X$ cho các phép toán hai ngôi trên $X$, và $S(X) := (X \to X \to X) \times X$ cho một phép toán cùng với một phần tử được chọn. Phép vận chuyển dọc theo $\mathrm{ua}(e)$ chuyển một cấu trúc trên $A$ thành một cấu trúc trên $B$. Mục này chỉ ra cách tính kết quả, và đưa phép “và” tới phép “hoặc” như @sec:uafe-opening đã hứa.

## Vận chuyển cấu trúc

Với một họ $S$ thay đổi, không có công thức nào cho $\mathrm{transport}^S(\mathrm{ua}(e), s)$: phép vận chuyển dọc theo $\mathrm{ua}(e)$ không tính được, và $S$ có thể là một họ bất kỳ. Kết quả tiếp theo thay công thức bằng một phép kiểm tra. Ta đoán một ánh xạ $T_e : S(A) \to S(B)$ cho mỗi tương đương $e$, và chỉ kiểm tra nó tại ánh xạ đồng nhất.

::: proposition prop:uafe-transport-structure (Vận chuyển cấu trúc) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Cho $S : \mathcal{U}_i \to \mathcal{U}_j$, $A, B : \mathcal{U}_i$ và $e : A \simeq B$.

1. Ánh xạ $\mathrm{transport}^S(\mathrm{ua}(e), -) : S(A) \to S(B)$ là một tương đương, với nghịch đảo $\mathrm{transport}^S(\mathrm{ua}(e)^{-1}, -)$.
2. Cho $T_{B, e} : S(A) \to S(B)$ với mọi $B : \mathcal{U}_i$ và $e : A \simeq B$, cùng với một đường $t(s) : T_{A, \mathrm{id}_A}(s) = s$ với mỗi $s : S(A)$. Khi đó với mỗi $s : S(A)$ có một đường $\mathrm{transport}^S(\mathrm{ua}(e), s) = T_{B, e}(s)$.
:::

::: proof
Phần 1. Phần 2 của @prop:pths-transport-laws cho hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho một phần tử của $\mathrm{biinv}$.

Phần 2. Ta dùng @thm:uafe-equivalence-induction cho $(B, e)$ với họ
$$ P(B, e) := \prod_{s : S(A)} \bigl(\mathrm{transport}^S(\mathrm{ua}(e), s) = T_{B, e}(s)\bigr), $$
nằm trong $\mathcal{U}_j$. Tại $(A, \mathrm{id}_A)$, lấy $s : S(A)$. Phần 1 của @prop:uafe-ua-laws cho $\theta_{\mathrm{refl}_A} : \mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$. Áp dụng hàm $q \mapsto \mathrm{transport}^S(q, s)$ cho đường này. Ta được một đường từ $\mathrm{transport}^S(\mathrm{ua}(\mathrm{id}_A), s)$ tới $\mathrm{transport}^S(\mathrm{refl}_A, s) \equiv s$. Sau đó $t(s)^{-1}$ đi tiếp tới $T_{A, \mathrm{id}_A}(s)$. Như vậy ta đã định nghĩa một phần tử của $P(A, \mathrm{id}_A)$, và định lý cho $P(B, e)$ với mọi $B$ và $e$.
:::

Ta gọi điều này là **vận chuyển cấu trúc**. Phần 1 nói rằng một cấu trúc chuyển được dọc theo mỗi tương đương, theo cả hai chiều. Phần 2 nói cách tính kết quả: tìm một ánh xạ đúng tại ánh xạ đồng nhất, và nó sẽ đúng tại mọi tương đương. Họ $T$ phải được định nghĩa cho mọi cặp $(B, e)$, như trong @pit:uafe-free-end. Một ánh xạ chỉ dùng được cho một tương đương thì không đủ.

## Phép toán hai ngôi

Như trong @sec:uafe-univalence, $e^{-1}$ là ánh xạ nghịch đảo trái của một tương đương $e$. Cho $S(X) := X \to X \to X$, và viết $m(x, x')$ thay cho $m(x)(x')$. Đặt

$$ T_{B, e}(m) := \lambda b.\, \lambda b'.\, e\bigl(m(e^{-1}(b), e^{-1}(b'))\bigr). $$

Với $e \equiv \mathrm{id}_A$, cả $e$ và $e^{-1}$ đều là $\lambda x.\, x$. Vậy $T_{A, \mathrm{id}_A}(m) \equiv \lambda b.\, \lambda b'.\, m(b, b') \equiv m$ theo β và η, và $t(m) := \mathrm{refl}_m$. Phần 2 của @prop:uafe-transport-structure cho

$$ \mathrm{transport}^{X \mapsto (X \to X \to X)}(\mathrm{ua}(e), m) = \lambda b.\, \lambda b'.\, e\bigl(m(e^{-1}(b), e^{-1}(b'))\bigr). $$

Kết quả này khớp với @prop:pths-transport-functions, dùng hai lần. Công thức ở đó chuyển $b$ và $b'$ ngược lại dọc theo $\mathrm{ua}(e)$, áp dụng $m$, rồi chuyển kết quả theo chiều xuôi. Theo @lem:uafe-transport-ua, chuyển theo chiều xuôi dọc theo $\mathrm{ua}(e)$ là $e$, sai khác một đường, và chuyển ngược lại là $e^{-1}$, sai khác một đường.

Với một phép toán cùng một phần tử được chọn, $S(X) := (X \to X \to X) \times X$, đặt $T_{B, e}(m, u) := (T_{B, e}(m), e(u))$, định nghĩa bằng quy nạp Σ. Tại ánh xạ đồng nhất, $T_{A, \mathrm{id}_A}(m, u) \equiv (m, u)$, nên với một phần tử tổng quát $w$, đường $t(w)$ có được từ quy nạp Σ, với $\mathrm{refl}$ tại mỗi cặp.

::: example ex:uafe-and-or (Từ “và” đến “hoặc”)
Trên $\mathbf{2}$, định nghĩa $\mathrm{and}$ và $\mathrm{or}$ theo từng trường hợp của đối số thứ nhất:
$$ \begin{aligned} \mathrm{and}(0_{\mathbf{2}}, y) &:= 0_{\mathbf{2}}, & \mathrm{and}(1_{\mathbf{2}}, y) &:= y, \\ \mathrm{or}(0_{\mathbf{2}}, y) &:= y, & \mathrm{or}(1_{\mathbf{2}}, y) &:= 1_{\mathbf{2}}. \end{aligned} $$
Lấy $e := \mathrm{exch}$ của @ex:uafe-exchange. Ánh xạ nghịch đảo trái của nó là $\mathrm{exch}$. Ta so sánh $T(\mathrm{and})(b, b') \equiv \mathrm{exch}(\mathrm{and}(\mathrm{exch}(b), \mathrm{exch}(b')))$ với $\mathrm{or}(b, b')$.

- Tại $b \equiv 1_{\mathbf{2}}$: $\mathrm{exch}(\mathrm{and}(0_{\mathbf{2}}, \mathrm{exch}(b'))) \equiv \mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}} \equiv \mathrm{or}(1_{\mathbf{2}}, b')$ với mỗi $b'$.
- Tại $b \equiv 0_{\mathbf{2}}$: vế trái là $\mathrm{exch}(\mathrm{exch}(b'))$ và vế phải là $b'$. Cả hai đều được tính thành $0_{\mathbf{2}}$ tại $b' \equiv 0_{\mathbf{2}}$, và thành $1_{\mathbf{2}}$ tại $b' \equiv 1_{\mathbf{2}}$.

Vậy quy nạp trên $\mathbf{2}$, dùng hai lần, cho các đường $T(\mathrm{and})(b, b') = \mathrm{or}(b, b')$, và @thm:uafe-funext, dùng hai lần, cho một đường $T(\mathrm{and}) = \mathrm{or}$. Ngoài ra $\mathrm{exch}(1_{\mathbf{2}}) \equiv 0_{\mathbf{2}}$. Với cấu trúc gồm một phép toán và một phần tử được chọn, phép vận chuyển dọc theo $\mathrm{ua}(\mathrm{exch})$ cho
$$ \mathrm{transport}^{S}(\mathrm{ua}(\mathrm{exch}), (\mathrm{and}, 1_{\mathbf{2}})) = (\mathrm{or}, 0_{\mathbf{2}}). $$
Khi đó @thm:pths-sigma-paths cho một đường $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}}) = (\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$ trong $\sum_{X : \mathcal{U}_0} S(X)$. Chương trình của `examples/F11/univalence` chuyển bảng của $\mathrm{and}$ theo phép đổi chỗ và thu được bảng của $\mathrm{or}$. Một mô hình hữu hạn minh họa ví dụ này. Mô hình đó không chứng minh định lý nào của lý thuyết kiểu.
:::

Bây giờ cho $Q$ là một tính chất bất kỳ của các phép toán cùng với một phần tử được chọn, tức là một họ trên $\sum_{X : \mathcal{U}_0} S(X)$. Phép vận chuyển dọc theo đường của @ex:uafe-and-or biến mỗi phần tử của $Q(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}})$ thành một phần tử của $Q(\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$. Trong lý thuyết tập hợp, người ta kiểm tra riêng cho từng tính chất rằng một đẳng cấu bảo toàn nó. Ở đây một đường làm việc đó cho mọi tính chất cùng một lúc. @exr:uafe-monoids thêm các luật vị nhóm vào cấu trúc.

::: check chk:uafe-structure

1. Vì sao ta không thể tính $\mathrm{transport}^S(\mathrm{ua}(e), s)$ bằng quy nạp đường theo $\mathrm{ua}(e)$?
2. Với $S(X) := X \to X$, hãy đưa ra $T_{B, e}$ và kiểm tra nó tại ánh xạ đồng nhất.
3. Hãy chuyển phép toán hằng $m(b, b') := 0_{\mathbf{2}}$ dọc theo $\mathrm{ua}(\mathrm{exch})$. Bạn thu được phép toán nào?
:::
