---
title: "Các ánh xạ của mặt xuyến"
source: content/G5-algebraic-topology/12-lefschetz/05-lef-tori.md
source_hash: "bedceec2"
translator: agent
reviewed_by: ""
---

Trên một mặt xuyến, định lý làm được nhiều hơn là tìm một điểm bất động. Với các ánh xạ tuyến tính, nó đếm tất cả các điểm bất động, và số đếm là $|L(f)|$ khi $L(f) \neq 0$.

## Các ánh xạ tuyến tính của mặt xuyến

Cho $T^n = \mathbb{R}^n / \mathbb{Z}^n$, và cho $A$ là một ma trận nguyên cỡ $n \times n$. Vì $A \mathbb{Z}^n \subseteq \mathbb{Z}^n$, ánh xạ $x \mapsto A x$ của $\mathbb{R}^n$ cảm sinh một ánh xạ
$$ f_A \colon T^n \to T^n , \qquad f_A(x + \mathbb{Z}^n) = A x + \mathbb{Z}^n . $$
Với $n = 1$, đây là $z \mapsto z^d$ với $A = (d)$. Ánh xạ $f_A$ là một đồng phôi khi $\det A = \pm 1$, vì khi đó $A^{-1}$ là một ma trận nguyên.

Vòng $t \mapsto t e_j$, $0 \le t \le 1$, là đường tròn thứ $j$ của $T^n$. Ảnh của nó $t \mapsto t A e_j$ nâng lên thành đường đi từ $0$ đến cột $A e_j$, nên nó đồng luân với vòng của $\sum_i a_{ij} e_i$. Do đó $f_*$ là ma trận $A$ trên $\pi_1(T^n) \cong \mathbb{Z}^n$, và trên $H_1(T^n) \cong \mathbb{Z}^n$ theo @thm:shom-hurewicz.

::: theorem thm:lef-torus (Điểm bất động của các ánh xạ tuyến tính của mặt xuyến) {lean="none: chứng minh cần đồng điều của mặt xuyến, mà thư viện này chưa phát biểu"}
Cho $A$ là một ma trận nguyên cỡ $n \times n$.

1. $L(f_A) = \det(I - A)$.
2. Nếu $\det(I - A) \neq 0$ thì $f_A$ có đúng $|\det(I - A)|$ điểm bất động, đó là các điểm $x + \mathbb{Z}^n$ với $(A - I) x \in \mathbb{Z}^n$.
:::

::: proof
Phần 1. Cho $\alpha_1, \ldots, \alpha_n$ là cơ sở của $H^1(T^n)$ đối ngẫu với các đường tròn, như trong @prop:cup-tn. Theo @prop:coh-free-case, $f^*$ trên $H^1$ là chuyển vị của $f_*$, nên $f^* \alpha_i = \sum_j a_{ij} \alpha_j$. Với $S = \{ i_1 < \cdots < i_k \}$, ta khai triển $f^* \alpha_S = f^* \alpha_{i_1} \cdots f^* \alpha_{i_k}$ theo các quy tắc $\alpha_j^2 = 0$ và $\alpha_j \alpha_l = - \alpha_l \alpha_j$. Hệ số của $\alpha_S$ là tổng đan dấu theo các thứ tự của $S$, chính là định thức con $\det A_{S S}$ trên các hàng và các cột thuộc $S$. Vậy $\operatorname{tr} f^*|_{H^k} = \sum_{|S| = k} \det A_{S S}$. Lại theo @prop:coh-free-case, $f_*$ trên $H_k$ có cùng vết, nên
$$ L(f_A) = \sum_{S \subseteq \{ 1, \ldots, n \}} (-1)^{|S|} \det A_{S S} . $$
Cột thứ $j$ của $I - A$ là $e_j - A e_j$. Định thức tuyến tính theo từng cột, nên $\det(I - A)$ là một tổng theo các tập $S$ gồm những cột mà ta lấy $- A e_j$. Trong số hạng đó, khai triển theo các cột $e_j$ với $j \notin S$ để lại $(-1)^{|S|} \det A_{S S}$. Vậy hai tổng bằng nhau.

