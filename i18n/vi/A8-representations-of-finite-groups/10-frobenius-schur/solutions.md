---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/solutions.md
source_hash: "ed3095ce"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fsi-opening
1. Đặc trưng dấu cho các ma trận $1 \times 1$ là $\pm 1$, và chúng là thực. Vậy nó có kiểu thực.
2. Các phần tử của $D_4$ là $r^k$ và $r^k s$ với $0 \le k \le 3$. Vì $sr^ks = r^{-k}$, mỗi $(r^k s)^2 = r^k r^{-k} = 1$, và $(r^2)^2 = 1$. Vậy chỉ $r$ và $r^3$ có cấp $4$.
3. Theo @prop:chor-constructions, $\overline{\chi}$ là đặc trưng của $V^*$. Vì $\langle \overline{\chi}, \overline{\chi} \rangle = \langle \chi, \chi \rangle = 1$, nó bất khả quy theo @thm:chor-irreducibility. Vì $\chi$ không nhận giá trị thực, $\overline{\chi} \ne \chi$.
:::

::: answer chk:fsi-forms
1. Các ma trận $\rho(r)$ và $\rho(s)$ là trực giao, nên $\rho(g)^{\mathsf T} I \rho(g) = I$ với $g = r, s$. Các phần tử $g$ với $\rho(g)^{\mathsf T}\rho(g) = I$ lập thành một nhóm con, và $r$ và $s$ sinh ra $D_4$. Vậy $I$ là bất biến.
2. Ở đây $g$ tác động như phép nhân với số $\chi(g)$. Đó là một căn thực của đơn vị, nên $\chi(g) = \pm 1$ và $B(gu, gv) = \chi(g)^2 uv = uv$.
3. Theo @prop:fsi-self-dual, một dạng bất biến khác không buộc $\chi$ nhận giá trị thực. Một đặc trưng kiểu phức thì không nhận giá trị thực.
:::

::: answer chk:fsi-indicator
1. Ở đây $\nu(1) = \frac{1}{|G|}\sum_g 1 = 1$.
2. Viết $\chi = \sum_s m_s\chi_s$ với các $\chi_s$ bất khả quy. Chỉ số tuyến tính theo $\chi$, nên $\nu(\chi) = \sum_s m_s\nu(\chi_s)$ là một số nguyên theo @thm:fsi-indicator. Vậy $\nu(\overline{\chi}) = \overline{\nu(\chi)} = \nu(\chi)$.
3. Tổng bằng $|G|\nu(\chi)$, và $\nu(\chi) \in \{1, 0, -1\}$ theo @thm:fsi-indicator.
:::

::: answer chk:fsi-square-roots
1. Cả ba đặc trưng của $S_3$ đều có $\nu = 1$, nên $r(1) = 1 + 1 + 2 = 4$. Bỏ $1$ đi, còn lại $3$ phần tử cấp $2$, là ba phép chuyển vị.
2. Cho $C_4 = \langle g \rangle$. Bình phương của $1, g, g^2, g^3$ là $1, g^2, 1, g^2$, nên $r = 2, 0, 2, 0$. Các đặc trưng $\chi_k(g) = i^k$ có $\nu = 1, 0, 1, 0$ với $k = 0, 1, 2, 3$, vì $\chi_0$ và $\chi_2$ nhận giá trị thực còn $\chi_1$ và $\chi_3$ thì không. Khi đó $\chi_0 + \chi_2$ nhận các giá trị $2, 0, 2, 0$, đúng như định lý khẳng định.
3. Mỗi $x \in G$ là căn bậc hai của đúng một phần tử, là $x^2$. Vậy $\sum_g r(g)$ đếm mỗi $x$ đúng một lần.
:::

