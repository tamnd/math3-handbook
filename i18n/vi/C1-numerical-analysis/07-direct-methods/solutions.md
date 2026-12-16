---
title: "Lời giải"
source: content/C1-numerical-analysis/07-direct-methods/solutions.md
source_hash: "7cb867c1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dls-lu
1. $y_1 = 3$ và $y_2 = 4 - 2 \cdot 3 = -2$.
2. $\frac{2}{3} \cdot 100^{3} \approx 6.7 \cdot 10^{5}$ flop.
3. Phép phân tích tốn $\frac{2}{3} \cdot 300^{3} = 1.8 \cdot 10^{7}$ flop, và 50 lần giải tốn $50 \cdot 2 \cdot 300^{2} = 9 \cdot 10^{6}$. Phép phân tích lớn gấp đôi.
:::

::: answer chk:dls-pivoting
1. Đổi chỗ hai hàng: $P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $L = \begin{pmatrix} 1 & 0 \\ \frac{1}{2} & 1 \end{pmatrix}$ và $U = \begin{pmatrix} 4 & 1 \\ 0 & \frac{1}{2} \end{pmatrix}$.
2. Cột cuối của $U$ là $(1, 2, 4)^{\mathsf T}$, nên $\rho_3 = 4$.
3. Phần tử trụ là phần tử lớn nhất trong cột của nó, nên mỗi nhân tử là một phần tử chia cho một phần tử lớn hơn. Nhưng một bước cộng một bội của hàng trụ vào các hàng khác, và các phần tử vẫn có thể tăng gấp đôi sau mỗi bước.
:::

::: answer chk:dls-backward
1. Chứng minh chặn sai số của mỗi phần tử bởi độ lớn của các số hạng được cộng vào, tức là các tích $\hat{l}_{ik} \hat{u}_{kj}$. Các tích này có thể lớn hơn nhiều so với $a_{ij}$ khi các phần tử tăng lên, và khi đó một cận theo $\lvert A \rvert$ sẽ sai.
2. Sai số tương đối vào khoảng $\kappa u \approx 10^{6} \cdot 1.1 \cdot 10^{-16} \approx 10^{-10}$, nên có khoảng 10 chữ số đúng. Một hệ số tăng trưởng bằng 4 làm thay đổi điều này ít hơn một chữ số.
3. Không sai số nào thay đổi nhiều. Sự tăng trưởng của chọn trụ một phần vốn đã nhỏ với các ma trận này, nên sai số ngược vẫn gần $u$, và sai số thuận được quyết định bởi $\kappa$.
:::

::: answer chk:dls-refinement
1. Nó dùng lại các nhân tử: phần dư tốn $2n^{2}$ flop và hai phép giải tam giác tốn thêm $2n^{2}$.
2. $\varphi/(1 - 2\eta) = 10^{-16}/(1/2) = 2 \cdot 10^{-16}$.
3. Khi đó $\eta$ không nhỏ hơn $\frac{1}{2}$: các lượng hiệu chỉnh được tính có thể sai ở mọi chữ số, và giả thiết của @thm:dls-refinement không thỏa mãn.
:::

::: answer chk:dls-band
1. Độ rộng băng dưới 0 và độ rộng băng trên 1.
2. $8 \cdot 1{,}000 - 7 = 7{,}993$ flop.
3. Theo hàng thì có: $3 > 2$ ở mọi hàng. Theo cột thì không: cột đầu tiên có $3 = 1 + 2$.
:::

::: answer chk:dls-sparse
1. `Val` $= (1, 1, 1)$, `Col` $= (0, 1, 2)$ và `RowPtr` $= (0, 1, 2, 3)$.
2. Đỉnh 2 có các đỉnh kề 1 và 3, nên xuất hiện một cạnh lấp đầy $\{1, 3\}$.
3. Một lá có bậc 1, bậc nhỏ nhất của một cây liên thông có nhiều hơn một đỉnh, và mọi cây đều có lá. Khử một lá không nối đỉnh kề duy nhất của nó với đỉnh nào, và phần còn lại lại là một cây. Vậy hoàn toàn không có phần tử lấp đầy nào.
:::

