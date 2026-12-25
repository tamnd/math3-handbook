---
title: "Tích nửa trực tiếp"
source: content/G12-lie-groups/01-lie-groups-and-algebras/05-gliea-semidirect.md
source_hash: "1f712247"
translator: agent
reviewed_by: ""
---

A3 đã dựng [[semidirect-product|tích nửa trực tiếp]] của hai nhóm trừu tượng. Điều mới ở đây là bản trơn của nó, đại số Lie của nó, và bốn nhóm trở lại trong cả cuốn sách.

Một phép dời hình của mặt phẳng là $x \mapsto Rx + b$ với $R \in O(2)$ và $b \in \mathbb{R}^2$. Trước hết $x \mapsto R'x + b'$ rồi $x \mapsto Rx + b$ cho $x \mapsto RR'x + (b + Rb')$. Các phép quay tác động lên các phép tịnh tiến (@fig:gliea-semidirect).

::: definition def:gliea-semidirect (Tích nửa trực tiếp của các nhóm Lie) {lean="none: Mathlib có tích nửa trực tiếp của các nhóm, nhưng không có của các nhóm Lie"}
Cho $N$ và $H$ là các nhóm Lie. Với mỗi $h \in H$, cho $\alpha_h$ là một tự đẳng cấu của $N$, với $\alpha_{hh'} = \alpha_h \circ \alpha_{h'}$, sao cho $(h, n) \mapsto \alpha_h(n)$ trơn. **Tích nửa trực tiếp của các nhóm Lie** $N \rtimes H$ là đa tạp $N \times H$ với phép nhân
$$ (n, h)(n', h') = \big( n \, \alpha_h(n'), \, hh' \big) . $$ {#eq:gliea-semidirect}
:::

A3 đã kiểm tra các luật của nhóm (@thm:sdp-semidirect-group). Phép nhân trơn, và $(n, h)^{-1} = (\alpha_{h^{-1}}(n^{-1}), h^{-1})$ cũng vậy. Các phần tử $(n, e)$ tạo thành một nhóm con chuẩn tắc đóng, các phần tử $(e, h)$ tạo thành một nhóm con đóng, và
$$ (e, h)(n, e)(e, h)^{-1} = (\alpha_h(n), e) . $$ {#eq:gliea-conjugation}

::: figure fig:gliea-semidirect {fig=g12-gliea-semidirect width=0.95}
Hai phép dời hình của mặt phẳng viết thành các cặp $(b, R)$, và tích của chúng. Một lá cờ ở gốc tọa độ đánh dấu phần tử đơn vị. Phép dời hình $(b, R)$ xoay nó theo $R$ rồi đưa chân của nó đến $b$. Tích $(b, R)(b', R')$ đưa chân đến $b + Rb'$: phép tịnh tiến thứ hai bị xoay theo $R$.
:::

Các vi phân $a_h = d(\alpha_h)_e$ là các tự đẳng cấu của đại số Lie $\mathfrak{n}$ của $N$, và $a_{hh'} = a_h a_{h'}$. Ánh xạ $h \mapsto a_hY$ trơn: $a_hY$ là giá trị của vi phân của $(h, n) \mapsto \alpha_h(n)$ tại vectơ $(0, Y)$ trên $(h, e)$ (@prop:tgt-global-differential). Vậy $a \colon H \to GL(\mathfrak{n})$ là một đồng cấu giữa các nhóm Lie. Cho $\delta = da_e \colon \mathfrak{h} \to \mathfrak{gl}(\mathfrak{n})$.

::: proposition prop:gliea-semidirect-algebra (Đại số Lie của một tích nửa trực tiếp) {lean="none: Mathlib không có tích nửa trực tiếp của các đại số Lie"}
Mỗi $\delta(A)$ là một [[lie-derivation|phép suy dẫn]] của $\mathfrak{n}$. Đại số Lie của $N \rtimes H$ là $\mathfrak{n} \oplus \mathfrak{h}$ với móc
$$ [(X, A), (Y, B)] = \big( [X, Y] + \delta(A)Y - \delta(B)X, \; [A, B] \big) . $$ {#eq:gliea-semidirect-bracket}
:::

::: proof
Đặt $h = \exp(tA)$ trong $a_h[X, Y] = [a_hX, a_hY]$. Đạo hàm tại $t = 0$ là $\delta(A)[X, Y] = [\delta(A)X, Y] + [X, \delta(A)Y]$. Vậy $\delta(A)$ là một phép suy dẫn.

Các phép bao hàm $n \mapsto (n, e)$ và $h \mapsto (e, h)$ là các đồng cấu. Vậy công thức đúng nếu $A = B = 0$ hoặc $X = Y = 0$. Còn phải chứng minh rằng $[(0, A), (Y, 0)] = (\delta(A)Y, 0)$.

Ta tính các trường bất biến trái tại $(n, h)$. Vì $(n, h)(e, \exp tA) = (n, h\exp tA)$, trường của $(0, A)$ là $(0, A^L)$. Vì $(n, h)(\exp tY, e) = (n\alpha_h(\exp tY), h)$, trường của $(Y, 0)$ là $\big( (a_hY)^L(n), 0 \big)$. Chọn một cơ sở $Y_i$ của $\mathfrak{n}$ và viết $a_hY = \sum_i c_i(h) Y_i$. Khi đó trường thứ hai là $\sum_i c_i(h) W_i$, ở đó $W_i$ là trường $(Y_i^L(n), 0)$. Trường $(0, A^L)$ và $W_i$ tác động lên các thừa số khác nhau, nên móc của chúng bằng $0$ theo @eq:vff-bracket-coordinates. Theo phần 3 của @thm:vff-bracket-jacobi, móc của $(0, A^L)$ và $\sum_i c_iW_i$ là $\sum_i (A^Lc_i) W_i$. Tại $(e, e)$, đó là
$$ \sum_i \frac{d}{dt}\Big|_{t=0} c_i(\exp tA) \, Y_i = \frac{d}{dt}\Big|_{t=0} a_{\exp tA}Y = \delta(A)Y . $$
:::

Nếu $N$ là một không gian vectơ $V$ và $H$ tác động qua một đồng cấu $H \to GL(V)$ thì $\alpha_h$ tuyến tính, $\mathfrak{n} = V$ có móc bằng $0$, và $\delta(A)$ là tác động của $A$ lên $V$.

## Bốn nhóm

**Các phép dời hình của $\mathbb{R}^n$.** $E(n) = \mathbb{R}^n \rtimes O(n)$ có số chiều $n + n(n-1)/2$. Nó là nhóm gồm mọi ánh xạ của $\mathbb{R}^n$ bảo toàn khoảng cách: một ánh xạ như vậy có $f(0) = 0$ thì bảo toàn tích vô hướng, nên nó đưa $\sum x_ie_i$ đến $\sum x_if(e_i)$ và là trực giao. Với $n = 2$, cho $P_1, P_2$ là các phép tịnh tiến và $\Theta$ là phần tử sinh của các phép quay. Khi đó $[\Theta, P_1] = P_2$, $[\Theta, P_2] = -P_1$ và $[P_1, P_2] = 0$.

**Các ánh xạ $x \mapsto ax + b$ với $a > 0$.** Đó là $\mathbb{R} \rtimes \mathbb{R}_{>0}$, ở đó $a$ tác động lên $\mathbb{R}$ bằng phép nhân với $a$. Ta viết $(a, b)$ với hệ số co giãn đứng trước, như trong G4, ở đó $(a, b)$ là ma trận $\begin{pmatrix} a & b \\ 0 & 1 \end{pmatrix}$. Đại số Lie có cơ sở $v_1$ (co giãn) và $v_2$ (tịnh tiến) với $[v_1, v_2] = v_2$. @fig:gliea-axb cho thấy các trường của nó.

::: figure fig:gliea-axb {fig=g12-gliea-axb width=1.0}
Nhóm các ánh xạ $ax + b$ xem như nửa mặt phẳng $a > 0$, với $b$ hướng sang phải và $a$ hướng lên trên. (a) Các trường bất biến trái $v_1^L = a \, \partial_a$ và $v_2^L = a \, \partial_b$ có độ dài tăng theo $a$. (b) Các trường bất biến phải là $v_1^R = a \, \partial_a + b \, \partial_b$ và $v_2^R = \partial_b$. Tại $e = (1, 0)$, điểm được đánh dấu, hai cặp trùng nhau.
:::

**Nhóm Poincaré.** Cho $\mathbb{R}^{1,3}$ là $\mathbb{R}^4$ với dạng $I_{1,3}$ và các tọa độ $x_0$ (thời gian), $x_1, x_2, x_3$. **Nhóm Poincaré** là $\mathbb{R}^{1,3} \rtimes O(1, 3)$, có số chiều $4 + 6 = 10$. Một số sách dùng tên này cho thành phần đơn vị của nó.

**Nhóm Heisenberg.** **Nhóm Heisenberg** $\mathrm{Heis}$ là $\mathbb{R}^3$ với
$$ (x, y, z)(x', y', z') = (x + x', \, y + y', \, z + z' + xy') , $$ {#eq:gliea-heisenberg}
tức là phép nhân của các ma trận $\begin{pmatrix} 1 & x & z \\ 0 & 1 & y \\ 0 & 0 & 1 \end{pmatrix}$. Nó là $\mathbb{R}^2 \rtimes \mathbb{R}$, ở đó $x$ tác động bởi $\alpha_x(y, z) = (y, z + xy)$. Đại số Lie của nó là $\mathfrak{n}_3$ của A9 (@def:lalg-heisenberg), với $[x, y] = z$ cho ba vectơ cơ sở.

::: example ex:gliea-poincare (Một phép tăng tốc và một phép tịnh tiến)
Cho $P_0, \dots, P_3$ là các phép tịnh tiến dọc theo các trục của $\mathbb{R}^{1,3}$. Phép tăng tốc $B_s$ có các phần tử $\cosh s$ trên đường chéo và $\sinh s$ ngoài đường chéo trong các tọa độ $x_0, x_1$. Phần tử sinh $K_1$ của nó đưa $e_0$ đến $e_1$ và $e_1$ đến $e_0$. Vậy @eq:gliea-semidirect-bracket cho
$$ [K_1, P_1] = P_0 , \qquad [K_1, P_0] = P_1 . $$
Cho $T_c$ là phép tịnh tiến theo $c$. Trong nhóm, @eq:gliea-conjugation cho $B_sT_{e_1}B_s^{-1} = T_c$ với $c = (\sinh s, \cosh s, 0, 0)$. Phép tăng tốc biến một phép dịch trong không gian thành một phép dịch có một phần trong thời gian. Trong vật lý, $P_1$ ứng với động lượng dọc theo $x_1$ và $P_0$ ứng với năng lượng. Vậy móc của một phép tăng tốc với động lượng cho năng lượng.
:::

::: check chk:gliea-semidirect
1. Tìm $(b, R)^{-1}$ trong $E(n)$.
2. Với những tác động $\alpha$ nào thì $N \rtimes H$ là tích $N \times H$ của các nhóm, với ánh xạ đồng nhất làm đẳng cấu?
3. Dùng @eq:gliea-semidirect-bracket để tính $[(b, A), (b', A')]$ trong đại số Lie của $E(n)$.
:::
