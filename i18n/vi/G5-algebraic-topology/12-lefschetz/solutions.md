---
title: "Lời giải"
source: content/G5-algebraic-topology/12-lefschetz/solutions.md
source_hash: "07a96173"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lef-examples
1. $z^{-2} = z$ nghĩa là $z^3 = 1$, nên có $3$ điểm bất động, và $1 - d = 1 - (-2) = 3$.
2. Cho $\sigma \colon S^2 \setminus \{ N \} \to \mathbb{R}^2$ là phép chiếu nổi, và $c \neq 0$. Đặt $f(x) = \sigma^{-1}(\sigma(x) + c)$ và $f(N) = N$. Ánh xạ này liên tục, đồng luân với ánh xạ đồng nhất qua cùng các ánh xạ với $s c$, và $N$ là điểm bất động duy nhất của nó.
3. Trên $W$, ma trận là $\begin{pmatrix} 1 & 0 \\ 1 & 2 \end{pmatrix}$, có vết $3$. Trên $V / W$, $e_3 \mapsto e_1 + e_3 \equiv e_3$, có vết $1$. Vậy $\operatorname{tr} \varphi = 4 = 1 + 2 + 1$.
:::

::: answer chk:lef-number
1. Trên $H_1 \cong \mathbb{Z}^2$, ma trận là $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$, có vết $2$, và $H_0$ cho $1$. Vậy $L(f) = 1 - 2 = -1$.
2. Với $n = 1$, @eq:lef-sphere thành $L(f) = 1 + (-1) \deg f$.
3. $X$ có đồng điều của một điểm, và mỗi $f_*$ là ánh xạ đồng nhất trên $H_0(X; \mathbb{Q}) \cong \mathbb{Q}$. Vậy $L(f) = 1$.
:::

::: answer chk:lef-simplicial-approximation
1. Trong tứ diện, $\operatorname{St} v$ là mặt cầu bỏ đi tam giác đóng đối diện với $v$. Trong phép chia, sao của $v$ là lục giác mở tạo bởi $6$ tam giác nhỏ tại $v$, hai tam giác trong mỗi tam giác thuộc $3$ tam giác tại $v$.
2. Không: một ánh xạ đơn hình biến đỉnh thành đỉnh. Ánh xạ $g(0) = g(1) = 0$ là một xấp xỉ, vì trung điểm có $x_0 = \frac{1}{2} > 0$ và nằm trong $\operatorname{St} 0$.
3. Ảnh là một hợp hữu hạn các đơn hình đóng của $\mathcal{S}^n$ có số chiều nhiều nhất $k < n$. Nó không chứa điểm nào nằm bên trong một đơn hình $n$ chiều.
:::

::: answer chk:lef-theorem
1. Một phép quay một góc không phải bội của $2 \pi$ không có điểm bất động. Nó đồng luân với ánh xạ đồng nhất, nên $L = 1 - 1 = 0$.
2. Co đường tròn $a$ về điểm gốc rồi quay đường tròn $b$ nửa vòng. Các điểm của $b$ di chuyển, và phần còn lại đi tới điểm xuyên tâm đối của điểm gốc trong $b$. Trên $H_1$, ánh xạ gửi $a \mapsto 0$ và $b \mapsto b$, nên $L = 1 - 1 = 0$.
3. Các ánh xạ có bậc $1 = (-1)^{3+1}$. Ánh xạ xuyên tâm của $S^3$ có bậc $1$ và không có điểm bất động.
:::

::: answer chk:lef-tori
1. $\det(I + I) = 4$. Các điểm bất động thỏa $2 x \in \mathbb{Z}^2$: đó là $(0, 0)$, $(\frac{1}{2}, 0)$, $(0, \frac{1}{2})$ và $(\frac{1}{2}, \frac{1}{2})$.
2. $I - A = \begin{pmatrix} 0 & -1 \\ 0 & 0 \end{pmatrix}$ có định thức $0$. Điểm $(x, y)$ là bất động khi $(x + y, y) - (x, y) \in \mathbb{Z}^2$, tức là $y \in \mathbb{Z}$. Vậy các điểm bất động tạo thành đường tròn $y = 0$.
3. $(1 - a)(1 - d) - b c = 1 - (a + d) + (a d - b c)$. Với $A^2$, giá trị này là $1 - 7 + 1 = -5$.
:::

