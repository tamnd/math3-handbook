---
title: "Lời giải"
source: content/G5-algebraic-topology/09-cohomology/solutions.md
source_hash: "e00b1c65"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:coh-examples
1. Các giá trị là $\delta g([0,1]) = 2$, $\delta g([1,2]) = -1$, $\delta g([0,2]) = 1$, $\delta g([3,4]) = 2$, $\delta g([4,5]) = -3$ và $\delta g([3,5]) = -1$. Quanh tam giác bên trong, tổng là $2 - 3 + 1 = 0$, như với mọi đối biên.
2. Nó không nói gì cả. Đồ thị không có tam giác nào, nên không có đối xích bậc $2$ nào, và $\delta f = 0$ đúng với mọi hàm $f$ trên các cạnh.
3. Cho các đỉnh là $0, 1, 2, 3$, và cho $f$ là một đối chu trình bậc $1$. Đặt $g(0) = 0$ và $g(i) = f([0, i])$ với $i = 1, 2, 3$. Với $0 < i < j$, điều kiện đối chu trình trên tam giác $[0, i, j]$ có dạng $f([i, j]) - f([0, j]) + f([0, i]) = 0$, nên $f([i, j]) = g(j) - g(i)$. Ngoài ra $f([0, i]) = g(i) - g(0)$. Vậy $f = \delta g$.
:::

::: answer chk:coh-coefficients
1. Theo @lem:coh-tensor-rules, $\mathbb{Z}/4 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/\gcd(4, 6) = \mathbb{Z}/2$, và $(\mathbb{Z} \oplus \mathbb{Z}/3) \otimes \mathbb{Z}/6 \cong \mathbb{Z}/6 \oplus \mathbb{Z}/3$.
2. Qua $\mathbb{Z} \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$, $k \otimes b \mapsto k b$, phần tử $2 \otimes 1$ được biến thành $0$, nên nó bằng $0$. Nhóm $2 \mathbb{Z}$ đẳng cấu với $\mathbb{Z}$ qua $2 k \mapsto k$, và đẳng cấu này gửi $2 \otimes 1$ tới $1 \otimes 1$, khác $0$. Vậy phép nhúng $2 \mathbb{Z} \to \mathbb{Z}$ là đơn ánh, nhưng tích tensor của nó với $\mathbb{Z}/2$ bằng $0$.
3. Các xích với hệ số trong $\mathbb{Z}/2$ là $\mathbb{Z}/2$ ở các bậc $0$ và $1$. Biên của cạnh là $v - v = 0$. Vậy $H_0(S^1; \mathbb{Z}/2) \cong H_1(S^1; \mathbb{Z}/2) \cong \mathbb{Z}/2$, và các nhóm khác bằng $0$.
:::

::: answer chk:coh-ext
1. Theo @prop:coh-ext-cyclic và @prop:coh-tor-cyclic, $\operatorname{Ext}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4) \cong \mathbb{Z}/\gcd(6, 4) \oplus 0 = \mathbb{Z}/2$, và $\operatorname{Tor}(\mathbb{Z}/6 \oplus \mathbb{Z}, \mathbb{Z}/4) \cong \mathbb{Z}/2$.
2. $\operatorname{Ext}(\mathbb{Z}/n, \mathbb{Q}) \cong \mathbb{Q}/n \mathbb{Q} = 0$, vì mỗi số hữu tỉ là $n$ lần một số hữu tỉ khác. $\operatorname{Tor}(\mathbb{Z}/n, \mathbb{Q})$ là tập các $x \in \mathbb{Q}$ với $n x = 0$, nên nó bằng $0$.
3. Ánh xạ $\mathbb{Z} \to \mathbb{Z}/2 \oplus \mathbb{Z}/3$, $1 \mapsto (1, 1)$, là toàn ánh, vì $(1, 1)$ có cấp $6$. Hạt nhân của nó là $6 \mathbb{Z}$. Vậy $0 \to \mathbb{Z} \xrightarrow{6} \mathbb{Z} \to \mathbb{Z}/2 \oplus \mathbb{Z}/3 \to 0$ là một giải thức tự do.
:::

::: answer chk:coh-cohomology
1. Các đối xích là $\mathbb{Z}$ ở các bậc $0$ và $1$, và $\delta v^*$ bằng $v^*(\partial e) = v^*(v - v) = 0$ trên cạnh $e$. Vậy $H^0(S^1) \cong H^1(S^1) \cong \mathbb{Z}$, và các nhóm khác bằng $0$.
2. Một đối chu trình bậc $0$ là một hàm hằng trên mỗi thành phần liên thông đường (@exr:coh-h0). Vậy $H^0(X; \mathbb{Z}/3) \cong (\mathbb{Z}/3)^2$.
3. Theo @eq:coh-rp2-delta, $\delta (a^* + c^*) = (- \sigma^* + \tau^*) + (\sigma^* + \tau^*) = 2 \tau^*$. Với hệ số nguyên, đối xích này khác $0$, nên $a^* + c^*$ không phải là một đối chu trình. Với hệ số trong $\mathbb{Z}/2$ nó bằng $0$, nên $a^* + c^*$ là một đối chu trình.
:::

