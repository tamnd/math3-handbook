---
title: Lời giải
source: content/C3-numerical-linear-algebra/01-norms-conditioning/solutions.md
source_hash: "1f8b510e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cond-opening
1. Với $\delta = 1$, $\kappa_\infty(A) = (2 + 1)^2/1 = 9$. Vế phải $b = (2, 3)$ cho $x = (1, 1)$, và $b = (2, 4)$ cho $x = (0, 2)$.
2. $(2 + \delta)^2 \le 10 \delta$ nghĩa là $\delta^2 - 6\delta + 4 \le 0$, nên $3 - \sqrt5 \le \delta \le 3 + \sqrt5$, khoảng $0.76 \le \delta \le 5.24$.
3. Dữ liệu được lưu có sai số tương đối tới $u \approx 1.1 \cdot 10^{-16}$, và $\kappa_\infty(A) u \approx 1.1 \cdot 10^{-4}$. Vậy một phương pháp có thể hứa khoảng 4 chữ số đúng, và không phương pháp nào có thể hứa nhiều hơn.
:::

::: answer chk:cond-vector-norms
1. $\lVert x \rVert_1 = 5$, $\lVert x \rVert_2 = 3$, $\lVert x \rVert_4 = 33^{1/4} \approx 2.397$ và $\lVert x \rVert_\infty = 2$.
2. Với chuẩn 1, $y = (1, -1, 1)$: $\lVert y \rVert_\infty = 1$ và $y^{\mathsf T} x = 5$. Với chuẩn $\infty$, $y = (0, -1, 0)$ hoặc $y = (0, 0, 1)$, hoặc bất kỳ $(0, -t, 1 - t)$ nào với $0 \le t \le 1$: $\lVert y \rVert_1 = 1$ và $y^{\mathsf T} x = 2$.
3. Chuẩn này chỉ phụ thuộc vào $|x_1|$ và $|x_2|$, nên nó là tuyệt đối. Quả cầu đơn vị của nó là hình thoi có các đỉnh $(\pm\frac12, 0)$ và $(0, \pm 1)$, và giá trị lớn nhất của $|y_1 x_1 + y_2 x_2|$ trên nó đạt tại một đỉnh. Vậy chuẩn đối ngẫu là $\max(|y_1|/2, |y_2|)$.
:::

::: answer chk:cond-matrix-norms
1. $\lVert A \rVert_1 = 4$, $\lVert A \rVert_\infty = 3$ và $\lVert A \rVert_F = \sqrt{14}$. Ma trận $A^{\mathsf T} A$ có các hàng $(4, -2)$ và $(-2, 10)$, nên $\lVert A \rVert_2^2 = 7 + \sqrt{13} \approx 10.6 \le 12$.
2. Theo @lem:cond-rank-one, với đối ngẫu của chuẩn 1 là chuẩn $\infty$, $\lVert ab^{\mathsf T} \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty = 3 \cdot 3 = 9$.
3. $\lVert A \rVert_{S_1} = 7$, $\lVert A \rVert_{S_2} = 5$ và $\lVert A \rVert_{S_\infty} = 4$.
:::

::: answer chk:cond-problems
1. $A^{-1}$ có các hàng $(-2, 1)$ và $(\frac32, -\frac12)$. Vậy $\lVert A \rVert_1 = 6$, $\lVert A^{-1} \rVert_1 = \frac72$ và $\kappa_1(A) = 21$, bằng $\kappa_\infty(A)$.
2. $\lVert A^{-1} \rVert_\infty = 10^6$. Tại $b = (1, 0)$, $A^{-1} b = (1, 0)$ và số điều kiện là $10^6 \cdot 1/1 = 10^6$. Tại $b = (0, 1)$, $A^{-1} b = (0, 10^6)$ và nó là $10^6 \cdot 1/10^6 = 1$.
3. $\varepsilon \kappa(A) = 10^{-4}$, nên cận thứ hai cho $2 \cdot 10^{-4}/(1 - 10^{-4}) \approx 2.0002 \cdot 10^{-4}$.
:::

