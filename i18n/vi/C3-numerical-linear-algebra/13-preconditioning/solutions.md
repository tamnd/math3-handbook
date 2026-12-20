---
title: Lời giải
source: content/C3-numerical-linear-algebra/13-preconditioning/solutions.md
source_hash: "062e1fce"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcd-opening
1. $M = 4I$, nên $z_k = r_k / 4$. Thừa số $1/4$ triệt tiêu trong $\beta_k$ và được bù lại trong $\alpha_k$, nên $x_k$ không đổi.
2. $\sqrt{103.1 / 9.96} \approx 3.2$.
3. Một lần giải với $M = A$ chính là bài toán ban đầu.
:::

::: answer chk:pcd-forms
1. Trong $\langle x, y \rangle = x^{\mathsf T} M^{-1} y$, theo @prop:pcd-pcg.
2. Tiền điều kiện phải (@prop:pcd-left-right-norms).
3. Các vectơ $z_j = M_j^{-1} v_j$. Với $M$ cố định, thêm một lần giải cho $x_k = M^{-1} V_k y_k$.
:::

::: answer chk:pcd-equivalence
1. $\kappa(M^{-1} A) \le 4 / 0.5 = 8$.
2. Ma trận con chính $2 \times 2$ với các hàng $i$ và $j$ xác định dương, nên $\hat{a}_{ij}^{2} < \hat{a}_{ii} \hat{a}_{jj} = 1$.
3. Lấy $S$ đường chéo và dương. Đường chéo của $S T S$ là $S^{2} D_T$, nên $(S^{2} D_T)^{-1/2} S T S (S^{2} D_T)^{-1/2} = D_T^{-1/2} T D_T^{-1/2}$.
:::

::: answer chk:pcd-incomplete
1. Mức $0 + 0 + 1 = 1$.
2. Mỗi phép cập nhật bị bỏ được chuyển về đường chéo của chính hàng của nó, nên tổng mỗi hàng của $R$ bằng không và $R e = 0$.
3. Nó không phải là một ma trận Z: $a_{14} = 2 > 0$.
:::

::: answer chk:pcd-splitting
1. $\check{L}$ của @eq:pcd-ssor-factor.
2. Trong hình tròn bán kính $0.5^{3} = 0.125$ tâm 1.
3. $\lVert A M - I \rVert_F^{2}$ là tổng của một số hạng cho mỗi cột, và số hạng cho cột $j$ chỉ phụ thuộc vào $m_j$.
:::

::: answer chk:pcd-saddle
1. $m = 8$. Phép phân tích khối là một phép tương đẳng giữa $K$ và $\operatorname{diag}(A, -S)$, và luật quán tính Sylvester đếm được $m$ trị riêng âm.
2. $\varphi / (\varphi - 1) = \varphi^{2} \approx 2.618$ với $\varphi = (1 + \sqrt{5})/2$, vì $\varphi - 1 = 1/\varphi$.
3. $S$ cần $m$ lần giải với $A$ và là một ma trận dày đặc cỡ $m \times m$. Việc đó tốn ngang với chính việc giải hệ.
:::

::: answer chk:pcd-next
1. Một sự trao đổi thông tin toàn cục ở mỗi bước, điều làm cho chặn trên $\kappa$ không phụ thuộc vào số miền con.
2. Nó là một ánh xạ tuyến tính cố định, đối xứng xác định dương khi phép làm trơn đối xứng và hội tụ.
3. Jacobi, các bộ tiền điều kiện đa thức và các nghịch đảo xấp xỉ thưa.
:::

## Bài tập

::: solution exr:pcd-pcg-hand
1. $z_0 = (1/4, 2/3)$, $r_0^{\mathsf T} z_0 = 19/12$, $A p_0 = (5/3, 9/4)$ và $p_0^{\mathsf T} A p_0 = 23/12$, nên $\alpha_0 = 19/23$. PCG kết thúc sau $n = 2$ bước, nên $x_2 = A^{-1} b = (1/11, 7/11)$.
2. $r_1 = b - \alpha_0 A p_0 = (-26/69, 13/92)$, và $r_0^{\mathsf T} M^{-1} r_1 = -26/276 + 26/276 = 0$.
:::

