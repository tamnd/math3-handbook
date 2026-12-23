---
title: Các bất biến Morita của vành
source: content/A6-modules/14-morita-equivalence/05-mrt-invariants.md
source_hash: "8cf1c9d3"
translator: agent
reviewed_by: ""
---

Một tính chất của vành là bất biến Morita khi từ $R \sim S$ và $R$ có tính chất đó suy ra $S$ có tính chất đó.

## Tâm

::: lemma lem:mrt-center-functor (Tâm lấy từ phạm trù môđun) {lean="none: chứng minh cần các phép biến đổi tự nhiên của hàm tử đồng nhất của một phạm trù môđun, một lập luận dài mà Lean chưa có"}
Gọi $\mathcal{Z}(R)$ là tập các phép biến đổi tự nhiên $\alpha$ từ hàm tử đồng nhất của $R\text{-Mod}$ vào chính nó, là một vành với phép cộng và phép hợp thành. Khi đó $a \mapsto (m \mapsto am)$ là một đẳng cấu vành $Z(R) \to \mathcal{Z}(R)$, với nghịch đảo $\alpha \mapsto \alpha_R(1)$.
:::

::: proof
Với $a$ thuộc tâm, ánh xạ $m \mapsto am$ là $R$-tuyến tính và giao hoán với mỗi ánh xạ $R$-tuyến tính, nên nó tự nhiên. Ngược lại, cho $\alpha$ tự nhiên và $a = \alpha_R(1)$. Với $m \in M$, ánh xạ $\rho_m \colon R \to M$, $x \mapsto xm$, là $R$-tuyến tính, và tính tự nhiên cho $\alpha_M(m) = \alpha_M(\rho_m(1)) = \rho_m(\alpha_R(1)) = am$. Với $b \in R$, ánh xạ $x \mapsto xb$ trên $R$ là $R$-tuyến tính, nên $\alpha_R(b) = \alpha_R(1)b = ab$. Ngoài ra $\alpha_R(b) = b\alpha_R(1) = ba$, vì $\alpha_R$ là $R$-tuyến tính. Vậy $a$ thuộc tâm. Hai ánh xạ là nghịch đảo của nhau, và tích được gửi đến hợp thành.
:::

::: theorem thm:mrt-center (Tâm là bất biến Morita) {lean="none: chứng minh dựa vào tâm như các phép biến đổi tự nhiên của hàm tử đồng nhất, mà Lean chưa có"}
Nếu $R$ và $S$ tương đương Morita với nhau, thì $Z(R) \cong Z(S)$.
:::

::: proof
Cho $F$, $G$, $\eta$, $\varepsilon$ là một tương đương. Với $\alpha \in \mathcal{Z}(R)$, đặt $\beta_N = \varepsilon_N F(\alpha_{GN})\varepsilon_N^{-1}$. Ánh xạ này tự nhiên theo $N$, vì $\varepsilon$ và $\alpha$ tự nhiên, và $\alpha \mapsto \beta$ là một đồng cấu vành $\mathcal{Z}(R) \to \mathcal{Z}(S)$. Tương tự, $\beta \mapsto \alpha'$ với $\alpha'_M = \eta_M^{-1}G(\beta_{FM})\eta_M$ là một đồng cấu vành theo chiều ngược lại. Ta chỉ ra rằng $\alpha' = \alpha$; hợp thành còn lại là ánh xạ đồng nhất theo cùng lập luận.

Tính tự nhiên của $\alpha$ đối với $\eta_M \colon M \to GFM$ cho $\alpha_{GFM} = \eta_M\alpha_M\eta_M^{-1}$. Vậy $\beta_{FM} = \theta^{-1}F(\alpha_M)\theta$ với $\theta = (\varepsilon_{FM}F(\eta_M))^{-1}$, một tự đẳng cấu của $FM$. Vì $F$ đầy đủ và trung thành, $\theta = F(c)$ với một tự đẳng cấu $c$ của $M$. Tính tự nhiên của $\alpha$ đối với $c$ cho $c\alpha_M = \alpha_Mc$, nên $\theta$ giao hoán với $F(\alpha_M)$, và $\beta_{FM} = F(\alpha_M)$. Khi đó $\alpha'_M = \eta_M^{-1}GF(\alpha_M)\eta_M = \alpha_M$ theo tính tự nhiên của $\eta$. Cùng với @lem:mrt-center-functor, $Z(R) \cong \mathcal{Z}(R) \cong \mathcal{Z}(S) \cong Z(S)$.
:::

::: theorem thm:mrt-commutative (Vành giao hoán) {lean="none: chứng minh dựa vào tính bất biến Morita của tâm, mà Lean chưa có"}
Các vành giao hoán tương đương Morita với nhau đúng khi chúng đẳng cấu.
:::

::: proof
Với các vành giao hoán, $Z(R) = R$ và $Z(S) = S$, nên @thm:mrt-center cho $R \cong S$. Các vành đẳng cấu thì tương đương Morita với nhau.
:::

Vậy $\mathbb{Z}$ tương đương Morita với mỗi $M_n(\mathbb{Z})$, nhưng không tương đương Morita với vành giao hoán nào khác $\mathbb{Z}$.

## Iđêan

