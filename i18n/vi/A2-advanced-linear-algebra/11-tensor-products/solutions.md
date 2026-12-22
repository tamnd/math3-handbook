---
title: Lời giải
source: content/A2-advanced-linear-algebra/11-tensor-products/solutions.md
source_hash: "15991aab"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tp-problem
1. Ánh xạ thứ nhất là song tuyến tính: với $w$ cố định nó là hàm tuyến tính $w_2 v_1 - w_1 v_2$ của $v$, và với $v$ cố định nó là hàm tuyến tính $v_1 w_2 - v_2 w_1$ của $w$. Ánh xạ thứ hai thì không: với $v = (1, 1)$ nó cho $1$ với mọi $w$, trong khi một hàm tuyến tính của $w$ bằng 0 tại $w = 0$.
2. $\beta(e_i, f_j) = m_{ij}$: các giá trị là $1, 0, 2$ với $i = 1$ và $j = 1, 2, 3$, và $0, 1, -1$ với $i = 2$.
3. Một ánh xạ song tuyến tính được xác định bởi $2 \cdot 3 = 6$ giá trị $\beta(e_i, f_j)$ trong $F^4$, và chúng có thể là những vectơ bất kỳ (@prop:tp-bilinear-basis). Vậy số chiều là $6 \cdot 4 = 24$.
:::

::: answer chk:tp-construction
1. $2\, e_1 \otimes e_1 - 2\, e_1 \otimes e_2 + e_2 \otimes e_1 - e_2 \otimes e_2$.
2. Có: $3\, e_1 \otimes e_2 + 6\, e_2 \otimes e_2 = (3e_1 + 6e_2) \otimes e_2$.
3. Chỉ quy tắc thứ hai. Ánh xạ $(v, w) \mapsto w \otimes v$ là song tuyến tính, nên tính chất phổ dụng cho phép hoán đổi. Quy tắc $v \otimes w \mapsto v + w$ không xác định gì cả: $0 \otimes w = 0$, nhưng quy tắc lại biến nó thành $w$.
:::

::: answer chk:tp-bases
1. $2 \cdot 3 \cdot 4 = 24$, và $4 \cdot 3 = 12$.
2. Ma trận hệ số có mọi phần tử bằng 1, nên hạng là 1, và tensor đó là $(e_1 + e_2) \otimes (f_1 + f_2)$.
3. $\begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$.
:::

::: answer chk:tp-kronecker
1. Cả hai tích đều là $\begin{bmatrix} 2 & -2 \\ 3 & -3 \end{bmatrix}$. Với một hàng $a^{\mathsf T}$ và một cột $u$, cả hai thứ tự đều cho ma trận $u a^{\mathsf T}$.
2. Ở đây $n = 3$ và $m = 2$, nên $\det(A \otimes B) = 2^2 \cdot 5^3 = 500$, và $\operatorname{tr}(I_3 \otimes B) = 3 \cdot 4 = 12$.
3. $\operatorname{vec} X = (1, 3, 2, 4)$. Với $B = I_p$ đẳng thức nói rằng $\operatorname{vec}(AX) = (I_p \otimes A) \operatorname{vec} X$: ma trận là chéo khối với $p$ khối $A$, mỗi khối cho một cột của $X$.
:::

::: answer chk:tp-hom
1. Ánh xạ biến $e_1$ thành $e_2$ và $e_2$ thành $e_2$, nên ma trận của nó là $\begin{bmatrix} 0 & 0 \\ 1 & 1 \end{bmatrix}$.
2. $(\varepsilon_1 + 2\varepsilon_2)(3e_1 - e_2) = 3 - 2 = 1$.
3. $\Phi^{-1}(I_n) = \sum_{i=1}^{n} \varepsilon_i \otimes e_i$, có hạng $n$, bằng hạng của $I_n$.
:::

::: answer chk:tp-extension
1. $(2 + i)(1 - i) = 3 - i$, nên tensor là $(3 - i) \otimes e_1 = 1 \otimes 3e_1 + i \otimes (-e_1)$, tức là $x = (3, 0)$ và $y = (-1, 0)$.
2. $x = (0, 1)$ và $y = (\sqrt2, 0)$, với $a = 0$ và $b = \sqrt2$. Khi đó $Tx = (-2, 0) = ax - by$ và $Ty = (0, \sqrt2) = bx + ay$.
3. $\mathbb{C}^2$ có số chiều thực là 4, nên số chiều là $4 \cdot 3 = 12$.
:::

