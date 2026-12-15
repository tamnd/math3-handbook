---
title: Lời giải
source: content/A2-advanced-linear-algebra/09-spectral/solutions.md
source_hash: "a1ee7e0f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spec-schur
Trị riêng duy nhất là 0, với vectơ riêng đơn vị $(0, 1)$. Lấy $Q = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Khi đó $Q^*AQ = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, là ma trận tam giác trên.
:::

::: answer chk:spec-normal
Có, nó chuẩn tắc: $A^*A = AA^* = 2I$. Nó không tự liên hợp, vì hai phần tử ngoài đường chéo là $i$ và $i$, không phải là liên hợp của nhau.
:::

::: answer chk:spec-complex
Các trị riêng là $i$ và $-i$, với các vectơ riêng đơn vị $(1, i)/\sqrt2$ và $(1, -i)/\sqrt2$. Vậy $U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$ và $D = \operatorname{diag}(i, -i)$.
:::

::: answer chk:spec-real-normal
Dạng chuẩn thực là $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 1 & 1 \end{pmatrix}$. Ma trận này không thuộc loại nào trong ba loại. Nó không đối xứng, vì $1 \pm i$ không phải số thực. Nó không phản đối xứng, vì 2 không nằm trên trục ảo. Nó không trực giao, vì $|1 + i| = \sqrt2 \neq 1$.
:::

::: answer chk:spec-commuting
Có, vì ma trận thứ hai bằng $I$ cộng ma trận thứ nhất. Các vectơ $(1, 1)/\sqrt2$ và $(1, -1)/\sqrt2$ là các vectơ riêng chung, ứng với các trị riêng 2 và 3, và 0 và 1.
:::

::: answer chk:spec-positive
Chỉ ma trận thứ hai và thứ ba. Các trị riêng là $3$ và $-1$ với ma trận thứ nhất, $1$ và $3$ với ma trận thứ hai, $0$ và $2$ với ma trận thứ ba, và $0$ và $-1$ với ma trận thứ tư.
:::

::: answer chk:spec-polar
$T^*T = \operatorname{diag}(4, 9)$, nên $P = \operatorname{diag}(2, 3)$ và $U = TP^{-1} = \operatorname{diag}(-1, i)$.
:::

## Bài tập

::: solution exr:spec-normal-check
1. $A^{\mathsf T}A = AA^{\mathsf T} = 2I$, nên $A$ chuẩn tắc. Nó không đối xứng, và không trực giao vì các cột của nó có độ dài $\sqrt2$. Nó bằng $\sqrt2$ nhân với một phép quay góc $-45$ độ.
2. Nó là tam giác trên và không chéo, nên không chuẩn tắc theo @lem:spec-triangular-normal.
3. $A^* = -A$ và $A^*A = -A^2 = I$. Vậy $A$ unita và chuẩn tắc, nhưng không tự liên hợp.
4. Đường chéo là số thực và các phần tử $1 + i$ và $1 - i$ là liên hợp của nhau, nên $A$ tự liên hợp và chuẩn tắc. Cột thứ nhất của nó có độ dài $\sqrt6$, nên nó không unita.
:::

::: solution exr:spec-schur-2
Đa thức đặc trưng là $\lambda^2 - 6\lambda + 9$, nên 3 là trị riêng duy nhất, với vectơ riêng $(1, 1)$. Lấy $Q = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Khi đó $Q^*AQ = \begin{pmatrix} 3 & -4 \\ 0 & 3 \end{pmatrix}$. Kiểm tra: $\lVert A \rVert_F^2 = 1 + 4 + 4 + 25 = 34 = 9 + 9 + 16$. Nhân tử tam giác không chéo, nên $A$ không chuẩn tắc theo @lem:spec-triangular-normal. Ngoài ra, một ma trận chuẩn tắc có trị riêng duy nhất 3 phải là $3I$.
:::

