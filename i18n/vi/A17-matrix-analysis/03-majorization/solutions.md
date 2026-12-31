---
title: Lời giải
source: content/A17-matrix-analysis/03-majorization/solutions.md
source_hash: "7335346b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:majz-opening
1. $S_k(z)$ là $5, 10, 11, 12$. Vậy $4 \le 5$, $8 \le 10$, $10 \le 11$ và $5 \le 7$, $10 \le 10$, $11 \le 12$, với tổng toàn bộ $12$ mỗi lần. Danh sách $z$ nằm giữa $x$ và $y$: $x \prec z \prec y$.
2. Cặp $(4, 2)$ ở các vị trí 2 và 3 trở thành $(3, 3)$. Ta cần $4t + 2(1 - t) = 3$, nên $t = 1/2$.
3. $x_2 = \tfrac14 \cdot 7 + \tfrac34 \cdot 3 + 0 \cdot 2 + 0 \cdot 0 = 4$.
:::

::: answer chk:majz-order
1. Không điều nào đúng. $S_1$ cho $3 < 4$, nhưng $S_2$ cho $6 > 5$.
2. Các tổng toàn bộ bằng nhau. Điều kiện $S_1(t, 2 - t) = \max(t, 2 - t) \le 2$ đúng khi và chỉ khi $0 \le t \le 2$.
3. $k$ phần tử lớn nhất của $-x$ là các số đối của $k$ phần tử nhỏ nhất của $x$. Vậy $S_k(-x) = S_{n - k}(x) - S_n(x)$. Vì $S_{n - k}(x) \le S_{n - k}(y)$ và $S_n(x) = S_n(y)$, ta được $S_k(-x) \le S_k(-y)$, và các tổng toàn bộ của $-x$ và $-y$ bằng nhau.
:::

::: answer chk:majz-transfers
1. $T = \begin{pmatrix} 1/2 & 0 & 1/2 \\ 0 & 1 & 0 \\ 1/2 & 0 & 1/2 \end{pmatrix}$, và $T(5, 3, 1) = (3, 3, 3)$.
2. Ở đây $j = 1$ và $k = 2$, nên $\delta = \min(2, 2) = 2$ và $t = 1 - 2/4 = 1/2$. Danh sách mới là $(2, 2, 0) = x$. Chứng minh cần một bước.
3. Tích của $T_1 = \tfrac12(I + P_{12})$ rồi đến $T_2 = \tfrac12(I + P_{23})$ là $T_2T_1 = \begin{pmatrix} 1/2 & 1/2 & 0 \\ 1/4 & 1/4 & 1/2 \\ 1/4 & 1/4 & 1/2 \end{pmatrix}$. Một phép biến đổi T cỡ $3$ giữ nguyên một phần tử, nên một trong các hàng của nó là một hàng của $I$. Không hàng nào của $T_2T_1$ là một hàng của $I$.
:::

::: answer chk:majz-birkhoff
1. Không. Với $S = \{1, 2, 3\}$, ta có $N(S) = \{1, 2\}$, với $2 < 3$ phần tử. Mỗi tập $S$ nhỏ hơn đều thỏa mãn điều kiện.
2. $\tfrac13 I + \tfrac23 \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$.
3. Theo @cor:majz-linear, chỉ cần thử hai ma trận hoán vị. Ma trận đơn vị cho $1 + 5 = 6$, và phép đổi chỗ cho $3 + 2 = 5$. Giá trị nhỏ nhất là $5$.
:::

::: answer chk:majz-hlp
1. Tại $c = 1$, danh sách $x$ cho $1 + 0 + 0 = 1$, và $y$ cho $2 + 0 + 1 = 3$. Với $c = 1/2$, danh sách $(3, 3/2, -1/2)$ cho $5/2 + 1 + 1 = 9/2$, và $y$ cho $5/2 + 1/2 + 1/2 = 7/2$. Vậy phần 6 không đúng, và $(3, 3/2, -1/2) \not\prec y$.
2. $\varphi(t) = t$ cho $S_n(x) \le S_n(y)$, và $\varphi(t) = -t$ cho bất đẳng thức ngược lại.
3. $\varphi(t) = -\log t$ có $\varphi''(t) = 1/t^2 > 0$, nên nó lồi trên $(0, \infty)$ theo @prop:convex-second-derivative. @cor:majz-convex-interval cho $-\sum_i \log x_i \le -\sum_i \log y_i$. Đổi chiều bất đẳng thức này và lấy hàm mũ của hai vế.
:::