::: answer chk:cond-distance
1. Giá trị kỳ dị nhỏ nhất là $0.01$, nên khoảng cách là $0.01$, và $\operatorname{diag}(3, 0)$ là một ma trận suy biến gần nhất.
2. $A^{-1}$ có các hàng $(2, -1)$ và $(-1, 1)$, nên $\lVert A^{-1} \rVert_\infty = 3$ và $\operatorname{dist}_\infty(A) = \frac13$.
3. Không. Khoảng cách tương đối tới một ma trận suy biến là $10^{-20}$, nhỏ hơn rất nhiều so với $u \approx 1.1 \cdot 10^{-16}$. Chỉ việc làm tròn các phần tử đã có thể làm cho ma trận được lưu suy biến hoặc không, nên dữ liệu không quyết định được câu hỏi này.
:::

::: answer chk:cond-componentwise
1. $|A^{-1}| \, |A| = I$, nên $\operatorname{cond}(A) = 1$, trong khi $\kappa_\infty(A) = 10^8$. Một hệ đường chéo được giải với độ chính xác đầy đủ theo từng phần tử.
2. $|A^{-1}| \, |A|$ có các hàng $(5, 8)$ và $(3, 5)$, nên $|A^{-1}| \, |A| \, |x| = (5, 3)$ và $\operatorname{cond}(A, x) = 5$.
3. Các tổng hàng của $|A|$ là 3 và 7, nên $D = \operatorname{diag}(\frac13, \frac17)$. Khi đó $\lVert DA \rVert_\infty = 1$, và $(DA)^{-1} = A^{-1} D^{-1}$ có các hàng $(-6, 7)$ và $(\frac92, -\frac72)$, với $\lVert (DA)^{-1} \rVert_\infty = 13$.
:::

::: answer chk:cond-pictures
1. $x = H_2^{-1}(1, 0) = (4, -6)$ và $x = H_2^{-1}(1, 1) = (-2, 6)$.
2. $\kappa_\infty(H_8) u \approx 3.8 \cdot 10^{-6}$, nên quy tắc kinh nghiệm hứa khoảng 5 chữ số đúng. Phép thử `TestHilbertSolve` của gói `norms` tìm được sai số $4.2 \cdot 10^{-7}$, tốt hơn một chút.
3. $V$ có các hàng $(1, 0)$ và $(1, 1)$, và $V^{-1}$ có các hàng $(1, 0)$ và $(-1, 1)$. Vậy $\kappa_\infty(V) = 2 \cdot 2 = 4$.
:::

## Bài tập

::: solution exr:cond-norms-by-hand
1. $\lVert x \rVert_1 = 11$, $\lVert x \rVert_2 = \sqrt{49} = 7$ và $\lVert x \rVert_\infty = 6$.
2. Với chuẩn 1, $y = (1, -1, 1)$, với $\lVert y \rVert_\infty = 1$ và $y^{\mathsf T} x = 11$. Với chuẩn 2, $y = x/7$, với $y^{\mathsf T} x = 49/7 = 7$. Với chuẩn $\infty$, $y = (0, -1, 0)$, với $\lVert y \rVert_1 = 1$ và $y^{\mathsf T} x = 6$.
3. Với chuẩn 1, $y^{\mathsf T} x = \sum_i y_i x_i = \sum_i |x_i|$ với $|y_i| \le 1$ buộc $y_i = \operatorname{sign} x_i$ tại mọi chỗ $x_i \ne 0$, và ở đây không phần tử nào bằng 0. Với chuẩn $\infty$, $|y^{\mathsf T} x| \le 6 \sum_i |y_i|$, với đẳng thức chỉ khi $y$ bằng không tại các chỗ $|x_i| < 6$, nên $y = (0, -1, 0)$. Với chuẩn 2, đẳng thức trong bất đẳng thức Cauchy-Schwarz buộc $y$ là một bội của $x$. Với $x = (0, -6, 3)$, mọi $y = (s, -1, 1)$ với $|s| \le 1$ là một vectơ đối ngẫu theo chuẩn 1. Với $x = (2, -6, 6)$, mọi $y = (0, -t, 1 - t)$ với $0 \le t \le 1$ là một vectơ đối ngẫu theo chuẩn $\infty$.
:::

