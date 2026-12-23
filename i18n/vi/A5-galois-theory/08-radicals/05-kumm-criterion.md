---
title: Tiêu chuẩn Galois
source: content/A5-galois-theory/08-radicals/05-kumm-criterion.md
source_hash: "39dc07e1"
translator: agent
reviewed_by: ""
---

Mục này chứng minh định lý mà A3 đã phát biểu trong Mục 10.3: một đa thức giải được bằng căn thức đúng khi nhóm Galois của nó giải được. Một chiều biến một tháp căn thành một dây chuyền nhóm con. Chiều kia biến một dây chuyền nhóm con thành một tháp căn. Cả hai chiều đều dùng định lý cơ bản, và cả hai đều cần các căn của đơn vị trước tiên.

## Làm cho một mở rộng căn thành Galois

Một tháp căn không nhất thiết kết thúc ở một mở rộng Galois, như $\mathbb{Q}(\sqrt[3]{2})$ cho thấy. Bước đầu tiên là thêm các liên hợp.

::: proposition prop:kumm-radical-galois-closure (Bao đóng chuẩn tắc của một mở rộng căn) {lean="none: phép dựng một bao đóng Galois vẫn là mở rộng căn thức dài và được để lại cho một lượt sau"}
Cho $K$ có đặc số 0 và cho $R/K$ là một mở rộng căn. Khi đó có một mở rộng căn $M/K$ với $R \subseteq M$ và $M/K$ là Galois. Hơn nữa, có thể chọn $M$ chứa một căn nguyên thủy bậc $n$ của đơn vị với mọi $n \geq 1$ cho trước.
:::

::: proof
Cho $K = K_0 \subseteq \dots \subseteq K_r = R$ là một tháp căn với $K_i = K_{i-1}(\alpha_i)$ và $\alpha_i^{n_i} \in K_{i-1}$. Cho $m_i$ là đa thức tối tiểu của $\alpha_i$ trên $K$, và cho $M$ là một trường phân rã trên $R$ của $f = (x^n - 1)m_1 \cdots m_r$. Vì $R$ sinh trên $K$ bởi các nghiệm của $f$, $M$ cũng là một trường phân rã của $f$ trên $K$. Vậy $M/K$ chuẩn tắc (@thm:sepn-normal-splitting) và tách được (@thm:sepn-char-zero), tức là Galois. Trong đặc số 0, đa thức $x^n - 1$ có $n$ nghiệm phân biệt trong $M$, và chúng tạo thành một nhóm cyclic (@prop:fab-field-cyclic), nên $M$ chứa một căn nguyên thủy bậc $n$ của đơn vị $\zeta$.

Cho $G = \operatorname{Gal}(M/K) = \{\tau_1, \dots, \tau_s\}$. Trường $M$ cũng là một trường phân rã của tích các nhân tử bất khả quy phân biệt của $f$, là một đa thức tách được. Vậy theo @prop:ftgt-transitive, mọi nghiệm của $m_i$ trong $M$ là $\tau_j(\alpha_i)$ với một $j$ nào đó. Vậy $M$ sinh trên $K$ bởi $\zeta$ và các phần tử $\tau_j(\alpha_i)$. Thêm chúng vào theo thứ tự
$$ \zeta, \ \tau_1(\alpha_1), \dots, \tau_s(\alpha_1), \ \tau_1(\alpha_2), \dots, \tau_s(\alpha_2), \ \dots, \ \tau_1(\alpha_r), \dots, \tau_s(\alpha_r) . $$
Ở đây $\zeta^n = 1 \in K$. Vì $\alpha_i^{n_i} \in K(\alpha_1, \dots, \alpha_{i-1})$, áp dụng $\tau_j$ cho
$$ \tau_j(\alpha_i)^{n_i} \in K(\tau_j(\alpha_1), \dots, \tau_j(\alpha_{i-1})) , $$
và trường này nằm trong trường sinh bởi các phần tử đứng trước trong danh sách. Vậy danh sách cho một tháp căn có đỉnh là $M$.
:::

Vậy một bao đóng chuẩn tắc của một mở rộng căn (@def:sepn-normal-closure) nằm trong một mở rộng căn Galois, và chính nó cũng là mở rộng căn, theo cùng chứng minh với $n = 1$.

## Định lý

::: theorem thm:kumm-criterion (Tiêu chuẩn Galois) {lean="none: Mathlib chỉ chứng minh chiều từ giải được bằng căn thức sang nhóm giải được, và chiều ngược lại được để lại cho một lượt sau"}
Cho $K$ là một trường có đặc số 0, cho $f \in K[x]$ khác hằng, và cho $L$ là một trường phân rã của $f$ trên $K$. Khi đó $f$ giải được bằng căn thức trên $K$ đúng khi $\operatorname{Gal}(L/K)$ giải được.
:::

Mở rộng $L/K$ là Galois, vì $L$ cũng là một trường phân rã của tích các nhân tử bất khả quy phân biệt của $f$, là một đa thức tách được. @fig:kumm-criterion đặt hai chiều của chứng minh cạnh nhau.