::: answer chk:majz-schur-convex
1. Hàm này đối xứng, $\partial_i f = 2x_i$, và $(x_i - x_j)(2x_i - 2x_j) = 2(x_i - x_j)^2 \ge 0$. Lấy $J = \mathbb{R}$.
2. $(1/2, 1/4, 1/4) \prec (1/2, 1/3, 1/6)$, vì $1/2 \le 1/2$ và $3/4 \le 5/6$. Entropy là hàm lõm Schur, nên $H(1/2, 1/4, 1/4) \ge H(1/2, 1/3, 1/6)$.
3. Có. Trên các danh sách có một tổng toàn bộ cố định, $(x_1 + x_2)^2$ cố định, và $x_1^2 + x_2^2$ là hàm lồi Schur theo câu 1. Vậy $x_1x_2$ là hàm lõm Schur trên toàn bộ $\mathbb{R}^2$. Với $n = 3$, hàm $e_3$ cho thấy điều này không đúng với các tích của ba phần tử.
:::

::: answer chk:majz-weak
1. Ở đây $a = (3, 1, 0)$ và $S_3(y) = 8$. Với $1 \le t \le 3$, ta có $h(t) = 3 + 2t$, nên $t^* = 5/2$ và $u = (3, 5/2, 5/2)$. Quả thật $3 \le 4$, $11/2 \le 6$ và $8 = 8$.
2. $1 \le 2$ và $2 \le 2$, nên $(1, 1) \prec_w (2, 0)$. Nhưng các tích của hai phần tử cho $1 > 0$.
3. Các phần tử đều $\ge 0$, các tổng hàng là $1$ và $1/3$, và các tổng cột là $1/2$ và $5/6$. Khi đó $Sy = (9/2, 2)$, và với $y^\downarrow = (6, 3)$, ta được $9/2 \le 6$ và $13/2 \le 9$.
:::

::: answer chk:majz-muirhead
1. $M_{(1,1,0)} = 2(xy + yz + zx)$ và $M_{(2,0,0)} = 2(x^2 + y^2 + z^2)$. Vì $(1, 1, 0) \prec (2, 0, 0)$, ta được $xy + yz + zx \le x^2 + y^2 + z^2$ với $x, y, z$ dương.
2. $S_1$ cho $4 > 3$ và $S_2$ cho $5 < 6$, nên không danh sách nào trội danh sách kia, và phần “chỉ khi” của @thm:majz-muirhead áp dụng được theo cả hai chiều. Ví dụ, $M_{(4,1,1)} - M_{(3,3,0)}$ bằng $16038$ tại $(10, 1, 1)$ và bằng $-1603800$ tại $(10, 10, 1)$.
3. $(2, 2, 0) \prec (3, 1, 0)$, vì $2 \le 3$, $4 \le 4$ và các tổng toàn bộ đều bằng $4$. Vậy $M_{(2,2,0)} \le M_{(3,1,0)}$, tức là $2(x^2y^2 + y^2z^2 + z^2x^2) \le x^3y + x^3z + y^3x + y^3z + z^3x + z^3y$.
:::

## Bài tập

::: solution exr:majz-order-five
Các tổng riêng $S_1, S_2$ là $4, 8$ với $a$; $6, 10$ với $b$; $6, 12$ với $c$; $8, 10$ với $d$; và $7, 12$ với $e$. Mọi tổng toàn bộ đều bằng $12$. Vậy $a$ bị trội bởi mọi danh sách khác, $b \prec c$, $b \prec d$, $b \prec e$ và $c \prec e$. Danh sách $d$ không so sánh được với $c$ ($8 > 6$ nhưng $10 < 12$), và không so sánh được với $e$ ($8 > 7$ nhưng $10 < 12$). Đây là các cặp duy nhất không so sánh được.
:::

::: solution exr:majz-transfer-three
Chỉ vị trí $1$ có $y_j > x_j$, nên $j = 1$. Vị trí $2$ trùng với $x$, và $y_3 = 1 < 3$, nên $k = 3$. Khi đó $\delta = \min(2, 2) = 2$ và $t = 1 - 2/4 = 1/2$. Chỉ một phép biến đổi T là đủ: $T = \tfrac12 I + \tfrac12 P_{13}$, ma trận trong câu trả lời thứ nhất của @chk:majz-transfers, đưa $(5, 3, 1)$ tới $T(5, 3, 1) = (3, 3, 3)$.
:::