::: answer chk:lef-euler
1. Chỉ mặt xuyến. Mặt $M_g$ có $\chi = 2 - 2 g$, bằng $0$ chỉ khi $g = 1$, và mặt xuyến có các dòng $x + t c$.
2. Nhóm này có cấp $4 > 2$, nên phần 3 của @prop:lef-free-action loại trừ nó.
3. $\chi(X) = 3 \chi(X / G)$ theo phần 2 của @prop:lef-free-action.
:::

## Bài tập

::: solution exr:lef-sphere-identity
1. $H_0$ và $H_n$ là $\mathbb{Q}$ và ánh xạ đồng nhất tác động bằng $1$, nên $L(\mathrm{id}) = 1 + (-1)^n = \chi(S^n)$.
2. Theo @prop:cell-rpn, $H_k(\mathbb{R}P^n; \mathbb{Q})$ là $\mathbb{Q}$ với $k = 0$, và với $k = n$ khi $n$ lẻ. Vậy $L(\mathrm{id})$ bằng $1$ khi $n$ chẵn và bằng $0$ khi $n$ lẻ. Với $\mathbb{C}P^n$, $L(\mathrm{id}) = n + 1$ theo @prop:cell-cpn.
3. Định lý chỉ nói rằng $L(f) \neq 0$ buộc phải có một điểm bất động. Khi $L(f) = 0$, nó không nói gì.
:::

::: solution exr:lef-antipodal
1. $\deg a = (-1)^{n+1}$, nên $L(a) = 1 + (-1)^n (-1)^{n+1} = 0$ với mọi $n$.
2. Với $n$ lẻ, xem $S^n \subseteq \mathbb{C}^{(n+1)/2}$ và đặt $h_t(z) = e^{i \pi t} z$. Khi đó $L(a) = L(\mathrm{id}) = 1 + (-1)^n = 0$, như ở phần 1.
3. $\deg r = -1$, nên $L(r) = 1 - (-1)^n$: bằng $0$ khi $n$ chẵn và bằng $2$ khi $n$ lẻ. Các điểm bất động là các điểm có tọa độ đó bằng $0$, một mặt cầu $S^{n-1}$.
:::

::: solution exr:lef-power-map
1. Với một đỉnh tại $1$ và một cạnh, $f_d$ là ánh xạ tế bào, với $f_0 = (1)$ và $f_1 = (d)$. Vậy $L(f_d) = 1 - d$.
2. Đặt các đỉnh tại các căn bậc $(d-1)$ của đơn vị, là các điểm mà $f_d$ giữ cố định. Một cạnh có góc $\frac{1}{d - 1}$ vòng được biến thành một cung $\frac{d}{d - 1} = 1 + \frac{1}{d - 1}$ vòng tính từ đầu mút thứ nhất của nó. Vậy $f_1(e_j) = e_j + \sum_i e_i$, với các phần tử trên đường chéo bằng $2$. Khi đó $L(f_d) = (d - 1) - 2(d - 1) = 1 - d$.
3. Một ánh xạ đồng luân với $f_d$ có $L = 1 - d \neq 0$.
:::

::: solution exr:lef-stars
1. $\operatorname{St} 0 = \{ x : x_0 > 0 \}$ là tam giác đóng bỏ đi cạnh đóng $\{ 1, 2 \}$. Giao là tập nơi cả ba tọa độ đều dương, tức là tam giác mở.
2. Ảnh của các đơn hình là $\{ 0, 1 \}$, $\{ 0 \}$, $\{ 0, 1 \}$, $\{ 0, 1 \}$ và các đỉnh, tất cả đều là đơn hình. Ảnh của $|g|$ là cạnh đóng $|\{ 0, 1 \}|$.
3. $|f|(x_0, x_1, x_2) = (x_2, x_0, x_1)$, bằng $x$ chỉ tại trọng tâm $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$.
:::

::: solution exr:lef-rp2
1. $S^2$ đơn liên, nên $f p \colon S^2 \to \mathbb{R}P^2$ nâng được qua phép phủ $p$, theo tiêu chuẩn nâng của Chương 4.
2. Nếu $\tilde{f}(x) = \pm x$ thì $f(p(x)) = p(\tilde{f}(x)) = p(x)$.
3. Đa thức đặc trưng có bậc $3$ và hệ số thực, nên nó có một nghiệm thực, với một vectơ riêng thực $v$. Đường thẳng của $v$ được ánh xạ cảm sinh giữ cố định.
:::

