---
title: "Lời giải"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/solutions.md
source_hash: "cf9a2c30"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:chor-opening
1. Trên các lớp của $1$, $r^2$, $\{r, r^3\}$, $\{s, sr^2\}$ và $\{sr, sr^3\}$, nó bằng $2, -2, 0, 0, 0$. Phép quay một góc vuông và mọi phép phản xạ đều có vết $0$.
2. Theo phần 4 của @prop:chor-basic, $\rho(g) = cI$ với $3c = -3$. Vậy $\rho(g) = -I$.
3. Không. Mỗi $g \in S_3$ liên hợp với $g^{-1}$, nên $\chi(g)$ là số thực. Các trị riêng của nó là các căn bậc ba của $1$ hoặc các căn bậc hai của $1$. Một tổng thực $a + b\omega + c\bar\omega$ của các căn bậc ba có $b = c$, nên nó bằng $a - b$. Trong cả hai trường hợp, $\chi(g)$ là một số nguyên.
:::

::: answer chk:chor-constructions
1. Theo @prop:chor-constructions, nó là $\chi\overline{\chi} = |\chi|^2$, tức là $4, 0, 1$.
2. $\operatorname{sgn}^2 = 1$, đặc trưng tầm thường.
3. $\dim \Lambda^2 V = n(n-1)/2$, bằng $0$ khi và chỉ khi $n \le 1$.
:::

::: answer chk:chor-orthogonality
1. Các lớp liên hợp của $Q_8$ là $\{1\}$, $\{-1\}$, $\{\pm i\}$, $\{\pm j\}$ và $\{\pm k\}$, và $\chi = 2, -2, 0, 0, 0$. Vậy $\langle \chi, \chi \rangle = \frac{1}{8}(4 + 4) = 1$.
2. $3 = \sum a_i^2$ buộc ba hệ số $a_i$ bằng $1$. Vậy $V$ là tổng của ba biểu diễn bất khả quy, đôi một không tương đương.
3. Các tích trong của nó với $1$, $\operatorname{sgn}$ và mặt phẳng là $0$, $0$ và $\frac{1}{6}(8 + 0 + 2 \cdot 2) = 2$. Vậy nó là tổng của hai bản sao của mặt phẳng.
:::

::: answer chk:chor-decompose
1. Đặc trưng là $3, 1, 3, 0, 1$. Các tích trong của nó với bảng là $1, 0, 1, 0, 0$, nên nó bằng $1 + \chi_2$.
2. Theo @thm:chor-irreducibility và chứng minh của nó, $\langle \chi, \chi \rangle = \sum a_i^2$ với các số nguyên $a_i$.
3. Theo @cor:chor-regular, $|G| = 1 + 1 + 1 + 9 = 12$. Nhóm $A_4$ là một ví dụ.
:::

::: answer chk:chor-basis
1. $D_4$ có $5$ lớp liên hợp, nên có $5$ đặc trưng bất khả quy. Bốn bình phương cộng thêm một bình phương nữa chỉ có tổng bằng $8$ theo cách $1 + 1 + 1 + 1 + 4$, nên các bậc là $1, 1, 1, 1, 2$.
2. $\varphi = 0$, vì $\operatorname{Irr}(G)$ là một cơ sở và các hệ số của $\varphi$ là các tích trong.
3. $\hat{f}(\rho) = \rho(1) = I$. Tại $g = 1$, công thức trở thành $1 = \frac{1}{|G|}\sum_\rho d_\rho^2$, đó lại chính là @cor:chor-regular.
:::

::: answer chk:chor-centre
1. Đặt $\chi(g^j) = \zeta^{kj}$ và $\psi(g^j) = \zeta^{lj}$ với $\zeta = e^{2\pi i/n}$. Khi đó $e_\chi = \frac{1}{n}\sum_j \zeta^{-kj}g^j$, và nó tác động trên $\psi$ như $\frac{1}{n}\sum_j \zeta^{(l-k)j}$, bằng $1$ khi $l = k$ và bằng $0$ trong trường hợp còn lại.
2. $\chi_3(1)^2 = 9$.
3. $\omega_{\chi_2}(z_C) = 6 \cdot 0/2 = 0$.
:::

