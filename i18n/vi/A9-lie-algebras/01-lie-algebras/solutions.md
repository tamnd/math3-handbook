---
title: "Lời giải"
source: content/A9-lie-algebras/01-lie-algebras/solutions.md
source_hash: "2c83bcf4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lalg-opening
1. $\mathbf{e}_2 \times \mathbf{e}_3 = \mathbf{e}_1$ và $\mathbf{e}_2 \times \mathbf{e}_1 = -\mathbf{e}_3$, nên tích đầu là $-\mathbf{e}_3$. Tích thứ hai là $\mathbf{0} \times \mathbf{e}_3 = \mathbf{0}$. Vậy tích có hướng không kết hợp.
2. $hf = -f$ và $fh = f$, nên $[h, f] = -2f$.
3. Không. Tích $XY + YX$ giao hoán, không phản giao hoán. Với $X = Y = I$ nó cho $2I$, trong khi tính phản giao hoán sẽ cần $XX + XX = 0$. Chỉ trong đặc số $2$ hai từ này mới trùng nhau.
:::

::: answer chk:lalg-definition
1. Tính phản giao hoán với $y = x$ cho $[x, x] = -[x, x]$, nên $2[x, x] = 0$. Vì $2 \ne 0$ trong $k$, $[x, x] = 0$.
2. Theo @prop:lalg-jacobi-basis, đó là các bộ ba $i < j < k$ lấy từ $\{1, 2, 3, 4\}$, nên có $\binom{4}{3} = 4$ bộ ba.
3. $[2x + y, x - y] = -2[x, y] + [y, x] = -2y - y = -3y$.
:::

::: answer chk:lalg-classical
1. Sáu ma trận $M_{ab} = E_{ba} - E_{ab}$ với $1 \le a < b \le 4$. Các phần tử phía trên đường chéo quyết định một ma trận phản đối xứng, nên chúng tạo thành một cơ sở, và $6 = 4 \cdot 3/2$.
2. $[E_{13}, E_{32}] = E_{12} - \delta_{21} E_{33} = E_{12}$, và $[E_{13}, E_{31}] = E_{11} - E_{33}$.
3. $\hat{\mathbf{v}}$ có các hàng $(0, -3, 2)$, $(3, 0, -1)$ và $(-2, 1, 0)$. Khi đó $\hat{\mathbf{v}} \mathbf{v} = (-6 + 6, 3 - 3, -2 + 2) = \mathbf{0}$, đúng như phải thế, vì $\mathbf{v} \times \mathbf{v} = \mathbf{0}$.
:::

::: answer chk:lalg-ideals
1. Không. $[E_{11}, E_{12} - E_{21}] = E_{12} + E_{21}$, là ma trận đối xứng và khác không, nên nó không nằm trong $\mathfrak{so}_2$.
2. Nếu $z = ax + by$ và $[x, z] = 0$, thì $by = 0$, nên $b = 0$ và $z = ax$. Khi đó $[z, y] = ay$, nên $z$ chỉ nằm trong tâm khi $a = 0$. Do đó $Z(L) = 0$.
3. Có. Nó chứa $n$, và mọi không gian con chứa $n$ là một iđêan, vì mọi móc của $\mathfrak{b}_2$ nằm trong $kn$.
:::

::: answer chk:lalg-homomorphisms
1. Không. Định thức không tuyến tính, vì $\det(2I) = 4 \ne 2 \det I$.
2. Ánh xạ này tuyến tính và giữ nguyên móc, vì các móc trong $\mathfrak{b}_2$ có đường chéo bằng không và $k \times k$ là abel. Hạt nhân của nó là đường thẳng $kn = \mathfrak{n}_2$.
3. $[L_3, L_2] = -[L_2, L_3] = -L_1$.
:::

::: answer chk:lalg-derivations
1. Cho $z \in Z(L)$ và $x \in L$. Khi đó $[x, Dz] = D[x, z] - [Dx, z] = 0 - 0 = 0$, nên $Dz \in Z(L)$.
2. $D[x, y] = [Dx, y] + [x, Dy]$ là một tổng các móc, nên nó nằm trong $[L, L]$. Vì các móc sinh ra $[L, L]$ và $D$ tuyến tính, $D[L, L] \subseteq [L, L]$.
3. Mọi móc bằng $0$, nên mọi ánh xạ tuyến tính là một phép suy dẫn, và $\operatorname{Der} L = \mathfrak{gl}(L)$ có số chiều $n^2$. Mọi $\operatorname{ad} x$ bằng $0$, nên phép suy dẫn trong duy nhất là $0$.
:::

