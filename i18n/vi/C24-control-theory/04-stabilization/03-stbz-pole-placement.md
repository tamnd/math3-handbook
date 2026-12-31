---
title: Nhiều đầu vào
source: content/C24-control-theory/04-stabilization/03-stbz-pole-placement.md
source_hash: "ca4e6623"
translator: agent
reviewed_by: ""
---

Với một đầu vào, độ lợi đặt các nghiệm là duy nhất. Với hai đầu vào, số độ lợi nhiều hơn số hệ số, và công thức Ackermann không áp dụng trực tiếp được. Một trường hợp nhỏ chỉ ra lối thoát. Cho $A = 0$ và $B = I$ trong $\mathbb{R}^{2 \times 2}$, sao cho $x_1' = u_1$ và $x_2' = u_2$. Nếu ta chỉ dùng đầu vào thứ nhất, cặp $(A, e_1)$ không điều khiển được. Nhưng nếu trước hết ta đưa $x_1$ vào đầu vào thứ hai, $u_2 = x_1 + \dots$, thì đầu vào thứ nhất tới được $x_2$ qua $x_1$, và một đầu vào là đủ.

## Bổ đề Heymann

::: lemma lem:stbz-heymann (Bổ đề Heymann) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A, B)$ là một cặp điều khiển được với $A \in \mathbb{R}^{n \times n}$ và $B \in \mathbb{R}^{n \times m}$, và cho $b = Bv$ với $v \in \mathbb{R}^m$ và $b \ne 0$. Khi đó có một ma trận $F \in \mathbb{R}^{m \times n}$ sao cho cặp một đầu vào $(A + BF, b)$ điều khiển được.
:::

Mệnh đề này là **bổ đề Heymann**. Nó đưa trường hợp nhiều đầu vào về trường hợp một đầu vào.

::: proof
Ta dựng các vectơ $x_1, x_2, \dots$ từng bước một. Đặt $x_1 = b$. Khi $x_1, \dots, x_k$ độc lập tuyến tính, gọi $X_k$ là không gian con sinh bởi chúng. Nếu có một $u_k \in \mathbb{R}^m$ với $A x_k + B u_k \notin X_k$, chọn một $u_k$ như vậy và đặt $x_{k+1} = A x_k + B u_k$. Khi đó $x_1, \dots, x_{k+1}$ lại độc lập. Vì có nhiều nhất $n$ vectơ độc lập, phép dựng dừng tại một $k \le n$ nào đó, tại đó $A x_k + B u \in X_k$ với mọi $u \in \mathbb{R}^m$.

Ta chỉ ra rằng $X_k = \mathbb{R}^n$. Với $u = 0$ ta được $A x_k \in X_k$. Khi đó $Bu = (A x_k + Bu) - A x_k \in X_k$ với mọi $u$, nên $\operatorname{im} B \subseteq X_k$. Với $j < k$ ta có $A x_j = x_{j+1} - B u_j \in X_k$. Vậy $A X_k \subseteq X_k$. Một không gian con bất biến dưới $A$ chứa $\operatorname{im} B$ thì chứa mọi cột của $A^i B$, và do đó chứa ảnh của $\mathcal{C}(A, B)$. Theo @thm:ctrb-kalman ảnh này là $\mathbb{R}^n$. Vậy $X_k = \mathbb{R}^n$, $k = n$, và $x_1, \dots, x_n$ là một cơ sở.

Một ánh xạ tuyến tính được xác định bởi các giá trị của nó trên một cơ sở. Cho $F$ là ma trận với $F x_j = u_j$ với $j = 1, \dots, n - 1$ và $F x_n = 0$; giá trị nào của $F x_n$ cũng được. Khi đó $(A + BF) x_j = A x_j + B u_j = x_{j+1}$ với $j < n$. Vậy $(A + BF)^{j-1} b = x_j$ với $j = 1, \dots, n$, và $\mathcal{C}(A + BF, b) = [x_1, \dots, x_n]$ có hạng $n$. Theo @thm:ctrb-kalman cặp $(A + BF, b)$ điều khiển được.
:::

