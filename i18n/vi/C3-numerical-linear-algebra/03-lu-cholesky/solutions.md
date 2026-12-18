---
title: Lời giải
source: content/C3-numerical-linear-algebra/03-lu-cholesky/solutions.md
source_hash: "1513a815"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:luc-opening
1. $L = \begin{pmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ -1 & -1 & 1 \end{pmatrix}$ và $U = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 4 \end{pmatrix}$. Hàng 2 của $LU$ là $-(1, 0, 1) + (0, 1, 2) = (-1, 1, 1)$, và hàng 3 là $-(1, 0, 1) - (0, 1, 2) + (0, 0, 4) = (-1, -1, 1)$.
2. Mọi số nguyên có độ lớn không quá $2^{53}$ đều biểu diễn được chính xác trong độ chính xác kép, nên $2^{52} + 1$ biểu diễn được. Giữa $2^{53}$ và $2^{54}$, khoảng cách là 2, nên $2^{53} + 2$ biểu diễn được còn $2^{53} + 1$ thì không.
3. Các hàng của $W_4^{-1}$ là $(\frac12, -\frac14, -\frac18, -\frac18)$, $(0, \frac12, -\frac14, -\frac14)$, $(0, 0, \frac12, -\frac12)$ và $(\frac12, \frac14, \frac18, \frac18)$. Mỗi hàng có tổng các độ lớn bằng 1, và tích với $W_4$ là $I$.
:::

::: answer chk:luc-lu
1. Các hệ số nhân là $4/2 = 2$ và $8/2 = 4$. Khối đang xử lý là $\begin{pmatrix} 3 & 3 \\ 7 & 9 \end{pmatrix} - \begin{pmatrix} 2 \\ 4 \end{pmatrix} (1, 1) = \begin{pmatrix} 1 & 1 \\ 3 & 5 \end{pmatrix}$.
2. Nó làm $2n^{2}$ flop, một phép nhân và một phép trừ cho mỗi phần tử. Nó đọc $A$, $x$ và $y$ và ghi $A$, tức là $2n^{2} + 2n$ số. Nó ở cấp 2, với tỉ số nhỏ hơn 1.
3. Nó ở cấp 3. Nó đọc $T$, khoảng $n^{2}/2$ số, đọc $B$ và ghi $X$, nên nó di chuyển khoảng $\frac{5}{2} n^{2}$ số, và tỉ số khoảng $2n/5$.
:::

::: answer chk:luc-pivoting
1. Chọn trụ một phần đổi chỗ các hàng và được $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, với hệ số nhân $\frac12$ và $u_{22} = \frac32$. Phần tử lớn nhất của mọi giai đoạn là 2, như trong $A$, nên $\rho_2 = 1$. Chọn trụ toàn phần lấy phần tử đầu tiên có độ lớn 2 làm trụ, là phần tử $(1, 2)$, và đổi chỗ các cột. Nó được cùng ma trận đó và $\rho_2 = 1$.
2. Lần quét cột 1 cho phần tử 2 tại $(2, 1)$. Lần quét hàng 2 không tìm thấy phần tử nào lớn hơn, nên phép tìm kiếm dừng sau 2 lần quét với trụ 2. Nó không phải là phần tử lớn nhất của ma trận, là 3.
3. $f(3) = \sqrt{3} \, (2 \cdot 3^{1/2})^{1/2} \approx 3.22$.
:::

::: answer chk:luc-schur
1. $S = 5 - 2 \cdot \frac14 \cdot 2 = 4$, và $\det A = 4 \cdot 4 = 16$.
2. Nếu $A$ đối xứng thì $A_{11}$ và $A_{22}$ đối xứng và $A_{21} = A_{12}^{\mathsf T}$. Vậy $S^{\mathsf T} = A_{22}^{\mathsf T} - A_{12}^{\mathsf T} A_{11}^{-\mathsf T} A_{21}^{\mathsf T} = A_{22} - A_{21} A_{11}^{-1} A_{12} = S$.
3. Cả 5. Mỗi trụ là phần tử $(1, 1)$ của một phần bù Schur, và các phần bù này xác định dương theo @thm:luc-schur-spd.
:::

::: answer chk:luc-symmetric
1. Trong cột 1, $\lambda = 1$ với $r = 2$, và $\lvert a_{11} \rvert = 0$, nên trường hợp 1 và 2 không thỏa. Trong cột 2, $\sigma = 1$, và $\lvert a_{22} \rvert = 0 < \alpha$, nên trường hợp 3 không thỏa. Trường hợp 4 lấy chính $J$ làm một trụ cấp 2: $L = I$ và $D = J$.
2. $\alpha = (1 + 4.1231)/8 \approx 0.6404$ và $1 + 1/\alpha \approx 2.56$.
3. Nếu $A^{\mathsf T} = A$ thì $(P A P^{\mathsf T})^{\mathsf T} = P A^{\mathsf T} P^{\mathsf T} = P A P^{\mathsf T}$.
:::

::: answer chk:luc-estimate
1. Từ $x = (\frac12, \frac12)$: $y = (1, \frac12)$, $\gamma = \frac32$, $\xi = (1, 1)$ và $z = (2, 1)$. Vì $\lVert z \rVert_\infty = 2 > z^{\mathsf T} x = \frac32$, phương pháp chuyển tới $e_1$. Ở đó $y = (2, 0)$, $\gamma = 2$, $\xi = (1, 1)$ theo quy tắc cho một phần tử bằng 0, và $z = (2, 1)$. Bây giờ $z^{\mathsf T} e_1 = 2 = \lVert z \rVert_\infty$, và phương pháp dừng với $\gamma = 2 = \lVert B \rVert_1$.
2. Quả cầu đơn vị của chuẩn 1 là một đa diện có $2n$ đỉnh, nên giá trị lớn nhất của hàm lồi $\lVert B x \rVert_1$ đạt tại một đỉnh, và giá trị tại một đỉnh là một tổng cột. Quả cầu của chuẩn 2 không có đỉnh, và $\lVert B \rVert_2$ là một giá trị kỳ dị, đòi hỏi một phép lặp riêng.
3. Theo @thm:dls-wilkinson, sai số tương đối có thể lớn tới khoảng $\kappa_1(A) u \approx 10^{12} \cdot 1.1 \cdot 10^{-16} \approx 10^{-4}$, nên chỉ có thể tin được khoảng 4 chữ số. Ước lượng là một cận dưới, nên $\kappa_1(A)$ thực có thể lớn hơn và sự mất mát tệ hơn.
:::

::: answer chk:luc-refinement
1. $(10^{-15} + \frac34 \cdot 10^{-16})/(1 - \frac12) = 2.15 \cdot 10^{-15}$.
2. Định lý cần $c_n u_f \kappa(A) < \frac12$, nên $\kappa(A)$ phải nhỏ hơn nhiều so với $1/(2u_f) = 1024$, nhiều nhất vài trăm.
3. Giới hạn $(\varphi + (1 - \eta)\psi)/(1 - 2\eta)$ đến từ các sai số $\varphi$ của phần dư và $\psi$ của phép cập nhật, được tạo ra trong độ chính xác làm việc. Độ chính xác $u_f$ chỉ tham gia qua $\eta$, đại lượng quyết định tốc độ hội tụ và làm thay đổi giới hạn nhiều nhất một thừa số $1/(1 - 2\eta)$.
:::

## Bài tập

::: solution exr:luc-two-by-two
1. $l_{21} = 6/4 = \frac32$ và $u_{22} = 3 - \frac32 \cdot 3 = -\frac32$, nên $L = \begin{pmatrix} 1 & 0 \\ \frac32 & 1 \end{pmatrix}$ và $U = \begin{pmatrix} 4 & 3 \\ 0 & -\frac32 \end{pmatrix}$.
2. Phần tử lớn hơn của cột 1 là 6, nên $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $P A = \begin{pmatrix} 6 & 3 \\ 4 & 3 \end{pmatrix}$. Khi đó $l_{21} = \frac23$ và $u_{22} = 3 - \frac23 \cdot 3 = 1$, nên $L = \begin{pmatrix} 1 & 0 \\ \frac23 & 1 \end{pmatrix}$ và $U = \begin{pmatrix} 6 & 3 \\ 0 & 1 \end{pmatrix}$.
3. $P b = (9, 7)$. Phép thế xuôi cho $y = (9, 7 - 6) = (9, 1)$, và phép thế ngược cho $x_2 = 1$ và $x_1 = (9 - 3)/6 = 1$. Kiểm tra: $4 + 3 = 7$ và $6 + 3 = 9$.
:::

::: solution exr:luc-blocked-cost
1. Dải cột có $m$ hàng và $b$ cột, tại cột $t$ của nó, có khoảng $m - t$ hệ số nhân và một phép cập nhật khoảng $(m - t)(b - t)$ phần tử. Tới bậc chính theo $m$, đó là $\sum_t 2 m (b - t) \approx m b^{2}$ flop. Các cấp là $m = n, n - b, \dots, b$, nên các dải cột tốn $b^{2} \cdot b (1 + 2 + \dots + k) \approx \frac12 b^{3} k^{2} = \frac12 n^{2} b$. Phép giải với ma trận tam giác dưới đơn vị $L_{11}$ tốn khoảng $b^{2}$ flop cho mỗi vế phải, và tổng cộng $b^{2} (m - b)$, cũng cộng lại thành khoảng $\frac12 n^{2} b$.
2. Phép cập nhật tốn $2 b (m - b)^{2}$ flop, với $m - b = i b$ với $i = 0, \dots, k - 1$. Vậy tổng là $2 b^{3} \sum_{i < k} i^{2} = 2 b^{3} \frac{(k - 1) k (2k - 1)}{6} = \frac23 b^{3} k^{3} - b^{3} k^{2} + \frac13 b^{3} k = \frac23 n^{3} - n^{2} b + \frac13 n b^{2}$.
3. Các dải cột làm $\frac12 n^{2} b$ trong số $\frac23 n^{3}$ flop, tức tỉ lệ $3b/(4n)$. Với $n = 1000$ và $b = 64$, nó là $0.048$. Phép kiểm thử `TestBlockedFlops` đếm được 0.049.
:::

::: solution exr:luc-schur-three
1. $\begin{pmatrix} 5 & 1 \\ 1 & 6 \end{pmatrix} - \frac14 \begin{pmatrix} 2 \\ 2 \end{pmatrix} (2, 2) = \begin{pmatrix} 4 & 0 \\ 0 & 5 \end{pmatrix}$.
2. $A_{11}^{-1} = \frac{1}{16} \begin{pmatrix} 5 & -2 \\ -2 & 4 \end{pmatrix}$, nên $(2, 1) A_{11}^{-1} = (\frac12, 0)$ và $S = 6 - (\frac12, 0) \cdot (2, 1) = 5$.
3. Phần bù Schur của 4 trong $\begin{pmatrix} 4 & 0 \\ 0 & 5 \end{pmatrix}$ là 5, như phần 3 của @prop:luc-schur-det khẳng định. Vậy $\det A = 4 \cdot 20 = 80$ từ phần 1, và $\det A = \det A_{11} \cdot 5 = 16 \cdot 5 = 80$ từ phần 2.
:::

::: solution exr:luc-blas-levels
1. Khoảng $2n$ flop trên $2n + 1$ số, cấp 1, với tỉ số gần 1.
2. Mỗi phần tử trong $n^{2}$ phần tử của $A_{22}$ nhận $b$ tích và $b$ phép trừ, nên có $2 n^{2} b$ flop. Nó đọc $A_{22}$, $L_{21}$ và $U_{12}$ và ghi $A_{22}$, tức là $2 n^{2} + 2 n b$ số. Nó ở cấp 3.
3. $2 n^{2} b/(2 n^{2} + 2 n b) = n b/(n + b)$. Với $n = 1000$ và $b = 64$, nó là $64000/1064 \approx 60.2$, gần $b$.
:::

::: solution exr:luc-small-pivot
1. $d_1 = \varepsilon$, $l_{21} = 1/\varepsilon$ và $d_2 = 0 - l_{21}^{2} d_1 = -1/\varepsilon$. Phần tử rút gọn $-1/\varepsilon$ bằng $1/\varepsilon$ lần phần tử lớn nhất của $A_\varepsilon$, nên sự tăng trưởng tiến tới vô cùng.
2. $\lambda = 1$ với $r = 2$, và $\lvert a_{11} \rvert = \varepsilon < \alpha$. Khi đó $\sigma = 1$, nên trường hợp 2 đòi hỏi $\varepsilon \ge \alpha$ và không thỏa, và trường hợp 3 đòi hỏi $0 \ge \alpha$ và không thỏa. Trường hợp 4 lấy $A_\varepsilon$ làm một trụ cấp 2, với $L = I$, $D = A_\varepsilon$ và không có tăng trưởng.
3. $\lambda = 2$ với $r = 3$, và $a_{11} = 0$, nên trường hợp 1 và 2 không thỏa. Trong cột 3, $\sigma = 3$, và $a_{33} = 0$, nên trường hợp 3 không thỏa. Trường hợp 4 đổi chỗ các hàng và các cột 2 và 3 và lấy $E = \begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$, với $E^{-1} = \begin{pmatrix} 0 & \frac12 \\ \frac12 & 0 \end{pmatrix}$. Phần bù Schur là $0 - (1, 3) E^{-1} (1, 3)^{\mathsf T} = -(\frac32 + \frac32) = -3$. Vậy $\det A = \det E \cdot (-3) = (-4)(-3) = 12$, và khai triển theo hàng đầu tiên cho $0 - 1 \cdot (0 - 6) + 2 \cdot (3 - 0) = 12$.
:::

::: solution exr:luc-schur-spd-converse
1. Cho $M = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix}$. Vì $A_{12} = A_{21}^{\mathsf T}$, tích $M \operatorname{diag}(A_{11}, S) M^{\mathsf T}$ có các khối $A_{11}$, $A_{12}$, $A_{21}$ và $A_{21} A_{11}^{-1} A_{12} + S = A_{22}$.
2. $M$ khả nghịch, nên $w = M^{\mathsf T} x$ chạy qua mọi vectơ khi $x$ chạy qua mọi vectơ, và $w \ne 0$ đúng khi $x \ne 0$. Vì $x^{\mathsf T} A x = w_1^{\mathsf T} A_{11} w_1 + w_2^{\mathsf T} S w_2$, ma trận $A$ xác định dương khi và chỉ khi $\operatorname{diag}(A_{11}, S)$ xác định dương. Vì $A_{11}$ xác định dương, điều này đúng khi và chỉ khi $S$ xác định dương: lấy $w_1 = 0$ cho một chiều.
3. Cùng lập luận với $\ge 0$ thay cho $> 0$.
:::

