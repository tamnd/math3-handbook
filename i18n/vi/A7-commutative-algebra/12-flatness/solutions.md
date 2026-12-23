---
title: "Lời giải"
source: content/A7-commutative-algebra/12-flatness/solutions.md
source_hash: "e8510730"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flt-opening
1. Không, khi $n \ge 2$: phép nhân với $n$ là đơn ánh trên $\mathbb{Z}$, và sau khi lấy tích tensor nó bằng $0$ trên $\mathbb{Z}/n \neq 0$. Khi $n = 1$, đích là vành không, tức là môđun không, và nó phẳng.
2. Ta có $x^2y^5 = (xy)^2y^3 = t^2y^3$ và $3x^4y = 3t\,x^3$, nên phần tử này là $t^2 \cdot y^3 + 3t \cdot x^3$.
3. Đó là $k[x, u]/(x, xu - 1) = 0$, vì $1 = xu - (xu - 1)$ nằm trong iđêan. Thớ là rỗng.
:::

::: answer chk:flt-ideal-criterion
1. Ta có $I \cong A/(x) = k$, nên $I \otimes_A M \cong k \otimes_A k \cong k$ khác $0$. Nhưng $\mu_I(x \otimes m) = xm = 0$. Vậy $\mu_I$ là ánh xạ không trên một môđun khác không, và $M$ không phẳng.
2. Với $I = 0$, môđun $I \otimes_A M$ là $0$. Với $I = A$, ánh xạ $\mu_I$ là đẳng cấu $A \otimes_A M \cong M$.
3. Không. Cho $\mathfrak{m} = (2, x)$. Không gian $\mathfrak{m}/\mathfrak{m}^2$ trên $\mathbb{F}_2$ có cơ sở $2, x$. Cho $f_2$ và $f_x$ là hai tọa độ của lớp của $f \in \mathfrak{m}$. Ánh xạ song tuyến tính $(f, g) \mapsto f_2 g_x$ vào $\mathbb{F}_2$ cho một ánh xạ trên $\mathfrak{m} \otimes \mathfrak{m}$ gửi $2 \otimes x - x \otimes 2$ thành $1$. Vậy phần tử này khác $0$, và $\mu_{\mathfrak{m}}$ gửi nó thành $2x - x \cdot 2 = 0$.
:::

::: answer chk:flt-equational
1. Ở đây $a = (4, -6)$ và cột $x$ có các phần tử $3, 2$. Lấy $q = 1$, cột $B$ có các phần tử $3, 2$, và $y = 1$. Khi đó $x = By$ và $aB = 12 - 12 = 0$.
2. Một dạng tầm thường sẽ là $\bar 1 = \sum_j b_j y_j$ với $x b_j = 0$ trong $k[x]$. Khi đó mọi $b_j = 0$, nên $\bar 1 = 0$, điều này sai.
3. Không. Giả sử $x = \sum_j b_{1j}y_j$ và $y = \sum_j b_{2j}y_j$ với $y_j \in (x, y)$ và $y b_{1j} - x b_{2j} = 0$. Khi đó $b_{1j} = x c_j$ và $b_{2j} = y c_j$ với $c_j \in k[x, y]$, vì $x$ chia hết $yb_{1j}$. Vậy $x = x\sum_j c_jy_j$, và $1 = \sum_j c_j y_j$ nằm trong $(x, y)$. Điều này sai.
:::

::: answer chk:flt-local
1. Ta có $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$, nên $\mathbb{Z}/2$ là một hạng tử trực tiếp của môđun tự do có hạng $1$. Nó xạ ảnh và phẳng. Nó không tự do, vì một môđun tự do hữu hạn khác không có ít nhất $6$ phần tử.
2. Ma trận trình bày có một cột với các phần tử $1, 2$. Vậy $\operatorname{Fitt}_0 = 0$, vì không có định thức con cỡ $2 \times 2$ nào, và $\operatorname{Fitt}_1 = (1, 2) = \mathbb{Z}$. Theo @prop:flt-projective, môđun này tự do địa phương có hạng $1$, nên nó phẳng. Nó thậm chí còn tự do, với lớp của $(0, 1)$ là một cơ sở.
3. Không. Giả sử $\mathfrak{m}_{\mathfrak{m}}$ tự do trên $A_{\mathfrak{m}}$, với $A = k[x, y]$. Nó cần hai phần tử sinh, vì $\mathfrak{m}/\mathfrak{m}^2$ có số chiều $2$, nên hạng của nó là $2$. Địa phương hóa tiếp tại $(0)$ cho trường $k(x, y)$, có số chiều $1$ trên chính nó, một mâu thuẫn.
:::

::: answer chk:flt-faithful
1. Không. Các iđêan nguyên tố của $\mathbb{Z}_{(2)}$ là $(0)$ và $(2)$. Đồng cấu này bỏ sót $(p)$ với mọi số nguyên tố lẻ $p$, và $p\mathbb{Z}_{(2)} = \mathbb{Z}_{(2)}$.
2. Ảnh của $\operatorname{Spec} A_f$ là $D(f)$. Nó là toàn bộ $\operatorname{Spec} A$ đúng khi $f$ không nằm trong iđêan nguyên tố nào, tức là khi $f$ khả nghịch.
3. Với $I = (2)$ ta có $I\mathbb{Q} = \mathbb{Q}$, và co của nó là $\mathbb{Z} \ne (2)$.
:::

