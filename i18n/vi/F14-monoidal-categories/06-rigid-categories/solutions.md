---
title: Lời giải
source: content/F14-monoidal-categories/06-rigid-categories/solutions.md
source_hash: "f1799649"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rgpv-opening
1. Cơ sở đối ngẫu là $e'^1 = \frac{1}{2} e^1$, $e'^2 = e^2$. Vậy $2 e_1 \otimes \frac{1}{2} e^1 + e_2 \otimes e^2 = u$.
2. Phần tử $u$ trở thành ma trận đơn vị. Tensor $e_1 \otimes e^2$ là $v \mapsto e^2(v) \, e_1$. Ma trận của nó có số $1$ ở hàng 1 và cột 2, và nó đưa $e_2$ đến $e_1$.
3. Số đó là $n \cdot 1$ với $n = \dim V$. Đây là vết của ánh xạ đồng nhất.
:::

::: answer chk:rgpv-duals
1. Đó là $(f^{-1})^*$, vì $f^* (f^{-1})^* = (f^{-1} f)^* = 1$, và tương tự cho thứ tự kia.
2. Các hàm tử $X \otimes -$ và $- \otimes X^*$, theo @thm:rgpv-dual-adjunction. Các liên hợp trái của chúng là $X^* \otimes -$ và $- \otimes X$.
3. Mỗi cấu xạ là một cặp cung lồng nhau, và vật đối ngẫu là $X^* \otimes X^*$.
:::

::: answer chk:rgpv-dualizable
1. Các nhóm tự do $\mathbb{Z}^r$, vì một môđun xạ ảnh hữu hạn sinh trên $\mathbb{Z}$ là tự do.
2. Quan hệ $S^*$ đưa $y$ đến mọi $x$ có $S(x) = y$. Đây là một ánh xạ khi và chỉ khi $S$ là một song ánh.
3. Trong @eq:rgpv-functor-dual, $\operatorname{ev}^F$ cần $\varphi_0^{-1}$ và $\operatorname{coev}^F$ cần $\varphi_{X, X^*}^{-1}$. Điều này cũng đúng cho $G$.
:::

::: answer chk:rgpv-closed
1. Tính khớp phải. Theo phần 1 của @prop:rgpv-exact, vật đối ngẫu trái cho biết $V \otimes -$ là khớp trái, và theo phần 2, vật đối ngẫu phải cho nửa còn lại.
2. Vật $\mathbb{Z}/2$ không có đối ngẫu, và $\operatorname{End}(\mathbb{Z}) = \mathbb{Z}$ không phải là một trường. Vật đơn vị $\mathbb{Z}$ không phải là vật đơn, vì nó chứa $2 \mathbb{Z}$.
3. Với mọi $n \geq 1$. Hàm tử $\operatorname{Hom}(K^n, W) \cong W^n$ là khớp và trung thành.
:::

::: answer chk:rgpv-compact
1. Định nghĩa của $\Omega$. Tổng trên một cơ sở vô hạn không phải là một phần tử của $H \otimes H$.
2. Không, chỉ các vật hữu hạn chiều có đối ngẫu. Vật đối ngẫu của một đường thẳng lẻ là một đường thẳng lẻ.
3. Các hình gồm hữu hạn đường tròn. Vị nhóm các vô hướng là $(\mathbb{N}, +)$.
:::

::: answer chk:rgpv-trace
1. $\dim_r V = 1 + \zeta + \zeta^2 = 0$ và $\dim_l V = 1 + \zeta^2 + \zeta^4 = 0$.
2. $d(0) = 1$ và $d(1) = -1$.
3. Cho $u \colon X \to Y$ là một đẳng cấu. Khi đó $\dim_r X = \operatorname{tr}_r(u^{-1} u) = \operatorname{tr}_r(u u^{-1}) = \dim_r Y$.
:::

