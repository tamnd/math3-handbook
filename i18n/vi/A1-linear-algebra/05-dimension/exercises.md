---
title: Bài tập
source: content/A1-linear-algebra/05-dimension/exercises.md
source_hash: "f2847226"
translator: agent
reviewed_by: ""
---

::: exercise exr:independent-test {level=1}
Xác định xem mỗi danh sách sau có độc lập tuyến tính không. Với một danh sách phụ thuộc, hãy chỉ ra một phụ thuộc.

1. $(1, 1, 0)$, $(1, 0, 1)$, $(0, 1, 1)$ trong $\mathbb{R}^3$.
2. $(1, 2, 3, 4)$, $(2, 3, 4, 5)$, $(3, 4, 5, 6)$ trong $\mathbb{R}^4$.
3. $1 + x$, $1 - x$, $x^2$ trong $\mathcal{P}_2$.
4. $\begin{bmatrix} 1 & 1 \\ 0 & 0 \end{bmatrix}$, $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 0 \\ -1 & 0 \end{bmatrix}$ trong $\mathbb{R}^{2 \times 2}$.
:::

::: exercise exr:bases-of-subspaces {level=1}
Tìm một cơ sở và số chiều của mỗi không gian con sau.

1. Mặt phẳng $x - y + 2z = 0$ trong $\mathbb{R}^3$.
2. Các vectơ của $\mathbb{R}^4$ với $x_1 + x_2 = 0$ và $x_3 - x_4 = 0$.
3. Các đa thức $p$ thuộc $\mathcal{P}_3$ với $p(1) = 0$.
4. Bao tuyến tính của $(1, 2, 1)$, $(2, 4, 2)$, $(1, 0, 1)$ và $(0, 2, 0)$ trong $\mathbb{R}^3$.
:::

::: exercise exr:dimension-count {level=1}
Đúng hay sai? Hãy đưa ra lý do hoặc một ví dụ.

1. Bốn vectơ của $\mathbb{R}^3$ có thể độc lập tuyến tính.
2. Ba vectơ có thể sinh ra $\mathbb{R}^4$.
3. Nếu bốn vectơ sinh ra một không gian có số chiều 4, thì chúng là một cơ sở của không gian đó.
4. Một không gian con có số chiều 5 của $\mathbb{R}^5$ là $\mathbb{R}^5$.
5. Hai vectơ khác không bất kỳ của $\mathbb{R}^2$ là một cơ sở của $\mathbb{R}^2$.
:::

::: exercise exr:coordinates-r2 {level=1}
1. Tìm tọa độ của $(1, 0)$, $(0, 1)$ và $(5, 1)$ trong cơ sở $(1, 1)$, $(1, -1)$ của $\mathbb{R}^2$.
2. Tìm tọa độ của cùng ba vectơ đó trong cơ sở $(2, 1)$, $(1, 2)$ của @fig:basis-grid.
3. Vectơ $\mathbf{x}$ có tọa độ $(3, -1)$ trong cơ sở $(2, 1)$, $(1, 2)$. Tìm $\mathbf{x}$.
:::

::: exercise exr:four-small {level=1}
Tìm một cơ sở và số chiều của từng không gian trong bốn không gian con của $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 6 \end{bmatrix}$. Kiểm tra rằng mỗi nghiệm đặc biệt trực giao với hàng của $R$, và cơ sở của $N(A^{\mathsf T})$ trực giao với các cột của $A$.
:::

::: exercise exr:extend-small {level=1}
Dùng @alg:extend-basis để bổ sung $(1, 2, 0, 0)$ và $(0, 1, 1, 0)$ thành một cơ sở của $\mathbb{R}^4$.
:::

::: exercise exr:matrices-conditions {level=2}
Tìm số chiều của mỗi không gian ma trận cỡ $n \times n$ sau, kèm một cơ sở khi $n = 3$.

1. Các ma trận đối xứng, $A^{\mathsf T} = A$.
2. Các ma trận phản đối xứng, $A^{\mathsf T} = -A$.
3. Các ma trận tam giác trên.
4. Các ma trận có vết bằng 0.
5. Chỉ với $n = 2$: các ma trận $A$ thỏa mãn $AJ = JA$, với $J = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
:::

::: exercise exr:polynomials-conditions {level=2}
Tìm số chiều của mỗi không gian con sau của $\mathcal{P}_4$, kèm một cơ sở.

