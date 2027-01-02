---
title: Lời giải
source: content/A17-matrix-analysis/01-unitary-similarity/solutions.md
source_hash: "b427fca9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:usim-opening
1. Ma trận thứ hai là chuyển vị của ma trận thứ nhất. Với ma trận hoán vị $U = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, là ma trận unita và bằng $U^*$, ta được $U^*\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}U = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$.
2. Chúng đồng dạng: với $S = \operatorname{diag}(2, 1)$, $S\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}S^{-1} = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$. Chúng không đồng dạng unita, vì $\operatorname{tr} A^*A$ bằng $1$ với ma trận thứ nhất và bằng $4$ với ma trận thứ hai (@eq:usim-frobenius-invariant).
3. Cho $B = U^*AU$ là ma trận Hermite. Khi đó $A = UBU^*$, và $A^* = UB^*U^* = UBU^* = A$.
:::

::: answer chk:usim-schur-inequality
1. Ma trận thứ nhất là dạng Schur của chính nó, nên $\operatorname{dep}(A) = 3$. Ma trận thứ hai có $A^*A = AA^* = 2I$, nên nó chuẩn tắc và $\operatorname{dep}(A) = 0$. Thật vậy, $\lVert A \rVert_F^2 = 4 = |1 + i|^2 + |1 - i|^2$.
2. Ở đây $\sum_i |\lambda_i|^2 = 1 + 1 + 1 = 3 = \lVert A \rVert_F^2$. Vậy dấu bằng xảy ra, và $A$ chuẩn tắc: $A = U\operatorname{diag}(1, 1, i)U^*$ với $U$ unita.
3. Một ma trận Hermite là chuẩn tắc, nên dấu bằng luôn xảy ra. Khi đó định lý chỉ nói rằng $\sum_i \lambda_i^2 = \operatorname{tr} A^2$, và điều này đúng với mọi ma trận Hermite $A$.
:::

::: answer chk:usim-normal
1. Ta cần $p(1) = 1$, $p(i) = -i$ và $p(-1) = -1$. Với $p(z) = a + bz + cz^2$, điều kiện thứ nhất và thứ ba cho $b = 1$ và $c = -a$, và điều kiện thứ hai cho $a = -i$. Vậy $p(z) = -i + z + iz^2$.
2. $A + A^* = 2I$ giao hoán với mọi ma trận, nên $A$ chuẩn tắc.
3. Viết $A = VDV^*$ với $D = \operatorname{diag}(\lambda_i)$ và mọi $\lambda_i \ne 0$. Khi đó $A^{-1}A^* = V\operatorname{diag}(\overline{\lambda_i}/\lambda_i)V^*$, và mỗi phần tử trên đường chéo có môđun $1$. Vậy $A^{-1}A^*$ là ma trận unita.
:::

::: answer chk:usim-specht
1. Cả hai đều có các trị riêng $1$ và $3$, nhưng $\operatorname{tr} A^*A$ bằng $1 + 4 + 9 = 14$ với ma trận thứ nhất và bằng $10$ với ma trận thứ hai.
2. Với một ma trận lũy linh $A \in M_2$, $\operatorname{tr} A = \operatorname{tr} A^2 = 0$. Vậy theo @prop:usim-two-by-two, số $\operatorname{tr} A^*A = \lVert A \rVert_F^2$ quyết định lớp. $A$ đồng dạng unita với $\begin{pmatrix} 0 & c \\ 0 & 0 \end{pmatrix}$ với $c = \lVert A \rVert_F$.
3. $A^*A^2A^* = A^*AAA^*$ ứng với từ $ts^2t = tsst$, có độ dài $4$.
:::

::: answer chk:usim-numerical-range
1. Ma trận thứ nhất chuẩn tắc, nên $W(A)$ là đoạn $[-2, 2]$. Ma trận thứ hai là $2N$, nên $W(A) = 2W(N)$ là hình tròn đóng có tâm $0$ và bán kính $1$ (@ex:usim-nilpotent-disc).
2. $H_0 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ có các trị riêng $0$ và $2$, nên phần thực lớn nhất là $2$. Theo @prop:usim-ellipse, cả hai tiêu điểm đều là $1$, $c = (6 - 2)^{1/2} = 2$, và trục lớn là $(0 + 4)^{1/2} = 2$. Vậy $W(A)$ là hình tròn có tâm $1$ và bán kính $1$, và phần thực lớn nhất của nó là $2$.
3. Các phần tử trên đường chéo $a_{ii} = \langle e_i, Ae_i \rangle$ thuộc $W(A)$, và trung bình của chúng là $(\operatorname{tr} A)/n = 0$. Theo @thm:usim-toeplitz-hausdorff, $W(A)$ lồi, nên $0 \in W(A)$.
:::

