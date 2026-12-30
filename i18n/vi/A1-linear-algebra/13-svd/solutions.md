---
title: Lời giải
source: content/A1-linear-algebra/13-svd/solutions.md
source_hash: "86aa34d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:svd-circle
1. $A^{\mathsf T}A = \begin{bmatrix} 9 & 0 \\ 0 & 4 \end{bmatrix}$, nên các giá trị kỳ dị là 3 và 2. Độ dài $\lVert A\mathbf{x} \rVert$ lớn nhất tại $\mathbf{x} = \pm\mathbf{e}_1$, khi đó $A\mathbf{x} = \pm(0, 3)$.
2. Ở đây $p = \min(1, 2) = 1$. $AA^{\mathsf T} = 25$, nên $\sigma_1 = 5$, độ dài của hàng.
3. Elip có các bán trục 4 và 1, nên diện tích của nó là $4\pi$.
:::

::: answer chk:svd-decomposition
1. $A^{\mathsf T}A = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$ có các trị riêng 4 và 0, nên $\sigma_1 = 2$ và $\sigma_2 = 0$. Với $\mathbf{v}_1 = (1, 1)/\sqrt2$, ta có $\mathbf{u}_1 = A\mathbf{v}_1/2 = (1, 1)/\sqrt2$. Bổ sung bằng $\mathbf{v}_2 = \mathbf{u}_2 = (-1, 1)/\sqrt2$. Dạng đầy đủ là $U = V = \frac{1}{\sqrt2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ và $\Sigma = \begin{bmatrix} 2 & 0 \\ 0 & 0 \end{bmatrix}$. Dạng rút gọn là $A = 2\mathbf{u}_1\mathbf{v}_1^{\mathsf T}$.
2. $A\mathbf{v}_2 = (-3, 1)/\sqrt2 = \sqrt5\,(-3, 1)/\sqrt{10}$, vì $\sqrt5/\sqrt{10} = 1/\sqrt2$. Và $A^{\mathsf T}\mathbf{u}_2 = (-9 + 4, 5)/\sqrt{10} = 5(-1, 1)/\sqrt{10} = \sqrt5\,(-1, 1)/\sqrt2$.
3. Các trị riêng là $1$ và $10^{-20}$. Các phần tử của $A^{\mathsf T}A$ tính được có sai số làm tròn khoảng $10^{-16}$, gấp mười nghìn lần trị riêng nhỏ, nên không chữ số nào của trị riêng này còn lại.
:::

::: answer chk:svd-reading
1. Hạng bằng 2. Không gian hàng có số chiều 2 và không gian null có số chiều 1, cả hai nằm trong $\mathbb{R}^3$. Không gian cột có số chiều 2 và không gian null trái có số chiều 3, cả hai nằm trong $\mathbb{R}^5$.
2. Không gian null trái được sinh bởi $\mathbf{u}_3$. Không gian null là $\{\mathbf{0}\}$, nên không cần cột nào của $V$: cả hai cột của $V$ đều ứng với các giá trị kỳ dị dương.
3. $|\det A| = 5 \cdot 2 \cdot 0.1 = 1$. Giá trị kỳ dị lớn nhất của $A^{-1}$ là $1/0.1 = 10$.
:::

::: answer chk:svd-norms
1. Các giá trị kỳ dị là 4, 2, 1. Vậy $\lVert A \rVert = 4$, $\lVert A \rVert_F = \sqrt{21}$ và $\kappa(A) = 4$.
2. Mọi giá trị kỳ dị đều bằng 1, nên $\lVert Q \rVert = 1$ và $\kappa(Q) = 1$.
3. Khoảng $10 - 6 = 4$ chữ số.
:::

::: answer chk:svd-pinv
1. Ma trận không cỡ $n \times m$.
2. $A^{+} = \operatorname{diag}(\tfrac12, 0, -\tfrac15)$.
3. $B^{+}\mathbf{b} = \tfrac13(2 - 1 + 2, 2 + 2 - 1) = (1, 1)$, và $B(1, 1) = (2, 1, 1) = \mathbf{b}$. Ở đây $\mathbf{b}$ nằm trong không gian cột, vì $b_1 = b_2 + b_3$.
:::

::: answer chk:svd-low-rank
1. Theo chuẩn phổ là $\sigma_3 = 1$, và theo chuẩn Frobenius là $\sqrt{1 + 0.25} \approx 1.118$.
2. Cả hai giá trị kỳ dị đều bằng 5, nên @thm:eckart-young cho cận dưới $\sigma_2 = 5$. Ma trận tốt nhất không duy nhất: $B = 5\mathbf{w}\mathbf{w}^{\mathsf T}$ có sai số $\lVert 5(I - \mathbf{w}\mathbf{w}^{\mathsf T}) \rVert = 5$ với mọi vectơ đơn vị $\mathbf{w}$.
3. $k(m + n + 1)$ số: $k$ vectơ độ dài $m$, $k$ vectơ độ dài $n$, và $k$ giá trị kỳ dị.
:::

::: answer chk:svd-picture
1. $10 \cdot 257 = 2570$ số, khoảng 15.7% của $128^2 = 16384$.
2. Hạng bằng 1, trừ khi bức ảnh toàn màu đen. Khi đó $A_1 = A$, với sai số 0.
3. Mọi phần tử đều dương và có độ lớn gần nhau, nên $A$ gần với ma trận hạng một có mọi phần tử bằng mức xám trung bình. Với $\mathbf{x} = \mathbf{y} = (1, \dots, 1)/\sqrt{128}$, ta có $\sigma_1 \ge \mathbf{y}^{\mathsf T}A\mathbf{x}$, đại lượng này bằng 128 lần giá trị trung bình, còn $\lVert A \rVert_F$ bằng 128 lần căn bậc hai của trung bình bình phương các phần tử. Hai đại lượng này gần nhau khi các phần tử ít biến động.
:::

## Bài tập

::: solution exr:svd-two-by-two
$A^{\mathsf T}A = \begin{bmatrix} 5 & 3 \\ 3 & 5 \end{bmatrix}$ có các trị riêng 8 và 2, với $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$. Vậy $\sigma_1 = 2\sqrt2$ và $\sigma_2 = \sqrt2$. Khi đó $A\mathbf{v}_1 = (4, 0)/\sqrt2 = 2\sqrt2\,\mathbf{e}_1$ và $A\mathbf{v}_2 = (0, 2)/\sqrt2 = \sqrt2\,\mathbf{e}_2$, nên $\mathbf{u}_1 = \mathbf{e}_1$ và $\mathbf{u}_2 = \mathbf{e}_2$:
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2\sqrt2 & 0 \\ 0 & \sqrt2 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
Elip có trục dài, với nửa độ dài $2\sqrt2$, nằm dọc trục $x$, và trục ngắn, với nửa độ dài $\sqrt2$, nằm dọc trục $y$.
:::

::: solution exr:svd-rank-one
1. $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ 2 & 4 \end{bmatrix}$. Mọi hàng đều là bội của $(1, 2)$, nên hạng bằng 1.
2. $A = \lVert \mathbf{a} \rVert\,\lVert \mathbf{b} \rVert\,\frac{\mathbf{a}}{\lVert \mathbf{a} \rVert}\frac{\mathbf{b}^{\mathsf T}}{\lVert \mathbf{b} \rVert}$, nên $\sigma_1 = \lVert \mathbf{a} \rVert\,\lVert \mathbf{b} \rVert = 3\sqrt5$, $\mathbf{u}_1 = (1, 2, 2)/3$ và $\mathbf{v}_1 = (1, 2)/\sqrt5$.
3. $\mathbf{v}_2 = (-2, 1)/\sqrt5$. Với $U$, ta cần một cơ sở trực chuẩn của mặt phẳng $x + 2y + 2z = 0$, chẳng hạn $\mathbf{u}_2 = (2, -1, 0)/\sqrt5$ và $\mathbf{u}_3 = (2, 4, -5)/(3\sqrt5)$, tức là tích có hướng của $3\mathbf{u}_1$ và $\sqrt5\,\mathbf{u}_2$ chia cho độ dài của nó.
:::

::: solution exr:svd-diagonal
1. $A^{\mathsf T}A = \operatorname{diag}(9, 25)$, nên $\sigma_1 = 5$ với $\mathbf{v}_1 = \mathbf{e}_2$, và $\sigma_2 = 3$ với $\mathbf{v}_2 = \mathbf{e}_1$. Khi đó $\mathbf{u}_1 = A\mathbf{e}_2/5 = -\mathbf{e}_2$ và $\mathbf{u}_2 = \mathbf{e}_1$:
$$ A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} 5 & 0 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
2. $A^{\mathsf T}A = \operatorname{diag}(1, 4)$, nên $\sigma_1 = 2$ với $\mathbf{v}_1 = \mathbf{e}_2$, và $\sigma_2 = 1$ với $\mathbf{v}_2 = \mathbf{e}_1$. Khi đó $\mathbf{u}_1 = A\mathbf{e}_2/2 = -\mathbf{e}_1$ và $\mathbf{u}_2 = A\mathbf{e}_1 = \mathbf{e}_2$:
$$ A = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
:::

