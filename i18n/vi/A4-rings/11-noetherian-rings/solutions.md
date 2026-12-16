---
title: Lời giải
source: content/A4-rings/11-noetherian-rings/solutions.md
source_hash: "88413615"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:noeth-acc
1. $(90) \subsetneq (45) \subsetneq (15) \subsetneq (5) \subsetneq (1)$. Một bước thực sự $(a) \subsetneq (b)$ trong $\mathbb{Z}$ nghĩa là $b$ là một ước thực sự của $a$, nên nó bỏ đi ít nhất một ước nguyên tố. Số $90 = 2 \cdot 3^2 \cdot 5$ có bốn ước nguyên tố, tính cả bội.
2. $\mathbb{Q}$ là một trường, $\mathbb{Z}/12$ hữu hạn, và $\mathbb{R}[x]$ là một PID, nên ba vành này là vành Noether. $\mathbb{Z}[x_1, x_2, \dots]$ thì không, theo @ex:noeth-infinitely-many.
3. $(n) \subseteq (m)$ khi và chỉ khi $m \mid n$. Vậy $(n)$ tối đại trong $\mathcal{S}$ khi và chỉ khi $n$ không có ước $m \geq 2$ nào khác $n$. Các phần tử tối đại là các iđêan $(p)$ với $p$ nguyên tố.
:::

::: answer chk:noeth-modules
1. Nó được sinh bởi hai phần tử $(1, 0)$ và $(0, 1)$, và $\mathbb{Z}$ là vành Noether, nên nó là môđun Noether theo @prop:noeth-fg-module.
2. Môđun này không phải là môđun Noether: $\mathbb{Z} \subsetneq \tfrac12 \mathbb{Z} \subsetneq \tfrac14 \mathbb{Z} \subsetneq \cdots$ không bao giờ dừng. Vành này là vành Noether. Nếu $a/2^k \in J$, thì $a = 2^k \cdot a/2^k \in J \cap \mathbb{Z}$. Vậy $J$ được sinh bởi $J \cap \mathbb{Z} = (n)$, và $J = (n)$. Mọi iđêan đều chính.
3. Như một $R$-môđun, nó được sinh bởi $1, x, x^2$, nên nó là một $R$-môđun Noether theo @prop:noeth-fg-module. Các iđêan của nó là các $R$-môđun con, nên mọi dây chuyền tăng các iđêan đều dừng.
:::

::: answer chk:noeth-hilbert
1. Mọi phần tử của $I$ có dạng $2x g + x^2 h$, là bội của $x$, nên $L_0(I) = (0)$. Một phần tử bậc $1$ là $2 g(0) x$, vì các hạng tử khác có bậc ít nhất $2$ hoặc triệt tiêu nhau. Vậy $L_1(I) = (2)$. Phần tử sinh $x^2$ cho $L_2(I) = (1)$.
2. Nó là một thương của $\mathbb{Z}[x, y]$, vành này là vành Noether theo @cor:noeth-polynomials, và một thương của một vành Noether là vành Noether.
3. Để khử hạng tử cao nhất của một đa thức bậc $e < N$, ta cần các đa thức bậc không quá $e$. Các bội của các $f_{N,j}$ có bậc ít nhất $N$. Trong @ex:noeth-leading, phần tử sinh $2x + 2$ không nằm trong iđêan sinh bởi $4$ và $x^2 + 3$.
:::

::: answer chk:noeth-dickson
1. Trong $x^3 y^2 - x y^5$, hạng tử $x^3 y^2$ là bội của $x^2 y$ và $x y^5$ là bội của $y^4$, nên đa thức nằm trong iđêan. Trong $x^3 y^2 - x y^3$, không phần tử sinh nào chia hết $x y^3$, nên theo @lem:noeth-monomial-membership, đa thức không nằm trong iđêan.
2. $x^3 y^2$ là bội của $x^2 y$, và $x y^3$ là bội của $y^3$. Các phần tử sinh tối tiểu là $x^4$, $x^2 y$ và $y^3$. Các đơn thức chuẩn là $1, x, x^2, x^3, y, xy, y^2, x y^2$, gồm tám đơn thức.
3. $x^2 > x y^4 > x y > y^3$.
:::

