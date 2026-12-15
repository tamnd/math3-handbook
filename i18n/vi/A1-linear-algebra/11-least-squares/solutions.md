---
title: Lời giải
source: content/A1-linear-algebra/11-least-squares/solutions.md
source_hash: "092c1bc8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:inconsistent-systems
1. Trung bình $3$. Các sai số là $-2$, $-1$ và $3$, nên tổng nhỏ nhất là $4 + 1 + 9 = 14$.
2. Điểm $(0, 0)$ cho $c = 0$, rồi $(1, 1)$ cho $d = 1$. Điểm $(2, 1)$ đòi hỏi $c + 2d = 1$, nhưng $c + 2d = 2$.
3. Khi đó $A^{\mathsf T}\mathbf{b} = \mathbf{0}$ và $\mathbf{p} = \mathbf{0}$. Các nghiệm bình phương tối thiểu là các $\mathbf{x}$ có $A\mathbf{x} = \mathbf{0}$, tức là không gian null $N(A)$, và $\mathbf{x} = \mathbf{0}$ là một trong số đó.
:::

::: answer chk:normal-equations
1. $A$ có các hàng $(1, 0)$, $(0, 1)$ và $(1, 1)$, và $\mathbf{b} = (1, 1, 0)$. Hệ phương trình chuẩn là $2x_1 + x_2 = 1$ và $x_1 + 2x_2 = 1$, nên $\hat{\mathbf{x}} = (\tfrac13, \tfrac13)$.
2. Theo @prop:transpose-product, $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}(A^{\mathsf T})^{\mathsf T} = A^{\mathsf T}A$.
3. Các nghiệm lập thành $\hat{\mathbf{x}} + N(A)$, và theo @thm:rank-nullity, $\dim N(A) = 3 - 2 = 1$. Vậy chúng lập thành một đường thẳng trong $\mathbb{R}^3$.
4. $A^{\mathsf T}A = \begin{bmatrix} 4 & 2 \\ 2 & 2 \end{bmatrix}$ có định thức $4$, nên diện tích là $2$.
:::

::: answer chk:fitting
1. $\bar t = 1$ và $\bar y = \tfrac23$. Các tổng là $\sum (t_i - \bar t)(y_i - \bar y) = \tfrac23 + 0 + \tfrac13 = 1$ và $\sum (t_i - \bar t)^2 = 2$, nên $\hat d = \tfrac12$, $\hat c = \tfrac16$, và đường hồi quy là $y = \tfrac16 + \tfrac12 t$.
2. Phương trình chuẩn thứ nhất nói rằng tổng các phần dư bằng 0, và chia cho $m$ ta được $\bar y - \hat c - \hat d\,\bar t = 0$.
3. Các hàng là $(1, t_i, t_i^2)$: $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ và $(1, 2, 4)$.
4. Các hàng $(2x_i, 2y_i, 1)$ và các vế phải $x_i^2 + y_i^2$ cho $c = 0$, $4a + c = 4$, $4b + c = 4$ và $4a + 4b + c = 8$. Hệ này có nghiệm đúng $a = b = 1$ và $c = 0$: bốn điểm nằm trên đường tròn tâm $(1, 1)$ bán kính $\sqrt2$.
:::

::: answer chk:least-squares-qr
1. $Q^{\mathsf T}\mathbf{b} = \tfrac12(1 + 0 + 1 + 2, 1 - 0 + 1 - 2) = (2, 0)$. Thế ngược vào $2x_1 + x_2 = 2$, $x_2 = 0$ cho $\hat{\mathbf{x}} = (1, 0)$.
2. $\lVert \mathbf{c}_2 \rVert^2$ là tổng bình phương sai số nhỏ nhất, và nó bằng $0$ khi $\mathbf{b}$ thuộc $C(A)$. Vậy $\mathbf{c}_2 = \mathbf{0}$.
3. Ở gần $1$, các số độ chính xác kép cách nhau $2^{-52} \approx 2.2 \cdot 10^{-16}$. Số $1 + 10^{-16}$ nằm trên $1$ chưa tới nửa khoảng cách đó, nên nó được làm tròn thành $1$. Số $1 + 10^{-8}$ nằm trên $1$ hàng triệu khoảng cách như vậy.
:::

