---
title: "Giới hạn, hợp và ảnh theo từng giai đoạn"
source: content/F10-topos-theory/01-presheaf-categories/03-pshf-by-stages.md
source_hash: "296add39"
translator: agent
reviewed_by: ""
---

Tin vui đầu tiên về các tập biến thiên là các phép dựng của lý thuyết tập hợp làm việc từng giai đoạn một. Một tích của hai tiền bó có tại mỗi giai đoạn tích của hai tập hợp. Một tập con của một tiền bó có tại mỗi giai đoạn một tập con. Mục này chứng minh các sự kiện thuộc loại này mà các mục sau dùng, và tìm ra một sự kiện của lý thuyết tập hợp không còn đúng.

## Giới hạn và đối giới hạn

Cho $J$ là một phạm trù nhỏ và cho $D \colon J \to \mathsf{PSh}(\mathcal{C})$ là một biểu đồ. Theo @thm:lim-pointwise, một giới hạn của $D$ được tính tại từng giai đoạn. Tập của nó tại $c$ là giới hạn của các tập $D(i)(c)$. Một mũi tên $f \colon d \to c$ tác động lên nó theo cách duy nhất làm cho các phép chiếu là các ánh xạ giữa các tiền bó. Áp dụng cùng định lý ấy cho các hàm tử $\mathcal{C} \to \mathsf{Set}^{\mathrm{op}}$, ta được các đối giới hạn theo từng giai đoạn, vì $\mathsf{Set}$ có mọi đối giới hạn nhỏ (@prop:lim-set).

::: example ex:pshf-limits (Giới hạn theo từng giai đoạn)
1. Tiền bó cuối $1$ có một phần tử tại mỗi giai đoạn. Với các đồ thị, nó là một đỉnh với một khuyên. Với một tác động của một vị nhóm, nó là một điểm.
2. Tích $P \times Q$ có $(P \times Q)(c) = P(c) \times Q(c)$ và $(x, y) \cdot f = (x \cdot f, y \cdot f)$. Với các đồ thị, một cạnh của $X \times Y$ là một cặp cạnh, đi từ cặp các nguồn tới cặp các đích.
3. Tiền bó đầu $0$ rỗng tại mỗi giai đoạn. Một đối tích $P + Q$ có hợp rời $P(c) + Q(c)$ tại mỗi giai đoạn. Với các đồ thị, nó là hai đồ thị đặt cạnh nhau.
4. Một tích thớ của $\alpha \colon P \to R$ và $\beta \colon Q \to R$ có tại $c$ các cặp $(x, y)$ với $\alpha_c(x) = \beta_c(y)$.
:::

Các phần tử của $1$ đáng có một tên, vì chúng là các phần tử tồn tại tại mọi giai đoạn cùng một lúc.

::: definition def:pshf-global-element (Phần tử toàn cục) {lean="none: một phần tử toàn cục chỉ là một tên cho một ánh xạ từ vật cuối, và chương này không có liên kết với Lean"}
Một **phần tử toàn cục** của một tiền bó $P$ là một ánh xạ $1 \to P$.
:::

Một ánh xạ $1 \to P$ chọn một phần tử $x_c \in P(c)$ tại mỗi giai đoạn, với $x_c \cdot f = x_d$ với mỗi $f \colon d \to c$. Một phần tử toàn cục của một đồ thị là một đỉnh cùng một khuyên tại đỉnh ấy, tức là ảnh của đỉnh và khuyên của $1$. Một phần tử toàn cục của một $G$-tập là một điểm mà mỗi $g \in G$ giữ cố định. Vậy một tiền bó có nhiều phần tử có thể không có phần tử toàn cục nào: đồ thị $\mathsf{y}(E)$ có ba phần tử và không có phần tử toàn cục nào.

## Tiền bó con