::: answer chk:coh-uct
1. Theo @eq:coh-uct-space, $H^0 \cong \mathbb{Z}$, $H^1 \cong \operatorname{Hom}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Z}) \cong \mathbb{Z}^2$, $H^2 \cong \operatorname{Hom}(\mathbb{Z}/4, \mathbb{Z}) \oplus \operatorname{Ext}(\mathbb{Z}^2 \oplus \mathbb{Z}/3, \mathbb{Z}) \cong \mathbb{Z}/3$ và $H^3 \cong \operatorname{Ext}(\mathbb{Z}/4, \mathbb{Z}) \cong \mathbb{Z}/4$. Các nhóm $H^n$ với $n \ge 4$ bằng $0$.
2. Với $G = \mathbb{Z}/2$, đối đồng điều là $\mathbb{Z}/2$, $(\mathbb{Z}/2)^2$, $\mathbb{Z}/2 \oplus 0$ và $\operatorname{Ext}(\mathbb{Z}/4, \mathbb{Z}/2) \cong \mathbb{Z}/2$ ở các bậc $0$ tới $3$. Theo @thm:coh-uct-homology, đồng điều là $\mathbb{Z}/2$, $(\mathbb{Z}/2)^2$, $\mathbb{Z}/4 \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ và $\operatorname{Tor}(\mathbb{Z}/4, \mathbb{Z}/2) \cong \mathbb{Z}/2$ ở các bậc $0$ tới $3$. Nhóm $\mathbb{Z}/3$ biến mất trong cả hai.
3. Bước 1 cần $B_{n-1}$ tự do, để @eq:coh-uct-split chẻ ra và dãy đối ngẫu của nó là khớp. Không có các nhóm tự do thì định lý sai. Phức có $\mathbb{Z}/2$ ở bậc $0$ và $0$ ở các bậc khác có $H_0 = \mathbb{Z}/2$, nhưng các đối xích của nó với giá trị trong $\mathbb{Z}$ đều bằng $0$. Vậy $H^1 = 0$, trong khi công thức cho $\operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$.
:::

::: answer chk:coh-computations
1. Theo @eq:coh-rpn, $H^k(\mathbb{R}P^5)$ là $\mathbb{Z}, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, \mathbb{Z}$ với $k = 0, \dots, 5$, và $H^k(\mathbb{R}P^6)$ là $\mathbb{Z}, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2$ với $k = 0, \dots, 6$. Mọi nhóm bậc cao hơn đều bằng $0$.
2. Theo @exr:coh-lens với $d = \gcd(6, 4) = 2$, các nhóm là $\mathbb{Z}/4, \mathbb{Z}/2, \mathbb{Z}/2, \mathbb{Z}/4$ ở các bậc $0$ tới $3$, và bằng $0$ ở các bậc cao hơn.
3. Theo @eq:coh-uct-z, $H^1(N_3) \cong \mathbb{Z}^2$ và $H^2(N_3) \cong \mathbb{Z}/2$.
:::

::: answer chk:coh-circle-maps
1. Mặt cầu $S^2$ là đơn liên, nên $H^1(S^2) \cong \operatorname{Hom}(\pi_1(S^2), \mathbb{Z}) = 0$ theo @prop:coh-h1-hom. Theo @thm:coh-circle-maps, tập $[S^2, S^1]$ có một phần tử.
2. Ánh xạ này là $f_{3, -1}$ của @eq:coh-torus-map. Số vòng quấn của nó dọc theo $a$ là $3$ và dọc theo $b$ là $-1$, nên $\Theta[f]$ là lớp nhận giá trị $3$ trên $a$ và $-1$ trên $b$.
3. $H^1(S^1 \vee S^1) \cong \mathbb{Z}^2$, nên có đếm được vô hạn lớp, mỗi lớp ứng với một cặp số nguyên. Một lớp được cho bởi các bậc của ánh xạ trên hai đường tròn.
:::

## Bài tập

::: solution exr:coh-tensor-zero
Trong mọi tích tensor, $a \otimes 0 = a \otimes (0 + 0) = 2 (a \otimes 0)$, nên $a \otimes 0 = 0$, và tương tự $0 \otimes b = 0$. Trong $\mathbb{Z}/2 \otimes \mathbb{Z}/3$,
$$ a \otimes b = 3 (a \otimes b) - 2 (a \otimes b) = a \otimes 3 b - 2 a \otimes b = a \otimes 0 - 0 \otimes b = 0 . $$
Các phần tử $a \otimes b$ sinh ra nhóm, nên nhóm bằng $0$. Khi $\gcd(m, n) = 1$, chọn các số nguyên $s$, $t$ với $s m + t n = 1$. Khi đó $a \otimes b = s (m a \otimes b) + t (a \otimes n b) = 0$ với $a \in \mathbb{Z}/m$ và $b \in \mathbb{Z}/n$.
:::

::: solution exr:coh-h0
Không có đối xích bậc $(-1)$ nào, nên $H^0(X; G)$ là nhóm các đối chu trình bậc $0$. Một đối xích bậc $0$ là một hàm $\varphi$ từ các điểm của $X$ vào $G$. Với một đơn hình kỳ dị $1$ chiều $\sigma$, tức là một đường đi, $(\delta \varphi)(\sigma) = \varphi(\sigma(1)) - \varphi(\sigma(0))$. Vậy $\varphi$ là một đối chu trình khi và chỉ khi nó nhận cùng một giá trị tại hai đầu của mỗi đường đi, tức là khi nó hằng trên mỗi thành phần liên thông đường.

