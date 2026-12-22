---
title: "Hai đại số với một phạm trù dẫn xuất"
source: content/A10-homological-algebra/13-total-derived-functors/01-tdrf-opening.md
source_hash: "2b5de537"
translator: agent
reviewed_by: ""
---

## Ba đỉnh trên một hàng

Cho $k$ là một trường. Cho $R$ là vành các ma trận tam giác trên cỡ $3 \times 3$ trên $k$, với các ma trận đơn vị cơ sở $e_{ij}$, $i \leq j$. Một $R$-môđun trái $M$ là tổng trực tiếp của các không gian $M_i = e_{ii}M$, và $e_{12}$ và $e_{23}$ tác động như các ánh xạ tuyến tính
$$ M_3 \to M_2 \to M_1 . $$ {#eq:tdrf-row}
Vậy $R$ là đại số đường đi của một hàng gồm hai mũi tên, và các môđun của nó là các biểu diễn của quiver này (@prop:lmod-quiver-modules).

Các tích $e_{13}r$ và $re_{13}$ là các bội của $e_{13}$. Vậy $ke_{13}$ là một iđêan, và
$$ S = R/ke_{13} $$ {#eq:tdrf-relation}
là một đại số có số chiều $5$. Vì $e_{13} = e_{12}e_{23}$, một $S$-môđun trái là một hàng @eq:tdrf-row trong đó hợp thành là $0$.

::: example ex:tdrf-opening (Các môđun và chiều toàn cục)
Với $1 \leq i \leq j \leq 3$, cho $[i, j]$ là $R$-môđun có $k$ tại các đỉnh $i, \dots, j$ và $0$ ở nơi khác, trong đó các ánh xạ giữa các không gian $k$ là $1$. Sáu môđun này là các $R$-môđun không phân tích được có số chiều hữu hạn. Môđun xạ ảnh $P_j = Re_{jj}$ là $[1, j]$, nên $P_1 \subset P_2 \subset P_3$ và $[i, j] = P_j/P_{i-1}$ với $P_0 = 0$.

Với mọi $R$-môđun $M$, dãy
$$ 0 \to P_1 \otimes_k M_2 \oplus P_2 \otimes_k M_3 \to \bigoplus_{i=1}^{3} P_i \otimes_k M_i \to M \to 0 , \qquad x \otimes m \mapsto xe_{i,i+1} \otimes m - x \otimes e_{i,i+1}m , $$ {#eq:tdrf-standard}
là khớp, với $x \in P_i$ và $m \in M_{i+1}$ trong số hạng đầu. Vậy $\operatorname{gl.dim} R = 1$. Môđun $[2, 2] = P_2/P_1$ không xạ ảnh.

Trên $S$, mọi môđun này còn lại trừ $[1, 3]$. Các môđun xạ ảnh là $S_1 = [1, 1]$, $[1, 2]$ và $[2, 3]$. Môđun đơn $S_3 = [3, 3]$ có giải thức tối tiểu
$$ 0 \to [1, 1] \to [1, 2] \to [2, 3] \to S_3 \to 0 . $$ {#eq:tdrf-relation-resolution}
Vậy $\operatorname{Ext}^2_S(S_3, S_1) = k$. Hai môđun đơn kia có chiều xạ ảnh $0$ và $1$. Mọi môđun có một bộ lọc hữu hạn với các tầng nửa đơn, nên $\operatorname{gl.dim} S = 2$.
:::

Theo @prop:exto-morita không có tương đương nào giữa các $R$-môđun và các $S$-môđun. Một tương đương của các phạm trù dẫn xuất phải gửi một số môđun đến các phức.

## Một hàm tử phải làm gì

Một hàm tử cộng tính $F\colon \mathcal{A} \to \mathcal{B}$ tác động lên các phức và lên các lớp đồng luân. Nó tác động lên các phạm trù dẫn xuất mà không cần sửa chữa chỉ khi nó giữ các phức acyclic, tức là chỉ khi nó là khớp. Ta tìm hàm tử thay thế tốt nhất. Với một môđun $T$ có các tính chất tốt, ta áp dụng điều này cho $F = \operatorname{Hom}_R(T, -)$. Các giá trị là các môđun trên vành tự đồng cấu của $T$. Các phức $\mathbf{R}F(A)$ có nhiều hơn một nhóm đối đồng điều chính là thứ còn thiếu trong các phạm trù abel.

Câu trả lời cho câu hỏi mở đầu nằm trong Mục 13.7. Ở đó $T$ là một tổng của ba trong sáu môđun, vành tự đồng cấu của nó là $S$ với thứ tự của các tích bị đảo ngược, và $\mathbf{R}F$ là một tương đương $\mathsf{D}(R) \to \mathsf{D}(S)$.

::: check chk:tdrf-opening
1. Tìm $\dim \operatorname{Hom}_R([i, j], [i', j'])$ với $[i, j] = [1, 2]$ và mọi $[i', j']$.
2. $\operatorname{Hom}_R(P_j, -)$ có khớp không? $\operatorname{Hom}_R(P_j, M)$ là gì?
3. Kiểm tra rằng các số chiều trong @eq:tdrf-standard phù hợp với nhau tại đỉnh $1$.
:::