::: definition def:pshf-subpresheaf (Tiền bó con) {lean="none: Mathlib có các tiền bó con dưới tên CategoryTheory.Subfunctor, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên $\mathcal{C}$. Một **tiền bó con** $A$ của $P$ là một họ các tập con $A(c) \subseteq P(c)$ đóng với phép hạn chế: nếu $x \in A(c)$ và $f \colon d \to c$ thì $x \cdot f \in A(d)$. Ta viết $A \subseteq P$, và viết $A \le B$ khi $A(c) \subseteq B(c)$ tại mỗi giai đoạn.
:::

Một tiền bó con lại là một tiền bó, với phép hạn chế của $P$, và phép bao hàm của nó là một ánh xạ giữa các tiền bó. Một tiền bó con của một đồ thị là một đồ thị con: một số đỉnh và một số cạnh, cùng với cả hai đầu mút của mỗi cạnh ấy. Một tiền bó con của một $G$-tập là một tập con mà $G$ đưa vào chính nó. Trong sổ tên, các thành viên tạo thành một tiền bó con, vì đã là thành viên thì vẫn là thành viên.

## Đơn cấu, toàn cấu và ảnh

Kết quả tiếp theo nói rằng đơn cấu, toàn cấu và ảnh đúng là như vẻ ngoài của chúng. Đơn cấu và toàn cấu được định nghĩa qua các ánh xạ đi vào và đi ra khỏi chúng, nên điều này cần một chứng minh.

::: proposition prop:pshf-mono-epi (Đơn cấu, toàn cấu và ảnh theo từng giai đoạn) {lean="none: Mathlib có phần 1 và phần 2 dưới tên NatTrans.mono_iff_mono_app và NatTrans.epi_iff_epi_app, và chương này không có liên kết với Lean"}
Cho $\alpha \colon P \to Q$ là một ánh xạ giữa các tiền bó trên $\mathcal{C}$.

1. $\alpha$ là một đơn cấu khi và chỉ khi mỗi $\alpha_c$ là đơn ánh.
2. $\alpha$ là một toàn cấu khi và chỉ khi mỗi $\alpha_c$ là toàn ánh.
3. Các tập $(\operatorname{im} \alpha)(c) = \alpha_c(P(c))$ tạo thành một tiền bó con của $Q$. Ánh xạ $\alpha$ là hợp thành của một toàn cấu $P \to \operatorname{im} \alpha$ và phép bao hàm $\operatorname{im} \alpha \to Q$.
4. Mỗi vật con của $Q$ (@def:aft-subobject) chứa đúng một phép bao hàm của một tiền bó con. Vậy các vật con của $Q$ tương ứng với các tiền bó con của $Q$, và thứ tự của các vật con là thứ tự $\le$.
:::

::: proof
Phần 1. Giả sử mỗi $\alpha_c$ là đơn ánh, và cho $\beta, \gamma \colon R \to P$ với $\alpha \beta = \alpha \gamma$. Tại mỗi giai đoạn $\alpha_c \beta_c = \alpha_c \gamma_c$, nên $\beta_c = \gamma_c$, và $\beta = \gamma$. Ngược lại, giả sử $\alpha$ là một đơn cấu, và cho $x, x' \in P(c)$ với $\alpha_c(x) = \alpha_c(x')$. Cho $\hat{x}, \hat{x}' \colon \mathsf{y}(c) \to P$ là các ánh xạ $f \mapsto x \cdot f$ và $f \mapsto x' \cdot f$. Khi đó $\alpha \hat{x}$ đưa $f$ tới $\alpha_c(x) \cdot f$, và $\alpha \hat{x}'$ cũng vậy. Vậy $\alpha \hat{x} = \alpha \hat{x}'$, do đó $\hat{x} = \hat{x}'$, và $x = \hat{x}_c(1_c) = x'$.