1. Các đa thức với $p(0) = 0$.
2. Các đa thức với $p(1) = p(-1)$.
3. Các đa thức chẵn, $p(-x) = p(x)$.
4. Các đa thức với $p(0) = 0$ và $p'(0) = 0$.
5. Các đa thức với $\int_{-1}^{1} p(x) \, dx = 0$.
:::

::: exercise exr:coordinates-lagrange {level=2}
1. Viết cơ sở Lagrange $L_{-1}$, $L_0$, $L_1$ của $\mathcal{P}_2$ ứng với các điểm $-1$, $0$, $1$.
2. Tìm tọa độ của $1$, $x$ và $x^2$ trong cơ sở này.
3. Gọi $M$ là ma trận cỡ $3 \times 3$ có các cột là tọa độ của $L_{-1}$, $L_0$, $L_1$ trong cơ sở đơn thức. Gọi $V$ là ma trận có các cột là tọa độ của $1$, $x$, $x^2$ trong cơ sở Lagrange. Chứng minh rằng $MV = I$.
:::

::: exercise exr:four-subspaces-3x4 {level=2}
Cho $A = \begin{bmatrix} 1 & 2 & 0 & 1 \\ 0 & 1 & 1 & 0 \\ 1 & 3 & 1 & 1 \end{bmatrix}$.

1. Rút gọn $[\,A \mid I\,]$ và tìm hạng.
2. Tìm một cơ sở của từng không gian trong bốn không gian con, và đối chiếu bốn số chiều với bảng ở @sec:four-subspaces.
3. Tìm điều kiện của $\mathbf{b}$ để $A\mathbf{x} = \mathbf{b}$ có nghiệm, và liên hệ điều kiện đó với $N(A^{\mathsf T})$.
:::

::: exercise exr:sum-dimension-r4 {level=2}
Trong $\mathbb{R}^4$, cho $U$ sinh bởi $(1, 1, 0, 0)$ và $(0, 1, 1, 0)$, và cho $W$ sinh bởi $(1, 2, 1, 0)$ và $(0, 0, 0, 1)$. Tìm $\dim (U + W)$ và một cơ sở của $U \cap W$, rồi kiểm tra @thm:dimension-of-sum.
:::

::: exercise exr:independent-functions {level=2}
Những danh sách nào sau đây độc lập trong $\mathcal{F}(\mathbb{R})$?

1. $e^x$, $e^{2x}$, $e^{3x}$.
2. $1$, $x$, $\lvert x \rvert$.
3. $\sin x$, $\sin (x + 1)$, $\sin (x + 2)$.
4. $1$, $\cos 2x$, $\cos^2 x$.
:::

::: exercise exr:three-lines {level=2}
Với ba tập hữu hạn, $|S \cup T \cup X| = |S| + |T| + |X| - |S \cap T| - |S \cap X| - |T \cap X| + |S \cap T \cap X|$. Chứng tỏ rằng cùng công thức đó, với $\dim$, tổng và giao của các không gian con, là sai: hãy lấy ba đường thẳng khác nhau qua $\mathbf{0}$ trong $\mathbb{R}^2$.
:::

::: exercise exr:dimension-of-sum-proof {level=3 lean=true}
Hãy đưa ra một chứng minh thứ hai cho @thm:dimension-of-sum với các không gian con của $\mathbb{R}^m$. Cho các cột của ma trận $A$ cỡ $m \times p$ là một cơ sở của $U$, và các cột của ma trận $B$ cỡ $m \times q$ là một cơ sở của $W$.

1. Chứng minh rằng $U + W = C([\,A \ B\,])$.
2. Chứng minh rằng $(\mathbf{x}, \mathbf{z}) \mapsto A\mathbf{x}$ đưa $N([\,A \ B\,])$ lên toàn bộ $U \cap W$, và các vectơ khác nhau của không gian null đi tới các vectơ khác nhau.
3. Chứng minh rằng một cơ sở của $N([\,A \ B\,])$ đi tới một cơ sở của $U \cap W$, và hoàn tất chứng minh bằng @eq:dim-column-null.
:::

::: exercise exr:rank-of-sum {level=3 lean=true}
Cho $A$ và $B$ là các ma trận cỡ $m \times n$.

1. Chứng minh rằng $C(A + B) \subseteq C(A) + C(B)$.
2. Chứng minh rằng $\operatorname{rank}(A + B) \le \operatorname{rank} A + \operatorname{rank} B$.
3. Tìm các ma trận cỡ $2 \times 2$ để đẳng thức xảy ra, và các ma trận khác để $\operatorname{rank}(A + B) < \operatorname{rank} A$.
:::