::: answer chk:dls-least-squares
1. Hệ phương trình chuẩn cho sai số khoảng $\kappa^{2} u \approx 10^{-6}$, nên có khoảng 6 chữ số; QR cho khoảng $\kappa u \approx 10^{-11}$, nên có khoảng 11 chữ số.
2. Các phép phản xạ áp dụng cho $b$ cho trực tiếp $Q^{\mathsf T} b$. Lập $Q$ sẽ tốn nhiều flop hơn và bộ nhớ cho $m^{2}$ hoặc $mn$ số, và điều đó không cần thiết.
3. Khi $\operatorname{fl}(1 + \epsilon^{2}) = 1$, tức là khi $\epsilon^{2} \le u$, hay $\epsilon \lesssim 1.05 \cdot 10^{-8}$.
:::

## Bài tập

::: hint exr:dls-lu-3x3
Phần tử trụ đầu tiên là 8, ở hàng thứ ba. Ở bước thứ hai, hãy so sánh độ lớn của hai phần tử trong cột 2.
:::

::: solution exr:dls-lu-3x3
1. Bước 1 đưa hàng 3 lên đầu, với các nhân tử $\frac{1}{4}$ và $\frac{1}{2}$. Bước 2 đổi chỗ hai hàng còn lại, vì $\lvert -\frac{3}{4} \rvert > \lvert -\frac{1}{2} \rvert$. Kết quả là
$$ P = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix} , \quad L = \begin{pmatrix} 1 & 0 & 0 \\ \frac{1}{4} & 1 & 0 \\ \frac{1}{2} & \frac{2}{3} & 1 \end{pmatrix} , \quad U = \begin{pmatrix} 8 & 7 & 9 \\ 0 & -\frac{3}{4} & -\frac{5}{4} \\ 0 & 0 & -\frac{2}{3} \end{pmatrix} . $$
2. Các phần tử dưới đường chéo là $\frac{1}{4}$, $\frac{1}{2}$ và $\frac{2}{3}$.
3. $Pb = (24, 4, 10)^{\mathsf T}$. Phép thế xuôi cho $y = (24, -2, -\frac{2}{3})^{\mathsf T}$, và phép thế ngược cho $x = (1, 1, 1)^{\mathsf T}$.
:::

::: hint exr:dls-forward-cost
Hàng $i$ cần $i - 1$ phép nhân, $i - 1$ phép trừ và một phép chia.
:::

::: solution exr:dls-forward-cost
1. Hàng $i$ tốn $2(i - 1) + 1 = 2i - 1$ flop, và $\sum_{i = 1}^{n} (2i - 1) = n^{2}$.
2. Với các số một trên đường chéo thì không có phép chia, nên chi phí là $n^{2} - n$.
:::

::: hint exr:dls-thomas-4
Ở đây $a_i = c_i = -1$ và $b_i = 2$, nên $m_i = -1/u_{i - 1}$ và $u_i = 2 + m_i$.
:::

::: solution exr:dls-thomas-4
Lượt xuôi cho $u = (2, \frac{3}{2}, \frac{4}{3}, \frac{5}{4})$, $m = (-\frac{1}{2}, -\frac{2}{3}, -\frac{3}{4})$ với $i = 2, 3, 4$, và $y = (1, \frac{1}{2}, \frac{1}{3}, \frac{5}{4})$. Lượt ngược cho $x_4 = 1$, $x_3 = (\frac{1}{3} + 1)/\frac{4}{3} = 1$, $x_2 = (\frac{1}{2} + 1)/\frac{3}{2} = 1$ và $x_1 = (1 + 1)/2 = 1$. Kiểm tra: $2 - 1 = 1$, $-1 + 2 - 1 = 0$ hai lần, và $-1 + 2 = 1$.
:::

::: hint exr:dls-growth-given
Liệt kê tất cả các phần tử của $A$ và của mọi ma trận của phép khử, và lấy phần tử lớn nhất.
:::

::: solution exr:dls-growth-given
1. Không chọn trụ, phần tử $(2, 2)$ trở thành $1 - 10 \cdot 1 = -9$, nên $\rho_2 = 9$. Với chọn trụ một phần, hai hàng được đổi chỗ, phần tử đó trở thành $1 - 0.1 = 0.9$, và $\rho_2 = 1$.
2. Các ứng viên trong cột 1 có độ lớn bằng nhau, nên không có phép đổi chỗ. Phần tử $(2, 2)$ trở thành $-2 - 2 = -4$, nên $\rho_2 = 4/2 = 2$.
:::

::: hint exr:dls-no-pivot-fails
Với phần 2, hãy tìm khoảng cách giữa các số dấu phẩy động gần $1/\epsilon$, và khi nào $1$ hoặc $2$ nhỏ hơn một nửa khoảng cách đó.
:::