::: solution exr:luc-wilkinson-four
1. Theo @thm:luc-wilkinson-matrix, cột cuối của $U$ là $(1, 2, 4, 8)$ và mọi phần tử khác có độ lớn không quá 1. Vậy $\rho_4 = 8/1 = 8$.
2. Mọi phần tử của cột 1 có độ lớn 1, nên phép tìm kiếm lấy $a_{11}$. Lần quét hàng 1 tìm thấy $a_{14} = 1$, không lớn hơn, nên trụ đầu tiên là $a_{11}$. Sau bước 1, khối đang xử lý là $\begin{pmatrix} 1 & 0 & 2 \\ -1 & 1 & 2 \\ -1 & -1 & 2 \end{pmatrix}$ trong các cột 2 tới 4. Lần quét cột 2 lấy phần tử 1 của nó ở hàng 2. Lần quét hàng 2 tìm thấy 2 ở cột 4, và lần quét cột 4 không tìm thấy phần tử nào lớn hơn. Vậy trụ thứ hai là 2, tại vị trí $(2, 4)$ của $W_4$. Các bước còn lại có các trụ $-2$ và $-2$, và không phần tử nào của bất kỳ giai đoạn nào có độ lớn vượt quá 2. Vậy $\rho_4 = 2$.
3. Ở bước 1, mọi phần tử có độ lớn 1, và phần tử đầu tiên là $a_{11}$. Ở bước 2, các phần tử lớn nhất có độ lớn 2, đều nằm trong cột 4, và phần tử đầu tiên ở hàng 2. Từ đó, chọn trụ toàn phần đưa ra cùng các lựa chọn như chọn trụ kiểu quân xe, và $\rho_4 = 2$. Vậy chọn trụ một phần cho 8, chọn trụ kiểu quân xe và chọn trụ toàn phần cho 2.
:::