::: answer chk:flt-going-down
1. Đáy có chiều $1$, và $\mathbb{Z}_{(p)}[x]_{(p, x)}$ có chiều $2$. Vành thớ là $\mathbb{F}_p[x]_{(x)}$, có chiều $1$, và $2 = 1 + 1$.
2. Vành $B/\mathfrak{m}B$ là trường $B/\mathfrak{n}$, có chiều $0$. Vậy $\dim B = \dim A$.
3. Không. Iđêan nguyên tố $(0)$ của $\mathbb{Z}/2$ nằm trên $(2)$, và $(0) \subset (2)$, nhưng không có iđêan nguyên tố nào của $\mathbb{Z}/2$ nằm trên $(0)$.
:::

::: answer chk:flt-completion
1. Ta có $(2)^n = (2)$ với $n \ge 1$, nên $\hat{A} = A/(2) = \mathbb{F}_2$. Nó là một hạng tử trực tiếp của $\mathbb{Z}/6$, nên nó phẳng. Iđêan tối đại $(3)$ không chứa $I$, và $3\mathbb{F}_2 = \mathbb{F}_2$. Vậy $\hat{A}$ không phẳng trung thành, đúng như phần 2 nói.
2. Không. Phần tử $x - 1$ khả nghịch trong $k[[x, y]]$, nên iđêan tối đại $(x - 1, y)$ sinh ra iđêan đơn vị. Trong phần 2 của @prop:flt-completion, $(x, y)$ không nằm trong mọi iđêan tối đại.
3. Tính phẳng nói về $\mathbb{Z}_p \otimes -$. Phép nhúng $\mathbb{Z} \to \mathbb{Q}$ cho đồng cấu đơn ánh $\mathbb{Z}_p \to \mathbb{Z}_p \otimes \mathbb{Q}$. Phép đầy đủ hóa cho $\mathbb{Z}_p \to \hat{\mathbb{Q}} = 0$, không phải là đơn ánh. Hai hàm tử khác nhau trên $\mathbb{Q}$, vì $\mathbb{Q}$ không hữu hạn sinh.
:::

::: answer chk:flt-families
1. Có. Đa thức $x^2 - ty$ có bậc $1$ theo $t$, với các hệ số $x^2$ và $-y$ không có nhân tử chung. Vậy nó bất khả quy, và vành là một miền nguyên. Một phần tử khác không của $k[t]$ không phải là bội của $x^2 - ty$, nên $k[t]$ nhúng vào vành. Do đó vành không xoắn, và nó phẳng theo @prop:flt-pid. Thớ trên $t = 0$ là $k[x, y]/(x^2)$, không rút gọn. Với $t = c \neq 0$ thớ là $k[x, y]/(x^2 - cy) \cong k[x]$.
2. Vành này là $\mathbb{Z}[\frac1n]$ khi $n \neq 0$ và là vành không khi $n = 0$. Cả hai đều phẳng, nên câu trả lời là mọi $n$. Nó chỉ phẳng trung thành khi $n = \pm 1$. Mọi ước nguyên tố của $n$ trở thành khả nghịch, và vành không thì không phẳng trung thành trên $\mathbb{Z}$.
3. Môđun này là $\mathbb{Z}^{3 - 2} = \mathbb{Z}$. Nó tự do có hạng $1$, nên nó phẳng.
:::

## Bài tập

::: solution exr:flt-rationals
Cho $I = (n)$. Với $n = 0$ không có gì phải chứng minh. Với $n \neq 0$, mọi phần tử của $I \otimes \mathbb{Q}$ là $n \otimes q$, vì $na \otimes q' = n \otimes aq'$. Nếu $\mu_I(n \otimes q) = nq = 0$, thì $q = 0$. Vậy $\mu_I$ là đơn ánh với mọi iđêan, và $\mathbb{Q}$ phẳng.

Với $\mathbb{Z}/2$, lấy $I = (2) \cong \mathbb{Z}$. Khi đó $I \otimes \mathbb{Z}/2 \cong \mathbb{Z}/2$ có phần tử khác không $2 \otimes \bar 1$, và $\mu_I(2 \otimes \bar 1) = \bar 2 = 0$. Đồng cấu đơn ánh $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$, trở thành ánh xạ không $\mathbb{Z}/2 \to \mathbb{Z}/2$.
:::

::: solution exr:flt-summand
Cho $M = M_1 \oplus M_2$ phẳng và $N' \to N$ đơn ánh. Tích tensor tương thích với tổng trực tiếp, nên $N' \otimes_A M \to N \otimes_A M$ là tổng trực tiếp của hai ánh xạ $N' \otimes_A M_i \to N \otimes_A M_i$. Một tổng trực tiếp của các ánh xạ chỉ là đơn ánh nếu cả hai ánh xạ đều là đơn ánh. Vậy $M_1$ phẳng.

Một môđun con của một môđun phẳng không nhất thiết phẳng. Trong @ex:flt-maximal-ideal, iđêan $(x, y)$ của $k[x, y]$ là một môđun con của môđun tự do $k[x, y]$, và nó không phẳng.
:::

