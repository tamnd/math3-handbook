---
title: "Các toán tử lớp"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/02-hsp-operators.md
source_hash: "bc05f2f5"
translator: agent
reviewed_by: ""
---

Trong chương này, $\mathcal{L}$ là một ngôn ngữ đại số cố định (@def:alc-algebra), và mọi đại số đều là đại số của $\mathcal{L}$. Các chữ $\mathcal{K}$ và $\mathcal{K}'$ chỉ các lớp đại số, theo nghĩa của @def:zfc-class. Một mệnh đề về mọi lớp là một sơ đồ, gồm một mệnh đề cho mỗi công thức định nghĩa một lớp.

::: definition def:hsp-operators (Các toán tử lớp) {lean="none: this book found no class operators in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Với một lớp $\mathcal{K}$ các đại số:

- $\mathsf{H}(\mathcal{K})$ là lớp các đại số $B$ sao cho có một đồng cấu từ một $A \in \mathcal{K}$ nào đó lên $B$;
- $\mathsf{S}(\mathcal{K})$ là lớp các đại số có một phép nhúng vào một thành viên nào đó của $\mathcal{K}$;
- $\mathsf{P}(\mathcal{K})$ là lớp các đại số đẳng cấu với một tích $\prod_{i \in I} A_i$, trong đó $I$ là một tập, có thể rỗng, và mỗi $A_i \in \mathcal{K}$;
- $\mathsf{I}(\mathcal{K})$ là lớp các đại số đẳng cấu với một thành viên nào đó của $\mathcal{K}$.
:::

Mỗi toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$ đều chứa $\mathsf{I}$: một đẳng cấu là toàn ánh, nó là một phép nhúng, và $A$ là một tích có một nhân tử. Ta viết $\mathsf{O}\mathsf{O}'$ cho toán tử $\mathcal{K} \mapsto \mathsf{O}(\mathsf{O}'(\mathcal{K}))$. Ta viết $\mathsf{O} \leq \mathsf{O}'$ khi $\mathsf{O}(\mathcal{K}) \subseteq \mathsf{O}'(\mathcal{K})$ với mọi lớp $\mathcal{K}$. Một lớp $\mathcal{K}$ *đóng với* $\mathsf{O}$ khi $\mathsf{O}(\mathcal{K}) \subseteq \mathcal{K}$. Burris và Sankappanavar định nghĩa $\mathsf{S}$ và $\mathsf{P}$ mà không lấy các bản sao đẳng cấu, và họ chỉ lấy tích của các họ khác rỗng [@burrissankappanavar1981, Chapter II, Definition 9.1, pp. 60-61]. $\mathsf{IS}$ và $\mathsf{IP}$ của họ là $\mathsf{S}$ và $\mathsf{P}$ của ta, không kể tích rỗng.

::: remark rem:hsp-witnesses (Chọn từ các lớp)
Một số chứng minh chọn, với mỗi $i$ trong một tập $I$, một nhân chứng của một sự kiện, chẳng hạn một đại số của $\mathcal{K}$ và một đẳng cấu. Các nhân chứng cho một $i$ có thể lập thành một lớp thực sự, còn tiên đề chọn chỉ chọn từ các tập. Vì vậy, với mỗi $i$, ta chỉ giữ các nhân chứng có hạng nhỏ nhất $\alpha_i$ (@def:cum-rank). Theo @prop:cum-rank-properties, chúng nằm trong $V_{\alpha_i + 1}$, nên chúng lập thành một tập. Sơ đồ tiên đề thay thế (@def:zfc-replacement) gom các tập này theo $i \in I$, và tiên đề chọn lấy một nhân chứng từ mỗi tập. Mỗi khi chương này chọn từ các lớp, nó chọn theo cách này.
:::

::: proposition prop:hsp-operator-rules (Các quy tắc cho các toán tử) {lean="none: this book found no class operators in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
1. Mỗi toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$ là một toán tử bao đóng trên các lớp: $\mathcal{K} \subseteq \mathsf{O}(\mathcal{K})$, $\mathcal{K} \subseteq \mathcal{K}'$ kéo theo $\mathsf{O}(\mathcal{K}) \subseteq \mathsf{O}(\mathcal{K}')$, và $\mathsf{O}\mathsf{O} = \mathsf{O}$.
2. $\mathsf{SH} \leq \mathsf{HS}$, $\mathsf{PS} \leq \mathsf{SP}$ và $\mathsf{PH} \leq \mathsf{HP}$.
:::

Xét quy tắc $\mathsf{SH} \leq \mathsf{HS}$ và một thành viên của $\mathcal{K}$. Mỗi đại số con của một ảnh đồng cấu của thành viên đó là một ảnh đồng cấu của một đại số con của một thành viên của $\mathcal{K}$. Hai quy tắc kia được đọc theo cùng cách. Phần 1 là @def:ltc-closure-operator, đọc cho các lớp. Các quy tắc ngược lại không đúng, theo @exr:hsp-hs-not-sh và @exr:hsp-sp-not-ps.

::: proof
(1) Hai điều kiện đầu suy ra từ các định nghĩa. Hợp của các đồng cấu toàn ánh là toàn ánh, nên $\mathsf{HH} \leq \mathsf{H}$. Hợp của các phép nhúng là phép nhúng, nên $\mathsf{SS} \leq \mathsf{S}$. Để chứng minh $\mathsf{PP} \leq \mathsf{P}$, cho $B \cong \prod_{i \in I} A_i$ với $A_i \in \mathsf{P}(\mathcal{K})$. Như trong @rem:hsp-witnesses, chọn các đẳng cấu $f_i \colon A_i \to \prod_{j \in J_i} A_{ij}$, trong đó mỗi $A_{ij} \in \mathcal{K}$. Cho $J$ là tập các cặp $(i, j)$ với $i \in I$ và $j \in J_i$. Ánh xạ $a \mapsto (f_i(a_i)_j)_{(i, j) \in J}$ là một đẳng cấu từ $\prod_{i \in I} A_i$ lên $\prod_{(i, j) \in J} A_{ij}$, vì ở cả hai vế các phép toán tác động theo từng tọa độ. Vậy $B \in \mathsf{P}(\mathcal{K})$.