::: answer chk:fsi-real-classes
1. Các lớp của $D_4$ là $\{1\}$, $\{r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ và $\{rs, r^3 s\}$. Vì $r^{-1} = r^3$ và các phần tử khác có cấp nhiều nhất $2$, mỗi lớp chứa nghịch đảo của các phần tử của nó. Các lớp của $Q_8$ là $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ và $\{\pm k\}$, và $i^{-1} = -i$, $j^{-1} = -j$, $k^{-1} = -k$.
2. Cho $C_6 = \langle g \rangle$. Nhóm này giao hoán, nên lớp của $g^k$ là thực khi và chỉ khi $g^{2k} = 1$, tức là với $k = 0$ và $k = 3$. Đặc trưng $\chi_m(g) = e^{2\pi i m/6}$ nhận giá trị thực khi và chỉ khi $e^{2\pi i m/6} = \pm 1$, tức là với $m = 0$ và $m = 3$. Mỗi loại có hai, đúng như @prop:fsi-real-count khẳng định.
3. Cấp $15$ là lẻ, nên theo @cor:fsi-odd-order chỉ có một, là đặc trưng tầm thường.
:::

::: answer chk:fsi-real-algebra
1. Các đặc trưng $\chi_0$ và $\chi_2$ của $C_4$ có kiểu thực, còn $\chi_1$, $\chi_3 = \overline{\chi_1}$ lập thành một cặp kiểu phức. Vậy $\mathbb{R}[C_4] \cong \mathbb{R} \times \mathbb{R} \times \mathbb{C}$, và $1 + 1 + 2 = 4$.
2. Nhân tử $M_{\chi_s(1)}(\mathbb{R})$ có số chiều thực $\chi_s(1)^2$. Nhân tử $M_{\psi_t(1)/2}(\mathbb{H})$ có số chiều $4(\psi_t(1)/2)^2 = \psi_t(1)^2$. Nhân tử $M_{\theta_u(1)}(\mathbb{C})$ có số chiều $2\theta_u(1)^2 = \theta_u(1)^2 + \overline{\theta_u}(1)^2$. Vậy tổng là $\sum_\chi \chi(1)^2$ lấy trên mọi $\chi$ bất khả quy, và tổng này bằng $|G|$ theo @thm:msk-regular.
3. Bốn đặc trưng tuyến tính có kiểu thực, nên $m_{\mathbb{R}} = 1$ với chúng. Đặc trưng $\psi$ có kiểu quaternion, nên $m_{\mathbb{R}}(\psi) = 2$.
:::

## Bài tập

::: solution exr:fsi-cyclic-three
Cho $C_3 = \langle g \rangle$. Bình phương của $1, g, g^2$ là $1, g^2, g$. Vậy
$$ \nu(\chi) = \tfrac{1}{3}\bigl(\chi(1) + \chi(g^2) + \chi(g)\bigr) . $$
Giá trị này bằng $1$ với đặc trưng tầm thường. Với $\chi_1$ nó bằng $\frac{1}{3}(1 + \omega^2 + \omega) = 0$, và với $\chi_2$ nó bằng $\frac{1}{3}(1 + \omega^4 + \omega^2) = \frac{1}{3}(1 + \omega + \omega^2) = 0$. Vậy các kiểu là thực, phức và phức.
:::

::: solution exr:fsi-s4-involutions
Một hoán vị với $\sigma^2 = 1$ là một tích các phép chuyển vị rời nhau. Có $1$ hoán vị không có phép chuyển vị nào, $\binom{4}{2} = 6$ hoán vị có một, và $3$ hoán vị có hai. Vậy có $10$ hoán vị. Các phân hoạch của $4$ cho $f^{(4)} = 1$, $f^{(3, 1)} = 3$, $f^{(2, 2)} = 2$, $f^{(2, 1, 1)} = 3$ và $f^{(1^4)} = 1$, với tổng $10$. Các bậc của $S_4$ là $1, 1, 2, 3, 3$ (@sec:ctab-small), với tổng $10$. Điều này khớp với @cor:fsi-symmetric-involutions và với @thm:fsi-square-roots, vì cả năm đặc trưng đều có $\nu = 1$.
:::

::: solution exr:fsi-s3-plane
Cho $\chi$ là đặc trưng bậc $2$, với các giá trị $2, 0, -1$ trên các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$. Theo công thức của @sec:fsi-indicator, $\nu(\chi) = \frac{1}{6}(4 \cdot 2 + 2 \cdot (-1)) = 1$, nên $\chi$ có kiểu thực.

Với cách thứ hai, cho $S_3$ tác động trên tam giác có các đỉnh $e^{2\pi i k/3}$ trong $\mathbb{R}^2 = \mathbb{C}$. Phép quay $R$ của @sec:fsi-opening và phép phản xạ $\operatorname{diag}(1, -1)$ hoán vị các đỉnh, và chúng sinh ra một nhóm gồm $6$ ma trận thực tác động trên các đỉnh như $S_3$. Các vết là $2$ tại $1$, $0$ tại ba phép phản xạ, và $2\cos(2\pi/3) = -1$ tại hai phép quay. Đây là $\chi$, nên có một cơ sở cho các ma trận thực.
:::

::: solution exr:fsi-a4-three
Trên các lớp của $1$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ và $(1\ 3\ 2)$, đặc trưng là $\psi = 3, -1, 0, 0$. Theo công thức của @sec:fsi-indicator, $\nu(\psi) = \frac{1}{12}(4 \cdot 3 + 4 \cdot 0 + 4 \cdot 0) = 1$.

Với cách thứ hai, lấy tứ diện đều có các đỉnh $v_1 = (1, 1, 1)$, $v_2 = (1, -1, -1)$, $v_3 = (-1, 1, -1)$ và $v_4 = (-1, -1, 1)$. Ma trận $\operatorname{diag}(1, -1, -1)$ biến $v_1, v_2, v_3, v_4$ thành $v_2, v_1, v_4, v_3$, nên nó tác động như $(1\ 2)(3\ 4)$. Ma trận $P$ với $P(x, y, z) = (z, x, y)$ giữ cố định $v_1$ và biến $v_2, v_3, v_4$ thành $v_3, v_4, v_2$, nên nó tác động như $(2\ 3\ 4)$. Hai hoán vị này sinh ra $A_4$. Các đỉnh sinh ra $\mathbb{R}^3$, nên một ma trận được xác định bởi tác động của nó trên các đỉnh. Vậy nhóm các ma trận sinh bởi hai ma trận trên được ánh xạ đẳng cấu lên $A_4$, và ánh xạ ngược là một biểu diễn của $A_4$ bởi các ma trận thực. Đặc trưng của nó là $3$ tại $1$, $\operatorname{tr}\operatorname{diag}(1, -1, -1) = -1$ tại $(1\ 2)(3\ 4)$, và $\operatorname{tr} P = 0$ tại các $3$-chu trình. Đây là $\psi$, nên $\psi$ có kiểu thực.
:::

::: solution exr:fsi-self-dual-matrices
Vì $\rho(g)^{\mathsf T}\rho(g^{-1})^{\mathsf T} = (\rho(g^{-1})\rho(g))^{\mathsf T} = I$, ta có $(\rho(g)^{\mathsf T})^{-1} = \rho^*(g)$. Vậy $\rho(g)^{\mathsf T}M\rho(g) = M$ đúng khi và chỉ khi $M\rho(g) = \rho^*(g)M$.

Trong cơ sở đối ngẫu của $V^*$, phần tử $g$ tác động bởi $(gf)(v) = f(g^{-1}v)$, với ma trận $\rho(g^{-1})^{\mathsf T} = \rho^*(g)$. Vậy các ma trận $M$ với $M\rho(g) = \rho^*(g)M$ với mọi $g$ chính là các ánh xạ đan xen $V \to V^*$. Đặc trưng $\overline{\chi}$ của $V^*$ có chuẩn $1$, nên $V^*$ bất khả quy (@thm:chor-irreducibility). Nếu $V$ có một dạng bất biến khác không, thì ma trận của nó là một ánh xạ đan xen khác không, và theo bổ đề Schur (A6, @thm:ssm-schur) nó khả nghịch, nên $V \cong V^*$. Nếu $V \cong V^*$, thì một ma trận đan xen khả nghịch $M$ là ma trận của một dạng bất biến khác không.
:::

::: solution exr:fsi-form-matrices
Chuyển vị $\rho(g)^{\mathsf T}M\rho(g) = M$ để được $\rho(g)^{\mathsf T}M^{\mathsf T}\rho(g) = M^{\mathsf T}$. Như trong @exr:fsi-self-dual-matrices, hai phương trình này nói rằng $M\rho(g) = \rho^*(g)M$ và $M^{\mathsf T}\rho(g) = \rho^*(g)M^{\mathsf T}$. Từ phương trình thứ nhất, $M^{-1}\rho^*(g) = \rho(g)M^{-1}$. Vậy
$$ M^{-1}M^{\mathsf T}\rho(g) = M^{-1}\rho^*(g)M^{\mathsf T} = \rho(g)M^{-1}M^{\mathsf T} . $$
Vậy $C = M^{-1}M^{\mathsf T}$ giao hoán với mọi $\rho(g)$, và $C = cI$ theo A6, @prop:ssm-schur-closed. Khi đó $M^{\mathsf T} = cM$. Chuyển vị lần nữa: $M = cM^{\mathsf T} = c^2 M$. Vì $M \ne 0$, $c = \pm 1$, nên $M$ đối xứng hoặc thay phiên, như trong @prop:fsi-form-type.
:::

::: solution exr:fsi-odd-squares
Cho $|G| = m$, với $m$ lẻ. Với $x \in G$, $x^m = 1$, nên $x = x^{m + 1} = (x^2)^{(m + 1)/2}$. Vậy $x$ được xác định bởi $x^2$, và ánh xạ $x \mapsto x^2$ là đơn ánh. Vì $G$ hữu hạn, nó là một song ánh. Vậy
$$ \nu(\chi) = \frac{1}{|G|}\sum_{x \in G}\chi(x^2) = \frac{1}{|G|}\sum_{g \in G}\chi(g) = \langle \chi, 1 \rangle . $$
Với $\chi \ne 1$ bất khả quy, giá trị này bằng $0$ theo @thm:chor-orthogonality, nên $\chi$ có kiểu phức theo @thm:fsi-indicator. Nói riêng, nó không nhận giá trị thực.
:::

::: solution exr:fsi-q8-alternating
Các phần tử $\pm 1$ có bình phương $1$, và sáu phần tử $\pm i$, $\pm j$, $\pm k$ có bình phương $-1$. Với $\psi(1) = 2$ và $\psi(-1) = -2$,
$$ \nu(\psi) = \tfrac{1}{8}\bigl(2 \cdot 2 + 6 \cdot (-2)\bigr) = -1 . $$
Cho $M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Với $g = i$, ma trận $\sigma(i)^{\mathsf T}M\sigma(i)$ có các hàng $(-a, b)$ và $(c, -d)$. Vậy tính bất biến dưới $i$ cho $a = d = 0$. Với $g = j$, khi $a = d = 0$, ma trận $\sigma(j)^{\mathsf T}M\sigma(j)$ có các hàng $(0, -c)$ và $(-b, 0)$. Vậy tính bất biến dưới $j$ cho $c = -b$. Các dạng được $i$ và $j$ giữ nguyên thì được nhóm do chúng sinh ra, tức $Q_8$, giữ nguyên. Vậy các dạng bất biến là các bội $b\,\delta$ của $\delta$, dạng có ma trận với các hàng $(0, 1)$ và $(-1, 0)$. Chúng là thay phiên, đúng như @thm:fsi-indicator dự đoán.
:::

::: solution exr:fsi-a5
Bình phương của một phần tử thuộc lớp $(1\ 2)(3\ 4)$ là $1$. Bình phương của $(1\ 2\ 3)$ là $(1\ 3\ 2)$, và phần tử này nằm trong cùng lớp. Bình phương của $g = (1\ 2\ 3\ 4\ 5)$ là $(1\ 3\ 5\ 2\ 4)$, và bình phương của $g^2$ là $g^4 = g^{-1}$, phần tử liên hợp với $g$, vì cột của $g$ trong @thm:ctab-a5 là thực (@sec:fsi-real-classes). Vậy phép bình phương hoán đổi hai lớp $5$-chu trình. Với các cỡ lớp $1, 15, 20, 12, 12$,
$$ \nu(\chi) = \tfrac{1}{60}\bigl(16\chi(1) + 20\chi((1\ 2\ 3)) + 12\chi(g) + 12\chi(g^2)\bigr) . $$
Với năm hàng, công thức này cho $\frac{1}{60}(16 + 20 + 24) = 1$, hai lần $\frac{1}{60}(48 + 0 + 12(\varphi + 1 - \varphi)) = 1$, $\frac{1}{60}(64 + 20 - 24) = 1$ và $\frac{1}{60}(80 - 20 + 0) = 1$. Vậy cả năm đều có kiểu thực. Theo @thm:fsi-square-roots, $r(1) = 1 + 3 + 3 + 4 + 5 = 16$, nên $A_5$ có $15$ phần tử cấp $2$. Đó là các phần tử kiểu $(2, 2, 1)$: có $5$ cách chọn điểm bất động và $3$ cách ghép cặp bốn điểm còn lại.
:::

::: solution exr:fsi-young-real
Cho $W$ là không gian vectơ thực có các tabloid hình dạng $\lambda$ làm cơ sở, với $S_n$ hoán vị chúng. Phức hóa của nó là $M^\lambda$, với đặc trưng $\xi^\lambda$. Theo @prop:symr-triangular, $\chi^\lambda$ xuất hiện đúng một lần trong $\xi^\lambda$.

Theo @cor:symr-rational, $\chi^\lambda$ nhận giá trị nguyên. Vậy lũy đẳng trung tâm $e = \frac{\chi^\lambda(1)}{n!}\sum_\sigma \chi^\lambda(\sigma^{-1})\sigma$ của @thm:chor-central-idempotents nằm trong $\mathbb{Q}[S_n] \subseteq \mathbb{R}[S_n]$. Đặt $U = eW$. Đây là một không gian con thực, và $S_n$ biến nó vào chính nó, vì $e$ nằm trong tâm. Ánh xạ $e$ cho bởi một ma trận thực, nên ảnh của $e$ trên $M^\lambda$ là bao tuyến tính phức của $U$, và $U_{\mathbb{C}} = eM^\lambda$. Theo @thm:chor-central-idempotents, $eM^\lambda$ là tổng các biểu diễn con bất khả quy của $M^\lambda$ có đặc trưng $\chi^\lambda$, và chỉ có một biểu diễn con như vậy. Vậy $U$ là một dạng thực của biểu diễn có đặc trưng $\chi^\lambda$, và $\chi^\lambda$ có kiểu thực.
:::

::: solution exr:fsi-every-table
Phép kiểm thử `TestBook` trong `examples/A8/indicator/indicator_test.go` dựng mỗi nhóm của cuốn sách, tính bảng đặc trưng của nó bằng @alg:ctab-dixon và các chỉ số bằng @alg:fsi-indicator, rồi chạy @alg:fsi-count-roots. Nó cũng kiểm tra rằng $\nu = 0$ đúng trên các hàng không thực, và rằng số hàng thực bằng số lớp thực. Mọi kiểm tra đều qua. Các chỉ số, đã sắp xếp, như sau.

| Nhóm | $\nu$ |
|---|---|
| $C_6$ | $0, 0, 0, 0, 1, 1$ |
| $S_3$, $D_4$, $S_4$, $A_5$, $S_5$ | đều bằng $1$ |
| $Q_8$ | $-1, 1, 1, 1, 1$ |
| $A_4$ | $0, 0, 1, 1$ |
| $F_{20}$ | $0, 0, 1, 1, 1$ |
| $\mathrm{SL}_2(\mathbb{F}_3)$ | $-1, 0, 0, 0, 0, 1, 1$ |
| $\mathrm{GL}_2(\mathbb{F}_3)$ | $0, 0, 1, 1, 1, 1, 1, 1$ |

Chỉ $Q_8$ và $\mathrm{SL}_2(\mathbb{F}_3)$ có một hàng kiểu quaternion. Các bậc của $\mathrm{SL}_2(\mathbb{F}_3)$ là $1, 1, 1, 2, 2, 2, 3$, và các hàng thực là hàng tầm thường, một hàng bậc $2$ và hàng bậc $3$. Một ma trận $A \in \mathrm{SL}_2(\mathbb{F}_3)$ với $A^2 = I$ chéo hóa được với các trị riêng $\pm 1$, và tích của chúng bằng $1$, nên $A = \pm I$. Vậy $r(1) = 2$. Hàng bậc $3$ có kiểu thực, vì bậc của nó lẻ. Theo @thm:fsi-square-roots, $2 = 1 + 3 + 2\nu(\chi)$ với hàng thực $\chi$ bậc $2$, và điều này buộc $\nu(\chi) = -1$.
:::

::: solution exr:fsi-lean-quaternion
```lean
import Mathlib.GroupTheory.SpecificGroups.Quaternion

open QuaternionGroup

example (i : ZMod (2 * 2)) :
    orderOf (xa (n := 2) i) = 4 ∧ xa (n := 2) i ^ 2 = a 2 :=
  ⟨orderOf_xa i, xa_sq i⟩
```
Bổ đề `QuaternionGroup.orderOf_xa` nói rằng mỗi `xa i` có cấp $4$, và `QuaternionGroup.xa_sq` nói rằng `xa i ^ 2 = a n`. Với $n = 2$, phần tử `a 2` có cấp $2$, nên nó là phần tử $-1$ của $Q_8$. Cùng với `a 1` và `a 3`, tức $\pm i$, hai phần tử cũng có bình phương `a 2`, ta được sáu căn bậc hai của $-1$, đúng như $r(-1) = 6$ trong @sec:fsi-square-roots.
:::

::: solution exr:fsi-indicator-trace
Đặt $\Phi_A(T) = A^{\mathsf T}TA$, và gọi $E_{kl}$ là các ma trận đơn vị cơ sở. Phần tử $(k, l)$ của $A^{\mathsf T}E_{kl}A$ là $A_{kk}A_{ll}$. Vậy vết của $\Phi_A$ là $\sum_{k, l}A_{kk}A_{ll} = \operatorname{tr}(A)^2$. Trên các ma trận đối xứng, lấy cơ sở $E_{kk}$ và $E_{kl} + E_{lk}$ với $k < l$. Hệ số của $E_{kk}$ trong $\Phi_A(E_{kk})$ là $A_{kk}^2$, và hệ số của $E_{kl} + E_{lk}$ trong $\Phi_A(E_{kl} + E_{lk})$ là $A_{kk}A_{ll} + A_{lk}A_{kl}$. Vậy vết bằng
$$ \sum_k A_{kk}^2 + \sum_{k < l}\bigl(A_{kk}A_{ll} + A_{kl}A_{lk}\bigr) = \tfrac{1}{2}\Bigl(\sum_{k, l}A_{kk}A_{ll} + \sum_{k, l}A_{kl}A_{lk}\Bigr) = \tfrac{1}{2}\bigl(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2)\bigr) . $$
Ánh xạ $\Phi_A$ giữ nguyên các ma trận đối xứng và các ma trận thay phiên, nên trên các ma trận thay phiên vết bằng $\frac{1}{2}(\operatorname{tr}(A)^2 - \operatorname{tr}(A^2))$.

