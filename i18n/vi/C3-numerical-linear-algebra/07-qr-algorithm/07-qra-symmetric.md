---
title: Bài toán ba đường chéo đối xứng
source: content/C3-numerical-linear-algebra/07-qr-algorithm/07-qra-symmetric.md
source_hash: "6596dcc1"
translator: agent
reviewed_by: ""
---

Một ma trận đối xứng được đưa về một ma trận [[tridiagonal-matrix|ba đường chéo]] đối xứng $T$ với $4 n^{3} / 3$ flop (@thm:qra-hessenberg-reduction). Các trị riêng của nó là số thực và các vectơ riêng của nó trực giao. Mục này đưa ra ba cách để hoàn tất: bước QR, phương pháp chia đôi, và chia để trị.

## Bước QR đối xứng ẩn

Cho $T$ có các phần tử đường chéo $a_1, \dots, a_n$ và các phần tử ngoài đường chéo $b_1, \dots, b_{n - 1}$. Bước của @sec:qra-step với phép dịch Wilkinson $\mu$ (@eq:evc-wilkinson-shift) giữ nguyên dạng ba đường chéo và tốn $O(n)$ flop (@prop:qra-step-cost). Nó chạy ở dạng ẩn: phép quay đầu tiên đến từ $(a_1 - \mu, b_1)$, và các phép quay còn lại đuổi một chỗ phình.

::: algorithm alg:qra-symmetric-qr (QR đối xứng với phép dịch Wilkinson)
1. $m \leftarrow n$; trong khi $m > 1$:
2. $\quad$ tìm $l \le m$ lớn nhất với $l = 1$ hoặc $\lvert b_{l - 1} \rvert \le u (\lvert a_{l - 1} \rvert + \lvert a_l \rvert)$, và đặt phần tử $b_{l - 1} \leftarrow 0$ ấy
3. $\quad$ nếu $l = m$ thì nhận $a_m$, $m \leftarrow m - 1$, và quay lại bước 1
4. $\quad \mu \leftarrow$ phép dịch Wilkinson của khối có các hàng $(a_{m - 1}, b_{m - 1})$ và $(b_{m - 1}, a_m)$
5. $\quad x \leftarrow a_l - \mu$, $z \leftarrow b_l$
6. $\quad$ với $k = l, \dots, m - 1$: tìm phép quay $G_k$ trong các tọa độ $k, k + 1$ khử $z$ theo $x$; $T \leftarrow G_k^{\mathsf T} T G_k$; nếu $k < m - 1$ thì $x \leftarrow b_k$ và $z \leftarrow t_{k + 2, k}$, chỗ phình
7. trả về $a_1, \dots, a_n$
:::

`SymmetricQR` trong `examples/C3/hqr/` làm theo thuật toán này. Trên ma trận Laplace cấp 100, nó cần 210 bước, khoảng hai bước cho mỗi trị riêng, và sai số lớn nhất là $1.0 \cdot 10^{-14}$. Thuật toán Francis cho $2.2 \cdot 10^{-14}$ trên cùng ma trận đó. Các trị riêng không kèm vectơ riêng tốn $O(n^{2})$ flop sau phép rút gọn. Việc tích lũy các phép quay để có các vectơ riêng nâng tổng chi phí lên khoảng $9 n^{3}$ [@golubvanloan2013, Section 8.3].

## Phương pháp chia đôi

C1 đã đếm các trị riêng của $T$ nằm dưới $x$ bằng dấu của một [[sturm-sequence|dãy Sturm]] (@thm:evc-sturm-count). Mỗi lần đếm tốn $O(n)$ flop. Phương pháp chia đôi trên số đếm tìm trị riêng thứ $k$ đến độ chính xác tùy ý, khoảng một bit cho mỗi lần đếm. Đây là phương pháp được ưa chọn khi cần một vài trị riêng, hoặc các trị riêng trong một khoảng. Sau đó phép lặp nghịch đảo cho các vectơ riêng của chúng.

## Chia để trị