::: solution exr:majz-birkhoff-three
Các hàng và các cột có tổng $1$, và các phần tử đều $\ge 0$. Viết $P_\sigma$ cho ma trận hoán vị có các phần tử $1$ tại các vị trí $(i, \sigma(i))$. Hoán vị $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 1$ đi qua các phần tử $2/3, 2/3, 1/3$, nên bước đầu tiên lấy $\theta = 1/3$. Phần còn lại có các phần tử $1/3$ tại $(1, 1)$, $(1, 2)$, $(2, 1)$, $(2, 3)$, $(3, 2)$ và $(3, 3)$. Hoán vị $1 \mapsto 1$, $2 \mapsto 3$, $3 \mapsto 2$ lấy $\theta = 1/3$, và phần còn lại là $\tfrac13$ nhân với ma trận của $1 \mapsto 2$, $2 \mapsto 1$, $3 \mapsto 3$. Vậy $D$ là trung bình của ba ma trận hoán vị này, mỗi ma trận có trọng số $1/3$.
:::

::: solution exr:majz-entropy-max
Viết $p^\downarrow = (m, b, 1 - m - b)$. Các điều kiện $m \ge b \ge 1 - m - b \ge 0$ nói rằng $(1 - m)/2 \le b \le \min(m, 1 - m)$. Mọi vectơ này có $S_1 = m$ và $S_3 = 1$, và $S_2 = m + b$. Vậy $p \prec q$ khi và chỉ khi phần tử ở giữa của $p$ nhiều nhất bằng phần tử ở giữa của $q$. Entropy là hàm lõm Schur theo @sec:majz-schur-convex. Vậy giá trị lớn nhất của nó đạt tại $(m, (1 - m)/2, (1 - m)/2)$, vectơ bị trội bởi mọi vectơ khác. Giá trị nhỏ nhất của nó đạt tại vectơ có $b$ lớn nhất: tại $(m, 1 - m, 0)$ khi $m \ge 1/2$, và tại $(m, m, 1 - 2m)$ khi $1/3 \le m < 1/2$.
:::

::: solution exr:majz-antisymmetric
Hai quan hệ cho $S_k(x) = S_k(y)$ với mọi $k$. Vậy $x^\downarrow_k = S_k(x) - S_{k - 1}(x) = y^\downarrow_k$ với mỗi $k$. Cả $x$ và $y$ đều là hoán vị của cùng một danh sách $x^\downarrow = y^\downarrow$.
:::

::: solution exr:majz-variance
Khai triển: $f(x) = \sum_i x_i^2 - n\bar x^2$. Cho $x \prec y$. Khi đó $\bar x = \bar y$, và $\sum_i x_i^2 \le \sum_i y_i^2$ theo phần 5 của @thm:majz-hlp với hàm lồi $\varphi(t) = t^2$. Vậy $f(x) \le f(y)$.
:::

::: solution exr:majz-sum-sorted
Theo @eq:majz-max-form, $S_k(x + y) = \max_I \sum_{i \in I} (x_i + y_i) \le \max_I \sum_{i \in I} x_i + \max_I \sum_{i \in I} y_i = S_k(x) + S_k(y)$. Danh sách $x^\downarrow + y^\downarrow$ giảm, nên $S_k(x^\downarrow + y^\downarrow) = \sum_{i \le k} (x^\downarrow_i + y^\downarrow_i) = S_k(x) + S_k(y)$. Các tổng toàn bộ của hai danh sách bằng nhau.
:::

::: solution exr:majz-difference
Gọi $R$ là một ma trận hoán vị với $x = Rx^\downarrow$. Khi đó $x - y = R(x^\downarrow - R^{-1}y)$. Theo @prop:majz-order, một danh sách và các hoán vị của nó trội cùng những danh sách, nên ta có thể lấy $x = a$ giảm, và ta phải chỉ ra rằng $a - b \prec a - c$ với mọi danh sách $c$ có $c^\downarrow = b$.