::: answer chk:noeth-varieties
1. $V(xy, x + y - 2)$ gồm hai điểm $(2, 0)$ và $(0, 2)$. $V(x^2 - y^2)$ gồm hai đường thẳng $y = x$ và $y = -x$.
2. $V(x^2 - y^2) = V(x - y) \cup V(x + y)$, theo @prop:noeth-variety-operations, và mỗi đường thẳng là bất khả quy.
3. $f = x^2 + y^2$. Trong $\mathbb{C}^2$, không có $f$ như vậy. Một $f$ hằng cho $\emptyset$ hoặc $\mathbb{C}^2$. Nếu $f$ chứa $y$ với bậc $d \geq 1$, viết hệ số của $y^d$ trong nó là $c(x)$. Với mỗi giá trị trong vô hạn giá trị $x_0$ có $c(x_0) \neq 0$, đa thức $f(x_0, y)$ có một nghiệm trong $\mathbb{C}$. Nếu $f$ chỉ chứa $x$, thì $V(f)$ chứa cả một đường thẳng $x = x_0$. Trong mỗi trường hợp, $V(f)$ là vô hạn.
:::

::: answer chk:noeth-factorization
1. Không. Vành này không phải là một miền, vì $\varepsilon^2 = 0$ với lớp $\varepsilon$ của $x$, còn mệnh đề nói về các miền.
2. Chứng minh của @prop:noeth-factorization-exists chỉ dùng các iđêan chính. Trong UFD $F[x_1, x_2, \dots]$, các dây chuyền iđêan chính đều dừng. Dây chuyền trong câu hỏi gồm các iđêan không chính.
3. $(2, x)$, vì $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$ là một trường. Iđêan $(3, x)$ cũng được.
:::

::: answer chk:noeth-primary
1. $(12)$ không nguyên sơ, theo @prop:noeth-primary-z: $12$ có hai ước nguyên tố $2$ và $3$. $(49) = (7^2)$ là nguyên sơ.
2. $(72) = (8) \cap (9)$.
3. Căn là $(x, y)$. Iđêan này là nguyên sơ. Thương có cơ sở $1, x, x^2, y, xy, x^2 y$. Mỗi đơn thức bậc $4$ là bội của $x^3$ hoặc của $y^2$, nên mọi phần tử $n$ của iđêan $(x, y)$ của thương thỏa $n^4 = 0$. Một phần tử $c + n$ với $c \in F$ khác không là khả nghịch, với nghịch đảo $c^{-1}(1 - n/c + n^2/c^2 - n^3/c^3)$. Vậy các ước của không có $c = 0$, và chúng lũy linh.
:::

::: answer chk:noeth-artinian
1. $\mathbb{Z}/12 \supsetneq (2) \supsetneq (4) \supsetneq (0)$, với $12$, $6$, $3$ và $1$ phần tử. Mỗi bước thực sự chia số phần tử cho một số lớn hơn $1$, nên nó dùng hết một ước nguyên tố của $12 = 2 \cdot 2 \cdot 3$. Không dây chuyền nào có nhiều hơn ba bước.
2. $\mathbb{Q}$, $\mathbb{Z}/8 \times \mathbb{Z}/9$ và $\mathbb{Q}[x]/(x^3)$ là vành Artin. $\mathbb{Z}[x]$ thì không: $(2) \supsetneq (4) \supsetneq \cdots$ không bao giờ dừng.
3. Các iđêan nguyên tố tương ứng với các iđêan nguyên tố của $\mathbb{Q}[x]$ chứa $x^2 (x - 1)$, đó là $(x)$ và $(x - 1)$. Cả hai thương đều là $\mathbb{Q}$, một trường, nên cả hai iđêan nguyên tố đều tối đại.
:::

## Lời giải