**Phương pháp chia để trị cho trị riêng** của Cuppen tách bài toán ba đường chéo thành hai nửa [@cuppen1981]. Đặt $m = \lfloor n / 2 \rfloor$, $\beta = b_m$ và $v = e_m + e_{m + 1}$. Khi đó
$$ T = \begin{pmatrix} T_1' & 0 \\ 0 & T_2' \end{pmatrix} + \beta v v^{\mathsf T} , $$ {#eq:qra-dc-split}
trong đó $T_1'$ là khối đầu cấp $m$ với $\beta$ được trừ khỏi phần tử đường chéo cuối của nó, và $T_2'$ là khối cuối với $\beta$ được trừ khỏi phần tử đường chéo đầu của nó. Giải hai nửa, $T_i' = Q_i D_i Q_i^{\mathsf T}$. Với $Q = \operatorname{diag}(Q_1, Q_2)$ và $D = \operatorname{diag}(D_1, D_2)$,
$$ T = Q (D + \beta z z^{\mathsf T}) Q^{\mathsf T} , \qquad z = Q^{\mathsf T} v . $$ {#eq:qra-dc-merge}
Vectơ $z$ chứa hàng cuối của $Q_1$ và hàng đầu của $Q_2$. Phần còn lại là một ma trận đường chéo cộng với một ma trận hạng một.

::: definition def:qra-secular (Phương trình thế kỷ)
Cho $D = \operatorname{diag}(d_1, \dots, d_n)$, $z \in \mathbb{R}^n$ và $\rho \ne 0$. **Hàm thế kỷ** của $D + \rho z z^{\mathsf T}$ là
$$ f(\lambda) = 1 + \rho \sum_{i = 1}^{n} \frac{z_i^{2}}{d_i - \lambda} , $$ {#eq:qra-secular}
và $f(\lambda) = 0$ là **phương trình thế kỷ**.
:::

::: lean def:qra-secular
:::

Tên gọi của [[secular-equation|phương trình thế kỷ]] đến từ cơ học thiên thể, nơi các phương trình như vậy cho những thay đổi chậm (thế kỷ) của quỹ đạo các hành tinh. @fig:qra-secular vẽ hàm thế kỷ với $n = 4$.

::: theorem thm:qra-secular (Trị riêng của một thay đổi hạng một)
Cho $n \ge 2$, cho $d_1 < d_2 < \dots < d_n$, cho mọi $z_i \ne 0$, và cho $\rho > 0$. Các trị riêng của $D + \rho z z^{\mathsf T}$ là $n$ nghiệm $\lambda_1 < \dots < \lambda_n$ của phương trình thế kỷ, và chúng đan xen với các $d_i$:
$$ d_1 < \lambda_1 < d_2 < \lambda_2 < \dots < d_n < \lambda_n < d_n + \rho \lVert z \rVert^{2} . $$ {#eq:qra-interlace}
Một vectơ riêng ứng với $\lambda_i$ là $(D - \lambda_i I)^{-1} z$.
:::

::: proof
Không $d_j$ nào là trị riêng. Nếu $(D + \rho z z^{\mathsf T}) x = d_j x$ thì hàng $j$ cho $\rho z_j (z^{\mathsf T} x) = 0$, nên $z^{\mathsf T} x = 0$ và $D x = d_j x$. Khi đó $x$ là một bội của $e_j$, và $z^{\mathsf T} x = z_j x_j \ne 0$, mâu thuẫn.

Cho $\lambda$ là một trị riêng với vectơ riêng $x$. Khi đó $(D - \lambda I) x = -\rho (z^{\mathsf T} x) z$, và $z^{\mathsf T} x \ne 0$ vì $D - \lambda I$ khả nghịch. Do đó $x$ là một bội của $(D - \lambda I)^{-1} z$. Nhân $x = -\rho (z^{\mathsf T} x) (D - \lambda I)^{-1} z$ với $z^{\mathsf T}$ rồi chia cho $z^{\mathsf T} x$ cho $f(\lambda) = 0$. Ngược lại, nếu $f(\lambda) = 0$ thì
$$ (D + \rho z z^{\mathsf T}) (D - \lambda I)^{-1} z = \lambda (D - \lambda I)^{-1} z + f(\lambda) z = \lambda (D - \lambda I)^{-1} z . $$
Bây giờ $f'(\lambda) = \rho \sum z_i^{2} / (d_i - \lambda)^{2} > 0$, nên $f$ tăng giữa các cực điểm của nó. Gần $d_i$, nó dần tới $+\infty$ từ bên trái và tới $-\infty$ từ bên phải. Vậy $f$ có một nghiệm trong mỗi khoảng $(d_i, d_{i + 1})$ và một nghiệm ở bên phải $d_n$, nơi nó tăng dần về 1. Nó không có nghiệm nào ở bên trái $d_1$, nơi nó nằm trên 1. Tại $\lambda = d_n + \rho \lVert z \rVert^{2}$, mọi $\lvert d_i - \lambda \rvert \ge \rho \lVert z \rVert^{2}$, với bất đẳng thức ngặt khi $i < n$, nên $f(\lambda) > 0$. Đây là $n$ nghiệm, nên chúng là toàn bộ các trị riêng.
:::

::: lean thm:qra-secular
:::

::: figure fig:qra-secular {fig=c3-qra-secular width=0.9}
Hàm thế kỷ với $d = (1, 2, 3.5, 4.5)$, $z_i = 0.5$ và $\rho = 1$. Các cực điểm là các đường nét đứt. Mỗi nhánh đi lên qua số không đúng một lần (các chấm màu nhấn), tại 1.17, 2.23, 3.73 và 4.87; nghiệm cuối nằm dưới $d_4 + \rho \lVert z \rVert^{2} = 5.5$.
:::

Nếu $\rho < 0$, áp dụng định lý cho $-D - \rho z z^{\mathsf T}$. Nếu có $z_i = 0$ thì $d_i$ là một trị riêng với vectơ riêng $e_i$. Nếu $d_i = d_j$, một phép quay trong các tọa độ $i, j$ làm cho một trong hai $z_i, z_j$ bằng không. [[matrix-deflation|Phép hạ bậc]] này thường gặp trong thực hành và tiết kiệm nhiều công sức.

Mỗi nghiệm được tìm trong khoảng của nó bằng phương pháp Newton trên @eq:qra-secular, có phương pháp chia đôi làm chốt an toàn. Gốc tọa độ được dời đến cực điểm gần hơn, để $\lambda - d_i$ được tính với sai số tương đối nhỏ. `Secular` trong `examples/C3/hqr/` làm việc này.

Công thức $(D - \lambda_i I)^{-1} z$ mất tính trực giao khi các nghiệm nằm gần các cực điểm. Gu và Eisenstat đã sửa điều này [@gu1995]. Định thức của $D + \rho z z^{\mathsf T} - \lambda I$ là $\prod_i (d_i - \lambda) f(\lambda) = \prod_i (\lambda_i - \lambda)$, và tại $\lambda = d_j$ điều này cho
$$ z_j^{2} = \frac{\prod_{i} (\lambda_i - d_j)}{\rho \prod_{i \ne j} (d_i - d_j)} . $$ {#eq:qra-gu-eisenstat}
Họ đưa các nghiệm tính được vào @eq:qra-gu-eisenstat để có một vectơ $\hat z$, mà các nghiệm tính được là các trị riêng chính xác ứng với nó. Khi đó các vectơ $(D - \hat\lambda_i I)^{-1} \hat z$ trực giao với độ chính xác làm việc.

::: proposition prop:qra-cuppen-cost (Chi phí của chia để trị) {lean="none: một phép đếm flop, và cuốn sách không có mô hình chi phí của thuật toán trong Lean"}
Cho $n = 2^{p}$. Nếu mỗi lần ghép giải các phương trình thế kỷ của nó với $O(n^{2})$ flop và nhân $Q$ với ma trận vectơ riêng của $D + \rho z z^{\mathsf T}$ như các ma trận đặc, thì phương pháp chia để trị tốn
$$ \sum_{j = 0}^{p - 1} 2^{j} \Bigl( \frac{n}{2^{j}} \Bigr)^{3} + O(n^{2}) = \frac{4}{3} n^{3} \bigl( 1 - 4^{-p} \bigr) + O(n^{2}) \text{ flops.} $$ {#eq:qra-cuppen-cost}
:::

::: proof
Một lần ghép cấp $r$ nhân $Q = \operatorname{diag}(Q_1, Q_2)$, với hai khối cấp $r / 2$, với một ma trận $r \times r$. Việc đó tốn $2 \cdot 2 (r / 2)^{2} r = r^{3}$ flop. Mức $j$ của cây có $2^{j}$ lần ghép cấp $n / 2^{j}$, với chi phí $n^{3} / 4^{j}$. Lấy tổng chuỗi hình học; @fig:qra-dc-tree cho thấy các mức với $n = 16$. Các phương trình thế kỷ thêm $O(r^{2})$ cho mỗi lần ghép, tức là $O(n^{2})$ trên mọi mức.
:::

::: figure fig:qra-dc-tree {fig=c3-qra-dc-tree width=0.9}
Cây các phép tách với $n = 16$, có 31 nút. Các lần ghép ở bốn mức tốn $n^{3}$, $n^{3} / 4$, $n^{3} / 16$ và $n^{3} / 64$; với $n = 16$ tổng cộng là $4096 + 1024 + 256 + 64 = 5440$ flop.
:::

::: algorithm alg:qra-divide-conquer (Chia để trị)
1. nếu $n = 1$ thì trả về $d_1$ và $Q = [1]$
2. tách $T$ theo @eq:qra-dc-split, và giải $T_1'$ và $T_2'$ bằng chính thuật toán này
3. lập $D$, $z$ và $\rho = \beta$ theo @eq:qra-dc-merge; nếu $\rho < 0$ thì đổi dấu $D$ và $\rho$, và đổi dấu các trị riêng ở cuối
4. hạ bậc các $z_i$ nhỏ hơn $u \lVert T \rVert$ và các cặp gần nhau $d_i, d_j$
5. giải phương trình thế kỷ cho mỗi nghiệm còn lại bằng phương pháp Newton có phương pháp chia đôi làm chốt an toàn
6. lập $\hat z$ theo @eq:qra-gu-eisenstat và các vectơ đơn vị $w_i \parallel (D - \lambda_i I)^{-1} \hat z$
7. trả về các $\lambda_i$ và $Q [w_1, \dots, w_n]$, đã sắp xếp
:::

`DivideConquer` trong `examples/C3/hqr/` làm theo @alg:qra-divide-conquer. Trên ma trận Laplace cấp 100, sai số lớn nhất của nó là $6.7 \cdot 10^{-16}$, và các vectơ riêng của nó trực giao đến $10^{-14}$. Nhờ phép hạ bậc, phương pháp này thường nhanh hơn nhiều so với @eq:qra-cuppen-cost, và LAPACK dùng nó trong thủ tục `dsyevd` để tính mọi vectơ riêng.

Dhillon và Parlett đi xa hơn với phương pháp nhiều biểu diễn tương đối vững [@dhillon2004]. Nó làm việc với các phân tích $L D L^{\mathsf T}$ của các bản sao có dịch chuyển của $T$ và tìm mỗi vectơ riêng với $O(n)$ flop, nên tìm tất cả với $O(n^{2})$ flop.

::: check chk:qra-symmetric
1. Hãy tìm các trị riêng của $\operatorname{diag}(1, 2) + z z^{\mathsf T}$ với $z = (1, 1) / \sqrt{2}$ từ phương trình thế kỷ, và kiểm tra @eq:qra-interlace.
2. Hãy viết phép tách @eq:qra-dc-split cho một ma trận ba đường chéo cấp 4.
3. Phương pháp chia đôi cần bao nhiêu lần đếm Sturm để tìm một trị riêng trong $[0, 4]$ với sai số dưới $10^{-12}$?
:::