::: answer chk:chor-virtual
1. Nó bằng $1, -1, -2$. Tích trong của nó với $1$ là $\frac{1}{6}(1 - 3 - 4) = -1 < 0$, nên nó không phải là một đặc trưng.
2. Với $\theta = \sum a_\chi\chi$ và $\psi = \sum b_\chi\chi$, ta có $\langle \theta, \psi \rangle = \sum a_\chi b_\chi \in \mathbb{Z}$.
3. $\chi_3^2 = 9, 1, 1, 0, 1$ có các tích trong $1, 0, 1, 1, 1$ với bảng. Vậy $\chi_3^2 = 1 + \chi_2 + \chi_3 + \chi_3'$, và $9 = 1 + 2 + 3 + 3$.
:::

## Bài tập

::: solution exr:chor-regular-character
1. Ma trận của $g$ có số $1$ ở hàng $gx$ và cột $x$. Một hệ số trên đường chéo bằng $1$ khi và chỉ khi $gx = x$, tức là khi $g = 1$. Vậy vết bằng $|G|$ tại $1$ và bằng $0$ ở những chỗ khác.
2. $\langle \chi_{\mathrm{reg}}, \chi \rangle = \frac{1}{6} \cdot 6\chi(1) = \chi(1)$, tức là $1, 1, 2$. Vậy $\chi_{\mathrm{reg}} = 1 + \operatorname{sgn} + 2\chi$. Tại $1$ tổng này bằng $1 + 1 + 4 = 6$, tại một phép phản xạ bằng $1 - 1 + 0 = 0$, và tại một phép quay bằng $1 + 1 - 2 = 0$.
3. $\langle \chi_{\mathrm{reg}}, \chi_{\mathrm{reg}} \rangle = \frac{1}{|G|}|G|^2 = |G|$. Điều này khớp với $\sum_\chi \chi(1)^2 = |G|$.
:::

::: solution exr:chor-s3-permutation
$\pi = 3, 1, 0$ trên các lớp có cỡ $1, 3, 2$. Vậy $\langle \pi, \pi \rangle = \frac{1}{6}(9 + 3) = 2$ và $\langle \pi, 1 \rangle = \frac{1}{6}(3 + 3) = 1$. Theo @thm:chor-irreducibility và chứng minh của nó, $\pi$ là tổng của hai đặc trưng bất khả quy phân biệt, và một trong hai là $1$. Vậy $\pi - 1 = 2, 0, -1$ bất khả quy, và nó là đặc trưng của mặt phẳng.
:::

::: solution exr:chor-s4-exterior
1. Các trị riêng là $1, 1, 1$; $-1, 1, 1$; $-1, -1, 1$; $\omega, \bar\omega, 1$; và $i, -1, -i$. Các tổng của tích từng cặp là $3$, $-1 - 1 + 1 = -1$, $1 - 1 - 1 = -1$, $1 + \omega + \bar\omega = 0$, và $-i + 1 + i = 1$.
2. $\chi^2 = 9, 1, 1, 0, 1$ và $\chi(g^2) = 3, 3, 3, 0, -1$, nên $\frac{1}{2}(\chi^2 - \chi(g^2)) = 3, -1, -1, 0, 1$.
3. Chuẩn của nó là $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$, nên $\Lambda^2 V$ bất khả quy theo @thm:chor-irreducibility. Các giá trị trùng với các giá trị của $\chi_3' = \operatorname{sgn} \cdot \chi_3$.
:::

::: solution exr:chor-c4-table
1. $\langle \chi_k, \chi_l \rangle = \frac{1}{4}\sum_{j=0}^{3}i^{(k-l)j}$. Khi $k = l$, tổng này bằng $1$. Trong trường hợp còn lại, $w = i^{k-l} \ne 1$ thỏa $w^4 = 1$, và $1 + w + w^2 + w^3 = (w^4 - 1)/(w - 1) = 0$.
2. Các ma trận $I$, $J$, $-I$, $-J$, với $J$ là phép quay một góc vuông, có các vết $2, 0, -2, 0$. Tích trong với $\chi_k$ là $\frac{1}{4}(2 - 2(-1)^k)$, bằng $1$ với $k = 1, 3$ và bằng $0$ với $k = 0, 2$. Vậy đặc trưng là $\chi_1 + \chi_3$, và $J$ có các trị riêng $i$ và $-i$.
:::