Giả sử $c$ không phải là một danh sách giảm. Khi đó $c_i < c_{i + 1}$ với một $i$ nào đó. Gọi $c'$ là $c$ với hai phần tử này được đổi chỗ. Tại các vị trí $i$ và $i + 1$, danh sách $a - c$ có các phần tử $a_i - c_i$ và $a_{i + 1} - c_{i + 1}$, và $a - c'$ có các phần tử $a_i - c_{i + 1}$ và $a_{i + 1} - c_i$. Vì $a_i \ge a_{i + 1}$ và $c_i < c_{i + 1}$, cả hai phần tử mới đều nằm giữa $a_{i + 1} - c_{i + 1}$ và $a_i - c_i$, và tổng của cặp không thay đổi. Vậy cặp mới bằng $t$ nhân cặp cũ cộng $1 - t$ nhân cặp cũ theo thứ tự ngược lại, với một $t \in [0, 1]$ nào đó. Do đó $a - c' = T(a - c)$, trong đó $T$ là một phép biến đổi T, và $a - c' \prec a - c$ theo @thm:majz-doubly-stochastic. Phép đổi chỗ làm số các cặp $p < q$ với $c_p < c_q$ giảm đi đúng một. Sau hữu hạn phép đổi chỗ, danh sách là $b$, và tính bắc cầu cho $a - b \prec a - c$.
:::

::: solution exr:majz-hull
Theo phần 4 của @thm:majz-hlp, bao lồi là tập mọi $x \prec y$. Theo @eq:majz-max-form, $S_k(x) \le S_k(y)$ khi và chỉ khi $\sum_{i \in I} x_i \le S_k(y)$ với mọi $I$ có $k$ phần tử. Cùng với các tổng toàn bộ bằng nhau, đây là các bất đẳng thức đã cho. Có $2^n - 1$ bất đẳng thức như vậy và một phương trình.
:::

::: solution exr:majz-esym
Các tích trong $e_k(x)$ chứa $x_i$ là $x_i$ nhân với các tích của $k - 1$ phần tử khác, và các tích còn lại không chứa $x_i$. Vậy $\partial_i e_k(x) = e_{k - 1}(x^{(i)})$. Tách $e_{k - 1}(x^{(i)})$ theo các tích chứa $x_j$: nó bằng $x_je_{k - 2}(x^{(ij)}) + e_{k - 1}(x^{(ij)})$, trong đó $e_{k - 1}$ của một danh sách có ít hơn $k - 1$ phần tử là $0$. Tương tự, $\partial_j e_k(x) = x_ie_{k - 2}(x^{(ij)}) + e_{k - 1}(x^{(ij)})$. Trừ hai đẳng thức này.

Trên $J^n$ với $J = (0, \infty)$, số $e_{k - 2}(x^{(ij)})$ là $\ge 0$. Vậy $(x_i - x_j)(\partial_i(-e_k) - \partial_j(-e_k)) = (x_i - x_j)^2 e_{k - 2}(x^{(ij)}) \ge 0$. Đa thức $-e_k$ đối xứng và khả vi, nên @thm:majz-schur-ostrowski chỉ ra rằng $-e_k$ là hàm lồi Schur trên $(0, \infty)^n$. Bây giờ cho $x \prec y$ trong $[0, \infty)^n$ và $\varepsilon > 0$. Theo phần 4 của @prop:majz-order, $x + \varepsilon\mathbf{1} \prec y + \varepsilon\mathbf{1}$, và cả hai danh sách đều dương. Vậy $e_k(x + \varepsilon\mathbf{1}) \ge e_k(y + \varepsilon\mathbf{1})$. Cả hai vế đều là đa thức theo $\varepsilon$, và cho $\varepsilon \to 0$, ta được $e_k(x) \ge e_k(y)$. Với $k \le 1$, hàm $e_k$ là hằng trên các danh sách có một tổng toàn bộ cho trước.
:::