::: answer chk:approximation
1. $\mathbf{c}_0 = (1, 1, 1, 1)$, $\mathbf{c}_1 = (1, 0, -1, 0)$ và $\mathbf{s}_1 = (0, 1, 0, -1)$. Ba tích vô hướng là $1 - 1 = 0$, $1 - 1 = 0$ và $0$.
2. $a_0 = \tfrac14(1 + 2 + 3 + 2) = 2$, $a_1 = \tfrac24(1 - 3) = -1$ và $b_1 = \tfrac24(2 - 2) = 0$.
3. Các vectơ trực giao với nhau, nên hệ số của mỗi vectơ là $(\mathbf{f} \cdot \mathbf{v})/(\mathbf{v} \cdot \mathbf{v})$, không phụ thuộc vào các vectơ khác.
:::

::: answer chk:conditioning
1. $\lVert A\mathbf{x} \rVert^2 = 4x_1^2 + 0.0001x_2^2$, nên $\sigma_{\max} = 2$, $\sigma_{\min} = 0.01$ và $\kappa(A) = 200$.
2. Khi $\mathbf{b}$ trực giao với $C(A)$, tức là khi $A^{\mathsf T}\mathbf{b} = \mathbf{0}$. Khi đó $\hat{\mathbf{x}} = \mathbf{0}$ nếu các cột độc lập tuyến tính, và cận tương đối không cho biết gì.
3. QR mất khoảng 6 trong 16 chữ số và giữ lại khoảng 10. Hệ phương trình chuẩn mất khoảng 12 và giữ lại khoảng 4.
:::

## Bài tập

::: solution exr:lsq-normal-small
1. $A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ và $A^{\mathsf T}\mathbf{b} = (5, 6)$, nên $\hat{\mathbf{x}} = (\tfrac43, \tfrac73)$ và $\mathbf{r} = (-\tfrac13, -\tfrac13, \tfrac13)$. Kiểm tra: $-\tfrac13 + \tfrac13 = 0$ hai lần.
2. $A^{\mathsf T}A = \begin{bmatrix} 4 & 6 \\ 6 & 14 \end{bmatrix}$ và $A^{\mathsf T}\mathbf{b} = (11, 23)$, nên $\hat{\mathbf{x}} = (\tfrac45, \tfrac{13}{10})$ và $\mathbf{r} = (-0.4, 0.2, -0.1, 0.3)$. Kiểm tra: tổng các thành phần bằng 0, và $2(-0.4) + 0 - 0.1 + 3(0.3) = 0$.
3. $A^{\mathsf T}A = 9$ và $A^{\mathsf T}\mathbf{b} = 9$, nên $\hat x = 1$ và $\mathbf{r} = (2, -2, 1)$. Kiểm tra: $2 - 4 + 2 = 0$.
:::

::: solution exr:lsq-regression-points
1. $\bar t = 2$, $\bar y = \tfrac83$, $\hat d = 3/2$ và $\hat c = -\tfrac13$. Đường hồi quy là $y = -\tfrac13 + \tfrac32 t$, với các phần dư $-\tfrac16$, $\tfrac13$, $-\tfrac16$ và tổng bình phương $\tfrac16$.
2. $\bar t = 0.5$, $\bar y = 2$, $\hat d = 7/5 = 1.4$ và $\hat c = 1.3$. Đường hồi quy là $y = 1.3 + 1.4t$, với các phần dư $0.1$, $-0.3$, $0.3$, $-0.1$ và tổng bình phương $0.2$.
3. $\bar t = 2$, $\bar y = 2$, $\hat d = -13/10 = -1.3$ và $\hat c = 4.6$. Đường hồi quy là $y = 4.6 - 1.3t$, với các phần dư $0.4$, $-0.3$, $0$, $-0.7$, $0.6$ và tổng bình phương $1.1$.
:::

::: solution exr:lsq-is-solution
$A^{\mathsf T}\mathbf{r}$ có các thành phần $r_1 + r_2 + r_3$ và $r_2 + 2r_3$.

1. $\mathbf{x} = (1, 1)$: $\mathbf{r} = (-1, 1, 0)$ và $A^{\mathsf T}\mathbf{r} = (0, 1)$. Không phải nghiệm bình phương tối thiểu.
2. $\mathbf{x} = (\tfrac12, \tfrac32)$: $\mathbf{r} = (-\tfrac12, 1, -\tfrac12)$ và $A^{\mathsf T}\mathbf{r} = (0, 0)$. Đây là một nghiệm bình phương tối thiểu, và là nghiệm duy nhất, vì các cột độc lập tuyến tính.
3. $\mathbf{x} = (0, 2)$: $\mathbf{r} = (0, 1, -1)$ và $A^{\mathsf T}\mathbf{r} = (0, -1)$. Không phải nghiệm bình phương tối thiểu.
:::