::: solution exr:chor-basic-proof
1. $\langle u, v \rangle_G$ là một tổng của các tích trong Hermite, nên nó tuyến tính và đối xứng liên hợp, và $\langle v, v \rangle_G \ge (v, v) > 0$ với $v \ne 0$ nhờ số hạng $g = 1$. Ngoài ra $\langle \rho(h)u, \rho(h)v \rangle_G = \sum_g (\rho(gh)u, \rho(gh)v) = \langle u, v \rangle_G$, vì $gh$ chạy khắp $G$.
2. Trong một cơ sở trực chuẩn, một ma trận giữ nguyên tích trong có các cột trực chuẩn, nên nó là unita.
3. Một ma trận unita là chuẩn tắc, nên theo A2, @thm:spec-complex, nó chéo hóa được trong một cơ sở trực chuẩn. Một vectơ riêng $v$ với $\rho(g)v = \lambda v$ cho $\langle v, v \rangle_G = |\lambda|^2\langle v, v \rangle_G$, nên $|\lambda| = 1$. Khi đó $\rho(g^{-1}) = \rho(g)^{-1}$ là chuyển vị liên hợp của $\rho(g)$, nên vết của nó là $\overline{\chi(g)}$.
:::

::: solution exr:chor-sym-alt-proof
1. $T(e_i \otimes e_j) = e_j \otimes e_i$, nên $(A \otimes A)T(e_i \otimes e_j) = Ae_j \otimes Ae_i = \sum_{k, l}a_{kj}a_{li}\,e_k \otimes e_l$. Hệ số của $e_i \otimes e_j$ là $a_{ij}a_{ji}$, và $\sum_{i,j}a_{ij}a_{ji} = \operatorname{tr}(A^2)$.
2. $T^2 = 1$, nên $P = \frac{1}{2}(1 + T)$ thỏa $P^2 = P$. Nó giữ nguyên $\mathrm{Sym}$ và triệt tiêu $\mathrm{Alt}$. Ngoài ra $T(A \otimes A) = (A \otimes A)T$, vì cả hai đều biến $u \otimes v$ thành $Av \otimes Au$.
3. $A \otimes A$ ánh xạ $\mathrm{Sym}$ và $\mathrm{Alt}$ vào chính chúng. Trong một cơ sở tương thích với $\mathrm{Sym} \oplus \mathrm{Alt}$, $(A \otimes A)P$ giữ nguyên khối của $\mathrm{Sym}$ và có $0$ ở khối còn lại. Vậy vết trên $\mathrm{Sym}$ là $\operatorname{tr}((A \otimes A)P) = \frac{1}{2}(\operatorname{tr}(A)^2 + \operatorname{tr}(A^2))$, nhờ @prop:chor-constructions và phần 1. Vết trên $\mathrm{Alt}$ là phần còn lại, $\frac{1}{2}(\operatorname{tr}(A)^2 - \operatorname{tr}(A^2))$. Với $A = \rho(g)$ và $A^2 = \rho(g^2)$, đây chính là @prop:chor-sym-alt.
:::

::: solution exr:chor-kernel
1. Nếu $\rho(g) = I$ thì $\chi(g) = \chi(1)$. Ngược lại, $\chi(g) = \chi(1)$ cho $|\chi(g)| = \chi(1)$, nên $\rho(g) = cI$ theo @prop:chor-basic, và $nc = n$ cho $c = 1$.
2. $\ker\rho$ là tập các $g$ với $\rho(g) = I$, và phần 1 mô tả tập này qua $\chi$.
3. Với $1$, hạt nhân là $S_4$, và với $\operatorname{sgn}$, hạt nhân là $A_4$. Với $\chi_2$, giá trị $2$ xuất hiện tại $1$ và tại lớp của $(1\ 2)(3\ 4)$, nên hạt nhân là $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Với $\chi_3$ và $\chi_3'$, giá trị $3$ chỉ xuất hiện tại $1$, nên các biểu diễn này trung thành.
:::

