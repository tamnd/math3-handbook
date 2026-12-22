---
title: "Tính khớp của phép đầy đủ hóa"
source: content/A7-commutative-algebra/08-completion-artin-rees/05-acmp-exact.md
source_hash: "5c7a0c27"
translator: agent
reviewed_by: ""
---

Một ánh xạ $A$-tuyến tính $f : M \to L$ gửi $I^nM$ vào $I^nL$. Vậy nó cảm sinh các ánh xạ $M/I^nM \to L/I^nL$ và một ánh xạ $\hat f : \hat{M} \to \hat{L}$ giữa các đầy đủ hóa. Phép đầy đủ hóa có bảo toàn các dãy khớp không? Giới hạn của các ánh xạ toàn ánh không nhất thiết là toàn ánh, nên trước hết ta xét các giới hạn ngược.

::: lemma lem:acmp-limit (Dãy khớp của các tháp)
Với mỗi $n \ge 0$, cho $0 \to P_n \to Q_n \to R_n \to 0$ là một dãy khớp các nhóm abel. Giả sử ba họ này là các hệ ngược, với các ánh xạ giao hoán với các ánh xạ của các dãy. Nếu mọi ánh xạ $P_{n+1} \to P_n$ đều là toàn ánh, thì
$$ 0 \to \varprojlim P_n \to \varprojlim Q_n \to \varprojlim R_n \to 0 $$
là khớp.
:::

::: proof
Ta có thể giả sử $P_n \subseteq Q_n$. Hạt nhân của $\varprojlim Q_n \to \varprojlim R_n$ gồm các dãy $(q_n)$ với $q_n \in P_n$ với mọi $n$, nên nó là $\varprojlim P_n$. Về tính toàn ánh, cho $(r_n) \in \varprojlim R_n$. Ta dựng từng bước các $q_n \in Q_n$ nằm trên $r_n$. Lấy một $q_0$ bất kỳ nằm trên $r_0$. Khi đã có $q_n$, chọn một $q' \in Q_{n+1}$ bất kỳ nằm trên $r_{n+1}$. Ảnh của nó trong $Q_n$ nằm trên $r_n$, nên nó sai khác $q_n$ một phần tử $p \in P_n$. Nâng $p$ thành $p' \in P_{n+1}$ và hiệu chỉnh $q'$ bởi $p'$. Phần tử mới $q_{n+1}$ nằm trên $r_{n+1}$ và có ảnh là $q_n$.
:::

::: lean lem:acmp-limit
:::

::: theorem thm:acmp-exact (Phép đầy đủ hóa là khớp)
Cho $I$ là một iđêan của một vành $A$ và $0 \to N \to M \to L \to 0$ là một dãy khớp các $A$-môđun.

1. Ánh xạ $\hat{M} \to \hat{L}$ là toàn ánh.
2. Nếu $A$ là Noether và $M$ hữu hạn sinh, thì $0 \to \hat{N} \to \hat{M} \to \hat{L} \to 0$ là khớp.
:::