Không gian $X = \{ 0 \} \cup \{ 1/k : k \ge 1 \}$ là đếm được, và mỗi đường đi trong nó là hằng, vì ảnh của đường đi là liên thông. Vậy mỗi điểm là một thành phần liên thông đường. Khi đó $H_0(X)$ là nhóm tự do trên tập đếm được $X$, nên nó đếm được. Nhưng $H^0(X; \mathbb{Z})$ là nhóm mọi hàm $X \to \mathbb{Z}$, và riêng các hàm nhận giá trị trong $\{ 0, 1 \}$ đã tạo thành một tập không đếm được.
:::

::: solution exr:coh-delta-squared
Viết $g_i = g(i)$. Khi đó $\delta g$ nhận các giá trị $g_1 - g_0$ trên $[0, 1]$, $g_2 - g_1$ trên $[1, 2]$ và $g_2 - g_0$ trên $[0, 2]$. Trên tam giác,
$$ \delta \delta g ([0, 1, 2]) = (g_2 - g_1) - (g_2 - g_0) + (g_1 - g_0) = 0 . $$
Tổng quát, $\delta \delta \varphi = \varphi \circ \partial \circ \partial = \varphi \circ 0 = 0$ với mọi đối xích $\varphi$.
:::

::: solution exr:coh-lean-hom
Phần tử $1 \in \mathbb{Z}/2$ thỏa mãn $1 + 1 = 0$. Vậy $2 f(x) = f(x + x) = f(0) = 0$ trong $\mathbb{Z}$ với mọi $x$, và $f(x) = 0$.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

example (f : ZMod 2 →+ ℤ) : f = 0 := by
  apply AddMonoidHom.ext
  intro x
  have hx : x + x = 0 := by
    revert x
    decide
  have h : f x + f x = 0 := by
    rw [← map_add, hx, map_zero]
  rw [AddMonoidHom.zero_apply]
  omega