::: solution exr:cond-kappa-by-hand
1. $\det A = 1$ và $A^{-1}$ có các hàng $(1, -1)$ và $(-1, 2)$. Cả bốn chuẩn $\lVert A \rVert_1$, $\lVert A \rVert_\infty$, $\lVert A^{-1} \rVert_1$ và $\lVert A^{-1} \rVert_\infty$ đều bằng 3, nên $\kappa_1(A) = \kappa_\infty(A) = 9$.
2. Các trị riêng là các nghiệm của $\lambda^2 - 3\lambda + 1$, tức là $(3 \pm \sqrt5)/2$. Với một ma trận đối xứng xác định dương, chúng là các giá trị kỳ dị, nên $\kappa_2(A) = (3 + \sqrt5)/(3 - \sqrt5) = (3 + \sqrt5)^2/4 = (7 + 3\sqrt5)/2 \approx 6.854$.
3. @eq:cond-two-norm-bound cho $\lVert A \rVert_2 \le \sqrt{3 \cdot 3} = 3$ và điều tương tự cho $A^{-1}$, nên $\kappa_2(A) \le 9 = \kappa_\infty(A)$. Phép thử `TestExerciseNumbers` kiểm tra các số này.
:::

::: solution exr:cond-skeel-by-hand
1. $|A^{-1}| \, |A|$ có các hàng $(3, 2)$ và $(4, 3)$, nên $\operatorname{cond}(A) = 7 < 9 = \kappa_\infty(A)$.
2. Với $x = (1, 0)$, $|A^{-1}| \, |A| \, |x| = (3, 4)$ và $\operatorname{cond}(A, x) = 4$. Với $x = (1, -1)$, $|x| = (1, 1)$ cho $(5, 7)$ và $\operatorname{cond}(A, x) = 7$.
3. Các tổng hàng của $|A|$ là 3 và 2, nên $D = \operatorname{diag}(\frac13, \frac12)$. Khi đó $DA$ có các hàng $(\frac23, \frac13)$ và $(\frac12, \frac12)$, với $\lVert DA \rVert_\infty = 1$, và $(DA)^{-1} = A^{-1} D^{-1}$ có các hàng $(3, -2)$ và $(-3, 4)$, với chuẩn 7.
:::

::: solution exr:cond-distance-by-hand
1. $\lVert A^{-1} \rVert_\infty = 3$, nên $\operatorname{dist}(A) = \frac13$.
2. Lấy $w = (-1, 1)$, với $\lVert w \rVert_\infty = 1$. Khi đó $x = A^{-1} w = (-2, 3)$ có $\lVert x \rVert_\infty = 3 = \lVert A^{-1} \rVert_\infty$. Một vectơ đối ngẫu của $x$ là $y = (0, 1)$. Vậy $\Delta A = -w y^{\mathsf T}/3$ có các hàng $(0, \frac13)$ và $(0, -\frac13)$, và $A + \Delta A$ có các hàng $(2, \frac43)$ và $(1, \frac23)$. Định thức của nó là $\frac43 - \frac43 = 0$, và $(A + \Delta A) x = 0$.
3. Theo chuẩn 2, khoảng cách là giá trị kỳ dị nhỏ nhất $(3 - \sqrt5)/2 \approx 0.382$. Nó lớn hơn $\frac13$ một chút, và theo @eq:cond-two-norm-bound hai khoảng cách khác nhau nhiều nhất một hệ số $\sqrt2$.
:::

::: solution exr:cond-norm-equivalence
1. $\lVert x \rVert_1^2 = \sum_{i, j} |x_i| \, |x_j| \ge \sum_i |x_i|^2 = \lVert x \rVert_2^2$, với đẳng thức khi nhiều nhất một phần tử khác 0. Theo bất đẳng thức Cauchy-Schwarz, $\sum_i 1 \cdot |x_i| \le \sqrt n \, \lVert x \rVert_2$, với đẳng thức khi mọi $|x_i|$ bằng nhau.
2. $\lVert Ax \rVert_1 \le \sqrt n \, \lVert Ax \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \lVert x \rVert_2 \le \sqrt n \, \lVert A \rVert_2 \lVert x \rVert_1$ cho cận trên. $\lVert Ax \rVert_2 \le \lVert Ax \rVert_1 \le \lVert A \rVert_1 \lVert x \rVert_1 \le \sqrt n \, \lVert A \rVert_1 \lVert x \rVert_2$ cho cận dưới.
3. Áp dụng phần 2 cho $A$ và cho $A^{-1}$ rồi nhân lại: $\kappa_2(A)/n \le \kappa_1(A) \le n \kappa_2(A)$. @eq:cond-two-norm-bound với $m = n$ cho $\kappa_\infty(A)/n \le \kappa_2(A) \le n \kappa_\infty(A)$ theo cùng cách. Gộp lại, $\kappa_1(A)$ và $\kappa_\infty(A)$ khác nhau nhiều nhất một hệ số $n^2$.
:::