::: answer chk:lalg-representations
1. $\operatorname{ad} x$ đưa $x \mapsto 0$ và $y \mapsto y$, nên ma trận của nó có các hàng $(0, 0)$ và $(0, 1)$. $\operatorname{ad} y$ đưa $x \mapsto -y$ và $y \mapsto 0$, nên ma trận của nó có các hàng $(0, 0)$ và $(-1, 0)$.
2. Không. Mọi phần tử tác động bằng $0$, nên mọi đường thẳng là một môđun con.
3. Ánh xạ này không tuyến tính theo $x$, vì $2x$ tác động bằng $4$ lần tác động của $x$. Quy tắc móc cũng sai. Cho $\mathfrak{sl}_2$ tác động lên $V = W = k^2$ ngoài đặc số $2$. Trên $\mathbf{e}_2 \otimes \mathbf{e}_2$, áp dụng $f$ rồi $e$ cho $\mathbf{0}$, và áp dụng $e$ rồi $f$ cho $\mathbf{e}_2 \otimes \mathbf{e}_2$. Vậy hiệu là $-\mathbf{e}_2 \otimes \mathbf{e}_2$, trong khi $h = [e, f]$ cho $(-\mathbf{e}_2) \otimes (-\mathbf{e}_2) = \mathbf{e}_2 \otimes \mathbf{e}_2$.
:::

::: answer chk:lalg-matrix-groups
1. $e^{tL_3}$ có các hàng $(\cos t, -\sin t, 0)$, $(\sin t, \cos t, 0)$ và $(0, 0, 1)$, tức phép quay góc $t$ quanh trục $z$. Các cột của nó trực chuẩn, và định thức của nó là $\cos^2 t + \sin^2 t = 1$.
2. $\det e^{X} = e^{\operatorname{tr} X} \ne 0$, vì hàm mũ không có không điểm.
3. $t^2 [e, f] = t^2 h$.
:::

## Bài tập

::: solution exr:lalg-cross-basis
Với $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ ba số hạng là $\mathbf{e}_1 \times (\mathbf{e}_2 \times \mathbf{e}_3) = \mathbf{e}_1 \times \mathbf{e}_1 = \mathbf{0}$, $\mathbf{e}_2 \times (\mathbf{e}_3 \times \mathbf{e}_1) = \mathbf{e}_2 \times \mathbf{e}_2 = \mathbf{0}$ và $\mathbf{e}_3 \times (\mathbf{e}_1 \times \mathbf{e}_2) = \mathbf{e}_3 \times \mathbf{e}_3 = \mathbf{0}$. Tổng là $\mathbf{0}$.

Với $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$ các số hạng là $\mathbf{e}_1 \times \mathbf{e}_3 = -\mathbf{e}_2$, $\mathbf{e}_1 \times (\mathbf{e}_2 \times \mathbf{e}_1) = \mathbf{e}_1 \times (-\mathbf{e}_3) = \mathbf{e}_2$ và $\mathbf{e}_2 \times \mathbf{0} = \mathbf{0}$. Tổng lại là $\mathbf{0}$.

Tích có hướng song tuyến tính với $\mathbf{u} \times \mathbf{u} = \mathbf{0}$ (@prop:cross-rules). Vậy @prop:lalg-jacobi-basis áp dụng được với $n = 3$. Bộ ba duy nhất $i < j < k$ là $(1, 2, 3)$, và phép thử đầu đã kiểm tra nó.
:::

::: solution exr:lalg-b2-table
1. Theo @eq:lalg-matrix-units, $[a, n] = n$, $[a, d] = 0$ và $[n, d] = E_{12} E_{22} - E_{22} E_{12} = n$. Với $[u, u] = 0$ và tính phản giao hoán, bảng là: $[a, a] = 0$, $[a, n] = n$, $[a, d] = 0$; $[n, a] = -n$, $[n, n] = 0$, $[n, d] = n$; $[d, a] = 0$, $[d, n] = -n$, $[d, d] = 0$.
2. $c_{12}^{2} = 1$, $c_{21}^{2} = -1$, $c_{23}^{2} = 1$ và $c_{32}^{2} = -1$. Mọi hằng số khác bằng $0$.
3. Mọi móc là một bội của $n$, và $[a, n] = n$, nên $[\mathfrak{b}_2, \mathfrak{b}_2] = kn = \mathfrak{n}_2$. Với $u = \alpha a + \beta n + \gamma d$, $[a, u] = \beta n$ và $[n, u] = (\gamma - \alpha) n$. Vậy $u$ nằm trong tâm khi và chỉ khi $\beta = 0$ và $\alpha = \gamma$, và $Z(\mathfrak{b}_2) = kI$.
:::

::: solution exr:lalg-dimensions
Theo $n(n - 1)/2$: $\dim \mathfrak{so}_2 = 1$, $\dim \mathfrak{so}_3 = 3$ và $\dim \mathfrak{so}_4 = 6$. Theo $n(2n + 1)$: $\dim \mathfrak{sp}_4 = 10$, $\dim \mathfrak{sp}_6 = 21$ và $\dim \mathfrak{sp}_8 = 36$. Tiếp theo, $\dim \mathfrak{so}_5 = 5 \cdot 4/2 = 10 = \dim \mathfrak{sp}_4$, và $\dim \mathfrak{so}_6 = 6 \cdot 5/2 = 15 = 4^2 - 1 = \dim \mathfrak{sl}_4$. Các phép đếm cho $\mathfrak{so}$ giả thiết rằng đặc số khác $2$.
:::

