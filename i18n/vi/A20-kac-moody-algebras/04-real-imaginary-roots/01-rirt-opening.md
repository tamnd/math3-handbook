---
title: "Một nghiệm có độ dài bằng không"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/01-rirt-opening.md
source_hash: "d01418ec"
translator: agent
reviewed_by: ""
---

Với ma trận $(2, -2; -2, 2)$, các nghiệm nằm trên ba đường thẳng. Hai phép phản xạ di chuyển các nghiệm dọc theo hai trong ba đường thẳng ấy, nhưng không phép phản xạ nào đi tới được đường thẳng thứ ba.

Lấy $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ với các chỉ số $0$ và $1$, ma trận kiểu $A_1^{(1)}$. Viết $(x, y)$ cho $x\alpha_0 + y\alpha_1$, và đặt $\delta = \alpha_0 + \alpha_1$. Cho tới chiều cao $12$, chương trình của Chương 2 tìm thấy các không gian nghiệm khác không ở các bậc $(k, k)$ và $(k, k \pm 1)$, và không ở bậc nào khác (@sec:kmal-examples). Trong chương này ta chứng minh rằng các nghiệm là các phần tử sau, và chỉ các phần tử ấy:
$$ \pm\alpha_1 + n\delta \quad (n \in \mathbb{Z}) \qquad \text{và} \qquad n\delta \quad (n \in \mathbb{Z},\ n \neq 0) . $$
Các nghiệm loại thứ nhất nằm trên hai đường thẳng $y - x = \pm 1$. Các bội của $\delta$ nằm trên đường chéo ở giữa hai đường thẳng ấy (@fig:rirt-opening).

Với mỗi chỉ số $i$, đặt $r_i(\lambda) = \lambda - \langle \lambda, \alpha_i^\vee \rangle \alpha_i$. Ở đây $\langle x\alpha_0 + y\alpha_1, \alpha_0^\vee \rangle = 2x - 2y$ và $\langle x\alpha_0 + y\alpha_1, \alpha_1^\vee \rangle = 2y - 2x$, nên
$$ r_0(x, y) = (2y - x,\ y), \qquad r_1(x, y) = (x,\ 2x - y) . $$ {#eq:rirt-a11-reflections}
Cả hai ánh xạ đổi dấu của $y - x$. Vậy mỗi ánh xạ đổi chỗ hai đường thẳng ngoài cho nhau, và cố định từng điểm của đường chéo. Tích của chúng là $r_0r_1(x, y) = (3x - 2y,\ 2x - y)$. Nó gửi $\alpha_1 + n\delta = (n, n + 1)$ đến $(n - 2, n - 1) = \alpha_1 + (n - 2)\delta$, và gửi $-\alpha_1 + n\delta$ đến $-\alpha_1 + (n + 2)\delta$. Vì $\alpha_0 = -\alpha_1 + \delta$ và $r_1(\alpha_0) = \alpha_1 + \delta$, các tích của $r_0$ và $r_1$ gửi $\alpha_0$ và $\alpha_1$ đến mọi điểm của hai đường thẳng ngoài.

Không tích nào của các phép phản xạ gửi $\alpha_0$ hay $\alpha_1$ đến $n\delta$, vì $y - x = \pm 1$ với các nghiệm đơn, còn $y - x = 0$ trên đường chéo. Vậy các nghiệm chia thành hai loại: ảnh của các nghiệm đơn, và những nghiệm như $n\delta$ mà không phép phản xạ nào đi tới được. Dạng của Chương 3 phân biệt được hai loại này. Với ma trận này, dạng ấy là $(x\alpha_0 + y\alpha_1 \mid x\alpha_0 + y\alpha_1) = 2(x - y)^2$ (@ex:ivbf-cartan-affine). Các nghiệm trên hai đường thẳng ngoài có bình phương độ dài $2$, còn $\delta$ có bình phương độ dài $0$.

Với mọi ma trận Cartan suy rộng, các phép phản xạ $r_i$ sinh ra một nhóm $W$. Nhóm này hoán vị các nghiệm và giữ nguyên bội của chúng. Các ảnh của nghiệm đơn có bội $1$. Các nghiệm dương còn lại là các ảnh qua $W$ của các điểm dàn có giá liên thông trong một nón, và nón ấy được mô tả bằng các bất đẳng thức tuyến tính lấy từ ma trận.

::: check chk:rirt-opening
Tính $r_1r_0r_1(\alpha_0)$ bằng @eq:rirt-a11-reflections, và cho biết nó nằm trên đường thẳng nào trong ba đường thẳng.
:::