::: solution exr:lef-torus-matrix
1. $\det \begin{pmatrix} 0 & -2 \\ -3 & -3 \end{pmatrix} = -6$, nên $L(f_A) = -6$.
2. $(A - I)(x, y) = (2 y, 3 x + 3 y)$ phải là vectơ nguyên. Vậy $y \in \{ 0, \frac{1}{2} \}$ và $x + y \in \frac{1}{3} \mathbb{Z}$. $6$ điểm là $(0, 0)$, $(\frac{1}{3}, 0)$, $(\frac{2}{3}, 0)$, $(\frac{1}{6}, \frac{1}{2})$, $(\frac{1}{2}, \frac{1}{2})$, $(\frac{5}{6}, \frac{1}{2})$.
3. $\operatorname{tr} A^2 = 29$ và $\det A^2 = 4$, nên $L(f_A^2) = 1 - 29 + 4 = -24$, và $f_A^2$ có $24$ điểm bất động.
:::

::: solution exr:lef-free-z3
1. $3 > 2$.
2. $\chi(S^{2n}) = 2$ sẽ bằng $3 \chi(X / G)$, điều không thể xảy ra với một số nguyên $\chi(X / G)$.
3. Trên $S^1$, dùng phép quay một phần ba vòng, và trên $S^3$ dùng ánh xạ $(z_1, z_2) \mapsto (\zeta z_1, \zeta z_2)$ với $\zeta = e^{2 \pi i / 3}$. Cả hai đều đồng luân với ánh xạ đồng nhất, nên $L(g) = 1 - 1 = 0$ trong cả hai trường hợp.
:::

::: solution exr:lef-contractible
1. $L(f) = 1$ theo phần 3 của @prop:lef-homotopy-invariance.
2. Nếu $f = h g$ với $g \colon X \to C$ và $C$ co rút được thì $g = \mathrm{id}_C \circ g$ đồng luân với một ánh xạ hằng, và $f$ cũng vậy. Dùng phần 1.
3. Nếu $f$ bỏ sót $y$ thì nó phân tích qua $S^n \setminus \{ y \} \cong \mathbb{R}^n$, một không gian co rút được.
:::

::: solution exr:lef-klein
1. Theo @prop:shom-klein, $H_1(K) \cong \mathbb{Z} \oplus \mathbb{Z}/2$ và $H_2(K) = 0$. Vậy $L(f) = 1 - t$.
2. Viết $K = \mathbb{R}^2 / G$ với nhóm $G$ gồm các ánh xạ $(x, y) \mapsto ((-1)^n x + m, y + n)$. Ánh xạ $s(x, y) = (x + \frac{1}{2}, y)$ thỏa $s g s^{-1} \in G$ với $g \in G$, nên nó cảm sinh một ánh xạ của $K$. Một điểm bất động cần $g(x, y) = (x + \frac{1}{2}, y)$ với một $g \in G$ nào đó, nên $n = 0$ và $m = \frac{1}{2}$, điều không thể. Vòng $b$ đi tới một vòng thuộc lớp $b - a$, nên $t = 1$ và $L = 0$.
3. $L(f) = L(\mathrm{id}) = \chi(K) = 0$. Các ánh xạ $(x, y) \mapsto (x, y + c)$ giao hoán với $G$ với mọi $c$, nên chúng cảm sinh một phép đồng luân từ ánh xạ đồng nhất tới ánh xạ với $c = \frac{1}{2}$. Ánh xạ đó không có điểm bất động, vì một điểm bất động sẽ cần $n = \frac{1}{2}$.
:::

::: solution exr:lef-surface-maps
1. Các nhóm hữu tỉ là $H_0 \cong \mathbb{Q}$, $H_1 \cong \mathbb{Q}^{2g}$ và $H_2 \cong \mathbb{Q}$, và $f_*$ là ánh xạ đồng nhất trên $H_0$, vì $M_g$ liên thông đường. Vậy $L(f) = 1 - \operatorname{tr} B + d$.
2. Phép quay bảo toàn định hướng của $\mathbb{R}^3$ và gửi pháp tuyến hướng ra ngoài của $M_g$ tại mỗi điểm tới pháp tuyến hướng ra ngoài tại ảnh, nên nó bảo toàn định hướng của $M_g$ và $d = 1$. Với $B = -I$, ta có $\operatorname{tr} B = -2g$ và $L(f) = 2g + 2$. Đây là số điểm bất động, là các điểm của $M_g$ nằm trên đường thẳng. Gần mỗi điểm đó, $f$ quay mặt phẳng tiếp xúc một góc $\pi$, và mỗi điểm được đếm với chỉ số $1$.
3. Khi đó $L(f) = 2 - 2g \neq 0$, và @thm:lef-lefschetz áp dụng được, vì $M_g$ là một phức CW hữu hạn.
:::