::: solution exr:svd-read
1. Hạng bằng 2. Theo @thm:svd-rank, $\mathbf{v}_1, \mathbf{v}_2$ là một cơ sở của không gian hàng, $\mathbf{v}_3$ là cơ sở của không gian null, $\mathbf{u}_1, \mathbf{u}_2$ là cơ sở của không gian cột và $\mathbf{u}_3, \mathbf{u}_4$ là cơ sở của không gian null trái.
2. $\lVert A \rVert = 6$ và $\lVert A \rVert_F = \sqrt{36 + 4} = 2\sqrt{10}$.
3. $A\mathbf{x} = \mathbf{0}$ khi và chỉ khi $\mathbf{x} = c\,\mathbf{v}_3$. Vì $A\mathbf{v}_1 = 6\mathbf{u}_1$, các nghiệm của $A\mathbf{x} = \mathbf{u}_1$ là $\mathbf{x} = \mathbf{v}_1/6 + c\,\mathbf{v}_3$. Vectơ $\mathbf{u}_3$ trực giao với không gian cột và khác không, nên $A\mathbf{x} = \mathbf{u}_3$ vô nghiệm.
:::

::: solution exr:svd-norm-condition
1. $A^{\mathsf T}A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ có đa thức đặc trưng $\lambda^2 - 3\lambda + 1$ và các trị riêng $(3 \pm \sqrt5)/2$. Vì $\varphi^2 = (6 + 2\sqrt5)/4 = (3 + \sqrt5)/2$ và $\varphi^{-2} = (3 - \sqrt5)/2$, các giá trị kỳ dị là $\varphi \approx 1.618$ và $1/\varphi \approx 0.618$.
2. $\lVert A \rVert = \varphi$, $\kappa(A) = \varphi^2 \approx 2.618$, và $\lVert A \rVert_F = \sqrt{1 + 1 + 1} = \sqrt3$. Kiểm tra: $\varphi^2 + \varphi^{-2} = 3$.
3. Một trị riêng chỉ cho biết $A$ tác động thế nào lên các vectơ riêng của nó. Phép trượt giữ nguyên đường thẳng chứa $\mathbf{e}_1$, nên trị riêng bằng 1, nhưng nó kéo giãn các phương khác, chẳng hạn $\mathbf{v}_1$, lên đến $\varphi$ lần. Tích các giá trị kỳ dị bằng $\det A = 1$, giống như với các trị riêng.
:::