::: solution exr:majz-caratheodory
1. Gọi $V$ là không gian này, và cho $A \in V$ có khối góc trên bên trái $B = (a_{ij})_{i, j < n}$. Các tổng của $n - 1$ hàng đầu tiên cho $a_{in} = -\sum_{j < n} a_{ij}$, các tổng của $n - 1$ cột đầu tiên cho $a_{nj} = -\sum_{i < n} a_{ij}$, và hàng cuối cho $a_{nn} = \sum_{i, j < n} a_{ij}$. Ngược lại, các công thức này tạo từ mỗi $B$ một ma trận trong $V$, và khi đó cột cuối cũng có tổng $0$. Vậy $A \mapsto B$ là một song ánh tuyến tính từ $V$ lên không gian các ma trận $(n - 1) \times (n - 1)$, và $\dim V = (n - 1)^2$.
2. Có $m - 1$ ma trận $P_k - P_1$ với $k \ge 2$. Chúng nằm trong $V$, và $m - 1 > (n - 1)^2$. Vậy chúng phụ thuộc tuyến tính: $\sum_{k \ge 2} \mu_k(P_k - P_1) = 0$ với một $\mu_k \ne 0$ nào đó. Đặt $\lambda_k = \mu_k$ với $k \ge 2$ và $\lambda_1 = -\sum_{k \ge 2} \mu_k$. Vì $\sum_k \lambda_k = 0$ và các $\lambda_k$ không đồng thời bằng $0$, có một $\lambda_k$ dương. Gọi $\alpha$ là số nhỏ nhất trong các số $\theta_k/\lambda_k$ với $\lambda_k > 0$, đạt tại $k_0$. Khi đó $D = \sum_k (\theta_k - \alpha\lambda_k)P_k$. Các trọng số mới đều $\ge 0$, tổng của chúng bằng $1$, và trọng số tại $k_0$ bằng $0$. Lặp lại bước này cho tới khi $m \le (n - 1)^2 + 1$.
:::

::: solution exr:majz-substochastic
Gọi các tổng hàng là $r_i$ và các tổng cột là $c_j$. Khi đó $\sum_i r_i = \sum_j c_j$. Nếu có một $r_i < 1$, thì $\sum_j c_j < n$, nên có một $c_j < 1$. Cộng $\delta = \min(1 - r_i, 1 - c_j) > 0$ vào phần tử $(i, j)$. Ma trận mới là dưới ngẫu nhiên kép và $\ge S$, và bây giờ hàng $i$ hoặc cột $j$ có tổng $1$. Một hàng hoặc một cột có tổng $1$ giữ nguyên tổng đó. Vậy sau nhiều nhất $2n - 1$ bước, mọi tổng hàng đều bằng $1$. Khi đó các tổng cột nhiều nhất bằng $1$ và có tổng toàn bộ $n$, nên chúng đều bằng $1$.
:::

::: solution exr:majz-regular
Dùng quy nạp theo $k$. Phần 1 của @thm:majz-birkhoff cho một hoán vị $\sigma$ với $m_{i\sigma(i)} > 0$, nên $m_{i\sigma(i)} \ge 1$, vì các phần tử là số nguyên. Gọi $P$ là ma trận hoán vị của nó. Khi đó $M - P$ có các phần tử trong $\{0, 1, 2, \dots\}$, và mọi tổng hàng và mọi tổng cột của nó đều bằng $k - 1$. Nếu $k = 1$, thì $M - P = 0$. Nếu không, giả thiết quy nạp viết $M - P$ thành một tổng của $k - 1$ ma trận hoán vị.
:::