::: solution exr:cond-weighted-dual
1. $\lVert Wx \rVert_p = 0$ cho $Wx = 0$, nên $x = 0$, vì $W$ khả nghịch. Tính thuần nhất và bất đẳng thức tam giác đến từ các tính chất đó của chuẩn $p$, vì $W$ tuyến tính.
2. $|y^* x| = |(W^{-*} y)^* (Wx)| \le \lVert W^{-*} y \rVert_q \lVert Wx \rVert_p$ theo @thm:cond-holder, nên $\lVert y \rVert_{W, D} \le \lVert W^{-*} y \rVert_q$. Định lý với $p$ và $q$ đổi chỗ cho một vectơ $z \ne 0$ với $|(W^{-*} y)^* z| = \lVert W^{-*} y \rVert_q \lVert z \rVert_p$, và $x = W^{-1} z$ đạt cận này.
3. Chuẩn này là $\lVert Wx \rVert_\infty$ với $W$ là ma trận có các hàng $(1, 1)$ và $(1, -1)$. Vì $W^{\mathsf T} = W$ và $W^2 = 2I$, $W^{-*} = W/2$, và chuẩn đối ngẫu là $(|y_1 + y_2| + |y_1 - y_2|)/2 = \max(|y_1|, |y_2|)$. Điều này dễ hiểu, vì $\max(|x_1 + x_2|, |x_1 - x_2|) = |x_1| + |x_2|$: chuẩn này là chuẩn 1, và đối ngẫu của nó là chuẩn $\infty$.
:::

::: solution exr:cond-dual-one-inf
1. $|y^* x| \le \sum_i |y_i| \, |x_i| \le \max_i |y_i| \, \lVert x \rVert_1$, nên chuẩn đối ngẫu không quá $\lVert y \rVert_\infty$. Nếu $|y_k|$ là lớn nhất thì $x = e_k$ cho $|y^* x| = |y_k|$ và $\lVert x \rVert_1 = 1$.
2. $|y^* x| \le \lVert x \rVert_\infty \sum_i |y_i|$. Vectơ với $x_i = y_i/|y_i|$, và $x_i = 0$ tại các chỗ $y_i = 0$, có $\lVert x \rVert_\infty = 1$ khi $y \ne 0$ và $y^* x = \sum_i \bar y_i y_i/|y_i| = \lVert y \rVert_1$.
3. Lấy chuẩn 1 trên cả hai không gian trong @lem:cond-rank-one. Theo phần 1, đối ngẫu của chuẩn 1 là chuẩn $\infty$, nên $\lVert ab^* \rVert_1 = \lVert a \rVert_1 \lVert b \rVert_\infty$.
:::

::: solution exr:cond-frobenius
1. Mọi chuẩn toán tử có $\lVert I \rVert = \max_{x \ne 0} \lVert x \rVert/\lVert x \rVert = 1$, trong khi $\lVert I \rVert_F = \sqrt n > 1$ với $n \ge 2$.
2. Theo bất đẳng thức Cauchy-Schwarz, $|(AB)_{ij}|^2 = |\sum_k a_{ik} b_{kj}|^2 \le \sum_k |a_{ik}|^2 \sum_k |b_{kj}|^2$. Lấy tổng theo $i$ và $j$: $\lVert AB \rVert_F^2 \le \lVert A \rVert_F^2 \lVert B \rVert_F^2$.
3. Cho $b_j$ là các cột của $B$. Khi đó $\lVert AB \rVert_F^2 = \sum_j \lVert A b_j \rVert_2^2 \le \lVert A \rVert_2^2 \sum_j \lVert b_j \rVert_2^2 = \lVert A \rVert_2^2 \lVert B \rVert_F^2$. Vì $\lVert A \rVert_2 \le \lVert A \rVert_F$ theo @eq:cond-two-frobenius, cận này sắc hơn phần 2.
:::