::: solution exr:flt-not-faithful
Môđun $\mathbb{Q}$ là một địa phương hóa của $\mathbb{Z}$, nên nó phẳng. Nó không phẳng trung thành, vì $\mathbb{Z}/2 \neq 0$ và $\mathbb{Z}/2 \otimes \mathbb{Q} = 0$. Dãy $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to 0$ không khớp tại $\mathbb{Z}$ thứ hai. Sau khi lấy tích tensor, nó là $\mathbb{Q} \xrightarrow{2} \mathbb{Q} \to 0$, là dãy khớp.

Đồng cấu $\mathbb{Z} \to S^{-1}\mathbb{Z}$ là phẳng, nên theo @thm:flt-faithful nó là phẳng trung thành đúng khi không có số nguyên tố $p$ nào với $pS^{-1}\mathbb{Z} = S^{-1}\mathbb{Z}$. Đẳng thức này đúng khi và chỉ khi $p$ là ước của một phần tử của $S$. Vậy điều kiện là $S \subseteq \{1, -1\}$, và khi đó $S^{-1}\mathbb{Z} = \mathbb{Z}$.
:::

::: solution exr:flt-dedekind
1. Cho $A$ là một miền nguyên, $M$ phẳng và $a \ne 0$ trong $A$. Phép nhân $a : A \to A$ là đơn ánh, nên $a : M \to M$ là đơn ánh sau khi lấy tích tensor. Do đó $am = 0$ kéo theo $m = 0$.
2. Cho $(a/s)(x/u) = 0$ trong $M_{\mathfrak{m}}$ với $a/s \neq 0$. Có một $v \notin \mathfrak{m}$ với $vax = 0$ trong $M$. Vì $va \neq 0$ và $M$ không xoắn nên $x = 0$. Vậy $M_{\mathfrak{m}}$ không xoắn. Vành $A_{\mathfrak{m}}$ là một trường hoặc một vành định giá rời rạc (@prop:dede-local), trong cả hai trường hợp đều là một miền iđêan chính. Theo A6, @thm:injf-flat-torsion-free, $M_{\mathfrak{m}}$ phẳng trên $A_{\mathfrak{m}}$.
3. Theo @prop:flt-local, một môđun phẳng tại mọi iđêan tối đại là phẳng. Điều này và phần 1 chứng minh mệnh đề. Môđun $\mathbb{Z}[\sqrt{-5}]/(3)$ khác $0$, và $3$ linh hóa nó. Nó có xoắn, nên nó không phẳng.
:::

::: solution exr:flt-xy-family
1. Ta có $B \cong k[x, y]$ với $t = xy$. Đây là một miền nguyên, và $k[t] \to k[x, y]$ là đơn ánh, vì các lũy thừa $(xy)^n$ là các đơn thức khác nhau. Vậy $B$ không có xoắn trên miền iđêan chính $k[t]$, và nó phẳng.

   Về cơ sở, hãy xét $t^a x^i = x^{a + i}y^a$ với $i \geq 0$ và $t^a y^j = x^a y^{a + j}$ với $j \ge 1$. Loại thứ nhất là các đơn thức có số mũ của $x$ không nhỏ hơn số mũ của $y$, loại thứ hai là các đơn thức còn lại, và mỗi đơn thức xuất hiện đúng một lần. Vậy một hệ thức tuyến tính $\sum_i f_i(t)x^i + \sum_j g_j(t)y^j = 0$ là một hệ thức giữa các đơn thức khác nhau. Do đó mọi hệ số của mọi $f_i$ và $g_j$ đều là $0$.
2. Có, vì $B$ là một môđun tự do và khác $0$. Về mặt hình học, mọi đường cong $xy = c$ đều khác rỗng.
3. Ta có $x^i \cdot y^j = t^j x^{i - j}$ nếu $i \geq j$, và $t^i y^{j - i}$ nếu $i < j$. Trong thớ trên $t = 0$, tích này là $0$ khi $i, j \ge 1$, đúng như phải có trong $k[x, y]/(xy)$.
:::

::: solution exr:flt-axes
1. Trong $B$ có hệ thức $x \cdot y = 0$, với hệ số $x \in A$ và phần tử $y \in B$. Nếu nó tầm thường, thì $y = \sum_j b_j y_j$ với $b_j \in A$ và $x b_j = 0$. Vì $A$ là một miền nguyên nên $b_j = 0$, do đó $y = 0$. Nhưng $y \neq 0$ trong $B$. Theo @thm:flt-equational, $B$ không phẳng.
2. Mọi phần tử của $I \otimes_A B$ là $x \otimes b$ với một $b$ duy nhất, vì $I \cong A$. Nó đi đến $xb$. Viết $b = c + xf(x) + yg(y)$ với $c \in k$. Khi đó $xb = cx + x^2f(x)$, và nó chỉ bằng $0$ khi $c = 0$ và $f = 0$. Vậy hạt nhân gồm các $x \otimes yg(y)$, và nó đẳng cấu với $yB$.
3. Với $\mathfrak{p} \neq (x)$, phần tử $x$ khả nghịch trong $A_{\mathfrak{p}}$. Khi đó $xy = 0$ cho $y = 0$ trong $B_{\mathfrak{p}}$, nên $B_{\mathfrak{p}} = A_{\mathfrak{p}}$ phẳng. Với $\mathfrak{p} = (x)$, cho $s \in k[x]$ với $s(0) \neq 0$. Khi đó $sy = s(0)y \neq 0$, nên $y \ne 0$ trong $B_{\mathfrak{p}}$, trong khi $xy = 0$. Vậy $B_{\mathfrak{p}}$ có xoắn trên miền nguyên $A_{\mathfrak{p}}$, và nó không phẳng. Câu trả lời là mọi iđêan nguyên tố trừ $(x)$.
:::