Một iđêan hai phía $I$ của $R$ cho lớp $\mathcal{C}_I$ gồm các môđun trái $M$ với $IM = 0$, tức là các môđun trên $R/I$.

::: proposition prop:mrt-ideals (Iđêan là bất biến Morita) {lean="none: các lớp môđun bị một iđêan linh hóa và các tính chất đóng của chúng cần một lập luận dài với các linh hóa tử, mà Lean chưa có"}
1. Một lớp $\mathcal{C}$ các $R$-môđun trái là một lớp $\mathcal{C}_I$ đúng khi nó đóng với môđun con, thương và tích. Khi đó $I$ là duy nhất, và $I \subseteq J$ đúng khi $\mathcal{C}_J \subseteq \mathcal{C}_I$.
2. Nếu $R \sim S$, có một song ánh từ các iđêan hai phía của $R$ lên các iđêan hai phía của $S$ bảo toàn quan hệ bao hàm. Đặc biệt, $R$ là một vành đơn đúng khi $S$ là vành đơn.
:::

::: proof
1. $\mathcal{C}_I$ đóng như đã nêu. Ngược lại, cho $\mathcal{C}$ đóng, và gọi $I$ là tập các $a$ với $aM = 0$ cho mọi $M \in \mathcal{C}$, một iđêan hai phía. Với mỗi $a \notin I$, chọn $X_a \in \mathcal{C}$ và $y_a \in X_a$ với $ay_a \neq 0$. Ánh xạ $R \to \prod_{a \notin I} X_a$, $x \mapsto (xy_a)_a$, có hạt nhân $I$: hạt nhân chứa $I$, và không chứa mỗi $a \notin I$. Vậy $R/I$ là một môđun con của một tích và thuộc $\mathcal{C}$. Mỗi môđun trên $R/I$ là một thương của một tổng trực tiếp các bản sao của $R/I$, mà tổng này là một môđun con của một tích, nên $\mathcal{C}_I \subseteq \mathcal{C}$. Ngoài ra $\mathcal{C} \subseteq \mathcal{C}_I$ theo cách chọn $I$. Iđêan $I$ là tập các $a$ với $a(R/I) = 0$, nên nó là duy nhất, và khẳng định cuối suy ra.

2. Một tương đương bảo toàn các ánh xạ đơn ánh và toàn ánh theo @thm:mrt-keeps. Nó bảo toàn tích, vì một tích là một môđun cùng các ánh xạ $\pi_i$ sao cho các ánh xạ vào nó là các họ ánh xạ vào các nhân tử, và $F$ đầy đủ và trung thành. Mỗi $S$-môđun đẳng cấu với một $FM$ nào đó. Vậy $F$ và $G$, với ảnh lấy sai khác một đẳng cấu, cho các song ánh ngược nhau giữa các lớp đóng của $R\text{-Mod}$ và của $S\text{-Mod}$. Khi đó phần 1 hoàn tất chứng minh.
:::

## Vành nửa đơn

::: proposition prop:mrt-semisimple (Lớp Morita của một vành nửa đơn) {lean="none: chứng minh dựa vào định lý Morita, mà Lean chưa có"}
Cho $R = M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$ với các vành chia $D_i$. Các vành tương đương Morita với $R$, sai khác một đẳng cấu, là các vành $M_{m_1}(D_1) \times \dots \times M_{m_r}(D_r)$ với mọi $m_i \geq 1$.
:::

::: proof
Theo @thm:mrt-morita và điều ngược lại của nó, các vành $S$ với $R \sim S$ là các vành $\operatorname{End}_R(P)^{\mathrm{op}}$ với $P$ là một môđun sinh xạ ảnh. Gọi $V_i = D_i^{n_i}$ là môđun đơn của nhân tử $M_{n_i}(D_i)$, với $\operatorname{End}_R(V_i) \cong D_i^{\mathrm{op}}$ theo @thm:artw-matrix-simple. Mỗi môđun là nửa đơn theo @thm:ssm-ring-modules. Một môđun đơn $U$ bằng $e_iU$ với một trong các lũy đẳng tâm $e_i$ của các nhân tử, nên $U \cong V_i$ theo @thm:artw-matrix-simple. Vậy mỗi môđun hữu hạn sinh có dạng $P = V_1^{m_1} \oplus \dots \oplus V_r^{m_r}$, và nó xạ ảnh vì $R$ nửa đơn. Vì $R \cong V_1^{n_1} \oplus \dots \oplus V_r^{n_r}$, @thm:flen-krull-schmidt cho thấy $R$ là một hạng tử của một $P^n$ nào đó đúng khi mọi $m_i \geq 1$. Vậy đó là các môđun sinh xạ ảnh. Theo @thm:ssm-end-isotypic, $\operatorname{End}_R(P) \cong \prod_i M_{m_i}(D_i^{\mathrm{op}})$, và phép chuyển vị cho $\operatorname{End}_R(P)^{\mathrm{op}} \cong \prod_i M_{m_i}(D_i)$.
:::

::: check chk:mrt-invariants
1. $\mathbb{Q} \times \mathbb{Q}$ và $M_2(\mathbb{Q})$ có tương đương Morita với nhau không?
2. Tâm của $M_3(\mathbb{Q} \times \mathbb{Q})$ là gì?
3. $M_5(\mathbb{Z}/6)$ có bao nhiêu iđêan hai phía?
:::