::: solution exr:lsq-through-origin
$\mathbf{t} \cdot \mathbf{y} = 0.9 + 4.2 + 8.7 + 16.8 = 30.6$ và $\mathbf{t} \cdot \mathbf{t} = 30$, nên $\hat d = 1.02$. Các phần dư là $-0.12$, $0.06$, $-0.16$ và $0.12$, với tổng bình phương $0.058$. Đường hồi quy đầy đủ là $y = -0.15 + 1.07t$, với các phần dư $-0.02$, $0.11$, $-0.16$, $0.07$ và tổng bình phương $0.043$. Phép khớp đầy đủ không bao giờ tồi hơn, vì các đường thẳng đi qua gốc tọa độ nằm trong số mọi đường thẳng: nó cực tiểu hóa trên một tập lớn hơn.
:::

::: solution exr:lsq-parabola
$A$ có các hàng $(1, -1, 1)$, $(1, 0, 0)$, $(1, 1, 1)$ và $(1, 2, 4)$, và
$$ A^{\mathsf T}A = \begin{bmatrix} 4 & 2 & 6 \\ 2 & 6 & 8 \\ 6 & 8 & 18 \end{bmatrix}, \qquad A^{\mathsf T}\mathbf{y} = \begin{bmatrix} 7 \\ 7 \\ 19 \end{bmatrix} . $$
Nghiệm là $(c_0, c_1, c_2) = (\tfrac{3}{20}, -\tfrac{11}{20}, \tfrac54)$. Các phần dư là $\tfrac{1}{20}$, $-\tfrac{3}{20}$, $\tfrac{3}{20}$ và $-\tfrac{1}{20}$, với tổng bình phương $\tfrac{1}{20}$. Đường hồi quy $y = 1.4 + 0.7t$ có tổng bằng $6.3$. Một đường thẳng là một parabol với $c_2 = 0$, nên parabol tốt nhất ít nhất cũng tốt bằng nó.
:::

::: solution exr:lsq-projection-matrix
1. $A^{\mathsf T}A = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}$ và $(A^{\mathsf T}A)^{-1} = \tfrac16\begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}$, nên
$$ P = \frac16\begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix} . $$
Ma trận này đối xứng, và nhân ra ta được $P^2 = P$.
2. $I - P = \tfrac16\begin{bmatrix} 1 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 1 \end{bmatrix} = \mathbf{u}\mathbf{u}^{\mathsf T}/(\mathbf{u}^{\mathsf T}\mathbf{u})$ với $\mathbf{u} = (1, -2, 1)$. Vectơ $\mathbf{u}$ trực giao với cả hai cột, và $C(A)^{\perp}$ có số chiều $3 - 2 = 1$, nên nó là đường thẳng đi qua $\mathbf{u}$.
3. $P\mathbf{b} = (\tfrac12, 2, \tfrac72)$ và $(I - P)\mathbf{b} = (-\tfrac12, 1, -\tfrac12)$, như trong @exr:lsq-is-solution.
:::

::: solution exr:lsq-weighted
1. Hệ mới có ma trận $W^{1/2}A$ và vế phải $W^{1/2}\mathbf{b}$, trong đó $W^{1/2}$ là ma trận đường chéo với các phần tử $\sqrt{w_i}$. Phần dư của nó có các thành phần $\sqrt{w_i}\,r_i$, và bình phương độ dài $\sum w_i r_i^2$. Hệ phương trình chuẩn của nó là $(W^{1/2}A)^{\mathsf T}W^{1/2}A\hat{\mathbf{x}} = (W^{1/2}A)^{\mathsf T}W^{1/2}\mathbf{b}$, tức là $A^{\mathsf T}WA\hat{\mathbf{x}} = A^{\mathsf T}W\mathbf{b}$.
2. Trung bình có trọng số $(5.1 + 4.9 + 2 \cdot 5.3)/4 = 5.15$.
3. Phần dư của $2x = 6$ là $2(3 - x)$, và bình phương của nó là $4(3 - x)^2$. Vậy phương trình này chính là $x = 3$ với trọng số 4, và trung bình có trọng số là $(1 \cdot 1 + 4 \cdot 3)/5 = 2.6$.
:::