::: solution exr:noeth-generators-monomial
1. $x^2 y^3$ là bội của $x^2 y^2$. Các phần tử sinh tối tiểu là $x^5$, $x^3 y$, $x^2 y^2$ và $x y^4$.
2. $x^4 y$ là bội của $x^3 y$, và $x y^5$ là bội của $x y^4$, nên $x^4 y + x y^5 \in I$. Không phần tử sinh nào chia hết $x^4$, nên $x^4 + x y^5 \notin I$ theo @lem:noeth-monomial-membership.
3. Không: mọi phần tử sinh đều là bội của $x$. Các đơn thức $1, y, y^2, \dots$ là đơn thức chuẩn, nên $F[x, y]/I$ có số chiều vô hạn theo @prop:noeth-standard-basis.
:::

::: solution exr:noeth-is-noetherian
1. Có: nó là một thương của $\mathbb{Z}[x, y]$ (@cor:noeth-polynomials).
2. Không, theo @ex:noeth-infinitely-many.
3. Có: nó là ảnh của $\mathbb{Z}[x, y]$ qua $x \mapsto \tfrac13$, $y \mapsto i$, nên là một thương của $\mathbb{Z}[x, y]$.
4. Có: nó hữu hạn. Nó cũng là một thương của $\mathbb{F}_2[x]$.
5. Có. Cho $J$ là một iđêan khác không, và cho $k$ là lũy thừa nhỏ nhất của $2$ trong các tử số của các phần tử của nó, viết ở dạng tối giản. Một phần tử $2^k u$ với $u$ là một phần tử khả nghịch của vành nằm trong $J$, và mọi phần tử của $J$ là bội của $2^k$. Vậy $J = (2^k)$, và vành là một PID. @exr:noeth-fractions cho một chứng minh thứ hai.
:::

::: solution exr:noeth-small-varieties
1. $V(x^2 - y^2)$ gồm hai đường thẳng $y = \pm x$. $V(x^2 + y^2)$ là gốc tọa độ.
2. $V(xy, x - 1) = \{ (1, 0) \}$. $V(xy, x^2 + y^2 - 4)$ gồm bốn điểm $(\pm 2, 0)$ và $(0, \pm 2)$.
3. $V(y - x^2, y - 1) = \{ (1, 1), (-1, 1) \}$. $V((y - x^2)(y - 1))$ là hợp của parabol và đường thẳng $y = 1$.
:::

::: solution exr:noeth-fractions
1. $R$ là một vành con của $S^{-1}R$, nên $J \cap R$ là một iđêan của $R$. Nếu $a/s \in J$, thì $a = s \cdot (a/s) \in J \cap R$. Ngược lại, nếu $a \in J \cap R$ và $s \in S$, thì $a/s = (1/s) \cdot a \in J$.
2. Một dây chuyền $J_1 \subseteq J_2 \subseteq \cdots$ trong $S^{-1}R$ cho dây chuyền $J_k \cap R$ trong $R$, dây chuyền này dừng. Theo phần 1, $J_k$ được xác định bởi $J_k \cap R$, nên dây chuyền đầu cũng dừng. Với $\mathbb{Z}_{(p)}$, lấy $S$ là các số nguyên nguyên tố cùng nhau với $p$, và với $\mathbb{Z}[\tfrac1n]$, lấy các lũy thừa của $n$.
:::

::: solution exr:noeth-minimal-generators
1. $x^2 y^2$ là bội của $x^2 y$. Các phần tử sinh tối tiểu là $y^4$, $x y^3$, $x^2 y$ và $x^3$, bốn góc của hình bậc thang.
2. Các đơn thức chuẩn là $1, x, x^2, y, xy, y^2, x y^2, y^3$. Vậy $\dim F[x, y]/I = 8$, theo @prop:noeth-standard-basis.
3. $(x, y)^3 = (x^3, x^2 y, x y^2, y^3)$, với các đơn thức chuẩn $1, x, y, x^2, xy, y^2$.
:::