::: solution exr:luc-alpha
1. Các nghiệm của $4\alpha^{2} - \alpha - 1 = 0$ là $(1 \pm \sqrt{17})/8$, và nghiệm dương là $(1 + \sqrt{17})/8 \approx 0.6404$.
2. Nhân $(1 + 1/\alpha)^{2} = 1 + 2/(1 - \alpha)$ với $\alpha^{2}(1 - \alpha) > 0$. Nó trở thành $(1 + \alpha)^{2} (1 - \alpha) = \alpha^{2}(1 - \alpha) + 2\alpha^{2}$, tức là $1 + \alpha - \alpha^{2} - \alpha^{3} = 3\alpha^{2} - \alpha^{3}$, chính là $4\alpha^{2} - \alpha - 1 = 0$.
3. Chứng minh chặn sự tăng trưởng trên mỗi cột được khử. Một bước cấp 1 làm phần tử lớn nhất tăng nhiều nhất $1 + 1/\alpha$ lần, đại lượng giảm theo $\alpha$. Một bước cấp 2 làm nó tăng nhiều nhất $1 + 2/(1 - \alpha)$ lần qua hai cột, đại lượng tăng theo $\alpha$. Cận trên mỗi cột là số lớn hơn trong $1 + 1/\alpha$ và $(1 + 2/(1 - \alpha))^{1/2}$, và nó nhỏ nhất khi hai số này bằng nhau, đó là phương trình của phần 2.
:::