::: answer chk:tp-rank
1. $M_1 = 5 \cdot 13 = 65$, $M_2 = 7 \cdot 5 = 35$, $M_3 = 1 \cdot (-2) = -2$, $M_4 = 4 \cdot 2 = 8$, $M_5 = 3 \cdot 8 = 24$, $M_6 = 2 \cdot 11 = 22$, $M_7 = (-2) \cdot 15 = -30$. Khi đó $C_{11} = 65 + 8 - 24 - 30 = 19$, $C_{12} = -2 + 24 = 22$, $C_{21} = 35 + 8 = 43$ và $C_{22} = 65 - 35 - 2 + 22 = 50$, đúng là $AB$.
2. $\omega \le \log_3 23 \approx 2.854$. Kết quả này kém hơn $\log_2 7 \approx 2.807$; cần một hạng bằng 21 hoặc nhỏ hơn.
3. Trong phép đệ quy các phần tử là các khối, tức là các ma trận, và các ma trận không giao hoán. Một công thức dùng $a b = b a$ cho các phần tử của nó sẽ cho một tích khối sai.
:::

## Bài tập

::: solution exr:tp-coordinates
1. Theo @eq:tp-pure-coordinates, $(e_1 + 2e_2) \otimes (f_1 - f_3) = e_1 \otimes f_1 - e_1 \otimes f_3 + 2\, e_2 \otimes f_1 - 2\, e_2 \otimes f_3$, với bảng $\begin{bmatrix} 1 & 0 & -1 \\ 2 & 0 & -2 \end{bmatrix}$.
2. Bảng là $\begin{bmatrix} 2 & 1 & 0 \\ 4 & 2 & 0 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \begin{bmatrix} 2 & 1 & 0 \end{bmatrix}$, nên $t = (e_1 + 2e_2) \otimes (2f_1 + f_2)$.
3. Không. Bảng $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \end{bmatrix}$ có hạng 2, và theo @prop:tp-rank-matrix tensor có hạng 2.
:::

::: solution exr:tp-complexify
1. $R u = (\cos\theta + i\sin\theta, \sin\theta - i\cos\theta) = (e^{i\theta}, -i e^{i\theta}) = e^{i\theta} u$, nên trị riêng là $e^{i\theta} = \cos\theta + i\sin\theta$.
2. $x = (1, 0)$ và $y = (0, -1)$, với $a = \cos\theta$ và $b = \sin\theta$. Khi đó $Rx = (\cos\theta, \sin\theta) = ax - by$ và $Ry = (\sin\theta, -\cos\theta) = bx + ay$.
3. Mặt phẳng là toàn bộ $\mathbb{R}^2$, và ma trận trong cơ sở $x, y$ là $\begin{bmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{bmatrix}$. Cơ sở $x, y$ có hướng ngược với $e_1, e_2$, đó là lý do dấu của $\theta$ đổi.
:::

::: solution exr:tp-strassen-expand
Với $C_{11}$,
$$ \begin{aligned} M_1 + M_4 - M_5 + M_7 &= (A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22}) + (A_{22}B_{21} - A_{22}B_{11}) \\ &\quad - (A_{11}B_{22} + A_{12}B_{22}) + (A_{12}B_{21} + A_{12}B_{22} - A_{22}B_{21} - A_{22}B_{22}) \\ &= A_{11}B_{11} + A_{12}B_{21}. \end{aligned} $$
Với $C_{12}$, $C_{21}$ và $C_{22}$,
$$ \begin{aligned} M_3 + M_5 &= A_{11}B_{12} - A_{11}B_{22} + A_{11}B_{22} + A_{12}B_{22} = A_{11}B_{12} + A_{12}B_{22}, \\ M_2 + M_4 &= A_{21}B_{11} + A_{22}B_{11} + A_{22}B_{21} - A_{22}B_{11} = A_{21}B_{11} + A_{22}B_{21}, \\ M_1 - M_2 + M_3 + M_6 &= A_{11}B_{11} + A_{11}B_{22} + A_{22}B_{11} + A_{22}B_{22} - A_{21}B_{11} - A_{22}B_{11} \\ &\quad + A_{11}B_{12} - A_{11}B_{22} + A_{21}B_{11} + A_{21}B_{12} - A_{11}B_{11} - A_{11}B_{12} \\ &= A_{21}B_{12} + A_{22}B_{22}. \end{aligned} $$
:::