Đặt $P = \frac{1}{|G|}\sum_g \Phi_{\rho(g)}$. Vì $\Phi_{\rho(h)}\Phi_{\rho(g)} = \Phi_{\rho(g)\rho(h)} = \Phi_{\rho(gh)}$, ta được $\Phi_{\rho(h)}P = P$ với mỗi $h$, và do đó $P^2 = P$. Ảnh của $P$ là tập các $T$ với $\Phi_{\rho(h)}T = T$ với mọi $h$, tức là các ma trận của các dạng bất biến. Vết của một phép chiếu bằng số chiều của ảnh của nó. Với $\operatorname{tr}\rho(g) = \chi(g)$ và $\operatorname{tr}\rho(g)^2 = \chi(g^2)$, điều này cho
$$ a = \frac{1}{|G|}\sum_g \tfrac{1}{2}\bigl(\chi(g)^2 + \chi(g^2)\bigr), \qquad b = \frac{1}{|G|}\sum_g \tfrac{1}{2}\bigl(\chi(g)^2 - \chi(g^2)\bigr) . $$
Vậy $a - b = \nu(\chi)$, và ba câu cuối của chứng minh @thm:fsi-indicator kết thúc lập luận.
:::

::: solution exr:fsi-roots-center
Mỗi $x$ có đúng một bình phương, nên $z = \sum_x x^2 = \sum_g r(g)\,g$. Với $h \in G$, $hzh^{-1} = \sum_x (hxh^{-1})^2 = z$, vì $x \mapsto hxh^{-1}$ là một song ánh. Vậy $z$ nằm trong tâm. Cho $V$ bất khả quy với đặc trưng $\chi$. Khi đó $z$ tác động trên $V$ như một ánh xạ đan xen, nên như một vô hướng $c_\chi$ theo A6, @prop:ssm-schur-closed. Vết của nó là $\sum_x \chi(x^2) = |G|\nu(\chi)$, nên $c_\chi = |G|\nu(\chi)/\chi(1)$.