Phần 2. Giả sử mỗi $\alpha_c$ là toàn ánh, và cho $\beta, \gamma \colon Q \to R$ với $\beta \alpha = \gamma \alpha$. Mỗi $y \in Q(c)$ bằng $\alpha_c(x)$ với một $x$ nào đó, nên $\beta_c(y) = \gamma_c(y)$. Do đó $\beta = \gamma$. Ngược lại, giả sử $\alpha$ là một toàn cấu, và viết $I(c) = \alpha_c(P(c))$. Hãy dựng một tiền bó $Z$ gồm hai bản sao của $Q$ dán dọc theo $I$:
$$ Z(c) = \bigl(Q(c) \times \{0, 1\}\bigr) / \sim , \qquad (y, 0) \sim (y, 1) \text{ với } y \in I(c) . $$
Đặt $[y, i] \cdot f = [y \cdot f, i]$. Điều này được định nghĩa tốt, vì $y = \alpha_c(x)$ cho $y \cdot f = \alpha_d(x \cdot f) \in I(d)$, và nó tuân theo hai quy tắc của phép hạn chế. Các ánh xạ $\beta_c(y) = [y, 0]$ và $\gamma_c(y) = [y, 1]$ giao hoán với phép hạn chế, và $\beta \alpha = \gamma \alpha$, vì mỗi $\alpha_c(x)$ nằm trong $I(c)$. Vậy $\beta = \gamma$. Do đó $[y, 0] = [y, 1]$ với mỗi $y \in Q(c)$, và điều này nói rằng $y \in I(c)$. Vậy $\alpha_c$ là toàn ánh.

Phần 3. Với $x \in P(c)$ và $f \colon d \to c$ ta có $\alpha_c(x) \cdot f = \alpha_d(x \cdot f)$, nên $\operatorname{im} \alpha$ đóng với phép hạn chế. Ánh xạ $x \mapsto \alpha_c(x)$ từ $P$ vào $\operatorname{im} \alpha$ là toàn ánh tại mỗi giai đoạn, nên nó là một toàn cấu theo phần 2. Hợp thành của nó với phép bao hàm là $\alpha$.

