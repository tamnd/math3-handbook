---
title: "Vành địa phương chính quy là miền nguyên"
label: sec:rlr-domain
source: content/A7-commutative-algebra/11-regular-local-rings/04-rlr-domain.md
source_hash: "8993129a"
translator: agent
reviewed_by: ""
---

Vành địa phương của hai trục $xy = 0$ tại gốc tọa độ không phải là miền nguyên, và nó có chiều $1$ cùng chiều nhúng $2$. Hai thành phần cùng đi qua một điểm buộc phải có thêm một phương tiếp xúc. Ta chứng minh rằng điều này đúng trong trường hợp tổng quát: một vành địa phương chính quy là một miền nguyên, nên chỉ có một thành phần đi qua một điểm chính quy. @prop:rlr-completion sẽ loại trừ cả trường hợp hai nhánh của cùng một thành phần.

## Một phần tử để chia

Chứng minh chia cho một phần tử $x$ của $\mathfrak{m}$ và dùng quy nạp theo chiều. Vành thương $A/(x)$ có chiều nhúng giảm đi một nếu $x \notin \mathfrak{m}^2$. Chiều của nó giảm đi một nếu $x$ tránh các iđêan nguyên tố tối tiểu. Ta cần cả hai điều cùng lúc. Tính chất tránh nguyên tố (@prop:kpit-avoidance) không cho ngay điều này, vì $\mathfrak{m}^2$ không phải là một iđêan nguyên tố.

::: lemma lem:rlr-avoid (Tránh các iđêan nguyên tố và bình phương)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương với $\mathfrak{m} \ne \mathfrak{m}^2$, và cho $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ là các iđêan nguyên tố khác $\mathfrak{m}$. Khi đó có một $x \in \mathfrak{m}$ nằm ngoài $\mathfrak{m}^2$ và nằm ngoài mọi $\mathfrak{p}_i$.
:::

::: proof
Ta có thể bỏ đi mỗi $\mathfrak{p}_i$ nằm trong một iđêan khác của dãy, nên giả sử giữa chúng không có bao hàm thức nào. Chọn $y \in \mathfrak{m}$ với $y \notin \mathfrak{m}^2$. Đánh số các iđêan nguyên tố sao cho $y \in \mathfrak{p}_i$ với $i \le s$ và $y \notin \mathfrak{p}_i$ với $i > s$. Đặt
$$ J = \mathfrak{m}^2 \cap \mathfrak{p}_{s+1} \cap \dots \cap \mathfrak{p}_r . $$
Cho $i \le s$. Một iđêan nguyên tố chứa giao $J$ thì chứa $\mathfrak{m}^2$ hoặc chứa một $\mathfrak{p}_j$ nào đó với $j > s$. Khả năng thứ nhất sẽ cho $\mathfrak{m} \subseteq \mathfrak{p}_i$, và khả năng thứ hai đã bị loại trừ. Vậy $J \not\subseteq \mathfrak{p}_i$. Theo @prop:kpit-avoidance, có $z \in J$ nằm ngoài $\mathfrak{p}_1, \dots, \mathfrak{p}_s$. Với $s = 0$, lấy $z = 0$.

Đặt $x = y + z$. Vì $z \in \mathfrak{m}^2$, ta có $x \notin \mathfrak{m}^2$. Với $i \le s$ ta có $y \in \mathfrak{p}_i$ và $z \notin \mathfrak{p}_i$. Với $i > s$ ta có $z \in \mathfrak{p}_i$ và $y \notin \mathfrak{p}_i$. Trong cả hai trường hợp $x \notin \mathfrak{p}_i$.
:::

::: lean lem:rlr-avoid
:::

## Định lý

::: theorem thm:rlr-domain (Vành địa phương chính quy là miền nguyên)
Mọi vành địa phương chính quy đều là miền nguyên.
:::

::: proof
Ta dùng quy nạp theo $d = \dim A$: ta chia cho một $x$ thích hợp, rồi chứng minh rằng một iđêan nguyên tố tối tiểu bằng $0$ nhờ bổ đề Nakayama.

