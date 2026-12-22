---
title: "Lời giải"
source: content/G7-algebraic-varieties/10-grassmannians/solutions.md
source_hash: "f3fcae04"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:grsm-opening
1. Các vectơ riêng là $(1, 0)$ ứng với trị riêng $2$ và $(0, 1)$ ứng với trị riêng $3$. Các đường cắt chung là $T_{(1, 0)} = \{ [s : 0 : t : 0] \}$ và $T_{(0, 1)} = \{ [0 : s : 0 : t] \}$. Chúng cắt $L_4$ ở chỗ $s/t$ là trị riêng, tức là tại $[2 : 0 : 1 : 0]$ và $[0 : 3 : 0 : 1]$.
2. Một điểm chung của $L_3$ và $L_4$ là một điểm $[v : v]$ với $v = Av$ và $v \ne 0$. Nó tồn tại khi và chỉ khi $1$ là một trị riêng của $A$. Một điểm chung của $L_1$ và $L_4$ là một điểm $[0 : v]$ với $Av = 0$ và $v \ne 0$. Nó tồn tại khi và chỉ khi $\det A = 0$.
3. Trong đặc số $5$ ta có $x^2 - x - 1 = (x - 3)^2$, vì $9 = -1$ và $-6 = -1$. Vậy $3$ là trị riêng duy nhất. Ma trận $A$ không là ma trận vô hướng, nên nó có một đường thẳng riêng, và có đúng một đường thẳng cắt cả bốn đường.
:::

::: answer chk:grsm-variety
1. Đường thẳng đi qua các điểm tọa độ $[e_i]$ và $[e_j]$ chỉ có tọa độ $p_{ij} \ne 0$. Có $6$ đường thẳng như thế, vì một điểm của đa tạp Grassmann xác định đường thẳng.
2. Hệ thức đúng, vì $-1 + 1 = 0$. Với $a = 0$ và $b = 2$, @alg:grsm-plucker cho các điểm $[0 : 0 : 1 : 1]$ và $[-1 : -1 : 0 : 0]$. Vậy đó là đường thẳng đi qua $[0 : 0 : 1 : 1]$ và $[1 : 1 : 0 : 0]$.
:::

::: answer chk:grsm-klein
1. Trong cả hai vectơ mỗi tích trong $Q$ có một nhân tử $0$, nên $Q = 0$ và cả hai đường thẳng tồn tại. Mọi tích trong $B$ cũng bằng $0$, nên hai đường thẳng cắt nhau. Đường thứ nhất đi qua $[0 : 1 : 0 : 0]$ và $[-1 : 0 : 0 : 1]$, đường thứ hai đi qua $[0 : 0 : 0 : 1]$ và $[1 : 1 : 0 : 0]$. Điểm chung là $[1 : 1 : 0 : -1]$.
2. Cho các đường thẳng khác nhau. Hai trong số chúng cắt nhau tại một điểm $a$ và sinh ra một mặt phẳng $h$. Đường thứ ba cắt cả hai. Nếu nó không chứa $a$ thì nó cắt chúng tại hai điểm khác nhau của $h$, nên nó nằm trong $h$. Nếu hai trong các đường thẳng bằng nhau thì khẳng định đúng, vì hai đường thẳng cắt nhau nằm trong một mặt phẳng.
3. Vô hạn. Các mặt phẳng $\Pi_a$ chứa đường thẳng $L$ với mỗi điểm $a \in L$, và các mặt phẳng $\Pi_h$ chứa nó với mỗi mặt phẳng $h \supset L$. Vậy điểm $L$ của mặt bậc hai nằm trên hai họ mặt phẳng, một họ ứng với các điểm trên $L$ và một họ ứng với các mặt phẳng qua $L$. Mỗi họ được tham số hóa bởi một $\mathbb{P}^1$.
:::

::: answer chk:grsm-incidence
1. Số chiều là $5$. Trên một điểm $x$ có các mặt phẳng đi qua $x$, một $\mathbb{P}^2$, và trên một mặt phẳng có các điểm của nó, một $\mathbb{P}^2$. Cả hai cách cho $3 + 2$.
2. Theo phần 2 của @prop:grsm-incidence với $r = 3$ có $\binom{d + 2}{2}$ điều kiện. Các dạng bậc $d$ bằng $0$ trên mặt phẳng $x_0 = 0$ là các tích của $x_0$ với một dạng bậc $d - 1$. Vậy số các điều kiện là $\binom{d + 3}{3} - \binom{d + 2}{3}$, và đây là cùng một số.
3. Ta chờ đợi $4 - 2 = 2$. Với hai đường thẳng chéo nhau $L$ và $L'$, ánh xạ $L \times L' \to \mathrm{Gr}(2, 4)$ đưa $([u], [v])$ đến $[u \wedge v]$ là một cấu xạ. Nó là đơn ánh, vì một đường thẳng cắt cả hai và không bằng $L$ hay $L'$ cắt mỗi đường tại một điểm. Ảnh của nó là tập các đường thẳng cắt cả hai. Ảnh này đóng và bất khả quy, và số chiều của nó là $\dim(L \times L') = 2$ (@thm:vdim-fibres).
:::

::: answer chk:grsm-lines
1. Với $d = 4$ ta có $\dim J = N - 1$. Vậy $\pi(J)$ không thể là cả không gian, và thớ hữu hạn không giúp được gì.
2. Có. Phép chiếu $\pi$ đưa tập đóng thành tập đóng, vì $J$ là xạ ảnh. Vậy tập các $[F]$ với $\dim \pi^{-1}([F]) \ge 1$ là đóng theo @cor:vdim-semicontinuous. Nó không chứa $[xyz - w^3]$. Phần bù của nó là tập mở mà ta cần.
3. Với $n = 5$ và $d = 3$ con số là $2 \cdot 3 - 4 = 2$.
:::

::: answer chk:grsm-schubert
1. Phép rút gọn hàng cho ma trận bậc thang rút gọn
$$ \begin{pmatrix} 0 & 1 & 0 & 1 \\ 0 & 0 & 1 & -1 \end{pmatrix} . $$
Các phần tử trụ nằm trong các cột $1$ và $2$, nên đường thẳng nằm trong $C_{12}$.
2. Với $01, 02, 03, 04, 12, 13, 14, 23, 24, 34$ các số $d(I)$ là $6, 5, 4, 3, 4, 3, 2, 2, 1, 0$. Với $q = 2$ tổng là $64 + 32 + 16 + 8 + 16 + 8 + 4 + 4 + 2 + 1 = 155$. Công thức tích cũng cho $(31 \cdot 30)/(3 \cdot 2) = 155$.
3. Đây là các đường thẳng nằm ngoài $C_{01}$, nên số của chúng là $q^3 + 2q^2 + q + 1$.
:::

::: answer chk:grsm-four-lines
1. Các đường thẳng $u = \lambda v$ của mặt bậc hai, cùng với $v = 0$, lập thành họ của $L_1$. Vậy với $L_4 \ne L_2$ ma trận $A = \lambda$ là một ma trận vô hướng. Mọi đường cắt chung của ba đường thẳng đầu đều cắt $L_4$, và có vô hạn đường như thế.
2. Bây giờ $b_{12} = b_{13} = 0$, nên $x = y = 0$ và $\Delta = z^2 = (b_{14}b_{23})^2$. Nếu $L_1$ và $L_4$ chéo nhau, và $L_2$ và $L_3$ chéo nhau, thì có đúng hai đường thẳng cắt cả bốn đường. Trong các trường hợp khác $\Delta = 0$, và phần 1 của định lý không áp dụng được.
3. Ta có $\sigma_1^3 = \sigma_1\sigma_2 + \sigma_1\sigma_{11} = 2\sigma_{21}$. Các đường cắt chung của ba đường thẳng tổng quát lập thành một đường cong trong mặt bậc hai Klein. Đường cong này được tính như hai chùm: hai trong các đường thẳng của nó cắt một đường thẳng thứ tư tổng quát. Theo @ex:grsm-four-equations đường cong này là một đường conic.
:::