::: solution exr:noeth-surjective-injective
1. Nếu $\varphi^k(m) = 0$, thì $\varphi^{k+1}(m) = 0$. Dây chuyền dừng vì $M$ là môđun Noether: $\ker \varphi^n = \ker \varphi^{n+1}$ với một $n$ nào đó.
2. $\varphi^n$ là toàn ánh, nên $m = \varphi^n(m')$ với một $m'$ nào đó. Khi đó $\varphi^{n+1}(m') = \varphi(m) = 0$, nên $m' \in \ker \varphi^{n+1} = \ker \varphi^n$, và $m = \varphi^n(m') = 0$.
3. Phép nhân với $2$. Nó là toàn ánh, vì lớp của $a/2^k$ bằng $2$ lần lớp của $a/2^{k+1}$. Lớp của $\tfrac12$ nằm trong hạt nhân của nó. Môđun này không phải là môđun Noether: các lớp của các bội của $1/2^k$ tạo thành một dây chuyền không bao giờ dừng.
:::

::: solution exr:noeth-z-x-squared
1. $R$ là một thương của $\mathbb{Z}[x]$, vành này là vành Noether. Ngoài ra, $R$ được sinh bởi $1$ và $\varepsilon$ như một $\mathbb{Z}$-môđun, nên nó là một $\mathbb{Z}$-môđun Noether. Các iđêan của nó là các môđun con.
2. Giả sử $(2, \varepsilon) = (g)$ với $g = a + b\varepsilon$. Đồng cấu $R \to \mathbb{Z}$ với $\varepsilon \mapsto 0$ gửi $(2, \varepsilon)$ lên $(2)$ và $(g)$ lên $(a)$, nên $a = \pm 2$. Viết $\varepsilon = g(c + d\varepsilon) = ac + (bc + ad)\varepsilon$. Khi đó $ac = 0$ cho $c = 0$, và $1 = ad = \pm 2d$ là không thể.
3. $R/(\varepsilon) \cong \mathbb{Z}$ là một miền, nên $(\varepsilon)$ là nguyên tố, do đó là nguyên sơ.
:::

::: solution exr:noeth-ideal-of-points
1. Mỗi $f$ có thể viết thành $f(a) + \sum (x_i - a_i) g_i$, bằng cách khai triển $f$ theo lũy thừa của các $x_i - a_i$. Vậy $f(a) = 0$ khi và chỉ khi $f \in (x_1 - a_1, \dots, x_n - a_n)$. Phép lấy giá trị tại $a$ gửi $F[x_1, \dots, x_n]$ lên trường $F$ với hạt nhân này, nên iđêan là tối đại theo @thm:rquo-first-isomorphism.
2. Mỗi điểm $\{a\} = V(x_1 - a_1, \dots, x_n - a_n)$ là một đa tạp. Một hợp hữu hạn các đa tạp là một đa tạp theo @prop:noeth-variety-operations. Chứng minh của @prop:noeth-varieties-stop cho thấy $V(I(X)) = X$ với mọi đa tạp $X$.
3. $f = xy$ và $g = x^2 + y^2 - x - y$. Nếu $x = 0$, thì $y^2 - y = 0$, và nếu $y = 0$, thì $x^2 - x = 0$.
:::

::: solution exr:noeth-power-series
1. Nếu $f = a x^d + \cdots$ và $g = b x^d + \cdots$ nằm trong $I$, thì $f - g = (a - b) x^d + \cdots$ và $rf = ra x^d + \cdots$ nằm trong $I$. Vậy $L_d$ là một iđêan. Vì $xf = a x^{d+1} + \cdots$, ta được $L_d \subseteq L_{d+1}$. Dây chuyền dừng tại một $N$ nào đó. Với mỗi $d \leq N$, chọn $f_{d,1}, \dots, f_{d,k_d}$ trong $I$ có hạng tử thấp nhất $c_{d,j} x^d$, trong đó các $c_{d,j}$ sinh ra $L_d$.
2. Nếu hạng tử thấp nhất của $f$ là $a x^e$ với $e < N$, thì $a = \sum_j r_j c_{e,j}$, và $f - \sum_j r_j f_{e,j}$ có hạng tử thấp nhất ở bậc cao hơn. Sau không quá $N$ bước như vậy, ta đến một $g \in I$ có hạng tử thấp nhất bậc ít nhất $N$, hoặc $g = 0$.
3. Nếu hạng tử thấp nhất của $g$ là $a x^e$ với $e \geq N$, thì $a \in L_N$, nên $a = \sum_j r_{e,j} c_{N,j}$. Trừ đi $\sum_j r_{e,j} x^{e-N} f_{N,j}$, và lặp lại với $e + 1, e + 2, \dots$. Bước ứng với $e$ chỉ thay đổi các hệ số bậc ít nhất $e$. Vậy các chuỗi lũy thừa $h_j = \sum_{e \geq N} r_{e,j} x^{e-N}$ được định nghĩa tốt, và $g - \sum_j h_j f_{N,j}$ có mọi hệ số bằng $0$. Do đó $f$ nằm trong iđêan sinh bởi hữu hạn các $f_{d,j}$.
:::

::: solution exr:noeth-hilbert-contradiction
1. $f_{k+1}$ nằm trong $I \setminus (f_1, \dots, f_{k-1})$, nơi $f_k$ có bậc nhỏ nhất. Vậy $\deg f_k \leq \deg f_{k+1}$. Các lựa chọn là khả thi vì $I$ không hữu hạn sinh.
2. Dây chuyền các iđêan của $R$ dừng, nên $(a_1, \dots, a_k) = (a_1, \dots, a_{k+1})$ với một $k$ nào đó. Khi đó $a_{k+1} \in (a_1, \dots, a_k)$.
3. Viết $d_j = \deg f_j$. Đa thức $g = f_{k+1} - \sum_{j \leq k} r_j x^{d_{k+1} - d_j} f_j$ nằm trong $I$, và hệ số của $x^{d_{k+1}}$ trong nó là $a_{k+1} - \sum r_j a_j = 0$. Vậy $\deg g < d_{k+1}$. Nếu $g \in (f_1, \dots, f_k)$, thì $f_{k+1}$ cũng vậy. Vậy $g \in I \setminus (f_1, \dots, f_k)$ có bậc nhỏ hơn $f_{k+1}$, mâu thuẫn với cách chọn $f_{k+1}$.
:::

::: solution exr:noeth-dickson-induction
1. Cho $i_1$ là một chỉ số mà tại đó dãy đạt giá trị nhỏ nhất. Cho $i_2 > i_1$ là một chỉ số mà tại đó các số hạng sau $i_1$ đạt giá trị nhỏ nhất, và cứ thế. Mỗi giá trị nhỏ nhất đều tồn tại, vì mọi tập khác rỗng các số tự nhiên đều có phần tử nhỏ nhất. Một giá trị nhỏ nhất về sau được lấy trên một tập số hạng nhỏ hơn, nên nó không nhỏ hơn giá trị trước.
2. Với $n = 1$, phần 1 cho $i < j$ với $\alpha(i) \leq \alpha(j)$. Với $n > 1$, chuyển sang một dãy con có các phần tử đầu không giảm. Theo giả thiết cho $n - 1$, có hai số hạng $i < j$ của dãy con có $n - 1$ phần tử cuối theo đúng thứ tự. Các phần tử đầu của chúng cũng theo đúng thứ tự.
3. Nếu các đơn thức $x^{\alpha(1)}, \dots, x^{\alpha(k)}$ không sinh ra $I$, thì có một đơn thức của $I$ không nằm trong iđêan của chúng, và ta chọn nó làm $x^{\alpha(k+1)}$. Nếu quá trình này không bao giờ dừng, thì theo phần 2 có $i < j$ với $\alpha(i) \leq \alpha(j)$, và $x^{\alpha(j)}$ nằm trong iđêan của các đơn thức trước đó, mâu thuẫn. Vậy hữu hạn đơn thức của $I$ sinh ra nó. Thay mỗi đơn thức đó bằng một đơn thức của $M$ chia hết nó.
:::

::: solution exr:noeth-subring-not-noetherian
1. Một tích của $a \geq 1$ phần tử sinh $x y^{k}$ là $x^a y^b$ với $b$ là một số tự nhiên bất kỳ. Ngược lại, mọi đơn thức của $S$ là tích của các phần tử sinh. Vậy các đơn thức của $S$ là $1$ và các $x^a y^b$ với $a \geq 1$, và $S$ được sinh bởi chúng như một không gian vectơ.
2. Một phần tử của $I_k$ có dạng $\sum_{j \leq k} s_j x y^j$ với $s_j \in S$. Các đơn thức của $s_j$ là $1$ hoặc có bậc theo $x$ ít nhất $1$. Vậy các đơn thức có bậc theo $x$ bằng $1$ ở vế phải nằm trong số $x, xy, \dots, x y^k$, và $x y^{k+1}$ không xuất hiện.
3. $S$ là một vành con của vành Noether $F[x, y]$, và $S$ không phải là vành Noether.
:::

::: solution exr:noeth-two-decompositions
1. Nếu $m \in M$, thì $m^k \in M^k$. Nếu $a \notin M$, thì $M + (a) = R$, vì $M$ tối đại. Vậy $ab = 1 - m$ với một $b \in R$ và một $m \in M$ nào đó. Khi đó $ab(1 + m + \dots + m^{k-1}) = 1 - m^k$, nên $a$ khả nghịch modulo $M^k$. Một ước của không của $R/M^k$ không khả nghịch, nên nó là lớp của một phần tử của $M$, và nó lũy linh. Ngoài ra $M^k \neq R$. Vậy $M^k$ là nguyên sơ, và căn của nó là $M$.
2. Theo @lem:noeth-monomial-membership, giao của hai iđêan đơn thức là một iđêan đơn thức, và một đơn thức nằm trong giao khi có một phần tử sinh của mỗi iđêan chia hết nó. Với $(x)$ và $(x^2, y)$, các đơn thức này là các bội của $x^2$ hoặc của $xy$. Với $(x)$ và $(x^2, xy, y^2)$, chúng là các bội của $x^2$, $xy$ hoặc $x y^2$, nên lại là các bội của $x^2$ hoặc $xy$. Iđêan $(x)$ là nguyên tố, và $(x, y)^2$ là nguyên sơ theo phần 1, vì $(x, y)$ tối đại.
3. Tự đẳng cấu $\sigma$ của $F[x, y]$ với $x \mapsto x$ và $y \mapsto y + cx$ gửi $(x)$ tới $(x)$, $(x^2, y)$ tới $(x^2, y + cx)$, và $I$ tới $(x^2, xy + cx^2) = I$. Nó giữ nguyên phép giao và các iđêan nguyên sơ. Các iđêan $(x^2, y + cx)$ khác nhau với các $c$ khác nhau: các hạng tử bậc $1$ của một phần tử $g x^2 + h (y + cx)$ là $h(0, 0)(y + cx)$, nên $x$ và $y + c'x$ với $c' \neq c$ không nằm trong iđêan.
:::

::: solution exr:noeth-hilbert1890
1. Cho $J$ là iđêan sinh bởi tất cả các $F_k$. Theo @cor:noeth-polynomials, nó có hữu hạn phần tử sinh, và mỗi phần tử sinh là tổ hợp của hữu hạn $F_k$. Cho $m$ là chỉ số lớn nhất xuất hiện. Khi đó $J = (F_1, \dots, F_m)$, và mọi $F_k$ nằm trong đó.
2. Cho $J$ được sinh bởi một tập các dạng. Nếu không tập con hữu hạn nào sinh ra $J$, chọn $F_1$ trong tập đó rồi chọn $F_{k+1}$ trong tập đó với $F_{k+1} \notin (F_1, \dots, F_k)$. Phát biểu của Hilbert cho $F_{m+1} \in (F_1, \dots, F_m)$, mâu thuẫn. Bây giờ cho $J$ được sinh bởi các dạng $f^h$ với $f \in I$. Khi đó $J = (f_1^h, \dots, f_r^h)$ với $f_i \in I$. Với $f \in I$, viết $f^h = \sum A_i f_i^h$ và đặt $x_0 = 1$. Vì $f^h(1, x_1, \dots, x_n) = f$, ta được $f = \sum A_i(1, x_1, \dots, x_n) f_i$. Vậy $I = (f_1, \dots, f_r)$.
3. Lấy $F_k = x_k$. Đồng cấu gửi $x_1, \dots, x_m$ về $0$ và giữ nguyên các biến còn lại triệt tiêu $(x_1, \dots, x_m)$, nhưng không triệt tiêu $x_{m+1}$.
:::

::: solution exr:noeth-noether1921
1. Cho $P = K \cap L$ với $K \neq P$ và $L \neq P$. Chọn $k \in K \setminus P$ và $l \in L \setminus P$. Khi đó $kl \in K \cap L = P$, và $P$ không nguyên tố.
2. $(0) = (a) \cap (b)$ buộc $a = 0$ hoặc $b = 0$, vì $(a) \cap (b) = (\operatorname{lcm}(a, b))$. Các iđêan chứa $(p^k)$ là các $(p^j)$ với $j \leq k$, một dây chuyền, nên giao của hai iđêan trong số đó là iđêan nhỏ hơn. Nếu $n > 1$ có hai ước nguyên tố, thì $n = p^k m$ với $p \nmid m$ và $m > 1$, và $(n) = (p^k) \cap (m)$ với cả hai iđêan đều lớn hơn $(n)$.
3. Như trong @exr:noeth-two-decompositions, các đơn thức nằm trong cả hai iđêan là các bội của $x^2$, $xy$ hoặc $y^2$. Vậy giao là $(x, y)^2$, là nguyên sơ nhưng không bất khả quy.
:::

::: solution exr:noeth-lasker1905
1. Các đơn thức trong $(x) \cap (y)$ là các bội của $xy$. Các đơn thức trong $(xy) \cap (x^2, y^2)$ là các bội của $x^2 y$ hoặc $x y^2$. Các iđêan $(x)$ và $(y)$ là nguyên tố. Trong $F[x, y]/(x^2, y^2)$, với cơ sở $1, x, y, xy$, mọi phần tử $n$ của iđêan $(x, y)$ thỏa $n^3 = 0$, và một phần tử $c + n$ với $c \neq 0$ là khả nghịch. Vậy $(x^2, y^2)$ là $(x, y)$-nguyên sơ.
2. $(x) \cap (y) = (xy)$ chứa $xy$, không nằm trong $I$. $(x) \cap (x^2, y^2)$ chứa $x^2$, và $(y) \cap (x^2, y^2)$ chứa $y^2$. Cả hai đều không nằm trong $I$.
3. $V(x^2 y, x y^2)$ là hợp của hai trục. Đa tạp của $(x^2, y^2)$ là gốc tọa độ, nằm trên các trục, nên đa tạp không thấy được iđêan này.
:::

::: solution exr:noeth-compute
1. Các phần tử sinh tối tiểu là $x^4$, $y^3$, $z^2$, $x^2 y^2$, $xyz$ và $x^3 z$. Hàm bỏ $x^2 y^2 z$, một bội của $x^2 y^2$.
2. Số chiều là $15$. Lớp $z^0$ có $10$ đơn thức $1, x, x^2, x^3, y, xy, x^2 y, x^3 y, y^2, x y^2$. Lớp $z^1$ có $5$ đơn thức $z, xz, x^2 z, yz, y^2 z$.
3. Các đơn thức $yz$ và $y^2 z$ bị loại, và còn lại $13$ đơn thức chuẩn. Phần tử sinh $xyz$ giờ là bội của $yz$ và không còn tối tiểu.
:::