::: solution exr:chor-sum-squares-proof
1. Một cơ sở của $\mathcal{C}(G)$ có $\dim \mathcal{C}(G) = r$ phần tử, là số lớp liên hợp. Vậy $|\operatorname{Irr}(G)| = r$. Hàm lớp $\chi_{\mathrm{reg}}$ bằng $\sum_\chi \langle \chi_{\mathrm{reg}}, \chi \rangle\chi = \sum_\chi \chi(1)\chi$, vì cơ sở này trực chuẩn. Tại $1$, điều này cho $|G| = \sum_\chi \chi(1)^2$.
2. Cả hai nhóm đều có $5$ đặc trưng bất khả quy, trong đó có một đặc trưng tầm thường, và tổng bình phương các bậc bằng $8$. Bốn bình phương có tổng bằng $7$ là $1, 1, 1, 4$. Vậy cả hai nhóm đều có các bậc $1, 1, 1, 1, 2$, và các bậc không phân biệt được hai nhóm.
:::

::: solution exr:chor-dihedral-count
1. Từ $sr^ks^{-1} = r^{-k}$, các phép quay chia thành các lớp $\{1\}$, $\{r^k, r^{-k}\}$ với $0 < k < n/2$, và $\{r^{n/2}\}$ khi $n$ chẵn. Ngoài ra $r^j(sr^k)r^{-j} = sr^{k-2j}$ và $s(sr^k)s^{-1} = sr^{-k}$. Vậy các phép phản xạ $sr^k$ tạo thành một lớp khi $n$ lẻ, và hai lớp, theo tính chẵn lẻ của $k$, khi $n$ chẵn. Khi $n$ lẻ, ta được $1 + \frac{n-1}{2} + 1 = \frac{n+3}{2}$ lớp. Khi $n$ chẵn, ta được $1 + \frac{n-2}{2} + 1 + 2 = \frac{n+6}{2}$.
2. $\rho_k$ có vết $2\cos(2\pi kj/n)$ tại $r^j$ và $0$ tại mỗi phép phản xạ. Chuẩn của nó là $\frac{1}{2n}\sum_j 4\cos^2(2\pi kj/n) = \frac{1}{n}\sum_j (1 + \cos(4\pi kj/n)) = 1$, vì $n$ không chia hết $2k$. Các giá trị $2\cos(2\pi k/n)$ tại $r$ phân biệt với $0 < k < n/2$, nên các đặc trưng phân biệt.
3. Khi $n$ lẻ, có $\frac{n-1}{2}$ đặc trưng $\rho_k$, nên có thêm $2$ đặc trưng, và tổng bình phương bậc của chúng là $2n - 4 \cdot \frac{n-1}{2} = 2$. Vậy chúng tuyến tính. Khi $n$ chẵn, có $\frac{n-2}{2}$ đặc trưng $\rho_k$, và thêm $4$ đặc trưng có tổng bình phương bậc bằng $2n - 2(n-2) = 4$, nên có bốn đặc trưng tuyến tính.
:::

::: solution exr:chor-s3-class-sums
1. $z_2^2$ là tổng của $9$ tích $st$ của các phép phản xạ. $3$ tích với $s = t$ bằng $1$. $6$ tích còn lại là các phép quay, và mỗi phần tử $r, r^2$ xuất hiện $3$ lần. Vậy $z_2^2 = 3z_1 + 3z_3$. $6$ tích $sr^k$ là các phép phản xạ, mỗi phép phản xạ xuất hiện hai lần, nên $z_2z_3 = 2z_2$. Còn $z_3^2 = r^2 + 2r^3 + r^4 = 2 + r + r^2$.
2. Với $(\omega(z_1), \omega(z_2), \omega(z_3))$ lần lượt bằng $(1, 3, 2)$, $(1, -3, 2)$ và $(1, 0, -1)$, ba tích cho $9 = 3 + 6$, $6 = 6$ và $4 = 2 + 2$ với đặc trưng thứ nhất. Chúng cho $9 = 3 + 6$, $-6 = -6$ và $4 = 2 + 2$ với đặc trưng thứ hai, và $0 = 3 - 3$, $0 = 0$ và $1 = 2 - 1$ với đặc trưng thứ ba.
3. $e_1 = \frac{1}{6}(z_1 + z_2 + z_3)$, $e_{\operatorname{sgn}} = \frac{1}{6}(z_1 - z_2 + z_3)$ và $e_\chi = \frac{1}{3}(2z_1 - z_3)$. Khi đó $e_\chi^2 = \frac{1}{9}(4z_1 - 4z_3 + 2z_1 + z_3) = \frac{1}{3}(2z_1 - z_3)$.
:::