::: proof
Ta có thể giả sử $N \subseteq M$ và $L = M/N$. Khi đó $I^nL = (I^nM + N)/N$, và hạt nhân của toàn cấu $M/I^nM \to L/I^nL$ là $(I^nM + N)/I^nM \cong N/(N \cap I^nM)$. Vậy với mỗi $n$, dãy
$$ 0 \to N/(N \cap I^nM) \to M/I^nM \to L/I^nL \to 0 $$ {#eq:acmp-level-n}
là khớp. Các ánh xạ $N/(N \cap I^{n+1}M) \to N/(N \cap I^nM)$ là toàn ánh, nên @lem:acmp-limit áp dụng được. Ánh xạ cuối của nó là $\hat{M} \to \hat{L}$, điều này chứng minh phần 1. Hạt nhân của ánh xạ này là $\varprojlim N/(N \cap I^nM)$.

Với phần 2, bộ lọc $(N \cap I^nM)$ của $N$ ổn định theo @thm:acmp-artin-rees. Theo @prop:acmp-same-topology, nó khác $(I^nN)$ bởi một độ dịch bị chặn, nên theo @lem:acmp-compare ánh xạ tự nhiên $\hat{N} \to \varprojlim N/(N \cap I^nM)$ là một đẳng cấu.
:::

::: lean thm:acmp-exact
:::

Một dãy khớp $N \to M \to L$ các môđun hữu hạn sinh trên một vành Noether cũng vẫn khớp sau khi đầy đủ hóa. Hãy cắt nó thành các dãy khớp ngắn tại ảnh của $N$ trong $M$ và ảnh của $M$ trong $L$.

Phần 2 cần tính hữu hạn sinh. Với $\mathbb{Z} \subset \mathbb{Q}$ và $I = (p)$, đầy đủ hóa của $\mathbb{Z}$ là $\mathbb{Z}_p$, nhưng $p^n\mathbb{Q} = \mathbb{Q}$ cho đầy đủ hóa $0$ của $\mathbb{Q}$. Vậy ánh xạ $\mathbb{Z}_p \to 0$ giữa các đầy đủ hóa không đơn ánh.

## Đầy đủ hóa như một tích tensor

Môđun $\hat{M}$ là một môđun trên $\hat{A}$. Ánh xạ song tuyến tính $(a, m) \mapsto a \cdot \iota(m)$, với $\iota : M \to \hat{M}$ là ánh xạ tự nhiên, cho một ánh xạ $\hat{A}$-tuyến tính tự nhiên
$$ \alpha_M : \hat{A} \otimes_A M \to \hat{M} . $$ {#eq:acmp-tensor-map}

::: proposition prop:acmp-tensor (Đầy đủ hóa như một tích tensor)
Cho $I$ là một iđêan của một vành $A$ và $M$ là một $A$-môđun hữu hạn sinh. Khi đó $\alpha_M$ là toàn ánh. Nếu $A$ là Noether, thì $\alpha_M$ là một đẳng cấu, nên $\hat{M} \cong \hat{A} \otimes_A M$.
:::

::: proof
Cả hai vế của @eq:acmp-tensor-map giao hoán với các tổng trực tiếp hữu hạn, và $\alpha_A$ là đẳng cấu $\hat{A} \otimes_A A \cong \hat{A}$. Vậy $\alpha_F$ là một đẳng cấu với $F = A^r$. Chọn một toàn cấu $F \to M$ có hạt nhân $K$, và xét biểu đồ
$$ \begin{array}{ccccccc} \hat{A} \otimes K & \to & \hat{A} \otimes F & \to & \hat{A} \otimes M & \to & 0 \\ \downarrow & & \downarrow & & \downarrow & & \\ \hat{K} & \to & \hat{F} & \to & \hat{M} & \to & 0 \end{array} $$
với các ánh xạ dọc là $\alpha_K$, $\alpha_F$ và $\alpha_M$. Biểu đồ giao hoán, vì $\alpha$ là tự nhiên. Ánh xạ $\hat{F} \to \hat{M}$ là toàn ánh theo phần 1 của @thm:acmp-exact, và $\alpha_F$ là toàn ánh. Vậy $\alpha_M$ là toàn ánh.

Cho $A$ là Noether. Khi đó $K$ hữu hạn sinh, nên $\alpha_K$ là toàn ánh theo phần đầu. Hàng trên khớp theo A6, @thm:tnsm-right-exact, và hàng dưới khớp theo @thm:acmp-exact. Cho $z \in \hat{A} \otimes M$ với $\alpha_M(z) = 0$, và nâng $z$ thành $w \in \hat{A} \otimes F$. Khi đó $\alpha_F(w)$ có ảnh $0$ trong $\hat{M}$, nên nó là ảnh của một phần tử của $\hat{K}$. Phần tử này là $\alpha_K(u)$ với một $u \in \hat{A} \otimes K$ nào đó. Ảnh $w'$ của $u$ trong $\hat{A} \otimes F$ thỏa mãn $\alpha_F(w') = \alpha_F(w)$, nên $w' = w$. Khi đó $z$ là ảnh của $u$ qua hai ánh xạ liên tiếp của một dãy khớp, và $z = 0$.
:::

::: lean prop:acmp-tensor
:::

::: example ex:acmp-quotient (Đầy đủ hóa một vành thương)
Cho $A$ là Noether và $J$ là một iđêan của $A$. Với $M = A/J$, mệnh đề cho $\widehat{A/J} \cong \hat{A} \otimes_A A/J \cong \hat{A}/J\hat{A}$, theo A6, @thm:tnsm-quotient. Lấy $A = k[x, y]$, $I = (x, y)$ và $J = (y^2 - x^2(1 + x))$, tức điểm nút. Theo @prop:acmp-power-series, đầy đủ hóa của nó tại gốc tọa độ là $k[[x, y]]/(y^2 - x^2(1 + x))$. Giả sử $2 \neq 0$ trong $k$. Theo @sec:acmp-hensel, vành $k[[x]]$ chứa một chuỗi lũy thừa $w$ với $w^2 = 1 + x$ và số hạng tự do $1$. Vậy
$$ y^2 - x^2(1 + x) = (y - xw)(y + xw) $$
trong $k[[x, y]]$. Không nhân tử nào nằm trong iđêan, vì mỗi nhân tử có cấp $1$, còn các phần tử khác không của iđêan có cấp ít nhất $2$. Điểm nút là một đường cong duy nhất, và $k[x, y]/J$ là một miền nguyên. Đầy đủ hóa của nó không phải miền nguyên, vì nó thấy được hai nhánh tại gốc tọa độ.
:::

Cho $A$ là Noether và $N \to M$ là một ánh xạ đơn ánh giữa các môđun hữu hạn sinh. Theo @thm:acmp-exact và @prop:acmp-tensor, ánh xạ $\hat{A} \otimes_A N \to \hat{A} \otimes_A M$ là đơn ánh. Chương 12 mở rộng điều này cho mọi môđun: $\hat{A}$ là một $A$-môđun phẳng theo nghĩa của A6, @def:injf-flat.

::: check chk:acmp-exact
1. Tìm đầy đủ hóa của $\mathbb{Z}/12$ theo $I = (2)$, và kiểm tra nó bằng $\mathbb{Z}_2 \otimes \mathbb{Z}/12$.
2. Đầy đủ hóa dãy $0 \to \mathbb{Z} \xrightarrow{\ 5\ } \mathbb{Z} \to \mathbb{Z}/5 \to 0$ theo $(5)$ và theo $(3)$.
3. Chứng minh phần 2 của @thm:acmp-exact dùng giả thiết $A$ là Noether ở đâu?
:::