::: answer chk:usim-zero-trace
1. Mọi trị riêng của $N$ đều bằng $0$, nên $\operatorname{tr} N = 0$ và $\operatorname{tr}(I + N) = n \ne 0$. Một hoán tử có vết $0$.
2. $x = \tfrac{1}{\sqrt 3}(1, 1, 1)$ cho $\langle x, Ax \rangle = \tfrac13(1 + 2 - 3) = 0$.
3. Chứng minh chia cho $d_i - d_j$ với $i \ne j$. Nếu $d_i = d_j$ thì phần tử $(i, j)$ của $DY_0 - Y_0D$ bằng $0$ với mọi $Y_0$, và nó không thể bằng $b_{ij} \ne 0$.
:::

::: answer chk:usim-numerical-radius
1. $A$ chuẩn tắc, nên $W(A)$ là tam giác có các đỉnh $1$, $-2$ và $i$, và $w(A) = \rho(A) = 2$.
2. Theo lời giải của @chk:usim-numerical-range, $W(A)$ là hình tròn có tâm $1$ và bán kính $1$, nên $w(A) = 2$. $A^*A = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$ có các trị riêng $3 \pm 2\sqrt 2$, nên $\lVert A \rVert = (3 + 2\sqrt 2)^{1/2} = 1 + \sqrt 2$. Khi đó $\tfrac12(1 + \sqrt 2) \approx 1.21 \le 2 \le 1 + \sqrt 2 \approx 2.41$.
3. $\langle x, A^*x \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$. Vậy $W(A^*)$ là liên hợp phức của $W(A)$, và các điểm của hai tập có cùng môđun.
:::

::: answer chk:usim-dilations
1. Với $A = 0$, $D_A = D_{A^*} = 1$ và $U = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Với $A = 1$, $D_A = D_{A^*} = 0$ và $U = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.
2. Chứng minh của @prop:usim-average với $V = W = I$ và $\Sigma = \tfrac12 I$ cho $U_\pm = \bigl( \tfrac12 \pm \tfrac{\sqrt 3}{2} i \bigr) I$.
3. $p(\tfrac12) = \tfrac14 - \tfrac12 = -\tfrac14$, nên $\lVert p(A) \rVert = \tfrac14$. Trên hình tròn, $|p(z)| = |z|\,|z - 1| \le 2$, với dấu bằng tại $z = -1$. Và $\tfrac14 \le 2$.
:::

## Bài tập

::: solution exr:usim-schur-three
1. $\lVert A \rVert_F^2 = 3$ và $\sum_i |\lambda_i|^2 = 2$, nên $\operatorname{dep}(A) = 1$. Không chuẩn tắc.
2. $\lVert A \rVert_F^2 = 2$, các trị riêng là $\pm 1$, và $\operatorname{dep}(A) = 0$. Chuẩn tắc, vì đây là ma trận Hermite.
3. $\lVert A \rVert_F^2 = 1 + 4 + 9 + 1 + 16 + 1 = 32$ và $\sum_i |\lambda_i|^2 = 3$, nên $\operatorname{dep}(A) = \sqrt{29}$. Không chuẩn tắc.
:::

::: solution exr:usim-range-triangle
$A$ chuẩn tắc, nên theo @prop:usim-range-basic, $W(A)$ là tam giác đóng có các đỉnh $0$, $2$ và $1 + i$. Hàm $|z|$ lồi, nên giá trị lớn nhất của nó trên tam giác đạt tại một đỉnh, và $w(A) = 2$. Điểm $1 = \tfrac12 \cdot 0 + \tfrac12 \cdot 2$ cần các trọng số $|x_i|^2 = \tfrac12, \tfrac12, 0$, nên $x = \tfrac{1}{\sqrt 2}(1, 1, 0)$ thỏa mãn.
:::

::: solution exr:usim-reverse
Cả hai ma trận đều có vết $4$. Ngoài ra $\operatorname{tr} A^2 = 1 + 9 = 10$ với cả hai, vì các bình phương là ma trận tam giác với các đường chéo $1, 9$ và $9, 1$. Và $\operatorname{tr} A^*A = 1 + 4 + 9 = 14$ với cả hai. Theo @prop:usim-two-by-two, chúng đồng dạng unita.
:::