::: solution exr:lalg-dual-module
1. Cho $\mathbf{e}_1, \dots, \mathbf{e}_n$ là cơ sở chính tắc, nên $\varphi_j(\mathbf{e}_i) = \delta_{ij}$. Khi đó $(x\varphi_j)(\mathbf{e}_i) = -\varphi_j(x\mathbf{e}_i) = -x_{ji}$. Vậy $x\varphi_j = \sum_i (-x_{ji}) \varphi_i$, và phần tử $(i, j)$ của ma trận là $-x_{ji}$. Đây là ma trận $-x^{\mathsf T}$.
2. Ánh xạ này tuyến tính. Ngoài ra $[-x^{\mathsf T}, -y^{\mathsf T}] = x^{\mathsf T} y^{\mathsf T} - y^{\mathsf T} x^{\mathsf T} = (yx - xy)^{\mathsf T} = -[x, y]^{\mathsf T}$, chính là ảnh của $[x, y]$. Cùng phép tính cho $[x^{\mathsf T}, y^{\mathsf T}] = -[x, y]^{\mathsf T}$. Với $x = e$ và $y = f$, $[e, f]^{\mathsf T} = h$ trong khi $[e^{\mathsf T}, f^{\mathsf T}] = [f, e] = -h$. Hai ma trận này khác nhau khi đặc số khác $2$, nên $x \mapsto x^{\mathsf T}$ không là một đồng cấu.
:::

::: solution exr:lalg-dim-two
1. Cho $u, v$ là một cơ sở. Mọi móc là một bội của $[u, v]$, như trong chứng minh của @prop:lalg-dim-two, và $[u, v] \ne 0$ vì $L$ không abel. Vậy $[L, L] = k[u, v]$, một đường thẳng. Đặt $y = [u, v]$.
2. Vì $[x, y] \in [L, L] = ky$, ta có $[x, y] = cy$. Nếu $c = 0$, thì $[x, y] = 0$, và mọi móc, là một bội của $[x, y]$, bằng $0$. Điều này mâu thuẫn với giả thiết, nên $c \ne 0$.
3. Đặt $x' = c^{-1} x$. Khi đó $x', y$ là một cơ sở và $[x', y] = y$.
4. Một đẳng cấu $\phi$ có $\phi[x, y] = [\phi x, \phi y]$, nên nó ánh xạ $[L, L]$ lên $[L', L']$. Đại số abel có $[L, L] = 0$, và đại số kia có $[L, L]$ với số chiều $1$.
:::

::: solution exr:lalg-so3-cross
Với mọi $\mathbf{u}$,
$$ [\hat{\mathbf{v}}, \hat{\mathbf{w}}] \mathbf{u} = \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) - \mathbf{w} \times (\mathbf{v} \times \mathbf{u}) = \mathbf{v} \times (\mathbf{w} \times \mathbf{u}) + \mathbf{w} \times (\mathbf{u} \times \mathbf{v}) . $$
Theo @eq:lalg-cross-jacobi với các chữ $\mathbf{v}$, $\mathbf{w}$, $\mathbf{u}$, vế phải là $-\mathbf{u} \times (\mathbf{v} \times \mathbf{w}) = (\mathbf{v} \times \mathbf{w}) \times \mathbf{u}$. Đây là $\widehat{\mathbf{v} \times \mathbf{w}}\, \mathbf{u}$. Hai ma trận trùng nhau trên mọi vectơ thì bằng nhau.
:::

::: solution exr:lalg-derived-gl
1. Luôn có $[\mathfrak{sl}_n, \mathfrak{sl}_n] \subseteq \mathfrak{sl}_n$. Cho $i \ne l$. Với $n \ge 3$ chọn $j$ khác $i$ và $l$. Khi đó $E_{ij}$ và $E_{jl}$ có vết $0$, và $[E_{ij}, E_{jl}] = E_{il} - \delta_{li} E_{jj} = E_{il}$. Ngoài ra $[E_{ij}, E_{ji}] = E_{ii} - E_{jj}$. Các ma trận này sinh ra $\mathfrak{sl}_n$, theo phép đếm trong chứng minh của @prop:lalg-derived-gl.
2. Theo @eq:lalg-sl2-table các móc của các vectơ cơ sở là các bội của $2e$, $-2f$ và $h$. Nếu $2 \ne 0$, thì $e$, $f$, $h$ nằm trong $[\mathfrak{sl}_2, \mathfrak{sl}_2]$. Nếu $2 = 0$, mọi móc là một bội của $h$, và $[e, f] = h \ne 0$, nên đại số dẫn xuất là $kh$.
3. Cho $n \ge 2$. Chứng minh về tâm trong @prop:lalg-derived-gl chỉ dùng các đơn vị $E_{ij}$ với $i \ne j$, vốn nằm trong $\mathfrak{sl}_n$. Vậy một phần tử của $\mathfrak{sl}_n$ giao hoán với $\mathfrak{sl}_n$ là một ma trận vô hướng $cI$ với $\operatorname{tr}(cI) = nc = 0$. Nếu đặc số không chia hết $n$, điều này buộc $c = 0$. Nếu đặc số chia hết $n$, mọi $cI$ có vết $0$ và nằm trong tâm, nên $Z(\mathfrak{sl}_n) = kI$.
:::