::: figure fig:kumm-criterion {fig=a5-kumm-criterion width=0.95}
Hai chiều của tiêu chuẩn Galois. Từ trái sang phải: một tháp căn $K \subseteq K(\zeta) \subseteq F_1 \subseteq \dots \subseteq M$ cho, theo định lý cơ bản, một dây chuyền nhóm con $G \supseteq H_0 \supseteq H_1 \supseteq \dots \supseteq 1$ với các thương abel. Từ phải sang trái: một dây chuyền nhóm con với các thương có cấp nguyên tố cho một tháp các trường cố định. Mỗi bước là một mở rộng Kummer khi đã có các căn của đơn vị.
:::

::: proof
*Căn thức cho một nhóm giải được.* Giả sử $L \subseteq R$ với $R/K$ là mở rộng căn, và cho $n_1, \dots, n_r$ là các số mũ của một tháp căn cho $R$. Cho $n = n_1 \cdots n_r$. Theo @prop:kumm-radical-galois-closure, $R \subseteq M$ với $M/K$ là Galois, và $M$ chứa một căn nguyên thủy bậc $n$ của đơn vị $\zeta$. Chứng minh của mệnh đề đó cho một tháp căn
$$ K \subseteq F_0 = K(\zeta) \subseteq F_1 \subseteq \dots \subseteq F_t = M $$
với $F_i = F_{i-1}(\beta_i)$ và $\beta_i^{e_i} \in F_{i-1}$, trong đó mỗi $e_i$ là một trong các $n_j$, nên $e_i$ chia hết $n$. Cho $G = \operatorname{Gal}(M/K)$ và $H_i = \operatorname{Gal}(M/F_i)$ với $0 \leq i \leq t$.

Bước $F_0/K$ là một trường phân rã của $x^n - 1$, nên nó là Galois. Mỗi $\tau$ trong nhóm của nó có $\tau(\zeta) = \zeta^{a_\tau}$ với $a_\tau \in (\mathbb{Z}/n)^\times$, và $\tau \mapsto a_\tau$ là một đồng cấu đơn ánh. Vậy $\operatorname{Gal}(F_0/K)$ là abel. Bước $F_i/F_{i-1}$ thêm $\beta_i$ với $\beta_i^{e_i} \in F_{i-1}$, và $F_{i-1}$ chứa căn nguyên thủy bậc $e_i$ của đơn vị $\zeta^{n/e_i}$. Theo @thm:kumm-pure, bước này là Galois với nhóm cyclic. (Nếu $\beta_i = 0$ thì bước này tầm thường.)

Bây giờ áp dụng định lý cơ bản (@thm:ftgt-fundamental) cho $M/F_{i-1}$, là Galois theo @prop:ftgt-galois-over-intermediate. Vì $F_i/F_{i-1}$ là Galois, $H_i$ chuẩn tắc trong $H_{i-1}$ và $H_{i-1}/H_i \cong \operatorname{Gal}(F_i/F_{i-1})$ là cyclic. Tương tự, $H_0$ chuẩn tắc trong $G$ với $G/H_0 \cong \operatorname{Gal}(F_0/K)$ là abel. Vậy
$$ G \supseteq H_0 \supseteq H_1 \supseteq \dots \supseteq H_t = 1 $$
là một dãy á chuẩn tắc với các nhân tử abel, và $G$ giải được (@def:solv-solvable). Cuối cùng $L/K$ là Galois, nên $\operatorname{Gal}(L/K) \cong G/\operatorname{Gal}(M/L)$ theo định lý cơ bản. Một thương của một nhóm giải được là giải được (@thm:solv-closure).

*Một nhóm giải được cho căn thức.* Giả sử $\operatorname{Gal}(L/K)$ giải được, và cho $n = [L : K]$. Cho $L'$ là một trường phân rã trên $L$ của $x^n - 1$. Khi đó $L'$ là một trường phân rã trên $K$ của $f \cdot (x^n - 1)$, nên $L'/K$ là Galois, và $L'$ chứa một căn nguyên thủy bậc $n$ của đơn vị $\zeta$. Cho $K' = K(\zeta)$ và $H = \operatorname{Gal}(L'/K')$.

Phép thu hẹp $\tau \mapsto \tau|_L$ ánh xạ $H$ vào $\operatorname{Gal}(L/K)$, vì $L/K$ chuẩn tắc. Nó là đơn ánh: $L'$ sinh trên $K'$ bởi các nghiệm của $f$, vốn nằm trong $L$, nên một phần tử của $H$ giữ cố định $L$ là phần tử đơn vị. Vậy $H$ đẳng cấu với một nhóm con của $\operatorname{Gal}(L/K)$. Do đó $H$ giải được theo @thm:solv-closure, và $\lvert H\rvert$ chia hết $n$ theo định lý Lagrange.