::: solution exr:spec-diagonalize
Ma trận này tự liên hợp với các trị riêng 0 và 2 và các vectơ riêng đơn vị $u_1 = (1, i)/\sqrt2$ và $u_2 = (i, 1)/\sqrt2$. Vậy $U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ và $D = \operatorname{diag}(0, 2)$. Các phép chiếu là $P_1 = u_1u_1^* = \frac12\begin{pmatrix} 1 & -i \\ i & 1 \end{pmatrix}$ và $P_2 = u_2u_2^* = \frac12\begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$, với $P_1 + P_2 = I$ và $A = 0P_1 + 2P_2$.
:::

::: solution exr:spec-sqrt-2
$P$ có trị riêng 16 trên $(1, 1)$ và 4 trên $(1, -1)$. Vậy $\sqrt P$ có các trị riêng 4 và 2 trên cùng các vectơ đó, và $\sqrt P = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. Một căn bậc hai $R$ giao hoán với $P = R^2$, nên nó biến mỗi không gian riêng của $P$ vào chính nó. Cả hai không gian riêng là các đường thẳng, nên $R$ có các trị riêng $\pm4$ và $\pm2$ trên chúng. Điều này cho bốn căn bậc hai, tất cả đều tự liên hợp: $\pm\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ và $\pm\begin{pmatrix} 1 & 3 \\ 3 & 1 \end{pmatrix}$.
:::

::: solution exr:spec-polar-2
$T^{\mathsf T}T = \operatorname{diag}(1, 4)$, nên $P = \operatorname{diag}(1, 2)$ và $U = TP^{-1} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Nhân tử $P$ kéo giãn trục thứ hai theo hệ số 2, và $U$ quay mặt phẳng 90 độ ngược chiều kim đồng hồ. Các giá trị kỳ dị là 2 và 1.
:::

::: solution exr:spec-normal-parts
1. $T^* = A - iB$. Khi đó $T^*T = A^2 + iAB - iBA + B^2$ và $TT^* = A^2 - iAB + iBA + B^2$. Hiệu của chúng là $2i(AB - BA)$.
2. Điều này suy ra từ phần 1.
3. $A$ và $B$ giao hoán, nên @thm:spec-commuting cho một cơ sở trực chuẩn $u_1, \dots, u_n$ với $Au_k = a_ku_k$ và $Bu_k = b_ku_k$. Khi đó $Tu_k = (a_k + ib_k)u_k$. Cơ sở này chéo hóa $T$, nên đây là tất cả các trị riêng của $T$.
:::

::: solution exr:spec-circulant
1. $(Sf_k)_j = f_k(j + 1) = \omega^{(j + 1)k}/\sqrt N = \omega^kf_k(j)$. Chỉ số $j + 1$ được lấy theo môđun $N$, và điều này hợp lệ vì $\omega^{Nk} = 1$.
2. $Cf_k = \sum_j c_jS^jf_k = \sum_j c_j\omega^{jk}f_k$.
3. $\hat c_k = 1 + 2i^k$, nên các trị riêng là $3$, $1 + 2i$, $-1$ và $1 - 2i$. Một chương trình lập $U^*CU$ cho $\operatorname{diag}(3, 1 + 2i, -1, 1 - 2i)$, với các phần tử khác nhỏ hơn $10^{-15}$.
:::

::: solution exr:spec-positive-tests
1. $P + Q$ tự liên hợp, và $\langle v, (P + Q)v \rangle = \langle v, Pv \rangle + \langle v, Qv \rangle \ge 0$.
2. $\langle v, Pv \rangle = \langle \sqrt Pv, \sqrt Pv \rangle = \lVert \sqrt Pv \rVert^2$. Nếu số này bằng 0 thì $\sqrt Pv = 0$, nên $Pv = \sqrt P\sqrt Pv = 0$.
3. Theo @thm:spec-commuting có một cơ sở trực chuẩn $u_k$ với $Pu_k = p_ku_k$ và $Qu_k = q_ku_k$, trong đó $p_k$ và $q_k$ không âm. Khi đó $PQ$ tự liên hợp với các trị riêng $p_kq_k \ge 0$, nên nó dương theo @thm:spec-square-root.
4. Tích là $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$, không đối xứng.
:::