::: solution exr:luc-schur-inverse
1. Theo @prop:luc-schur-det, $\det A = \det A_{11} \det S$, nên $\det S \ne 0$.
2. Phép khử khối cho $A = \begin{pmatrix} I & 0 \\ A_{21} A_{11}^{-1} & I \end{pmatrix} \begin{pmatrix} A_{11} & A_{12} \\ 0 & S \end{pmatrix}$. Nghịch đảo của nhân tử thứ hai là $\begin{pmatrix} A_{11}^{-1} & -A_{11}^{-1} A_{12} S^{-1} \\ 0 & S^{-1} \end{pmatrix}$, và nghịch đảo của nhân tử thứ nhất là $\begin{pmatrix} I & 0 \\ -A_{21} A_{11}^{-1} & I \end{pmatrix}$. Nhân chúng theo thứ tự ngược lại. Khối $(2, 2)$ của tích là $S^{-1}$.
3. Tích là
$$ A^{-1} = \begin{pmatrix} A_{11}^{-1} + A_{11}^{-1} A_{12} S^{-1} A_{21} A_{11}^{-1} & -A_{11}^{-1} A_{12} S^{-1} \\ -S^{-1} A_{21} A_{11}^{-1} & S^{-1} \end{pmatrix} . $$
:::

::: solution exr:luc-lean-lu
`Matrix.mul_fin_two` viết tích của hai ma trận cấp 2 theo từng phần tử, và `norm_num` kiểm tra tám đẳng thức hữu tỉ.