::: answer chk:rgpv-temperley-lieb
1. Tích đó là $\delta \, e_2 e_1 e_3 e_2$. Từ $e_2 e_1 e_3 e_2$ là một từ dạng chuẩn với các khối $e_2 e_1$ và $e_3 e_2$.
2. Có $6$ điểm trên biên, nên có $C_3 = 5$ cặp ghép.
3. Vết đó là $\delta$. Hai sợi dùng để khép kín nối cung trên và cung dưới thành một đường tròn.
:::

## Bài tập

::: solution exr:rgpv-matrices
Sắp thứ tự cơ sở của $V^* \otimes V \otimes V^*$ là $e^i \otimes e_j \otimes e^k$, với chỉ số cuối thay đổi nhanh nhất. Khi đó
$$ \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 0 & 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 0 & 0 & 1 \end{pmatrix}^{\mathsf T} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
Nhân tử thứ nhất là $\operatorname{ev} \otimes 1_{V^*}$ và nhân tử thứ hai là $1_{V^*} \otimes \operatorname{coev}$.
:::

::: solution exr:rgpv-super-dimension
Theo @eq:rgpv-super, $\dim V = 2 - 3 = -1$, nên $\dim(V \otimes V) = 1$ theo @prop:rgpv-trace-rules. Có $4 + 9 = 13$ tensor cơ sở chẵn và $6 + 6 = 12$ tensor cơ sở lẻ, và $13 - 12 = 1$. Vết của ánh xạ đó là $2 - (-3) = 5$.
:::

::: solution exr:rgpv-circle
Bằng các quan hệ, $e_1 e_3 e_2 e_1 e_3 = e_3 (e_1 e_2 e_1) e_3 = e_3 e_1 e_3 = \delta \, e_1 e_3$. Trong hình, xuất hiện một đường tròn, đi qua cả hai cung dưới của nhân tử ở trên. Đối với bình phương, $e_1^2 e_3^2 = \delta^2 e_1 e_3$, với hai đường tròn.
:::

::: solution exr:rgpv-one-zigzag
*Phần 1.* Đặt $\operatorname{coev}(1) = 1 \otimes d$ và $\operatorname{ev}(x \otimes 1) = \lambda(x)$, trong đó $d \in K^2$ và $\lambda$ là một phiếm hàm trên $K^2$ với $\lambda(d) = 1$. Hợp thành thứ nhất là phép nhân với $\lambda(d) = 1$. Hợp thành thứ hai là $x \mapsto \lambda(x) \, d$. Nó có hạng 1, nên nó không phải là ánh xạ đồng nhất của $K^2$.

*Phần 2.* Hình của $e e$ là một sợi có bốn chỗ quay. Theo thứ tự từ trái sang phải, nó dùng $D \otimes X \otimes D \otimes X \otimes D$. Theo luật hoán đổi, ta có thể làm cả hai phép đối lấy giá trị trước, rồi đến phép lấy giá trị của các nhân tử 3 và 4. Khi đó các nhân tử 2 đến 4 chứa zigzag thứ nhất cho sợi 4. Ta thay nó bằng $1_X$, và còn lại một phép đối lấy giá trị và một phép lấy giá trị. Chúng cho $e$.
:::

::: solution exr:rgpv-invertible
Cấu xạ $\varphi \colon X \to X$ là một hợp thành của các đẳng cấu. Theo luật hoán đổi, ta có
$$ (1_X \otimes \operatorname{ev}) \circ (c \otimes 1_X) = (1_X \otimes p) \circ (c \otimes 1_X) \circ \varphi^{-1} = 1_X . $$
Vậy đẳng thức thứ nhất của @eq:rgpv-zigzag đúng. Theo @exr:rgpv-one-zigzag, hợp thành thứ hai $e = (\operatorname{ev} \otimes 1_Y) \circ (1_Y \otimes c)$ là một lũy đẳng. Nó cũng là một đẳng cấu, vì $\operatorname{ev}$ và $c$ là các đẳng cấu. Từ $e e = e$ ta được $e = 1_Y$. Giả thiết là đối xứng đối với $X$ và $Y$, với $p^{-1}$ và $c^{-1}$ là hai đẳng cấu. Vậy $X$ là một vật đối ngẫu trái của $Y$, tức là $Y$ là một vật đối ngẫu phải của $X$.
:::