Theo @thm:chor-central-idempotents, $e_\chi$ tác động như $1$ trên $V$ và như $0$ trên các biểu diễn bất khả quy khác. Vậy $z - \sum_\chi c_\chi e_\chi$ tác động như $0$ trên mọi biểu diễn bất khả quy, do đó trên $\mathbb{C}[G]$, vốn là một tổng của chúng. Áp dụng cho $1 \in \mathbb{C}[G]$, ta được $z = \sum_\chi c_\chi e_\chi$. Với $e_\chi = \frac{\chi(1)}{|G|}\sum_g \chi(g^{-1})g$, hệ số của $g$ là
$$ r(g) = \sum_\chi \frac{|G|\nu(\chi)}{\chi(1)} \cdot \frac{\chi(1)}{|G|}\chi(g^{-1}) = \sum_\chi \nu(\chi)\chi(g^{-1}) . $$
Vì $x^2 = g$ khi và chỉ khi $(x^{-1})^2 = g^{-1}$, ta có $r(g^{-1}) = r(g)$. Vậy $r(g) = \sum_\chi \nu(\chi)\chi(g)$.
:::

::: solution exr:fsi-real-count-trace
Nếu $f$ là một hàm lớp, thì $Tf$ cũng vậy, vì $(hgh^{-1})^{-1} = hg^{-1}h^{-1}$. Với một lớp $C$, gọi $1_C$ là hàm chỉ thị của nó. Khi đó $T1_C = 1_{C^{-1}}$, trong đó $C^{-1}$ là lớp gồm các nghịch đảo. Vậy $T$ hoán vị cơ sở này, và vết của nó là số lớp với $C^{-1} = C$, tức số lớp thực. Trong cơ sở $\operatorname{Irr}(G)$ (@thm:chor-basis), $T\chi = \overline{\chi}$ theo @prop:chor-basic, và $\overline{\chi}$ lại bất khả quy. Vậy $T$ cũng hoán vị cơ sở này, và vết của nó là số các $\chi$ nhận giá trị thực. Vết không phụ thuộc vào cơ sở.
:::