::: solution exr:dls-no-pivot-fails
1. $LU$ có phần tử $(1, 1)$ bằng $u_{11}$, nên $u_{11} = 0$. Phần tử $(2, 1)$ là $l_{21} u_{11} = 0$, nhưng nó phải bằng 1.
2. Nhân tử là $1/\epsilon = 2^{k}$ với $k \ge 55$. Bên dưới $2^{k}$, khoảng cách giữa các số dấu phẩy động là $2^{k - 53} \ge 4$. Vậy $\operatorname{fl}(1 - 2^{k}) = -2^{k}$, và cũng có $\operatorname{fl}(2 - 2^{k}) = -2^{k}$, vì 2 không quá một nửa khoảng cách và trường hợp cách đều được làm tròn về số lân cận chẵn $-2^{k}$. Khi đó $\hat{x}_2 = 1$ và $\hat{x}_1 = (1 - 1)/\epsilon = 0$. Với $\epsilon = u/2 = 2^{-54}$, khoảng cách bên dưới $2^{54}$ là 2, nên $2^{54} - 2$ là chính xác, còn $1 - 2^{54}$ nằm cách đều và được làm tròn thành $-2^{54}$. Khi đó $\hat{x}_2 = 1 - 2^{-53}$ và $\hat{x}_1 = 2^{-53}/2^{-54} = 2$, lại sai.
3. $A_\epsilon^{-1} = \frac{1}{\epsilon - 1} \begin{pmatrix} 1 & -1 \\ -1 & \epsilon \end{pmatrix}$, nên $\lVert A_\epsilon \rVert_\infty = 2$, $\lVert A_\epsilon^{-1} \rVert_\infty = 2/(1 - \epsilon)$ và $\kappa_\infty \approx 4$. Bài toán có điều kiện tốt, và phép khử với chọn trụ một phần giải nó với độ chính xác đầy đủ. Sai số đến từ sự tăng trưởng $\rho_2 \approx 1/\epsilon$.
:::

::: hint exr:dls-wilkinson-growth
Ở mỗi bước, hàng trụ có số 1 trên đường chéo, và các số không ở bên phải nó trừ ở cột cuối.
:::

::: solution exr:dls-wilkinson-growth
1. $W_4 = \begin{pmatrix} 1 & 0 & 0 & 1 \\ -1 & 1 & 0 & 1 \\ -1 & -1 & 1 & 1 \\ -1 & -1 & -1 & 1 \end{pmatrix}$. Mọi ứng viên trong cột 1 có độ lớn 1, nên hàng đầu tiên giữ nguyên. Cộng hàng 1 vào các hàng 2, 3 và 4 cho các hàng $(0, 1, 0, 2)$, $(0, -1, 1, 2)$ và $(0, -1, -1, 2)$. Bước 2 cộng hàng 2 mới vào hai hàng cuối: $(0, 0, 1, 4)$ và $(0, 0, -1, 4)$. Bước 3 cho $(0, 0, 0, 8)$. Vậy cột cuối của $U$ là $(1, 2, 4, 8)^{\mathsf T}$.
2. Cộng hàng trụ $j$ vào một hàng bên dưới nó chỉ làm thay đổi cột $j$, cột này trở thành 0, và cột cuối, vì hàng trụ bằng không ở những chỗ khác. Vậy các phần tử $-1$ trong cột $k$ dưới đường chéo không đổi cho đến bước $k$. Ở đó phần tử trụ bằng 1, và các nhân tử bằng $-1$.
:::

::: hint exr:dls-dominance-columns
Cột đầu tiên có $\lvert a_{11} \rvert > \sum_{i \ge 2} \lvert a_{i1} \rvert$.
:::

::: solution exr:dls-dominance-columns
1. $\lvert a_{11} \rvert > \sum_{i \ge 2} \lvert a_{i1} \rvert \ge \lvert a_{i1} \rvert$ với mỗi $i \ge 2$, nên $a_{11}$ là ứng viên lớn nhất và không có phép đổi chỗ.
2. Công thức $a'_{ij} = a_{ij} - a_{i1} a_{1j}/a_{11}$ không đổi khi thay $A$ bởi $A^{\mathsf T}$ và $(i, j)$ bởi $(j, i)$. Vậy khối còn lại của $A^{\mathsf T}$ là chuyển vị của khối còn lại của $A$. Vì $A^{\mathsf T}$ chéo trội ngặt theo hàng, khối còn lại của nó cũng vậy theo @thm:dls-diagonal-dominance, và khối còn lại của $A$ chéo trội ngặt theo cột.
3. Bằng quy nạp, các phần 1 và 2 áp dụng được ở mọi bước.
:::