::: solution exr:lalg-heisenberg-center
1. Với $u = \alpha x + \beta y + \gamma z$, $[x, u] = \beta z$ và $[y, u] = -\alpha z$. Vậy $u$ nằm trong tâm khi và chỉ khi $\alpha = \beta = 0$, và $Z(L) = kz$. Mọi móc là một bội của $z$, và $[x, y] = z$, nên $[L, L] = kz$.
2. Trong $L$, $[L, L] \subseteq Z(L)$. Trong $\mathfrak{b}_2$, $[\mathfrak{b}_2, \mathfrak{b}_2] = kn$ và $Z(\mathfrak{b}_2) = kI$ theo @exr:lalg-b2-table, và $n \notin kI$. Một đẳng cấu $\phi$ ánh xạ đại số dẫn xuất lên đại số dẫn xuất. Nó cũng ánh xạ tâm lên tâm, vì $[\phi u, \phi w] = \phi[u, w]$ và $\phi$ là toàn ánh. Vậy nó giữ tính chất $[L, L] \subseteq Z(L)$, và $L \not\cong \mathfrak{b}_2$.
:::

::: solution exr:lalg-der-two
Cho $D$ tuyến tính với $Dx = ax + by$ và $Dy = cx + dy$. Quy tắc cho các cặp $(x, x)$ và $(y, y)$ đúng vì cả hai vế bằng $0$, và cặp $(y, x)$ suy ra từ $(x, y)$ nhờ tính phản giao hoán. Với $(x, y)$, $D[x, y] = Dy = cx + dy$, và
$$ [Dx, y] + [x, Dy] = a[x, y] + d[x, y] = (a + d) y . $$
Vậy $c = 0$ và $a = 0$. Các phép suy dẫn là các ánh xạ $Dx = by$, $Dy = dy$ với $b$ và $d$ tự do, một không gian có số chiều $2$.

Bây giờ $\operatorname{ad} x$ đưa $x \mapsto 0$ và $y \mapsto y$, tức là $b = 0$, $d = 1$. Còn $\operatorname{ad} y$ đưa $x \mapsto -y$ và $y \mapsto 0$, tức là $b = -1$, $d = 0$. Vậy phép suy dẫn với các tham số $b, d$ là $d \operatorname{ad} x - b \operatorname{ad} y$, và mọi phép suy dẫn là trong.
:::