Phần 4. Phép bao hàm của một tiền bó con là đơn ánh tại mỗi giai đoạn, nên nó là một đơn cấu theo phần 1. Cho $m \colon A \to Q$ là một đơn cấu. Mỗi $m_c$ là đơn ánh theo phần 1, nên tại mỗi giai đoạn $m$ là một song ánh từ $A$ lên $\operatorname{im} m$. Các song ánh ngược giao hoán với phép hạn chế, nên $m$ là một đẳng cấu lên $\operatorname{im} m$ (@thm:fnt-componentwise-iso). Vậy $[m]$ chứa phép bao hàm của $\operatorname{im} m$. Nếu $m' = m u$ với $u$ là một đẳng cấu, thì $\operatorname{im} m' = \operatorname{im} m$. Vậy vật con chỉ chứa một phép bao hàm. Cuối cùng, $m = m' u$ với một ánh xạ $u$ nào đó khi và chỉ khi $\operatorname{im} m \le \operatorname{im} m'$. Chiều từ trái sang phải là rõ ràng. Với chiều ngược lại, $u_c = (m'_c)^{-1} m_c$ là một ánh xạ giao hoán với phép hạn chế.
:::

Vậy từ nay một vật con của $P$ là một tiền bó con, và $\operatorname{Sub}(P)$ là tập các tiền bó con của $P$.

## Dàn các tiền bó con

::: proposition prop:pshf-sub-lattice (Các tiền bó con tạo thành một dàn đầy đủ) {lean="none: Mathlib có cấu trúc dàn đầy đủ của các tiền bó con trên CategoryTheory.Subfunctor, và chương này không có liên kết với Lean"}
Cho $P$ là một tiền bó trên $\mathcal{C}$. Các tiền bó con của $P$, sắp thứ tự theo $\le$, tạo thành một dàn đầy đủ. Giao $\bigwedge$ và hợp $\bigvee$ của một họ $(A_i)_{i \in I}$ được tính tại mỗi giai đoạn bằng giao và hợp của các tập:
$$ \Bigl(\bigwedge_i A_i\Bigr)(c) = \bigcap_i A_i(c) , \qquad \Bigl(\bigvee_i A_i\Bigr)(c) = \bigcup_i A_i(c) . $$
Với họ rỗng, giao là $P$ và hợp là tiền bó con rỗng. Các giao hữu hạn phân phối với mọi hợp: $A \wedge \bigvee_i B_i = \bigvee_i (A \wedge B_i)$.
:::

::: proof
Cho $x \in \bigcap_i A_i(c)$ và $f \colon d \to c$. Khi đó $x \cdot f \in A_i(d)$ với mỗi $i$, nên các giao tạo thành một tiền bó con. Cho $x \in \bigcup_i A_i(c)$. Khi đó $x \in A_j(c)$ với một $j$ nào đó, nên $x \cdot f \in A_j(d)$, và các hợp tạo thành một tiền bó con. Thứ tự là quan hệ bao hàm tại mỗi giai đoạn. Vậy giao theo từng giai đoạn là cận dưới lớn nhất và hợp theo từng giai đoạn là cận trên nhỏ nhất, kể cả với họ rỗng. Luật phân phối đúng tại mỗi giai đoạn, vì với các tập hợp ta có $A(c) \cap \bigcup_i B_i(c) = \bigcup_i (A(c) \cap B_i(c))$.
:::

Với các tập hợp, dàn các tập con có thêm một tính chất: mỗi tập con có một phần bù. Với các tiền bó, phần bù tại mỗi giai đoạn không nhất thiết đóng với phép hạn chế. Trong sổ tên, những người không phải thành viên của hôm nay là Cy và Dee. Ngày mai Cy là thành viên, nên những người không phải thành viên không tạo thành một tiền bó con. Mục 1.7 nghiên cứu cái thay thế cho phần bù.

## Một toàn cấu không có nghịch đảo phải

Trong phạm trù các tập hợp, mỗi toàn ánh có một nghịch đảo phải, nhờ tiên đề chọn. Với các tiền bó điều này không còn đúng, và lý do không phải là thiếu tiên đề chọn. Một nghịch đảo phải cần tôn trọng phép hạn chế tại mọi giai đoạn cùng một lúc, và các giai đoạn có thể mâu thuẫn với nhau.

::: example ex:pshf-epi-graph (Một toàn cấu đồ thị không có nghịch đảo phải)
Cho $P$ là đồ thị có hai cạnh tách rời $u \colon 0 \to 1$ và $v \colon 2 \to 3$. Cho $Q$ là đường đi $x \to y \to z$ với các cạnh $a$ và $b$. Cho $p \colon P \to Q$ đưa $u$ tới $a$ và $v$ tới $b$, và do đó đưa các đỉnh $0, 1, 2, 3$ tới $x, y, y, z$. Khi đó $p$ là toàn ánh trên các đỉnh và trên các cạnh, nên nó là một toàn cấu theo @prop:pshf-mono-epi. Một nghịch đảo phải $q$ sẽ đưa $a$ tới $u$ và $b$ tới $v$. Khi đó $q(y)$ sẽ là đích của $u$ và là nguồn của $v$, nên $q(y) = 1$ và $q(y) = 2$. Vậy $p$ không có nghịch đảo phải. Thật ra không có ánh xạ đồ thị nào từ $Q$ vào $P$, vì $P$ không có đường đi độ dài hai. Ánh xạ $p$ được vẽ trong @fig:pshf-epi-graph.
:::

::: figure fig:pshf-epi-graph {fig=f10-pshf-epi-graph width=0.7}
Một toàn cấu đồ thị không có nghịch đảo phải. Ánh xạ $p$ dán đích $1$ của $u$ với nguồn $2$ của $v$. Tại mỗi giai đoạn nó là toàn ánh, nhưng một nghịch đảo phải sẽ phải cắt đỉnh $y$ làm hai. Chương trình kiểm tra rằng $p$ là một ánh xạ đồ thị và là toàn ánh tại cả hai giai đoạn, và rằng không có ánh xạ đồ thị $Q \to P$ nào.
:::

::: check chk:pshf-by-stages
1. Hãy vẽ tích $\mathsf{y}(E) \times \mathsf{y}(E)$ của các đồ thị. Nó có bao nhiêu đỉnh và bao nhiêu cạnh?
2. Hãy tìm mọi phần tử toàn cục của đồ thị có một đỉnh và hai khuyên.
3. Liệt kê các đồ thị con của $\mathsf{y}(E)$. Những đồ thị con nào có phần bù là một đồ thị con?
4. Một ánh xạ đồ thị là đơn ánh trên các cạnh nhưng không đơn ánh trên các đỉnh. Nó có phải là một đơn cấu không?
:::