::: solution exr:svd-pinv-small
1. $A = \mathbf{e}_1\mathbf{e}_1^{\mathsf T}$ với $\sigma_1 = 1$, nên $A^{+} = \mathbf{e}_1\mathbf{e}_1^{\mathsf T} = A$, và $AA^{+}A = A^3 = A$.
2. $\sigma_1 = \sqrt2$, $\mathbf{u}_1 = (1, 1)/\sqrt2$ và $v_1 = 1$. Vậy $A^{+} = v_1\mathbf{u}_1^{\mathsf T}/\sqrt2 = \begin{bmatrix} \tfrac12 & \tfrac12 \end{bmatrix}$, và $AA^{+}A = A \cdot 1 = A$.
3. $\sigma_1 = 3$, $u_1 = 1$ và $\mathbf{v}_1 = (1, 2, 2)/3$. Vậy $A^{+} = (1, 2, 2)^{\mathsf T}/9$, $AA^{+} = 9/9 = 1$, và $AA^{+}A = A$.
4. $\sigma_1 = 2$ và $\mathbf{u}_1 = \mathbf{v}_1 = (1, 1)/\sqrt2$, nên $A^{+} = \tfrac12\mathbf{v}_1\mathbf{u}_1^{\mathsf T} = A/4$. Vì $A^2 = 2A$, ta có $AA^{+}A = A^3/4 = 4A/4 = A$.
:::