::: solution exr:cond-kappa-two
1. $\lVert A \rVert_2 = \sigma_1$ theo @thm:norm-sigma. Từ $A = U \Sigma V^*$, $A^{-1} = V \Sigma^{-1} U^*$ có các giá trị kỳ dị $1/\sigma_i$, nên $\lVert A^{-1} \rVert_2 = 1/\sigma_n$. Ma trận $UAV$ có cùng các giá trị kỳ dị với $A$.
2. $A^* A = V \Sigma^2 V^*$ là một SVD với các giá trị kỳ dị $\sigma_i^2$, nên $\kappa_2(A^* A) = \sigma_1^2/\sigma_n^2$.
3. $\sigma_1^2$ và $\sigma_2^2$ là các nghiệm của $t^2 - 30t + 4$, tức là $15 \pm \sqrt{221}$. Vậy $\sigma_1 \approx 5.4650$, $\sigma_2 \approx 0.36597$, $\kappa_2(A) \approx 14.933$ và $\kappa_2(A^* A) = (15 + \sqrt{221})^2/4 \approx 222.996$. Phép thử `TestExerciseNumbers` kiểm tra chúng.
:::

::: solution exr:cond-schatten-two
1. $\sum_i \sigma_i^2 = \operatorname{tr}(A^* A) = \lVert A \rVert_F^2$ cho trường hợp $p = 2$. $\lVert A \rVert_{S_\infty} = \sigma_1 = \lVert A \rVert_2$ theo @thm:norm-sigma. Chuẩn Ky Fan $\nu$ cộng mọi giá trị kỳ dị, như $\lVert A \rVert_{S_1}$.
2. $(\sigma_1 + \sigma_2)^2 = \sigma_1^2 + \sigma_2^2 + 2 \sigma_1 \sigma_2$, và $\sigma_1 \sigma_2 = |\det \Sigma| = |\det A|$, vì $|\det U| = |\det V| = 1$.
3. $\lVert A \rVert_F^2 = 30$ và $|\det A| = 2$, nên $\lVert A \rVert_{S_1} = \sqrt{34} \approx 5.831$, $\lVert A \rVert_{S_2} = \sqrt{30} \approx 5.477$ và $\lVert A \rVert_{S_\infty} \approx 5.465$. Thứ tự này đúng, như trong @fig:cond-schatten.
:::

::: solution exr:cond-column-scaling
1. $(A D_t)^{-1} = D_t^{-1} A^{-1}$, nên $|(A D_t)^{-1}| \, |A D_t| = D_t^{-1} M D_t$ với $M = |A^{-1}| \, |A|$, ma trận có các hàng $(3, 2)$ và $(4, 3)$ của @exr:cond-skeel-by-hand. Các hàng của $D_t^{-1} M D_t$ là $(3, 2t)$ và $(4/t, 3)$, với các tổng $3 + 2t$ và $3 + 4/t$.
2. Tổng thứ nhất dần tới vô cùng khi $t \to \infty$ và tổng thứ hai khi $t \to 0$. Tổng thứ nhất tăng và tổng thứ hai giảm, nên tổng lớn hơn trong hai tổng là nhỏ nhất tại chỗ chúng bằng nhau, tại $2t = 4/t$, tức là $t = \sqrt2$, với giá trị $3 + 2\sqrt2$.
3. Với $x = D_t z$, hệ $A D_t z = b$ có nghiệm $z = D_t^{-1} x$, là vectơ $x$ theo các đơn vị mới. Khi đó $\operatorname{cond}(A D_t, z)$ là $\lVert D_t^{-1} |A^{-1}| \, |A| \, |x| \rVert_\infty / \lVert D_t^{-1} x \rVert_\infty$, một cận cho sai số được đo với các trọng số của các đơn vị mới. Phép thử `TestExerciseNumbers` kiểm tra công thức của phần 1.
:::

::: solution exr:cond-residual
1. $A(\hat x - x) = -r$, nên $\lVert \hat x - x \rVert \le \lVert A^{-1} \rVert \, \lVert r \rVert$. Chia cho $\lVert x \rVert \ge \lVert b \rVert / \lVert A \rVert$.
2. $A \hat x = (2, 2)$, nên $r = (0, \delta)$ và $\lVert r \rVert_\infty / \lVert b \rVert_\infty = \delta/(2 + \delta)$. Nghiệm là $x = (1, 1)$, nên sai số tương đối là $\lVert (1, -1) \rVert_\infty / 1 = 1$. Cận của phần 1 là $\kappa_\infty(A) \delta/(2 + \delta) = 2 + \delta$, nên ở đây nó gần như sắc.
3. Một phần dư nhỏ nói rằng $\hat x$ giải một bài toán gần đó: nó đo một sai số ngược, như Chương 2 làm rõ. Sai số của $\hat x$ vẫn có thể lớn hơn $\kappa(A)$ lần.
:::