::: solution exr:chor-cube-compute
Phép kiểm thử `TestCube` trong `examples/A8/characters/characters_test.go` làm việc này. Nó liệt kê $26$ vectơ, viết hai phép quay đó thành các hoán vị của chúng, và dựng $24$ phép quay bằng `Closure`. Nó xếp các vectơ theo số tọa độ bằng không thành các mặt, các cạnh và các đỉnh, và gọi tên mỗi đường chéo theo đỉnh của nó có tọa độ thứ nhất bằng $1$. Tác động trên các đường chéo cho lớp trong $S_4$ và bảng của Mục 3.4. `PermChar` đếm các điểm bất động. Trên các lớp của $1$, các phép quay nửa vòng quanh trục qua cạnh, các phép quay nửa vòng quanh trục qua mặt, các phép quay một phần ba vòng và các phép quay một phần tư vòng:

| tập | đặc trưng | phân tích |
|---|---|---|
| các mặt | $6, 0, 2, 0, 2$ | $1 + \chi_2 + \chi_3'$ |
| các cạnh | $12, 2, 0, 0, 0$ | $1 + \chi_2 + 2\chi_3 + \chi_3'$ |
| các đỉnh | $8, 0, 0, 2, 0$ | $1 + \operatorname{sgn} + \chi_3 + \chi_3'$ |

Mỗi đặc trưng có bội $1$ đối với đặc trưng tầm thường, vì các phép quay tác động bắc cầu trên mỗi tập. Các bậc khớp với nhau: $6 = 1 + 2 + 3$, $12 = 1 + 2 + 6 + 3$ và $8 = 1 + 1 + 3 + 3$.
:::

::: solution exr:chor-lean-char-one
```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [AddCommGroup V] [Module k V]
    [FiniteDimensional k V] (ρ : Representation k G V) :
    ρ.character 1 = Module.finrank k V :=
  ρ.char_one
```
Bổ đề `Representation.char_one` chính là phát biểu này. Làm bằng tay, `rw [Representation.character, map_one, LinearMap.trace_one]` mở đặc trưng thành vết của $\rho(1)$, thay $\rho(1)$ bằng ánh xạ đồng nhất, và dùng sự kiện vết của ánh xạ đồng nhất bằng số chiều.
:::

::: solution exr:chor-orthogonality-proof
1. $\rho_U(h)p = \frac{1}{|G|}\sum_g \rho_U(hg) = p$, nên $p$ ánh xạ $U$ vào $U^G$. Với $u \in U^G$, $pu = \frac{1}{|G|}\sum_g u = u$. Vậy $p^2 = p$, và $p$ là một phép chiếu có ảnh $U^G$. Vết của một phép chiếu bằng số chiều của ảnh của nó, nên $\dim U^G = \operatorname{tr}p = \frac{1}{|G|}\sum_g \chi_U(g)$.
2. Theo @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$, và theo @prop:chor-constructions, đặc trưng của $\operatorname{Hom}(V, W)$ là $\overline{\chi_V}\chi_W$. Phần 1 cho $\frac{1}{|G|}\sum_g \chi_W(g)\overline{\chi_V(g)} = \langle \chi_W, \chi_V \rangle$.
3. Nếu $V$ và $W$ bất khả quy và không tương đương, thì $\operatorname{Hom}_G(V, W) = 0$ theo A6, @thm:ssm-schur. Nếu $f: V \to W$ là một tương đương, thì $\phi \mapsto f \circ \phi$ ánh xạ $\operatorname{End}_G(V)$ lên $\operatorname{Hom}_G(V, W)$, và $\operatorname{End}_G(V) = \mathbb{C}$ theo A6, @prop:ssm-schur-closed. Vậy số chiều bằng $1$. Do đó $\langle \chi_W, \chi_V \rangle$ bằng $0$ hoặc $1$ trong hai trường hợp, đó chính là @thm:chor-orthogonality.
:::