::: hint exr:dls-band-pivot
Chứng minh rằng ở đầu bước $k$, các hàng ở các vị trí $k, \dots, k + p$ chỉ có các phần tử khác không đến cột $k + p + q$, và các hàng bên dưới vị trí $k + p$ chưa bị động đến.
:::

::: solution exr:dls-band-pivot
1. Ở bước 1, các hàng $1, \dots, p + 1$ của $A$ chỉ có các phần tử khác không đến cột $p + 1 + q$, và các hàng bên dưới chưa bị động đến. Giả sử khẳng định của gợi ý đúng ở bước $k$. Chỉ các hàng ở các vị trí $k, \dots, k + p$ mới có thể có một phần tử khác không ở cột $k$, vì một hàng của $A$ với chỉ số $i > k + p$ có các số không ở các cột $j < i - p$. Vậy hàng trụ là một trong số chúng, và nó chỉ có các phần tử khác không đến cột $k + p + q$; nó trở thành hàng $k$ của $U$, với độ rộng băng trên không quá $p + q$. Các hàng $k + 1, \dots, k + p$ nhận các bội của hàng trụ, nên chúng cũng kết thúc muộn nhất ở cột $k + p + q$, và hàng $k + p + 1$ của $A$ kết thúc ở cột $k + 1 + p + q$. Đây là khẳng định ở bước $k + 1$. Các nhân tử của bước $k$ nằm ở các hàng $k + 1, \dots, k + p$.
2. Bước 1 đổi chỗ hàng 1 và hàng 2, vì $2 > 1$: hàng trụ $(2, 1, 1)$ có một phần tử khác không ở cột 3. Hàng thứ hai trở thành $(0, \frac{1}{2}, -\frac{1}{2})$. Bước 2 đổi chỗ nó với $(0, 1, 1)$, và hàng cuối trở thành $(0, 0, -1)$. Vậy $U = \begin{pmatrix} 2 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & -1 \end{pmatrix}$, với độ rộng băng trên $2 = p + q$.
:::

::: hint exr:dls-triangular-2
Dùng dạng thứ hai của mô hình chuẩn, $\operatorname{fl}(x \mathbin{\mathrm{op}} y) = (x \mathbin{\mathrm{op}} y)/(1 + \delta)$, cho phép trừ và các phép chia.
:::

::: solution exr:dls-triangular-2
$\hat{y}_1 = b_1 / (l_{11}(1 + \delta_1))$. Với hàng thứ hai, $p = l_{21} \hat{y}_1 (1 + \delta_2)$, $s (1 + \delta_3) = b_2 - p$ và $\hat{y}_2 = s/(l_{22}(1 + \delta_4))$. Khi đó $b_1 = l_{11}(1 + \delta_1) \hat{y}_1$ và $b_2 = l_{21}(1 + \delta_2) \hat{y}_1 + l_{22}(1 + \delta_3)(1 + \delta_4) \hat{y}_2$. Vậy $\Delta l_{11} = \delta_1 l_{11}$, $\Delta l_{21} = \delta_2 l_{21}$ và $\Delta l_{22} = ((1 + \delta_3)(1 + \delta_4) - 1) l_{22}$. Hai đại lượng đầu có độ lớn không quá $u \lvert l_{ij} \rvert \le \gamma_2 \lvert l_{ij} \rvert$, và đại lượng cuối không quá $\gamma_2 \lvert l_{22} \rvert$ theo @lem:nla-gamma.
:::

::: hint exr:dls-inverse-cost
Nếu số một của $Pe_j$ ở vị trí $k$, thì $y_1 = \dots = y_{k - 1} = 0$.
:::

::: solution exr:dls-inverse-cost
1. Phép thế xuôi bắt đầu ở hàng $k$, và các hàng $k, \dots, n$ tốn khoảng $(n - k)^{2}$ flop. Mỗi $k$ xuất hiện đúng một lần, nên tổng cộng khoảng $\sum_{k} (n - k)^{2} \approx \frac{1}{3} n^{3}$.
2. Phép phân tích tốn $\frac{2}{3} n^{3}$, các phép thế xuôi $\frac{1}{3} n^{3}$ và $n$ phép thế ngược $n \cdot n^{2} = n^{3}$. Tổng cộng là $2n^{3}$, gấp ba lần $\frac{2}{3} n^{3}$.
3. Với các nhân tử: $\frac{2}{3} n^{3} + 2kn^{2}$. Với ma trận nghịch đảo: $2n^{3} + 2kn^{2}$. Ma trận nghịch đảo không bao giờ thắng, và nó kém chính xác hơn (@pit:dls-inverse).
:::