::: solution exr:tp-rank-2x2
1. Theo @prop:tp-rank-matrix, hạng của $t$ là hạng của ma trận cỡ $2 \times 2$ (ma trận $[t_{ij}]$). Một ma trận cỡ $2 \times 2$ có hạng 1 đúng khi nó khác không và định thức $t_{11} t_{22} - t_{12} t_{21}$ của nó bằng không.
2. Tensor thứ nhất có ma trận $\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ với định thức 1, nên hạng của nó là 2, và $e_1 \otimes e_2 + e_2 \otimes (-e_1)$ là tổng của hai tensor thuần. Tensor thứ hai có ma trận $\begin{bmatrix} 2 & 6 \\ 1 & 3 \end{bmatrix}$ với định thức 0, nên hạng của nó là 1: nó bằng $(2e_1 + e_2) \otimes (e_1 + 3e_2)$.
3. Một tensor thuần khác không có dạng $u \otimes w$ với $u, w \ne 0$, và trên $\mathbb{F}_2$ vô hướng khác không duy nhất là 1, nên $u$ và $w$ được xác định bởi $u \otimes w$. Các hàng của bảng là 0 hoặc $w$, và $u$ đánh dấu các hàng bằng $w$. Có $3 \cdot 3 = 9$ tensor như vậy, và tính cả 0 thì có 10 tensor thuần.
:::

::: solution exr:tp-kronecker-eigen
1. $A$ có các trị riêng 2 và 3, và $B$ có $i$ và $-i$. Vậy $A \otimes B$ có các trị riêng $2i, -2i, 3i, -3i$, và $A \otimes I_2 + I_2 \otimes B$ có $2 + i, 2 - i, 3 + i, 3 - i$. Ma trận $A \otimes B$ khả nghịch, vì 0 không phải là trị riêng; định thức của nó là $(2i)(-2i)(3i)(-3i) = 36 = (\det A)^2 (\det B)^2$.
2. Theo @prop:tp-kronecker-eigen các trị riêng là $4 - 2\cos\frac{j\pi}{n+1} - 2\cos\frac{k\pi}{n+1}$ với $j, k = 1, \dots, n$. Khi $n = 3$ các trị riêng của $L$ là $2 - \sqrt2$, $2$ và $2 + \sqrt2$, và tổng nhỏ nhất là $4 - 2\sqrt2 \approx 1.17$.
:::

::: solution exr:tp-sylvester-solve
1. Với $B$ chéo, $B^{\mathsf T} \otimes I_2 + I_2 \otimes A$ là chéo khối với các khối $A + I$ và $A + 2I$:
$$ \begin{bmatrix} 2 & 1 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 0 & 0 & 3 & 1 \\ 0 & 0 & 0 & 4 \end{bmatrix} \operatorname{vec} X = \begin{bmatrix} 3 \\ 3 \\ 4 \\ 4 \end{bmatrix}. $$
Phép thế ngược cho $\operatorname{vec} X = (1, 1, 1, 1)$, nên $X$ là ma trận có mọi phần tử bằng 1. Kiểm tra: $AX + XB = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix} + \begin{bmatrix} 1 & 2 \\ 1 & 2 \end{bmatrix} = C$.
2. Bây giờ các khối là $A - I = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$ và $A + 5I = \begin{bmatrix} 6 & 1 \\ 0 & 7 \end{bmatrix}$. Cột thứ nhất của $X$ là nghiệm của $(A - I)x = (3, 3)$, nên $x = (s, 3)$ với mọi $s$. Cột thứ hai là nghiệm của $(A + 5I)x = (4, 4)$, nên $x = (4/7, 4/7)$. Vậy $X = \begin{bmatrix} s & 4/7 \\ 3 & 4/7 \end{bmatrix}$ với mọi $s$. Với $C' = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ cột thứ nhất cần $(A - I)x = (1, 0)$, nhưng ảnh của $A - I$ là đường thẳng qua $(1, 1)$, nên không có nghiệm. Cả hai điều này phù hợp với @cor:tp-sylvester: $A$ có trị riêng 1 và $-B'$ có trị riêng 1, nên ma trận của hệ suy biến.
:::