::: solution exr:flt-local
1. Ánh xạ $n \otimes m \mapsto n \otimes m/1$ có ánh xạ ngược $n \otimes (m/s) \mapsto \frac1s n \otimes m$. Ánh xạ ngược này xác định tốt. Nếu $m/s = m'/s'$, thì có một $u \notin \mathfrak{p}$ với $us'm = usm'$, và
$$ \tfrac{1}{s}n \otimes m = \tfrac{1}{uss'}n \otimes us'm = \tfrac{1}{uss'}n \otimes usm' = \tfrac{1}{s'}n \otimes m' . $$
   Cả hai ánh xạ đều tương thích với các đồng cấu của $N$. Cho $M$ phẳng trên $A$ và $N' \to N$ là một đồng cấu đơn ánh giữa các $A_{\mathfrak{p}}$-môđun. Khi đó $N' \otimes_A M \to N \otimes_A M$ là đơn ánh, và đó chính là $N' \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}} \to N \otimes_{A_{\mathfrak{p}}} M_{\mathfrak{p}}$. Vậy $M_{\mathfrak{p}}$ phẳng trên $A_{\mathfrak{p}}$.
2. Địa phương hóa của $N \otimes_A M$ tại $\mathfrak{m}$ là $A_{\mathfrak{m}} \otimes_A N \otimes_A M \cong N_{\mathfrak{m}} \otimes_A M$. Theo phần 1, đó là $N_{\mathfrak{m}} \otimes_{A_{\mathfrak{m}}} M_{\mathfrak{m}}$. Bây giờ cho mọi $M_{\mathfrak{m}}$ phẳng, và cho $N' \to N$ là một đồng cấu đơn ánh giữa các $A$-môđun. Khi đó $N'_{\mathfrak{m}} \to N_{\mathfrak{m}}$ là đơn ánh, và ánh xạ sau khi lấy tích tensor với $M_{\mathfrak{m}}$ cũng vậy. Đó là địa phương hóa của $N' \otimes_A M \to N \otimes_A M$ tại $\mathfrak{m}$. Theo @prop:lclz-exact-local, ánh xạ $N' \otimes_A M \to N \otimes_A M$ là đơn ánh. Vậy $M$ phẳng.

Phần 3 là một trường hợp riêng của phần 2 của mệnh đề, nên cả ba phần tương đương.
:::

::: solution exr:flt-local-faithful
Cho $\mathfrak{m}$ và $\mathfrak{n}$ là các iđêan tối đại của $A$ và $B$.

1. Nếu $\varphi$ là phẳng trung thành, thì $\mathfrak{m}B \neq B$ theo @thm:flt-faithful. Một iđêan thực sự của vành địa phương $B$ nằm trong $\mathfrak{n}$. Vậy $\varphi(\mathfrak{m}) \subseteq \mathfrak{m}B \subseteq \mathfrak{n}$, và $\varphi$ là địa phương. Đồng cấu $\mathbb{Z}_{(p)} \to \mathbb{Q}$ là một đồng cấu phẳng giữa các vành địa phương. Nó không phải là địa phương, vì $p$ nằm trong iđêan tối đại của $\mathbb{Z}_{(p)}$ và ảnh của nó khả nghịch. Vậy nó không phẳng trung thành.
2. Theo @cor:flt-local-faithful, $\varphi$ là phẳng trung thành, nên @eq:flt-contract đúng. Với $I = 0$, nó nói rằng $\varphi$ là đơn ánh. Vậy $A$ đẳng cấu với một vành con của $B$, và nó là miền nguyên nếu $B$ là miền nguyên. Cho $B$ là Noether và $I_1 \subseteq I_2 \subseteq \cdots$ là một xích các iđêan của $A$. Xích $I_1B \subseteq I_2B \subseteq \cdots$ dừng. Vì $I_n = \varphi^{-1}(I_nB)$ nên xích thứ nhất cũng dừng.
:::

::: solution exr:flt-not-projective
1. Mọi $a \in A$ có $a^2 = a$, vì điều này đúng trong $\mathbb{F}_2$. Với $a, b \in A$, đặt $e = a + b + ab$. Khi đó $ae = a + ab + ab = a$ và $be = b$, nên $(a, b) = (e)$. Theo quy nạp, mọi iđêan hữu hạn sinh là $J = (e)$ với $e^2 = e$. Khi đó $A = eA \oplus (1 - e)A$, nên $J$ là một hạng tử trực tiếp của $A$. Do đó $J \otimes_A M \to A \otimes_A M$ là đơn ánh với mọi môđun $M$. Theo @thm:flt-ideal-criterion, mọi $A$-môđun đều phẳng.
2. Giả sử $A/I$ là xạ ảnh. Khi đó $A \to A/I$ chẻ ra, và $I$ là một hạng tử trực tiếp của $A$. Phép chiếu $A \to I$ là toàn ánh, nên $I$ được sinh bởi ảnh $e$ của $1$. Dãy $e$ chỉ có hữu hạn số hạng bằng một. Mọi bội của $e$ đều bằng $0$ ở những chỗ mà $e$ bằng $0$. Vậy dãy có đúng một số hạng bằng một, tại một chỗ mà $e$ bằng $0$, nằm trong $I$ và không nằm trong $(e)$. Đây là một mâu thuẫn.
:::

::: solution exr:flt-cusp
1. Mở rộng này là nguyên, vì $x$ là một nghiệm của $T^2 - x^2$, và cả hai vành đều là miền nguyên. Theo @cor:intx-dimension, $\dim A = \dim k[x] = 1$. Cho $\mathfrak{p}_0 \subseteq \mathfrak{p}_1$ là các iđêan nguyên tố của $A$ và $\mathfrak{q}_1$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}_1$. Nếu $\mathfrak{p}_0 = \mathfrak{p}_1$, lấy $\mathfrak{q}_0 = \mathfrak{q}_1$. Nếu không, thì $\mathfrak{p}_0 = (0)$, và $\mathfrak{q}_0 = (0)$ nằm trên nó.
2. Iđêan $\mathfrak{p}$ gồm các phần tử của $A$ có hạng tử tự do $0$, nên $\mathfrak{p} = (x^2, x^3)A$ và $\mathfrak{p}B = x^2B$. Vành thớ $k[x]/(x^2)$ có cơ sở $1, x$. Giả sử $B$ phẳng trên $A$. Khi đó $B_{\mathfrak{p}}$ phẳng trên $A_{\mathfrak{p}}$ theo @prop:flt-local. Nó hữu hạn sinh, vì $B = A + Ax$. Vậy nó tự do theo @thm:flt-local-free. Hạng của nó là số chiều của $B_{\mathfrak{p}}/\mathfrak{p}B_{\mathfrak{p}} = B/\mathfrak{p}B$, tức là $2$. Địa phương hóa tiếp tại $(0)$. Trường các thương của $A$ chứa $x = x^3/x^2$, nên nó là $k(x)$. Khi đó $B$ trở thành $k(x)$, có hạng $1$. Đây là một mâu thuẫn.
:::

::: solution exr:flt-ideal-criterion
1. Với $n = 0$ không có gì phải chứng minh. Với $n \ge 1$, cho $K_1 = K \cap A^{n - 1}$, gồm các phần tử của $K$ có tọa độ cuối bằng $0$, và cho $I$ là iđêan gồm các tọa độ cuối của $K$. Dãy $0 \to K_1 \to K \to I \to 0$ là khớp, nên $K_1 \otimes_A M \to K \otimes_A M \to I \otimes_A M \to 0$ là khớp. Cho $z \in K \otimes_A M$ đi đến $0$ trong $M^n$. Ảnh của nó trong $I \otimes_A M$ đi đến $0$ trong $M$, là tọa độ cuối. Vì $\mu_I$ là đơn ánh nên ảnh này là $0$. Vậy $z$ đến từ một $z_1 \in K_1 \otimes_A M$ nào đó. Ảnh của $z_1$ trong $M^{n - 1} \subseteq M^n$ là ảnh của $z$, tức là $0$. Theo quy nạp $z_1 = 0$, nên $z = 0$.
2. Cho $K \subseteq L \subseteq A^n$. Khi đó $N' \otimes_A M$ là $L \otimes_A M$ chia cho ảnh của $K \otimes_A M$, và $N \otimes_A M$ là $M^n$ chia cho ảnh của $K \otimes_A M$. Cho $z \in N' \otimes_A M$ đi đến $0$ trong $N \otimes_A M$, và nâng nó lên thành $w \in L \otimes_A M$. Ảnh của $w$ trong $M^n$ là ảnh của một $v \in K \otimes_A M$ nào đó. Cho $v'$ là ảnh của $v$ trong $L \otimes_A M$. Khi đó $w - v'$ đi đến $0$ trong $M^n$. Theo phần 1 cho $L$, $w = v'$. Vậy $z = 0$.
3. Cho $N' \subseteq N$ là các môđun bất kỳ, và cho $z = \sum_i n_i \otimes m_i \in N' \otimes_A M$ đi đến $0$ trong $N \otimes_A M$. Tích tensor là một nhóm abel tự do trên các cặp chia cho các hệ thức song tuyến tính. Vậy việc $\sum_i n_i \otimes m_i = 0$ trong $N \otimes_A M$ chỉ dùng hữu hạn hệ thức, và các hệ thức này chứa hữu hạn phần tử của $N$. Cho $N_0$ là môđun con của $N$ sinh bởi chúng và các $n_i$, và $N_0' \subseteq N_0$ là môđun con sinh bởi các $n_i$. Phần tử $z_0 = \sum_i n_i \otimes m_i$ của $N_0' \otimes_A M$ đi đến $0$ trong $N_0 \otimes_A M$. Theo phần 2, $z_0 = 0$. Ánh xạ $N_0' \otimes_A M \to N' \otimes_A M$ gửi $z_0$ thành $z$, nên $z = 0$.
:::

::: solution exr:flt-equational
1. Với $m = 1$, phần 3 là phần 2. Cho $m \geq 2$ và $Px = 0$. Cho $p$ là hàng đầu của $P$ và $P'$ là ma trận gồm các hàng khác. Hệ thức $px = 0$ là tầm thường, nên $x = B_1 y_1$ với $pB_1 = 0$. Khi đó $(P'B_1)y_1 = P'x = 0$, và $P'B_1$ có $m - 1$ hàng. Theo quy nạp $y_1 = B_2 y$ với $P'B_1B_2 = 0$. Đặt $B = B_1B_2$. Khi đó $x = By$, $pB = (pB_1)B_2 = 0$ và $P'B = 0$, nên $PB = 0$.
2. Cho $N$ có các phần tử sinh $e_1, \dots, e_n$, và cho các hàng của ma trận $P$ sinh ra các hệ thức giữa chúng. Cho $f : N \to M$ là tuyến tính và $x$ là cột gồm các $f(e_i)$. Khi đó $Px = 0$, nên $x = By$ với $PB = 0$ và $y \in M^q$. Các hàng của $B$ thỏa mãn các hệ thức của $N$, nên $e_i \mapsto (b_{i1}, \dots, b_{iq})$ xác định một ánh xạ tuyến tính $g : N \to A^q$. Cho $h : A^q \to M$ gửi vectơ cơ sở thứ $j$ thành $y_j$. Khi đó $hg(e_i) = \sum_j b_{ij}y_j = x_i = f(e_i)$, nên $f = hg$.
3. Cho $\sum_i a_i x_i = 0$ trong $M$, và cho $N$ là $A^n$ chia cho môđun con sinh bởi $(a_1, \dots, a_n)$. Nó có trình bày hữu hạn, và $e_i \mapsto x_i$ xác định một ánh xạ tuyến tính $N \to M$. Viết ánh xạ này thành $N \xrightarrow{g} A^q \xrightarrow{h} M$. Cho $g(e_i) = (b_{i1}, \dots, b_{iq})$, và cho $y_j$ là ảnh của vectơ cơ sở thứ $j$ qua $h$. Khi đó $x_i = \sum_j b_{ij}y_j$. Áp dụng $g$ cho $\sum_i a_i e_i = 0$ cho $\sum_i a_ib_{ij} = 0$ với mọi $j$. Vậy hệ thức là tầm thường, và $M$ phẳng theo @thm:flt-equational.
:::

::: solution exr:flt-going-down
1. Vành $D = A_{\mathfrak{p}}/\mathfrak{p}'A_{\mathfrak{p}}$ là một địa phương hóa của miền nguyên $A/\mathfrak{p}'$. Vậy nó là một miền nguyên với trường các thương $k(\mathfrak{p}')$, và $D \to k(\mathfrak{p}')$ là đơn ánh. Theo phần 3 của @prop:flt-base-change, $B_{\mathfrak{q}}$ phẳng trên $A_{\mathfrak{p}}$. Vậy $B_{\mathfrak{q}}/\mathfrak{p}'B_{\mathfrak{q}} \to B_{\mathfrak{q}} \otimes_A k(\mathfrak{p}')$ là đơn ánh. Vế trái khác $0$, vì $\mathfrak{p}'B_{\mathfrak{q}} \subseteq \mathfrak{q}B_{\mathfrak{q}} \neq B_{\mathfrak{q}}$. Vậy vế phải, tức là vành thớ của $A \to B_{\mathfrak{q}}$ trên $\mathfrak{p}'$, khác $0$. Nó có một iđêan nguyên tố, và iđêan này cho một iđêan nguyên tố của $B_{\mathfrak{q}}$ nằm trên $\mathfrak{p}'$ theo @thm:lclz-fibre. Theo @thm:lclz-prime-correspondence, iđêan nguyên tố ấy là $\mathfrak{q}'B_{\mathfrak{q}}$ với một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ của $B$, và $\mathfrak{q}'$ nằm trên $\mathfrak{p}'$.
2. Cho $\mathfrak{p}_1$ là iđêan nguyên tố của $A$ nằm dưới $\mathfrak{q}$. Khi đó $\mathfrak{p} \subseteq \mathfrak{p}_1$, vì $\mathfrak{p}B \subseteq \mathfrak{q}$. Theo tính đi xuống, có một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ nằm trên $\mathfrak{p}$. Nó chứa $\mathfrak{p}B$, và $\mathfrak{q}$ là tối tiểu với tính chất này, nên $\mathfrak{q}' = \mathfrak{q}$. Do đó $\mathfrak{q}$ nằm trên $\mathfrak{p}$.

   Với $k[x, y] \to k[x, u]$ có $y \mapsto xu$ và $\mathfrak{p} = (y)$, iđêan mở rộng là $(xu)$. Các iđêan nguyên tố tối tiểu của nó là $(x)$ và $(u)$. Iđêan nguyên tố $(x)$ chứa $x$ và $xu$, nên nó nằm trên $(x, y)$ và không nằm trên $(y)$.