::: solution exr:fsi-quaternionic-even
1. Theo @thm:fsi-real-realizable, $V$ là một môđun trái trên vành chia $\mathbb{H}$. Một môđun hữu hạn chiều trên một vành chia có một cơ sở, nên $V \cong \mathbb{H}^m$ và $\dim_{\mathbb{R}} V = 4m$. Vậy $n = \dim_{\mathbb{C}} V = 2m$. Với cách thứ hai, $\chi$ nhận giá trị thực, nên $V$ có một dạng bất biến khác không theo @prop:fsi-self-dual. Dạng này không đối xứng theo @thm:fsi-real-realizable, nên nó thay phiên và không suy biến theo @prop:fsi-form-type. Vậy hạng của nó là $n$, và $n$ chẵn theo A2, @thm:form-symplectic-basis.
2. Đặt $E = \operatorname{End}_{\mathbb{R}G}(V_{\mathbb{R}})$. Nó chứa vô hướng $i$ và ánh xạ $J$ của @thm:fsi-real-realizable, là các ánh xạ tuyến tính thực giao hoán với $G$. Vậy nó chứa bao tuyến tính của $1$, $i$, $J$, $iJ$, một bản sao của $\mathbb{H}$. Với một cơ sở phức $e_1, \dots, e_n$ của $V$, lấy cơ sở thực $e_1, \dots, e_n, ie_1, \dots, ie_n$ của $V_{\mathbb{R}}$. Một ma trận phức $X + iY$ trở thành ma trận thực với các khối $X, -Y$ và $Y, X$, có vết $2\operatorname{tr} X = 2\operatorname{Re}\operatorname{tr}(X + iY)$. Vậy $V_{\mathbb{R}}$ có đặc trưng $2\operatorname{Re}\chi = 2\chi$, và $(V_{\mathbb{R}})_{\mathbb{C}} \cong V \oplus V$. Theo @eq:fsi-hom-complex, $\mathbb{C} \otimes E \cong M_2(\mathbb{C})$, nên $\dim_{\mathbb{R}} E = 4$ và $E \cong \mathbb{H}$.

   Nếu $V_{\mathbb{R}}$ không đơn, thì nó bằng $U \oplus U'$ với $U, U' \ne 0$, theo @thm:msk-maschke. Phép chiếu lên $U$ dọc theo $U'$ là một lũy đẳng $e \in E$ với $e \ne 0, 1$. Nhưng $e(e - 1) = 0$, và một vành chia không có ước của không. Vậy $V_{\mathbb{R}}$ là đơn.