::: solution exr:tp-distributive
1. Ánh xạ $(v_1 + v_2, w) \mapsto (v_1 \otimes w, v_2 \otimes w)$ là song tuyến tính, vì mỗi thành phần của nó là song tuyến tính. Vậy @thm:tp-universal cho đúng một ánh xạ tuyến tính $\psi$ với các giá trị đã nêu. Để có nghịch đảo, các ánh xạ song tuyến tính $(v_1, w) \mapsto (v_1 + 0) \otimes w$ trên $V_1 \times W$ và $(v_2, w) \mapsto (0 + v_2) \otimes w$ trên $V_2 \times W$ cho các ánh xạ tuyến tính $\chi_1$ và $\chi_2$, và ta đặt $\chi(t_1, t_2) = \chi_1(t_1) + \chi_2(t_2)$. Khi đó $\chi\psi((v_1 + v_2) \otimes w) = (v_1 + 0) \otimes w + (0 + v_2) \otimes w = (v_1 + v_2) \otimes w$, nên $\chi\psi$ là ánh xạ đồng nhất trên các tensor thuần, và chúng sinh ra toàn không gian. Ngoài ra $\psi\chi(v_1 \otimes w, 0) = (v_1 \otimes w, 0)$ và $\psi\chi(0, v_2 \otimes w) = (0, v_2 \otimes w)$, và các phần tử này sinh ra tổng trực tiếp. Vậy $\psi$ và $\chi$ là nghịch đảo của nhau.
2. Quy nạp theo $k$: $F^k = F \oplus F^{k-1}$, nên $F^k \otimes W \cong (F \otimes W) \oplus (F^{k-1} \otimes W)$, và $F \otimes W \cong W$ theo đẳng cấu thứ ba của @thm:tp-isomorphisms.
:::

::: solution exr:tp-unique
1. Ánh xạ $\psi \circ \varphi : T \to T$ là tuyến tính và biến $v \otimes w$ thành $v \otimes w$. Ánh xạ đồng nhất của $T$ cũng làm như vậy. Áp dụng tính chất phổ dụng của $T$ cho chính ánh xạ song tuyến tính $\otimes$: chỉ có một ánh xạ tuyến tính $\lambda : T \to T$ với $\lambda(v \otimes w) = v \otimes w$, nên $\psi \circ \varphi$ là ánh xạ đồng nhất.
2. Tương tự, $\varphi \circ \psi$ là ánh xạ đồng nhất của $T'$, và $\varphi$ là một đẳng cấu. Nó là ánh xạ tuyến tính duy nhất với $\varphi(v \otimes w) = v \otimes' w$ theo tính chất phổ dụng của $T$.
:::

::: solution exr:tp-rank-matrix
1. Nếu $t = \sum_{k=1}^{r} v_k \otimes w_k$, thì $C = \sum_k a_k b_k^{\mathsf T}$, trong đó $a_k$ và $b_k$ là các vectơ tọa độ của $v_k$ và $w_k$. Khi đó mỗi cột của $C$ là một tổ hợp của $a_1, \dots, a_r$, nên không gian cột của $C$ có số chiều nhiều nhất là $r$ và $\operatorname{rank} C \le r$. Do đó $\operatorname{rank} C$ không vượt quá hạng tensor.
2. Cho $\operatorname{rank} C = r$ và cho $a_1, \dots, a_r$ là một cơ sở của không gian cột của $C$. Cột $j$ của $C$ bằng $\sum_k b_{jk} a_k$ với các số $b_{jk}$ nào đó, nghĩa là $C = \sum_{k=1}^{r} a_k b_k^{\mathsf T}$ với $b_k = (b_{1k}, \dots, b_{nk})$. Cho $v_k \in V$ và $w_k \in W$ có các tọa độ $a_k$ và $b_k$. Khi đó $t$ và $\sum_k v_k \otimes w_k$ có cùng ma trận hệ số, nên chúng bằng nhau, và hạng tensor nhiều nhất là $r$.
:::