:::

::: solution exr:flt-blow-up
1. Cho $\mathfrak{q} = (x, u)$, nằm trên $\mathfrak{p} = (x, y)$. Nếu $\varphi$ phẳng, thì $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ sẽ là một đồng cấu địa phương phẳng giữa các vành địa phương Noether. Cả hai vành đều có chiều $2$. Vành thớ $B_{\mathfrak{q}}/\mathfrak{p}B_{\mathfrak{q}} = B_{\mathfrak{q}}/xB_{\mathfrak{q}} \cong k[u]_{(u)}$ có chiều $1$. Nhưng $2 \ne 2 + 1$, trái với @prop:flt-dimension-formula.
2. Cho $x \notin \mathfrak{q}$. Khi đó $x \notin \mathfrak{p}$. Sau khi nghịch đảo $x$, đồng cấu $k[x, y]_x \to k[x, u]_x$ là một đẳng cấu, với ánh xạ ngược $u \mapsto y/x$. Vậy $A_{\mathfrak{p}} \to B_{\mathfrak{q}}$ là một đẳng cấu, và nó phẳng.

   Cho $x \in \mathfrak{q}$. Khi đó $\mathfrak{q}$ cũng chứa $xu$, nên $\mathfrak{p} \supseteq (x, y)$. Iđêan này là tối đại, nên $\mathfrak{p} = (x, y)$ và $\dim A_{\mathfrak{p}} = 2$. Vành thớ là $B_{\mathfrak{q}}/xB_{\mathfrak{q}}$, và $x$ không là ước của không trong miền nguyên $B_{\mathfrak{q}}$. Theo @prop:hsam-hypersurface, chiều của nó là $\dim B_{\mathfrak{q}} - 1$. Nếu đồng cấu phẳng, thì @eq:flt-dimension sẽ cho $\dim B_{\mathfrak{q}} = 2 + \dim B_{\mathfrak{q}} - 1$, điều này sai.