::: exercise exr:sines-independent {level=3}
Chứng minh rằng các hàm $\sin x, \sin 2x, \dots, \sin nx$ độc lập tuyến tính trong $\mathcal{F}(\mathbb{R})$ với mọi $n$.
:::

::: exercise exr:hyperplanes {level=3}
Một siêu phẳng của $\mathbb{R}^n$ là một không gian con có số chiều $n - 1$.

1. Chứng minh rằng không gian null của một ma trận khác không cỡ $1 \times n$ là một siêu phẳng, và mỗi siêu phẳng đều có dạng này.
2. Chứng minh rằng $k$ siêu phẳng của $\mathbb{R}^n$ cắt nhau theo một không gian con có số chiều ít nhất là $n - k$.
3. Suy ra lại @cor:more-unknowns từ phần 2.
:::

::: exercise exr:oddtown {level=4 lean=true source=babai1992}
Một thị trấn có $n$ người, và họ lập ra $m$ câu lạc bộ. Luật của thị trấn quy định mỗi câu lạc bộ có một số lẻ thành viên, và hai câu lạc bộ khác nhau bất kỳ có một số chẵn thành viên chung. Chứng minh rằng $m \le n$. Dùng vectơ $\mathbf{v}_i$ trong $\mathbb{F}_2^n$ có thành phần 1 ở vị trí của mỗi thành viên của câu lạc bộ $i$, và chứng minh rằng $\mathbf{v}_1, \dots, \mathbf{v}_m$ độc lập trên $\mathbb{F}_2$. Sau đó, với mỗi $n$, hãy tìm một thị trấn có $n$ câu lạc bộ, và chỉ ra rằng chặn này không còn đúng khi các câu lạc bộ có số thành viên chẵn.

Babai và Frankl đưa bài toán này làm ví dụ đầu tiên của phương pháp đại số tuyến tính [@babai1992, Chapter 1].
:::

::: exercise exr:equal-sum-squares {level=4 compute=true source=hefferon2020}
Ta gọi một ma trận cỡ $3 \times 3$ là một hình vuông cùng tổng khi ba hàng, ba cột và hai đường chéo của nó đều có cùng một tổng, gọi là tổng chung. Các phần tử có thể là số thực bất kỳ. Các câu đố cổ yêu cầu tìm những hình vuông như vậy với các phần tử $1, 2, \dots, 9$.

1. Chứng minh rằng các hình vuông cùng tổng lập thành một không gian con $\mathcal{M}$ của $\mathbb{R}^{3 \times 3}$.
2. Viết các điều kiện thành một hệ thuần nhất theo 9 phần tử và tổng chung, rồi tìm $\dim \mathcal{M}$ bằng một chương trình dùng hàm Go `RREF`.
3. Tìm một cơ sở của $\mathcal{M}$. Kiểm tra rằng hình vuông Lo Shu, với các hàng $(4, 9, 2)$, $(3, 5, 7)$, $(8, 1, 6)$, thuộc $\mathcal{M}$, và tìm tọa độ của nó trong cơ sở của bạn.
4. Chứng minh rằng phần tử ở tâm của một hình vuông cùng tổng luôn bằng một phần ba tổng chung.
5. Tìm số chiều của không gian các hình vuông mà chỉ các hàng và các cột phải có cùng tổng.

Hefferon bàn về các hình vuông này trong một chủ đề của cuốn sách của ông [@hefferon2020].
:::

## Cùng trao đổi

- Thảo luận với một người bạn vì sao định nghĩa độc lập tuyến tính dùng mọi vectơ cùng lúc, chứ không dùng câu “không vectơ nào là tổ hợp của các vectơ còn lại”. Dạng nào dễ kiểm tra bằng phép khử hơn?
- Giải thích cho một người bạn vì sao một mặt phẳng qua gốc tọa độ trong $\mathbb{R}^3$ có nhiều cơ sở nhưng luôn có số chiều 2. Hãy vẽ hai cơ sở của cùng một mặt phẳng.
- Thảo luận vì sao tọa độ của một vectơ phụ thuộc vào thứ tự của cơ sở, trong khi số chiều hoàn toàn không phụ thuộc vào cơ sở.
- Hãy dạy cho một người khác về bốn không gian con với ma trận $\begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$ của @fig:row-column-rank. Để họ tìm bốn đường thẳng và kiểm tra các góc vuông.
- Một dự án nhỏ: tìm hiểu cách một màu được lưu dưới dạng tọa độ trong một cơ sở gồm ba màu cơ bản, và điều gì thay đổi khi một màn hình dùng một cơ sở màu khác.