::: solution exr:cond-dual-operator
1. Theo @eq:cond-dual-holder, $|y^* A x| \le \lVert y \rVert_D \lVert Ax \rVert \le \lVert y \rVert_D \lVert A \rVert \, \lVert x \rVert$.
2. Phần 1 cho chiều $\le$. Chọn một vectơ đơn vị $x$ với $\lVert Ax \rVert = \lVert A \rVert$. Nếu $A \ne 0$, một vectơ đối ngẫu $y$ của $Ax$ tồn tại theo @prop:cond-dual-dual, với $\lVert y \rVert_D = 1$ và $y^* A x = \lVert Ax \rVert = \lVert A \rVert$.
3. Theo @def:cond-dual-norm, $\lVert A^* y \rVert_D = \max_{\lVert x \rVert = 1} |(A^* y)^* x| = \max_{\lVert x \rVert = 1} |y^* A x|$. Giá trị lớn nhất trên $\lVert y \rVert_D = 1$ là $\lVert A \rVert$ theo phần 2. Với chuẩn $\infty$ trên cả hai không gian, các chuẩn đối ngẫu là các chuẩn 1 theo @exr:cond-dual-one-inf, và điều này nói rằng $\lVert A^* \rVert_1 = \lVert A \rVert_\infty$.
:::

::: solution exr:cond-unitarily-bounds
1. Viết $A = U \Sigma V^*$. Khi đó $\lVert A \rVert = \lVert \Sigma \rVert$, và $g(s) = \lVert \operatorname{diag}(s) \rVert$, với ma trận $m \times n$ có đường chéo $s \in F^\nu$, là một chuẩn trên $F^\nu$. Một ma trận đường chéo unita với các phần tử $s_i/|s_i|$ đưa $\operatorname{diag}(s)$ về $\operatorname{diag}(|s|)$, nên $g$ là tuyệt đối. Một phép hoán vị các hàng cùng với cùng phép hoán vị đó trên các cột hoán vị đường chéo, nên $g$ đối xứng.
2. Theo @prop:cond-absolute-monotone, $g$ là đơn điệu. Vì $|\sigma_1 e_1| \le |\sigma|$ theo từng phần tử, $\lVert A \rVert = g(\sigma) \ge g(\sigma_1 e_1) = \sigma_1 \lVert E_{11} \rVert = \sigma_1$.
3. $\Sigma = \sum_i \sigma_i E_{ii}$, và $\lVert E_{ii} \rVert = \lVert E_{11} \rVert = 1$ theo phần 1. Bất đẳng thức tam giác cho $\lVert A \rVert \le \sum_i \sigma_i$.
:::

::: solution exr:cond-p-monotone
1. Cho $\lVert x \rVert_p = 1$. Khi đó $|x_i| \le 1$, nên $|x_i|^r \le |x_i|^p$ và $\sum_i |x_i|^r \le 1$, tức là $\lVert x \rVert_r \le 1$. Trường hợp $r = \infty$ là $\max_i |x_i| \le 1$. Tính thuần nhất cho trường hợp tổng quát.
2. Cho $r < \infty$ và $s = r/p$, với số mũ liên hợp $s'$, trong đó $1/s' = 1 - p/r$. @thm:cond-holder cho $\sum_i |x_i|^p \cdot 1 \le (\sum_i |x_i|^r)^{p/r} n^{1 - p/r}$. Lấy lũy thừa $1/p$. Với $r = \infty$, cận $\lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$ là trực tiếp.
3. Các phần 1 và 2 cho $\lVert x \rVert_\infty \le \lVert x \rVert_p \le n^{1/p} \lVert x \rVert_\infty$, và $n^{1/p} \to 1$. Theo phần 1, quả cầu đơn vị của chuẩn $p$ nằm trong quả cầu đơn vị của chuẩn $r$, nên các quả cầu của @fig:cond-unit-balls lớn dần theo $p$ về phía hình vuông.
:::