::: solution exr:majz-karamata
1. Gọi $p_1 < \dots < p_m$ là các phần tử khác nhau của $x$ và $y$, và gọi $\psi$ là hàm của gợi ý. Vậy $\psi(p_l) = \varphi(p_l)$, $\psi$ tuyến tính trên mỗi $[p_l, p_{l + 1}]$, và bên ngoài $[p_1, p_m]$, nó kéo dài đoạn đầu tiên và đoạn cuối cùng. Nếu $m = 1$, lấy $\psi$ là hằng. Nếu không, gọi $s_l$ là độ dốc của $\varphi$ trên $[p_l, p_{l + 1}]$. Theo @lem:mvt-three-chords với $p_l < p_{l + 1} < p_{l + 2}$, ta được $s_l \le s_{l + 1}$. Gọi $L_l$ là đường thẳng chứa đoạn trên $[p_l, p_{l + 1}]$. Cho $t$ nằm trong đoạn này, và cho $l' > l$. Giữa $t$ và $p_{l'}$, các độ dốc của $\psi$ nhiều nhất bằng $s_{l'}$, nên $\psi(p_{l'}) - \psi(t) \le s_{l'}(p_{l'} - t)$, tức là $\psi(t) \ge L_{l'}(t)$. Tương tự, $\psi(t) \ge L_{l'}(t)$ với $l' < l$, vì các độ dốc giữa $p_{l' + 1}$ và $t$ ít nhất bằng $s_{l'}$. Bên ngoài $[p_1, p_m]$, cùng lập luận đó vẫn đúng. Vậy $\psi = \max_l L_l$, và giá trị lớn nhất của các hàm bậc nhất là một hàm lồi.
2. Các phần tử của $x$ và $y$ nằm trong số các điểm $p_l$, và tại đó $\psi = \varphi$. Phần 5 của @thm:majz-hlp cho $\psi$ cho $\sum_i \varphi(x_i) = \sum_i \psi(x_i) \le \sum_i \psi(y_i) = \sum_i \varphi(y_i)$.
3. Các hàm $t$ và $-t$ lồi trên $I$, nên các tổng toàn bộ bằng nhau. Với $1 \le k \le n - 1$, số $c = y^\downarrow_k$ nằm trong $I$, và $|t - c|$ lồi trên $I$. Bây giờ chứng minh của “6 kéo theo 1” trong @thm:majz-hlp cho $S_k(x) \le S_k(y)$.
:::

::: solution exr:majz-degree
1. Tập các $i$ với $d_i \ge j + 1$ nằm trong tập các $i$ với $d_i \ge j$, nên $d^*$ giảm. Tổng $\sum_{j \le k} d^*_j$ đếm các cặp $(i, j)$ với $j \le k$ và $j \le d_i$. Với một $i$ cố định, có $\min(d_i, k)$ chỉ số $j$ như vậy.
2. Đặt $T = \{1, \dots, k\}$, gọi $e(T)$ là số cạnh nằm bên trong $T$, và gọi $e(T, T')$ là số cạnh đi từ $T$ tới phần bù $T'$ của nó. Khi đó $S_k(d) = \sum_{i \in T} d_i = 2e(T) + e(T, T')$. Một đỉnh $i \in T$ có nhiều nhất $\min(d_i, k - 1)$ đỉnh kề trong $T$, nên $2e(T) \le \sum_{i \le k} \min(d_i, k - 1)$. Một đỉnh $i \notin T$ có nhiều nhất $\min(d_i, k)$ đỉnh kề trong $T$, nên $e(T, T') \le \sum_{i > k} \min(d_i, k)$.
3. Với $\min(d_i, k - 1) \le \min(d_i, k)$ và phần 1, ta được $S_k(d) \le \sum_i \min(d_i, k) = S_k(d^*)$. Với $k = n$, mỗi $d_i \le n - 1$, nên $\sum_j d^*_j = \sum_i \min(d_i, n) = \sum_i d_i$. Vậy $d \prec d^*$. Với đường đi có các cạnh $\{1, 2\}$ và $\{2, 3\}$, ta có $d = (2, 1, 1)$ và $d^* = (3, 1, 0)$.
:::

::: solution exr:majz-lean-t-transform
Mathlib có tập `doublyStochastic ℝ (Fin n)`, phép kiểm tra `mem_doublyStochastic_iff_sum`, tính lồi của tập đó `convex_doublyStochastic`, và sự kiện `permMatrix_mem_doublyStochastic`. Chứng minh sau viết ra đầy đủ sự kiện thứ nhất, rồi dùng tính lồi cho sự kiện thứ hai.

```lean
import Mathlib.Analysis.Convex.DoublyStochasticMatrix

open Matrix

theorem permMatrix_doublyStochastic' {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    σ.permMatrix ℝ ∈ doublyStochastic ℝ (Fin n) := by
  rw [mem_doublyStochastic_iff_sum]
  refine ⟨fun i j => ?_, fun i => ?_, fun j => ?_⟩
  · simp only [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
    split_ifs <;> norm_num
  · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
  · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Equiv.toPEquiv_apply,
      ← Equiv.eq_symm_apply]

theorem tTransform_doublyStochastic {n : ℕ} (τ : Equiv.Perm (Fin n)) (t : ℝ)
    (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    t • (1 : Matrix (Fin n) (Fin n) ℝ) + (1 - t) • τ.permMatrix ℝ
      ∈ doublyStochastic ℝ (Fin n) :=
  convex_doublyStochastic (Submonoid.one_mem _) (permMatrix_doublyStochastic' τ) h0
    (by linarith) (by ring)
```

Ma trận đơn vị nằm trong tập này vì tập này là một vị nhóm con. Chứng minh này đã được kiểm tra bằng Lean 4 và Mathlib trên máy thử của chúng tôi.
:::