::: solution exr:chor-idempotents-proof
1. Cho $\rho$ và $\sigma$ có các đặc trưng $\chi$ và $\psi$, và cho $\rho$ có bậc $n$. Khi đó $\chi(h)\psi(h^{-1}g) = \sum_{i, j, k}\rho(h)_{ii}\,\sigma(h^{-1})_{jk}\,\sigma(g)_{kj}$. Nếu $\psi \ne \chi$, hệ thức $\frac{1}{|G|}\sum_h \rho(h)_{ii}\sigma(h^{-1})_{jk} = 0$ của chứng minh, với vai trò của $\rho$ và $\sigma$ đổi cho nhau, làm cho trung bình bằng $0$. Nếu $\psi = \chi$, lấy $\sigma = \rho$. Khi đó $\frac{1}{|G|}\sum_h \rho(h)_{ii}\rho(h^{-1})_{jk} = \delta_{ij}\delta_{ik}/n$, và trung bình bằng $\sum_i \rho(g)_{ii}/n = \chi(g)/\chi(1)$.
2. Hệ số của $g$ trong $e_\chi e_\psi$ đến từ các cặp $h \cdot h^{-1}g$:
$$ \frac{\chi(1)\psi(1)}{|G|^2}\sum_h \overline{\chi(h)}\,\overline{\psi(h^{-1}g)}. $$
Theo phần 1, hệ số này bằng $0$ khi $\psi \ne \chi$, và bằng $\frac{\chi(1)^2}{|G|} \cdot \frac{\overline{\chi(g)}}{\chi(1)} = \frac{\chi(1)}{|G|}\overline{\chi(g)}$ khi $\psi = \chi$, tức là hệ số của $g$ trong $e_\chi$.
3. Hệ số của $g$ trong $\sum_\chi e_\chi$ là $\frac{1}{|G|}\sum_\chi \chi(1)\overline{\chi(g)} = \frac{1}{|G|}\overline{\chi_{\mathrm{reg}}(g)}$ theo @cor:chor-regular. Hệ số này bằng $1$ tại $g = 1$ và bằng $0$ ở những chỗ khác, nên tổng bằng $1$.
4. Các hệ số của $e_\chi$ không đổi trên các lớp liên hợp, nên $e_\chi$ thuộc tâm.
:::

::: solution exr:chor-fourier-proof
1. Vì $f$ là một hàm lớp, $\rho(h)\hat{f}(\rho)\rho(h)^{-1} = \sum_g f(g)\rho(hgh^{-1}) = \hat{f}(\rho)$. Theo A6, @prop:ssm-schur-closed, $\hat{f}(\rho) = cI$, và $\chi(1)c = \sum_g f(g)\chi(g) = |G|\langle f, \overline{\chi} \rangle$.
2. Công thức nghịch đảo cho $f(g) = \frac{1}{|G|}\sum_\rho \chi_\rho(1)c_\rho\chi_\rho(g^{-1}) = \sum_\rho \langle f, \overline{\chi_\rho} \rangle\overline{\chi_\rho}(g)$. Hàm $\overline{\chi_\rho}$ là đặc trưng của biểu diễn đối ngẫu, và biểu diễn này bất khả quy, vì chuẩn của nó bằng $1$. Đối ngẫu của đối ngẫu lại là $\rho$, nên $\rho \mapsto \rho^{*}$ hoán vị các lớp, và tổng bằng $\sum_\chi \langle f, \chi \rangle\chi$.
3. Với $f$ là hàm chỉ thị của các phép phản xạ, $\sum_g |f(g)|^2 = 3$. Theo phần 1, $\hat{f}(1) = 3$, $\hat{f}(\operatorname{sgn}) = -3$ và $\hat{f}(\chi) = 0$, vì $\chi$ bằng $0$ tại các phép phản xạ. Mỗi phép phản xạ là nghịch đảo của chính nó và $f$ nhận giá trị thực, nên $f^{*} = f$. Vế phải là $\frac{1}{6}(9 + 9 + 2 \cdot 0) = 3$.
:::