::: solution exr:lef-degree-square
1. Đỉnh $k$ của $\operatorname{Sd} \mathcal{S}$ có sao gồm các góc giữa $\frac{k-1}{6}$ và $\frac{k+1}{6}$. Ánh xạ $z \mapsto z^{-2}$ biến nó lên cung giữa $-\frac{k+1}{3}$ và $-\frac{k-1}{3}$, là sao của đỉnh $-k$ theo modulo $3$.
2. Mỗi cạnh của $\mathcal{S}$ được phủ bởi hai cạnh ngược định hướng, nên $p = 0$, $q = 2$ và $\deg = -2$.
3. Sao của một đỉnh của $\operatorname{Sd}^r \mathcal{S}$ tại góc $\frac{k}{3 \cdot 2^r}$ được biến thành cung có nửa bề rộng $\frac{1}{2^r}$ quanh $\frac{k}{2^r}$. Cung này nằm trong sao của một đỉnh $\frac{j}{3}$ khi $|\frac{k}{2^r} - \frac{j}{3}| \le \frac{1}{3} - \frac{1}{2^r}$. Với $r = 1$, cung là cả đường tròn bỏ đi một điểm. Với $r = 2$ và $k = 2$, tâm $\frac{1}{2}$ có khoảng cách $\frac{1}{6} > \frac{1}{12}$ tới mỗi đỉnh. Với $r = 3$, mọi điểm nằm trong khoảng $\frac{1}{6} \le \frac{5}{24}$ của một đỉnh, nên một đỉnh gần nhất là dùng được.
:::

::: solution exr:lef-hopf-trace-proof
1. Các vectơ độc lập, và có $\dim Z_k + \dim B_{k-1} = \dim C_k$ vectơ như vậy. Ánh xạ $\varphi_k$ bảo toàn $B_k$ và $Z_k$, nên ma trận của nó là tam giác trên theo khối. Các khối đường chéo là $\varphi_k|_{B_k}$, $\varphi_*$ trên $Z_k / B_k = H_k(C)$, và ánh xạ trên $C_k / Z_k$, ánh xạ mà $\partial$ liên hợp với $\varphi_{k-1}|_{B_{k-1}}$. Tổng triệt tiêu dần như trong chứng minh của @lem:lef-chain-trace.
2. Các ma trận của $f_k \otimes \mathbb{Z}/p$ là các ma trận của $f_k$ theo modulo $p$. Theo phần 1 trên $\mathbb{Z}/p$, tổng các vết trên $H_k(X; \mathbb{Z}/p)$ là $\sum_k (-1)^k \operatorname{tr} f_k$ theo modulo $p$, và giá trị này là $L(f)$ theo @thm:lef-hopf-trace.
3. Tổng là $1 - 1 + 1 = 1 = L(\mathrm{id})$.
:::

::: solution exr:lef-approximation-proof
1. $|\mathcal{K}| \subseteq \mathbb{R}^{m+1}$, và $x_v$ là một tọa độ. Bao đóng của một đơn hình mở là đơn hình đóng, và $\operatorname{St} v$ là một hợp hữu hạn các đơn hình mở.
2. Các sao mở của $\mathcal{L}$ phủ $|\mathcal{L}|$, và chúng mở theo phần 1, nên các nghịch ảnh của chúng lập thành một phủ mở. Không gian $|\mathcal{K}|$ là một không gian mêtric compact, nên @thm:cpt-lebesgue-number cho $\delta$, với mỗi hình cầu $B(x, \delta)$ nằm trong một tập của phủ. Một tập $A$ có đường kính nhỏ hơn $\delta$ và chứa một điểm $a$ thì nằm trong $B(a, \delta)$.
3. Theo @lem:exc-diameter, $\operatorname{mesh} \operatorname{Sd}^r \mathcal{K} \le (\frac{n}{n+1})^r \operatorname{mesh} \mathcal{K}$, và vế phải dần tới $0$. Cùng bổ đề đó áp dụng cho $\operatorname{Sd}^r \mathcal{K}$ cho thấy cỡ lưới không tăng theo $r$.
4. Nếu $x \in \operatorname{St} v$ thì $v$ là một đỉnh của giá của $x$, nên $x$ và $v$ nằm trong cùng một đơn hình đóng, và $|x - v| < \delta$. Vậy $\operatorname{St} v \subseteq B(v, \delta)$, tập này nằm trong một $f^{-1}(\operatorname{St} w)$ nào đó, và ta đặt $g(v) = w$. Khi đó @lem:lef-approximation-close cho thấy $g$ là ánh xạ đơn hình và đồng luân với $f$.
5. Nếu $x_v > 0$ thì $|g|(x) = \sum_u x_u e_{g(u)}$ có tọa độ ít nhất bằng $x_v > 0$ tại $g(v)$.
6. Với $r = 0$, $\operatorname{St} 0 = [0, 1)$ chứa $0$ và $\frac{1}{2}$, với $f(0) = 0 \notin \operatorname{St} 1$ và $f(\frac{1}{2}) = 1 \notin \operatorname{St} 0$. Với $r = 1$, đặt $g(0) = 0$, $g(\frac{1}{2}) = 1$ và $g(1) = 0$. Khi đó $f([0, \frac{1}{2})) = [0, 1)$, $f((0, 1)) = (0, 1]$ và $f((\frac{1}{2}, 1]) = [0, 1)$ nằm trong các sao đúng.
:::