::: solution exr:rgpv-relation
*Phần 1.* Bắt đầu với $y$, đoán $x$, và giữ lại trường hợp $x < y$. Vậy $2$ có quan hệ với $1$, và $3$ có quan hệ với $1$ và $2$. Đây là quan hệ "$>$".

*Phần 2.* Vết bắt đầu với $\ast$, đi đến một cặp $(x, x)$, rồi đến $(x', x)$ với $(x, x') \in R$, và phép lấy giá trị đòi hỏi $x' = x$. Vậy $\operatorname{tr} R$ không rỗng khi và chỉ khi $(x, x) \in R$ với một $x$ nào đó. Với $R = 1_X$, điều này nói rằng $\dim X$ là quan hệ đồng nhất của $\{\ast\}$ khi $X \neq \emptyset$, và $\dim \emptyset$ là quan hệ rỗng.
:::

::: solution exr:rgpv-retract
Đặt $p = i r \colon X \to X$. Khi đó $p p = p$, nên $p^* p^* = p^*$. Viết $p^* = i' r'$ với $r' \colon X^* \to D$, $i' \colon D \to X^*$ và $r' i' = 1_D$. Ta đặt
$$ \operatorname{ev}_Y = \operatorname{ev}_X \circ (i' \otimes i) \colon D \otimes Y \to I , \qquad \operatorname{coev}_Y = (r \otimes r') \circ \operatorname{coev}_X \colon I \to Y \otimes D . $$
Trong zigzag thứ nhất, $i' r' = p^*$ xuất hiện giữa hai chỗ quay. Theo @eq:rgpv-slide, $\operatorname{ev}_X \circ (p^* \otimes 1) = \operatorname{ev}_X \circ (1 \otimes p)$. Vậy zigzag này là $r \circ p \circ i = r i r i = 1_Y$. Trong zigzag thứ hai, $i r = p$ xuất hiện giữa hai chỗ quay, và theo @eq:rgpv-mate, zigzag này là $r' \circ p^* \circ i' = r' i' r' i' = 1_D$.
:::

::: solution exr:rgpv-representation
Các đẳng thức zigzag đúng cho các không gian. Ta phải chứng minh rằng $\operatorname{ev}$ và $\operatorname{coev}$ là các ánh xạ giữa các biểu diễn. Trước hết, $\operatorname{ev}(\rho^*(g) \alpha \otimes \rho(g) v) = \alpha(\rho(g^{-1}) \rho(g) v) = \alpha(v)$. Với một cơ sở $e_i$, các vectơ $\rho(g) e_i$ là một cơ sở, và cơ sở đối ngẫu của nó là $\rho^*(g) e^i$, vì $(\rho^*(g) e^i)(\rho(g) e_j) = e^i(e_j)$. Phần tử $u$ không phụ thuộc vào cơ sở, nên $\sum_i \rho(g) e_i \otimes \rho^*(g) e^i = \operatorname{coev}(1)$. Theo định nghĩa, $\rho^*(g) \alpha = \alpha \circ \rho(g^{-1})$, nên $\rho^*(g)$ là đối tác của $\rho(g^{-1})$ trong $\mathsf{Vect}_K$.
:::

::: solution exr:rgpv-rank
Nhờ các lũy đẳng $(1, 0)$ và $(0, 1)$, mỗi $R$-môđun là $M = V_1 \times V_2$, trong đó $V_i$ là một không gian vectơ trên $K_i$. Nó là hữu hạn sinh khi và chỉ khi cả hai số chiều $r_1$ và $r_2$ đều hữu hạn. Khi đó nó là một hạng tử trực tiếp của $R^n$ với $n = \max(r_1, r_2)$, nên nó là xạ ảnh. Một cơ sở của $V_1$ và một cơ sở của $V_2$ cho một cơ sở đối ngẫu của $M$, và $\dim M = \sum_i \varphi_i(x_i) = (r_1 \cdot 1, r_2 \cdot 1)$. Nếu cả hai trường có đặc số $0$ thì cặp này xác định $r_1$ và $r_2$, và do đó xác định $M$. Nếu một trong hai trường có đặc số $\ell > 0$ thì $r$ và $r + \ell$ cho cùng một phần tử, và $\dim M$ không xác định $M$.
:::