::: hint exr:dls-cholesky-solve
Với phần 1, so sánh $(1 + \gamma_a)(1 + \gamma_b) = 1/((1 - au)(1 - bu))$ với $1 + \gamma_{a + b}$.
:::

::: solution exr:dls-cholesky-solve
1. $(1 - au)(1 - bu) = 1 - (a + b)u + abu^{2} \ge 1 - (a + b)u$, nên $(1 + \gamma_a)(1 + \gamma_b) \le 1 + \gamma_{a + b}$, đó là bất đẳng thức thứ nhất. Bất đẳng thức thứ hai suy ra từ đó, vì $\gamma_a \gamma_b \ge 0$.
2. Theo chứng minh của @thm:dls-cholesky-stable, $\hat{L} \hat{L}^{\mathsf T} = A + \Delta A_0$ với $\lvert \Delta A_0 \rvert \le \gamma_{n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$. Theo @thm:dls-triangular-backward, $(\hat{L} + \Delta L_1) \hat{y} = b$ và $(\hat{L}^{\mathsf T} + \Delta L_2) \hat{x} = \hat{y}$ với $\lvert \Delta L_1 \rvert \le \gamma_n \lvert \hat{L} \rvert$ và $\lvert \Delta L_2 \rvert \le \gamma_n \lvert \hat{L} \rvert^{\mathsf T}$. Vậy $(A + \Delta A_0 + \Delta L_1 \hat{L}^{\mathsf T} + \hat{L} \Delta L_2 + \Delta L_1 \Delta L_2) \hat{x} = b$, và sai số không quá $(\gamma_{n + 1} + 2\gamma_n + \gamma_n^{2}) \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T} \le (\gamma_{n + 1} + \gamma_{2n}) \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T} \le \gamma_{3n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$ theo phần 1.
3. Như trong chứng minh của @thm:dls-cholesky-stable, $(\lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T})_{ij} \le \lVert \ell_i \rVert_2 \lVert \ell_j \rVert_2 \le \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$. Vậy $\lvert \Delta a_{ij} \rvert \le \gamma_{3n + 1} \sqrt{a_{ii} a_{jj}}/(1 - \gamma_{n + 1})$.
:::

::: hint exr:dls-cholesky-positive
Với phần 1, lấy $x = (t, y)$ với $t = -\sum_{j \ge 2} a_{1j} y_j / a_{11}$ và tính $x^{\mathsf T} A x$.
:::

::: solution exr:dls-cholesky-positive
1. $a_{11} = e_1^{\mathsf T} A e_1 > 0$. Viết $c = (a_{12}, \dots, a_{1n})^{\mathsf T}$ và $B$ cho khối dưới bên phải. Với $x$ như trong gợi ý, $x^{\mathsf T} A x = a_{11} t^{2} + 2t c^{\mathsf T} y + y^{\mathsf T} B y = y^{\mathsf T} B y - (c^{\mathsf T} y)^{2}/a_{11} = y^{\mathsf T} S y$, trong đó $S$ là khối còn lại. Với $y \ne 0$ thì cũng có $x \ne 0$, nên $y^{\mathsf T} S y > 0$. $S$ đối xứng vì $A$ đối xứng.
2. $a'_{ii} = a_{ii} - a_{i1}^{2}/a_{11} \le a_{ii}$. Ma trận con chính $2 \times 2$ ở các hàng và cột $i$ và $j$ xác định dương, nên định thức $a_{ii} a_{jj} - a_{ij}^{2}$ của nó dương.
3. Bằng quy nạp, mọi khối còn lại đều xác định dương, nên mọi phần tử trụ đều dương. Các phần tử của khối có độ lớn không quá $\sqrt{a'_{ii} a'_{jj}} \le \max_i a_{ii}$, và mọi phần tử của $U$ là một phần tử của một khối như vậy. Vậy không phần tử nào vượt quá $\max_i a_{ii} \le \max_{i, j} \lvert a_{ij} \rvert$, và $\rho_n \le 1$.
:::