:::

::: solution exr:fsi-frobenius-schur1906
Với $g$ unita, $g^{-1} = g^* = \overline{g}^{\mathsf T}$, nên $(g^{\mathsf T})^{-1} = \overline{g}$. Vậy $g^{\mathsf T}Sg = S$ tương đương với $Sg = \overline{g}S$, và liên hợp của nó là $\overline{S}\,\overline{g} = g\overline{S}$.

1. Vì $S^{\mathsf T} = S$, ta có $S^* = \overline{S}$, và $H^* = S^*\overline{S}^{\,*} = \overline{S}S = H$. Với $v \ne 0$, $v^*Hv = v^*S^*Sv = \lVert Sv \rVert^2 > 0$, vì $S$ khả nghịch. Tiếp theo, $Hg = \overline{S}Sg = \overline{S}\,\overline{g}S = g\overline{S}S = gH$. Cuối cùng $SH = S\overline{S}S = \overline{H}S$.
2. Theo định lý phổ, $H$ có các trị riêng dương. Có một đa thức $p$ với hệ số thực sao cho $p(\lambda) = \lambda^{-1/2}$ tại mỗi trị riêng $\lambda$, và $K = H^{-1/2} = p(H)$ là Hermite và xác định dương. Khi đó $K$ giao hoán với $G$, và từ $SH = \overline{H}S$ ta được $SK = Sp(H) = p(\overline{H})S = \overline{K}S$. Vậy $S_1 = SK$ thỏa mãn $S_1^{\mathsf T} = K^{\mathsf T}S = \overline{K}S = SK = S_1$, và $g^{\mathsf T}S_1g = g^{\mathsf T}SgK = S_1$. Ngoài ra $\overline{S_1}S_1 = \overline{S}\,\overline{K}SK = \overline{S}SK^2 = HH^{-1} = I$.
3. Cho $U$ đối xứng và unita, và viết $U = X + iY$ với $X$ và $Y$ thực. Chúng đối xứng, vì $U$ đối xứng. Từ $I = U^*U = (X - iY)(X + iY) = X^2 + Y^2 + i(XY - YX)$ ta được $XY = YX$. Theo định lý phổ, $\mathbb{R}^n$ là tổng trực giao của các không gian riêng của $X$. Vì $Y$ giao hoán với $X$, nó biến mỗi không gian riêng vào chính nó, và định lý phổ cho $Y$ trên mỗi không gian riêng cho một ma trận trực giao thực $O$ với $O^{\mathsf T}XO$ và $O^{\mathsf T}YO$ chéo. Khi đó $U = ODO^{\mathsf T}$ với $D$ chéo và unita, có các phần tử $e^{i\theta_k}$. Đặt $D^{1/2} = \operatorname{diag}(e^{i\theta_k/2})$ và $W = D^{1/2}O^{\mathsf T}$. Khi đó $W$ unita và $W^{\mathsf T}W = OD^{1/2}D^{1/2}O^{\mathsf T} = U$.
4. Viết $S_1 = W^{\mathsf T}W$ và $g' = WgW^{-1}$, một ma trận unita. Khi đó
$$ g'^{\mathsf T}g' = (W^{\mathsf T})^{-1}g^{\mathsf T}W^{\mathsf T}WgW^{-1} = (W^{\mathsf T})^{-1}S_1W^{-1} = I . $$
Vậy $g'^{\mathsf T} = g'^{-1} = g'^*$, nghĩa là $\overline{g'} = g'$. Vậy $g'$ là thực và trực giao.