Theo @prop:solv-composition, $H$ có một dãy $H = H_0 \supseteq H_1 \supseteq \dots \supseteq H_s = 1$, mỗi nhóm chuẩn tắc trong nhóm đứng trước, với các thương cyclic có cấp nguyên tố $p_1, \dots, p_s$. Cho $E_i$ là trường cố định của $H_i$, để $K' = E_0 \subseteq E_1 \subseteq \dots \subseteq E_s = L'$ theo định lý cơ bản áp dụng cho $L'/K'$. Áp dụng nó lần nữa cho $L'/E_{i-1}$, có nhóm là $H_{i-1}$. Vì $H_i$ chuẩn tắc trong $H_{i-1}$, mở rộng $E_i/E_{i-1}$ là Galois với nhóm $H_{i-1}/H_i$, cyclic cấp $p_i$. Mỗi $p_i$ chia hết $\lvert H\rvert$, và số này chia hết $n$, nên $E_{i-1}$ chứa căn nguyên thủy bậc $p_i$ của đơn vị $\zeta^{n/p_i}$. Theo @thm:kumm-cyclic, $E_i = E_{i-1}(\beta_i)$ với $\beta_i^{p_i} \in E_{i-1}$. Vậy
$$ K \subseteq K(\zeta) \subseteq E_1 \subseteq \dots \subseteq E_s = L' $$
là một tháp căn, vì $\zeta^n = 1 \in K$. Nó kết thúc ở $L'$, trường chứa $L$. Vậy $f$ giải được bằng căn thức.
:::

Định lý này là **tiêu chuẩn Galois**. Nó đưa một câu hỏi về các công thức về một câu hỏi về các nhóm hữu hạn, mà @thm:solv-sn trả lời cho các nhóm đối xứng. @fig:kumm-radical-tower cho thấy bảng đối chiếu cho $x^5 - 2$.

::: figure fig:kumm-radical-tower {fig=a5-kumm-radical-tower width=0.9}
Tháp căn $\mathbb{Q} \subset \mathbb{Q}(\zeta_5) \subset \mathbb{Q}(\zeta_5, \sqrt[5]{2})$ của $x^5 - 2$, cạnh dây chuyền nhóm con $F_{20} \supset T \supset 1$ mà nó cho. Bước thứ nhất thêm một căn của đơn vị và có nhóm abel $F_{20}/T \cong \mathbb{Z}/4$. Bước thứ hai thêm một căn bậc năm và có nhóm cyclic $T \cong \mathbb{Z}/5$.
:::

## Các hệ quả

Mọi đa thức có bậc không quá 4 trên một trường có đặc số 0 đều giải được bằng căn thức. Nhóm Galois của nó hoán vị các nghiệm một cách trung thành, nên nó là một nhóm con của $S_4$, và $S_4$ giải được (@thm:solv-sn). @sec:kumm-cubic-quartic đi theo chứng minh và tìm ra các công thức.

Các phương trình thuần túy giải được bằng căn thức, đúng như phải thế, và các nhóm của chúng giải được theo @sec:kumm-pure. Với $x^5 - 2$, nhóm $F_{20}$ có dây chuyền $F_{20} \supset T \supset 1$.

Đa thức $x^5 - 4x + 2$ của A3 không giải được bằng căn thức trên $\mathbb{Q}$. A3 đã chỉ ra rằng nhóm của nó là $S_5$ từ hai sự kiện, mà nay đã được chứng minh. Thứ nhất, đa thức bất khả quy bậc 5, nên 5 chia hết cấp của nhóm của nó theo phần 3 của @prop:ftgt-transitive. Thứ hai, phép liên hợp phức ánh xạ tập các nghiệm vào chính nó, nên nó ánh xạ $L$ vào $L$ và cho một phần tử của nhóm. Vì $S_5$ không giải được (@thm:solv-sn), tiêu chuẩn Galois nói rằng không có công thức bằng căn thức nào cho các nghiệm. Chương 9 chứng minh điều tương tự cho phương trình tổng quát bậc 5 trở lên.

::: pitfall pit:kumm-roots-of-unity-first (Các căn của đơn vị đi trước)
Trong nửa sau của chứng minh, tháp bắt đầu bằng $K(\zeta)$. Không thể bỏ qua bước này. Trường bậc ba cyclic $L$ của $x^3 - 3x + 1$ có nhóm giải được $\mathbb{Z}/3$, nhưng $L$ không là mở rộng căn trên $\mathbb{Q}$ (@pit:kumm-contained). Tháp của nó $\mathbb{Q} \subset \mathbb{Q}(\omega) \subset \mathbb{Q}(\omega, \zeta_9)$ đi qua $\mathbb{Q}(\omega)$, nằm ngoài $L$.
:::

::: check chk:kumm-criterion
1. Tìm một mở rộng căn Galois của $\mathbb{Q}$ chứa $\mathbb{Q}(\sqrt[3]{2})$, theo chứng minh của @prop:kumm-radical-galois-closure.
2. Với $f = x^4 - 2$ trên $\mathbb{Q}$, có nhóm $D_4$ cấp 8, hãy viết một dây chuyền nhóm con với các thương cấp 2, và các trường tương ứng.
3. Vì sao nửa sau của chứng minh cần $\lvert H\rvert$ chia hết $n$?
:::