## Bài tập

::: solution exr:grsm-two-lines
Đường thẳng thứ nhất đi qua $[1 : 0 : 1 : 0]$ và $[0 : 1 : 0 : -1]$. Vậy $p_{02} = p_{13} = 0$ và
$$ p_{01} = 1 , \qquad p_{03} = 1 \cdot (-1) - 0 = -1 , \qquad p_{12} = 0 - 1 \cdot 1 = -1 , \qquad p_{23} = 1 \cdot (-1) - 0 = -1 . $$

Đường thẳng thứ hai đi qua $[0 : 1 : -1 : 0]$ và $[0 : 1 : 0 : -1]$. Vậy $p'_{01} = p'_{02} = p'_{03} = 0$ và
$$ p'_{12} = 1 \cdot 0 - (-1) \cdot 1 = 1 , \qquad p'_{13} = 1 \cdot (-1) - 0 \cdot 1 = -1 , \qquad p'_{23} = (-1)(-1) - 0 = 1 . $$
Trong $B(p, p')$ chỉ còn lại các số hạng với $p'_{12}$, $p'_{13}$ và $p'_{23}$. Vậy $B(p, p') = p_{01}p'_{23} - p_{02}p'_{13} + p_{03}p'_{12} = 1 - 0 - 1 = 0$, và hai đường thẳng cắt nhau. Điểm chung là $[0 : 1 : 0 : -1]$.
:::

::: solution exr:grsm-dimension
Số chiều là $3 \cdot 4 = 12$, và có $\binom{7}{3} = 35$ tọa độ, nên $\mathrm{Gr}(3, 7) \subset \mathbb{P}^{34}$. Phương trình $r(7 - r) = 12$ có các nghiệm $r = 3$ và $r = 4$. Vậy $\mathrm{Gr}(4, 7)$ là đa tạp khác duy nhất. Theo @exr:grsm-dual hai đa tạp này thậm chí đẳng cấu với nhau.
:::

::: solution exr:grsm-point-plane
Các đường thẳng đi qua $a$ có các tọa độ của $w \wedge x$ với $w = (1, 0, 2, 0)$ và $x \in k^4$:
$$ p_{01} = x_1 , \quad p_{02} = x_2 - 2x_0 , \quad p_{03} = x_3 , \quad p_{12} = -2x_1 , \quad p_{13} = 0 , \quad p_{23} = 2x_3 . $$
Vậy mặt phẳng $\Pi_a$ được cho bởi
$$ p_{12} = -2p_{01} , \qquad p_{13} = 0 , \qquad p_{23} = 2p_{03} , $$
và $p_{01}, p_{02}, p_{03}$ là các tọa độ trên nó. Ba phương trình này độc lập, nên chúng mô tả một mặt phẳng, và mặt phẳng ấy chứa mặt phẳng $\Pi_a$. Trên nó, $Q = p_{01} \cdot 2p_{03} - p_{02} \cdot 0 + p_{03} \cdot (-2p_{01}) = 0$.

Một đường thẳng đi qua $a$ và $[x]$ nằm trong mặt phẳng $x_1 = 0$ khi và chỉ khi $x_1 = 0$, tức là $p_{01} = 0$. Vậy các đường thẳng này lập thành đường thẳng $p_{01} = 0$ trong $\Pi_a$, một chùm.
:::

::: solution exr:grsm-f7
Các ô có $7^4, 7^3, 7^2, 7^2, 7, 1$ điểm. Tổng là $2401 + 343 + 49 + 49 + 7 + 1 = 2850$.

Với cách đếm thứ hai, $\mathbb{P}^3$ có $1 + 7 + 49 + 343 = 400$ điểm trên $\mathbb{F}_7$. Các đường thẳng đi qua một điểm tương ứng với các điểm của một $\mathbb{P}^2$, nên có $57$ đường. Mỗi đường thẳng có $8$ điểm. Vậy số các đường thẳng là $400 \cdot 57/8 = 50 \cdot 57 = 2850$.
:::

::: solution exr:grsm-dual
Dạng $\sum_j x_jy_j$ không suy biến. Vậy $\dim W^\perp = n - r$ và $(W^\perp)^\perp = W$. Do đó ánh xạ là song ánh, và ánh xạ ngược của nó là ánh xạ cùng loại từ $\mathrm{Gr}(n - r, n)$. Chỉ cần chứng minh rằng mọi ánh xạ như thế là một cấu xạ, và có thể làm điều này trên các bản đồ $G_I$.

Cho $I$ là một tập gồm $r$ số cột và $I^c$ là phần bù của nó. Cho $W \in G_I$ có ma trận $X$ của @prop:grsm-charts, với ma trận đơn vị trong các cột $I$ và các phần tử $x_{ij}$ với $i \in I$, $j \in I^c$. Ở đây ta đánh số các hàng bằng các phần tử của $I$. Với $j \in I^c$ gọi $y_j$ là vectơ có phần tử $1$ trong cột $j$, phần tử $-x_{ij}$ trong cột $i$ với mỗi $i \in I$, và $0$ trong các cột khác. Tích của $y_j$ với hàng $i$ của $X$ là $-x_{ij} + x_{ij} = 0$. Vậy $n - r$ vectơ $y_j$ nằm trong $W^\perp$. Chúng độc lập, nên chúng là một cơ sở. Chúng lập thành ma trận của $W^\perp$ trong bản đồ $G_{I^c}$. Trong các tọa độ của các bản đồ ánh xạ là $x_{ij} \mapsto -x_{ij}$, và đây là một cấu xạ.

Bây giờ cho $r = 2$ và $n = 4$. Nếu $a = [w]$ thì các đường thẳng $\mathbb{P}(W)$ đi qua $a$ là các đường có $w \in W$, tức là $W^\perp \subset w^\perp$. Vậy $\Pi_a$ được đưa đến $\Pi_h$ với $h = \mathbb{P}(w^\perp)$. Tương tự, $\Pi_h$ được đưa đến một mặt phẳng $\Pi_a$. Ánh xạ đổi chỗ hai họ.
:::

::: solution exr:grsm-cone
Một ma trận $g \in \mathrm{GL}_4(k)$ tác động trên $\mathbb{P}^5$ bằng một ánh xạ xạ ảnh. Ánh xạ này đưa $\mathrm{Gr}(2, 4)$ vào chính nó, và đưa các đường thẳng cắt nhau thành các đường thẳng cắt nhau. Vậy ta có thể giả sử $L$ là đường thẳng $x_0 = x_1 = 0$. Tọa độ duy nhất khác $0$ của nó là $p_{23}$. Theo phần 2 của @prop:grsm-klein, một đường thẳng với các tọa độ $x_{ij}$ nằm trong $Y$ khi và chỉ khi $x_{01} = 0$. Vậy $Y$ là tập con của $\mathbb{P}^4$ với các tọa độ $x_{02}, x_{03}, x_{12}, x_{13}, x_{23}$ được cho bởi
$$ g = x_{03}x_{12} - x_{02}x_{13} = 0 . $$
Xem như một đa thức theo $x_{03}$, $g$ có bậc $1$, và các hệ số $x_{12}$ và $-x_{02}x_{13}$ của nó không có nhân tử chung. Vậy $g$ bất khả quy. Do đó $Y$ bất khả quy, có số chiều $3$, và $I(Y) = (g)$ (@thm:pvar-nullstellensatz).

Vì $I(Y) = (g)$, một điểm của $Y$ là kỳ dị khi và chỉ khi mọi đạo hàm riêng của $g$ bằng $0$ tại đó (@def:tspc-projective: nếu không thì không gian tiếp xúc xạ ảnh có số chiều $3$). Các đạo hàm là $x_{12}$, $x_{03}$, $-x_{13}$, $-x_{02}$, và $0$ đối với $x_{23}$. Không điểm chung duy nhất của chúng là điểm có $x_{02} = x_{03} = x_{12} = x_{13} = 0$. Đó là điểm $L$.

Từ đây ta thấy được hình dạng của $Y$. Biến $x_{23}$ không có mặt trong $g$. Vậy $Y$ là một mặt nón với đỉnh $L$ trên mặt bậc hai $x_{03}x_{12} = x_{02}x_{13}$ trong $\mathbb{P}^3$.
:::

::: solution exr:grsm-incidence
Gọi tập đó là $J$. Cho $W \in G_I$, và gọi $X$ là ma trận của nó trong bản đồ, với các hàng $X_1, \dots, X_r$.

*Đóng.* Ta có $F = 0$ trên $W$ khi và chỉ khi dạng $F(t_1X_1 + \dots + t_rX_r)$ theo các biến $t_1, \dots, t_r$ bằng $0$. Ở đây ta dùng rằng $k$ vô hạn. Các hệ số của dạng này là các đa thức theo các phần tử $x_{lj}$ của $X$ và theo các hệ số của $F$, và chúng tuyến tính theo các hệ số của $F$. Vậy theo phần 4 của @prop:mrat-product, $J \cap (G_I \times \mathbb{P}(S_d))$ đóng trong $G_I \times \mathbb{P}(S_d)$. Các tập mở $G_I \times \mathbb{P}(S_d)$ phủ tích. Vậy $J$ đóng, và nó là một đa tạp xạ ảnh.

*Các thớ.* Cho trước $W$, chọn một cơ sở của $k^n$ có $r$ vectơ đầu là một cơ sở của $W$. Trong các tọa độ $y_1, \dots, y_n$ ứng với cơ sở này, việc thu hẹp một dạng lên $W$ là phép thế $y_{r + 1} = \dots = y_n = 0$. Đây là một ánh xạ tuyến tính toàn ánh từ $S_d$ đến không gian các dạng bậc $d$ theo $y_1, \dots, y_r$, và không gian này có số chiều $\binom{r - 1 + d}{d}$. Hạt nhân chứa $y_n^d$, vì $r < n$, nên nó khác $0$. Do đó thớ của $J \to \mathrm{Gr}(r, n)$ trên $W$ là một không gian xạ ảnh, một không gian con tuyến tính của $\mathbb{P}(S_d)$, có số chiều $\dim \mathbb{P}(S_d) - \binom{r - 1 + d}{d} \ge 0$. Số này không phụ thuộc vào $W$.

*Kết luận.* Phép chiếu là toàn ánh, $\mathrm{Gr}(r, n)$ bất khả quy, có số chiều $r(n - r)$, và các thớ bất khả quy có cùng một số chiều. Vậy @thm:vdim-irreducible cho thấy $J$ bất khả quy, có số chiều như trong @eq:grsm-incidence-dim.
:::

::: solution exr:grsm-quadric-line
Ta tìm một không gian con số chiều $2$ trong $k^4$ mà trên đó $F$ bằng $0$. Hàm $\beta$ là một dạng song tuyến tính đối xứng, và $\beta(x, x) = F(2x) - 2F(x) = 2F(x)$. Hơn nữa
$$ F(sx + ty) = s^2F(x) + st\,\beta(x, y) + t^2F(y) . $$
Tập $V(F)$ khác rỗng (@thm:vdim-hypersurface). Cho $p \ne 0$ với $F(p) = 0$, và gọi $p^\perp$ là không gian mọi $x$ có $\beta(p, x) = 0$. Nó được cho bởi một phương trình tuyến tính, nên số chiều của nó ít nhất là $3$. Nó chứa $p$, vì $\beta(p, p) = 2F(p) = 0$.

Vậy có một không gian con $E \subset p^\perp$ có số chiều $2$ và không chứa $p$. Thu hẹp của $F$ lên $E$ là một dạng bậc $2$ theo hai biến, hoặc nó bằng $0$. Trong cả hai trường hợp nó có một không điểm $e \in E$ với $e \ne 0$ (@prop:pvar-line-hypersurface). Khi đó $p$ và $e$ độc lập, và $F(sp + te) = 0$ với mọi $s, t$, vì $F(p) = \beta(p, e) = F(e) = 0$. Vậy đường thẳng đi qua $[p]$ và $[e]$ nằm trong $V(F)$. Chứng minh này đúng trong mọi đặc số.
:::

::: solution exr:grsm-full-flags
1. Với $1 \le m \le n - 1$ đặt $Y_m = \mathrm{Fl}(1, \dots, m; n)$. Khi đó $Y_1 = \mathbb{P}^{n - 1}$ và $Y_{n - 1} = \mathrm{Fl}_n$. Phép chiếu $Y_{m + 1} \to Y_m$ bỏ đi $W_{m + 1}$. Nó là một cấu xạ của các đa tạp xạ ảnh, và nó là toàn ánh. Thớ trên $(W_1, \dots, W_m)$ là tập mọi $W_{m + 1} \supset W_m$ có số chiều $m + 1$. Nếu $\omega$ là tích ngoài của một cơ sở của $W_m$ thì đó là các điểm $[\omega \wedge v]$ với $v \notin W_m$. Chúng lập thành không gian xạ ảnh của ảnh của ánh xạ tuyến tính $v \mapsto \omega \wedge v$. Ánh xạ này có hạt nhân $W_m$ (@cor:wedge-span), nên ảnh có số chiều $n - m$. Vậy thớ bất khả quy, có số chiều $n - m - 1$.

   Theo @thm:vdim-irreducible mọi $Y_m$ đều bất khả quy, và
$$ \dim \mathrm{Fl}_n = (n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2} . $$
2. Một cờ được chọn theo cùng các bước ấy. Khi cho trước $W_m$, các không gian con $W_{m + 1}$ của $\mathbb{F}_q^n$ chứa nó tương ứng với các đường thẳng đi qua $0$ trong $\mathbb{F}_q^n/W_m$, một không gian có số chiều $n - m$. Có $(q^{n - m} - 1)/(q - 1)$ đường như thế. Với $m = 0, 1, \dots, n - 2$ ta được các nhân tử với $j = n, n - 1, \dots, 2$. Nhân tử ứng với $j = 1$ là $1$.
:::

::: solution exr:grsm-ideal
1. Xem như một đa thức theo $p_{01}$, $Q$ có bậc $1$, với các hệ số $p_{23}$ và $-p_{02}p_{13} + p_{03}p_{12}$. Biến $p_{23}$ bất khả quy và không chia hết hệ số thứ hai. Vậy các hệ số không có nhân tử chung, và $Q$ bất khả quy. Do đó $(Q)$ là một iđêan nguyên tố, vì $R$ có tính phân tích duy nhất, và nó bằng căn của nó. Theo @prop:grsm-klein và @thm:pvar-nullstellensatz, $I(\mathrm{Gr}(2, 4)) = I(V(Q)) = (Q)$.
2. Hệ thức Plücker nói rằng $Q \in \ker \varphi$. Bây giờ cho $f \in \ker \varphi$. Đồng cấu $\varphi$ đưa các dạng bậc $d$ thành các dạng bậc $2d$. Vậy mỗi thành phần thuần nhất của $f$ nằm trong hạt nhân, và ta có thể giả sử $f$ là một dạng. Với mọi cặp $(u, v)$ các vectơ độc lập trong $k^4$ ta có $f(p(u, v)) = 0$. Vậy $f$ bằng $0$ tại mọi điểm của $\mathrm{Gr}(2, 4)$, và phần 1 cho $f \in (Q)$. (Một hằng số $f$ khác không thì không nằm trong hạt nhân.)
3. Các dạng bậc $d$ trong iđêan $(Q)$ là các tích $Qg$ với $g$ có bậc $d - 2$, và $g$ được xác định bởi $Qg$. Vậy số chiều là
$$ \binom{d + 5}{5} - \binom{d + 3}{5} , $$
   trong đó số thứ hai bằng $0$ với $d < 2$. Với $d = 1$ nó là $6$, và với $d = 2$ nó là $21 - 1 = 20$.
:::

::: solution exr:grsm-quadric-conics
1. Theo @exr:grsm-quadric-line có một đường thẳng trong $X$, và ta chọn các tọa độ sao cho nó là $x_0 = x_1 = 0$. Khi đó mọi đơn thức của $F$ chứa $x_0$ hoặc $x_1$. Vậy $F = x_0A + x_1B$ với các dạng tuyến tính $A$ và $B$. Các đạo hàm của $F$ là các tổ hợp của $x_0, x_1, A, B$ với các hệ số trong $k$ hoặc trong các dạng tuyến tính, và mỗi số hạng chứa một trong bốn dạng $x_0, x_1, A, B$. Nếu bốn dạng tuyến tính này phụ thuộc thì chúng có một không điểm chung trong $\mathbb{P}^3$. Tại đó $F$ và mọi đạo hàm của nó bằng $0$, nhưng $F$ là một dạng trơn. Vậy bốn dạng này độc lập, và ta có thể lấy các tọa độ mới $u_0 = x_0$, $v_1 = A$, $u_1 = x_1$, $v_0 = -B$. Khi đó $F = u_0v_1 - u_1v_0$.
2. Một điểm $[u : v]$ nằm trên $X$ khi và chỉ khi $u$ và $v$ tỉ lệ với nhau, tức là $[u : v] = [sa : ta]$ với $a \in k^2$, $a \ne 0$ và $[s : t] \in \mathbb{P}^1$. Vậy $X$ chứa các đường thẳng
$$ T_a = \{ [sa : ta] : [s : t] \in \mathbb{P}^1 \} , \qquad L_{[s : t]} = \{ [sb : tb] : b \in k^2 , \ b \ne 0 \} . $$

   *Không có đường thẳng nào khác.* Cho một đường thẳng trong $X$ đi qua các điểm khác nhau $[sa : ta]$ và $[s'b : t'b]$. Mọi điểm $[sa + s'cb : ta + t'cb]$ với $c \in k$ đều nằm trên $X$. Vậy định thức của hai vectơ $sa + s'cb$ và $ta + t'cb$ của $k^2$ bằng $0$. Nó bằng $c(st' - s't)\det(a, b)$. Do đó $[s : t] = [s' : t']$, hoặc $a$ và $b$ tỉ lệ với nhau. Trong trường hợp thứ nhất đường thẳng là $L_{[s : t]}$, trong trường hợp thứ hai nó là $T_a$.

   *Các tọa độ.* Như trong @ex:grsm-four-equations, đặt $x_0 = u_0$, $x_1 = u_1$, $x_2 = v_0$, $x_3 = v_1$. Với $a = (a_0, a_1)$ đường thẳng $T_a$ đi qua $[a : 0]$ và $[0 : a]$, nên
$$ p_{01} = p_{23} = 0 , \quad p_{02} = a_0^2 , \quad p_{03} = p_{12} = a_0a_1 , \quad p_{13} = a_1^2 . $$
   Đây là các điểm của đường conic $p_{02}p_{13} = p_{03}^2$ trong mặt phẳng $p_{01} = p_{23} = 0$, $p_{03} = p_{12}$. Đường thẳng $L_{[s : t]}$ đi qua $[s : 0 : t : 0]$ và $[0 : s : 0 : t]$, nên
$$ p_{02} = p_{13} = 0 , \quad p_{01} = s^2 , \quad p_{03} = st , \quad p_{12} = -st , \quad p_{23} = t^2 . $$
   Đây là các điểm của đường conic $p_{01}p_{23} = p_{03}^2$ trong mặt phẳng $p_{02} = p_{13} = 0$, $p_{12} = -p_{03}$. Trên đường conic thứ nhất $p_{02}$ hoặc $p_{13}$ khác $0$, còn trên đường thứ hai cả hai đều bằng $0$. Vậy hai đường conic rời nhau.
:::

::: solution exr:grsm-chow
Viết $\bar R = R/(Q)$. Theo @exr:grsm-ideal đây là một miền nguyên, và các dạng của nó là các dạng trong $R$ xem như các hàm trên $\mathrm{Gr}(2, 4)$.

1. Theo @prop:grsm-meeting, $Z$ đóng và bất khả quy, có số chiều $3$. *Kế hoạch.* Trên một bản đồ $Z$ là một siêu mặt trong $\mathbb{A}^4$, nên nó có một phương trình ở đó. Ta làm cho phương trình này thuần nhất, rồi chứng minh rằng không có gì bị mất ở vô cực.

   Có một tọa độ $p_{ij}$ không bằng $0$ trên toàn bộ $Z$. Ta đánh số các tọa độ của $k^4$ sao cho đó là $p_{01}$. Tập $Z' = Z \cap G_{01}$ là một tập con mở khác rỗng của $Z$, nên nó bất khả quy, có số chiều $3$, và nó đóng trong $G_{01} \cong \mathbb{A}^4$. Lấy một đa thức $f \ne 0$ trong $k[\mathbb{A}^4]$ bằng $0$ trên $Z'$. Một nhân tử bất khả quy $g$ của nó bằng $0$ trên $Z'$, vì $Z'$ bất khả quy. Vậy $Z' \subseteq V(g)$. Cả hai tập đều bất khả quy, có số chiều $3$, nên $Z' = V(g)$, và $I(Z') = (g)$ (@prop:avar-hypersurface).

   Các tọa độ trên $G_{01}$ là $p_{02}/p_{01}$, $p_{03}/p_{01}$, $p_{12}/p_{01}$, $p_{13}/p_{01}$ sai khác dấu, và $p_{23}/p_{01}$ là một đa thức theo chúng. Vậy $g = G/p_{01}^e$ với một dạng $G \in \bar R$ bậc $e$. Ta lấy $e \ge 0$ nhỏ nhất có thể. Khi đó $p_{01}$ không chia hết $G$ trong $\bar R$, hoặc $e = 0$. Trường hợp $e = 0$ không thể xảy ra, vì $g$ không là hằng số.

   Phần tử $p_{01}$ là một phần tử nguyên tố của $\bar R$. Thật vậy, $\bar R/(p_{01}) = R/(p_{01}, p_{02}p_{13} - p_{03}p_{12})$. Đây là một vành đa thức theo năm biến modulo một đa thức bất khả quy, nên nó là một miền nguyên.

   Bây giờ cho $H \in \bar R$ là một dạng bậc $m$ bằng $0$ trên $Z$. Khi đó $H/p_{01}^m$ bằng $0$ trên $Z'$, nên nó là một bội của $g$ trong $k[G_{01}]$. Sau khi nhân với các lũy thừa của $p_{01}$ ta được $p_{01}^NH = GA$ trong $\bar R$ với một dạng $A$ và $N \ge 0$. Vì $p_{01}$ là nguyên tố và không chia hết $G$, nó chia hết $A$ nếu $N \ge 1$. Ta giản ước lần lượt từng nhân tử $p_{01}$ và được $H = GA'$. Vậy $H$ là một bội của $G$. Ngược lại, $G$ bằng $0$ trên $Z'$, tập này trù mật trong $Z$, nên $G$ bằng $0$ trên $Z$.

   Vậy iđêan của $Z$ trong $\bar R$ được sinh bởi $G$. Tập đóng $Z$ là tập không điểm của iđêan của nó, nên nó là tập không điểm của $G$ trên $\mathrm{Gr}(2, 4)$.

2. *Kế hoạch.* Các cờ $(a, h)$ gồm một điểm trong một mặt phẳng lập thành một đa tạp bất khả quy $\mathcal{F} = \mathrm{Fl}(1, 3; 4)$ có số chiều $3 + 2 = 5$. Ta sẽ loại ra một tập đóng có số chiều nhiều nhất là $4$. Ta chứng minh rằng bên ngoài tập này dạng $G$ có $e$ không điểm đơn trên chùm $(a, h)$, và các không điểm này tương ứng với các điểm của $C \cap h$.

   *Các không điểm là các điểm của $C \cap h$.* Nếu $a \notin C$ thì các đường thẳng của chùm $(a, h)$ nằm trong $Z$ là các đường thẳng nối $a$ với các điểm của $C \cap h$. Giả sử $C \not\subset h$, khi đó $C \cap h$ hữu hạn, và giả sử $a$ không nằm trên một đường thẳng nào đi qua hai điểm của $C \cap h$. Khi đó các điểm khác nhau của $C \cap h$ cho các đường thẳng khác nhau của chùm. Vậy số các đường thẳng của chùm nằm trong $Z$ là $\lvert C \cap h \rvert$.

   Các cờ không có các tính chất này lập thành một tập có số chiều nhiều nhất là $4$. Nếu $a \in C$ thì có $1 + 2 = 3$ tham số. Bây giờ cho $a$ nằm trên đường thẳng đi qua hai điểm khác nhau $c, c' \in C \cap h$. Có $2$ tham số cho $(c, c')$, $1$ cho mặt phẳng $h$ đi qua cả hai và $1$ cho điểm $a$ trên đường thẳng, nên tất cả có $4$ tham số. Nếu $C \subset h$ thì hoặc $C$ là một đường thẳng, với $1$ tham số cho $h$ và $2$ cho $a$, hoặc chỉ có một mặt phẳng $h$ như thế, với $2$ tham số cho $a$. Trong mỗi trường hợp tập đó là ảnh của một đa tạp có số chiều này.

   *Các không điểm đơn.* Một chùm là một đường thẳng trong $\mathbb{P}^5$, nên thu hẹp của $G$ lên nó là một dạng bậc $e$ theo hai biến. Gọi $\mathcal{W}$ là tập các bộ ba $(L, a, h)$ với $a \in L \subset h$ và $L \in Z$. Thớ của $\mathcal{W} \to Z$ trên $L$ là tích của $L$ với $\mathbb{P}^1$ các mặt phẳng qua $L$. Vậy $\mathcal{W}$ bất khả quy, có số chiều $3 + 2 = 5$ (@thm:vdim-irreducible). Gọi $\mathcal{D} \subset \mathcal{W}$ là tập các bộ ba mà với chúng $G$ có ít nhất một không điểm kép tại $L$ trên chùm $(a, h)$, hoặc bằng $0$ trên cả chùm. Với $a = [w]$, $L = [w \wedge x]$ và $h = \mathbb{P}(\langle w, x, y \rangle)$, điều này nói rằng hệ số của $t$ trong $G(w \wedge (x + ty))$ bằng $0$. Một cách địa phương trên $\mathcal{W}$ ta có thể chọn $w, x, y$ là các hàm chính quy, nên $\mathcal{D}$ đóng.

   Ta chứng minh $\mathcal{D} \ne \mathcal{W}$. Theo @thm:tspc-smooth-dense siêu mặt $Z' = V(g) \subset \mathbb{A}^4$ có một điểm trơn $L$. Tại đó vi phân $dg$ khác $0$, vì $I(Z') = (g)$. Ta đổi các tọa độ của $k^4$ sao cho $L$ là gốc của bản đồ $G_{01}$, tức là $L = [e_0 \wedge e_1]$. Nếu $L$ đi qua $e_0 + c$ và $e_1 + c'$ với $c, c' \in \langle e_2, e_3 \rangle$ thì ánh xạ có $e_0 \mapsto e_0 - c$ và $e_1 \mapsto e_1 - c'$, và cố định $e_2$ và $e_3$, làm được điều này. Nó đưa bản đồ vào chính nó và là một phép tịnh tiến của $\mathbb{A}^4$, nên $dg$ tại $L$ vẫn khác $0$. Các điểm của bản đồ là các ma trận $N$ cỡ $2 \times 2$, và $N$ ứng với đường thẳng đi qua $e_0 + N_1$ và $e_1 + N_2$. Ở đây $N_1$ và $N_2$ là các hàng của $N$, xem như các vectơ trong $\langle e_2, e_3 \rangle$. Cho $N$ có hạng $1$, với các hàng $N_1 = \lambda_0 y$ và $N_2 = \lambda_1 y$. Các đường thẳng ứng với các ma trận $tN$ chứa điểm $a = [\lambda_1e_0 - \lambda_0e_1]$ và nằm trong mặt phẳng $h = \mathbb{P}(\langle e_0, e_1, y \rangle)$. Vậy chúng là các đường thẳng của chùm $(a, h)$ trừ một đường. Hệ số của $t$ trong $g(tN)$ là $dg(N)$. Các ma trận hạng $1$ sinh ra không gian mọi ma trận $2 \times 2$, và $dg \ne 0$. Vậy $dg(N) \ne 0$ với một $N$ hạng $1$ nào đó. Khi đó $G$ có một không điểm đơn tại $L$ trên chùm này, và $(L, a, h) \notin \mathcal{D}$.

   Vậy $\dim \mathcal{D} \le 4$, và ảnh của $\mathcal{D}$ trong $\mathcal{F}$ là một tập đóng có số chiều nhiều nhất là $4$. Nếu $(a, h)$ không nằm trong ảnh này thì $G$ không bằng $0$ trên cả chùm: nếu không, mọi đường thẳng $L$ của chùm sẽ nằm trong $Z$, và $(L, a, h) \in \mathcal{D}$. Vậy $G$ chỉ có các không điểm đơn trên chùm, và có đúng $e$ không điểm (@prop:pvar-line-hypersurface).

   *Kết luận.* Gọi $E \subset \mathcal{F}$ là bao đóng của tập mọi cờ mà ta đã loại ra. Số chiều của nó nhiều nhất là $4$. Tập các mặt phẳng $h$ mà mọi cờ $(a, h)$ đều nằm trong $E$ là đóng theo @cor:vdim-semicontinuous, vì đây là các mặt phẳng có thớ trong $E$ với số chiều ít nhất là $2$. Nó không phải là tập mọi mặt phẳng, vì nếu không thì $\dim E = 5$. Với mọi mặt phẳng $h$ khác có một điểm $a$ với $(a, h) \notin E$, và khi đó $\lvert C \cap h \rvert = e$.
:::

::: solution exr:grsm-f2-cubic
Viết các tọa độ là $x, y, z, w$. Dạng
$$ N = x^3 + y^3 + z^3 + x^2y + y^2z + xz^2 + xyz $$
có giá trị $1$ tại mỗi vectơ trong bảy vectơ khác không của $\mathbb{F}_2^3$. Lấy
$$ F = N + w(x^2 + y^2 + z^2 + xy + yz + zx) + w^3 . $$

*Không có đường thẳng nào trên $\mathbb{F}_2$.* Một đường thẳng sinh bởi hai điểm trên $\mathbb{F}_2$ cắt mặt phẳng $w = 0$ tại một điểm trên $\mathbb{F}_2$: đây là một phương trình tuyến tính trên $\mathbb{F}_2$ với hai ẩn. Nhưng trên mặt phẳng này $F = N$, và $N$ không có không điểm nào trên $\mathbb{F}_2$. Vậy đường thẳng không nằm trong $V(F)$.

*Dạng $N$ đến từ đâu.* Gọi $\theta$ là một không điểm của $x^3 + x^2 + 1$. Đa thức này không có không điểm trong $\mathbb{F}_2$, nên nó bất khả quy, và $\theta \in \mathbb{F}_8$. Các không điểm của nó là $\theta, \theta^2, \theta^4$. Vậy tổng của chúng là $1$, tổng các tích của hai trong số chúng là $0$, và tích của chúng là $1$. Đặt
$$ a = \theta x + \theta^2 y + \theta^4 z , \qquad b = \theta^2 x + \theta^4 y + \theta z , \qquad c = \theta^4 x + \theta y + \theta^2 z . $$
Khi đó $a + b + c = x + y + z$. Trong $ab + bc + ca$ hệ số của $x^2$ bằng $0$, và các hệ số của $y^2$ và $z^2$ cũng vậy. Hệ số của $xy$ là tổng của sáu tích, cụ thể là
$$ (\theta \cdot \theta^4 + \theta^2 \cdot \theta^2) + (\theta^2 \cdot \theta + \theta^4 \cdot \theta^4) + (\theta^4 \cdot \theta^2 + \theta \cdot \theta) = 0 + (\theta + \theta^2 + \theta^4)^2 = 1 , $$
và tương tự đối với $yz$ và $zx$. Vậy $ab + bc + ca = xy + yz + zx$.

Ta tính $abc$ bằng cách tương tự. Hệ số của $x^3$ là $\theta^7 = 1$. Hệ số của $x^2y$ là $\theta^4 + \theta^9 + \theta^8 = \theta^4 + \theta^2 + \theta = 1$, và hệ số của $xy^2$ là $\theta^6 + \theta^5 + \theta^{10} = \theta^6 + \theta^5 + \theta^3 = 0$. Sáu số hạng của hệ số của $xyz$ là $1, 1, 1, \theta^3, \theta^6, \theta^{12} = \theta^5$, với tổng bằng $1$. Nếu ta thay $x, y, z$ bởi $y, z, x$ thì $a, b, c$ chỉ bị hoán vị, nên từ đó có các hệ số khác. Do đó $abc = N$.

Với $x, y, z \in \mathbb{F}_2$ ta có $b = a^2$ và $c = b^2 = a^4$, vì phép bình phương là cộng tính trong đặc số $2$. Vậy $N = a^7$. Nếu $a \ne 0$ thì $N = 1$, vì $\mathbb{F}_8 \setminus \{ 0 \}$ có $7$ phần tử. Còn $a = 0$ chỉ đúng với $x = y = z = 0$, vì $\theta, \theta^2, \theta^4$ là ba phần tử khác không, đôi một khác nhau, có tổng $1 \ne 0$. Điều này chứng minh khẳng định về các giá trị của $N$, và ta cũng có thể kiểm tra nó bằng một bảng có bảy hàng.

*Trơn.* Phép đổi từ $(x, y, z)$ sang $(a, b, c)$ là khả nghịch. Ma trận $D$ của nó đối xứng với các hàng $(\theta, \theta^2, \theta^4)$, $(\theta^2, \theta^4, \theta)$, $(\theta^4, \theta, \theta^2)$, và $D^2$ là ma trận đơn vị, theo các tổng ở trên. Với $s = a + b + c$ và $e_2 = ab + bc + ca$ ta có
$$ F = abc + w(s^2 + e_2) + w^3 . $$
Trong đặc số $2$ đạo hàm của $s^2$ bằng $0$. Vậy các đạo hàm riêng theo $a$, $b$, $c$ và $w$ là
$$ bc + w(b + c) , \qquad ca + w(c + a) , \qquad ab + w(a + b) , \qquad s^2 + e_2 + w^2 . $$
Giả sử cả bốn bằng $0$ tại một điểm với các tọa độ trong bao đóng đại số. Tổng của ba đạo hàm đầu là $e_2 + 2ws = e_2$, nên $e_2 = 0$. Đạo hàm cuối cho $w^2 = s^2$, nên $w = s$. Khi đó đạo hàm đầu là
$$ bc + (a + b + c)(b + c) = bc + ab + ac + b^2 + c^2 = e_2 + (b + c)^2 = (b + c)^2 . $$
Vậy $b = c$. Do tính đối xứng $a = b = c$. Khi đó $0 = e_2 = 3a^2 = a^2$, nên $a = b = c = 0$ và $w = s = 0$. Đây không phải là một điểm của $\mathbb{P}^3$. Vậy $F$ là một dạng trơn, và $V(F)$ là một mặt trơn (@prop:tspc-smooth-form).
:::

::: solution exr:grsm-closure
Gọi $Z_I$ là hợp của các ô $C_J$ với $J \ge I$, như trong @prop:grsm-closure. Với $J \ge I$ và $J \ne I$ ta có $p_I = 0$ trên $C_J$, vì $I \ge J$ là sai. Vậy $C_I$ là tập các điểm của $Z_I$ có $p_I \ne 0$. Nó mở trong $Z_I$ và khác rỗng. Nếu $Z_I$ bất khả quy thì $C_I$ trù mật trong $Z_I$ (@prop:avar-dense), và bao đóng của nó là $Z_I$. Vậy ta chứng minh rằng sáu tập $Z_I$ bất khả quy. Tập $Z_I$ được cho bởi $p_J = 0$ với mọi $J$ có $J \not\ge I$.

- Tập $Z_{01} = \mathrm{Gr}(2, 4)$ bất khả quy theo @prop:grsm-charts.
- Tập $Z_{02}$ được cho bởi $p_{01} = 0$. Đây là các đường thẳng cắt $M$. Tập này bất khả quy theo @prop:grsm-meeting.
- Tập $Z_{03}$ được cho bởi $p_{01} = p_{02} = p_{12} = 0$. Theo @prop:grsm-closure nó là hợp của $C_{03}$, $C_{13}$ và $C_{23}$. Đây là các $W$ có một phần tử trụ trong cột cuối, tức là có $e_3 \in W$. Vậy $Z_{03}$ là mặt phẳng $\Pi_P$.
- Tập $Z_{12}$ được cho bởi $p_{01} = p_{02} = p_{03} = 0$. Đây là các $W$ không có phần tử trụ trong cột $0$, tức là có $W \subset E_1$. Vậy $Z_{12}$ là mặt phẳng $\Pi_H$.
- Tập $Z_{13}$ là hợp của $C_{13}$ và $C_{23}$. Đây là các $W$ có $e_3 \in W \subset E_1$. Đó là chùm $(P, H)$, một đường thẳng trong $\mathbb{P}^5$.
- Tập $Z_{23}$ là một điểm.
:::

::: solution exr:grsm-catalan
Đặt $V = k^{n + 1}$, khi đó các đường thẳng của $\mathbb{P}^n$ là các điểm của $\mathrm{Gr}(2, n + 1)$, một đa tạp có số chiều $2(n - 1)$.

1. Cho $I = \{ i_1 < i_2 \}$ là một tập con của $\{ 0, \dots, n \}$. Viết $W \in C_I$ là $\langle w_1, w_2 \rangle$ với $w_l \in E_{i_l}$. Vậy $W \subset E_{i_1}$, và $W$ cắt $E_{i_2}$ theo một không gian có số chiều ít nhất là $1$. Cả hai điều kiện là đóng và đúng trên $X_I$. Ngược lại, một đường thẳng thỏa mãn cả hai có các bước nhảy $j_1 \ge i_1$ và $j_2 \ge i_2$. Tập mọi đường thẳng này là ảnh của tập các cặp $(x, L)$ với $x \in L \cap A$ và $L \subset B$, trong đó $A = \mathbb{P}(E_{i_2})$ và $B = \mathbb{P}(E_{i_1})$. Tập các cặp này nằm trên $A$ với các thớ $\mathbb{P}(E_{i_1}/x)$. Vậy nó bất khả quy, và tập các đường thẳng cũng bất khả quy. Nó chứa $C_I$ là tập con mở $p_I \ne 0$. Vậy nó là $X_I$.

   Từ $\dim A = n - i_2 = n - 1 - a$ và $\dim B = n - i_1 = n - b$ ta được $a = i_2 - 1$ và $b = i_1$. Vậy $n - 1 \ge a \ge b \ge 0$, và mọi cặp như thế đều xuất hiện. Số $d(I)$ là $(n - i_1 - 1) + (n - i_2) = 2(n - 1) - a - b$, nên đối chiều là $a + b$.

2. Gọi $N(\dots)$ là các số trong @thm:grsm-schubert. Có thể tính chúng với một danh sách cờ tổng quát bất kỳ. Ở đây $\sigma_{n - 1, n - 1}$ là lớp của một điểm.

   *Hai điều kiện.* Cho $a + b + c + d = 2(n - 1)$. Lấy các cờ tổng quát, $A \subset B$ cho $\sigma_{a, b}$ và $A' \subset B'$ cho $\sigma_{c, d}$. Một đường thẳng $L$ thỏa mãn cả hai điều kiện cắt $A$ và nằm trong $B'$, nên nó cắt $A \cap B'$. Tương tự, nó cắt $A' \cap B$. Với các không gian con tổng quát các số chiều là
$$ \dim(A \cap B') = n - 1 - a - d , \qquad \dim(A' \cap B) = n - 1 - c - b , $$
   trong đó một số âm có nghĩa là giao bằng rỗng. Tổng của hai số là $0$. Nếu chúng không cùng bằng $0$ thì một số là âm, và không có đường thẳng $L$ nào. Nếu cả hai bằng $0$ thì $d = n - 1 - a$ và $c = n - 1 - b$. Các giao là hai điểm $x$ và $y$. Ở đây $A \cap A' = \emptyset$, vì số chiều của nó sẽ là $n - 2 - a - c = b - a - 1 < 0$. Vậy $x \ne y$. Đường thẳng $xy$ nằm trong $B \cap B'$, cắt $A$ và $A'$, và là nghiệm duy nhất. Vậy $N = 1$ nếu $(c, d) = (n - 1 - b, n - 1 - a)$, và $N = 0$ trong trường hợp còn lại.

   Từ đó suy ra rằng hệ số của $\sigma_{e, f}$ trong một lớp $\tau$ có đối chiều $e + f$ là hệ số của điểm trong $\tau \cdot \sigma_{n - 1 - f, n - 1 - e}$. Ta áp dụng điều này cho $\tau = \sigma_{1, 0}\sigma_{a, b}$.

   *Ba điều kiện.* Cho $a + b + c + d = 2(n - 1) - 1$, và cho $K$ là một không gian con tổng quát có đối chiều $2$. Ta đếm các đường thẳng $L$ cắt $K$ và thỏa mãn các điều kiện ứng với $(a, b)$ và $(c, d)$. Bây giờ các số $\dim(A \cap B')$ và $\dim(A' \cap B)$ có tổng $1$. Nếu một số là âm thì không có đường thẳng nào. Còn lại hai trường hợp.

   *Trường hợp 1:* $\dim(A \cap B') = 1$ và $A' \cap B$ là một điểm $y$. Khi đó $d = n - 2 - a$ và $c = n - 1 - b$. Số chiều của $A \cap A'$ sẽ là $n - 2 - a - c = b - a - 1 < 0$, nên $y$ không nằm trên đường thẳng $A \cap B'$. Các đường thẳng $L$ thỏa mãn hai điều kiện là các đường thẳng đi qua $y$ và một điểm của $A \cap B'$. Chúng là một chùm trong một mặt phẳng. Không gian con tổng quát $K$ cắt mặt phẳng này tại một điểm khác $y$, nên có đúng một trong các đường thẳng này cắt $K$. Do đó $N = 1$. Lớp $\sigma_{e, f}$ với $(c, d) = (n - 1 - f, n - 1 - e)$ là $\sigma_{a + 1, b}$, và $d \ge 0$ có nghĩa là $a + 1 \le n - 1$.

   *Trường hợp 2:* $A \cap B'$ là một điểm $x$ và $\dim(A' \cap B) = 1$. Khi đó $d = n - 1 - a$ và $c = n - 2 - b$, và lớp là $\sigma_{a, b + 1}$. Nếu $a > b$ thì $\dim(A \cap A')$ sẽ là $b - a < 0$. Vậy $x$ không nằm trên đường thẳng $A' \cap B$, và như trong trường hợp 1 ta được $N = 1$. Nếu $a = b$ thì $c = n - 2 - a < d$, nên $(c, d)$ không là một cặp được phép, và $\sigma_{a, b + 1}$ bằng $0$ theo định nghĩa.

   Vậy $\sigma_{1, 0}\sigma_{a, b}$ có hệ số $1$ tại $\sigma_{a + 1, b}$ và tại $\sigma_{a, b + 1}$, nếu chúng tồn tại, và $0$ tại mọi lớp khác.

3. Một không gian con có đối chiều $2$ cho điều kiện $\sigma_{1, 0}$: ở đây $\dim A = n - 2$ và $B = \mathbb{P}^n$. Vậy con số là hệ số của $\sigma_{n - 1, n - 1}$ trong $\sigma_{1, 0}^{2(n - 1)}$. Đặt $m = n - 1$. Theo phần 2 đó là số các đường đi từ $(0, 0)$ đến $(m, m)$ với các bước $(1, 0)$ và $(0, 1)$ mà $a \ge b$ đúng tại mọi điểm $(a, b)$.

   Khi không có điều kiện này thì có $\binom{2m}{m}$ đường đi. Một đường đi xấu có một điểm đầu tiên với $b = a + 1$. Đổi chỗ hai loại bước trong phần của đường đi sau điểm này. Đường đi mới kết thúc tại $(m - 1, m + 1)$. Ngược lại, mọi đường đi đến $(m - 1, m + 1)$ có một điểm đầu tiên với $b = a + 1$, và cùng phép đổi chỗ ấy cho một đường đi xấu đến $(m, m)$. Vậy có $\binom{2m}{m + 1}$ đường đi xấu, và
$$ \binom{2m}{m} - \binom{2m}{m + 1} = \binom{2m}{m}\Big( 1 - \frac{m}{m + 1} \Big) = \frac{1}{m + 1}\binom{2m}{m} = \frac{1}{n}\binom{2n - 2}{n - 1} . $$
   Với $n = 3$ đó là $\frac{1}{3} \cdot 6 = 2$, con số của @thm:grsm-four-lines. Với $n = 4$ đó là $\frac{1}{4} \cdot 20 = 5$: có năm đường thẳng trong $\mathbb{P}^4$ cắt sáu mặt phẳng tổng quát.
:::

::: solution exr:grsm-quintic
1. Tích có $d + 1 = 2n - 2 = 2(n - 1)$ nhân tử, và đây là số chiều của $\mathrm{Gr}(2, n + 1)$. Trong @ex:grsm-expected, với $n + 1$ thay cho $n$, điều này nói rằng số chiều kỳ vọng của họ các đường thẳng là $0$.
2. Lớp $p = \sigma_{1, 1}$ ứng với $\dim A = n - 2$ và $\dim B = n - 1$. Mọi đường thẳng trong siêu phẳng $B$ cắt $A$. Vậy điều kiện là “$L$ nằm trong siêu phẳng $B$”. Chỉ cần xét một tích $f$ của $n - 2$ hoặc nhiều hơn các lớp $s$ và $p$ có đối chiều tổng cộng $2(n - 2)$, vì $f(s, p)$ là một tổng của các tích như thế. Hệ số của điểm trong $p \cdot f(s, p)$ là số các đường thẳng trong một siêu phẳng $H \cong \mathbb{P}^{n - 1}$ thỏa mãn các điều kiện của $f$ với các cờ tổng quát. Một đường thẳng trong $H$ cắt một không gian con $K$ có đối chiều $2$ trong $\mathbb{P}^n$ khi và chỉ khi nó cắt $K \cap H$. Giao này là một không gian con có đối chiều $2$ trong $H$. Đường thẳng ấy nằm trong một siêu phẳng $H'$ khi và chỉ khi nó nằm trong $H \cap H'$. Vậy đây là cùng các điều kiện với $H$ thay cho $\mathbb{P}^n$, và mọi lựa chọn tổng quát trong $H$ đều xuất hiện theo cách này.
3. Với $n = 3$ và $d = 3$ tích là
$$ 3\alpha(2\alpha + \beta)(\alpha + 2\beta)3\beta = 9\alpha\beta(2\alpha^2 + 5\alpha\beta + 2\beta^2) = 9p(2s^2 + p) . $$
   Theo phần 2 ta cần hệ số của điểm trong $2s^2 + p$ đối với các đường thẳng của $\mathbb{P}^2$. Ở đó $s$ có nghĩa là “chứa một điểm cho trước”, vì một không gian con có đối chiều $2$ là một điểm. Có đúng một đường thẳng chứa hai điểm cho trước, nên $s^2$ cho $1$. Lớp $p$ có nghĩa là “là một đường thẳng cho trước”, nên nó cho $1$. Con số là $9(2 + 1) = 27$.
4. Với $n = 4$ và $d = 5$ tích là
$$ 5\alpha \cdot 5\beta \cdot (4\alpha + \beta)(\alpha + 4\beta) \cdot (3\alpha + 2\beta)(2\alpha + 3\beta) . $$
   Ở đây $(4\alpha + \beta)(\alpha + 4\beta) = 4\alpha^2 + 17\alpha\beta + 4\beta^2 = 4s^2 + 9p$ và $(3\alpha + 2\beta)(2\alpha + 3\beta) = 6\alpha^2 + 13\alpha\beta + 6\beta^2 = 6s^2 + p$. Vậy tích là
$$ 25p(4s^2 + 9p)(6s^2 + p) = 25p(24s^4 + 58s^2p + 9p^2) . $$
   Ta cần các hệ số của điểm đối với các đường thẳng của $\mathbb{P}^3$. Theo @eq:grsm-sigma-four, $s^4$ cho $2$. Theo phần 2, $s^2p$ cho hệ số ứng với $s^2$ trong $\mathbb{P}^2$, bằng $1$, và $p^2$ cho hệ số ứng với $p$ trong $\mathbb{P}^2$, cũng bằng $1$. Vậy số các đường thẳng là
$$ 25(24 \cdot 2 + 58 + 9) = 25 \cdot 115 = 2875 . $$
:::

::: solution exr:grsm-random
1. Kiểu `Tally` trong `examples/G7/grassmannian` có các bộ đếm. Đây là bước ứng với một danh sách `ls` gồm bốn đường thẳng.

```go file=examples/G7/grassmannian/grassmannian.go region=tally
lines, infinite := Transversals(ls, p)
switch {
case infinite:
    t.Infinite++
case len(lines) == 0:
    t.None++
case len(lines) == 1:
    t.One++
default:
    t.Two++
}
```

   Trong $100000$ lần thử với mỗi $p$ phép kiểm tra của gói tìm được các tỉ lệ này.

   | $p$ | không có | một | hai | vô hạn |
   | --- | --- | --- | --- | --- |
   | $2$ | $0.5\,\%$ | $6.6\,\%$ | $36.2\,\%$ | $56.7\,\%$ |
   | $3$ | $3.2\,\%$ | $12.7\,\%$ | $55.7\,\%$ | $28.4\,\%$ |
   | $11$ | $27.5\,\%$ | $8.4\,\%$ | $63.0\,\%$ | $1.0\,\%$ |
   | $101$ | $47.1\,\%$ | $0.9\,\%$ | $52.0\,\%$ | $0.0\,\%$ |

   Trên một trường nhỏ, hai trong bốn đường thẳng thường cắt nhau hoặc bằng nhau, và khi đó các trường hợp đặc biệt xảy ra thường xuyên. Với $p = 101$ các trường hợp có hai đường và không có đường nào có tỉ lệ gần như bằng nhau. Đây là điều ta chờ đợi: biệt thức $\Delta$ là một bình phương trong $\mathbb{F}_p$ với khoảng một nửa các giá trị của nó.

2. Các đường thẳng $T_a$ trên $\mathbb{F}_p$ cắt $L_4$ ứng với các đường thẳng riêng của $A$ trong $\mathbb{F}_p^2$. Nhóm $\mathrm{GL}_2(\mathbb{F}_p)$ có $(p^2 - 1)(p^2 - p)$ phần tử.

   *Hai đường thẳng.* Khi đó $A$ có hai trị riêng khác nhau trong $\mathbb{F}_p$. Một ma trận như thế được cho bởi một tập gồm hai trị riêng khác nhau và bởi hai đường thẳng riêng khác nhau. Có $\binom{p}{2}$ tập và $(p + 1)p$ cặp có thứ tự các đường thẳng riêng. Vậy có $\frac{1}{2}p(p - 1) \cdot p(p + 1) = \frac{1}{2}p^2(p^2 - 1)$ ma trận.

   *Một đường thẳng.* Khi đó $A$ có một trị riêng $\lambda$ trong $\mathbb{F}_p$, và nó là một không điểm kép của đa thức đặc trưng, vì không điểm kia cũng nằm trong $\mathbb{F}_p$. Vậy $A - \lambda \ne 0$ có bình phương bằng $0$. Hạt nhân và ảnh của nó là cùng một đường thẳng. Có $p$ giá trị của $\lambda$, $p + 1$ đường thẳng, và $p - 1$ ma trận $A - \lambda$ với mỗi đường thẳng. Vậy có $p(p + 1)(p - 1) = p(p^2 - 1)$ ma trận.

   *Vô hạn.* Đây là $p$ ma trận vô hướng.

   *Không có đường thẳng nào.* Đây là các ma trận còn lại. Số của chúng là
$$ p^4 - \tfrac{1}{2}p^2(p^2 - 1) - p(p^2 - 1) - p = \tfrac{1}{2}p^2(p^2 - 2p + 1) = \tfrac{1}{2}p^2(p - 1)^2 . $$
   Các tỉ lệ là $\frac{p^2 - 1}{2p^2}$ cho hai đường thẳng, $\frac{(p - 1)^2}{2p^2}$ cho không có đường nào, $\frac{p^2 - 1}{p^3}$ cho một đường và $\frac{1}{p^3}$ cho vô hạn đường. Với $p$ lớn, trường hợp hai đường thẳng và trường hợp không có đường nào xảy ra gần như thường xuyên như nhau, và các trường hợp khác hiếm gặp. Chương trình tìm được các số này với $p = 2, 3, 5, 7, 11$.
:::

::: solution exr:grsm-lean
Sau khi khai triển hàm `m`, khẳng định là một đẳng thức giữa các đa thức theo tám phần tử, và `ring` chứng minh nó.

```lean
import Mathlib.Tactic.Ring

example {K : Type*} [CommRing K] (u v : Fin 4 → K) :
    let m := fun i j => u i * v j - u j * v i
    m 0 1 * m 2 3 - m 0 2 * m 1 3 + m 0 3 * m 1 2 = 0 := by
  intro m
  simp only [m]
  ring
```
:::