::: solution exr:pcd-scaling-2x2
Các trị riêng của $A$ là $(101 \pm \sqrt{9805})/2$, tức là 100.0101 và 0.9899, nên $\kappa(A) \approx 101.03$. Ma trận đã chia tỉ lệ có đường chéo bằng 1 và phần tử ngoài đường chéo $1/10$, với các trị riêng 1.1 và 0.9, nên $\kappa = 11/9$. Với $q = 2$, định lý chỉ cho $\kappa(E A E) \ge 0.611$, nói được ít hơn cả $\kappa \ge 1$. Thực ra các phần tử đường chéo bằng nhau là tối ưu với một ma trận $2 \times 2$. Với một ma trận đối xứng xác định dương $2 \times 2$, $\kappa + 1/\kappa + 2 = \operatorname{tr}^{2} / \det$, nên $\kappa$ tăng theo $\operatorname{tr}^{2} / \det$. Định thức của $E A E$ cố định sai khác thừa số $e_1^{2} e_2^{2}$, và vết $a_{11} e_1^{2} + a_{22} e_2^{2}$ nhỏ nhất với một tích cố định khi hai số hạng bằng nhau.
:::

::: solution exr:pcd-ic0-tridiagonal
Bước $k$ của phép khử chỉ thay đổi phần tử $(k + 1, k + 1)$, qua $l_{k + 1, k} u_{k, k + 1}$. Cả hai vị trí đều nằm trong cấu trúc thưa, nên không phép cập nhật nào bị bỏ qua. Vậy IC(0) bằng phân tích chính xác, mà với một ma trận đối xứng xác định dương chính là Cholesky. Không vị trí nào bị lấp đầy.
:::

::: solution exr:pcd-breakdown
Hàng 2: $l_{21} = -2/3$, $u_{22} = 3 - 4/3 = 5/3$, và phần lấp đầy $4/3$ tại $(2, 4)$ bị bỏ. Hàng 3: $l_{32} = -6/5$, $u_{33} = 3 - 12/5 = 3/5$, $u_{34} = -2$. Hàng 4: $l_{41} = 2/3$, phần lấp đầy $4/3$ tại $(4, 2)$ bị bỏ, đường chéo trở thành $3 - 4/3 = 5/3$, rồi $l_{43} = -10/3$ và $u_{44} = 5/3 - 20/3 = -5$. Với $v = (1, \sqrt{2}, 1, 0)$, $A v = (3 - 2\sqrt{2}, 3\sqrt{2} - 4, 3 - 2\sqrt{2}, 0) = (3 - 2\sqrt{2}) v$.
:::

::: solution exr:pcd-three-eigenvalues
$K$ có các hàng $(1, 0, 1)$, $(0, 1, 0)$ và $(1, 0, 0)$, $S = B A^{-1} B^{\mathsf T} = 1$ và $P = I$. Tọa độ thứ hai tách riêng ra với trị riêng 1 và vectơ riêng $(0, 1, 0)$, vectơ này sinh ra không gian null của $B$. Tọa độ thứ nhất và thứ ba cho $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, với $\lambda^{2} - \lambda - 1 = 0$.
:::

::: solution exr:pcd-left-right
1. $\lVert r_k \rVert \le \lVert M \rVert \lVert M^{-1} r_k \rVert \le \lVert M \rVert \epsilon \lVert M^{-1} b \rVert \le \lVert M \rVert \lVert M^{-1} \rVert \epsilon \lVert b \rVert$.
2. Cả hai bước lặp đều là $x = t M^{-1} b = t (1, 1/2)$. Tiền điều kiện phải cực tiểu hóa $(1 - t)^{2} + (1 - t/2)^{2}$, nên $t = 6/5$. Tiền điều kiện trái cực tiểu hóa $(1 - t)^{2} + (1 - t/2)^{2} / 4$, nên $t = 18/17$.
:::