::: solution exr:svd-symmetric
1. $A^{\mathsf T}A = A^2 = Q\Lambda^2Q^{\mathsf T}$ có các trị riêng $\lambda_i^2$, nên sau khi sắp xếp, $\sigma_i = \sqrt{\lambda_i^2} = |\lambda_i|$.
2. Sắp xếp các trị riêng sao cho $|\lambda_1| \ge \dots \ge |\lambda_n|$, và gọi $S$ là ma trận đường chéo với $s_i = -1$ nếu $\lambda_i < 0$ và $s_i = 1$ trong các trường hợp còn lại. Khi đó $\Lambda = S|\Lambda|$, và $A = (QS)|\Lambda|Q^{\mathsf T}$ là một SVD, vì $QS$ trực giao. Ta có thể lấy $U = V = Q$ khi không có trị riêng nào âm, tức là khi $A$ nửa xác định dương.
3. $\lambda_1 = 3$ với $\mathbf{q}_1 = (1, 1)/\sqrt2$ và $\lambda_2 = -1$ với $\mathbf{q}_2 = (1, -1)/\sqrt2$. Các giá trị kỳ dị là 3 và 1, với $V = [\mathbf{q}_1 \; \mathbf{q}_2]$ và $U = [\mathbf{q}_1 \; -\mathbf{q}_2]$.
:::

::: solution exr:svd-orthogonal
1. $Q^{\mathsf T}Q = I$ có mọi trị riêng bằng 1, nên mọi giá trị kỳ dị bằng 1. Một SVD là $Q = Q\,I\,I^{\mathsf T}$.
2. Nếu mọi giá trị kỳ dị bằng 1 thì $\Sigma = I$ và $A = UV^{\mathsf T}$ là tích của các ma trận trực giao, nên theo @prop:orth-matrix-group, nó là ma trận trực giao.
3. $(cQ)^{\mathsf T}(cQ) = c^2I$, nên mọi giá trị kỳ dị bằng $|c|$.
:::

::: solution exr:svd-tall-full
$A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ có các trị riêng 3 và 1, với $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$. Vậy $\sigma_1 = \sqrt3$, $\sigma_2 = 1$, $\mathbf{u}_1 = A\mathbf{v}_1/\sqrt3 = (1, 1, 2)/\sqrt6$ và $\mathbf{u}_2 = A\mathbf{v}_2 = (-1, 1, 0)/\sqrt2$. Một vectơ đơn vị trực giao với cả hai là $\mathbf{u}_3 = (1, 1, -1)/\sqrt3$. Khi đó
$$ A = \begin{bmatrix} 1/\sqrt6 & -1/\sqrt2 & 1/\sqrt3 \\ 1/\sqrt6 & 1/\sqrt2 & 1/\sqrt3 \\ 2/\sqrt6 & 0 & -1/\sqrt3 \end{bmatrix}\begin{bmatrix} \sqrt3 & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
Cột $\mathbf{u}_3$ sinh ra không gian null trái. Kiểm tra: $A^{\mathsf T}\mathbf{y} = (y_1 + y_3, y_2 + y_3) = \mathbf{0}$ cho $\mathbf{y} = c(1, 1, -1)$.
:::