```
:::

::: solution exr:coh-sphere-wedge
Không gian $S^2 \vee S^4$ có một cấu trúc CW với một ô trong mỗi chiều $0$, $2$ và $4$. Không có hai ô nào ở hai chiều liền kề, nên mọi biên ô đều bằng $0$. Theo @thm:cell-cellular-singular, $H_n(S^2 \vee S^4)$ là $\mathbb{Z}$ khi $n = 0, 2, 4$ và bằng $0$ trong các trường hợp khác. Theo @prop:coh-free-case, $H^n(S^2 \vee S^4)$ là $\mathbb{Z}$ khi $n = 0, 2, 4$ và bằng $0$ trong các trường hợp khác. Mặt xuyến có $H_n = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$ với $n = 0, 1, 2$ (@prop:cell-surfaces), nên $H^n(S^1 \times S^1)$ là $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.

Theo @prop:cell-cpn, $\mathbb{C}P^2$ cũng có một ô trong mỗi chiều $0$, $2$, $4$, và có cùng các nhóm. Vậy các nhóm đối đồng điều không phân biệt được hai không gian này. Chúng không tương đương đồng luân, nhưng chứng minh điều đó cần phép nhân trên đối đồng điều của chương sau.
:::

::: solution exr:coh-ext-tor-cyclic
Dùng giải thức $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$. Theo chứng minh của @prop:coh-ext-cyclic, $\operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/n) \cong (\mathbb{Z}/n) / m (\mathbb{Z}/n)$. Nhóm con $m (\mathbb{Z}/n)$ được sinh bởi $d$, nên nhóm thương là nhóm cyclic cấp $d$. Nó được sinh bởi lớp của đồng cấu $F_1 = \mathbb{Z} \to \mathbb{Z}/n$ với $1 \mapsto 1$. Theo @prop:coh-tor-cyclic, $\operatorname{Tor}(\mathbb{Z}/m, \mathbb{Z}/n)$ là tập các $x \in \mathbb{Z}/n$ với $m x = 0$. Đó là các bội của $n/d$, một nhóm cyclic cấp $d$ sinh bởi $n/d$.

Với phần thứ hai, viết $A \cong \mathbb{Z}^b \oplus \mathbb{Z}/t_1 \oplus \cdots \oplus \mathbb{Z}/t_s$ (@thm:fab-structure). Theo @prop:coh-tor-cyclic, $\operatorname{Tor}(\mathbb{Z}, \mathbb{Q}/\mathbb{Z}) = 0$, và $\operatorname{Tor}(\mathbb{Z}/t, \mathbb{Q}/\mathbb{Z})$ là tập các $x \in \mathbb{Q}/\mathbb{Z}$ với $t x = 0$. Tập này được sinh bởi lớp của $1/t$, và nó là nhóm cyclic cấp $t$. Vậy $\operatorname{Tor}(A, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/t_1 \oplus \cdots \oplus \mathbb{Z}/t_s$, chính là nhóm con xoắn của $A$.
:::

::: solution exr:coh-klein
Với hệ số trong $\mathbb{Z}/2$, các dấu biến mất. Mỗi đối xích $\delta a^*$, $\delta b^*$ và $\delta c^*$ đều bằng $\sigma^* + \tau^*$, và $\delta v^* = 0$. Vậy $H^0(K; \mathbb{Z}/2) \cong \mathbb{Z}/2$. Đối xích $x a^* + y b^* + z c^*$ là một đối chu trình khi $x + y + z = 0$ trong $\mathbb{Z}/2$. Các đối chu trình này tạo thành một nhóm cấp $4$, và không có đối biên nào ở bậc $1$. Vậy $H^1(K; \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2$, với cơ sở $a^* + c^*$, $a^* + b^*$. Ở bậc $2$, các đối biên là $0$ và $\sigma^* + \tau^*$, nên $H^2(K; \mathbb{Z}/2) \cong \mathbb{Z}/2$, sinh bởi lớp của $\sigma^*$.

Theo @thm:coh-uct với $H_0(K) = \mathbb{Z}$, $H_1(K) = \mathbb{Z} \oplus \mathbb{Z}/2$ và $H_2(K) = 0$:
$$ H^1(K; \mathbb{Z}/2) \cong \operatorname{Hom}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}/2) \cong (\mathbb{Z}/2)^2 , \qquad H^2(K; \mathbb{Z}/2) \cong \operatorname{Ext}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}/2) \cong \mathbb{Z}/2 . $$
Hai cách cho cùng kết quả.
:::

::: solution exr:coh-lens
Phức đối xích ô của Mục 9.6 với hệ số trong $\mathbb{Z}/k$ là
$$ \mathbb{Z}/k \xrightarrow{0} \mathbb{Z}/k \xrightarrow{m} \mathbb{Z}/k \xrightarrow{0} \mathbb{Z}/k . $$
Vậy $H^0$ và $H^3$ là $\mathbb{Z}/k$. $H^1$ là hạt nhân của phép nhân với $m$ trên $\mathbb{Z}/k$, tức là các bội của $k/d$, một nhóm cấp $d$. $H^2$ là $(\mathbb{Z}/k) / m (\mathbb{Z}/k)$, và $m (\mathbb{Z}/k)$ được sinh bởi $d$, nên $H^2 \cong \mathbb{Z}/d$. Theo @prop:coh-cellular, đây chính là các nhóm kỳ dị.

Với @thm:coh-uct và $H_* = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$: $H^1 \cong \operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/k) \cong \mathbb{Z}/d$ (@prop:modh-hom-cyclic), $H^2 \cong \operatorname{Ext}(\mathbb{Z}/m, \mathbb{Z}/k) \cong \mathbb{Z}/d$ và $H^3 \cong \operatorname{Hom}(\mathbb{Z}, \mathbb{Z}/k) \cong \mathbb{Z}/k$.
:::

::: solution exr:coh-hom-z2-z
Một đồng cấu $f \colon \mathbb{Z}/2 \to \mathbb{Z}$ thỏa mãn $2 f(1) = f(0) = 0$, nên $f(1) = 0$ và $f = 0$. Một đồng cấu $\mathbb{Z}/2 \to \mathbb{Q}/\mathbb{Z}$ gửi $1$ tới một phần tử $x$ với $2 x = 0$, tức là tới $0$ hoặc tới lớp của $1/2$. Cả hai lựa chọn đều cho đồng cấu, nên $\operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2$.

Ở đây $H_0(\mathbb{R}P^2) = \mathbb{Z}$, $H_1(\mathbb{R}P^2) = \mathbb{Z}/2$ và $H_2(\mathbb{R}P^2) = 0$ (@prop:shom-rp2). Ở bậc $1$, @thm:coh-uct cho dãy khớp $0 \to \operatorname{Ext}(\mathbb{Z}, \mathbb{Z}) \to H^1(\mathbb{R}P^2) \xrightarrow{\operatorname{ev}} \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Z}) \to 0$. Cả hai nhóm ở hai đầu đều bằng $0$, nhóm thứ nhất vì $\mathbb{Z}$ là tự do. Vậy $H^1(\mathbb{R}P^2) = 0$. Ở bậc $2$, ánh xạ $\operatorname{ev}$ đi vào $\operatorname{Hom}(H_2(\mathbb{R}P^2), \mathbb{Z}) = 0$, nên $H^2(\mathbb{R}P^2) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$ theo @prop:coh-ext-cyclic. Với $G = \mathbb{Q}/\mathbb{Z}$, @thm:coh-uct cho $H^0 \cong \mathbb{Q}/\mathbb{Z}$ và
$$ H^1(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Hom}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/2 , \qquad H^2(\mathbb{R}P^2; \mathbb{Q}/\mathbb{Z}) \cong \operatorname{Ext}(\mathbb{Z}/2, \mathbb{Q}/\mathbb{Z}) . $$
Nhóm cuối là $(\mathbb{Q}/\mathbb{Z}) / 2 (\mathbb{Q}/\mathbb{Z}) = 0$, vì mỗi phần tử của $\mathbb{Q}/\mathbb{Z}$ là hai lần một phần tử khác. Vậy với các hệ số này, phần xoắn xuất hiện ở bậc $1$, nơi $\operatorname{ev}$ phát hiện được nó.
:::

::: solution exr:coh-mv-torus
Mỗi tập $A$, $B$ là một hình vành khăn, nên nó tương đương đồng luân với $S^1$, với $H^0 \cong H^1 \cong \mathbb{Z}$. Giao của chúng là hai hình vành khăn, với $H^0 \cong H^1 \cong \mathbb{Z}^2$. Mọi nhóm $H^2$ của các không gian này đều bằng $0$. Dãy của @thm:coh-cohomology-axioms có dạng
$$ 0 \to H^0(T) \to \mathbb{Z}^2 \xrightarrow{\alpha} \mathbb{Z}^2 \to H^1(T) \to \mathbb{Z}^2 \xrightarrow{\beta} \mathbb{Z}^2 \to H^2(T) \to 0 . $$
Ánh xạ $\alpha$ là hiệu của hai phép hạn chế, $(x, y) \mapsto (x - y, x - y)$. Đường tròn lõi của mỗi thành phần của $A \cap B$ đồng luân trong $A$ với lõi của $A$, và trong $B$ với lõi của $B$. Khi các lõi này được định hướng cùng chiều, $\beta$ cũng là $(x, y) \mapsto (x - y, x - y)$. Vậy $\ker \alpha \cong \mathbb{Z}$, $\operatorname{coker} \alpha \cong \mathbb{Z}$, $\ker \beta \cong \mathbb{Z}$ và $\operatorname{coker} \beta \cong \mathbb{Z}$. Điều này cho $H^0(T) \cong \mathbb{Z}$ và $H^2(T) \cong \mathbb{Z}$, cùng một dãy khớp ngắn $0 \to \mathbb{Z} \to H^1(T) \to \mathbb{Z} \to 0$. Dãy này chẻ ra vì nhóm bên phải là tự do, nên $H^1(T) \cong \mathbb{Z}^2$. Kết quả này khớp với @prop:coh-free-case và $H_*(T) = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.
:::

::: solution exr:coh-ext-compute
Gói `examples/G5/cohomology` có các hàm `Coker` và `ExtZ`, áp dụng dạng chuẩn Smith cho $P$ và cho $P^T$. Các hàm `Ext` và `Tor` của gói áp dụng các quy tắc gcd của @prop:coh-ext-cyclic và @prop:coh-tor-cyclic cho từng hạng tử cyclic.

Với $P$ có các hàng $(2, 4)$ và $(6, 8)$, ước chung lớn nhất của các phần tử là $2$ và định thức là $-8$, nên dạng Smith là $\operatorname{diag}(2, 4)$. Khi đó $A \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$, và $\operatorname{Ext}(A, \mathbb{Z}) \cong \operatorname{Ext}(A, \mathbb{Z}/4) \cong \operatorname{Tor}(A, \mathbb{Z}/4) \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$.

Với $P$ có các hàng $(2, 0)$, $(0, 3)$ và $(0, 0)$, $A \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}$, và $\operatorname{Ext}(A, \mathbb{Z}) \cong \mathbb{Z}^2 / P^T \mathbb{Z}^3 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$. Với $q = 4$, $\operatorname{Ext}(A, \mathbb{Z}/4) \cong \operatorname{Tor}(A, \mathbb{Z}/4) \cong \mathbb{Z}/2$, vì $\gcd(3, 4) = 1$ và phần tự do không đóng góp gì.
:::

::: solution exr:coh-cohomology-compute
Phương thức `Cohomology` của gói `examples/G5/cohomology` làm theo @alg:coh-coboundary, và `CohomologyModP` làm điều tương tự với hạng trên $\mathbb{Z}/p$. Hàm `UCT` làm theo @alg:coh-uct. Phép kiểm thử `TestTwoMethods` chạy cả hai trên mặt xuyến, $\mathbb{R}P^2$, chai Klein và $S^1 \vee S^1$ với các hệ số $\mathbb{Z}$, $\mathbb{Z}/2$, $\mathbb{Z}/3$ và $\mathbb{Z}/5$. Kết quả là bảng của Mục 9.5. Với các hệ số $\mathbb{Z}/3$ và $\mathbb{Z}/5$, hai mặt không định hướng được mất phần xoắn: $\mathbb{R}P^2$ cho $\mathbb{Z}/p, 0, 0$, và chai Klein cho $\mathbb{Z}/p, \mathbb{Z}/p, 0$. Cùng phép kiểm thử đó so sánh hai phương pháp trên $\mathbb{R}P^5$, $\mathbb{R}P^6$, các phức ô của $L(4, r)$ và $L(5, r)$, và phép kiểm thử `TestProjective` kiểm tra @eq:coh-rpn với mọi $n \le 6$ từ các đối xích.
:::

::: solution exr:coh-uct-proof
Viết $Z_n$, $B_n$ như trong chứng minh của @thm:coh-uct. Dãy @eq:coh-uct-split chẻ ra, nên $C_{n+1} = Z_{n+1} \oplus D_{n+1}$, và $\partial$ ánh xạ $D_{n+1}$ đẳng cấu lên $B_n$. Áp dụng dạng chuẩn Smith (@thm:snf-smith) cho phép bao hàm $B_n \subseteq Z_n$ giữa các nhóm tự do hạng hữu hạn, ta có một cơ sở $z_1, \dots, z_k$ của $Z_n$ và các số nguyên $d_1, \dots, d_r \ge 1$ sao cho $d_1 z_1, \dots, d_r z_r$ là một cơ sở của $B_n$. Cho $c_i \in D_{n+1}$ là phần tử với $\partial c_i = d_i z_i$. Khi đó các $c_i$ tạo thành một cơ sở của $D_{n+1}$. Làm điều này ở mỗi bậc, ta viết được $C$ thành tổng trực tiếp của các phức $\mathbb{Z} z_i$ với $i > r$, với $\mathbb{Z}$ ở bậc $n$, và $\mathbb{Z} c_i \xrightarrow{d_i} \mathbb{Z} z_i$ với $i \le r$.

Với $\mathbb{Z}$ ở bậc $n$, đồng điều là $\mathbb{Z}$ ở bậc $n$, và đối đồng điều là $G = \operatorname{Hom}(\mathbb{Z}, G)$ ở bậc $n$. Định lý đúng. Với $\mathbb{Z} \xrightarrow{d} \mathbb{Z}$ ở các bậc $n + 1$ và $n$, đồng điều là $\mathbb{Z}/d$ ở bậc $n$. Các đối xích là $G \xrightarrow{d} G$ ở các bậc $n$ và $n + 1$. Vậy $H^n = \{ g : d g = 0 \} \cong \operatorname{Hom}(\mathbb{Z}/d, G)$ và $H^{n+1} = G / d G \cong \operatorname{Ext}(\mathbb{Z}/d, G)$ theo @prop:coh-ext-cyclic. Định lý lại đúng.

Đồng điều, đối đồng điều, $\operatorname{Hom}(\cdot, G)$ và $\operatorname{Ext}(\cdot, G)$ biến tổng trực tiếp hữu hạn thành tổng trực tiếp (@prop:coh-ext-cyclic cho $\operatorname{Ext}$). Vậy @eq:coh-uct đúng với $C$.
:::

::: solution exr:coh-hom-ext-sequence
Vì $F_0$ và $F_1$ là tự do, một đồng cấu từ $F_i$ là một lựa chọn tự do các giá trị trên một cơ sở. Vậy $\operatorname{Hom}(F_i, \cdot)$ biến dãy khớp ngắn $0 \to G' \to G \to G'' \to 0$ thành một dãy khớp ngắn. Xem $\operatorname{Hom}(F_0, G) \xrightarrow{r^*} \operatorname{Hom}(F_1, G)$ như một phức đối xích ở các bậc $0$ và $1$. Khi đó ta có một dãy khớp ngắn các phức đối xích
$$ 0 \to \operatorname{Hom}(F, G') \to \operatorname{Hom}(F, G) \to \operatorname{Hom}(F, G'') \to 0 . $$
Đối đồng điều của nó ở bậc $1$ là $\operatorname{Ext}(A, \cdot)$ theo @def:coh-ext. Ở bậc $0$ nó là $\ker r^*$. Một ánh xạ $F_0 \to G$ triệt tiêu trên $r(F_1) = \ker q$ phân tích qua $q$, theo đúng một cách. Vậy $\ker r^* \cong \operatorname{Hom}(A, G)$. Dãy khớp dài @eq:coh-long-exact chính là dãy sáu số hạng, và nó kết thúc bằng $0$ vì các phức bằng $0$ ở bậc $2$.

Với một giải thức thứ hai, @thm:coh-ext-well-defined với $\alpha = 1$ cho các ánh xạ $f_0$, $f_1$. Chúng cảm sinh một ánh xạ đối xích giữa hai phức, với mỗi nhóm hệ số, và các ánh xạ này giao hoán với các ánh xạ giữa các nhóm hệ số. Theo tính tự nhiên của @eq:coh-long-exact, hai dãy sáu số hạng khớp với nhau. Theo định lý, các ánh xạ trên $\operatorname{Ext}$ là các đẳng cấu không phụ thuộc vào các lựa chọn, nên các ánh xạ của dãy không phụ thuộc vào giải thức.

Với $0 \to \mathbb{Z} \xrightarrow{n} \mathbb{Z} \to \mathbb{Z}/n \to 0$, dãy có dạng
$$ 0 \to \operatorname{Hom}(A, \mathbb{Z}) \xrightarrow{n} \operatorname{Hom}(A, \mathbb{Z}) \to \operatorname{Hom}(A, \mathbb{Z}/n) \to \operatorname{Ext}(A, \mathbb{Z}) \xrightarrow{n} \operatorname{Ext}(A, \mathbb{Z}) \to \operatorname{Ext}(A, \mathbb{Z}/n) \to 0 . $$
Với $A = \mathbb{Z}/m$ và $d = \gcd(m, n)$, nó là $0 \to 0 \to 0 \to \mathbb{Z}/d \to \mathbb{Z}/m \xrightarrow{n} \mathbb{Z}/m \to \mathbb{Z}/d \to 0$.
:::

::: solution exr:coh-h1-direct
Cho $\varphi$ là một đối chu trình bậc $1$. Ba sự kiện về các đơn hình kỳ dị cho ta các khẳng định.

1. Một đơn hình hằng $1$ chiều $\kappa_1$ là biên của đơn hình hằng $2$ chiều $\kappa_2$, vì $\partial \kappa_2 = \kappa_1 - \kappa_1 + \kappa_1$. Vậy $\varphi(\kappa_1) = (\delta \varphi)(\kappa_2) = 0$.
2. Một phép đồng luân giữa các đường đi giữ cố định hai đầu, từ $\lambda$ tới $\lambda'$, là một ánh xạ từ một hình vuông. Cắt hình vuông thành hai tam giác, ta được một xích bậc $2$ với biên là $\lambda - \lambda'$ cộng với các đơn hình hằng $1$ chiều. Vậy $\varphi(\lambda) = \varphi(\lambda')$.
3. Với các đường đi $\lambda$ và $\mu$ thỏa mãn $\lambda(1) = \mu(0)$, có một đơn hình kỳ dị $2$ chiều $\tau$ với các mặt $\mu$, $\lambda \cdot \mu$ và $\lambda$, sao cho $\partial \tau = \mu - \lambda \cdot \mu + \lambda$. Khi đó $\varphi(\lambda \cdot \mu) = \varphi(\lambda) + \varphi(\mu)$. Cùng với các ý 1 và 2, $\varphi(\bar{\lambda}) = - \varphi(\lambda)$ với đường đi ngược.

Theo các ý 2 và 3, $[\gamma] \mapsto \varphi(\gamma)$ là một đồng cấu $\pi_1(X, x_0) \to \mathbb{Z}$ được định nghĩa tốt. Nếu $\varphi = \delta g$ thì $\varphi(\gamma) = g(x_0) - g(x_0) = 0$ với mọi vòng, nên đồng cấu này chỉ phụ thuộc vào lớp của $\varphi$.

Với mỗi $x \in X$, chọn một đường đi $\alpha_x$ từ $x_0$ tới $x$, với $\alpha_{x_0}$ là hằng. Giả sử $\varphi(\gamma) = 0$ với mọi vòng. Với một đường đi $\sigma$ từ $x$ tới $y$, vòng $\alpha_x \cdot \sigma \cdot \bar{\alpha}_y$ cho $\varphi(\sigma) = \varphi(\alpha_y) - \varphi(\alpha_x)$. Vậy $\varphi = \delta g$ với $g(x) = \varphi(\alpha_x)$, và ánh xạ là đơn ánh. Để chứng minh toàn ánh, cho $\psi \colon \pi_1(X, x_0) \to \mathbb{Z}$ là một đồng cấu, và đặt $\varphi(\sigma) = \psi[\alpha_{\sigma(0)} \cdot \sigma \cdot \bar{\alpha}_{\sigma(1)}]$. Với một đơn hình kỳ dị $2$ chiều $\tau$, ba vòng ứng với các mặt của nó hợp thành một vòng đồng luân không qua $\tau$, nên $(\delta \varphi)(\tau) = 0$. Với một vòng $\gamma$ tại $x_0$, $\varphi(\gamma) = \psi[\gamma]$.
:::

::: solution exr:coh-circle-graphs
Viết $w(f) = (\deg (f \circ \gamma_e))_e$. Một phép đồng luân giữa các ánh xạ cho một phép đồng luân giữa các vòng $f \circ \gamma_e$, nên $w$ được định nghĩa trên các lớp (@prop:fgrp-circle-classes). Nó là một đồng cấu theo @eq:coh-degree-product.

*Toàn ánh.* Cho trước các số nguyên $n_e$, cho $f = 1$ trên $T$, và trên cạnh $e$ cho $f$ quấn $n_e$ lần, như trong bước 1 của chứng minh @thm:coh-circle-maps. Khi đó $w(f) = (n_e)$.

*Đơn ánh.* Cho $w(f) = 0$. Theo @thm:svk-graph-free, mỗi vòng tại $x_0$ đồng luân với một tích của các vòng $\gamma_e$ và các nghịch đảo của chúng. Vậy $f \circ \gamma$ có bậc $0$ với mọi vòng $\gamma$, và nó đồng luân không. Một đồ thị là liên thông đường và liên thông đường địa phương, nên theo @thm:covr-lifting-criterion, $f$ nâng được thành $\tilde{f} \colon X \to \mathbb{R}$. Khi đó $F_s = \exp \circ ((1 - s) \tilde{f})$ là một phép đồng luân từ $f$ tới ánh xạ hằng $1$.

Các đối xích của đồ thị là $\mathbb{Z}^V$ và $\mathbb{Z}^E$. Vì $X$ liên thông, $\ker \delta^0$ là các hàm hằng, nên $\delta^0$ có hạng $V - 1$. Theo @thm:coh-uct, $H^1(X) \cong \operatorname{Hom}(H_1(X), \mathbb{Z})$ là tự do, và hạng của nó là $E - (V - 1)$. Vậy cả hai vế của @thm:coh-circle-maps đều là $\mathbb{Z}^{E - V + 1}$.
:::

::: solution exr:coh-alexander
Nếu $\varphi$ và $\varphi'$ triệt tiêu trên các bộ nhỏ của các phủ $\mathcal{U}$ và $\mathcal{U}'$, thì $\varphi + \varphi'$ triệt tiêu trên các bộ nhỏ của phủ gồm các tập $U \cap U'$. Mỗi mặt của một bộ $\mathcal{U}$-nhỏ là $\mathcal{U}$-nhỏ, nên $\delta \varphi$ cũng bằng không địa phương. Vậy các hàm bằng không địa phương tạo thành một phức con.

Một đối xích bậc $0$ bằng không địa phương thì triệt tiêu tại mọi điểm, vì mỗi điểm nằm trong một tập của phủ. Vậy thương ở bậc $0$ là $\bar{C}^0$, và $H^0_{AS}$ là nhóm các hàm $\varphi \colon X \to G$ với $\delta \varphi$ bằng không địa phương. Điều đó có nghĩa là có một phủ mở $\mathcal{U}$ sao cho $\varphi(x_1) = \varphi(x_0)$ mỗi khi $x_0$ và $x_1$ nằm trong cùng một tập của $\mathcal{U}$. Điều này xảy ra đúng khi $\varphi$ là hằng địa phương.

Trên $X = \{ 0 \} \cup \{ 1/k \}$, một hàm hằng địa phương là hằng gần $0$, nên nó nhận giá trị $\varphi(0)$ tại $1/k$ với mọi $k$ đủ lớn. Một hàm như vậy được xác định bởi hữu hạn giá trị, nên $H^0_{AS}(X; \mathbb{Z})$ là đếm được. Theo @exr:coh-h0, $H^0(X; \mathbb{Z})$ là không đếm được. Lý thuyết của Alexander nhìn thấy điểm giới hạn $0$, còn đối đồng điều kỳ dị thì không.
:::

::: solution exr:coh-group-extensions
Viết mở rộng là $0 \to G \xrightarrow{i} E \xrightarrow{p} A \to 0$ và giải thức là $0 \to F_1 \xrightarrow{r} F_0 \xrightarrow{q} A \to 0$.

*Lớp.* Vì $F_0$ là tự do, $q$ nâng được thành $f_0 \colon F_0 \to E$ với $p f_0 = q$ (@thm:modh-free-universal). Khi đó $p f_0 r = q r = 0$, nên $f_0 r = i f_1$ với một $f_1 \colon F_1 \to G$ duy nhất. Một phép nâng khác là $f_0 + i g$ với $g \colon F_0 \to G$, và nó đổi $f_1$ thành $f_1 + g r = f_1 + r^* g$. Vậy lớp của $f_1$ trong $\operatorname{Ext}(A, G)$ được định nghĩa tốt. Một tương đương giữa các mở rộng biến phép nâng thành phép nâng, nên các mở rộng tương đương cho cùng một lớp. Với mở rộng chẻ ra $E = G \oplus A$, phép nâng $f_0 = (0, q)$ cho $f_1 = 0$.

*Toàn ánh.* Cho trước $\phi \colon F_1 \to G$, cho $E_\phi$ là thương của $G \oplus F_0$ theo các phần tử $(\phi(x), - r(x))$. Cho $i(g)$ là lớp của $(g, 0)$, và cho $p$ gửi lớp của $(g, y)$ tới $q(y)$. Ánh xạ $p$ được định nghĩa tốt và là toàn ánh. Nếu $q(y) = 0$ thì $y = r(x)$, và $(g, r(x))$ có cùng lớp với $(g + \phi(x), 0)$, nên $\ker p = i(G)$. Nếu $(g, 0) = (\phi(x), - r(x))$ thì $r(x) = 0$, nên $x = 0$ và $g = 0$, và $i$ là đơn ánh. Phép nâng $f_0$ gửi $y$ tới lớp của $(0, y)$ cho $f_0 r = i \phi$. Vậy $E_\phi$ có lớp là lớp của $\phi$.

*Đơn ánh.* Cho trước một mở rộng $E$ với phép nâng $f_0$ và ánh xạ $f_1$, ánh xạ $E_{f_1} \to E$ gửi lớp của $(g, y)$ tới $i(g) + f_0(y)$ được định nghĩa tốt, vì $i f_1 (x) - f_0 r(x) = 0$. Nó là ánh xạ đồng nhất trên $G$ và trên $A$, nên nó là một đẳng cấu theo @prop:exc-five-lemma. Nếu hai mở rộng có cùng lớp, ta có thể chọn các phép nâng của chúng với cùng một $f_1$, nên cả hai đều tương đương với $E_{f_1}$.

Với $A = G = \mathbb{Z}/p$ và giải thức $\mathbb{Z} \xrightarrow{p} \mathbb{Z}$, lấy $\phi(1) = k$. Với $k = 0$, mở rộng chẻ ra. Với $k \ne 0$, lớp $y$ của $(0, 1)$ có $p y$ bằng lớp của $(0, p)$, tức là $i(k) \ne 0$, nên $E_\phi \cong \mathbb{Z}/p^2$. Có $p$ mở rộng: mở rộng chẻ ra và, với $j = 1, \dots, p - 1$, các dãy $0 \to \mathbb{Z}/p \to \mathbb{Z}/p^2 \to \mathbb{Z}/p \to 0$ với ánh xạ thứ nhất $1 \mapsto j p$ và ánh xạ thứ hai là phép rút gọn. Chúng đôi một không tương đương, dù các nhóm ở giữa của chúng đẳng cấu với nhau.
:::