::: hint exr:dls-arrow-fill
Trong thứ tự thứ nhất, bước 1 cộng một bội của hàng đầu tiên đầy đủ vào mọi hàng khác.
:::

::: solution exr:dls-arrow-fill
1. Bước 1 đặt $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ với $i, j \ge 2$, và $a_{i1} a_{1j} \ne 0$ với mọi cặp đó. Không có triệt tiêu thì khối còn lại đầy, nên $L$ và $U$ đầy. Phần lấp đầy gồm mọi số không của $A$: $n^{2} - (3n - 2) = (n - 1)(n - 2)$ phần tử.
2. Bây giờ hàng và cột dày đặc đứng cuối. Ở bước $k < n$, phần tử khác không duy nhất dưới phần tử trụ nằm ở hàng $n$, và ngoài phần tử trụ, hàng trụ chỉ có một phần tử khác không ở cột $n$. Vậy bước đó chỉ thay đổi phần tử $(n, n)$, vốn đã khác không.
3. Thứ tự thứ nhất tốn khoảng $\frac{2}{3} n^{3}$ flop. Thứ tự thứ hai tốn một phép chia, một phép nhân và một phép trừ cho mỗi $k < n$, tức $3(n - 1)$ flop.
4. Đồ thị là một hình sao với tâm 1. Khử tâm sẽ nối tất cả $n - 1$ đỉnh còn lại với nhau, tạo ra $(n - 1)(n - 2)/2$ cạnh mới, mỗi cạnh cho một phần tử của $L$ và một phần tử của $U$. Khử một lá không nối đỉnh kề duy nhất của nó với đỉnh nào, nên không có phần tử lấp đầy.
:::

::: hint exr:dls-lauchli
$A^{\mathsf T} A = \epsilon^{2} I + \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$.
:::

::: solution exr:dls-lauchli
1. Ma trận toàn số một có các giá trị riêng 2 và 0, nên $A^{\mathsf T} A$ có $2 + \epsilon^{2}$ và $\epsilon^{2}$. Các giá trị kỳ dị của $A$ là căn bậc hai của chúng, và $\kappa_2(A) = \sqrt{2 + \epsilon^{2}}/\epsilon$.
2. $A (1, 1)^{\mathsf T} = (2, \epsilon, \epsilon)^{\mathsf T} = b$.
3. Với $\epsilon \le 2^{-27}$, $\epsilon^{2} \le 2^{-54} = u/2$, và $1 + \epsilon^{2}$ nằm không quá nửa đường từ 1 đến số dấu phẩy động kế tiếp, nên nó được làm tròn thành 1. $A^{\mathsf T} A$ được tính là ma trận toàn số một, ma trận này suy biến. Với $\epsilon = 10^{-6}$, $\kappa_2(A) \approx 1.4 \cdot 10^{6}$ và $\kappa_2(A)^{2} u \approx 2 \cdot 10^{12} \cdot 1.1 \cdot 10^{-16} \approx 2 \cdot 10^{-4}$. Nói cách khác, giá trị được lưu của $1 + \epsilon^{2}$ chỉ giữ khoảng 4 chữ số của $\epsilon^{2}$, và nghiệm phụ thuộc đúng vào các chữ số này.
:::

::: hint exr:dls-compute-growth
Điền các ma trận bằng `rand.NormFloat64` từ `math/rand/v2` với một hạt giống cố định, và gọi `Growth` trên mỗi ma trận.
:::

::: solution exr:dls-compute-growth
1. Một lần chạy trên máy thử nghiệm cho các giá trị trung bình 1.54, 3.53, 6.01, 8.25 và 12.5 với $n = 10, 50, 100, 200$ và $500$, và giá trị lớn nhất 18.3 với $n = 500$. Các hạt giống khác làm thay đổi các giá trị trung bình vài phần trăm.
2. Đường bình phương tối thiểu qua các điểm $(\log n, \log \bar{\rho}_n)$ có hệ số góc $\alpha \approx 0.55$, gần với hệ số góc 0.54 của các giá trị trung bình trong @fig:dls-growth. Vậy $\rho_n$ tăng gần như $\sqrt{n}$.
3. $2^{499} \approx 1.6 \cdot 10^{150}$, trong khi sự tăng trưởng quan sát được nhỏ hơn 20. Trường hợp xấu nhất không nói gì về các ma trận ngẫu nhiên.
:::