::: solution exr:lalg-gl-split
1. Viết $\pi(x) = x - \tfrac{1}{n}(\operatorname{tr} x) I$, ma trận này có vết $0$. Ánh xạ $\Phi(x) = (\pi(x), \operatorname{tr} x)$ tuyến tính, và $(y, c) \mapsto y + \tfrac{c}{n} I$ là một ánh xạ ngược. Vì $I$ nằm trong tâm, $[\pi(x), \pi(x')] = [x, x']$. Vì $[x, x']$ có vết $0$, $\pi[x, x'] = [x, x']$ và $\operatorname{tr}[x, x'] = 0$. Vậy $\Phi[x, x'] = ([x, x'], 0) = ([\pi x, \pi x'], [\operatorname{tr} x, \operatorname{tr} x'])$, là móc trong $\mathfrak{sl}_n \times k$.
2. Theo @prop:lalg-derived-gl, đúng trên mọi trường, $[\mathfrak{gl}_2, \mathfrak{gl}_2] = \mathfrak{sl}_2$ có số chiều $3$. Trong $\mathfrak{sl}_2 \times k$ móc là $([y, y'], 0)$, nên đại số dẫn xuất là $[\mathfrak{sl}_2, \mathfrak{sl}_2] \times 0 = kh \times 0$ theo @exr:lalg-derived-gl. Nó có số chiều $1$. Một đẳng cấu giữ số chiều của đại số dẫn xuất, nên hai đại số không đẳng cấu. Ánh xạ của phần 1 không xác định ở đây, vì $n = 2 = 0$ trong $k$.
:::

::: solution exr:lalg-sl2-simple
1. Theo @eq:lalg-sl2-table, $[h, e] = 2e$, $[h, h] = 0$ và $[h, f] = -2f$. Các giá trị $2$, $0$, $-2$ khác nhau khi $2 \ne 0$, vì $2 - (-2) = 4$.
2. $[h, x] = 2ae - 2cf$ và $[h, [h, x]] = 4ae + 4cf$. Cả hai nằm trong $I$. Khi đó $[h, [h, x]] + 2[h, x] = 8ae$ và $[h, [h, x]] - 2[h, x] = 8cf$ nằm trong $I$. Vì $8 \ne 0$, $ae \in I$ và $cf \in I$, và do đó $bh = x - ae - cf \in I$.
3. Nếu $x \ne 0$, một trong các số $a$, $b$, $c$ khác $0$, nên một trong các phần tử $e$, $h$, $f$ nằm trong $I$. Nếu $e \in I$, thì $h = [e, f] \in I$ và $f = -\tfrac12 [h, f] \in I$. Nếu $f \in I$, thì $h = [e, f] \in I$ và $e = \tfrac12 [h, e] \in I$. Nếu $h \in I$, thì $e = \tfrac12 [h, e]$ và $f = -\tfrac12 [h, f]$ nằm trong $I$. Trong mỗi trường hợp $I = \mathfrak{sl}_2$. Vì $\mathfrak{sl}_2$ không abel, nó là đơn.
4. Trong đặc số $2$, $[e, f] = h$, $[e, h] = -[h, e] = -2e = 0$ và $[f, h] = 2f = 0$. Đây là các móc $[x, y] = z$, $[x, z] = 0$, $[y, z] = 0$ của @def:lalg-heisenberg.
:::

::: solution exr:lalg-so4
1. Ánh xạ $(a, b, M) \mapsto aM - Mb$ tuyến tính theo $(a, b)$ và theo $M$. Với $(a, b)$ và $(a', b')$,
$$ \rho(a, b)\rho(a', b')M - \rho(a', b')\rho(a, b)M = (aa' - a'a)M - M(bb' - b'b) , $$
vì các số hạng $aMb'$ và $a'Mb$ triệt tiêu. Đây là $\rho([a, a'], [b, b'])M$, và $([a, a'], [b, b'])$ là móc trong $\mathfrak{sl}_2 \times \mathfrak{sl}_2$.
2. $\beta$ song tuyến tính, và đối xứng vì $\operatorname{tr}(MN) = \operatorname{tr}(NM)$. Nếu $M$ có các trị riêng $\lambda$ và $\mu$, thì $\beta(M, M) = (\lambda + \mu)^2 - \lambda^2 - \mu^2 = 2\lambda\mu = 2 \det M$. Trong cơ sở $E_{11}, E_{12}, E_{21}, E_{22}$, các giá trị khác không duy nhất trên các cặp vectơ cơ sở là $\beta(E_{11}, E_{22}) = \beta(E_{22}, E_{11}) = 1$ và $\beta(E_{12}, E_{21}) = \beta(E_{21}, E_{12}) = -1$. Ma trận này có định thức $1$, nên $\beta$ không suy biến.
3. $\operatorname{tr}(M \operatorname{adj} N) = \operatorname{tr} M \operatorname{tr} N - \operatorname{tr}(MN) = \beta(M, N)$. Vậy
$$ \beta(aM - Mb, M) = \operatorname{tr}(aM \operatorname{adj} M) - \operatorname{tr}(b (\operatorname{adj} M) M) = (\det M)(\operatorname{tr} a - \operatorname{tr} b) = 0 . $$
4. Đặt $x = \rho(a, b)$, và khai triển $\beta(x(M + N), M + N) = 0$ bằng phần 3. Các số hạng chỉ chứa $M$ hoặc chỉ chứa $N$ triệt tiêu, nên $\beta(xM, N) + \beta(xN, M) = 0$. Do tính đối xứng đây là điều kiện của @def:lalg-classical, nên $x \in \mathfrak{so}(W, \beta)$. Nếu $\rho(a, b) = 0$, thì $M = I$ cho $a = b$, và khi đó $aM = Ma$ với mọi $M$. Theo @prop:lalg-derived-gl, $a$ là một ma trận vô hướng, và $\operatorname{tr} a = 0$ cho $a = 0$. Vậy $\rho$ là đơn ánh. Cả hai đại số có số chiều $6$, theo @prop:lalg-classical-dimensions, nên $\rho$ là một đẳng cấu. Trên $\mathbb{C}$ đại số của một dạng đối xứng không suy biến trên một không gian có số chiều $4$ là một bản sao của $\mathfrak{so}_4$, theo nhận xét về các ma trận tương đẳng trong Mục 1.3.
:::

::: solution exr:lalg-heisenberg-der
Viết $Dx = a_1 x + a_2 y + a_3 z$, $Dy = b_1 x + b_2 y + b_3 z$ và $Dz = c_1 x + c_2 y + c_3 z$. Với cặp $(x, y)$, $Dz = [Dx, y] + [x, Dy] = a_1 z + b_2 z$, vì $z$ nằm trong tâm. Vậy $Dz = (a_1 + b_2) z$. Với các cặp $(x, z)$ và $(y, z)$ cả hai vế bằng $0$, vì $[x, z] = [y, z] = 0$ và $Dz \in kz$. Vậy các phép suy dẫn là các ánh xạ với $a_1, a_2, a_3, b_1, b_2, b_3$ tự do và $Dz = (a_1 + b_2) z$. Đây là một không gian có số chiều $6$, khớp với đầu ra của @alg:lalg-derivations.

Với $u = \alpha x + \beta y + \gamma z$, $\operatorname{ad} u$ đưa $x \mapsto -\beta z$, $y \mapsto \alpha z$ và $z \mapsto 0$. Vậy các phép suy dẫn trong là các ánh xạ với $a_1 = a_2 = b_1 = b_2 = 0$, một không gian có số chiều $2$.

Mọi phép suy dẫn ánh xạ $kz$ vào chính nó, nên nó cảm sinh một ánh xạ tuyến tính $\bar D$ của $L/kz$, với $\bar D \bar x = a_1 \bar x + a_2 \bar y$ và $\bar D \bar y = b_1 \bar x + b_2 \bar y$. Bốn phần tử $a_1, a_2, b_1, b_2$ tự do, nên mọi ma trận trong $\mathfrak{gl}_2$ xuất hiện. Hạt nhân là tập các phép suy dẫn với $a_1 = a_2 = b_1 = b_2 = 0$, chính là không gian các phép suy dẫn trong.
:::

::: solution exr:lalg-so3-sl2r
1. Với $y \in L$, $\operatorname{ad} \phi(x)(\phi y) = [\phi x, \phi y] = \phi[x, y]$. Vậy $\operatorname{ad} \phi(x) = \phi \circ \operatorname{ad} x \circ \phi^{-1}$. Các ánh xạ đồng dạng có cùng đa thức đặc trưng và cùng các trị riêng.
2. $[h, e] = 2e$ với $e \ne 0$.
3. Theo @prop:lalg-so3-cross và phần 1, chỉ cần làm việc trong $\mathbb{R}^3$ với tích có hướng, ở đó $\operatorname{ad} \mathbf{v}$ là $\mathbf{w} \mapsto \mathbf{v} \times \mathbf{w}$. Giả sử $\mathbf{v} \times \mathbf{w} = \lambda \mathbf{w}$ với $\lambda$ thực và $\mathbf{w} \ne \mathbf{0}$. Lấy tích vô hướng với $\mathbf{w}$: $\lambda\, \mathbf{w} \cdot \mathbf{w} = (\mathbf{v} \times \mathbf{w}) \cdot \mathbf{w} = 0$. Vì $\mathbf{w} \cdot \mathbf{w} > 0$, $\lambda = 0$.

Một đẳng cấu $\phi : \mathfrak{sl}_2(\mathbb{R}) \to \mathfrak{so}_3$ sẽ cho một phần tử $\phi(h)$ mà $\operatorname{ad}$ của nó có trị riêng thực $2$, theo phần 1 và phần 2. Phần 3 loại trừ điều này.
:::

::: solution exr:lalg-dim-three
Trước hết danh sách không có đại số nào lặp lại. Các đại số dẫn xuất có số chiều $0$ với mục 1, $1$ với các mục 2 và 3, $2$ với các mục 4 và 5, và $3$ với mục 6. Trong mục 2 đại số dẫn xuất $kz$ nằm trong tâm, còn trong mục 3 nó là $ky$ với $[x, y] = y \ne 0$. Các mục 4 và 5 được so sánh ở cuối trường hợp $\dim L' = 2$. Mỗi mục là một đại số Lie theo @prop:lalg-jacobi-basis, với một phép thử trên $x, y, z$. Với mục 4 phép thử này là $[x, 0] + [y, -y - z] + [z, y] = 0$, và mục 5 cũng vậy với $az$ thay cho $y + z$.

Trường hợp $\dim L' = 0$. Khi đó $L$ là abel.

Trường hợp $\dim L' = 1$, với $L' = \mathbb{C} w$. Mọi móc là một bội của $w$. Trước hết giả sử $w$ nằm trong tâm. Chọn $u, v$ với $[u, v] = w$. Nếu $w = \alpha u + \beta v$, thì $0 = [u, w] = \beta w$ và $0 = [v, w] = -\alpha w$, nên $w = 0$, điều này sai. Vậy $u, v, w$ là một cơ sở có các móc của đại số Heisenberg. Tiếp theo giả sử $w$ không nằm trong tâm, và chọn $x$ với $[x, w] \ne 0$. Khi đó $[x, w] = cw$ với $c \ne 0$, và sau khi nhân $x$ với một hằng số, $[x, w] = w$. Ánh xạ $\operatorname{ad} x$ có ảnh $\mathbb{C} w$, nên hạt nhân của nó là một mặt phẳng qua $x$. Chọn $z_0$ trong đó với $x, z_0$ độc lập, và viết $[w, z_0] = \gamma w$. Khi đó $z = z_0 + \gamma x$ có $[x, z] = 0$ và $[w, z] = \gamma w - \gamma w = 0$. Các vectơ $x, w, z$ tạo thành một cơ sở, vì $w$ không nằm trong hạt nhân của $\operatorname{ad} x$. Vậy $z$ nằm trong tâm, và $x, w, z$ có các móc của $L_2 \times \mathbb{C}$.

Trường hợp $\dim L' = 2$. Trước hết, $L'$ là abel. Mỗi phần tử của $L'$ là một tổng các móc, và $\operatorname{tr} \operatorname{ad}[u, v] = \operatorname{tr}[\operatorname{ad} u, \operatorname{ad} v] = 0$, nên $\operatorname{ad} u$ có vết $0$ với $u \in L'$. Nếu $L'$ không abel, theo @prop:lalg-dim-two nó có một cơ sở $y, z$ với $[y, z] = z$. Ánh xạ $\operatorname{ad} y$ đưa $L$ vào $L'$, nên vết của nó là vết của thu hẹp của nó lên $L'$, thu hẹp này đưa $y \mapsto 0$ và $z \mapsto z$. Vết ấy là $1 \ne 0$, mâu thuẫn.

Bây giờ chọn $x \notin L'$, nên $L = \mathbb{C} x \oplus L'$. Vì $L'$ là abel, $L' = [L, L] = [x, L']$. Vậy thu hẹp $A$ của $\operatorname{ad} x$ lên $L'$ ánh xạ $L'$ lên $L'$ và khả nghịch. Nếu $A$ không chéo hóa được, nó có một cơ sở Jordan $y, z$ với $Ay = \lambda y$ và $Az = y + \lambda z$, trong đó $\lambda \ne 0$. Thay $x$ bằng $\lambda^{-1} x$ và $y$ bằng $\lambda^{-1} y$. Điều này cho mục 4. Nếu $A$ chéo hóa được với các trị riêng $\lambda$ và $\mu$, cả hai khác không, thay $x$ bằng $\lambda^{-1} x$. Điều này cho mục 5 với $a = \mu/\lambda$. Đổi vai trò của $\lambda$ và $\mu$ cho $1/a$.

Để so sánh, cho $\phi : L \to M$ là một đẳng cấu giữa hai đại số như vậy. Nó ánh xạ $L'$ lên $M'$, và $\phi(x) = cx_M + m$ với $c \ne 0$ và $m \in M'$. Vì $M'$ là abel, $\operatorname{ad} \phi(x)$ thu hẹp lên $M'$ bằng $c$ lần thu hẹp của $\operatorname{ad} x_M$. Vậy $A_L$ đồng dạng với $c A_M$. Một khối Jordan không đồng dạng với một ma trận chéo, nên mục 4 khác với mọi $L_a$. Còn $\operatorname{diag}(1, a)$ đồng dạng với $c \operatorname{diag}(1, b)$ khi và chỉ khi $\{1, a\} = \{c, cb\}$, tức là khi $b = a$ hoặc $b = 1/a$.

Trường hợp $\dim L' = 3$, nên $L' = L$. Nếu $z \ne 0$ nằm trong tâm, $L/\mathbb{C} z$ sẽ là một đại số Lie có số chiều $2$ bằng đại số dẫn xuất của chính nó. Điều này không thể xảy ra, vì trong số chiều $2$ mọi móc là một bội của một móc. Vậy $Z(L) = 0$, và mọi $\operatorname{ad} x$ với $x \ne 0$ khác không. Mọi $\operatorname{ad} x$ có vết $0$, như trong trường hợp trước, và $\operatorname{ad} x(x) = 0$. Vậy các trị riêng của nó là $0$, $\lambda$, $-\lambda$ với một $\lambda \in \mathbb{C}$ nào đó.

Giả sử một $x$ nào đó có $\lambda \ne 0$. Sau khi nhân với một hằng số, $\lambda = 2$. Cho $y$ và $z$ là các vectơ riêng ứng với $2$ và $-2$. Khi đó $x, y, z$ là một cơ sở, và hạt nhân của $\operatorname{ad} x$ là $\mathbb{C} x$. Theo @eq:lalg-jacobi-leibniz, $[x, [y, z]] = [2y, z] + [y, -2z] = 0$, nên $[y, z] = cx$. Nếu $c = 0$, thì $L' = \mathbb{C} y + \mathbb{C} z$, điều này sai. Đặt $e = c^{-1} y$, $h = x$ và $f = z$. Khi đó $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$, nên $L \cong \mathfrak{sl}_2$.

Ngược lại giả sử $\lambda = 0$ với mọi $x$. Khi đó mọi $\operatorname{ad} x$ lũy linh. Lấy $x \ne 0$. Nếu $\operatorname{ad} x$ có hạng $2$, hạt nhân của nó là $\mathbb{C} x$, và nó là một khối Jordan cỡ $3$. Khi đó ảnh của $(\operatorname{ad} x)^2$ là hạt nhân $\mathbb{C} x$ của nó. Vậy một $v$ nào đó có $[x, [x, v]] = x$. Đặt $w = [x, v]$: khi đó $[w, x] = -x$, và $\operatorname{ad} w$ có trị riêng $-1$, mâu thuẫn. Nếu $\operatorname{ad} x$ có hạng $1$, ảnh của nó là một đường thẳng $\mathbb{C} u$ với $u = [x, v]$. Nếu $u = dx$, thì $\operatorname{ad} v$ có trị riêng $-d \ne 0$ trên $x$, mâu thuẫn. Nếu không thì $[x, u] = 0$, vì một ánh xạ lũy linh có hạng $1$ triệt tiêu ảnh của nó. Khi đó $x, u, v$ là một cơ sở. Viết $[u, v] = \alpha x + \beta u + \gamma v$. Ánh xạ $\operatorname{ad} u$ triệt tiêu $x$ và $u$ và đưa $v$ đến $[u, v]$, nên vết của nó là $\gamma$, và $\gamma = 0$. Bây giờ mọi móc nằm trong không gian sinh bởi $u$ và $x$, nên $\dim L' \le 2$, mâu thuẫn.
:::

::: solution exr:lalg-su2
1. Từ chuỗi của @def:matrix-exponential, $(e^{tx})^{*} = e^{tx^{*}} = e^{-tx} = (e^{tx})^{-1}$. Theo @prop:lalg-det-exp, $\det e^{tx} = e^{t \operatorname{tr} x} = 1$. Vậy $e^{tx} \in SU(2)$. Các điều kiện tuyến tính trên các số thực, nên $\mathfrak{su}_2$ là một không gian thực. Nó đóng với móc: $[x, y]^{*} = [y^{*}, x^{*}] = [-y, -x] = -[x, y]$, và $\operatorname{tr}[x, y] = 0$. Một ma trận trong $\mathfrak{su}_2$ có các hàng $(ia, b + ic)$ và $(-b + ic, -ia)$ với $a, b, c$ thực, nên số chiều là $3$.
2. $\sigma_1 \sigma_2 = i\sigma_3$ và $\sigma_2 \sigma_1 = -i\sigma_3$, nên $[\sigma_1, \sigma_2] = 2i\sigma_3$. Tương tự $[\sigma_2, \sigma_3] = 2i\sigma_1$ và $[\sigma_3, \sigma_1] = 2i\sigma_2$. Khi đó $[u_1, u_2] = (-\tfrac{i}{2})^2 \cdot 2i\sigma_3 = -\tfrac{i}{2}\sigma_3 = u_3$, và hai quy tắc còn lại suy ra theo cùng cách.
3. $u_1$ có các hàng $(0, -\tfrac{i}{2})$ và $(-\tfrac{i}{2}, 0)$. $u_2$ có các hàng $(0, -\tfrac12)$ và $(\tfrac12, 0)$. $u_3 = \operatorname{diag}(-\tfrac{i}{2}, \tfrac{i}{2})$. Đây là các trường hợp $c = -\tfrac12$, $b = -\tfrac12$ và $a = -\tfrac12$ của phần 1, nên chúng tạo thành một cơ sở. Ánh xạ tuyến tính với $u_k \mapsto L_k$ giữ các móc $[L_1, L_2] = L_3$, $[L_2, L_3] = L_1$ và $[L_3, L_1] = L_2$, nên nó là một đẳng cấu lên $\mathfrak{so}_3$.
4. $-I$ là ma trận unita với $\det(-I) = 1$, và nó giao hoán với mọi ma trận. Cho $g \in SO(3)$ nằm trong tâm. Nó giao hoán với $R_1 = \operatorname{diag}(1, -1, -1)$, nên nó ánh xạ không gian riêng $\mathbb{R} \mathbf{e}_1$ của $R_1$ vào chính nó. Với $\operatorname{diag}(-1, 1, -1)$ và $\operatorname{diag}(-1, -1, 1)$ điều tương tự đúng cho $\mathbf{e}_2$ và $\mathbf{e}_3$. Vậy $g = \operatorname{diag}(d_1, d_2, d_3)$ với $d_i = \pm 1$. Ma trận $P$ với $P\mathbf{e}_1 = \mathbf{e}_2$, $P\mathbf{e}_2 = \mathbf{e}_3$, $P\mathbf{e}_3 = \mathbf{e}_1$ nằm trong $SO(3)$. Khi đó $gP\mathbf{e}_1 = d_2 \mathbf{e}_2$ và $Pg\mathbf{e}_1 = d_1 \mathbf{e}_2$, nên $d_1 = d_2$, và tương tự $d_2 = d_3$. Vì $\det(-I) = -1$ với các ma trận $3 \times 3$, $g = I$. Một đẳng cấu nhóm ánh xạ tâm lên tâm, nhưng tâm của $SU(2)$ có ít nhất hai phần tử $\pm I$, còn tâm của $SO(3)$ chỉ có một.
:::

::: solution exr:lalg-sl3-compute
Trong $64$ cặp có thứ tự, $42$ cặp có móc khác không. Các cặp còn lại là $8$ cặp $(u, u)$, các cặp $(h_1, h_2)$ và $(h_2, h_1)$, và $12$ cặp có thứ tự gồm các đơn vị như $[E_{12}, E_{13}] = 0$. Có $44$ hằng số khác không. Mỗi móc khác không có một hằng số khác không, trừ $[E_{13}, E_{31}] = h_1 + h_2$ và $[E_{31}, E_{13}] = -h_1 - h_2$, có hai hằng số. Các giá trị khác không là $1$, $-1$, $2$ và $-2$. Chẳng hạn $[h_1, E_{12}] = 2E_{12}$, $[h_1, E_{13}] = E_{13}$ và $[E_{12}, E_{21}] = h_1$. Khi đó @alg:lalg-jacobi thử cả $512$ bộ ba có thứ tự và không tìm thấy bộ ba nào sai. Phép kiểm thử `TestSL3Jacobi` trong `examples/A9/brackets` kiểm tra các số đếm này.
:::

::: solution exr:lalg-cross-lean
```lean
import Mathlib

open Matrix

example (u v w : Fin 3 → ℝ) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 := by
  exact jacobi_cross u v w
```

Hạng tử `jacobi_cross u v w` là @eq:lalg-cross-jacobi trong Mathlib.
:::