::: example ex:stbz-heymann (Hai bộ tích phân)
Cho $A = 0$ và $B = I$ trong $\mathbb{R}^{2 \times 2}$, và $b = e_1$. Khi đó $x_1 = e_1$ và $A x_1 + B u = u$, nên $u_1 = e_2$ cho $x_2 = e_2$. Ánh xạ $F$ có $F e_1 = e_2$ và $F e_2 = 0$:
$$ F = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix} , \qquad A + BF = F , \qquad \mathcal{C}(F, e_1) = I . $$
Bây giờ đặt các nghiệm $-1$ và $-2$ cho cặp $(F, e_1)$, nên $p(s) = s^2 + 3s + 2$. Ở đây $p(F) = F^2 + 3F + 2I$ có các hàng $(2, 0)$ và $(3, 2)$, và @eq:stbz-ackermann cho $k = -(0, 1) \, p(F) = (-3, -2)$. Với $K = F + e_1 k$,
$$ K = \begin{bmatrix} -3 & -2 \\ 1 & 0 \end{bmatrix} , \qquad \det(sI - A - BK) = s^2 + 3s + 2 . $$
Luật điều khiển là $u_1 = -3 x_1 - 2 x_2$ và $u_2 = x_1$. Độ lợi đường chéo $\operatorname{diag}(-1, -2)$ cho cùng đa thức đó, nên với hai đầu vào độ lợi không duy nhất.
:::

## Phép đặt cực điểm

::: theorem thm:stbz-pole-placement (Phép đặt cực điểm) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $A \in \mathbb{R}^{n \times n}$ với $n \ge 1$ và $B \in \mathbb{R}^{n \times m}$. Các điều sau tương đương.

1. Với mọi đa thức monic thực $p$ bậc $n$ có một $K \in \mathbb{R}^{m \times n}$ với $\det(sI - A - BK) = p(s)$.
2. Cặp $(A, B)$ điều khiển được.
:::

Hướng chứng minh có bốn bước.

1. Nếu $(A, B)$ không điều khiển được, phép phân tích của @thm:ctrb-decomposition giữ lại một khối $A_{22}$ mà không độ lợi nào thay đổi được.
2. Do đó $\chi_{A_{22}}$ chia hết mọi $\chi_{A + BK}$, và một đa thức mà mọi nghiệm đều khác các trị riêng của $A_{22}$ nằm ngoài tầm với.
3. Nếu $(A, B)$ điều khiển được, @lem:stbz-heymann cho một đầu vào $b$ và một độ lợi $F$ với $(A + BF, b)$ điều khiển được.
4. @thm:stbz-ackermann đặt các nghiệm cho $(A + BF, b)$, và hai độ lợi cộng lại với nhau.

::: proof
Từ 1 suy ra 2. Giả sử $(A, B)$ không điều khiển được. Theo @thm:ctrb-decomposition có một $r < n$ và một ma trận khả nghịch $S$ với
$$ S^{-1} A S = \begin{bmatrix} A_{11} & A_{12} \\ 0 & A_{22} \end{bmatrix} , \qquad S^{-1} B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix} , $$
trong đó $A_{11}$ cỡ $r \times r$ và $A_{22}$ có cỡ $n - r \ge 1$. Điều này bao gồm cả $B = 0$, khi đó $r = 0$ và $A_{22} = A$. Với một độ lợi $K$, viết $KS = [K_1, K_2]$, với $K_1$ có $r$ cột. Khi đó
$$ S^{-1} (A + BK) S = \begin{bmatrix} A_{11} + B_1 K_1 & A_{12} + B_1 K_2 \\ 0 & A_{22} \end{bmatrix} . $$
Định thức của một ma trận tam giác khối là tích các định thức của các khối trên đường chéo của nó, nên $\chi_{A + BK} = \chi_{A_{11} + B_1 K_1} \, \chi_{A_{22}}$. Vậy $\chi_{A_{22}}$ chia hết $\chi_{A + BK}$ với mọi $K$. Cho $\mu \in \mathbb{C}$ là một nghiệm của đa thức $\chi_{A_{22}}$, và cho $c = |\mu| + 1$. Khi đó $c$ thực và $c \ne \mu$, nên đa thức monic thực $p(s) = (s - c)^n$ có $p(\mu) \ne 0$. Vậy $\chi_{A_{22}}$ không chia hết $p$, và không $K$ nào cho $\chi_{A + BK} = p$. Điều này mâu thuẫn với 1.