Phần 2. Một điểm $x + \mathbb{Z}^n$ là bất động khi $A x - x \in \mathbb{Z}^n$. Đặt $B = A - I$, với $\det B = \pm \det(I - A) \neq 0$. Ánh xạ $x \mapsto B x$ là một song ánh từ $B^{-1} \mathbb{Z}^n / \mathbb{Z}^n$, tập các điểm bất động, lên $\mathbb{Z}^n / B \mathbb{Z}^n$. Theo @thm:fab-smith, $B = P D Q$ với $P$ và $Q$ unimodular và $D$ là ma trận đường chéo với các phần tử $d_1, \ldots, d_n$. Vậy $\mathbb{Z}^n / B \mathbb{Z}^n \cong \mathbb{Z}^n / D \mathbb{Z}^n$, nhóm này có $|d_1 \cdots d_n| = |\det B|$ phần tử.
:::

Tại mỗi điểm bất động, $f_A$ trông giống ánh xạ tuyến tính $A$ gần một điểm bất động của $\mathbb{R}^n$. Tất cả các điểm đó được đếm với cùng một dấu, là dấu của $\det(I - A)$, nên số điểm bất động là $|L(f_A)|$. Với một ánh xạ tổng quát, các điểm bất động đi kèm các dấu, gọi là các chỉ số điểm bất động, và tổng của chúng là $L(f)$. Ở đây ta không định nghĩa chỉ số.

## Ánh xạ con mèo