::: solution exr:usim-halmos-diag
Ở đây $D_A = D_{A^*} = \operatorname{diag}(\tfrac45, \tfrac{12}{13})$, nên
$$ U = \begin{pmatrix} \tfrac35 & 0 & \tfrac45 & 0 \\ 0 & \tfrac{5}{13} & 0 & \tfrac{12}{13} \\ \tfrac45 & 0 & -\tfrac35 & 0 \\ 0 & \tfrac{12}{13} & 0 & -\tfrac{5}{13} \end{pmatrix} . $$
Xếp các tọa độ theo thứ tự $1, 3, 2, 4$. Khi đó $U$ trở thành tổng trực tiếp của $\begin{pmatrix} \frac35 & \frac45 \\ \frac45 & -\frac35 \end{pmatrix}$ và $\begin{pmatrix} \frac{5}{13} & \frac{12}{13} \\ \frac{12}{13} & -\frac{5}{13} \end{pmatrix}$. Mỗi khối là ma trận thực, đối xứng và trực giao với định thức $-1$, nên nó là một phép phản xạ của mặt phẳng qua một đường thẳng.
:::

::: solution exr:usim-normal-product
Theo quy tắc hoán vị vòng của vết và tính chuẩn tắc của $A$ và $B$,
$$ \lVert BA \rVert_F^2 = \operatorname{tr}(A^*B^*BA) = \operatorname{tr}(B^*B\,AA^*) = \operatorname{tr}(BB^*A^*A) = \operatorname{tr}(B^*A^*AB) = \lVert AB \rVert_F^2 . $$
Các ma trận $AB$ và $BA$ có cùng đa thức đặc trưng, nên có cùng các trị riêng $\lambda_i$. Vì $AB$ chuẩn tắc, @thm:usim-schur-inequality cho $\sum_i |\lambda_i|^2 = \lVert AB \rVert_F^2 = \lVert BA \rVert_F^2$. Vậy dấu bằng xảy ra với $BA$, và $BA$ chuẩn tắc.
:::

::: solution exr:usim-positive-commutator
$P = A^*A - AA^*$ có vết $0$. Các trị riêng của nó ít nhất là $0$, và tổng của chúng bằng $0$, nên chúng đều bằng $0$. Theo @thm:spec-complex, một ma trận Hermite có mọi trị riêng bằng $0$ là ma trận $0$. Vậy $A^*A = AA^*$.
:::

::: solution exr:usim-real-range
Nếu $A = A^*$ thì $\langle x, Ax \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$ là số thực. Ngược lại, cho $W(A) \subseteq \mathbb{R}$, và đặt $K = (A - A^*)/(2i)$. Khi đó $\langle x, Kx \rangle = \operatorname{Im} \langle x, Ax \rangle = 0$ với mọi vectơ đơn vị $x$. $K$ là ma trận Hermite, và mỗi vectơ riêng đơn vị cho trị riêng tương ứng dưới dạng $\langle x, Kx \rangle = 0$. Vậy $K = 0$, và $A = A^*$.
:::

::: solution exr:usim-square-zero
Cận dưới $w(A) \ge \tfrac12 \lVert A \rVert$ là @prop:usim-radius. Với cận trên, cho $x = y + z$ là một vectơ đơn vị với $z \in \ker A$ và $y \perp \ker A$. Khi đó $Ax = Ay$. Vì $A^2 = 0$, ảnh của $A$ nằm trong $\ker A$, nên $Ay \in \ker A$ và $\langle y, Ay \rangle = 0$. Do đó
$$ |\langle x, Ax \rangle| = |\langle z, Ay \rangle| \le \lVert A \rVert \, \lVert y \rVert \, \lVert z \rVert \le \tfrac12 \lVert A \rVert \bigl( \lVert y \rVert^2 + \lVert z \rVert^2 \bigr) = \tfrac12 \lVert A \rVert . $$
:::

::: solution exr:usim-radius-equal-norm
Nếu $A = 0$ thì $\lambda = 0$ thỏa mãn. Trong trường hợp còn lại, đặt $r = w(A) = \lVert A \rVert$, và lấy một vectơ đơn vị $x$ với $|\langle x, Ax \rangle| = r$. Bất đẳng thức Cauchy-Schwarz cho $r = |\langle x, Ax \rangle| \le \lVert Ax \rVert \le r$. Vậy dấu bằng xảy ra trong bất đẳng thức Cauchy-Schwarz, và $Ax = \lambda x$ với một số $\lambda$ nào đó. Khi đó $|\lambda| = |\langle x, Ax \rangle| = r$. Vì $\rho(A) \le \lVert A \rVert$ (@prop:man-rho-norm), ta có $\rho(A) = \lVert A \rVert$.
:::

