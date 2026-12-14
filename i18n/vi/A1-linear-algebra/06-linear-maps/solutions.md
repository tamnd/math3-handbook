---
title: Lời giải
source: content/A1-linear-algebra/06-linear-maps/solutions.md
source_hash: "4f91625f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:linear-maps
1. $(x, y) \mapsto (y, x)$ và $(x, y) \mapsto (2x - y, 0)$ là tuyến tính. Ánh xạ $(x, y) \mapsto (x + 1, y)$ không tuyến tính, vì nó biến $\mathbf{0}$ thành $(1, 0)$. Ánh xạ $(x, y) \mapsto (|x|, y)$ không tuyến tính, vì nó biến $(-1, 0)$ thành $(1, 0)$, chứ không thành $-T(1, 0) = (-1, 0)$.
2. $(2, 0) = (1, 1) + (1, -1)$, nên $T(2, 0) = (3, 1) + (1, -1) = (4, 0)$. Còn $(0, 1) = \tfrac12(1, 1) - \tfrac12(1, -1)$, nên $T(0, 1) = \tfrac12(3, 1) - \tfrac12(1, -1) = (1, 1)$.
3. $x(p + q) = xp + xq$ và $x(cp) = c(xp)$. Phép nhân với $x$ làm tăng bậc thêm một, nên nó biến $\mathcal{P}_2$ vào $\mathcal{P}_3$.
:::

::: answer chk:kernel-and-image
1. $(x - y, y - z) = \mathbf{0}$ khi và chỉ khi $x = y = z$, nên hạt nhân là đường thẳng qua $(1, 1, 1)$. Ảnh chứa $T(1, 0, 0) = (1, 0)$ và $T(0, 0, -1) = (0, 1)$, nên nó là $\mathbb{R}^2$.
2. Ánh xạ không là đơn ánh: $x(x - 1)$ biến thành $(0, 0)$. Nó là toàn ánh: hằng số $c$ biến thành $(c, c)$ và $x$ biến thành $(0, 1)$, và các vectơ này sinh ra $\mathbb{R}^2$.
3. Một nghiệm là hằng số $2$. Hạt nhân của phép lấy giá trị tại 0 là tập các đa thức $bx + cx^2$. Vậy các nghiệm là $2 + bx + cx^2$ với mọi số $b$, $c$.
:::

::: answer chk:rank-nullity
1. Ảnh là $\mathbb{R}^3$, nên hạt nhân có số chiều $5 - 3 = 2$.
2. Không. $\dim \mathcal{P}_4 = 5 > 4 = \dim \mathbb{R}^{2 \times 2}$, nên theo @cor:dimension-bounds, ánh xạ không là đơn ánh.
3. Hằng số $c$ biến thành $c$, nên ánh xạ là toàn ánh và hạng bằng 1. Số khuyết bằng $4 - 1 = 3$.
:::

::: answer chk:matrix-of-a-map
1. $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, và $\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \end{bmatrix}$, vì $\mathbf{e}_1 \mapsto (0, 1)$, $\mathbf{e}_2 \mapsto (0, 0)$ và $\mathbf{e}_3 \mapsto (1, 0)$.
2. $T1 = (1, 0)$, $Tx = (1, 1)$ và $Tx^2 = (0, 2)$, nên ma trận là $\begin{bmatrix} 1 & 1 & 0 \\ 0 & 1 & 2 \end{bmatrix}$.
3. $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$. Ma trận này biến $(4, -2, 5)$ thành $(-2, 10, 0)$, nên $D(4 - 2x + 5x^2) = -2 + 10x$.
:::

::: answer chk:change-of-basis
1. $P = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ và $P^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$. Tọa độ mới của $(3, 4)$ là $P^{-1}(3, 4) = (-1, 5)$, và thật vậy $-(2, 1) + 5(1, 1) = (3, 4)$.
2. $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$, $AP = \begin{bmatrix} 1 & 3 \\ 0 & 3 \end{bmatrix}$ và $P^{-1}AP = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. Vectơ $(1, 1)$ được kéo giãn lên 3 lần.
3. Không. Vết của chúng là 3 và 4, mà theo @prop:similar-trace, các ma trận đồng dạng có cùng vết.
:::