::: solution exr:svd-ellipse
1. $\mathbf{x} = A^{-1}\mathbf{y}$, nên $\lVert \mathbf{x} \rVert^2 = \mathbf{y}^{\mathsf T}(A^{-1})^{\mathsf T}A^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y}$.
2. $AA^{\mathsf T} = \begin{bmatrix} 9 & 12 \\ 12 & 41 \end{bmatrix}$, có định thức 225, nên $(AA^{\mathsf T})^{-1} = \frac{1}{225}\begin{bmatrix} 41 & -12 \\ -12 & 9 \end{bmatrix}$ và elip là $41y_1^2 - 24y_1y_2 + 9y_2^2 = 225$. Với $\sigma_1\mathbf{u}_1 = 3\sqrt5\,(1, 3)/\sqrt{10} = (3, 9)/\sqrt2$: $(41 \cdot 9 - 24 \cdot 27 + 9 \cdot 81)/2 = (369 - 648 + 729)/2 = 225$.
3. $(AA^{\mathsf T})^{-1} = U\Sigma^{-2}U^{\mathsf T}$, với các trị riêng $1/\sigma_i^2$ và các vectơ riêng $\mathbf{u}_i$. Trong các tọa độ của @cor:principal-axes, phương trình là $y_1'^2/\sigma_1^2 + y_2'^2/\sigma_2^2 = 1$, một elip với các bán trục $\sigma_1$ dọc theo $\mathbf{u}_1$ và $\sigma_2$ dọc theo $\mathbf{u}_2$, đúng như @prop:ellipse khẳng định.
:::

::: solution exr:svd-condition-sensitivity
1. Các nghiệm là $(1, 1)$ và $(0, 2)$. Vế phải dịch chuyển $0.001$, thay đổi tương đối là $0.001/\lVert (2, 2.001) \rVert \approx 3.5 \times 10^{-4}$. Nghiệm dịch chuyển $\lVert (-1, 1) \rVert = \sqrt2$, thay đổi tương đối là $\sqrt2/\sqrt2 = 1$. Tỉ số khoảng 2800.
2. $\sigma_1 \approx 2.0005$ và $\sigma_2 \approx 4.999 \times 10^{-4}$, nên $\kappa(A) \approx 4002$. Hệ số quan sát được 2800 chỉ kém đánh giá một hệ số $\sqrt2$: $\mathbf{b}$ gần như hướng theo $\mathbf{u}_1 \approx (1, 1)/\sqrt2$, còn $\delta\mathbf{b} = (0, 0.001)$ tạo một góc $45°$ với $\mathbf{u}_2 \approx (1, -1)/\sqrt2$.
3. Ảnh của đường tròn đơn vị là một elip mảnh dọc theo $(1, 1)$, với nửa bề rộng $5 \times 10^{-4}$. Một dịch chuyển nhỏ của $\mathbf{b}$ theo bề rộng của elip đòi hỏi một dịch chuyển của $\mathbf{x}$ lớn hơn khoảng 2000 lần dọc theo $\mathbf{v}_2$.
:::

::: solution exr:svd-jacobi-step
Các cột là $\mathbf{w}_1 = (3, 4)$ và $\mathbf{w}_2 = (0, 5)$, nên $\alpha = 25$, $\beta = 25$ và $\gamma = 20$. Khi đó $\zeta = 0$, $t = 1$ và $c = s = 1/\sqrt2$. Các cột mới là $(\mathbf{w}_1 - \mathbf{w}_2)/\sqrt2 = (3, -1)/\sqrt2$ và $(\mathbf{w}_1 + \mathbf{w}_2)/\sqrt2 = (3, 9)/\sqrt2$, có tích vô hướng $(9 - 9)/2 = 0$ và độ dài $\sqrt5$ và $3\sqrt5$. Các cột của $V$ trở thành $(1, -1)/\sqrt2$ và $(1, 1)/\sqrt2$. Vòng quét tiếp theo thấy các cột đã trực giao và dừng lại. Sau khi sắp xếp, $\sigma_1 = 3\sqrt5$ với $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{u}_1 = (1, 3)/\sqrt{10}$, và $\sigma_2 = \sqrt5$ với $\mathbf{v}_2 = (1, -1)/\sqrt2$ và $\mathbf{u}_2 = (3, -1)/\sqrt{10}$. Đây là @ex:svd-square với dấu của cả $\mathbf{u}_2$ và $\mathbf{v}_2$ được đổi.
:::