::: solution exr:usim-crouzeix-two
$\lVert p(N) \rVert = \lVert N \rVert = 1$. Theo @ex:usim-nilpotent-disc, $W(N)$ là hình tròn bán kính $\tfrac12$, nên $\max_{z \in W(N)} |z| = \tfrac12$. Nếu @eq:usim-crouzeix đúng thì $1 \le C/2$, và $C \ge 2$.
:::

::: solution exr:usim-shift-radius
$H_\theta$ có các phần tử $\tfrac12 e^{-i\theta}$ tại các vị trí $(j, j + 1)$ và $\tfrac12 e^{i\theta}$ tại các vị trí $(j + 1, j)$. Đặt $E = \operatorname{diag}(1, e^{i\theta}, \dots, e^{i(n-1)\theta})$. Phần tử $(j, j + 1)$ của $E^*H_\theta E$ là $e^{-i(j-1)\theta} \cdot \tfrac12 e^{-i\theta} \cdot e^{ij\theta} = \tfrac12$, và phần tử $(j + 1, j)$ cũng bằng $\tfrac12$. Vậy $E^*H_\theta E = H_0$, và $\lambda_1(H_\theta) = \lambda_1(H_0)$ với mọi $\theta$.

Với $\varphi = k\pi/(n + 1)$ và $1 \le k \le n$, vectơ $v$ có $v_j = \sin(j\varphi)$ khác $0$. Với $v_0 = v_{n+1} = 0$,
$$ (H_0v)_j = \tfrac12 \bigl( \sin((j - 1)\varphi) + \sin((j + 1)\varphi) \bigr) = \cos\varphi \, \sin(j\varphi) . $$
Điều này cho $n$ trị riêng phân biệt $\cos(k\pi/(n + 1))$, nên đây là tất cả các trị riêng, và trị riêng lớn nhất là $\cos(\pi/(n + 1))$. Theo @eq:usim-radius-support, $w(S_n) = \cos(\pi/(n + 1))$. Với $n = 2$, số này bằng $\tfrac12$, như trong @ex:usim-nilpotent-disc.
:::

::: solution exr:usim-zero-diagonal-steps
1. Các ma trận unita tạo thành một tập đóng và bị chặn trong $M_n$, vì $U^*U = I$ là một điều kiện đóng và mỗi cột là một vectơ đơn vị. Hàm $f$ liên tục, nên nó có giá trị nhỏ nhất.
2. Đặt $m = \tfrac12(\alpha + \delta)$. Theo @prop:usim-ellipse, $W(C)$ lồi, và nó chứa $\alpha = \langle e_1, Ce_1 \rangle$ và $\delta$, nên nó chứa $m$. Lấy một vectơ đơn vị $v_1$ với $\langle v_1, Cv_1 \rangle = m$ và một vectơ đơn vị $v_2 \perp v_1$, và gọi $V$ là ma trận có các cột $v_1, v_2$. Phần tử $(1,1)$ của $V^*CV$ là $m$, và vết cho phần tử $(2,2)$ bằng $m$. Khi đó $|\alpha|^2 + |\delta|^2 - 2|m|^2 = \tfrac12 |\alpha - \delta|^2 > 0$.
3. Giả sử $U_0$ cho giá trị nhỏ nhất, và đặt $B = U_0^*AU_0$. Nếu $b_{ii} \ne b_{jj}$, áp dụng phần 2 cho khối $2 \times 2$ của $B$ ở các hàng và các cột $i, j$. Gọi $W$ là ma trận tác động như $V$ lên $e_i, e_j$ và giữ nguyên các $e_k$ khác. Khi đó $W^*BW$ có cùng các phần tử trên đường chéo như $B$ ở ngoài $i, j$, và có tổng $|b_{ii}|^2 + |b_{jj}|^2$ nhỏ hơn. Vậy $f(U_0W) < f(U_0)$, điều này mâu thuẫn với tính nhỏ nhất của $f(U_0)$. Do đó mọi $b_{ii}$ bằng nhau. Tổng của chúng là $\operatorname{tr} A = 0$, nên chúng bằng $0$.
:::

::: solution exr:usim-jacobson
Vì $C^{k-1}$ giao hoán với $X$, ta được $C^k = C^{k-1}XY - C^{k-1}YX = XZ - ZX$ với $Z = C^{k-1}Y$. Vậy $\operatorname{tr} C^k = 0$ với mọi $k \ge 1$. Gọi $\nu_1, \dots, \nu_r$ là các trị riêng khác không, đôi một phân biệt, của $C$, với các bội $m_1, \dots, m_r \ge 1$. Trong một dạng Schur của $C$, đường chéo của $C^k$ chứa lũy thừa bậc $k$ của các trị riêng, nên $\sum_j m_j\nu_j^k = 0$ với $k = 1, \dots, r$. Ma trận $(\nu_j^k)$ cấp $r$ có định thức $\nu_1 \cdots \nu_r \prod_{i < j}(\nu_j - \nu_i) \ne 0$, nên mọi $m_j = 0$. Điều này sai, trừ khi $r = 0$. Vậy mọi trị riêng của $C$ đều bằng $0$, và $C$ lũy linh, vì dạng Schur của nó là tam giác trên ngặt.
:::