::: answer chk:isomorphisms
1. $\mathbb{R}^6$, $\mathcal{P}_5$ và $\mathbb{R}^{2 \times 3}$ có số chiều 6, nên chúng đẳng cấu với nhau. $\mathcal{P}_6$ có số chiều 7 và $\mathbb{R}^{3 \times 3}$ có số chiều 9, nên mỗi không gian trong hai không gian này không đẳng cấu với không gian nào khác trong danh sách.
2. Ánh xạ có ma trận $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$, nên nó tuyến tính. Nếu $x + y = 0$ và $x - y = 0$ thì $x = y = 0$, nên nó là đơn ánh, và theo @cor:injective-iff-surjective, nó là một đẳng cấu. Ánh xạ ngược là $(u, v) \mapsto \bigl(\tfrac12(u + v),\ \tfrac12(u - v)\bigr)$.
3. Không. Cột thứ hai gấp đôi cột thứ nhất, nên các cột phụ thuộc tuyến tính, khẳng định 3 không đúng, và do đó khẳng định 4 cũng không đúng.
:::

::: answer chk:graphics
1. $\begin{bmatrix} 1 & 0 & -1 \\ 0 & 1 & 3 \\ 0 & 0 & 1 \end{bmatrix}$. Ma trận này biến $(2, 2, 1)$ thành $(1, 5, 1)$, tức điểm $(1, 5)$.
2. Phép quay một góc $180^\circ$ quanh $\mathbf{c} = (1, 1)$ là $\mathbf{v} \mapsto -(\mathbf{v} - \mathbf{c}) + \mathbf{c} = -\mathbf{v} + (2, 2)$, với ma trận $\begin{bmatrix} -1 & 0 & 2 \\ 0 & -1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
3. Theo @eq:perspective, $(3, 0, -6)$ hiện lên tại $(3/6, 0) = (0.5, 0)$, và $(3, 0, -12)$ tại $(0.25, 0)$: xa gấp đôi thì cách tâm một nửa.
:::

## Bài tập

::: solution exr:which-linear
1. Không tuyến tính: $T(2(1, 1)) = (4, 4)$, nhưng $2T(1, 1) = (4, 2)$.
2. Tuyến tính: đó là ánh xạ của ma trận $\begin{bmatrix} 2 & 0 & -1 \\ 0 & 0 & 0 \end{bmatrix}$.
3. Tuyến tính: đó là tổng của hai phép lấy giá trị.
4. Không tuyến tính: $(2 \cdot 1)^2 = 4$, nhưng $2 \cdot 1^2 = 2$.
5. Tuyến tính: $B(A + C) = BA + BC$ và $B(cA) = c(BA)$.
6. Không tuyến tính: $(2I)^{\mathsf T}(2I) = 4I$, nhưng $2(I^{\mathsf T}I) = 2I$.
:::

::: solution exr:standard-matrices
1. $\mathbf{e}_1 \mapsto (\cos\theta, \sin\theta)$ và $\mathbf{e}_2 \mapsto (-\sin\theta, \cos\theta)$, nên ma trận là $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$.
2. Điểm gần $\mathbf{e}_1$ nhất trên đường thẳng là $(\tfrac12, \tfrac12)$, và với $\mathbf{e}_2$ cũng vậy. Ma trận là $\frac12\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. $\begin{bmatrix} 1 & -1 & 0 \\ 0 & 0 & 2 \end{bmatrix}$.
4. $\mathbf{e}_1 \mapsto \mathbf{e}_2$, $\mathbf{e}_2 \mapsto \mathbf{e}_3$ và $\mathbf{e}_3 \mapsto \mathbf{e}_1$, nên ma trận là $\begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$. Sau ba bước, mỗi tọa độ trở về vị trí cũ, nên lập phương của nó là $I$.
:::

::: solution exr:matrix-in-bases
1. $T1 = (1, 1)$, $Tx = (0, 1)$ và $Tx^2 = (0, 1)$, nên ma trận là $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 1 \end{bmatrix}$.
2. $T\bigl(x(x - 1)\bigr) = (0, 0)$, nên ma trận là $\begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \end{bmatrix}$.
3. Hai cột đầu độc lập tuyến tính, nên hạng bằng 2, và cột thứ ba cho thấy $x(x - 1)$ thuộc hạt nhân. Theo @thm:rank-nullity-maps, số khuyết bằng $3 - 2 = 1$, nên hạt nhân là tập các bội của $x(x - 1)$.
:::