::: solution exr:cond-componentwise-sharp
1. $|D_1| \le I$ và $|D_2| \le I$, nên $|\Delta A| \le \varepsilon |D_1| \, |A| \, |D_2| \le \varepsilon |A|$.
2. $(A + \Delta A)(x + \Delta x) = b$ cho $\Delta x = -(A + \Delta A)^{-1} \Delta A \, x = -A^{-1} \Delta A \, x + O(\varepsilon^2)$, theo @lem:man-near-invertible. Phần tử $i$ của $-A^{-1} \Delta A \, x$ là $\varepsilon \sum_j \xi_{ij} \operatorname{sign} \xi_{ij} \sum_k |a_{jk}| \operatorname{sign} x_k \, x_k = \varepsilon \sum_j |\xi_{ij}| \sum_k |a_{jk}| \, |x_k|$.
3. $\lVert \Delta x \rVert_\infty \ge |\Delta x_i| = \varepsilon \lVert\, |A^{-1}| \, |A| \, |x| \,\rVert_\infty - O(\varepsilon^2)$. Chia cho $\lVert x \rVert_\infty$. Vậy @eq:cond-componentwise-bound sắc tới hệ số 2, hệ số này đến từ $\Delta b$.
:::

::: solution exr:cond-dual-unique
1. Hàm lôgarit lõm ngặt, nên bất đẳng thức trong chứng minh của @thm:cond-holder là ngặt trừ khi $a^p = b^q$.
2. Cho $y$ là một vectơ đối ngẫu, nên $y^* x = \lVert x \rVert_p$ và $\lVert y \rVert_q = 1$. Đẳng thức trong bất đẳng thức thứ nhất của @eq:cond-holder buộc $\bar y_i x_i \ge 0$ với mọi $i$, và đẳng thức trong bất đẳng thức thứ hai buộc $|y_i|^q = |x_i|^p/\lVert x \rVert_p^p$ với mọi $i$, theo phần 1. Vì $p/q = p - 1$, điều này cho $y_i = x_i |x_i|^{p - 2}/\lVert x \rVert_p^{p - 1}$, với $y_i = 0$ tại các chỗ $x_i = 0$.
3. Với $x = (1, 1)$ theo chuẩn $\infty$, $y_1 + y_2 = 1$ và $|y_1| + |y_2| = 1$ cho $y = (t, 1 - t)$ với $0 \le t \le 1$. Với $x = (1, 0)$ theo chuẩn 1, $y = (1, s)$ với $|s| \le 1$. Cả hai điểm đều là đỉnh của quả cầu đơn vị tương ứng, và mọi đường thẳng qua một đỉnh mà không cắt quả cầu cho một vectơ đối ngẫu.
:::

::: solution exr:cond-trace-inequality
Viết $A = U \Sigma_A V^*$ và $B = X \Sigma_B Y^*$, thêm các số không để mọi ma trận đều vuông. Khi đó $\operatorname{tr}(A^* B) = \operatorname{tr}(\Sigma_A W \Sigma_B Z)$ với các ma trận unita $W = U^* X$ và $Z = Y^* V$, nên
$$ |\operatorname{tr}(A^* B)| \le \sum_{i, j} \sigma_i(A) \sigma_j(B) \, |w_{ij}| \, |z_{ji}| \le \sum_{i, j} \sigma_i(A) \sigma_j(B) \, \tfrac12 \big( |w_{ij}|^2 + |z_{ji}|^2 \big) . $$
Các ma trận có các phần tử $|w_{ij}|^2$ và $|z_{ji}|^2$ là ngẫu nhiên kép. Theo định lý Birkhoff, một hàm tuyến tính trên các ma trận ngẫu nhiên kép đạt giá trị lớn nhất tại một ma trận hoán vị. Trong các phép hoán vị, phép đồng nhất cho tổng lớn nhất, vì cả hai dãy giá trị kỳ dị đều giảm. Điều này cho @eq:cond-trace-inequality [@hornjohnson2013]. Với bất đẳng thức tam giác, bất đẳng thức vết và @thm:cond-holder cho $\lVert A \rVert_{S_p} = \max \{ |\operatorname{tr}(A^* B)| : \lVert B \rVert_{S_q} \le 1 \}$, trong đó $B = U \operatorname{diag}(z) V^*$ với $z$ là một vectơ đối ngẫu của các giá trị kỳ dị đạt giá trị lớn nhất. Giá trị lớn nhất của các hàm thỏa bất đẳng thức tam giác cũng thỏa nó.
:::