::: solution exr:pcd-neumann
$B = D^{1/2} (I - D^{-1} A) D^{-1/2}$ đồng dạng với $I - D^{-1} A$. Hàng $i$ của ma trận đó có tổng giá trị tuyệt đối $\sum_{j \ne i} \lvert a_{ij} \rvert / a_{ii} < 1$, nên $\rho(B) \le \lVert I - D^{-1} A \rVert_\infty < 1$. Với $k = 2$, $p_2 = I + B = 2I - D^{-1/2} A D^{-1/2}$, và làm bộ tiền điều kiện cho $A$ thì nó là $M^{-1} = 2 D^{-1} - D^{-1} A D^{-1}$.
:::

::: solution exr:pcd-spai-columns
Chứng minh là chứng minh của @prop:pcd-spai-columns. Với ma trận ba đường chéo, $J_j = \{ j - 1, j, j + 1 \}$ và $I_j = \{ j - 2, \dots, j + 2 \}$, nên mỗi bài toán có cỡ $5 \times 3$.
:::

::: solution exr:pcd-split-symmetric
$(C^{-1} A C^{-\mathsf T})^{\mathsf T} = C^{-1} A^{\mathsf T} C^{-\mathsf T}$ là cùng một ma trận, và $x^{\mathsf T} C^{-1} A C^{-\mathsf T} x = y^{\mathsf T} A y > 0$ với $y = C^{-\mathsf T} x \ne 0$. Với $M = \operatorname{diag}(1, 2)$ và $A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, $M^{-1} A$ có các hàng $(2, 1)$ và $(1/2, 1)$. Cuối cùng $\langle M^{-1} A x, y \rangle_M = x^{\mathsf T} A y = \langle x, M^{-1} A y \rangle_M$.
:::

::: solution exr:pcd-ilu1-diagonal
Một phần tử mức 1 tại $(i, j)$ đến từ $l_{ik} u_{kj}$ với cả hai phần tử có mức 0, nên $i$ và $j$ là các điểm lân cận của $k$ có chỉ số lớn hơn. Theo thứ tự tự nhiên, đó là $k + 1$ và $k + m$. Vậy phần lấp đầy nằm tại $(k + m, k + 1)$, ở độ lệch $m - 1$ trong $L$. Nó tồn tại khi $k$ không nằm ở cột cuối hay hàng cuối của lưới, điều này để lại $(m - 1)^{2}$ điểm. Với $m = 8$, đó là 49.
:::

::: solution exr:pcd-equivalence-proof
$M^{-1/2} A M^{-1/2}$ đối xứng, nên $A x = \lambda M x$ có các vectơ riêng $x_1, \dots, x_n$ với $x_i^{\mathsf T} M x_j = \delta_{ij}$ và các $\lambda_i$ thực, chính là các trị riêng của $M^{-1} A$. Với $x = \sum c_i x_i$, $x^{\mathsf T} A x = \sum \lambda_i c_i^{2}$ và $x^{\mathsf T} M x = \sum c_i^{2}$. Vậy thương nằm trong $[\lambda_{\min}, \lambda_{\max}]$ và đạt cả hai đầu mút.
:::

::: solution exr:pcd-van-der-sluis
Chứng minh nằm trong bài. Tính xác định dương cho $\lvert \hat{a}_{ij} \rvert < 1$ và $\lambda_{\min}(B) > 0$. Chặn trên số phần tử khác không trong một hàng cho $\lVert \hat{A} \rVert_\infty \le q$.
:::