::: solution exr:kernels-images
1. $D^2p = 0$ khi và chỉ khi $p$ có bậc không quá 1, nên $\ker D^2 = \mathcal{P}_1$, có số chiều 2. Ảnh là $\mathcal{P}_2$, có số chiều 3, và $5 = 2 + 3$.
2. Hạt nhân là tập các ma trận có vết bằng 0, có số chiều 8. Ảnh là $\mathbb{R}$, và $9 = 8 + 1$.
3. Hạt nhân là tập các ma trận đối xứng, có số chiều $n(n + 1)/2$: các phần tử trên và phía trên đường chéo là tự do. Mỗi $B = A - A^{\mathsf T}$ có $B^{\mathsf T} = -B$, và không gian các ma trận như vậy có số chiều $n(n - 1)/2$. Theo định lý, ảnh có số chiều $n^2 - n(n + 1)/2 = n(n - 1)/2$, nên nó là toàn bộ không gian đó.
4. $MX = 0$ khi và chỉ khi mỗi cột của $X$ thuộc $N(M)$, gồm các bội của $(2, -1)$. Vậy hạt nhân có số chiều 2. Các cột của $MX$ thuộc $C(M)$, gồm các bội của $(1, 2)$, và mỗi ma trận như vậy đều là một giá trị: vậy ảnh có số chiều 2, và $4 = 2 + 2$.
:::

::: solution exr:shift-polynomial
1. $(p + q)(x + 1) = p(x + 1) + q(x + 1)$ và $(cp)(x + 1) = c\,p(x + 1)$. Vì $S1 = 1$, $Sx = 1 + x$ và $Sx^2 = 1 + 2x + x^2$, ma trận là $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
2. Ánh xạ $p(x) \mapsto p(x - 1)$ hoàn tác $S$. Ma trận của nó là $\begin{bmatrix} 1 & -1 & 1 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{bmatrix}$, và tích của hai ma trận là $I$.
3. $D1 = 0$, $D(x + 1) = 1$ và $D(x + 1)^2 = 2(x + 1)$, nên ma trận là $\begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 2 \\ 0 & 0 & 0 \end{bmatrix}$, giống như theo cơ sở $1, x, x^2$. Ma trận chuyển cơ sở $P$ có các cột $[1]$, $[x + 1]$, $[(x + 1)^2]$, nên $P = [S]$. Theo @thm:change-of-basis và @thm:composition-matrix, ma trận mới là $[S]^{-1}[D][S] = [S^{-1}DS]$. Đạo hàm của $p(x + 1)$ là $p'(x + 1)$, nên $DS = SD$ và $S^{-1}DS = D$.
:::

::: solution exr:x-derivative
1. $T x^k = x \cdot kx^{k-1} = kx^k$, nên ma trận là ma trận đường chéo với các phần tử $0, 1, 2, 3$.
2. Hạt nhân là tập các hằng số. Ảnh được sinh bởi $x$, $x^2$, $x^3$: đó là tập các đa thức có $p(0) = 0$.
3. $T - cI$ có ma trận đường chéo với các phần tử $-c, 1 - c, 2 - c, 3 - c$. Nó là một đẳng cấu khi và chỉ khi không phần tử nào bằng 0, tức là khi $c$ khác 0, 1, 2 và 3.
:::

::: solution exr:projection-change
1. $T(1, 2) = (1, 2)$ và $T(-2, 1) = \mathbf{0}$, nên ma trận là $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$.
2. Với $P = \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix}$, $A = P\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}P^{-1} = \begin{bmatrix} 1 & 0 \\ 2 & 0 \end{bmatrix} \cdot \frac15\begin{bmatrix} 1 & 2 \\ -2 & 1 \end{bmatrix} = \frac15\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$.
3. $A^2 = \frac1{25}\begin{bmatrix} 5 & 10 \\ 10 & 20 \end{bmatrix} = A$. Một điểm đã nằm trên đường thẳng thì không dịch chuyển, nên chiếu lần thứ hai không thay đổi gì.
:::

::: solution exr:sequence-shifts
1. $LR(a_1, a_2, \dots) = L(0, a_1, a_2, \dots) = (a_1, a_2, \dots)$. Nhưng $RL(a_1, a_2, \dots) = (0, a_2, a_3, \dots)$, khác dãy ban đầu khi $a_1 \neq 0$.
2. $\ker L$ là tập các dãy $(c, 0, 0, \dots)$, và $L$ là toàn ánh. $\ker R = \{\mathbf{0}\}$, và $\operatorname{im} R$ là tập các dãy có $a_1 = 0$. Vì $R$ là đơn ánh nên $\ker RL = \ker L$, và $\operatorname{im} RL = \operatorname{im} R$.
3. Theo một cơ sở, $S$ và $T$ trở thành các ma trận vuông với $[S][T] = I$, theo @thm:composition-matrix. Theo @thm:one-sided-inverse, cũng có $[T][S] = I$, nên $TS = I$.
:::