::: solution exr:lsq-qr-hand
1. $r_{11} = 3$ và $\mathbf{q}_1 = \tfrac13(1, 2, 2)$. Khi đó $r_{12} = \mathbf{q}_1 \cdot (3, 0, 3) = 3$, $\mathbf{v}_2 = (3, 0, 3) - (1, 2, 2) = (2, -2, 1)$, $r_{22} = 3$ và $\mathbf{q}_2 = \tfrac13(2, -2, 1)$.
2. $Q^{\mathsf T}\mathbf{b} = (\tfrac53, \tfrac13)$. Khi đó $3x_2 = \tfrac13$ cho $x_2 = \tfrac19$, và $3x_1 + 3x_2 = \tfrac53$ cho $x_1 = \tfrac49$. Hệ phương trình chuẩn $9x_1 + 9x_2 = 5$, $9x_1 + 18x_2 = 6$ cho cùng kết quả.
3. $3 - \tfrac{25}{9} - \tfrac19 = \tfrac19$. Với ma trận trực giao đầy đủ $Q$, ta có $\lVert Q^{\mathsf T}\mathbf{b} \rVert^2 = \lVert \mathbf{b} \rVert^2$, nên $\lVert \mathbf{c}_2 \rVert^2 = \lVert \mathbf{b} \rVert^2 - \lVert \mathbf{c}_1 \rVert^2$. Kiểm tra: $\mathbf{r} = (\tfrac29, \tfrac19, -\tfrac29)$ có $\lVert \mathbf{r} \rVert^2 = \tfrac19$.
:::

::: solution exr:lsq-exponential
1. Dữ liệu $\ln 2 = 0.693$, $\ln 3 = 1.099$ và $\ln 7 = 1.946$ tại $t = 0, 1, 2$ cho $\hat k = (1.946 - 0.693)/2 = 0.626$ và $\ln C = 1.246 - 0.626 = 0.620$, nên $C = 1.86$ và $y \approx 1.86\,e^{0.626t}$.
2. Một thay đổi nhỏ $\delta y$ làm $\ln y$ thay đổi khoảng $\delta y / y$. Vậy một sai số có độ lớn cho trước của $y$ có trọng lượng lớn hơn trong $\ln y$ khi $y$ nhỏ. Phép khớp lôgarit gần với một phép khớp $y$ có trọng số $1/y_i^2$.
:::

::: solution exr:lsq-fourier-small
1. Với $\cos t_k = 1, \tfrac12, -\tfrac12, -1, -\tfrac12, \tfrac12$ và $\cos 2t_k = 1, -\tfrac12, -\tfrac12, 1, -\tfrac12, -\tfrac12$, ta có $a_0 = \tfrac86 = \tfrac43$, $a_1 = \tfrac26(3 - 1) = \tfrac23$ và $a_2 = \tfrac26(3 - 1) = \tfrac23$. Các hàm sin cho $b_1 = b_2 = 0$, vì các mẫu $f(t_k)$ và $f(t_{6-k})$ bằng nhau, còn các giá trị sin tại đó đối nhau.
2. $\lVert \mathbf{f} \rVert^2 = 14$ và $6a_0^2 = \tfrac{32}{3}$. Bậc 1: $14 - \tfrac{32}{3} - 3 \cdot \tfrac49 = 2$. Bậc 2: $2 - \tfrac43 = \tfrac23$.
3. Phần còn lại là $\tfrac13\mathbf{c}_3$: tại $t_0$, giá trị khớp là $\tfrac43 + \tfrac23 + \tfrac23 = \tfrac83$ và $3 - \tfrac83 = \tfrac13$, các điểm còn lại tương tự với dấu đan xen. Hệ số là $(\mathbf{f} \cdot \mathbf{c}_3)/(\mathbf{c}_3 \cdot \mathbf{c}_3) = \tfrac26$, và $\mathbf{c}_3 \cdot \mathbf{c}_3 = N$, chứ không phải $N/2$, vì $\cos^2(3t_k) = 1$ tại mọi mẫu.
:::

::: solution exr:lsq-gram-volume
$A^{\mathsf T}A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$ có định thức $2 \cdot 3 - 1 \cdot 1 + 1 \cdot (-1) = 4$, nên thể tích là $2$. Với mặt, $2 \cdot 2 - 1^2 = 3$, và diện tích là $\sqrt3$.
:::

::: solution exr:lsq-condition-diagonal
1. $\lVert A\mathbf{x} \rVert^2 = 4x_1^2 + \tfrac14 x_2^2$, nên $\sigma_{\max} = 2$, $\sigma_{\min} = \tfrac12$ và $\kappa(A) = 4$.
2. $\hat{\mathbf{x}} = (1, 0)$ và $\mathbf{p} = (2, 0, 0)$. Thay đổi này cho $\delta\hat{\mathbf{x}} = (0, 0.02)$. Vế trái của @eq:lsq-sensitivity là $0.02$, và vế phải là $4 \cdot 0.01/2 = 0.02$.
3. Nếu các cột trực giao và có cùng độ dài $L$ thì $\lVert A\mathbf{x} \rVert^2 = \sum_j x_j^2 L^2 = L^2\lVert \mathbf{x} \rVert^2$, nên mọi mức kéo giãn đều bằng $L$, và $\kappa(A) = L/L = 1$.
:::

