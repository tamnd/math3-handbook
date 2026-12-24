---
title: Bài tập
source: content/A1-linear-algebra/13-svd/exercises.md
source_hash: "6ba8e09e"
translator: agent
reviewed_by: ""
---

::: exercise exr:svd-two-by-two {level=1}
Tìm phân tích giá trị kỳ dị của $A = \begin{bmatrix} 2 & 2 \\ -1 & 1 \end{bmatrix}$. Vẽ đường tròn đơn vị, các vectơ $\mathbf{v}_1$, $\mathbf{v}_2$, và elip cùng các vectơ $\sigma_1\mathbf{u}_1$, $\sigma_2\mathbf{u}_2$.
:::

::: exercise exr:svd-rank-one {level=1}
Cho $A = \mathbf{a}\mathbf{b}^{\mathsf T}$ với $\mathbf{a} = (1, 2, 2)$ và $\mathbf{b} = (1, 2)$.

1. Viết ra $A$ và tìm hạng của nó.
2. Tìm SVD rút gọn của $A$. Biểu diễn $\sigma_1$ qua $\mathbf{a}$ và $\mathbf{b}$.
3. Bổ sung thành một SVD đầy đủ: tìm $\mathbf{v}_2$ và hai vectơ $\mathbf{u}_2$, $\mathbf{u}_3$.
:::

::: exercise exr:svd-diagonal {level=1}
Tìm một SVD của mỗi ma trận sau. Chú ý thứ tự và dấu.

1. $\begin{bmatrix} 3 & 0 \\ 0 & -5 \end{bmatrix}$
2. $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$
:::

::: exercise exr:svd-read {level=1}
Một ma trận cỡ $4 \times 3$ có một SVD $A = U\Sigma V^{\mathsf T}$ với các giá trị kỳ dị $6$, $2$, $0$, các cột $\mathbf{u}_1, \dots, \mathbf{u}_4$ của $U$ và $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$ của $V$. Hãy trả lời theo các vectơ này.

1. Hạng của $A$ bằng bao nhiêu? Cho một cơ sở của mỗi không gian con trong bốn không gian con của nó.
2. Tìm $\lVert A \rVert$ và $\lVert A \rVert_F$.
3. Tìm mọi nghiệm của $A\mathbf{x} = \mathbf{0}$ và của $A\mathbf{x} = \mathbf{u}_1$. Phương trình $A\mathbf{x} = \mathbf{u}_3$ có nghiệm không?
:::

::: exercise exr:svd-norm-condition {level=2}
Cho $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, phép trượt của Chương 3.

1. Tìm các giá trị kỳ dị của $A$. Chứng tỏ rằng chúng là $\varphi$ và $1/\varphi$, trong đó $\varphi = (1 + \sqrt5)/2$.
2. Tìm $\lVert A \rVert$, $\lVert A \rVert_F$ và $\kappa(A)$, và kiểm tra @thm:norm-sigma đối với chuẩn Frobenius.
3. Cả hai trị riêng của $A$ đều bằng 1. Vì sao chúng không nói gì về mức kéo giãn của $A$?
:::

::: exercise exr:svd-pinv-small {level=2}
Tìm giả nghịch đảo của mỗi ma trận sau từ SVD của nó, và kiểm tra $AA^{+}A = A$.

1. $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$
2. cột $\begin{bmatrix} 1 \\ 1 \end{bmatrix}$
3. hàng $\begin{bmatrix} 1 & 2 & 2 \end{bmatrix}$
4. $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$
:::

::: exercise exr:svd-symmetric {level=2}
Cho $A$ là ma trận đối xứng với phân tích phổ $A = Q\Lambda Q^{\mathsf T}$.

1. Chứng minh rằng các giá trị kỳ dị của $A$ là các số $|\lambda_i|$, xếp theo thứ tự giảm dần.
2. Tìm một SVD của $A$ từ $Q$ và $\Lambda$. Khi nào ta có thể lấy $U = V = Q$?
3. Làm điều này với $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.
:::