::: solution exr:isomorphism-basis
1. Nếu $\sum c_i\,T\mathbf{v}_i = \mathbf{0}$ thì $T(\sum c_i\mathbf{v}_i) = \mathbf{0}$, và vì $T$ là đơn ánh nên $\sum c_i\mathbf{v}_i = \mathbf{0}$. Tính độc lập tuyến tính cho $c_i = 0$ với mọi $i$.
2. Mỗi $\mathbf{w}$ thuộc $W$ bằng $T\mathbf{v}$ với một $\mathbf{v}$ nào đó, và $\mathbf{v} = \sum c_i\mathbf{v}_i$. Vậy $\mathbf{w} = \sum c_i\,T\mathbf{v}_i$.
3. $T(U)$ là ảnh của thu hẹp của $T$ lên $U$, một ánh xạ tuyến tính từ $U$ vào $W$, nên theo @prop:kernel-image-subspaces, nó là một không gian con. Thu hẹp này là đơn ánh, nên theo @thm:rank-nullity-maps, $\dim T(U) = \dim U - 0$.
:::

::: solution exr:affine-moves
1. Phép đối xứng biến $(x, y)$ thành $(x, 2 - y)$, với ma trận $\begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 2 \\ 0 & 0 & 1 \end{bmatrix}$.
2. Với $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ và $\mathbf{c} = (1, 2)$, ta có $R\mathbf{c} = (-2, 1)$ và $\mathbf{c} - R\mathbf{c} = (3, 1)$. Ma trận là $\begin{bmatrix} 0 & -1 & 3 \\ 1 & 0 & 1 \\ 0 & 0 & 1 \end{bmatrix}$, và nó giữ nguyên $(1, 2)$.
3. Phép quay một góc $\theta$ quanh $\mathbf{c}$ có ma trận với các khối $R_\theta$ và $\mathbf{c} - R_\theta\mathbf{c}$, còn phép quay một góc $-\theta$ quanh $\mathbf{d}$ có các khối $R_{-\theta}$ và $\mathbf{d} - R_{-\theta}\mathbf{d}$. Theo @prop:affine-matrix, ánh xạ hợp có khối trên bên trái là $R_{-\theta}R_\theta = I$, nên nó là một phép tịnh tiến.
:::

::: hint exr:rank-nullity-second-proof
Để chứng minh tính độc lập tuyến tính, tác động $T$ lên $\sum a_i\mathbf{u}_i + \sum b_j\mathbf{k}_j = \mathbf{0}$: ta được $\sum a_i\mathbf{w}_i = \mathbf{0}$. Để chứng minh tính chất sinh, viết $T\mathbf{v} = \sum a_i\mathbf{w}_i$ và chứng minh rằng $\mathbf{v} - \sum a_i\mathbf{u}_i$ thuộc hạt nhân. Ảnh hữu hạn chiều vì $T$ biến một cơ sở của $V$ thành một danh sách hữu hạn sinh ra $\operatorname{im} T$.
:::

::: hint exr:kernel-equals-image
1. Hai số chiều bằng nhau $k$ sẽ cho $3 = k + k$.
2. Thử $T(x_1, x_2, x_3, x_4) = (x_3, x_4, 0, 0)$.
3. Mỗi $T\mathbf{v}$ thuộc ảnh, nên thuộc hạt nhân, và $T(T\mathbf{v}) = \mathbf{0}$. Ngược lại, $T(T\mathbf{v}) = \mathbf{0}$ nói rằng $T\mathbf{v}$ thuộc hạt nhân.
:::

::: hint exr:product-rank
1. Mỗi $ST\mathbf{v}$ là một giá trị của $S$. Ảnh của $ST$ là ảnh của thu hẹp của $S$ lên $\operatorname{im} T$, nên theo @thm:rank-nullity-maps, số chiều của nó không vượt quá $\dim \operatorname{im} T$.
2. Dùng @thm:composition-matrix với các cơ sở chính tắc.
3. Thử $A = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$.
:::

::: hint exr:st-and-ts
1. Nếu $T\mathbf{v} = \mathbf{0}$ thì $\lambda\mathbf{v} = S(T\mathbf{v}) = \mathbf{0}$, điều này không thể xảy ra. Khi đó $TS(T\mathbf{v}) = T(ST\mathbf{v}) = T(\lambda\mathbf{v}) = \lambda\,T\mathbf{v}$.
2. Thử $T(x, y) = x$ và $S(x) = (x, 0)$, với $\mathbf{v} = (0, 1)$.
:::