::: hint exr:lsq-normal-proof
Khai triển là $\lVert \mathbf{r} - A\mathbf{y} \rVert^2 = \lVert \mathbf{r} \rVert^2 - 2\,\mathbf{y} \cdot A^{\mathsf T}\mathbf{r} + \lVert A\mathbf{y} \rVert^2$. Nếu $A^{\mathsf T}\mathbf{r} = \mathbf{0}$ thì số hạng ở giữa bằng 0. Nếu không, lấy $\mathbf{y} = s\,A^{\mathsf T}\mathbf{r}$ với $s > 0$ nhỏ: số hạng ở giữa là $-2s\lVert A^{\mathsf T}\mathbf{r} \rVert^2$, còn số hạng cuối là $s^2$ nhân với một hằng số.
:::

::: hint exr:lsq-ata-proof
1. Xem chứng minh của @thm:ata-invertible: $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ cho $\lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = 0$.
2. Cả hai ma trận đều có $n$ cột.
3. $C(A^{\mathsf T}A) \subseteq C(A^{\mathsf T})$ vì $A^{\mathsf T}A\mathbf{x} = A^{\mathsf T}(A\mathbf{x})$. Theo phần 2 và theo $\operatorname{rank} A^{\mathsf T} = \operatorname{rank} A$, cả hai không gian đều có số chiều $\operatorname{rank} A$.
:::

::: hint exr:lsq-mean-minimizes
1. Viết $b_i - x = (b_i - \bar b) - (x - \bar b)$ và dùng $\sum (b_i - \bar b) = 0$.
2. Hình chiếu của $\mathbf{b}$ lên đường thẳng đi qua $\mathbf{1}$ là $\frac{\mathbf{b} \cdot \mathbf{1}}{\mathbf{1} \cdot \mathbf{1}}\mathbf{1} = \bar b\,\mathbf{1}$.
3. Với $\bar t = 0$, ta có $\mathbf{1} \cdot \mathbf{t} = m\bar t = 0$, và $A^{\mathsf T}A$ là ma trận đường chéo.
:::

::: hint exr:lsq-residual-fit
1. $\mathbf{p}$ nằm trong $C(A)$ và $\mathbf{r}$ nằm trong $C(A)^{\perp}$. Sau đó dùng định lý Pythagoras.
2. Nếu $\mathbf{1}$ thuộc $C(A)$ thì $\mathbf{1} \cdot \mathbf{r} = 0$.
3. Thử các điểm $(1, 1)$ và $(2, 1)$: hệ số góc là $\tfrac35$.
:::

::: hint exr:lsq-history
1. Legendre: một quy tắc đơn giản để cân bằng các sai số và cho trung bình khi có một ẩn. Gauss: các giá trị có khả năng xảy ra cao nhất khi sai số tuân theo luật chuẩn.
2. Gauss hỏi luật sai số nào làm cho trung bình là giá trị có khả năng xảy ra cao nhất, và tìm ra luật chuẩn. Với luật đó, nhìn vào số mũ của hàm mật độ, ta thấy các giá trị có khả năng xảy ra cao nhất làm cho $\sum r_i^2$ nhỏ nhất.
3. Hãy xem phần Stigler bàn về sổ ghi chép của Gauss, các lá thư của ông và lời kể của các nhà thiên văn khác.
:::

::: hint exr:lsq-outlier
1. Theo @eq:lsq-regression-line, số đo hỏng làm hệ số góc dịch chuyển một lượng $20(t_9 - \bar t)/\sum (t_i - \bar t)^2 = 20 \cdot 4.5/82.5 \approx 1.1$.
2. Có 45 cặp. Đường thẳng tốt nhất trong số đó hầu như không dịch chuyển khi $y_9$ thay đổi, vì nó có thể đi qua hai điểm tốt và chỉ phải trả $|r_9|$ một lần.
3. Trong bình phương tối thiểu, ảnh hưởng của một điểm tăng không bị chặn theo sai số của nó. Trong phương pháp độ lệch tuyệt đối nhỏ nhất, ảnh hưởng đó bị chặn.
:::
