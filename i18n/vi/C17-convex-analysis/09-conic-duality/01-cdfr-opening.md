---
title: "Một quy hoạch nửa xác định có hai giá trị"
source: content/C17-convex-analysis/09-conic-duality/01-cdfr-opening.md
source_hash: "3ccc3d29"
translator: agent
reviewed_by: ""
---

Cực tiểu hóa $x_1$ với ràng buộc
$$ M(x) = \begin{bmatrix} 0 & x_1 & 0 \\ x_1 & x_2 & 0 \\ 0 & 0 & x_1 + 1 \end{bmatrix} \succeq 0 . $$ {#eq:cdfr-opening}
Một ma trận nửa xác định dương có một số không trên đường chéo thì có một hàng bằng không tại vị trí đó. Thật vậy, nếu $X_{ii} = 0$, thì định thức con chính cấp $2 \times 2$ $X_{ii} X_{jj} - X_{ij}^2 \ge 0$ cho $X_{ij} = 0$ với mỗi $j$. Ở đây $M_{11} = 0$, nên $x_1 = 0$. Khi đó $M(x) = \operatorname{diag}(0, x_2, 1)$, và ma trận này nửa xác định dương khi và chỉ khi $x_2 \ge 0$. Vậy giá trị nhỏ nhất là $0$, và nó đạt được tại mỗi điểm $(0, x_2)$ với $x_2 \ge 0$.

Ta viết quy hoạch này dưới dạng @eq:cprg-pair, với $E = \mathbb{S}^3$, $K = K^* = \mathbb{S}^3_+$ và $F = \mathbb{R}^2$. Lấy
$$ C = E_{33} , \quad A_1 = -(E_{12} + E_{21} + E_{33}) , \quad A_2 = -E_{22} , \quad b = (-1, 0) . $$
Khi đó $C - y_1 A_1 - y_2 A_2 = M(y)$, và cực tiểu hóa $y_1$ cũng là cực đại hóa $\langle b, y \rangle = -y_1$. Vậy @eq:cdfr-opening là quy hoạch (D), và $d = 0$. Quy hoạch (P) là
$$ p = \inf \{ X_{33} : 2 X_{12} + X_{33} = 1 , \ X_{22} = 0 , \ X \succeq 0 \} . $$
Ràng buộc $X_{22} = 0$ làm cho hàng thứ hai của $X$ bằng không, nên $X_{12} = 0$ và $X_{33} = 1$. Vậy mỗi $X$ chấp nhận được có giá trị $1$, và $p = 1$ đạt được tại $X = E_{33}$. Theo cách viết ở đầu mục, giá trị nhỏ nhất của $x_1$ là $0$, còn quy hoạch đối ngẫu của nó, $\max \{ -X_{33} : 2 X_{12} + X_{33} = 1 , \ X_{22} = 0 , \ X \succeq 0 \}$, có giá trị $-1$.

Cả hai quy hoạch đều có nghiệm, và hai giá trị chênh nhau $1$. Đối ngẫu yếu (@prop:cprg-weak-duality) cho $\langle C, X \rangle - \langle b, y \rangle = \langle M(y), X \rangle \ge 0$. Với $X = E_{33}$ và $y = 0$, đại lượng này là $\langle \operatorname{diag}(0, 0, 1), E_{33} \rangle = 1$, và không có cặp điểm chấp nhận được nào cho kết quả tốt hơn. Một [[linear-program|quy hoạch tuyến tính]] không bao giờ như vậy. Nếu cả hai phía có điểm chấp nhận được, thì cả hai có nghiệm, với các giá trị bằng nhau (@thm:lpsx-duality).

Khe này đến từ đâu? Không phía nào có điểm chấp nhận được trong phần trong của nón. Mỗi $M(y)$ chấp nhận được có phần tử $0$ tại $(1, 1)$, và mỗi $X$ chấp nhận được có phần tử $0$ tại $(2, 2)$. Vậy mọi $X$ chấp nhận được nằm trong tập
$$ \mathcal{F} = \{ X \succeq 0 : X e_2 = 0 \} , $$
và tập này là một mặt của $\mathbb{S}^3_+$. Nếu ta thay $\mathbb{S}^3_+$ bằng $\mathcal{F}$ trong (P), thì không có gì thay đổi. Nhưng nón đối ngẫu của $\mathcal{F}$ lớn hơn $\mathbb{S}^3_+$: đó là tập các $S$ có ma trận con $2 \times 2$ trên các hàng và cột $1$ và $3$ nửa xác định dương. Trong quy hoạch đối ngẫu mới này, ràng buộc lên $M(y)$ chỉ đòi hỏi $\operatorname{diag}(0, 1 + y_1) \succeq 0$, tức là $y_1 \ge -1$. Vậy giá trị đối ngẫu mới là $\sup (-y_1) = 1 = p$. Thay đổi nhỏ của nón để loại bỏ khe chính là việc thay $\mathbb{S}^3_+$ bằng một mặt của nó. @sec:cdfr-reduction biến việc này thành một phương pháp.

@sec:cdfr-duality chứng minh định lý đối ngẫu khi một phía có điểm ngặt. @sec:cdfr-infeasible phân loại các quy hoạch không có điểm chấp nhận được, và @sec:cdfr-closed liên hệ khe với tính đóng của ảnh của một nón. @sec:cdfr-faces nghiên cứu các mặt, @sec:cdfr-reduction thu nhỏ nón về mặt nhỏ nhất, và @sec:cdfr-ramana gộp mọi bước vào một quy hoạch nửa xác định duy nhất. @sec:cdfr-errors cho thấy các số trong một hệ nửa xác định có thể rất lớn, và sai số có thể giảm chậm.

::: check chk:cdfr-opening
1. Kiểm tra rằng $C - y_1 A_1 - y_2 A_2 = M(y)$.
2. Với $y = (0, 5)$ và $X = E_{33}$, hãy tính $\langle M(y), X \rangle$, rồi so sánh với $\langle C, X \rangle - \langle b, y \rangle$.
3. Chứng minh rằng $E_{11} + E_{33}$ và $E_{11} + E_{13} + E_{31} + E_{33}$ chấp nhận được cho (P), và mỗi ma trận này nằm trong $\mathcal{F}$.
:::
