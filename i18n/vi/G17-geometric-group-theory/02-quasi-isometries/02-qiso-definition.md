---
title: "Tựa đẳng cự"
source: content/G17-geometric-group-theory/02-quasi-isometries/02-qiso-definition.md
source_hash: "85b738ca"
translator: agent
reviewed_by: ""
---

::: definition def:qiso-embedding (Phép nhúng tựa đẳng cự)
Cho $L \geq 1$ và $C \geq 0$. Một ánh xạ $f \colon X \to Y$ giữa các không gian mêtric là một **phép nhúng tựa đẳng cự** với các hằng số $(L, C)$ nếu với mọi $x, x' \in X$
$$ \frac1L d(x, x') - C \leq d(f(x), f(x')) \leq L \, d(x, x') + C . $$ {#eq:qiso-embedding}
:::

::: definition def:qiso-quasi-isometry (Tựa đẳng cự)
Một **tựa đẳng cự** với các hằng số $(L, C)$ là một phép nhúng tựa đẳng cự $f \colon X \to Y$ với các hằng số này và có tính chất sau. Mỗi điểm của $Y$ cách một điểm nào đó của $f(X)$ không quá $C$. Hai không gian mêtric là tựa đẳng cự với nhau nếu có một tựa đẳng cự từ không gian này đến không gian kia.
:::

::: example ex:qiso-rounding (Làm tròn xuống)
Ánh xạ $f \colon \mathbb{R} \to \mathbb{Z}$, $f(x) = \lfloor x \rfloor$, thỏa mãn $|x - y| - 1 < |f(x) - f(y)| < |x - y| + 1$ và là toàn ánh. Nó là một tựa đẳng cự với $L = 1$ và $C = 1$. Phép nhúng chính tắc $\mathbb{Z} \to \mathbb{R}$ có các hằng số $L = 1$ và $C = \frac12$. Tương tự, phép nhúng chính tắc của $G$ vào $\mathrm{Cay}(G, S)$ có các hằng số $(1, \frac12)$. Vậy ta có thể thay một nhóm bằng đồ thị Cayley của nó.
:::

::: example ex:qiso-plane (Nhóm và mặt phẳng)
Cho $\mathbb{Z}^2$ có mêtric từ đối với $(1, 0)$ và $(0, 1)$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \frac{1}{\sqrt2} \big( |x| + |y| \big) \leq \sqrt{x^2 + y^2} \leq |x| + |y| . $$
Vậy phép nhúng chính tắc $\mathbb{Z}^2 \to \mathbb{R}^2$ thỏa mãn @eq:qiso-embedding với $L = \sqrt2$ và $C = 0$, và các điểm $(n, n)$ cho thấy $L$ không thể nhỏ hơn. Mỗi điểm của mặt phẳng cách $\mathbb{Z}^2$ không quá $\frac{\sqrt2}{2}$, nên phép nhúng chính tắc này là một tựa đẳng cự với các hằng số $(\sqrt2, \frac{\sqrt2}{2})$.
:::

## Đường quay lại

Nói chung một tựa đẳng cự không có ánh xạ ngược, nhưng nó có một ánh xạ quay lại, và ánh xạ này gần như là ánh xạ ngược.

::: proposition prop:qiso-inverse (Tựa nghịch đảo)
Cho $f \colon X \to Y$ là một tựa đẳng cự với các hằng số $(L, C)$. Khi đó có một ánh xạ $g \colon Y \to X$ sao cho $d(f(g(y)), y) \leq C$ với mọi $y \in Y$. Mỗi $g$ như vậy là một tựa đẳng cự với các hằng số $(L, 3LC)$, và $d(g(f(x)), x) \leq 2LC$ với mọi $x \in X$.
:::

::: proof
Với $y \in Y$, đặt $g(y)$ là một điểm $x$ với $d(f(x), y) \leq C$. Cho $y, y' \in Y$. Theo bất đẳng thức tam giác, $d(f(g(y)), f(g(y')))$ khác $d(y, y')$ không quá $2C$. Cận dưới trong @eq:qiso-embedding cho
$$ d(g(y), g(y')) \leq L \big( d(y, y') + 2C + C \big) = L \, d(y, y') + 3LC . $$
Cận trên cho $d(y, y') \leq L \, d(g(y), g(y')) + C + 2C$, nên $d(g(y), g(y')) \geq \frac1L d(y, y') - 3C$. Với $x \in X$, các điểm $f(g(f(x)))$ và $f(x)$ cách nhau không quá $C$, nên $d(g(f(x)), x) \leq L(C + C) = 2LC$. Vậy mỗi điểm của $X$ cách $g(Y)$ không quá $2LC$.
:::

Một ánh xạ $g \colon Y \to X$ là một **tựa nghịch đảo** của $f$ nếu có một hằng số $K$ sao cho $d(g(f(x)), x) \leq K$ và $d(f(g(y)), y) \leq K$ với mọi $x$ và $y$.

Nếu $f_1$ và $f_2$ là các phép nhúng tựa đẳng cự với các hằng số $(L_1, C_1)$ và $(L_2, C_2)$, thì $f_2 \circ f_1$ cũng là một phép nhúng tựa đẳng cự, với các hằng số
$$ (L_1 L_2, \; L_2 C_1 + C_2) . $$ {#eq:qiso-composite}
Nếu cả hai là tựa đẳng cự, thì $f_2 \circ f_1$ cũng vậy. Đây là @exr:qiso-composite. Cùng với @prop:qiso-inverse, ta suy ra rằng tính chất tựa đẳng cự với nhau là một quan hệ tương đương.

## Các nhóm

::: proposition prop:qiso-first (Phần tử sinh, chỉ số hữu hạn, hạt nhân hữu hạn)
Cho $G$ là một nhóm hữu hạn sinh.

1. Cho $S$ và $S'$ là các tập phần tử sinh hữu hạn của $G$. Khi đó ánh xạ đồng nhất từ $G$ với mêtric của $S$ đến $G$ với mêtric của $S'$ là một tựa đẳng cự.
2. Nếu $H$ là một nhóm con chỉ số hữu hạn, thì $H$ là hữu hạn sinh và phép nhúng chính tắc $H \to G$ là một tựa đẳng cự.
3. Nếu $N$ là một nhóm con chuẩn tắc hữu hạn, thì phép chiếu $p \colon G \to G/N$ là một tựa đẳng cự.
:::

::: proof
1. Đây là @prop:wmet-change-generators, với $C = 0$.

2. Chọn các đại diện $t_1, \dots, t_k$ của các lớp kề $Ht$, và gọi $D$ là số lớn nhất trong các $|t_i|$. Nếu $g = h t_i$, thì $d(g, h) = |t_i^{-1}| \leq D$, nên mỗi điểm của $G$ cách $H$ không quá $D$. Gọi $S_H$ là tập hữu hạn gồm mọi $h \neq 1$ trong $H$ với $|h| \leq 2D + 1$. Cho $h \in H$ với $n = |h|$, và gọi $1 = g_0, g_1, \dots, g_n = h$ là các đỉnh của một đường đi ngắn nhất. Chọn $h_i \in H$ với $d(g_i, h_i) \leq D$, trong đó $h_0 = 1$ và $h_n = h$. Khi đó $|h_{i-1}^{-1} h_i| = d(h_{i-1}, h_i) \leq 2D + 1$. Vậy $h$ là một tích của $n$ phần tử của $S_H \cup \{ 1 \}$. Do đó $S_H$ sinh ra $H$, và $|h|_{S_H} \leq |h| \leq (2D + 1) |h|_{S_H}$. Phép nhúng chính tắc có các hằng số $(2D + 1, D)$. Theo phần 1, cách chọn tập phần tử sinh của $H$ không quan trọng.

3. Cho $S$ sinh ra $G$, và trang bị cho $G/N$ tập phần tử sinh $p(S)$. Gọi $M$ là số lớn nhất trong các $|n|$ với $n \in N$. Khi đó $|p(g)| \leq |g|$. Một từ có độ dài $|p(g)|$ gọi tên $p(g)$ là ảnh của một từ trong $S$ gọi tên một $g' = gn$ nào đó với $n \in N$, nên $|g| \leq |g'| + |n^{-1}| \leq |p(g)| + M$. Vì $p$ là toàn ánh, nó là một tựa đẳng cự với các hằng số $(1, M)$.
:::

Theo phần 2, các nhóm thông ước với nhau thì tựa đẳng cự với nhau (@def:wmet-commensurable). Một nhóm hữu hạn tựa đẳng cự với một điểm.

## Các cây có bậc khác nhau

Một cặp ghép hoàn hảo của một đồ thị là một tập cạnh sao cho mỗi đỉnh là đầu của đúng một cạnh trong tập đó (@fig:qiso-trees).

::: figure fig:qiso-trees {fig=g17-qiso-trees width=1.0}
(a) Cây $T_3$ đến khoảng cách $5$ từ điểm giữa của cạnh ở trung tâm, với một cặp ghép hoàn hảo vẽ bằng nét đậm. (b) Mỗi cạnh đậm đã trở thành một điểm. Kết quả là một phần của $T_4$. Hai đỉnh lớn của (a) được đưa đến đỉnh lớn của (b).
:::

::: proposition prop:qiso-trees (Các cây có bậc 3 và bậc 4)
Cây $T_3$ có một cặp ghép hoàn hảo. Nếu mỗi cạnh của cặp ghép co lại thành một điểm, thì $T_3$ trở thành $T_4$. Trên các đỉnh, ánh xạ này là một tựa đẳng cự với các hằng số $L = 2$ và $C = 1$.
:::

::: proof
Cố định một đỉnh $o$. Ta chọn các cạnh theo các bước $n = 0, 1, 2, \dots$ sao cho các cạnh được chọn không có đầu chung. Sau bước $n$, mỗi đỉnh có khoảng cách không quá $n$ từ $o$ là đầu của một cạnh được chọn, và mỗi cạnh được chọn có một đỉnh như vậy. Ở bước $0$ chọn một cạnh tại $o$. Ở bước $n \geq 1$ lấy mỗi đỉnh $v$ ở khoảng cách $n$ mà chưa có cạnh được chọn, và chọn một cạnh từ $v$ đến một trong hai đỉnh kề của nó ở khoảng cách $n + 1$. Các $v$ khác nhau có các đỉnh kề khác nhau ở đó. Tất cả các cạnh được chọn cùng nhau là một cặp ghép hoàn hảo.

Gọi $Q$ là đồ thị còn lại khi các cạnh của cặp ghép co lại. Các đỉnh của nó là các cạnh của cặp ghép, và các cạnh của nó là các cạnh khác của $T_3$. Mỗi đầu của một cạnh của cặp ghép có hai cạnh khác, nên bậc trong $Q$ là $3 + 3 - 2 = 4$. Vì $T_3$ liên thông, $Q$ liên thông.

Một đường đi trong $Q$ không quay lui đến từ một đường đi như vậy trong $T_3$. Cụ thể, ta chèn một cạnh của cặp ghép vào giữa hai bước nếu hai bước đó gặp hai đầu khác nhau của nó. Giả sử có một đường đi khép kín trong $Q$ có độ dài ít nhất $1$ và không quay lui. Đường đi của nó trong $T_3$ sẽ bắt đầu và kết thúc trong cùng một cạnh của cặp ghép. Trong một cây, một đường đi không quay lui là đường đi duy nhất như vậy giữa hai đầu của nó. Vậy đường đi này sẽ là một điểm hoặc là cạnh này của cặp ghép. Nhưng nó chứa các cạnh khác. Vậy $Q$ là một cây, và $Q = T_4$.

Cho đường đi giữa hai đỉnh $u, v$ của $T_3$ có độ dài $n$ và chứa $m$ cạnh của cặp ghép. Không có hai cạnh nào trong số đó đứng cạnh nhau trên đường đi, nên $m \leq \frac{n+1}{2}$. Ảnh của nó không quay lui và có độ dài $n - m$. Vậy các ảnh $\bar{u}, \bar{v}$ thỏa mãn $\frac{n}{2} - \frac12 \leq d(\bar{u}, \bar{v}) \leq n$, và mỗi đỉnh của $T_4$ là một ảnh.
:::

::: example ex:qiso-free-product (Một chứng minh thứ hai bằng nhóm)
Cho $G = \langle a, b, c \mid a^2, b^2, c^2 \rangle$, tích tự do của ba nhóm cấp $2$. Mỗi phần tử ứng với đúng một từ trong đó không có chữ cái nào đứng cạnh chính nó. Với một cạnh cho phần tử sinh $s = s^{-1}$ giữa $g$ và $gs$, đồ thị Cayley là $T_3$. Các từ có độ dài chẵn tạo thành một nhóm con $K$ chỉ số $2$. Nó được sinh bởi $x = ab$ và $y = ac$, vì $bc = x^{-1}y$.

Nhóm $K$ là nhóm tự do trên $x$ và $y$. Trong một từ rút gọn theo $x = ab$, $y = ac$, $x^{-1} = ba$ và $y^{-1} = ca$, chỉ các cặp $aa$ có thể triệt tiêu, và các chữ cái bên cạnh một cặp như vậy là $b$ và $c$. Vậy mọi chữ cái $b$ và $c$ đều còn lại, và từ đó không phải là $1$. Đồ thị Cayley của $K$ đối với $x, y$ là $T_4$. Theo phần 2 của @prop:qiso-first, $T_3$ và $T_4$ tựa đẳng cự với nhau. Các cạnh có chữ cái $a$ là một cặp ghép hoàn hảo.
:::

Một nhóm con chỉ số $k$ trong $F_2$ là nhóm tự do hạng $k + 1$ (@prop:pres-schreier-index). Vậy mọi nhóm tự do có hạng hữu hạn ít nhất là $2$ đều tựa đẳng cự với nhau.

::: pitfall
Các hằng số $L$ và $C$ phải dùng được cho mọi cặp điểm cùng một lúc. Ánh xạ $f(x) = x^2$ trên $\mathbb{R}$ có một cận $L$ trên mỗi khoảng bị chặn, nhưng không có cận nào cho cả $\mathbb{R}$ (@exr:qiso-square).
:::

::: check chk:qiso-definition
1. Hãy cho một tựa nghịch đảo của phép nhúng chính tắc $\mathbb{Z}^2 \to \mathbb{R}^2$. Nó di chuyển một điểm của $\mathbb{R}^2$ xa nhất là bao nhiêu?
2. Chứng minh của @prop:qiso-first cho $L$ và $C$ nào với $H = 2\mathbb{Z}$ trong $G = \mathbb{Z}$ có phần tử sinh $1$? Hằng số $L$ nào là tốt nhất với $C = 0$, nếu $H$ có phần tử sinh $2$?
3. Trong @prop:qiso-trees, với những đường đi nào có độ dài $5$ thì ảnh ngắn nhất?
:::