::: solution exr:svd-best-rank-one
1. $A_1 = \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix}$ theo @sec:reading-the-svd. Sai số $A - A_1$ có hạng một với giá trị kỳ dị duy nhất $\sqrt5$, nên cả hai sai số đều bằng $\sqrt5 \approx 2.236$.
2. $A - B = \begin{bmatrix} 3 & 0 \\ 0 & 0 \end{bmatrix}$ có chuẩn 3, lớn hơn $\sqrt5$, đúng như @thm:eckart-young khẳng định.
:::

::: solution exr:svd-transpose
Từ $A = U\Sigma V^{\mathsf T}$ ta được $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$. Ở đây $V$ và $U$ trực giao và $\Sigma^{\mathsf T}$ là ma trận cỡ $n \times m$ với cùng các số dương $\sigma_1, \dots, \sigma_r$ trên đường chéo. Vậy đây là một SVD của $A^{\mathsf T}$, với các cột của $V$ là các vectơ kỳ dị trái và các cột của $U$ là các vectơ kỳ dị phải. Khi đó $\lVert A^{\mathsf T} \rVert = \sigma_1 = \lVert A \rVert$ theo @thm:norm-sigma. Với $A$ vuông khả nghịch, cả $n$ giá trị kỳ dị đều trùng nhau, nên $\kappa(A^{\mathsf T}) = \sigma_1/\sigma_n = \kappa(A)$.
:::

::: solution exr:svd-norm-sigma
$\lVert A \rVert_F^2 = \operatorname{tr}(A^{\mathsf T}A)$, và theo @thm:trace-det-eigenvalues, vết bằng tổng các trị riêng của $A^{\mathsf T}A$. Các trị riêng này là $\sigma_1^2, \dots, \sigma_p^2$ và các số không. Một cách khác: $\lVert QB \rVert_F = \lVert B \rVert_F$ với $Q$ trực giao, vì $Q$ giữ nguyên độ dài của mỗi cột của $B$. Điều tương tự đúng với $BR$, bằng cách lấy chuyển vị. Vậy $\lVert A \rVert_F = \lVert U\Sigma V^{\mathsf T} \rVert_F = \lVert \Sigma \rVert_F$, và đại lượng này bằng $\sqrt{\sigma_1^2 + \dots + \sigma_p^2}$.
:::

::: solution exr:svd-polar
1. $A = U\Sigma V^{\mathsf T} = (UV^{\mathsf T})(V\Sigma V^{\mathsf T})$. Nhân tử thứ nhất trực giao vì là tích của các ma trận trực giao. Nhân tử thứ hai đối xứng với các trị riêng $\sigma_i \ge 0$, nên nó nửa xác định dương.
2. Với $V = \frac{1}{\sqrt2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ và $U = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}$ lấy từ @ex:svd-square,
$$ S = 3\sqrt5\,\mathbf{v}_1\mathbf{v}_1^{\mathsf T} + \sqrt5\,\mathbf{v}_2\mathbf{v}_2^{\mathsf T} = \sqrt5\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} , \qquad Q = UV^{\mathsf T} = \frac{1}{\sqrt5}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} . $$
Kiểm tra: $QS = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. $Q$ là phép quay một góc có tang bằng $\tfrac12$.
3. $S^2 = V\Sigma^2V^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}U\Sigma V^{\mathsf T} = A^{\mathsf T}A$. Nếu $A = QS$ với $Q$ trực giao và $S$ nửa xác định dương thì $A^{\mathsf T}A = SQ^{\mathsf T}QS = S^2$, nên $S$ là căn bậc hai nửa xác định dương của $A^{\mathsf T}A$, và theo @exr:sym-square-root, căn bậc hai này là duy nhất. Khi $A$ khả nghịch, $S$ cũng khả nghịch, và $Q = AS^{-1}$ cũng duy nhất.
:::

::: solution exr:svd-penrose
Viết $A = U\Sigma V^{\mathsf T}$ và $X = V\Sigma^{+}U^{\mathsf T}$. Khi đó $AXA = U\Sigma\Sigma^{+}\Sigma V^{\mathsf T} = A$, vì trên đường chéo $\sigma \cdot \sigma^{-1} \cdot \sigma = \sigma$ và các số không vẫn là không. Tương tự, $XAX = V\Sigma^{+}\Sigma\Sigma^{+}U^{\mathsf T} = X$. Tiếp theo, $AX = U(\Sigma\Sigma^{+})U^{\mathsf T}$, và $\Sigma\Sigma^{+}$ là ma trận đường chéo với $r$ số một và các số không, nên $AX$ đối xứng. $XA = V(\Sigma^{+}\Sigma)V^{\mathsf T}$ cũng vậy.