::: solution exr:tp-associative
1. Cố định $w \in W$. Ánh xạ $(u, v) \mapsto u \otimes (v \otimes w)$ là song tuyến tính, nên nó cho một ánh xạ tuyến tính $L_w : U \otimes V \to U \otimes (V \otimes W)$ với $L_w(u \otimes v) = u \otimes (v \otimes w)$.
2. Ánh xạ $(x, w) \mapsto L_w(x)$ trên $(U \otimes V) \times W$ tuyến tính theo $x$, và nó tuyến tính theo $w$ vì $L_{w + w'}$ và $L_w + L_{w'}$ trùng nhau trên các tensor thuần $u \otimes v$, mà chúng sinh ra toàn không gian. Vậy nó là song tuyến tính và cho một ánh xạ tuyến tính $\alpha$ trên $(U \otimes V) \otimes W$ với $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$. Tính duy nhất đúng vì các tensor $(u \otimes v) \otimes w$ sinh ra toàn không gian.
3. Với các cơ sở $e_i$, $f_j$, $g_k$, ánh xạ $\alpha$ biến cơ sở $(e_i \otimes f_j) \otimes g_k$ của vế trái thành cơ sở $e_i \otimes (f_j \otimes g_k)$ của vế phải, nên nó là một đẳng cấu.
:::

::: solution exr:tp-complexify-basis
1. Theo @thm:tp-basis, với cơ sở thực $1, i$ của $\mathbb{C}$, $2n$ tensor $1 \otimes e_k$ và $i \otimes e_k$ lập thành một cơ sở thực của $V_{\mathbb{C}}$. Vậy mọi phần tử đều có dạng $\sum_k a_k (1 \otimes e_k) + \sum_k b_k (i \otimes e_k) = 1 \otimes x + i \otimes y$ với $x = \sum a_k e_k$ và $y = \sum b_k e_k$, và các số thực $a_k$, $b_k$ là duy nhất, nên $x$ và $y$ là duy nhất.
2. Vì $i \otimes e_k = i \cdot (1 \otimes e_k)$, bao tuyến tính phức của các $1 \otimes e_k$ chứa một cơ sở thực và là toàn bộ $V_{\mathbb{C}}$. Nếu $\sum_k (a_k + i b_k) \cdot (1 \otimes e_k) = 0$ với $a_k$, $b_k$ thực, thì $1 \otimes \sum a_k e_k + i \otimes \sum b_k e_k = 0$, và phần 1 cho $\sum a_k e_k = \sum b_k e_k = 0$, nên mọi $a_k$ và $b_k$ đều bằng không.
3. Ta có $T_{\mathbb{C}}(1 \otimes x + i \otimes y) = 1 \otimes Tx + i \otimes Ty$. Đặc biệt $T_{\mathbb{C}}(1 \otimes e_j) = 1 \otimes Te_j = \sum_i a_{ij}\,(1 \otimes e_i)$, trong đó $[a_{ij}]$ là ma trận của $T$.
:::