::: solution exr:cond-turing
1. $\lVert A \rVert_2 \le \lVert A \rVert_F \le \sqrt n \lVert A \rVert_2$, và điều tương tự cho $B$, cho $\kappa_2(A) \le \lVert A \rVert_F \lVert B \rVert_F \le n \kappa_2(A)$, nên $\kappa_2(A)/n \le N \le \kappa_2(A)$. Ngoài ra $\max |a_{ij}| \le \lVert A \rVert_2 \le \lVert A \rVert_F \le n \max |a_{ij}|$, điều này cho $\kappa_2(A)/n \le M \le n \kappa_2(A)$.
2. $\lVert H_2 \rVert_F = \sqrt{58}/6 \approx 1.269$ và $\lVert H_2^{-1} \rVert_F = \sqrt{232} \approx 15.23$, nên $N \approx 9.667$, lớn hơn $\kappa_2(H_2)/2 \approx 9.64$ một chút. $M = 2 \cdot 1 \cdot 12 = 24$. Phép thử `TestExerciseNumbers` kiểm tra ba số này.
3. $n = \operatorname{tr}(AB) \le \lVert A \rVert_F \lVert B \rVert_F$ theo bất đẳng thức Cauchy-Schwarz, nên $N \ge 1$, và $N = 1$ với $I$. Mỗi phần tử đường chéo của $AB = I$ là $1 = \sum_k a_{ik} b_{ki} \le n \max |a_{ij}| \max |b_{ij}|$, nên $M \ge 1$. Turing dùng các số này để chặn sai số của phép khử, và bài báo của ông là nguồn sớm nhất được biết đến của tên gọi “condition number” (số điều kiện) [@turing1948].
:::

::: solution exr:cond-hilbert-compute
Phép thử `TestHilbertSolve` của gói `norms` làm phần 1. Phần dư tương đối nằm dưới $3 \cdot 10^{-16}$ với mọi $n$. Sai số là $4.2 \cdot 10^{-7}$ với $n = 8$, $3.2 \cdot 10^{-4}$ với $n = 10$, $0.36$ với $n = 12$ và $4.2$ với $n = 13$, và nó nằm dưới $u \kappa_\infty(H_n)$. Với phần 2, `TestHilbertDouble` cho các sai số tương đối $9.2 \cdot 10^{-14}$ với $n = 4$, $1.0 \cdot 10^{-4}$ với $n = 10$ và $6.9 \cdot 10^{-2}$ với $n = 12$. Với phần 3, LU với chọn trụ một phần là ổn định ngược trong thực hành, như Chương 3 giải thích, nên phần dư có cỡ $u$ với mọi $n$. Theo @thm:cond-perturbation, khi đó sai số có thể lớn hơn tới $\kappa_\infty(H_n)$ lần. Từ $n = 12$ trở đi, không chữ số nào của $\hat x$ đúng.
:::

::: solution exr:cond-lean-hilbert
```lean
import Mathlib

open Matrix

def H₂ : Matrix (Fin 2) (Fin 2) ℚ := !![1, 1/2; 1/2, 1/3]

def K₂ : Matrix (Fin 2) (Fin 2) ℚ := !![4, -6; -6, 12]

theorem K₂_mul_H₂ : K₂ * H₂ = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [K₂, H₂, Matrix.mul_apply, Fin.sum_univ_two] <;> norm_num

theorem inv_H₂ : H₂⁻¹ = K₂ := Matrix.inv_eq_left_inv K₂_mul_H₂

theorem kappa_inf_H₂ :
    max (|(1 : ℚ)| + |1/2|) (|(1/2 : ℚ)| + |1/3|) * max (|(4 : ℚ)| + |-6|) (|(-6 : ℚ)| + |12|) = 27 := by
  norm_num [abs_of_pos]
```
Chứng minh thứ nhất kiểm tra bốn phần tử của $K_2 H_2$. Với một ma trận vuông, một nghịch đảo trái là nghịch đảo, và `Matrix.inv_eq_left_inv` biến $K_2 H_2 = I$ thành $H_2^{-1} = K_2$. Phát biểu cuối là $\frac32 \cdot 18 = 27$, và `norm_num` tính nó.
:::