::: solution exr:pcd-meijerink
Việc bỏ các phần tử ngoài đường chéo giữ nguyên tính trội ngặt. Cho $S$ chéo trội ngặt với $a = s_{11} > 0$ và các phần tử của phần bù Schur $t_{ij} = s_{ij} - s_{i1} s_{1j} / a$. Khi đó $t_{ii} - \sum_{j \ne i} \lvert t_{ij} \rvert \ge s_{ii} - \sum_{j \ne i, 1} \lvert s_{ij} \rvert - \lvert s_{i1} \rvert \sum_{j \ne 1} \lvert s_{1j} \rvert / a$. Tổng cuối nhỏ hơn $a$, nên chặn này ít nhất bằng $s_{ii} - \sum_{j \ne i} \lvert s_{ij} \rvert > 0$. Với $i \ne j$, $s_{i1} s_{1j} \ge 0$, nên $t_{ij} \le s_{ij} \le 0$ và phần bù Schur lại là một ma trận Z. Vậy mọi phần tử trụ đều dương, và các dấu của ma trận Z được chuyển sang $L$ và $U$.
:::

::: solution exr:pcd-saddle-three
Chứng minh nằm trong bài. Với $P = \operatorname{diag}(A, -S)$, phương trình thứ hai của @eq:pcd-saddle-eig trở thành $B u = -\lambda S v$. Với $\lambda \ne 1$, điều này cho $1/(\lambda - 1) = -\lambda$, tức là $\lambda^{2} - \lambda + 1 = 0$, với các nghiệm $(1 \pm \sqrt{3} i)/2$.
:::

::: solution exr:pcd-mic-order
Lấy $c = 0$. Trong MIC, $R = L U - A$ khi đó có các phần tử ngoài đường chéo không âm và tổng các hàng bằng không. Vậy $-R$ là một ma trận Laplace có trọng số của một đồ thị, $x^{\mathsf T} R x \le 0$, và các trị riêng của $M^{-1} A$ ít nhất bằng 1. Điều kiện tổng hàng làm cho $R$ nhỏ trên các vectơ trơn, nơi $A$ cũng nhỏ. Gustafsson chặn $-x^{\mathsf T} R x \le C h^{-1} x^{\mathsf T} M x$ nhờ nhiễu, nhiễu này giữ cho các phần tử trụ không tiến quá gần các phần tử ngoài đường chéo. Vậy $\lambda_{\max}(M^{-1} A) \le 1 + C h^{-1}$.
:::

::: solution exr:pcd-survey
Benzi mô tả các nghịch đảo xấp xỉ dạng phân tích, $A^{-1} \approx Z D^{-1} W^{\mathsf T}$, được áp dụng bằng các phép nhân và phù hợp với máy song song. Ông cũng mô tả các phương pháp ILU đa mức, sắp xếp lại theo các tập độc lập và đệ quy trên một phần bù Schur. Chúng được dành cho các bài toán lớn không có cấu trúc, nơi ILU một mức thất bại.
:::

::: solution exr:pcd-compute
Chương trình cho các số đếm sau với $m = 15, 31, 63, 127$: không có bộ tiền điều kiện và Jacobi 27, 58, 118, 237; SSOR 16, 23, 34, 49; IC(0) 16, 29, 51, 99; MIC 16, 24, 36, 54. Các số đếm khi không có bộ tiền điều kiện, với Jacobi và với IC(0) xấp xỉ gấp đôi khi $h$ giảm một nửa, như $h^{-1}$. SSOR và MIC tăng khoảng 1.5 lần, gần $\sqrt{2}$, như $h^{-1/2}$. Đây là $\sqrt{\kappa}$ với các độ dốc của @fig:pcd-kappa-h.
:::

::: solution exr:pcd-lean
```lean
import Mathlib

example : ((1 + Real.sqrt 5) / 2) ^ 2 - (1 + Real.sqrt 5) / 2 - 1 = 0 := by
  have h : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  linear_combination (1 / 4 : ℝ) * h
```
:::