Về tính duy nhất, giả sử cả $X$ và $Y$ đều thỏa mãn bốn phương trình. Lần lượt dùng các phương trình,
$$ X = XAX = X(AX)^{\mathsf T} = XX^{\mathsf T}A^{\mathsf T} = XX^{\mathsf T}A^{\mathsf T}Y^{\mathsf T}A^{\mathsf T} = X(AX)^{\mathsf T}(AY)^{\mathsf T} = XAXAY = XAY , $$
$$ Y = YAY = (YA)^{\mathsf T}Y = A^{\mathsf T}Y^{\mathsf T}Y = A^{\mathsf T}X^{\mathsf T}A^{\mathsf T}Y^{\mathsf T}Y = (XA)^{\mathsf T}(YA)^{\mathsf T}Y = XAYAY = XAY . $$
Vậy $X = Y$.
:::

::: solution exr:svd-eigen-bound
1. Cho $A\mathbf{x} = \lambda\mathbf{x}$ với $\mathbf{x}$ là một vectơ đơn vị thực. Khi đó $\lambda^2 = \lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x}$, và theo @thm:rayleigh, đại lượng này nằm giữa trị riêng nhỏ nhất và trị riêng lớn nhất của $A^{\mathsf T}A$, tức là giữa $\sigma_n^2$ và $\sigma_1^2$.
2. Theo @thm:trace-det-eigenvalues, $\det A$ là tích các trị riêng, và theo @eq:svd-det, $|\det A| = \sigma_1\cdots\sigma_n$.
3. Cả hai trị riêng đều bằng 1, trong khi $\sigma_1 \approx 10.099$ và $\sigma_2 \approx 0.099$, với tích bằng 1. Các lũy thừa là $A^k = \begin{bmatrix} 1 & 10k \\ 0 & 1 \end{bmatrix}$, nên $\lVert A^k \rVert$ tăng như $10k$, chậm hơn nhiều so với cận $\sigma_1^k$. Các trị riêng quyết định sự tăng trưởng của $A^k$ khi $k$ lớn; các giá trị kỳ dị quyết định mức kéo giãn lớn nhất trong một bước.
:::

::: solution exr:svd-randomized
1. Phép kiểm thử in ra các sai số tương đối lớn nhất $1.2 \times 10^{-1}$, $2.2 \times 10^{-2}$ và $3.6 \times 10^{-3}$ với $q = 0, 1, 2$.
2. $(AA^{\mathsf T})^qA = U\Sigma^{2q+1}V^{\mathsf T}$, với các giá trị kỳ dị $\sigma_i^{2q+1}$ và cùng các vectơ kỳ dị. Mẫu $Y$ là một tổ hợp ngẫu nhiên của các $\sigma_i^{2q+1}\mathbf{u}_i$. Các thành phần dọc theo $\mathbf{u}_i$ với $i > k + p$ nhỏ đi theo hệ số $(\sigma_i/\sigma_k)^{2q+1}$, nên $Y$ nằm gần bao tuyến tính của $\mathbf{u}_1, \dots, \mathbf{u}_k$ hơn. Các giá trị kỳ dị của bức ảnh giảm chậm sau $\sigma_{20}$, nên tỉ số $\sigma_{31}/\sigma_{20}$ không nhỏ, và các lũy thừa có ích.
3. Với $l = k + p$, các tích $A\Omega$ và $Q^{\mathsf T}A$ mỗi tích tốn $mnl$, mỗi bước lũy thừa tốn $2mnl$, và mỗi lần trực chuẩn hóa tốn khoảng $2ml^2$. SVD của ma trận cỡ $l \times n$ rẻ khi $l$ nhỏ. Với $m = n = 128$, $l = 30$ và $q = 2$, tổng cộng khoảng $3 \times 10^6$ phép nhân. Một vòng quét của @alg:svd-jacobi tốn $n(n - 1)/2$ phép quay, mỗi phép quay khoảng $7m + 4n$, tức là khoảng $10^7$, và bức ảnh cần 13 vòng quét.
:::