:::

::: solution exr:flt-serre
1. Cho $s \ge 1$. Một đa thức có hạng tử tự do khác không là khả nghịch theo môđun lũy thừa thứ $s$ của iđêan $(x_1, \dots, x_n)$ của $\mathbb{C}[x_1, \dots, x_n]$. Vậy $A/\mathfrak{m}^s$ là vành các đa thức theo môđun các hạng tử có bậc ít nhất $s$, với các đơn thức có bậc nhỏ hơn $s$ là một cơ sở.

   Cho $h \in H$. Khi đó $h = g + r$ với một đa thức $g$ có bậc nhỏ hơn $s$ và một chuỗi $r$ mà mọi hạng tử có bậc ít nhất $s$. Gán mỗi hạng tử của $r$ cho một đơn thức bậc $s$ chia hết nó. Khi đó $r = \sum_{\alpha} x^\alpha r_\alpha$ lấy trên các đơn thức $x^\alpha$ bậc $s$. Mỗi $x^\alpha r_\alpha$ là một phần của một chuỗi hội tụ tuyệt đối, nên $r_\alpha$ hội tụ ở gần $0$. Vậy $r \in \mathfrak{n}^s$. Ngược lại, mọi phần tử của $\mathfrak{n}^s$ chỉ có các hạng tử có bậc ít nhất $s$. Vậy $H/\mathfrak{n}^s$ có cùng cơ sở ấy, và $A/\mathfrak{m}^s \to H/\mathfrak{n}^s$ là một đẳng cấu. Các giới hạn ngược theo $s$ trùng nhau. Chúng là đầy đủ hóa của vành đa thức tại iđêan sinh bởi các biến, tức là $C$ theo @prop:acmp-power-series.