Lấy
$$ A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} , \qquad \det A = 1 , \qquad \operatorname{tr} A = 3 . $$ {#eq:lef-cat-matrix}
Ánh xạ $f_A$ là một đồng phôi của $T^2$. Nó kéo giãn hình vuông đơn vị theo vectơ riêng của trị riêng $\lambda = \frac{3 + \sqrt{5}}{2}$ và co nó lại theo vectơ riêng kia, rồi cắt và đặt các mảnh trở lại hình vuông (@fig:lef-cat-map).

::: figure fig:lef-cat-map {fig=g5-lef-cat-map width=0.95}
(a) Ảnh của hình vuông đơn vị qua $A$, hình bình hành với các đỉnh $0$, $(2, 1)$, $(3, 2)$, $(1, 1)$. (b) Hình bình hành được cắt dọc theo các đường của $\mathbb{Z}^2$, và các mảnh của nó được dời trở lại hình vuông đơn vị bằng các vectơ nguyên. Chúng lấp đầy hình vuông đúng một lần, vì $\det A = 1$.
:::

::: proposition prop:lef-cat-map (Ánh xạ con mèo) {lean="none: chứng minh cần đồng điều của mặt xuyến, mà thư viện này chưa phát biểu"}
Với ma trận $A$ của @eq:lef-cat-matrix, $L(f_A) = -1$, và $0$ là điểm bất động duy nhất của $f_A$. Ánh xạ $f_{A^2}$ có $5$ điểm bất động $\frac{k}{5}(1, 2)$ với $k = 0, \ldots, 4$, theo modulo $\mathbb{Z}^2$.
:::

::: proof
$\det(I - A) = (1 - 2)(1 - 1) - (-1)(-1) = -1$. Vậy @thm:lef-torus cho $L(f_A) = -1$ và một điểm bất động, đó là $0$. Tiếp theo, $A^2 = \begin{pmatrix} 5 & 3 \\ 3 & 2 \end{pmatrix}$ và $\det(I - A^2) = (-4)(-1) - 9 = -5$. Vậy $f_{A^2}$ có $5$ điểm bất động. Với $x = \frac{1}{5}(1, 2)$, ta có $(A^2 - I) x = \frac{1}{5}(4 + 6, 3 + 2) = (2, 1) \in \mathbb{Z}^2$. Vậy $5$ bội của $x$ là bất động, và chúng phân biệt theo modulo $\mathbb{Z}^2$.
:::

Bốn điểm với $k \neq 0$ không bất động dưới $f_A$. Vì $A x = \frac{1}{5}(4, 3) \equiv 4 x$, ánh xạ $f_A$ nhân $k$ với $4 \equiv -1$ theo modulo $5$. Vậy nó đổi chỗ $k = 1$ với $k = 4$ và $k = 2$ với $k = 3$: hai quỹ đạo chu kỳ $2$ (@fig:lef-periodic). Hàm `TorusFixed` của `examples/G5/lefschetz/lefschetz.go` liệt kê các điểm bất động của $f_A$ với mọi $A$, và `TorusCount` trả về $|\det(I - A)|$.

::: figure fig:lef-periodic {fig=g5-lef-periodic width=0.5}
$5$ điểm bất động của $f_{A^2}$ trên hình vuông đơn vị, là các điểm $\frac{k}{5}(1, 2)$ theo modulo $\mathbb{Z}^2$, mỗi điểm được ghi nhãn bằng $k$. Điểm $0$ bất động dưới $f_A$, và các mũi tên cho thấy hai quỹ đạo $\{ \frac{1}{5}(1, 2), \frac{1}{5}(4, 3) \}$ và $\{ \frac{1}{5}(2, 4), \frac{1}{5}(3, 1) \}$ chu kỳ $2$.
:::

::: algorithm alg:lef-torus (Điểm bất động của một ánh xạ tuyến tính của mặt xuyến)
1. đầu vào: một ma trận nguyên cỡ $n \times n$, ký hiệu $A$, với $D = \det(I - A) \neq 0$
2. trả về số đếm $|D|$ của @thm:lef-torus
3. để liệt kê các điểm, lưu ý rằng $D (A - I)^{-1}$ là một ma trận nguyên theo công thức ma trận phụ hợp, nên mỗi điểm bất động $x$ có $|D| x \in \mathbb{Z}^n$
4. với $n = 2$: với mỗi $i \in \{ 0, \ldots, |D| - 1 \}$, giải hai đồng dư $(A - I) (i, j) \equiv 0$ theo modulo $|D|$ với ẩn $j$, và liệt kê các điểm $\frac{1}{|D|}(i, j)$
:::

Với mỗi $i$, bước 4 giải một đồng dư $b j \equiv c$ theo modulo $|D|$, trong đó $b$ là phần tử ở góc trên bên phải của $A - I$. Đồng dư này có nhiều nhất $\gcd(b, D)$ nghiệm. Vậy bước này mất khoảng $|D| \gcd(b, D)$ bước: $|D|$ khi $b$ nguyên tố cùng nhau với $D$, và đến $|D|^2$ khi $|D|$ chia hết $b$. Với các ánh xạ $f_{A^n}$ của ánh xạ con mèo, các số đếm $|\det(I - A^n)|$ với $n = 1, \ldots, 5$ là $1$, $5$, $16$, $45$, $121$, và các phép kiểm thử Go đối chiếu chúng với các danh sách.

## Số Nielsen

Định lý chỉ cho một cận dưới khi $L(f) \neq 0$, và khi đó chỉ là cận $1$. Nielsen định nghĩa một số sắc hơn $N(f)$, gọi là **số Nielsen** của $f$. Ông chia các điểm bất động của $f$ thành các lớp: hai điểm bất động thuộc cùng một lớp khi có một đường đi giữa chúng đồng luân với ảnh của nó qua $f$, với các đầu mút cố định. Mỗi lớp có một chỉ số, và $N(f)$ đếm các lớp có chỉ số khác không. Số Nielsen là một bất biến đồng luân, và mỗi ánh xạ đồng luân với $f$ có ít nhất $N(f)$ điểm bất động. Với các ánh xạ tuyến tính của mặt xuyến có $\det(I - A) \neq 0$, mỗi điểm bất động tự nó là một lớp, và $N(f_A) = |\det(I - A)|$. Vậy không ánh xạ nào đồng luân với $f_A$ có ít điểm bất động hơn $f_A$. Ta không chứng minh các sự kiện này.

::: check chk:lef-tori
1. Hãy tính $L(f_A)$ với $A = -I$ trên $T^2$, và liệt kê các điểm bất động.
2. Hãy chứng minh rằng $f_A$ với $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ có $L(f_A) = 0$, và tìm các điểm bất động của nó.
3. Hãy kiểm tra công thức $\det(I - A) = 1 - \operatorname{tr} A + \det A$ cho các ma trận $2 \times 2$, và dùng nó cho $A^2$ của @eq:lef-cat-matrix.
:::