::: solution exr:lef-torus-proof
1. Các tập là $\varnothing$, $\{ 1 \}$, $\{ 2 \}$ và $\{ 1, 2 \}$, cho $1 - a_{11} - a_{22} + \det A$.
2. Tập rỗng cho $1$, các tập một phần tử cho $-(0 + 0 + 1)$, các cặp cho $0 + 0 + 0$, và cả tập cho $-\det A = -1$. Tổng là $-1$, và $\det(I - A) = -1$ khi khai triển theo hàng cuối.
3. Hạt nhân của $A - I$ là một không gian con khác không của $\mathbb{R}^n$. Các điểm của nó là bất động, và một đường thẳng qua $0$ có vô hạn điểm phân biệt theo modulo $\mathbb{Z}^n$.
:::

::: solution exr:lef-periodic-count
1. $\det(I - A^n) = 1 - t_n + 1 = 2 - t_n$ và $t_n = \lambda^n + \lambda^{-n} > 2$. Các số $\lambda^{\pm 1}$ là nghiệm của $x^2 - 3 x + 1$, điều này cho hệ thức truy hồi.
2. $t_n = 2, 3, 7, 18, 47, 123, 322$, nên $N_1, \ldots, N_6 = 1, 5, 16, 45, 121, 320$.
3. Một điểm với $f^n x = x$ có chu kỳ nhỏ nhất $d$ là ước của $n$. Vậy $P_1, \ldots, P_6 = 1, 4, 15, 40, 120, 300$. Các điểm có chu kỳ nhỏ nhất $n$ chia thành các quỹ đạo, mỗi quỹ đạo $n$ điểm.
:::

::: solution exr:lef-lefschetz1926
1. Các điểm $(z, z^d)$ với $z^d = z$, có $|d - 1|$ điểm như vậy.
2. $\det = 1 - d = L(f_d)$.
3. Tại mỗi giao điểm, đồ thị có hệ số góc $3$ và đường chéo có hệ số góc $1$, nên cặp hướng tiếp tuyến có cùng định hướng mỗi lần. Mỗi giao điểm được đếm là $-1$, và tổng $-2$ là số giao $1 - 3$ của phần 2.
:::

::: solution exr:lef-hopf1929
1. Nếu $x$ có giá $s$ thì $|f|(x)$ có giá $f(s)$. Một điểm bất động cho $f(s) = s$.
2. Hợp $r$ với phép quay một góc $\pi$ quanh trục thẳng đứng. Ánh xạ hợp là ánh xạ xuyên tâm, và phép quay đồng luân với ánh xạ đồng nhất.
3. $L(f) = 1 + \deg f = 0$ cho $\deg f = -1 = \deg a$. Theo định lý Hopf, $f \simeq a$, một ánh xạ không có điểm bất động.
:::

::: solution exr:lef-compute
1. `Number` cho $2$, $0$ và $1$, và `HomologyTraces` cũng vậy.
2. Các số đếm là $1, 5, 16, 45, 121, 320, 841, 2205, \ldots$, cho đến $228826125$ với $n = 20$, và `TorusFixed` khớp với $n \le 8$.
3. Có $120$ ma trận như vậy, $60$ ma trận với $\det(I - A) = 1$ và $60$ ma trận với $\det(I - A) = -1$.
:::

::: solution exr:lef-lean-cat
`Matrix.det_fin_two` khai triển định thức, và `simp` tính các phần tử của $I - A$ và phần số học.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic

example : Matrix.det ((1 : Matrix (Fin 2) (Fin 2) ℤ) - !![2, 1; 1, 1]) = -1 := by
  simp [Matrix.det_fin_two]
```
:::