::: exercise exr:svd-orthogonal {level=2}
1. Tìm các giá trị kỳ dị của một ma trận trực giao $Q$, và một SVD của $Q$.
2. Chứng minh rằng một ma trận vuông có mọi giá trị kỳ dị bằng 1 là ma trận trực giao.
3. Các giá trị kỳ dị của $cQ$, với $c$ là một số, là gì?
:::

::: exercise exr:svd-tall-full {level=2}
Tìm SVD đầy đủ của $A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{bmatrix}$, với $U$ cấp 3. Cột nào của $U$ sinh ra không gian null trái? Kiểm tra câu trả lời bằng phương trình $A^{\mathsf T}\mathbf{y} = \mathbf{0}$.
:::

::: exercise exr:svd-ellipse {level=2}
Cho $A$ là ma trận khả nghịch cỡ $2 \times 2$.

1. Chứng minh rằng $\mathbf{y} = A\mathbf{x}$ có $\lVert \mathbf{x} \rVert = 1$ khi và chỉ khi $\mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y} = 1$.
2. Viết phương trình này với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, và kiểm tra rằng $\sigma_1\mathbf{u}_1$ thỏa mãn nó.
3. Dùng @cor:principal-axes để đọc ra các bán trục của elip từ phương trình. So sánh với @prop:ellipse.
:::

::: exercise exr:svd-condition-sensitivity {level=2 compute=true}
Cho $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \end{bmatrix}$.

1. Giải $A\mathbf{x} = (2, 2.001)$ và $A\mathbf{x} = (2, 2.002)$. So sánh thay đổi tương đối của $\mathbf{b}$ với thay đổi tương đối của $\mathbf{x}$.
2. Tính các giá trị kỳ dị và $\kappa(A)$, bằng tay hoặc bằng gói Go. Ở đây đánh giá @eq:condition-bound có gần chặt không?
3. Giải thích kết quả bằng hình ảnh của elip.
:::

::: exercise exr:svd-jacobi-step {level=2}
Áp dụng một phép quay của @alg:svd-jacobi cho các cột của $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. Tìm $\alpha$, $\beta$, $\gamma$, $\zeta$, $t$, $c$, $s$ và các cột mới. Chứng tỏ rằng một phép quay cho toàn bộ SVD, và so sánh với @ex:svd-square.
:::

::: exercise exr:svd-best-rank-one {level=2}
Với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$:

1. Tìm $A_1$ và các sai số $\lVert A - A_1 \rVert$ và $\lVert A - A_1 \rVert_F$.
2. Ma trận $B = \begin{bmatrix} 0 & 0 \\ 4 & 5 \end{bmatrix}$ cũng có hạng một. Tìm $\lVert A - B \rVert$, và kiểm tra rằng nó lớn hơn $\lVert A - A_1 \rVert$.
:::

::: exercise exr:svd-transpose {level=3 lean=true}
Chứng minh rằng $A$ và $A^{\mathsf T}$ có cùng các giá trị kỳ dị dương, với vai trò của các vectơ kỳ dị trái và phải đổi chỗ cho nhau. Suy ra $\lVert A^{\mathsf T} \rVert = \lVert A \rVert$, và $\kappa(A^{\mathsf T}) = \kappa(A)$ với $A$ vuông khả nghịch.
:::

::: exercise exr:svd-norm-sigma {level=3 lean=true}
Chứng minh phần chuẩn Frobenius của @thm:norm-sigma: $\lVert A \rVert_F^2 = \sigma_1^2 + \dots + \sigma_p^2$.
:::

::: exercise exr:svd-polar {level=3}
1. Chứng minh rằng mọi ma trận vuông đều là tích $A = QS$ của một ma trận trực giao $Q$ và một ma trận đối xứng nửa xác định dương $S$. Đây là phân tích cực. Dùng $Q = UV^{\mathsf T}$ và $S = V\Sigma V^{\mathsf T}$.
2. Tìm $Q$ và $S$ với $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$.
3. Chứng minh rằng $S^2 = A^{\mathsf T}A$. Dùng @exr:sym-square-root để chứng minh rằng $S$ là duy nhất, và $Q$ là duy nhất khi $A$ khả nghịch.
:::