```lean
import Mathlib

theorem lu_four_three :
    !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 3 / 2, 1] * !![(4 : ℚ), 3; 0, -3 / 2] := by
  rw [Matrix.mul_fin_two]
  norm_num

theorem lu_four_three_pivot :
    !![(0 : ℚ), 1; 1, 0] * !![(4 : ℚ), 3; 6, 3] = !![(1 : ℚ), 0; 2 / 3, 1] * !![(6 : ℚ), 3; 0, 1] := by
  rw [Matrix.mul_fin_two, Matrix.mul_fin_two]
  norm_num
```
:::

::: solution exr:luc-refinement-steps
1. Định lý cho $\lVert e_{k + 1} \rVert \le c \lVert e_k \rVert + \beta$. Bằng quy nạp, $\lVert e_k \rVert \le c^{k} \lVert e_0 \rVert + \beta (1 + c + \dots + c^{k - 1}) = c^{k} \lVert e_0 \rVert + \beta (1 - c^{k})/(1 - c)$.
2. $c = 0.05/0.95 = 1/19 \approx 0.0526$, và giới hạn là $(10^{-15} + 0.95 \cdot 10^{-16})/0.9 \approx 1.22 \cdot 10^{-15}$. Cận nhỏ hơn $10^{-14}$ khi $c^{k} \cdot 10^{-3}$ nhỏ hơn khoảng $8.8 \cdot 10^{-15}$. Với $k = 8$, $c^{8} \cdot 10^{-3} \approx 5.9 \cdot 10^{-14}$ là quá lớn, và với $k = 9$, cận là $4.3 \cdot 10^{-15}$. Vậy $k = 9$.
3. Cận $\lVert A^{-1} E_k \rVert \le \lVert A^{-1} \rVert \lVert E_k \rVert$ chỉ đạt được nếu $E_k$ ánh xạ $e_k$ vào hướng mà $A^{-1}$ kéo giãn nhiều nhất, và nếu mọi sai số làm tròn trong $E_k$ cộng dồn với cùng một dấu. Cả hai điều đó đều không xảy ra trong thực tế: $\lVert E_k \rVert$ thường nhỏ hơn nhiều so với $\gamma_{3n}^{f} \lVert \lvert \hat{L} \rvert \lvert \hat{U} \rvert \rVert$, như @sec:bks-precision giải thích cho các tổng, và $E_k e_k$ chỉ có một phần độ lớn của nó nằm theo hướng xấu.
:::

