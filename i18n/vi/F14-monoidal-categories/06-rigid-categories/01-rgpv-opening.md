---
title: Kéo thẳng một sợi dây
source: content/F14-monoidal-categories/06-rigid-categories/01-rgpv-opening.md
source_hash: "2ff0721f"
translator: agent
reviewed_by: ""
---

Cho $V$ là một không gian vectơ trên $K$ với cơ sở $e_1, \dots, e_n$, và cho $e^1, \dots, e^n$ là [[dual-basis|cơ sở đối ngẫu]] của $V^*$. Ta xét phần tử
$$ u = \sum_i e_i \otimes e^i \in V \otimes V^* . $$ {#eq:rgpv-element}
Phần tử này có vẻ cần một cơ sở. Lấy $V = K^2$ và cơ sở mới $e'_1 = e_1$, $e'_2 = e_1 + e_2$. Cơ sở đối ngẫu của nó là $e'^1 = e^1 - e^2$, $e'^2 = e^2$, và ta có
$$ e'_1 \otimes e'^1 + e'_2 \otimes e'^2 = e_1 \otimes e^1 - e_1 \otimes e^2 + e_1 \otimes e^2 + e_2 \otimes e^2 = u . $$
Điều này không phải là ngẫu nhiên. Qua đẳng cấu $V \otimes V^* \cong \operatorname{Hom}(V, V)$, $w \otimes f \mapsto (v \mapsto f(v) w)$, của @thm:tp-hom, phần tử $u$ trở thành ánh xạ
$$ v \mapsto \sum_i e^i(v) \, e_i = v . $$ {#eq:rgpv-expansion}
Vậy $u$ là ánh xạ đồng nhất của $V$, được viết dưới dạng một tensor, và không có cơ sở nào tham gia vào đó.

## Công thức khai triển dưới dạng một hình

Có hai ánh xạ tuyến tính không cần cơ sở nào,
$$ \operatorname{coev} \colon K \to V \otimes V^* , \quad 1 \mapsto u , \qquad\qquad \operatorname{ev} \colon V^* \otimes V \to K , \quad f \otimes v \mapsto f(v) . $$
Bắt đầu với $v$, đặt $u$ vào bên trái nó, rồi co hai nhân tử cuối:
$$ v \mapsto \sum_i e_i \otimes e^i \otimes v \mapsto \sum_i e_i \, e^i(v) = v . $$
Trong một hình, $\operatorname{coev}$ là một cung có hai đầu ở dưới, và $\operatorname{ev}$ là một cung có hai đầu ở trên. Hợp thành là sợi uốn cong ở bên trái của @fig:rgpv-zigzag, và @eq:rgpv-expansion nói rằng nó bằng sợi thẳng. Ở bên phải của hình đó, $f \mapsto \sum_i f(e_i) \, e^i = f$ là khai triển của một phiếm hàm.

::: example ex:rgpv-matrices (Zigzag bằng ma trận)
Cho $V = K^2$. Sắp thứ tự các cơ sở là $e_1 \otimes e^1, e_1 \otimes e^2, e_2 \otimes e^1, e_2 \otimes e^2$ và $e^1 \otimes e_1, e^1 \otimes e_2, e^2 \otimes e_1, e^2 \otimes e_2$. Khi đó
$$ \operatorname{coev} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix} , \qquad \operatorname{ev} = \begin{pmatrix} 1 & 0 & 0 & 1 \end{pmatrix} . $$
Ánh xạ $1_V \otimes \operatorname{ev}$ có cỡ $2 \times 8$, và $\operatorname{coev} \otimes 1_V$ có cỡ $8 \times 2$. Dùng tích Kronecker, ta được
$$ (1_V \otimes \operatorname{ev}) (\operatorname{coev} \otimes 1_V) = \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 1 \end{pmatrix}^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
:::

## Chỗ nào không làm được

Với $V = K[x]$, tổng trong @eq:rgpv-element sẽ là vô hạn, và nó không phải là một phần tử của $V \otimes V^*$. Không có lựa chọn nào khác giúp được. Nếu $u = \sum_{i=1}^n w_i \otimes f_i$ là một phần tử bất kỳ và $\varepsilon \colon V^* \otimes V \to K$ là một ánh xạ tuyến tính bất kỳ, thì hợp thành đưa $v$ đến $\sum_i \varepsilon(f_i \otimes v) \, w_i$. Ảnh của nó có số chiều không quá $n$, nên nó không phải là ánh xạ đồng nhất.

Vậy hai ánh xạ này chọn ra các không gian hữu hạn chiều, và chúng làm điều đó mà không cần đến chữ "cơ sở". Định nghĩa này có nghĩa đối với một vật của mỗi phạm trù monoidal. Ở đó nó chọn ra những vật nào?

::: check chk:rgpv-opening
1. Cho $e'_1 = 2 e_1$ và $e'_2 = e_2$ trong $\mathbb{Q}^2$. Hãy tìm cơ sở đối ngẫu và kiểm tra rằng $\sum_i e'_i \otimes e'^i = u$.
2. Qua đẳng cấu $V \otimes V^* \cong \operatorname{Hom}(V, V)$, $u$ trở thành ma trận nào? Ma trận nào ứng với $e_1 \otimes e^2$?
3. Số $\sum_i e^i(e_i)$ bằng bao nhiêu?
:::