::: solution exr:usim-von-neumann-fails
1. $A = 2N$, nên $W(A)$ là hình tròn bán kính $1$ (@ex:usim-nilpotent-disc) và $w(A) = 1$. Với $p(z) = z$, $\lVert p(A) \rVert = 2$, nhưng $\max_{|z| \le 1} |z| = 1$.
2. $(SCS^{-1})^k = SC^kS^{-1}$, nên $p(SCS^{-1}) = Sp(C)S^{-1}$, và @thm:usim-von-neumann cho $\lVert p(SCS^{-1}) \rVert \le \lVert S \rVert \lVert S^{-1} \rVert \max_{|z| \le 1} |p(z)|$. Với $S = \operatorname{diag}(2, 1)$ và $C = N$, $SNS^{-1} = A$, và $\lVert S \rVert \lVert S^{-1} \rVert = 2 \cdot 1 = 2$.
:::

::: solution exr:usim-corner
1. $W(A - \lambda I) = W(A) - \lambda$, và phép tịnh tiến này giữ nguyên các điểm góc và dời các trị riêng đi $\lambda$. Vậy cho $\lambda = 0$, và lấy một vectơ đơn vị $x$ với $\langle x, Ax \rangle = 0$.
2. Nếu $Ax = cx$ thì $c = \langle x, Ax \rangle = 0$, trái với $Ax \ne 0$. Vì $\langle x, Ax \rangle = 0$, vectơ $Ax$ trực giao với $x$, và $y = Ax/\lVert Ax \rVert$ thỏa mãn. Gọi $Q$ là ma trận có các cột $x, y$, và $B = Q^*AQ$. Khi đó $W(B) \subseteq W(A)$, và $0 = \langle x, Ax \rangle \in W(B)$. $W(B)$ nằm về một phía của mỗi đường thẳng trong hai đường thẳng tựa của $W(A)$ tại $0$, và hai đường thẳng này đi qua $0 \in W(B)$. Vậy $0$ là một điểm góc của $W(B)$.
3. Một hình elip đặc có các trục với độ dài dương có đúng một đường thẳng tựa tại mỗi điểm biên, nên nó không có điểm góc. Vậy $c = 0$ trong @prop:usim-ellipse. Khi đó $B$ chuẩn tắc theo @thm:usim-schur-inequality, và $W(B)$ là đoạn thẳng nối các trị riêng $\mu_1, \mu_2$ của nó. Một điểm ở bên trong một đoạn thẳng chỉ có một đường thẳng tựa, nên $0$ là một đầu mút, chẳng hạn $\mu_1 = 0$. Viết $B = \mu_2 P_2$ với phép chiếu trực giao $P_2$ lên không gian riêng của $\mu_2$, hoặc $B = 0$ nếu $\mu_2 = 0$. Trong trường hợp thứ nhất, $0 = \langle e_1, Be_1 \rangle = \mu_2 \lVert P_2e_1 \rVert^2$ cho $P_2e_1 = 0$. Trong cả hai trường hợp, $Be_1 = 0$. Nhưng $Be_1 = Q^*Ax = (\langle x, Ax \rangle, \langle y, Ax \rangle) = (0, \lVert Ax \rVert) \ne 0$. Vậy $Ax = 0$, và $\lambda$ là một trị riêng [@donoghue1957].
:::

::: solution exr:usim-lean-triangular
So sánh các phần tử $(1,1)$. Với $A^*A$, phần tử này là $\overline{a}a = |a|^2$, và với $AA^*$, nó là $|a|^2 + |b|^2$. Vậy $|b|^2 = 0$ và $b = 0$. Trong Lean, lấy phần tử $(0, 0)$ của giả thiết bằng `congrFun`, và rút gọn nó bằng `Matrix.mul_apply` và `Fin.sum_univ_two` thành $\bar a a = a \bar a + b \bar b$. Sau đó `linear_combination` cho $b \bar b = 0$, và `Complex.mul_conj` cùng với `Complex.normSq_eq_zero` cho $b = 0$. Chứng minh này đã được kiểm tra bằng Lean 4 và Mathlib trên máy thử của chúng tôi.
:::