::: solution exr:spec-rotation-axis
1. Mọi trị riêng của $Q$ nằm trên đường tròn đơn vị, nên dạng chuẩn thực của nó có các phần tử $\pm1$ và các khối quay với $r = 1$. Mỗi khối có định thức 1. Vì 3 lẻ, có ít nhất một phần tử $\pm1$. Với một khối, phần tử đó bằng $\det Q = 1$. Với ba phần tử, tích của chúng là 1, nên một trong số chúng bằng 1. Vậy 1 là một trị riêng. Vectơ riêng của nó là trục, và trên mặt phẳng trực giao $Q$ tác động như một khối quay.
2. Vết không đổi dưới $Q \mapsto O^{\mathsf T}QO$, nên $\operatorname{tr} Q = 1 + 2\cos\theta$.
3. $\operatorname{tr} Q = 2$, nên $\cos\theta = \frac12$ và $\theta = 60$ độ. Mỗi hàng của $3Q$ có tổng bằng 3, nên $Q(1, 1, 1) = (1, 1, 1)$, và trục là đường thẳng qua $(1, 1, 1)$.
:::

::: solution exr:spec-skew
1. $T^*T = -T^2 = TT^*$. Nếu $Tv = \lambda v$ với $\lVert v \rVert = 1$ thì $\overline{\lambda} = \langle Tv, v \rangle = \langle v, T^*v \rangle = -\lambda$. Vậy $\lambda$ nằm trên trục ảo.
2. Các trị riêng thực của $T$ bằng 0 theo phần 1, và các khối quay của nó có $a = 0$. Vì $n$ lẻ, dạng chuẩn thực có ít nhất một phần tử trên đường chéo nằm ngoài các khối, và phần tử này bằng 0. Vậy $\det T = 0$.
3. Các trị riêng $1 - \lambda$ của $I - T$ khác 0, nên $I - T$ khả nghịch. Đặt $W = (I + T)(I - T)^{-1}$. Các nhân tử là đa thức của $T$, nên chúng giao hoán. Khi đó $W^* = (I + T)^{-1}(I - T)$, và $W^*W = (I + T)^{-1}(I - T)(I + T)(I - T)^{-1} = I$.
:::

::: solution exr:spec-newton-2
1. $T^{-1} = \begin{pmatrix} 0 & 1 \\ -\frac12 & 0 \end{pmatrix}$, nên $X_0^{-*} = \begin{pmatrix} 0 & -\frac12 \\ 1 & 0 \end{pmatrix}$ và $X_1 = \begin{pmatrix} 0 & -\frac54 \\ 1 & 0 \end{pmatrix}$. Tương tự $X_2 = \begin{pmatrix} 0 & -\frac{41}{40} \\ 1 & 0 \end{pmatrix}$.
2. Nghịch đảo của $\begin{pmatrix} 0 & -s \\ 1 & 0 \end{pmatrix}$ là $\begin{pmatrix} 0 & 1 \\ -1/s & 0 \end{pmatrix}$, và chuyển vị liên hợp của nó là $\begin{pmatrix} 0 & -1/s \\ 1 & 0 \end{pmatrix}$. Lấy trung bình cho quy tắc trên.
3. Sáu bước. Các giá trị $s_k - 1$ là $0.25$, $0.025$, $3.0 \cdot 10^{-4}$, $4.6 \cdot 10^{-8}$ và $1.1 \cdot 10^{-15}$, và bước thứ sáu không thay đổi gì. Kết quả là $U = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $P = \operatorname{diag}(1, 2)$, như trong @exr:spec-polar-2.
:::

::: hint exr:spec-normal-poly
1. $p(T)^* = \overline{p}(T^*)$, trong đó $\overline{p}$ có các hệ số liên hợp. Vì $T$ và $T^*$ giao hoán, $p(T)$ và $\overline{p}(T^*)$ cũng vậy.
2. Cho $\lambda_1, \dots, \lambda_m$ là các trị riêng phân biệt. Phép nội suy Lagrange cho $q$ với $q(\lambda_j) = \overline{\lambda_j}$. Khi đó $q(T) = \sum_j q(\lambda_j)P_j = \sum_j \overline{\lambda_j}P_j = T^*$, vì mỗi $P_j$ tự liên hợp.
3. Nếu $ST = TS$ thì $S$ giao hoán với $q(T) = T^*$.
:::