Từ 2 suy ra 1. Cho $(A, B)$ điều khiển được. Khi đó $B \ne 0$, vì $\mathcal{C}(A, 0) = 0$ có hạng $0 < n$. Chọn một cột $b = B e_i \ne 0$ của $B$. Theo @lem:stbz-heymann có một $F$ với $(A + BF, b)$ điều khiển được. Cho $p$ là một đa thức monic thực bậc $n$. Theo @thm:stbz-ackermann có một hàng $k$ với $\det(sI - (A + BF) - bk) = p(s)$. Đặt $K = F + e_i k$. Khi đó $A + BK = (A + BF) + B e_i k = (A + BF) + bk$, nên $\det(sI - A - BK) = p(s)$.
:::

Phần thứ nhất của chứng minh nói nhiều hơn thế. Các nghiệm của đa thức $\chi_{A_{22}}$ là như nhau với mọi độ lợi: một luật điều khiển $u = Kx$ chỉ dời được các nghiệm của phần điều khiển được. Câu thứ nhất của @thm:ctrb-hautus nói rằng các nghiệm cố định này là các $\lambda$ với $\operatorname{rank} [\lambda I - A, B] < n$.

## Khi thiếu một giả thiết

Cách chọn $F$ trong @lem:stbz-heymann là cần thiết. Cho $A = I$ và $B = I$ trong $\mathbb{R}^{2 \times 2}$. Cặp $(A, B)$ điều khiển được, nhưng với mỗi $b \ne 0$ cặp $(A, b)$ thì không: $\mathcal{C}(I, b) = [b, b]$ có hạng $1$. Vậy ở đây $F = 0$ không bao giờ dùng được, và một độ lợi $F$ trộn hai trạng thái với nhau là cần thiết.

Tính điều khiển được là cần thiết trong định lý. Cho $A = I$ trong $\mathbb{R}^{2 \times 2}$ và $b = e_1$. Với $K = (k_1, k_2)$, ma trận $A + bK$ có hàng thứ hai $(0, 1)$, nên
$$ \det(sI - A - bK) = (s - 1 - k_1)(s - 1) . $$
Mọi vòng kín đều giữ nghiệm $1$, và không độ lợi nào làm hệ ổn định.

## Cái giá của các nghiệm nhanh

Định lý cho phép ta đặt các nghiệm xa về bên trái bao nhiêu tùy ý. Các độ lợi phải trả giá cho điều này. Với cây chổi trên chiếc xe và nghiệm $-a$ bốn lần, @eq:stbz-cart-poly cho $k_1 = a^4 / \lambda^2$, và các độ lợi khác cũng tăng:

| $a$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $1$ | $0.102$ | $0.408$ | $15.912$ | $4.408$ |
| $2$ | $1.631$ | $3.262$ | $35.441$ | $11.262$ |
| $3$ | $8.257$ | $11.009$ | $72.067$ | $23.009$ |
| $4$ | $26.096$ | $26.096$ | $131.906$ | $42.096$ |
| $5$ | $63.710$ | $50.968$ | $223.520$ | $70.968$ |

Từ $\theta(0) = 0.1$ rad khi đứng yên, điều khiển đầu tiên là $u(0) = 0.1 \, k_3$, nên với $a = 5$ chiếc xe phải tăng tốc $22.35$ m/s² ngay lập tức. Một động cơ thật có giới hạn, và một độ lợi lớn cũng đưa nhiều nhiễu đo của các cảm biến hơn vào động cơ. Mục 6.5 quay lại cái giá này, ở đó một hàm chi phí, chứ không phải một danh sách nghiệm, chọn độ lợi.

::: check chk:stbz-pole-placement
1. Cho $A = I$ và $B = I$ trong $\mathbb{R}^{2 \times 2}$ và $b = e_1$. Tìm một $F$ với $(A + BF, e_1)$ điều khiển được.
2. Cho $A = \operatorname{diag}(1, -1)$ và $b = e_1$. Những đa thức monic thực bậc $2$ nào có dạng $\det(sI - A - bK)$?
3. Vì sao $p$ trong @thm:stbz-pole-placement phải có hệ số thực?
:::
