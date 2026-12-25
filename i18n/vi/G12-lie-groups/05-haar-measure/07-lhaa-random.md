---
title: "Các ma trận ngẫu nhiên"
source: content/G12-lie-groups/05-haar-measure/07-lhaa-random.md
source_hash: "ca0ae08b"
translator: agent
reviewed_by: ""
---

Làm sao chọn một phần tử ngẫu nhiên của $O(n)$ với phân phối $\mu_{O(n)}$? $n^2$ phần tử của ma trận phụ thuộc lẫn nhau. Nhưng ta có thể bắt đầu với một ma trận không có điều kiện nào.

Một số chuẩn tắc có mật độ $\frac{1}{\sqrt{2\pi}}e^{-x^2/2}$ trên $\mathbb{R}$. Cho $M$ là một ma trận thực ngẫu nhiên $n \times n$ có các phần tử là các số chuẩn tắc độc lập. Tích của các mật độ là
$$ (2\pi)^{-n^2/2} \, e^{-|M|^2/2} , \qquad |M|^2 = \sum_{i,j} m_{ij}^2 . $$ {#eq:lhaa-normal}
Nó chỉ phụ thuộc vào độ dài của $M$ trong $\mathbb{R}^{n^2}$. [[qr-factorization|Phân tích]] $M = QR$ của một ma trận khả nghịch, với $Q \in O(n)$ và $R$ là ma trận tam giác trên có đường chéo *dương*, là kết quả của [[gram-schmidt|quá trình Gram-Schmidt]] trên các cột.

::: proposition prop:lhaa-qr (Gram-Schmidt với các phần tử chuẩn tắc) {lean="none: Mathlib có quá trình Gram-Schmidt, nhưng không có phân phối của nhân tử Q của một ma trận ngẫu nhiên"}
Cho $M$ là một ma trận ngẫu nhiên $n \times n$ có các phần tử chuẩn tắc độc lập. Khi đó $M$ khả nghịch với xác suất $1$, và nhân tử $Q$ của $M = QR$, với $R$ là ma trận tam giác trên có đường chéo dương, có phân phối $\mu_{O(n)}$.
:::

::: proof
*Khả nghịch.* Cho $k - 1$ cột đầu tiên cố định. Chúng sinh ra một không gian con có số chiều nhỏ hơn $n$, một tập có độ đo Lebesgue $0$ trong $\mathbb{R}^n$. Vậy cột thứ $k$ nằm trong nó với xác suất $0$. Theo @thm:fub-tonelli, các cột phụ thuộc tuyến tính với xác suất $0$.

*Duy nhất.* Nếu $QR = Q'R'$ thì $Q'^{-1}Q = R'R^{-1}$ trực giao và là ma trận tam giác trên có đường chéo dương. Nghịch đảo của nó là chuyển vị của nó, nên nó là ma trận đường chéo, và do đó nó là $I$. Quá trình Gram và Schmidt cho $Q(M)$ bằng các công thức liên tục.

*Bất biến.* Cho $A \in O(n)$. Ánh xạ $M \mapsto AM$ bảo toàn độ dài của mỗi cột, nên nó trực giao trên $\mathbb{R}^{n^2}$. Nó bảo toàn mật độ @eq:lhaa-normal và độ đo Lebesgue. Vậy $AM$ có cùng phân phối với $M$. Nhưng $AM = (AQ)R$, nên $Q(AM) = AQ(M)$ theo tính duy nhất. Do đó $AQ(M)$ có cùng phân phối với $Q(M)$. Phân phối này là một độ đo bất biến trái có tổng khối lượng $1$ trên $O(n)$, nên nó là $\mu_{O(n)}$ theo @thm:lhaa-haar.
:::

Cùng chứng minh đó đúng với $U(n)$, với các phần thực và phần ảo chuẩn tắc độc lập.

::: pitfall pit:lhaa-sign
Nhiều chương trình trả về một phân tích $M = QR$ trong đó $R$ có các số âm trên đường chéo. Khi đó phân phối của $Q$ phụ thuộc vào quy tắc chọn dấu. Với $n = 1$, một chương trình có thể luôn trả về $Q = 1$ và $R = M$. Nhưng $\mu_{O(1)}$ cho $1$ và $-1$ xác suất $\frac12$ mỗi số. Cách chữa là nhân cột thứ $j$ của $Q$ với dấu của $r_{jj}$.
:::

::: example ex:lhaa-moments (Các mômen đầu tiên)
Cho $g$ ngẫu nhiên trong $O(n)$ với phân phối $\mu_{O(n)}$. Cột đầu tiên $u$ của nó phân phối đều trên $S^{n-1}$ (@ex:lhaa-quotients). Các số $u_1^2, \dots, u_n^2$ có tổng $1$ và có cùng trung bình, nên trung bình của $g_{11}^2$ là $1/n$.

Với lũy thừa bậc bốn, cho $x \in \mathbb{R}^n$ có các phần tử chuẩn tắc độc lập, và $r = |x|$. Theo @thm:cvar-polar, hướng $x/r$ phân phối đều trên mặt cầu và độc lập với $r$. Vậy trung bình của $x_1^4$ là trung bình của $r^4$ nhân với trung bình của $u_1^4$. Trung bình của $x_i^2$ là $1$ và của $x_i^4$ là $3$. Vậy trung bình của $r^4 = \sum_{i,j} x_i^2x_j^2$ là $3n + n(n - 1) = n(n + 2)$. Ta được
$$ \int_{O(n)} g_{11}^2 \, dg = \frac1n , \qquad \int_{O(n)} g_{11}^4 \, dg = \frac{3}{n(n + 2)} . $$ {#eq:lhaa-moments}
Với $n = 3, 4, 5$, số thứ hai là $\frac15$, $\frac18$, $\frac{3}{35}$. Nếu $n \ge 2$ thì cột đầu tiên của một phần tử ngẫu nhiên của $SO(n)$ cũng phân phối đều, với cùng các mômen.
:::

@fig:lhaa-random cho thấy lại hai phân phối của Mục 5.1.

::: figure fig:lhaa-random {fig=g12-lhaa-random width=1.0}
500 phép quay ngẫu nhiên, vẽ như các vectơ $\theta\mathbf{n}$ trong quả cầu bán kính $\pi$, nhìn từ một phía. (a) Với trục đều và góc đều, các điểm dồn lại ở tâm. (b) Với độ đo Haar thì không. Mật độ của chúng trong quả cầu là mật độ của @fig:lhaa-exp.
:::

::: check chk:lhaa-random
1. Tìm trung bình của $g_{11}g_{12}$ trên $O(n)$ với $n \ge 2$. Phần tử nào của $O(n)$ giúp được?
2. Cho các phần tử của $M$ phân phối đều trên $[-1, 1]$ thay cho phân phối chuẩn. Bước nào của chứng minh không còn đúng?
3. Trung bình của $(\operatorname{tr} g)^2$ trên $O(n)$ là gì, tính từ các tích $g_{ii}g_{jj}$?
:::