::: solution exr:chor-virtual-proof
1. Nếu $\theta \in R(G)$, các hệ số $\langle \theta, \chi \rangle$ của nó là số nguyên. Ngược lại, $\theta = \sum_\chi \langle \theta, \chi \rangle\chi$ theo @thm:chor-basis, nên các tích trong nguyên đưa $\theta$ vào $R(G)$.
2. $\sum_\chi a_\chi^2 = 2$ với các số nguyên $a_\chi$ buộc đúng hai hệ số bằng $\pm 1$ và các hệ số còn lại bằng $0$.
3. $\chi_3^2 = 9, 1, 1, 0, 1$. Trừ đi $1$, $\chi_2 = 2, 0, 2, -1, 0$ và $\chi_3 = 3, 1, -1, 0, -1$ theo từng lớp để được $\theta = 3, -1, -1, 0, 1$. Nó nằm trong $R(S_4)$, chuẩn của nó là $\frac{1}{24}(9 + 6 + 3 + 0 + 6) = 1$, và $\theta(1) = 3 > 0$. Vậy nó bất khả quy theo @prop:chor-virtual-irreducible. Nó chính là $\chi_3'$.
:::

::: solution exr:chor-group-determinant
1. $\rho_{\mathrm{reg}}(k)$ có số $1$ ở hàng $kh$ và cột $h$. Vậy hệ số $(g, h)$ của $\sum_k x_k\rho_{\mathrm{reg}}(k)$ là $x_k$ với $kh = g$, tức là $x_{gh^{-1}}$.
2. Theo @cor:chor-regular và @cor:chor-determines, $\rho_{\mathrm{reg}}$ tương đương với tổng trực tiếp của $d_\rho$ bản sao của mỗi $\rho$. Vậy có $P$ sao cho $P^{-1}\rho_{\mathrm{reg}}(k)P$ chéo khối với mọi $k$, với các khối $\rho(k)$. Khi đó $P^{-1}(\sum_k x_k\rho_{\mathrm{reg}}(k))P$ chéo khối với các khối $\sum_k x_k\rho(k)$, và định thức bằng tích các định thức của các khối.
3. Với $G$ abel, mọi $\rho$ là một đặc trưng tuyến tính $\lambda$ với $d_\rho = 1$ (@thm:rgal-abelian-degree-one), và $\det(\sum_g x_g\lambda(g)) = \sum_g \lambda(g)x_g$.
4. $\Theta(S_3) = (\sum_g x_g)(\sum_g \operatorname{sgn}(g)x_g)\Phi^2$ với $\Phi = \det(\sum_g x_g\rho(g))$ cho mặt phẳng, một dạng bậc $2$. Tổng các bậc là $1 + 1 + 4 = 6$. Khi $x_g = 0$ trên các phép phản xạ, $\Phi = \det(x_1I + x_r\rho(r) + x_{r^2}\rho(r)^2)$. Trong một cơ sở gồm các vectơ riêng của $\rho(r)$, với các trị riêng $\omega$ và $\omega^2$, ma trận là ma trận chéo, và $\Phi = (x_1 + \omega x_r + \omega^2 x_{r^2})(x_1 + \omega^2 x_r + \omega x_{r^2})$.
:::

::: solution exr:chor-basis-fourier
1. Vì $\overline{\varphi}$ không đổi trên các lớp liên hợp, $\rho(h)\rho_\varphi\rho(h)^{-1} = \sum_g \overline{\varphi(g)}\rho(hgh^{-1}) = \rho_\varphi$. Theo A6, @prop:ssm-schur-closed, $\rho_\varphi = \lambda I$, và $n\lambda = \sum_g \overline{\varphi(g)}\chi(g) = |G|\langle \chi, \varphi \rangle$.
2. Theo phần 1, $\rho_\varphi = 0$ với mọi $\rho$ bất khả quy. Theo định lý Maschke (Chương 2), mỗi biểu diễn $\sigma$ tương đương với một tổng trực tiếp các biểu diễn bất khả quy, và $\sigma_\varphi$ là tổng tương ứng của các $\rho_\varphi$, nên bằng $0$.
3. Với biểu diễn chính quy, $0 = \sum_g \overline{\varphi(g)}\,g \cdot 1 = \sum_g \overline{\varphi(g)}\,g$. Các phần tử $g$ là một cơ sở của $\mathbb{C}[G]$, nên $\varphi = 0$. Vậy phần bù trực giao của không gian sinh bởi $\operatorname{Irr}(G)$ trong $\mathcal{C}(G)$ bằng $0$, và $\operatorname{Irr}(G)$ sinh ra $\mathcal{C}(G)$. Cùng với @thm:chor-orthogonality, nó là một cơ sở trực chuẩn, và số lớp liên hợp bằng $|\operatorname{Irr}(G)|$, mà không cần dùng A6, Chương 11.
:::