::: exercise exr:svd-penrose {level=3}
Kiểm tra rằng $X = A^{+}$ thỏa mãn bốn phương trình của @rem:penrose. Sau đó chứng minh rằng ma trận $X$ có bốn tính chất này là duy nhất: nếu cả $X$ và $Y$ đều có chúng, hãy chứng minh $X = XAX = \dots = Y$.
:::

::: exercise exr:svd-eigen-bound {level=3}
Cho $A$ là ma trận vuông có một trị riêng thực $\lambda$.

1. Chứng minh rằng $\sigma_n \le |\lambda| \le \sigma_1$.
2. Chứng minh rằng $|\det A| = \sigma_1\cdots\sigma_n$ bằng tích các $|\lambda_i|$ khi mọi trị riêng đều thực.
3. Với $A = \begin{bmatrix} 1 & 10 \\ 0 & 1 \end{bmatrix}$, so sánh các trị riêng với các giá trị kỳ dị. Điều này nói gì về $A^k$ so với $\sigma_1^k$?
:::

::: exercise exr:svd-randomized {level=4 compute=true source=halko2011}
Hàm `Randomized(a, k, p, q, rng)` của gói Go ước lượng $k$ giá trị kỳ dị lớn nhất. Nó nhân $A$ với một ma trận $\Omega$ cỡ $n \times (k + p)$ gồm các số ngẫu nhiên, trực chuẩn hóa các cột của $Y = A\Omega$, và trả về các giá trị kỳ dị của ma trận nhỏ $Q^{\mathsf T}A$.

1. Chạy hàm trên bức ảnh thử nghiệm với $k = 20$, $p = 10$ và $q = 0, 1, 2$ bước lũy thừa, và so sánh với `SVD`. Phép kiểm thử `TestRandomized` in ra sai số tương đối lớn nhất.
2. $q$ bước lũy thừa thay $A$ bằng $(AA^{\mathsf T})^qA$. Các giá trị kỳ dị của ma trận này là gì? Dùng chúng để giải thích vì sao sai số giảm khi $q$ tăng.
3. Đếm số phép nhân của một lần chạy và so với số phép nhân của một vòng quét của @alg:svd-jacobi với một ma trận cỡ $m \times n$.
:::

::: exercise exr:svd-interlacing {level=4 source=hornjohnson2013}
Cho $A$ là ma trận cỡ $m \times n$ với $m \ge n$, và gọi $B$ là ma trận thu được từ $A$ bằng cách bỏ cột cuối cùng. Chứng minh rằng các giá trị kỳ dị đan xen nhau:
$$ \sigma_1(A) \ge \sigma_1(B) \ge \sigma_2(A) \ge \sigma_2(B) \ge \dots \ge \sigma_{n-1}(B) \ge \sigma_n(A) . $$
Kiểm tra điều này với $A = \begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \end{bmatrix}$.
:::

## Cùng trao đổi

- Giải thích cho một người bạn cùng học, bằng hình vẽ, ba bước của @fig:svd-opening với một ma trận do bạn chọn. Sau đó để bạn ấy chọn một ma trận và đoán xem bước nào trong ba bước thay đổi nhiều nhất.
- Thảo luận vì sao các giá trị kỳ dị của một ma trận thường hữu ích hơn các trị riêng của nó. Tìm một ma trận mà hai loại giá trị này cách xa nhau, và một lớp ma trận mà chúng trùng nhau.
- Trao đổi với một người bạn về những gì bị mất khi một bức ảnh hạng 128 được giữ ở hạng 20. Những phần nào của bức ảnh còn lại ở hạng thấp, và những phần nào không? Hãy thử thiết kế một bức ảnh nén kém.
- Một dự án nhỏ: viết một chương trình Go đọc một bức ảnh xám ở định dạng PGM, giữ lại $k$ giá trị kỳ dị, và ghi kết quả ra. Thử nó trên một bức ảnh chụp đã chuyển sang PGM, và so sánh các sai số với @fig:eckart-young-error.