(2) Để chứng minh $\mathsf{SH} \leq \mathsf{HS}$, cho $D \in \mathsf{SH}(\mathcal{K})$, với một phép nhúng $e \colon D \to C$ và một đồng cấu $h$ từ một $A \in \mathcal{K}$ nào đó lên $C$. Tập $A' = h^{-1}(e(D))$ khác rỗng, vì $h$ là toàn ánh. Nó là một tập con đóng, vì $e(D)$ là một tập con đóng và $h$ là một đồng cấu. Vậy $A' \in \mathsf{S}(\mathcal{K})$, và thu hẹp của $e^{-1} \circ h$ trên $A'$ là một đồng cấu toàn ánh lên $D$. Do đó $D \in \mathsf{HS}(\mathcal{K})$.

Để chứng minh $\mathsf{PS} \leq \mathsf{SP}$, cho $B \cong \prod_{i \in I} A_i$ với $A_i \in \mathsf{S}(\mathcal{K})$. Chọn các phép nhúng $e_i \colon A_i \to C_i$ với $C_i \in \mathcal{K}$, như trong @rem:hsp-witnesses. Ánh xạ $(a_i)_{i \in I} \mapsto (e_i(a_i))_{i \in I}$ là một đồng cấu theo từng tọa độ, và nó là đơn ánh vì mỗi $e_i$ là đơn ánh. Vậy $B$ nhúng được vào $\prod_{i \in I} C_i$, và $B \in \mathsf{SP}(\mathcal{K})$.

Để chứng minh $\mathsf{PH} \leq \mathsf{HP}$, cho $B \cong \prod_{i \in I} B_i$ với $B_i \in \mathsf{H}(\mathcal{K})$. Chọn các $A_i \in \mathcal{K}$ và các đồng cấu $h_i$ từ $A_i$ lên $B_i$, như trong @rem:hsp-witnesses. Ánh xạ $h$ với $h(a)_i = h_i(a_i)$ là một đồng cấu $\prod_{i \in I} A_i \to \prod_{i \in I} B_i$, theo từng tọa độ. Nó là toàn ánh: với $b \in \prod_{i \in I} B_i$, tiên đề chọn cho một $a_i \in h_i^{-1}(b_i)$ với mỗi $i$. Vậy $B \in \mathsf{HP}(\mathcal{K})$.
:::

::: definition def:hsp-variety (Đa tạp) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một **đa tạp các đại số**, gọi tắt là **đa tạp**, là một lớp đại số đóng với $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$.
:::

Đây không phải là đa tạp afin của A4 (@def:noeth-variety). Trong cuốn sách này, một đa tạp luôn là một lớp đại số. Các nhóm, các nhóm abel, các vành, các dàn và các đại số Boole, mỗi loại lập thành một đa tạp. Lớp mọi đại số của $\mathcal{L}$ cũng vậy.

::: theorem thm:hsp-tarski (Tarski) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Với mỗi lớp $\mathcal{K}$, lớp $\mathsf{HSP}(\mathcal{K})$ là một đa tạp, và nó nằm trong mọi đa tạp chứa $\mathcal{K}$.
:::

::: proof
Cho $\mathcal{V} \supseteq \mathcal{K}$ là một đa tạp. Theo tính đơn điệu, $\mathsf{HSP}(\mathcal{K}) \subseteq \mathsf{HSP}(\mathcal{V}) \subseteq \mathcal{V}$. Theo @prop:hsp-operator-rules,
$$ \mathsf{H}\,\mathsf{HSP} = \mathsf{HSP}, \quad \mathsf{S}\,\mathsf{HSP} \leq \mathsf{HSSP} = \mathsf{HSP}, \quad \mathsf{P}\,\mathsf{HSP} \leq \mathsf{HPSP} \leq \mathsf{HSPP} = \mathsf{HSP} . $$
:::

Ta viết $\mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K})$, gọi là *đa tạp sinh bởi* $\mathcal{K}$, và viết $\mathsf{V}(A)$ cho $\mathsf{V}(\{A\})$. Burris và Sankappanavar chứng minh cùng định lý này và đặt tên nó theo Tarski [@burrissankappanavar1981, Chapter II, Theorem 9.5, pp. 61-62]. @fig:hsp-operators cho thấy các quy tắc và dãy bao hàm kết thúc ở $\mathsf{V}(\mathcal{K})$.

::: figure fig:hsp-operators {fig=a14-hsp-operators width=0.85}
Các quy tắc của @prop:hsp-operator-rules. Mỗi mũi tên là một bao hàm đúng với mọi lớp $\mathcal{K}$. Hàng trên là dãy bao hàm kết thúc ở $\mathsf{V}(\mathcal{K})$.
:::

::: check chk:hsp-operators

1. Cho $\mathcal{K} = \{\mathbb{Z}\}$, nhóm $(\mathbb{Z}, +, -, 0)$. $\mathbb{Z}/2$ có thuộc $\mathsf{H}(\mathcal{K})$ không? $\mathbb{Z} \times \mathbb{Z}$ có thuộc $\mathsf{H}(\mathcal{K})$ không?
2. Dùng @prop:hsp-operator-rules để xác định xem $\mathsf{SP}(\mathcal{K})$ có đóng với $\mathsf{S}$ và với $\mathsf{P}$ không.
:::