Đây là một chứng minh thứ hai cho phần 1 của @thm:fsi-real-realizable đối với một biểu diễn ma trận unita.
:::

::: solution exr:fsi-schur-index-q8
1. Cho $I$ có các hàng $(0, -1)$ và $(1, 0)$, và cho $J$ có các hàng $(a, b)$ và $(b, -a)$. Khi đó $I^2 = -1$, và $J^2 = (a^2 + b^2)\cdot 1 = -1$. Tích $IJ$ có các hàng $(-b, a)$ và $(a, b)$, và $JI$ có các hàng $(b, -a)$ và $(-a, -b)$, nên $IJ = -JI$. Đặt $K = IJ$. Khi đó $K^2 = IJIJ = -I^2J^2 = -1$ và $IJK = K^2 = -1$. Đây là các hệ thức $i^2 = j^2 = k^2 = ijk = -1$, cho bảng nhân của $Q_8$. Tám ma trận này phân biệt, vì một phép tính ngắn với $a^2 + b^2 \ne 0$ cho thấy $1$, $I$, $J$, $K$ độc lập tuyến tính. Vậy $\pm 1$, $\pm I$, $\pm J$, $\pm K$ lập thành một biểu diễn của $Q_8$ trên $F$. Các vết của $I$, $J$ và $K$ bằng $0$, nên đặc trưng là $2, -2, 0, 0, 0$, tức là $\psi$.
2. Trong $\mathbb{Q}(i)$ lấy $a = i$ và $b = 0$. Trong $\mathbb{Q}(\sqrt{-2})$ lấy $a = \sqrt{-2}$ và $b = 1$. Trong cả hai trường hợp $a^2 + b^2 = -1$, nên $m_F(\psi) = 1$.
3. Cho $F \subseteq \mathbb{R}$. Một biểu diễn trên $F$ có đặc trưng $\psi$ sẽ có các ma trận thực, nhưng $\psi$ có kiểu quaternion vì $\nu(\psi) = -1$. Vậy $m_F(\psi) \ge 2$. Theo @sec:fsi-real-algebra, $m_F(\psi) \le \psi(1) = 2$. Vậy $m_F(\psi) = 2$. Trong một trường nằm trong $\mathbb{R}$, phương trình $a^2 + b^2 = -1$ không có nghiệm, nên phần 1 không áp dụng được ở đó.
:::