::: solution exr:rgpv-swap-trace
Các chỗ quay của $X \otimes X$ lồng vào nhau. Trong $\operatorname{tr}_r(h)$, vòng ở trong là vòng của nhân tử thứ hai, và bên trong vòng ở ngoài nó cho $P(h)$. Vậy $\operatorname{tr}(h) = \operatorname{tr}(P(h))$. Theo @eq:rgpv-symmetric-turns, một lục giác và tính tự nhiên của $\sigma$, ta có
$$ \begin{aligned} P(\sigma_{X, X}) &= (1_X \otimes \operatorname{ev}_X) \circ (1_X \otimes \sigma_{X, X^*}) \circ (\sigma_{X, X} \otimes 1_{X^*}) \circ (1_X \otimes \operatorname{coev}_X) \\ &= (1_X \otimes \operatorname{ev}_X) \circ \sigma_{X, X \otimes X^*} \circ (1_X \otimes \operatorname{coev}_X) = (1_X \otimes \operatorname{ev}_X) \circ (\operatorname{coev}_X \otimes 1_X) = 1_X . \end{aligned} $$
Vậy $\operatorname{tr}(\sigma_{X, X}) = \operatorname{tr}(1_X) = \dim X$. Đối với một siêu không gian vectơ, chỉ các tensor $e_i \otimes e_i$ đóng góp vào tổng. Chúng là chẵn, và $\sigma$ nhân chúng với $(-1)^{\lvert e_i \rvert}$. Tổng là $p - q$.
:::

::: solution exr:rgpv-cyclic-trace
*Phần 1.* Cho $P$ khép kín sợi cuối như trong @exr:rgpv-swap-trace, với các sợi khác ở bên trái nó. Nhân tử $c_{n-1} \otimes 1_X$ không chạm đến sợi cuối. Vậy $P(c_n) = c_{n-1} \circ (1 \otimes P(\sigma_{X, X})) = c_{n-1}$, và $\operatorname{tr}(c_n) = \operatorname{tr}(c_{n-1}) = \dots = \operatorname{tr}(c_1) = \dim X$.

*Phần 2.* Hoán vị này hoán vị các tensor cơ sở $e_{i_1} \otimes \dots \otimes e_{i_n}$, và vết là số các tensor bất động, xem như một phần tử của $K$. Một tensor là bất động khi và chỉ khi $i$ là hằng trên mỗi chu trình. Vậy vết là $(\dim X)^k$.
:::

::: solution exr:rgpv-ev-epi
Nếu $\operatorname{ev}_X$ hoặc $\operatorname{coev}_X$ bằng $0$ thì zigzag thứ nhất cho $1_X = 0$, nên $X = 0$. Ảnh của $\operatorname{ev}_X$ là một vật con của $I$ và khác $0$, nên nó là $I$, và $\operatorname{ev}_X$ là một toàn cấu. Hạt nhân của $\operatorname{coev}_X$ là một vật con của $I$ và khác $I$, nên nó là $0$, và $\operatorname{coev}_X$ là một đơn cấu. Bây giờ giả sử $X \otimes Y = 0$ và $X \neq 0$. Theo @prop:rgpv-exact, $\operatorname{ev}_X \otimes 1_Y \colon X^* \otimes X \otimes Y \to Y$ là một toàn cấu. Nguồn của nó là $0$, nên $Y = 0$.
:::