::: solution exr:svd-interlacing
$B^{\mathsf T}B$ là $A^{\mathsf T}A$ bỏ đi hàng cuối và cột cuối. Gọi $\lambda_k$ và $\mu_k$ là các trị riêng của $A^{\mathsf T}A$ và $B^{\mathsf T}B$, và đồng nhất $\mathbb{R}^{n-1}$ với không gian con $H$ của $\mathbb{R}^n$ gồm các vectơ có thành phần cuối bằng 0. Với $\mathbf{x}$ thuộc $H$, hai thương Rayleigh bằng nhau, vì $B\mathbf{x}' = A\mathbf{x}$.

Theo @exr:sym-courant-fischer, $\mu_k$ là giá trị lớn nhất, lấy trên các không gian con $W$ của $H$ có số chiều $k$, của giá trị nhỏ nhất của thương Rayleigh trên $W$. Các không gian $W$ này nằm trong số các không gian con số chiều $k$ của $\mathbb{R}^n$, nên $\mu_k \le \lambda_k$. Tiếp theo, cho $V$ là một không gian con bất kỳ của $\mathbb{R}^n$ có số chiều $k + 1$. Khi đó $V \cap H$ có số chiều ít nhất là $k$, nên nó chứa một không gian con $W$ có số chiều $k$. Giá trị nhỏ nhất của thương trên $V$ không vượt quá giá trị nhỏ nhất của nó trên $W$, và giá trị này không vượt quá $\mu_k$. Lấy giá trị lớn nhất theo $V$, ta được $\lambda_{k+1} \le \mu_k$. Phép lấy căn bậc hai giữ nguyên thứ tự, nên $\sigma_k(A) \ge \sigma_k(B) \ge \sigma_{k+1}(A)$.

Với ví dụ, $\sigma(A) = \sqrt7, 1, 1$ và $\sigma(B) = \sqrt5, 1$, và $\sqrt7 \ge \sqrt5 \ge 1 \ge 1 \ge 1$.
:::

::: hint exr:svd-two-by-two
$A^{\mathsf T}A$ có các phần tử trên đường chéo bằng nhau, nên các vectơ riêng của nó là $(1, 1)$ và $(-1, 1)$.
:::

::: hint exr:svd-rank-one
Với một ma trận $\mathbf{a}\mathbf{b}^{\mathsf T}$, hãy chia $\mathbf{a}$ và $\mathbf{b}$ cho độ dài của chúng.
:::

::: hint exr:svd-diagonal
Giá trị kỳ dị không bao giờ âm. Hãy đưa dấu vào một cột của $U$.
:::

::: hint exr:svd-norm-condition
Tỉ số vàng thỏa mãn $\varphi^2 = \varphi + 1$.
:::

::: hint exr:svd-symmetric
Tính $A^{\mathsf T}A = A^2$ từ phân tích phổ.
:::

::: hint exr:svd-ellipse
Viết $\mathbf{x} = A^{-1}\mathbf{y}$ và dùng $(A^{-1})^{\mathsf T}A^{-1} = (AA^{\mathsf T})^{-1}$.
:::

::: hint exr:svd-polar
Chèn $V^{\mathsf T}V = I$ vào giữa $U$ và $\Sigma$.
:::

::: hint exr:svd-penrose
Về tính duy nhất, dùng bốn phương trình để đi từ $X$ đến $XAY$ và từ $Y$ đến $XAY$.
:::

::: hint exr:svd-eigen-bound
Lấy một vectơ riêng đơn vị $\mathbf{x}$ và tính $\lVert A\mathbf{x} \rVert$ theo hai cách.
:::

::: hint exr:svd-randomized
Viết $q$ bước lũy thừa qua SVD của $A$.
:::

::: hint exr:svd-interlacing
$B^{\mathsf T}B$ là một ma trận con chính của $A^{\mathsf T}A$. Dùng nguyên lý minimax của @exr:sym-courant-fischer hai lần.
:::