::: solution exr:tp-kronecker-eigen-proof
Theo @thm:inv-triangularization có các ma trận khả nghịch $P$ và $Q$ với $A = P R P^{-1}$ và $B = Q R' Q^{-1}$, trong đó $R$ và $R'$ là tam giác trên với các đường chéo $\lambda_1, \dots, \lambda_n$ và $\mu_1, \dots, \mu_m$. Theo các quy tắc 1 và 3 của @prop:tp-kronecker-rules,
$$ A \otimes B = (P \otimes Q)(R \otimes R')(P \otimes Q)^{-1}. $$
Ma trận $R \otimes R'$ có các khối $r_{ij} R'$, bằng không ở dưới đường chéo khối, và các khối đường chéo $\lambda_i R'$ của nó là tam giác trên. Vậy $R \otimes R'$ là tam giác trên, với các phần tử đường chéo $\lambda_i \mu_k$. Các ma trận đồng dạng có cùng đa thức đặc trưng, và các trị riêng của một ma trận tam giác là các phần tử đường chéo của nó. Với tổng, cùng phép đồng dạng đó biến $A \otimes I_m + I_n \otimes B$ thành $R \otimes I_m + I_n \otimes R'$, là ma trận tam giác trên với các phần tử đường chéo $\lambda_i + \mu_k$.
:::

::: solution exr:tp-trace-cyclic
1. Với $x \in V$, $ST(x) = S(\alpha(x) w) = \alpha(x)\gamma(w) v$, nên $ST = \Phi(\gamma(w)\, \alpha \otimes v)$ và $\operatorname{tr}(ST) = \gamma(w)\alpha(v)$ theo @prop:tp-trace-contraction. Với $y \in W$, $TS(y) = T(\gamma(y) v) = \gamma(y)\alpha(v) w$, nên $TS = \Phi(\alpha(v)\, \gamma \otimes w)$ và $\operatorname{tr}(TS) = \alpha(v)\gamma(w)$. Hai số này bằng nhau.
2. Ánh xạ $(S, T) \mapsto \operatorname{tr}(ST) - \operatorname{tr}(TS)$ là song tuyến tính. Theo @thm:tp-hom và @prop:tp-sum-of-pure, mọi $S$ và mọi $T$ là tổng của các ánh xạ có dạng như trong phần 1, và theo phần 1 ánh xạ đó bằng không trên các cặp như vậy. Vậy nó bằng không.
3. Phần 2 với $S = AB$ và $T = C$ cho $\operatorname{tr}(ABC) = \operatorname{tr}(CAB)$. Với $A = E_{11}$, $B = E_{12}$ và $C = E_{21}$, $ABC = E_{12}E_{21} = E_{11}$ có vết 1, nhưng $BAC = 0$ vì $E_{12}E_{11} = 0$.
:::

::: solution exr:tp-sym-alt
1. Vì $\sigma^2$ là ánh xạ đồng nhất, $\sigma(t + \sigma t) = t + \sigma t$ và $\sigma(t - \sigma t) = -(t - \sigma t)$. Vậy $t = \frac12(t + \sigma t) + \frac12(t - \sigma t)$ là tổng của một phần tử của $\mathrm{Sym}$ và một phần tử của $\mathrm{Alt}$. Nếu $t$ nằm trong cả hai, thì $t = \sigma t = -t$, nên $2t = 0$ và $t = 0$. Cả hai tập đều là không gian con, vì là hạt nhân của $\sigma - \mathrm{id}$ và $\sigma + \mathrm{id}$.
2. Với $t = \sum t_{ij}\, e_i \otimes e_j$, $\sigma t = \sum t_{ij}\, e_j \otimes e_i$, nên $\sigma t = t$ đúng khi $t_{ij} = t_{ji}$ với mọi $i, j$. Một $t$ như vậy bằng $\sum_{i < j} t_{ij}(e_i \otimes e_j + e_j \otimes e_i) + \sum_i \frac{t_{ii}}{2}(2\, e_i \otimes e_i)$, và các tensor đã liệt kê độc lập vì chúng dùng các tập tensor cơ sở rời nhau. Vậy $\dim \mathrm{Sym} = n(n+1)/2$. Tương tự, $\sigma t = -t$ nghĩa là $t_{ij} = -t_{ji}$, nên $t_{ii} = 0$ và $t = \sum_{i < j} t_{ij}(e_i \otimes e_j - e_j \otimes e_i)$, và $\dim \mathrm{Alt} = n(n-1)/2$. Tổng là $n^2$, đúng như phần 1 cần.
3. Các ma trận đối xứng và các ma trận phản đối xứng ($C^{\mathsf T} = -C$).
4. Trên $\mathbb{F}_2$, $-1 = 1$, nên $\sigma(e_1 \otimes e_1) = e_1 \otimes e_1 = -e_1 \otimes e_1$. Chứng minh của phần 1 chia cho 2, và trên $\mathbb{F}_2$ điều đó không làm được.
:::

::: solution exr:tp-strassen-speed
Các con số phụ thuộc vào máy tính. Trên máy chủ của @fig:tp-strassen-speed, với ngưỡng cắt 64, điểm giao nằm giữa 1024 và 1536. Một ngưỡng cắt nhỏ hơn làm tích Strassen chậm hơn, vì phần lớn công việc hơn rơi vào các phép cộng những khối nhỏ. Một ngưỡng cắt lớn hơn dời điểm giao xuống một chút, miễn là các khối tại ngưỡng cắt vẫn vừa trong bộ nhớ đệm. Cộng vào các ma trận cấp phát trước loại bỏ phần lớn việc cấp phát, và mức tăng tốc tại $n = 2048$ tiến gần hơn tới hệ số $(8/7)^5 \approx 1.95$ mà việc đếm phép nhân cho ra. Một báo cáo cẩn thận nêu rõ bộ xử lý, phiên bản Go, số lần chạy và cách đo thời gian (phép thử lấy kết quả tốt nhất trong ba lần).
:::

::: solution exr:tp-lean-finrank
1. Với `open scoped TensorProduct`:
```lean
example : Module.finrank ℚ ((Fin 2 → ℚ) ⊗[ℚ] (Fin 3 → ℚ)) = 6 := by
  rw [Module.finrank_tensorProduct, Module.finrank_fin_fun, Module.finrank_fin_fun]
```
Sau lần viết lại thứ nhất mục tiêu là `finrank ℚ (Fin 2 → ℚ) * finrank ℚ (Fin 3 → ℚ) = 6`, và hai lần viết lại còn lại biến nó thành `2 * 3 = 6`, mà `rw` đóng lại bằng tính toán.
2. Nó kiểm tra công thức số chiều @eq:tp-dimension trong một trường hợp. Nó không nêu tên cơ sở $e_i \otimes f_j$; cơ sở đó là `Module.Basis.tensorProduct` trong Mathlib.
:::

::: hint exr:tp-lean-trace
Định thức chỉ được định nghĩa trên một vành giao hoán, vì nếu không thì một tích các phần tử dọc theo một hoán vị phụ thuộc vào thứ tự các nhân tử; vết là một tổng và không cần tính giao hoán. Với phần 2, mở `Matrix.trace` và `Matrix.diag`, viết lại các phần tử bằng `Matrix.kronecker_apply`, tách tổng trên các cặp bằng `Fintype.sum_prod_type`, và biến tích của hai tổng thành một tổng kép bằng `Finset.sum_mul_sum`. Một lệnh `simp only` với các bổ đề này sẽ đóng mục tiêu.
:::

::: hint exr:tp-rank-r-vs-c
Phần 2 cho $\det(sS_1 + uS_2) = -s^2 - u^2$, khác không với $(s, u) \ne (0, 0)$ thực. Trong phần 3, $S_1$ và $S_2$ là các tổ hợp của $M_1$ và $M_2$ với các tọa độ của $a_1$ và $a_2$ làm hệ số. Chọn $(s, u)$ với $s a_{11} + u a_{12} = 0$, một phương trình hai ẩn. Trong phần 4, khai triển $z^{\otimes 3}$: phần thực gom các số hạng có một số chẵn nhân tử $i e_2$.
:::

::: hint exr:tp-c-tensor-c
Ánh xạ $(z, w) \mapsto (zw, z\bar w)$ là song tuyến tính thực. Trên cơ sở, $\psi(1 \otimes 1) = (1, 1)$, $\psi(1 \otimes i) = (i, -i)$, $\psi(i \otimes 1) = (i, i)$ và $\psi(i \otimes i) = (-1, 1)$; bốn vectơ này độc lập trên $\mathbb{R}$ trong $\mathbb{C}^2$, không gian có số chiều thực là 4. Với phần 3, hãy thử $\frac12(1 \otimes 1 \mp i \otimes i)$. Với phần 4, $J_{\mathbb{C}} = \mathrm{id} \otimes J$ biến $z \otimes w$ thành $z \otimes iw$, và các trị riêng là $i$ và $-i$.
:::

::: hint exr:tp-winograd
Nguồn: S. Winograd, On multiplication of 2 × 2 matrices [@winograd1971]. J. Landsberg trình bày một cách hiện đại về kết quả này và về các chặn dưới cho các ma trận lớn hơn [@landsberg2012, Chapter 11].
:::

::: hint exr:tp-alphatensor
Nguồn: A. Fawzi và các cộng sự, Discovering faster matrix multiplication algorithms with reinforcement learning [@fawzi2022]. Các phân tích nằm trong kho mã mà bài báo nêu tên. Hãy đánh chỉ số các hàng của $U$, $V$, $W$ bằng các cặp theo cùng thứ tự như bài báo, và nhớ rằng bài báo có thể liệt kê nhân tử $W$ cho chuyển vị của $C$.
:::
