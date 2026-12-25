---
title: "Sáu số tách thành một và năm"
source: content/G12-lie-groups/06-representations-su2/01-sutw-opening.md
source_hash: "3265fac9"
translator: agent
reviewed_by: ""
---

Viết một dạng toàn phương trên $\mathbb{R}^3$ là $Q(v) = v^{\mathsf{T}}Sv$ với một ma trận thực đối xứng $S$ cỡ $3 \times 3$. Một phép quay $R \in SO(3)$ di chuyển dạng cùng với vật: dạng mới là $v \mapsto Q(R^{-1}v)$, với ma trận
$$ R S R^{\mathsf{T}} . $$ {#eq:sutw-turn-form}
Các ma trận đối xứng tạo thành một không gian có số chiều $6$. Nó chứa hai không gian con mà mọi phép quay giữ bất biến: đường thẳng gồm các ma trận $cI$, và không gian $S_0$ gồm các ma trận đối xứng có vết $0$, có số chiều $5$. Mỗi $S$ là tổng của hai ma trận như vậy theo một cách duy nhất, $\frac13(\operatorname{tr} S)I$ và $S - \frac13(\operatorname{tr} S)I$.

::: proposition prop:sutw-five (Năm số không tách được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Các không gian con duy nhất của $S_0$ mà mọi phép quay giữ bất biến là $0$ và $S_0$.
:::

::: proof
Cho $W \ne 0$ là một không gian con như vậy, và cho $S \ne 0$ thuộc $W$. Có một cơ sở trực chuẩn gồm các vectơ riêng của $S$, và ta có thể đổi dấu một vectơ trong đó. Vậy có một phép quay $R$ sao cho $RSR^{\mathsf{T}} = \operatorname{diag}(a, b, c)$ thuộc $W$. Vì $a + b + c = 0$ và $S \ne 0$, ba số không cùng bằng nhau.

Một phép xoay góc $90^\circ$ quanh một trục tọa độ đổi chỗ hai phần tử của một ma trận đường chéo. Vậy ta có thể giả sử $a \ne b$. Khi đó $W$ chứa $\operatorname{diag}(a, b, c) - \operatorname{diag}(b, a, c) = (a - b)\operatorname{diag}(1, -1, 0)$, nghĩa là nó chứa dạng $x^2 - y^2$. Các phép xoay góc $90^\circ$ cũng dẫn đến $y^2 - z^2$. Phép xoay góc $45^\circ$ quanh trục $z$ đưa $x^2 - y^2$ đến $2xy$ hoặc $-2xy$. Tương tự, $W$ chứa $yz$ và $zx$. Các dạng $x^2 - y^2$, $y^2 - z^2$, $xy$, $yz$, $zx$ độc lập tuyến tính, nên $\dim W \ge 5$.
:::

Chứng minh này là một mẹo cho một không gian. Ta muốn một phương pháp cho mọi không gian mà các phép quay tác động lên.

::: example ex:sutw-elastic (Định luật đàn hồi)
Trong một vật rắn đàn hồi, năng lượng của một biến dạng nhỏ là một dạng toàn phương trên không gian các ma trận đối xứng, có số chiều $6$. Một dạng toàn phương theo $6$ biến có $6 \cdot 7/2 = 21$ hệ số. Vậy một tinh thể có thể cần $21$ số. Một vật liệu không có hướng ưu tiên có một định luật mà mọi phép quay bảo toàn. Nó cần bao nhiêu số? $21$ hệ số tách dưới $SO(3)$ thành các phần có các số chiều $1, 1, 5, 5, 9$ (@exr:sutw-elastic-law). Các phép quay chỉ giữ cố định các phần có số chiều $1$. Vậy hai số là đủ.
:::

Các số chiều $1, 5, 9$ là lẻ. Ta sẽ thấy rằng $SO(3)$ có một biểu diễn phức bất khả quy trong mỗi số chiều lẻ, và không có biểu diễn bất khả quy nào khác có số chiều hữu hạn.

::: check chk:sutw-opening
1. Tách dạng $3x^2 + 2xy$ thành một bội của $x^2 + y^2 + z^2$ và một dạng có vết $0$.
2. Các phép quay nào bảo toàn dạng $x^2 + y^2 - 2z^2$?
3. Không gian $S_0$ có tách dưới một nhóm nhỏ hơn, nhóm các phép xoay quanh trục $z$, hay không?
:::