::: solution exr:rgpv-normal-form
*Phần 1.* Chữ cuối là chữ ở cao nhất, nên hai điểm trên thứ $q$ và thứ $q + 1$ được nối với nhau. Ta dùng quy nạp theo số khối. Viết $w = v \, (e_i \cdots e_q)$, trong đó $v$ là từ rỗng hoặc có chữ cuối $e_{q'}$ với $q' < q$. Khối này đưa mỗi điểm trên thứ $k$ với $q + 2 \leq k \leq i + 1$ đến vị trí $k - 2$, và đưa mỗi $k > i + 1$ thẳng xuống dưới. Từ $v$ chỉ có các chữ $e_l$ với $l < i$, nên mọi sợi ở các vị trí lớn hơn $i + 1$ vẫn thẳng. Nếu $w$ nối $k$ và $k + 1$ với $k > q$ thì $q + 2 \leq k \leq i$, và $v$ nối hai điểm trên thứ $k - 2$ và thứ $k - 1$. Vậy $v$ không rỗng, và theo giả thiết quy nạp $k - 2 \leq q' < q$. Đây là một mâu thuẫn.

*Phần 2.* Các sợi $t + 1, \dots, n$ đi thẳng xuống dưới, nên ta xét $t$ vị trí đầu. Như trong chứng minh của @thm:rgpv-temperley-lieb, ta bỏ cung của $j$ và $j + 1$ rồi uốn sợi ở điểm dưới thứ $t$ lên ở bên phải. Ta được một cặp ghép $d_0$ từ $t - 1$ đến $t - 1$ với $d = (d_0 \otimes 1) \, e_{t-1} \cdots e_j$. Ta khẳng định rằng từ dạng chuẩn của $d_0$ là từ rỗng hoặc có chữ cuối $e_q$ với $q < j$. Khi đó tích này là một từ dạng chuẩn, và nó là từ dạng chuẩn của $d$, vì các từ dạng chuẩn là một cơ sở. Giả sử $q \geq j$. Theo phần 1, $d_0$ nối hai điểm trên thứ $q$ và thứ $q + 1$. Nếu $q + 1 \leq t - 2$ thì $d$ nối hai điểm trên thứ $q + 2$ và thứ $q + 3$, trái với cách chọn $j$. Nếu $q + 1 = t - 1$ thì $d$ nối điểm trên thứ $t$ với điểm dưới thứ $t$, trái với cách chọn $t$. Khẳng định được chứng minh. Để có các khối khác, ta làm như vậy với $d_0$, cho đến khi mọi sợi đều thẳng.

*Phần 3.* Ở đây $t = 5$ và $j = 2$, nên khối cuối là $e_4 e_3 e_2$. Trong $d_0$, các điểm trên $1, 2$ được nối với nhau, các điểm dưới $2, 3$ được nối với nhau, điểm trên $3$ đi đến điểm dưới $1$, và điểm trên $4$ đi thẳng xuống dưới. Vậy $t = 3$ và $j = 1$, với khối $e_2 e_1$. Sau khối này, mọi sợi đều thẳng. Từ cần tìm là $(e_2 e_1)(e_4 e_3 e_2)$.
:::

::: solution exr:rgpv-form
*Hàm tử.* Cho $d$ là một cặp ghép từ $m$ đến $n$. Phần tử của $F(d)$ tại các chỉ số $i_1, \dots, i_m$ của nguồn và $j_1, \dots, j_n$ của đích là một tích lấy trên các sợi. Một sợi đi từ trên xuống dưới cho $1$ nếu hai chỉ số của nó bằng nhau và cho $0$ nếu không. Một cung trên của hai vị trí $k < l$ cho $B_{i_k i_l}$, và một cung dưới của $k < l$ cho $C_{j_k j_l}$. Quy tắc này được xác định tốt, và $F(d \otimes d') = F(d) \otimes F(d')$.

*Các tầng.* Hãy lần lượt lấy đi các cung nối hai điểm kề nhau. Như vậy mỗi cặp ghép là một hợp thành của các tầng $1 \otimes \operatorname{ev} \otimes 1$ rồi đến các tầng $1 \otimes \operatorname{coev} \otimes 1$, không có đường tròn nào. Vậy ta chỉ cần chứng minh $F(l \circ d) = F(l) \circ F(d)$ cho một tầng $l$. Nếu $l$ chứa $\operatorname{coev}$ thì $l \circ d$ có thêm một cung dưới, và công thức cho khẳng định.

Giả sử $l$ chứa $\operatorname{ev}$ tại hai vị trí dưới $k$ và $k + 1$ của $d$. Nếu hai vị trí này được nối với nhau thì một đường tròn xuất hiện, và thừa số là $\sum_{x, y} C_{xy} B_{xy} = \delta$. Nếu không, hai sợi trở thành một. Ta lấy tổng theo các chỉ số $x$ tại $k$ và $y$ tại $k + 1$ của chúng. Vì các sợi không cắt nhau, chỉ còn lại các trường hợp sau đây, trong đó $B C = C B = 1$:

- Hai cung dưới từ $k$ đến $r < k$ và từ $k + 1$ đến $s > k + 1$: $\sum C_{r x} B_{xy} C_{y s} = C_{rs}$.
- Hai cung dưới đến $r' < r < k$, trong đó $k$ được nối với $r$: $\sum C_{r x} B_{xy} C_{r' y} = C_{r' r}$.
- Hai cung dưới đến $s > s' > k + 1$, trong đó $k$ được nối với $s$: $\sum C_{x s} B_{xy} C_{y s'} = C_{s' s}$.
- Một sợi từ trên xuống ở chỉ số $u$ và một cung dưới: $\sum B_{uy} C_{ys}$ hoặc $\sum C_{rx} B_{xu}$, bằng $1$ khi hai chỉ số bằng nhau và bằng $0$ nếu không.
- Hai sợi từ trên xuống: $B_{u u'}$, tức là một cung trên.

Trong mỗi trường hợp, kết quả là thừa số của sợi mới. Ở đây $r$, $s$ và các chữ khác vừa ký hiệu các vị trí, vừa ký hiệu các chỉ số tại đó. Vậy $F$ là một hàm tử monoidal ngặt.

*Giá trị của đường tròn.* Với $B = \begin{pmatrix} 0 & 1 \\ -q^{-1} & 0 \end{pmatrix}$, ta có $C = \begin{pmatrix} 0 & -q \\ 1 & 0 \end{pmatrix}$ và $\delta = -q - q^{-1}$.
:::

::: solution exr:rgpv-idempotent
Gọi $a$ là hệ số của $1$ trong $p$. Mỗi cặp ghép $w \neq 1$ là một tích của các $e_i$ với một chữ cuối $e_i$ nào đó, nên $w p = 0$. Do đó $p p = a p$. Từ $p p = p \neq 0$ ta được $a = 1$.

Với $n = 2$, viết $p = 1 + x e_1$. Khi đó $e_1 p = (1 + x \delta) \, e_1$. Vậy $p = 1 - \delta^{-1} e_1$, và $p$ tồn tại khi và chỉ khi $\delta \neq 0$.

Với $n = 3$, viết $p = 1 + x_1 e_1 + x_2 e_2 + y_1 e_1 e_2 + y_2 e_2 e_1$. Khi đó
$$ e_1 p = (1 + \delta x_1 + y_2) \, e_1 + (x_2 + \delta y_1) \, e_1 e_2 , \qquad e_2 p = (1 + \delta x_2 + y_1) \, e_2 + (x_1 + \delta y_2) \, e_2 e_1 . $$
Cả bốn hệ số bằng $0$ khi và chỉ khi $y_1 = y_2 = y$ và $x_1 = x_2 = - \delta y$ với $(\delta^2 - 1) \, y = 1$. Vậy $p$ tồn tại khi và chỉ khi $\delta^2 \neq 1$, và
$$ p = 1 - \frac{\delta}{\delta^2 - 1} (e_1 + e_2) + \frac{1}{\delta^2 - 1} (e_1 e_2 + e_2 e_1) . $$
Ngược lại, $e_i p = 0$ cho $p p = p$. Các vết của $1$, $e_i$ và $e_1 e_2$ là $\delta^3$, $\delta^2$ và $\delta$. Vậy $\operatorname{tr} p = \delta^3 - \frac{2 \delta^3 - 2 \delta}{\delta^2 - 1} = \delta^3 - 2 \delta$.
:::

::: solution exr:rgpv-braid-check
Phép kiểm thử `TestBraidRelation` của gói làm điều này với các phân số chính xác. Với $\delta = -A^2 - A^{-2}$, hiệu luôn bằng $0$; với $\delta = 2$, hiệu không lần nào bằng $0$. Theo @eq:rgpv-braid-defect, quan hệ này đúng với $\delta = 2$ khi và chỉ khi $A^2 + A^{-2} + 2 = (A + A^{-1})^2 = 0$. Điều này có nghĩa là $A^2 = -1$, tức là $A = \pm i$.
:::

::: solution exr:rgpv-lean
Nghịch đảo là @eq:rgpv-inverse, được viết bằng các phép thêm một sợi ở bên cạnh (whiskering). Dấu `⊗≫` hợp thành hai cấu xạ và đặt vào giữa chúng các phép kết hợp và các phép đơn vị cần thiết, và chiến thuật `monoidal` chứng minh các đẳng thức giữa các biểu thức như vậy. Trong mỗi nửa, `whisker_exchange` dời $f$ qua một chỗ quay, sau đó một giả thiết bỏ đi cả hai hộp, và bước cuối là một đẳng thức zigzag.

```lean
import Mathlib.CategoryTheory.Monoidal.Rigid.Basic
open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A A' B B' : C}
    [ExactPairing A A'] [ExactPairing B B'] (f : A ⟶ B) (f' : A' ⟶ B')
    (hη : η_ A A' ≫ (f ⊗ₘ f') = η_ B B') (hε : (f' ⊗ₘ f) ≫ ε_ B B' = ε_ A A') :
    IsIso f := by
  refine ⟨(λ_ B).inv ≫ η_ A A' ▷ B ⊗≫ A ◁ (f' ▷ B ≫ ε_ B B') ≫ (ρ_ A).hom, ?_, ?_⟩
  · calc
      _ = 𝟙 A ⊗≫ (𝟙_ C ◁ f ≫ η_ A A' ▷ B) ⊗≫ A ◁ (f' ▷ B ≫ ε_ B B') ⊗≫ 𝟙 A := by
        monoidal
      _ = 𝟙 A ⊗≫ η_ A A' ▷ A ⊗≫ A ◁ ((f' ⊗ₘ f) ≫ ε_ B B') ⊗≫ 𝟙 A := by
        rw [whisker_exchange, tensorHom_def']; monoidal
      _ = 𝟙 A := by
        rw [hε]
        calc
          _ = 𝟙 A ⊗≫ (η_ A A' ▷ A ⊗≫ A ◁ ε_ A A') ⊗≫ 𝟙 A := by monoidal
          _ = 𝟙 A := by rw [ExactPairing.evaluation_coevaluation'']; monoidal
  · calc
      _ = 𝟙 B ⊗≫ (η_ A A' ≫ A ◁ f') ▷ B ⊗≫ (A ◁ ε_ B B' ≫ f ▷ 𝟙_ C) ⊗≫ 𝟙 B := by
        monoidal
      _ = 𝟙 B ⊗≫ (η_ A A' ≫ (f ⊗ₘ f')) ▷ B ⊗≫ B ◁ ε_ B B' ⊗≫ 𝟙 B := by
        rw [whisker_exchange, tensorHom_def']; monoidal
      _ = 𝟙 B := by
        rw [hη]
        calc
          _ = 𝟙 B ⊗≫ (η_ B B' ▷ B ⊗≫ B ◁ ε_ B B') ⊗≫ 𝟙 B := by monoidal
          _ = 𝟙 B := by rw [ExactPairing.evaluation_coevaluation'']; monoidal
```
:::