::: solution exr:luc-hager-sign
1. Tại $x = e_j$, $y = B e_j = d_j D C e_j$, và $C e_j$ có các phần tử dương, nên $\xi = d_j d$. Khi đó $z = B^{\mathsf T} \xi = d_j D C^{\mathsf T} D d = d_j D C^{\mathsf T} \mathbf{1}$, vì $D d = \mathbf{1}$. Vậy $\lvert z_l \rvert = \sum_i c_{il} = \lVert B e_l \rVert_1$, và $z^{\mathsf T} e_j = z_j = \lVert B e_j \rVert_1$. Phép kiểm tra $\lVert z \rVert_\infty \le z_j$ đúng khi và chỉ khi cột $j$ có chuẩn 1 lớn nhất. Nếu nó không đúng, phương pháp chuyển tới một cột $l$ có chuẩn 1 lớn nhất, và cùng phép tính tại $e_l$ cho thấy nó dừng ở đó với $\gamma = \lVert B \rVert_1$.
2. Nếu các dấu của $y = B x$ là $s d$ với $s = \pm 1$ thì $\xi = s d$ và $z = s D C^{\mathsf T} \mathbf{1}$, nên một lần nữa $\lvert z_l \rvert = \lVert B e_l \rVert_1$. Phương pháp chỉ dừng tại $x$ nếu $z^{\mathsf T} x = \frac{1}{n} \sum_l s d_l \lVert B e_l \rVert_1$ bằng chuẩn cột lớn nhất. Điều đó cần $s d_l = 1$ với mọi $l$ và mọi chuẩn cột bằng nhau, và khi đó $\gamma = \lVert B x \rVert_1 = z^{\mathsf T} x = \lVert B \rVert_1$. Nếu không, nó chuyển tới một cột có chuẩn lớn nhất và dừng ở đó theo phần 1, ở bước thứ hai. Khi $D = I$, $y = C x$ có các phần tử dương, nên các dấu của nó là $d = \mathbf{1}$.
3. $y = B (\frac12, \frac12) = (1, 1)$, $\gamma = 2$, $\xi = (1, 1)$ và $z = (2, 2)$. Vì $\lVert z \rVert_\infty = 2 = z^{\mathsf T} x$, phương pháp dừng với $\gamma = 2$, trong khi các tổng cột của $\lvert B \rvert$ bằng 4. Ở đây $d = (1, -1)$, và các dấu $(1, 1)$ của $y$ không phải là $\pm d$. Gần $x$ trên mặt $x_1 + x_2 = 1$, $f(x') = 2(x_1' + x_2')$ là hằng số, nên $x$ là một cực đại địa phương nhưng không phải toàn cục. Vectơ của Higham cho $B v = (5, -7)$ và $\lVert B v \rVert_1 / \lVert v \rVert_1 = 12/3 = 4 = \lVert B \rVert_1$.
:::

::: solution exr:luc-blocked-order
1. Dùng quy nạp theo các dải cột. Trong dạng không chia khối, cột $j$ nhận ở các bước $t = 1, \dots, k - 1$ các phép trừ $- l_{it} u_{tj}$, mỗi bước một lần. Trong dạng khối, dải cột gồm các cột $k$ tới $e - 1$ là một phần của $A_{22}$ trong mọi bước khối trước đó. Mỗi phép cập nhật $A_{22} - L_{21} U_{12}$ áp dụng cho nó các phép trừ của khối mình với $t$ theo thứ tự tăng dần. Vậy trước khi dải cột được phân tích, các cột của nó đã nhận cùng các phép trừ theo cùng thứ tự và chứa cùng các số. Bên trong dải cột, các vòng lặp không chia khối chạy, nên các phép tìm trụ thấy cùng các số và chọn cùng các hàng. Các phép đổi hàng tác động lên toàn bộ hàng trong cả hai dạng.
2. Một phần tử $(i, j)$ trong một cột $j \ge e$ bên phải dải cột nhận các phép trừ với $t = k, \dots, e - 1$. Nếu $i < e$, nó nhận chúng trong phép giải cho $U_{12}$, theo thứ tự $t = k, \dots, i - 1$, với các giá trị cuối cùng $u_{tj}$ của các hàng phía trên nó. Nếu $i \ge e$, nó nhận chúng trong phép cập nhật, theo thứ tự $t = k, \dots, e - 1$, với các $u_{tj}$ cuối cùng của $U_{12}$. Trong dạng không chia khối, nó nhận chúng ở các bước $t = k, \dots, \min(i, e) - 1$, với cùng các $u_{tj}$ và cùng các hệ số nhân $l_{it}$.
3. Mỗi phép toán của số học IEEE làm tròn kết quả chính xác của nó theo một cách cố định, nên cùng một phép toán trên cùng các số cho cùng kết quả, và bằng quy nạp mọi số đều trùng nhau. Một phép nhân cộng hợp nhất làm tròn $a - l u$ một lần thay vì hai lần. Nếu một dạng hợp nhất còn dạng kia thì không, các nhân tử có thể khác nhau ở các bit cuối, và khi đó một trường hợp gần bằng nhau trong một phép tìm trụ thậm chí có thể chọn một hàng khác. Go cho phép trình biên dịch hợp nhất $x y + z$ trên một số bộ xử lý, và một phép chuyển kiểu tường minh `float64(x*y)` ngăn điều đó.
:::

::: solution exr:luc-rook-search
1. $B = \begin{pmatrix} 1 & 2 & 0 & 0 \\ 0 & 3 & 4 & 0 \\ 0 & 0 & 5 & 6 \\ 0 & 0 & 0 & 7 \end{pmatrix}$. Các lần quét cột 1, hàng 1, cột 2, hàng 2, cột 3, hàng 3 và cột 4 lần lượt chuyển tới các phần tử 1, 2, 3, 4, 5, 6 và 7. Lần quét hàng 4 không tìm thấy phần tử nào lớn hơn. Đó là 8 lần quét, và trụ là 7.
2. Mỗi lần quét sau lần đầu hoặc chuyển tới một phần tử lớn hơn ngặt, hoặc kết thúc phép tìm kiếm, nên độ lớn của các phần tử hiện thời tăng ngặt. Giả sử cột $c$ được quét hai lần. Lần quét đầu đã chuyển tới phần tử lớn nhất của cột $c$, có độ lớn $s$, và mọi phần tử hiện thời sau đó đều lớn hơn $s$. Nhưng lần quét thứ hai bắt đầu từ một phần tử hiện thời trong cột $c$, có độ lớn không quá $s$. Đây là một mâu thuẫn. Điều tương tự đúng với các hàng. Vậy có nhiều nhất $m$ lần quét cột và $m$ lần quét hàng.
3. Một lần quét một khối đang xử lý cấp $m$ tốn $m - 1$ phép so sánh, nên một bước tốn nhiều nhất $2m(m - 1)$ và toàn bộ phép phân tích tốn nhiều nhất $\sum_{m \le n} 2m(m - 1) \approx \frac23 n^{3}$. Ma trận hai đường chéo trên cấp $n$ với $b_{ii} = 2i - 1$ và $b_{i, i + 1} = 2i$ cần $2n$ lần quét ở bước đầu tiên, theo lập luận của phần 1.
:::

::: solution exr:luc-complete-conjecture
1. Các phép đổi hàng và đổi cột của một ma trận Hadamard cho một ma trận Hadamard $G$, nên chỉ cần xét phép khử không đổi chỗ trên $G$, giả sử nó chạy tới cùng. Trụ cuối cùng là $u_{nn} = \det G/\det G_{n - 1}$, trong đó $G_{n - 1}$ là khối đầu cấp $n - 1$. Theo quy tắc Cramer, $(G^{-1})_{nn} = \det G_{n - 1}/\det G$. Vì $G^{-1} = G^{\mathsf T}/n$, $(G^{-1})_{nn} = g_{nn}/n = \pm 1/n$, nên $u_{nn} = \pm n$ và $\rho_n \ge n$, vì mọi phần tử của $G$ có độ lớn 1. Với $n = 2$, $\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ cho $u_{22} = -1 - 1 = -2$. Với ma trận Hadamard cấp 4 có các hàng $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ và $(1, -1, -1, 1)$, chọn trụ toàn phần cho các trụ $1, -2, -2, 4$.
2. Gould đã viết phép tìm kiếm thành một bài toán tối ưu có ràng buộc [@gould1991]. Các ẩn là các phần tử của ma trận, và hàm mục tiêu là trụ cuối cùng. Các ràng buộc nói rằng các phần tử có độ lớn không quá 1 và chọn trụ toàn phần lấy phần tử chéo ở mỗi bước. Ông đã giải nó bằng phương pháp số và tìm ra một ma trận cấp 13 với $\rho_{13} = 13.0205$. Ông cũng tìm ra các ma trận với $\rho_n > n$ cho $n = 14$, 15 và 16. Tại điểm tối ưu, nhiều ràng buộc thỏa với dấu bằng: trụ bằng với các phần tử khác. Khi đó một sai số làm tròn có thể thay đổi thứ tự của các trụ, nên kết quả của số học dấu phẩy động không phải là một chứng minh. Phép kiểm tra trong số học chính xác cần một thay đổi nhỏ của dữ liệu đã làm tròn, và sau đó đã xác nhận một sự tăng trưởng lớn hơn 13 [@edelman1992]. Higham kể câu chuyện này ở Mục 9.4 của [@higham2002].
3. $f(13) \approx 30.9$, hơn gấp đôi 13.02. Giá trị thật với $n = 13$ nằm giữa hai số này.
:::

::: solution exr:luc-benoit
1. Nếu $A x = b$ thì $x = x_0 + w$ với $x_0 = A^{\mathsf T} y$ và $w$ trong không gian null của $A$, không gian này trực giao với miền giá trị của $A^{\mathsf T}$. Vậy $\lVert x \rVert_2^{2} = \lVert x_0 \rVert_2^{2} + \lVert w \rVert_2^{2}$ nhỏ nhất khi $w = 0$. Điều kiện $A x_0 = b$ được viết thành $A A^{\mathsf T} y = b$.
2. $A A^{\mathsf T}$ đối xứng, và $y^{\mathsf T} A A^{\mathsf T} y = \lVert A^{\mathsf T} y \rVert_2^{2} > 0$ với $y \ne 0$, vì $A^{\mathsf T}$ có hạng $m$ nên không gian null của nó tầm thường. Các bước là: lập $G = A A^{\mathsf T}$; phân tích $G = L L^{\mathsf T}$ bằng @alg:cholesky; giải $L z = b$ và $L^{\mathsf T} y = z$; và đặt $x = A^{\mathsf T} y$.
3. Việc lập $G$ cần $\frac12 m(m + 1)$ tích trong độ dài $n$, khoảng $\frac12 m^{2} n$ phép nhân. Phương pháp Cholesky cần khoảng $\frac16 m^{3}$, và phép khử bỏ qua tính đối xứng cần khoảng $\frac13 m^{3}$. Các phép giải và $x = A^{\mathsf T} y$ cần $O(m^{2} + m n)$. Với $m \ll n$, việc lập $G$ chiếm ưu thế. Với $m = n$, nó cần $\frac12 n^{3}$, nhiều hơn phép phân tích, và tính đối xứng làm giảm một nửa chi phí của phép phân tích.
:::

::: solution exr:luc-growth-compute
Phép kiểm thử `TestRandomGrowth` cho các hệ số tăng trưởng trung bình $5.5$, $3.25$ và $2.29$ với chọn trụ một phần, kiểu quân xe và toàn phần tại $n = 100$, như ở @sec:luc-pivoting, và chương trình của hình vẽ cho $6.27$, $3.41$ và $2.31$. Các hệ số góc của $\log \rho_n$ theo $\log n$ từ $n = 10$ tới 500 khoảng 0.55, 0.46 và 0.39. Chúng nhỏ hơn một chút so với các tốc độ $\frac23$ và $\frac12$ mà Trefethen và Schreiber đã quan sát. Chọn trụ kiểu quân xe cần khoảng 2.5 tới 3.1 lần quét trên mỗi bước với $n$ từ 10 tới 200. Vậy phép tìm kiếm của nó tốn khoảng ba lần so với chọn trụ một phần, tổng cộng $O(n^{2})$ phép so sánh, so với $\frac13 n^{3}$ của chọn trụ toàn phần.
:::