::: hint exr:spec-schur-inequality
Viết $A = QTQ^*$ với $T$ tam giác trên. Chuẩn Frobenius không đổi khi nhân với các ma trận unita, nên @eq:spec-schur-norm cho bất đẳng thức. Dấu bằng xảy ra khi và chỉ khi $T$ chéo. Nếu $T$ chéo thì $A$ chuẩn tắc. Nếu $A$ chuẩn tắc thì $T$ chuẩn tắc và tam giác, nên nó chéo theo @lem:spec-triangular-normal.
:::

::: hint exr:spec-polar-unique
1. $\sqrt{T^*T} = T$, và cả $U = I$ lẫn $U = \operatorname{diag}(1, -1)$ đều thỏa mãn.
2. Áp dụng @thm:spec-polar cho $T^*$, được $T^* = V\sqrt{TT^*}$, rồi lấy toán tử liên hợp.
3. Nếu $UP = PU$ thì $TT^* = UP^2U^* = P^2 = T^*T$. Ngược lại, nếu $T$ chuẩn tắc thì $P^2 = UP^2U^*$. Toán tử $UPU^*$ dương và bình phương của nó là $UP^2U^*$, nên $UPU^* = P$ theo tính duy nhất trong @thm:spec-square-root.
:::

::: hint exr:spec-go-normal
1. $A = \operatorname{diag}(1, 2)$ và $B = \operatorname{diag}(1, 0)$, nên $H = \operatorname{diag}(1 + c, 2)$. Nó có một trị riêng lặp khi $c = 1$.
2. Với $c = 1$ ma trận $QHQ^*$ là $2I$. Phương pháp Jacobi thấy một ma trận chéo và trả về $U = I$. Khi đó các số $\langle u_k, T'u_k \rangle$ là các phần tử đường chéo của $T'$, không phải các trị riêng của nó, và $U^*T'U$ không chéo. Ví dụ, $Q = \frac{1}{\sqrt5}\begin{pmatrix} 1 & 2i \\ 2i & 1 \end{pmatrix}$ cho các giá trị sai $1.8 + 0.2i$ và $1.2 + 0.8i$.
3. Với một $c$ cố định, lấy hai trị riêng với $a_k + cb_k = a_l + cb_l$. Với một ma trận chuẩn tắc ngẫu nhiên, các trị riêng thỏa phương trình này với xác suất 0.
:::

::: hint exr:spec-numerical-range-normal
1. Trong một dạng Schur $Q^*TQ = \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ chuẩn Frobenius giống như của $T$.
2. Hình elip là đoạn thẳng khi và chỉ khi $c = 0$, và $c = 0$ khi và chỉ khi $T$ chuẩn tắc, theo @lem:spec-triangular-normal.
3. Cả hai tiêu điểm đều là 0 và trục nhỏ bằng 2, nên $W(T)$ là hình tròn đóng bán kính 1 tâm 0. Đây là con đường của Toeplitz [@toeplitz1918].
:::

::: hint exr:spec-newton-converges
1. $\frac12(s + 1/s) - 1 = (s^2 - 2s + 1)/(2s)$.
2. Viết $T = W\Sigma V^*$. Khi đó $X_k = W\Sigma_kV^*$ và $X_k - U = W(\Sigma_k - I)V^*$. Áp dụng phần 1 cho mỗi giá trị kỳ dị, và dùng $\lVert X_k^{-1} \rVert_2 = 1/\min s$.
3. Một $\sigma_n$ nhỏ cho bước đầu tiên gần $1/(2\sigma_n)$, và các bước sau chỉ chia đôi các giá trị kỳ dị lớn. Việc này tốn khoảng $\log_2(1/\sigma_n)$ bước. Với $\mu_k$, các số $\mu_k\sigma_1$ và $\mu_k\sigma_n$ có tích bằng 1, nên chúng đi tới cùng một giá trị sau một bước. Higham chỉ ra rằng phương pháp có chuẩn hóa chỉ cần ít bước [@higham1986].
:::