2. Cho $N' \to N$ là một đồng cấu đơn ánh giữa các $A$-môđun, và cho $K$ là hạt nhân của $H \otimes_A N' \to H \otimes_A N$. Vì $C$ phẳng trên $H$, môđun $C \otimes_H K$ là hạt nhân của $C \otimes_H (H \otimes_A N') \to C \otimes_H (H \otimes_A N)$. Theo @eq:flt-cancel, đó là ánh xạ $C \otimes_A N' \to C \otimes_A N$, và nó là đơn ánh vì $C$ phẳng trên $A$. Vậy $C \otimes_H K = 0$. Vì $C$ phẳng trung thành trên $H$ nên $K = 0$. Vậy $H$ phẳng trên $A$.
3. Các vành $A$ và $H$ là các vành địa phương Noether có đầy đủ hóa $C$. Theo @prop:flt-completion, $C$ phẳng trên $A$ và phẳng trung thành trên $H$. Theo phần 2, $H$ phẳng trên $A$. Đồng cấu $A \to H$ là địa phương, vì $\mathfrak{m}H = \mathfrak{n}$. Theo @cor:flt-local-faithful, nó là phẳng trung thành.

   Cho $I$ là iđêan của $A$ sinh bởi $f_1, \dots, f_m$. Khi đó $f \in IH \cap A = I$ theo @eq:flt-contract. Vậy $f = \sum_i (g_i/g)f_i$ với các đa thức $g_i$ và một mẫu số chung $g$ có $g(0) \neq 0$. Do đó $gf = \sum_i g_if_i$ trong vành đa thức.
:::

::: solution exr:flt-local-criterion
Mọi tích tensor đều lấy trên $A$.

1. Cho $0 \to X' \to Y' \to N \to 0$ là khớp, và cho $P \subseteq Y' \times F$ là môđun gồm các cặp có cùng ảnh trong $N$. Phép chiếu $P \to F$ là toàn ánh với hạt nhân $X'$, và $P \to Y'$ là toàn ánh với hạt nhân $X$. Vì $F$ tự do nên phép chiếu thứ nhất chẻ ra, do đó $P \cong X' \oplus F$, và $X' \otimes M \to P \otimes M$ là đơn ánh.

   Cho $z \in X' \otimes M$ đi đến $0$ trong $Y' \otimes M$, và cho $z_P$ là ảnh của nó trong $P \otimes M$. Dãy $X \otimes M \to P \otimes M \to Y' \otimes M$ là khớp, nên $z_P$ là ảnh của một $w \in X \otimes M$ nào đó. Ánh xạ hợp $X' \to P \to F$ là $0$, nên $z_P$ đi đến $0$ trong $F \otimes M$. Ánh xạ hợp $X \to P \to F$ là phép nhúng, nên $w$ đi đến $0$ trong $F \otimes M$. Theo giả thiết $w = 0$. Vậy $z_P = 0$ và $z = 0$. Do đó $N$ là tốt.

   Với $N = A/\mathfrak{m}$, dùng $0 \to \mathfrak{m} \to A \to A/\mathfrak{m} \to 0$. Giả thiết là $\mu_{\mathfrak{m}}$ là đơn ánh.
2. Chọn một môđun tự do $F$ với một toàn ánh tuyến tính $F \to N$ và hạt nhân $X$. Cho $X_1$ là nghịch ảnh của $N_1$ trong $F$. Khi đó $X \subseteq X_1 \subseteq F$ với $X_1/X \cong N_1$ và $F/X_1 \cong N/N_1$. Vì hai môđun này là tốt nên $X \otimes M \to X_1 \otimes M$ và $X_1 \otimes M \to F \otimes M$ là đơn ánh. Vậy ánh xạ hợp là đơn ánh, và $N$ là tốt theo phần 1. Môđun không là tốt. Một môđun có độ dài hữu hạn có một dãy hợp thành với các thương $A/\mathfrak{m}$, nên nó là tốt, bằng quy nạp theo độ dài.
3. Cho $n \ge 1$ và $I_n = I \cap \mathfrak{m}^n$. Ánh xạ $I/I_n \to A/\mathfrak{m}^n$ là đơn ánh, và đối hạt nhân $A/(I + \mathfrak{m}^n)$ của nó có độ dài hữu hạn. Theo phần 2, $(I/I_n) \otimes M \to (A/\mathfrak{m}^n) \otimes M = M/\mathfrak{m}^nM$ là đơn ánh. Ảnh của $z$ trong $(I/I_n) \otimes M$ đi đến lớp của $\mu_I(z) = 0$. Vậy ảnh ấy là $0$, và $z$ nằm trong ảnh của $I_n \otimes M$ trong $I \otimes M$, theo tính khớp phải.

   Theo @thm:acmp-artin-rees, có một $c$ với $I_n = \mathfrak{m}^{n - c}I_c \subseteq \mathfrak{m}^{n - c}I$ với mọi $n \ge c$. Vậy $z \in \mathfrak{m}^{n - c}(I \otimes M) \subseteq \mathfrak{n}^{n - c}(I \otimes M)$ với mọi $n \geq c$. Ở đây $B$ tác động lên $I \otimes M$ qua $M$. Trên $B$, môđun $I \otimes M$ là hữu hạn sinh, bởi các tích của các phần tử sinh của $I$ và của $M$. Theo @thm:acmp-krull-intersection, giao của các $\mathfrak{n}^j(I \otimes M)$ là $0$. Vậy $z = 0$, và $\mu_I$ là đơn ánh với mọi iđêan $I$. Theo @thm:flt-ideal-criterion, $M$ phẳng trên $A$.
:::

::: solution exr:flt-compute
Trên $(0, 0)$ các phương trình là $x = 0$ và $xu = 0$, và thớ là đường thẳng $x = 0$, có chiều $1$. Trên $(1, 0)$ chúng là $x = 1$, $xu = 0$, với một điểm duy nhất $(1, 0)$. Trên $(1, 2)$ chúng là $x = 1$, $xu = 2$, với một điểm duy nhất $(1, 2)$. Cả hai có chiều $0$.

Với $(x, u) \mapsto (x^2, u^2)$, các phương trình trên $(a, b)$ là $x^2 = a$ và $u^2 = b$. Vậy cả ba thớ đều hữu hạn và khác rỗng, có chiều $0$. Vành $k[x, u]$ là tự do trên $k[x^2, u^2]$ với cơ sở $1, x, u, xu$, nên đồng cấu này phẳng. Theo @eq:flt-height, mọi thớ của nó tại các điểm đóng có chiều $2 - 2 = 0$. Đồng cấu thứ nhất không phẳng, và chiều của các thớ của nó nhảy.
:::

::: solution exr:flt-lean
Bổ đề `Module.free_of_flat_of_isLocalRing` chỉ đòi hỏi một môđun hữu hạn sinh. Lean tự tìm ra rằng một môđun có trình bày hữu hạn là hữu hạn sinh.

```lean
import Mathlib

example (A M : Type*) [CommRing A] [IsLocalRing A] [AddCommGroup M] [Module A M]
    [Module.FinitePresentation A M] [Module.Flat A M] : Module.Free A M := by
  exact Module.free_of_flat_of_isLocalRing
```
:::