Cho $d = 0$. Khi đó $\operatorname{edim} A = 0$, nên $\mathfrak{m} = 0$ và $A$ là một trường.

Cho $d \ge 1$. Khi đó $\operatorname{edim} A = d \ne 0$, nên $\mathfrak{m} \ne \mathfrak{m}^2$. Vành $A$ có hữu hạn iđêan nguyên tố tối tiểu (@thm:prsp-components). Không iđêan nào trong chúng là $\mathfrak{m}$, vì nếu không thì $\mathfrak{m}$ sẽ là iđêan nguyên tố duy nhất và $d = 0$. Vậy @lem:rlr-avoid cho một $x \in \mathfrak{m}$ nằm ngoài $\mathfrak{m}^2$ và nằm ngoài mọi iđêan nguyên tố tối tiểu.

Đặt $B = A/(x)$. Một iđêan nguyên tố $\mathfrak{p}$ với $\dim A/\mathfrak{p} = d$ là tối tiểu, nên nó không chứa $x$, và $\dim B = d - 1$ theo @prop:hsam-hypersurface. Theo @lem:rlr-cut, ta cũng có $\operatorname{edim} B = d - 1$. Vậy $B$ chính quy, và theo giả thiết quy nạp nó là một miền nguyên. Do đó $(x)$ là một iđêan nguyên tố của $A$.

Iđêan nguyên tố $(x)$ chứa một iđêan nguyên tố tối tiểu $\mathfrak{p}$ của $A$, và $x \notin \mathfrak{p}$. Cho $a \in \mathfrak{p}$. Khi đó $a = xb$ với một $b \in A$. Vì $\mathfrak{p}$ là nguyên tố và $x \notin \mathfrak{p}$, ta có $b \in \mathfrak{p}$. Vậy $\mathfrak{p} = x\mathfrak{p} \subseteq \mathfrak{m}\mathfrak{p}$, và $\mathfrak{p} = 0$ theo bổ đề Nakayama (A6, @thm:jrad-nakayama). Vì $0$ là một iđêan nguyên tố, $A$ là một miền nguyên.
:::

::: lean thm:rlr-domain
:::

Điều ngược lại sai: vành địa phương của đường cong lùi tại gốc tọa độ là một miền nguyên và không chính quy. Định lý này có ý nghĩa trong hình học. Nếu hai thành phần của một đa tạp cùng đi qua một điểm, thì vành địa phương tại điểm này có hai iđêan nguyên tố tối tiểu, nên nó không chính quy.

::: example ex:rlr-two-branches (Đường cong nút và hai trục)
Tại gốc tọa độ, hai trục $xy = 0$ có hai iđêan nguyên tố tối tiểu, $(x)$ và $(y)$, nên vành địa phương không chính quy. Đường cong nút $y^2 = x^2 + x^3$ tinh tế hơn. Vành địa phương của nó là một miền nguyên, vì $x^2(1 + x)$ không phải là một bình phương trong $k(x)$. Trong đầy đủ hóa, $1 + x$ có một căn bậc hai $g$ khi $\operatorname{char} k \ne 2$ (@prop:acmp-hensel). Ở đó $(y - xg)(y + xg) = 0$, và không nhân tử nào bằng $0$, vì phương trình không có phần tuyến tính. Vậy hai nhánh lộ ra.
:::

::: check chk:rlr-domain
1. Trong chứng minh, điều kiện $x \notin \mathfrak{m}^2$ được dùng ở đâu, và điều kiện $x \notin \mathfrak{p}$ được dùng ở đâu?
2. Cho $A$ là vành địa phương của $k[x, y]/(x^2, xy)$ tại gốc tọa độ. Tính $\dim A$ và $\operatorname{edim} A$. Phần tử nào cho thấy $A$ không phải là một miền nguyên?
3. Vành địa phương của $k[x, y, z]/(xz, yz)$ tại gốc tọa độ có thể chính quy không?
:::