::: hint exr:space-of-maps
1. Tọa độ bảo toàn tổng và bội, nên $[S + T] = [S] + [T]$ và $[cT] = c[T]$, xét từng cột một. Theo @prop:map-from-basis, mỗi ma trận là ma trận của đúng một ánh xạ tuyến tính.
2. Dùng @thm:isomorphic-iff-dimension.
3. Ma trận có phần tử 1 ở vị trí $(i, j)$ ứng với ánh xạ biến $\mathbf{v}_j$ thành $\mathbf{w}_i$ và biến các vectơ cơ sở còn lại của $\mathcal{B}$ thành $\mathbf{0}$.
:::

::: hint exr:rank-normal-form
1. Lấy $\mathcal{B} = (\mathbf{v}_1, \dots, \mathbf{v}_r, \mathbf{k}_1, \dots, \mathbf{k}_q)$ từ chứng minh, và bổ sung $T\mathbf{v}_1, \dots, T\mathbf{v}_r$ thành một cơ sở $\mathcal{C}$ của $W$.
2. Sau một phép đổi cơ sở của $\mathbb{R}^n$ và $\mathbb{R}^m$, cả hai ma trận đều bằng cùng một ma trận $N_r$. Với chiều ngược lại, các thừa số khả nghịch không làm thay đổi hạng, như trong chứng minh của @prop:similar-trace.
:::

::: hint exr:hermite-interpolation
1. $p(0) = p'(0) = 0$ cho $p = x^2(a + bx)$. Khi đó $p(1) = a + b = 0$ và $p'(1) = 2a + 3b = 0$ cho $a = b = 0$. Cả hai không gian đều có số chiều 4, nên hãy dùng @cor:injective-iff-surjective.
2. $p = 1 + cx^2 + dx^3$ với $1 + c + d = 0$ và $2c + 3d = 0$, nên $p = 1 - 3x^2 + 2x^3$.
3. Bốn đa thức $H^{-1}\mathbf{e}_i$ lập thành một cơ sở của $\mathcal{P}_3$. Mỗi đoạn của một đường cong có điểm đầu, điểm cuối và độ dốc ở hai đầu cho trước là một tổ hợp của chúng, và các đoạn kề nhau nối với nhau mà không tạo thành góc gãy.
:::

::: hint exr:sylvester-rank
Ánh xạ của $A$ trên $C(B)$ có ảnh $C(AB)$ và hạt nhân $N(A) \cap C(B)$. Vậy $\operatorname{rank}(AB) = \operatorname{rank} B - \dim(N(A) \cap C(B)) \ge \operatorname{rank} B - \dim N(A)$, và $\dim N(A) = n - \operatorname{rank} A$. Để có dấu bằng với $AB = 0$, lấy các ma trận đường chéo cỡ $n \times n$: $A$ có $r$ số 1 rồi đến các số 0, và $B$ có $r$ số 0 rồi đến các số 1.
:::

::: hint exr:rodrigues-rotation
1. Phép quay giữ nguyên $(\mathbf{k} \cdot \mathbf{v})\mathbf{k}$. Trong mặt phẳng trực giao với $\mathbf{k}$, vectơ $\mathbf{k} \times \mathbf{v}_\perp$ là $\mathbf{v}_\perp$ quay đi $90^\circ$, với cùng độ dài, nên phép quay biến $\mathbf{v}_\perp$ thành $(\cos t)\mathbf{v}_\perp + (\sin t)\,\mathbf{k} \times \mathbf{v}_\perp$. Dùng $\mathbf{k} \times \mathbf{v}_\perp = \mathbf{k} \times \mathbf{v}$.
2. $(\mathbf{k} \cdot \mathbf{v})\mathbf{k} = \mathbf{k}\mathbf{k}^{\mathsf T}\mathbf{v}$ và $\mathbf{k} \times \mathbf{v} = K\mathbf{v}$.
3. Với $\cos t = -\tfrac12$, $\sin t = \tfrac{\sqrt3}{2}$ và $\mathbf{k}\mathbf{k}^{\mathsf T}$ là ma trận có mọi phần tử bằng $\tfrac13$, kết quả là $R = \begin{bmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$.
4. Dời $\mathbf{c}$ về gốc tọa độ, quay, rồi dời trở lại, như trong @ex:rotation-about-point. Hàm `RotateAxis` trong `examples/A1/graphics/transform.go` dựng phép quay quanh một đường thẳng đi qua gốc tọa độ.
:::
