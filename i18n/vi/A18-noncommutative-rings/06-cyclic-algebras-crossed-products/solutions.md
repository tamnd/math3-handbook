---
title: "Lời giải"
source: content/A18-noncommutative-rings/06-cyclic-algebras-crossed-products/solutions.md
source_hash: "2226b7d4"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:divr-opening
1. $u \theta^2 = \sigma(\theta)^2 u = (\theta^2 - 2)^2 u = (\theta^4 - 4\theta^2 + 4) u = (3 - \theta - \theta^2) u$, với $\theta^4 = 3\theta^2 - \theta - 1$.
2. Theo @ex:divr-opening-powers với $c = \theta^2$, ta có $(\theta^2 u)^3 = 2 N(\theta^2) = 2 N(\theta)^2 = 2$.
3. $(z j)^2 = z \, j z \, j = z \bar z \, j^2 = -\lvert z \rvert^2$. Số này không bao giờ bằng $1$, vì nó là một số thực $\leq 0$.
:::

::: answer chk:divr-artin
1. $N(3 + \sqrt 2) = (3 + \sqrt 2)(3 - \sqrt 2) = 7$ và $\operatorname{Tr}(3 + \sqrt 2) = 6$.
2. Với $G = \{1\}$, trường cố định là $K$, định lý nói rằng $[K : K] = 1$, và $N(a) = \operatorname{Tr}(a) = a$.
3. $c_1 = 1$, $c_2 = -1$ với $\sigma_1 = \sigma_2 = 1$. Bổ đề đòi hỏi các tự đẳng cấu đôi một khác nhau, còn ở đây hai tự đẳng cấu bằng nhau.
:::

::: answer chk:divr-crossed-product
1. Với $\sigma = \tau = \rho$ và $\sigma^2 = 1$, vế trái là $c(\sigma, \sigma) \, c(1, \sigma) = b$, và vế phải là $\sigma(c(\sigma, \sigma)) \, c(\sigma, 1) = \sigma(b) = b$, vì $b \in F$.
2. $u_{\sigma^{-1}} u_\sigma = c(\sigma^{-1}, \sigma) \, u_1 = c(\sigma^{-1}, \sigma) \, c(1, 1)$, một phần tử khác không của $K$. Vậy phần tử $v$ đã cho thỏa $v u_\sigma = 1$. Khi đó $y \mapsto u_\sigma y$ là đơn ánh, vì $u_\sigma y = 0$ cho $y = v u_\sigma y = 0$. Vì $A$ hữu hạn chiều, ánh xạ này cũng là toàn ánh, nên $u_\sigma z = 1$ với một $z$ nào đó, và $v = v u_\sigma z = z$.
3. Nếu không có điều kiện này, thì kết luận sai. Với $n = 1$, $K = F$ và $G = \{1\}$, đại số $A = M_2(F)$ là đại số đơn tâm và chứa $K$, nhưng nó không phải là $(F, \{1\}, c) = F$. Trong chứng minh, $\dim_F A = n^2$ cho $C_A(K) = K$ qua A6, @prop:csa-maximal-subfield, và điều kiện này làm cho các $u_\sigma$ là một cơ sở.
:::

::: answer chk:divr-factor-sets
1. $c'(\sigma, \sigma) = d(\sigma) \, \sigma(d(\sigma)) \, d(1)^{-1} \, c_b(\sigma, \sigma) = a \, \sigma(a) \, b = N(a) \, b$. Các giá trị khác vẫn bằng $1$, chẳng hạn $c'(1, \sigma) = d(1) \, d(\sigma) \, d(\sigma)^{-1} = 1$.
2. $\Phi(u_\sigma) = \sigma$ đưa $1 \mapsto 1$ và $\sqrt 2 \mapsto -\sqrt 2$, nên ma trận của nó là $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.
3. Một hệ nhân tử nhận giá trị trong $K^\times$, và $0 \notin K^\times$. Với $b = 0$, các quy tắc cho $u^n = 0$. Khi đó không gian sinh bởi $K u + \dots + K u^{n-1}$ là một iđêan hai phía, vì $u^n = 0$, và iđêan này không chứa $1$. Vậy với $n \geq 2$, đại số không phải là đại số đơn. Các phép kiểm tra kiểm tra rằng `NewCyclic` từ chối $b = 0$.
:::

::: answer chk:divr-cyclic
1. $1 = N(1)$ là một chuẩn, nên phần 1 của @thm:divr-norm-criterion áp dụng được. Hoặc trực tiếp: $c_1$ là hằng số $1$, và @prop:divr-split áp dụng được.
2. Với $f \in F^\times$, ta có $N(f) = f^n$. Vậy $b f^n = b N(f)$, và @eq:divr-change-b cho đẳng cấu cần tìm.
3. Không. $2 = 1^2 + 1^2 = N(1 + i)$, nên đại số này đẳng cấu với $M_2(\mathbb{Q})$.
:::

::: answer chk:divr-degree-three
1. $N(2 + 2\theta) = N(2) \, N(1 + \theta) = 8 \cdot (-1) = -8$, nên $v_2 = 3$.
2. Phép rút gọn cho $X^3 + X^2 + 1$, vì $-2 \equiv 0$ và $-1 \equiv 1$. Các giá trị của đa thức này tại $0$ và tại $1$ là $1$ và $1 + 1 + 1 = 1$ trong $\mathbb{F}_2$.
3. Có. $16 = 2 \cdot 8 = 2 \, N(2)$, nên đại số này đẳng cấu với $(K/\mathbb{Q}, \sigma, 2)$ theo @eq:divr-change-b, và $(K/\mathbb{Q}, \sigma, 2)$ là một đại số chia theo @prop:divr-degree-three.
:::

::: answer chk:divr-laurent
1. $t i t^{-1} = \sigma(i) = -i$, và $(1 + t)^{-1} = 1 - t + t^2 - t^3 + \cdots$.
2. Phép dịch vòng có cấp $3$. Tổng $x_1 + x_2 + x_3$ và tích $x_1 x_2 x_3$ nằm trong trường cố định và không nằm trong $k$.
3. $\operatorname{ord}(f) + \operatorname{ord}(f^{-1}) = \operatorname{ord}(f f^{-1}) = \operatorname{ord}(1) = 0$.
:::

::: answer chk:divr-small-degree
1. $\mathbb{C} = \mathbb{R}(i)$ với $i^2 = -1$, nên $a = -1$ và $b = -1$: $\mathbb{H} \cong (-1, -1)_{\mathbb{R}}$.
2. $F[x]$ là một vành con của vành chia $D$, và một vành chia không có ước của không.
3. Có. Nếu $x^2 - 2y^2 = 3$ có một nghiệm hữu tỉ, thì khử mẫu số sẽ cho các số nguyên với $x^2 - 2y^2 = 3z^2$ và không có ước chung. Theo môđulô $3$, đẳng thức này là $x^2 + y^2 \equiv 0$, nên $3$ chia hết $x$ và $y$, rồi $3$ chia hết $z$. Vậy $3$ không phải là chuẩn, và phần 3 của @thm:divr-norm-criterion áp dụng được.
:::

::: answer chk:divr-next
1. $\mathbb{C} \subseteq \mathbb{H}$ có bậc $2$ trên $\mathbb{R}$, và $\{1, \text{phép liên hợp}\}$ là một nhóm gồm $2$ tự đẳng cấu có trường cố định $\mathbb{R}$. Thật vậy, $\mathbb{H} = (\mathbb{C}/\mathbb{R}, \sigma, -1)$ theo @ex:divr-hamilton.
2. $n = 8$, $9$ và $16$.
:::

## Bài tập

::: solution exr:divr-cubic-product
$(1 + u)(1 + \theta) = 1 + \theta + u + u\theta = (1 + \theta) + u + (\theta^2 - 2) u = (1 + \theta) + (\theta^2 - 1) u$. Vậy $a_0 = 1 + \theta$, $a_1 = \theta^2 - 1$ và $a_2 = 0$. Các phép kiểm tra trong `examples/A18/cyclic` kiểm tra tích này.
:::

::: solution exr:divr-center
Cho $z = \sum_{i=0}^{n-1} z_i u^i$ là một phần tử tâm. Với $a \in K$, ta có $z a = \sum_i z_i \sigma^i(a) u^i$ và $a z = \sum_i a z_i u^i$, nên $z_i (\sigma^i(a) - a) = 0$. Với $0 < i < n$, ta có $\sigma^i \neq 1$, nên có một $a$ nào đó với $\sigma^i(a) \neq a$, và $z_i = 0$. Vậy $z = z_0 \in K$. Khi đó $u z_0 = \sigma(z_0) u$ và $z_0 u$ bằng nhau, nên $\sigma(z_0) = z_0$ và $z_0 \in F$. Ngược lại, mỗi $f \in F$ giao hoán với $K$ và với $u$, nên giao hoán với toàn bộ $A$. Tâm là $F$.
:::

::: solution exr:divr-three-squares
Giả sử $3 = (x/z)^2 + (y/z)^2$ với các số nguyên $x, y, z$, $z > 0$. Khi đó $x^2 + y^2 = 3z^2$, và ta có thể lấy $x, y, z$ không có ước nguyên tố chung. Các số chính phương theo môđulô $3$ là $0$ và $1$, nên $x^2 + y^2 \equiv 0$ buộc $x \equiv y \equiv 0 \pmod 3$. Khi đó $9$ chia hết $3z^2$, nên $3$ chia hết $z$, và điều này mâu thuẫn với cách chọn $x, y, z$.
:::

::: solution exr:divr-u-invertible
Vì $b \in F$ là phần tử tâm và $u^n = b$, phần tử $v = b^{-1} u^{n-1}$ thỏa $u v = b^{-1} u^n = 1$ và $v u = b^{-1} u^n = 1$. Vậy $u^{-1} = b^{-1} u^{n-1}$. Với $n = 1$, đẳng thức này là $u^{-1} = b^{-1}$, và điều này đúng vì $u = b$.
:::

::: solution exr:divr-norm-change
Cho $w = a u$. Khi đó $w x = a \, \sigma(x) u = \sigma(x) w$ với $x \in K$, và $w^n = N(a) \, b$ theo @eq:divr-cu-power. Ngoài ra, $w^i = a \, \sigma(a) \cdots \sigma^{i-1}(a) \, u^i$ với một hệ số khác không, nên $1, w, \dots, w^{n-1}$ là một cơ sở của $A$ trên $K$, và ánh xạ $\chi(\sum_i x_i u'^i) = \sum_i x_i w^i$ là song ánh và $F$-tuyến tính. Trong $A'$, tích của $x u'^i$ và $y u'^j$ là $x \sigma^i(y) u'^{i+j}$, với $u'^n = b N(a)$. Trong $A$, tích của $x w^i$ và $y w^j$ là $x \sigma^i(y) w^{i+j}$, với $w^n = b N(a)$. Vậy $\chi$ có tính nhân, và nó là một đẳng cấu. Các phép kiểm tra kiểm tra $\chi$ trên các phần tử ngẫu nhiên với $n = 3$.

Người kiểm tra lời giải tìm hai sự kiện mà chứng minh cần: $w$ đổi chỗ với $K$ theo $\sigma$, và $1, w, \dots, w^{n-1}$ là một cơ sở.
:::

::: solution exr:divr-opposite
Ta viết $x * y = y x$ cho phép nhân của $A^{\mathrm{op}}$, trong đó $A = (K/F, \sigma, b)$. Trường $K$ là một trường con của $A^{\mathrm{op}}$, vì $K$ giao hoán. Cho $w = u^{-1}$. Với $a \in K$, đẳng thức $a = u^{-1} \sigma(a) u$ cho $a u^{-1} = u^{-1} \sigma(a)$, tức là
$$ w * a = a u^{-1} = u^{-1} \sigma(a) = \sigma(a) * w . $$
Các lũy thừa của $w$ trong $A^{\mathrm{op}}$ là $w^{*i} = u^{-i}$, và $w^{*n} = u^{-n} = b^{-1}$. Trong $A^{\mathrm{op}}$, $K$-không gian con trái sinh bởi $u^{-i}$ là $\{u^{-i} a : a \in K\} = K u^{-i} = K u^{n-i}$, nên $1, w, \dots, w^{*(n-1)}$ là một cơ sở của $A^{\mathrm{op}}$ trên $K$. Như trong @exr:divr-norm-change, $\sum_i x_i v^i \mapsto \sum_i x_i * w^{*i}$ là một đẳng cấu từ $(K/F, \sigma, b^{-1})$ lên $A^{\mathrm{op}}$. Các phép kiểm tra kiểm tra rằng $a u^i \mapsto v^{-i} a$ đảo ngược các tích từ $A$ sang $(K/F, \sigma, b^{-1})$, và đây là cùng một khẳng định.
:::

::: solution exr:divr-seventh-roots
Cho $\zeta$ là một căn nguyên thủy bậc $7$ của $1$ và $\theta = \zeta + \zeta^{-1}$. Khi đó $\theta^2 = \zeta^2 + 2 + \zeta^{-2}$ và $\theta^3 = \zeta^3 + 3\zeta + 3\zeta^{-1} + \zeta^{-3}$, nên
$$ \theta^3 + \theta^2 - 2\theta - 1 = \zeta^{-3} + \zeta^{-2} + \zeta^{-1} + 1 + \zeta + \zeta^2 + \zeta^3 = \zeta^{-3} \, \frac{\zeta^7 - 1}{\zeta - 1} = 0 . $$
Vì $7$ là số nguyên tố, $\zeta^j$ là căn nguyên thủy với $j = 1, 2, 3$, nên mỗi $\theta_j$ là một nghiệm. Hàm cosin giảm ngặt trên $[0, \pi]$, và $2\pi j/7$ nằm trong $(0, \pi)$ với $j = 1, 2, 3$, nên ba nghiệm này đôi một khác nhau. Một đa thức bậc ba có nhiều nhất ba nghiệm, nên đây là tất cả các nghiệm. Cuối cùng, $\theta_j^2 - 2 = \zeta^{2j} + \zeta^{-2j} = \theta_{2j}$, và điều này cho $\theta_1 \mapsto \theta_2 \mapsto \theta_4 = \theta_3 \mapsto \theta_6 = \theta_1$.
:::

::: solution exr:divr-eight
Cho $w = u/2$. Theo @eq:divr-cu-power, $w^3 = N(\tfrac12) \cdot 8 = \tfrac18 \cdot 8 = 1$. Vì $w$ giao hoán với chính nó,
$$ \bigl(1 - \tfrac12 u\bigr)\bigl(1 + \tfrac12 u + \tfrac14 u^2\bigr) = 1 - w^3 = 0 , $$
và cả hai nhân tử đều khác không, vì $1, u, u^2$ độc lập trên $K$. Các phép kiểm tra kiểm tra tích này, và kiểm tra rằng chuẩn rút gọn của $1 - \tfrac12 u$ bằng $0$. Theo phần 1 của @thm:divr-norm-criterion, đại số này là $M_3(\mathbb{Q})$, vì $8 = N(2)$.
:::

::: solution exr:divr-fixed-field
Mỗi $\sigma \in G$ giữ cố định $F$, nên $F \subseteq K^G$. Theo @thm:divr-artin, $[K : K^G] = n$. Theo công thức tháp, $n = [K : F] = [K : K^G] \, [K^G : F] = n \, [K^G : F]$, nên $[K^G : F] = 1$ và $F = K^G$.
:::

::: solution exr:divr-no-quaternions
Theo @prop:divr-laurent, $D \cong (L/Z, \sigma, s)$ với $L = \mathbb{C}((s))$, một đại số chia tâm có số chiều $4$ trên $Z$. Giả sử có $I, J$ như vậy. Một bình phương trong $Z$ có hệ số dẫn đầu dương, nên $-1$ không phải là một bình phương trong $Z$, và $Z[I] \cong Z[X]/(X^2 + 1) \cong L$ là một trường. Định lý Skolem-Noether (A6, @thm:csa-skolem-noether), áp dụng cho hai phép nhúng $L \to D$ với $i \mapsto i$ và $i \mapsto I$, cho một phần tử khả nghịch $g$ với $g i g^{-1} = I$. Ta thay $I, J$ bằng $g^{-1} I g = i$ và $g^{-1} J g$. Vậy ta có thể lấy $I = i$.

Ta viết $J = \alpha + \beta t$ với $\alpha, \beta \in L$. Khi đó $J i = \alpha i - i \beta t$ và $-i J = -i\alpha - i \beta t$, nên $IJ = -JI$ cho $\alpha = 0$, và $J = \beta t$. Ta viết $\beta = \beta_1 + i \beta_2$ với $\beta_1, \beta_2 \in \mathbb{R}((s))$. Khi đó
$$ J^2 = \beta \, t \beta \, t = \beta \, \sigma(\beta) \, s = (\beta_1^2 + \beta_2^2) \, s . $$
Vậy $J^2 = -1$ cho $\beta_1^2 + \beta_2^2 = -s^{-1}$. Ở đây $\beta \neq 0$. Các số khác không trong hai số $\beta_1^2$ và $\beta_2^2$ có cấp chẵn và hệ số dẫn đầu dương, nên không có sự triệt tiêu nào xảy ra. Vậy $\beta_1^2 + \beta_2^2$ có cấp chẵn, bằng cấp nhỏ nhất trong các cấp đó. Nhưng $-s^{-1}$ có cấp $-1$. Mâu thuẫn này chỉ ra rằng $D$ không chứa một bản sao nào của $\mathbb{H}$.

Bước $I = i$ cần sự kiện rằng $Z[I]$ là một trường đẳng cấu với $L$.
:::

::: solution exr:divr-square-element
Ta viết $y = y_0 + p$ với $p = y_1 i + y_2 j + y_3 ij$. Từ $ji = -ij$, ta được $(ij)^2 = -i^2 j^2 = -ab$, và $i(ij) + (ij)i = aj - aj = 0$, $j(ij) + (ij)j = -bi + bi = 0$, $ij + ji = 0$. Vậy
$$ p^2 = a y_1^2 + b y_2^2 - ab y_3^2 \in F , \qquad y^2 = y_0^2 + p^2 + 2 y_0 p . $$
Vì $1, i, j, ij$ độc lập và $2 \neq 0$, ta có $y^2 \in F$ khi và chỉ khi $y_0 p = 0$. Điều kiện $y \notin F$ nghĩa là $p \neq 0$. Vậy $y \notin F$ và $y^2 \in F$ khi và chỉ khi $y_0 = 0$ và $p \neq 0$. Khi đó $y^2 = a y_1^2 + b y_2^2 - ab y_3^2$.
:::

::: solution exr:divr-zero-divisor-search
1. $5 = N(1 + 2i)$. Với $u' = (1 + 2i)^{-1} u = \tfrac15 (1 - 2i) u$, ta có $u'^2 = N(\tfrac15(1 - 2i)) \cdot 5 = 1$, nên $(1 - u')(1 + u') = 0$. Nhân với $25$, ta được
$$ \bigl(5 - (1 - 2i) u\bigr)\bigl(5 + (1 - 2i) u\bigr) = 25 - (1 - 2i)(1 + 2i) \cdot 5 = 0 . $$
2. Phép kiểm tra `TestSplitCases` trong `examples/A18/cyclic` chạy qua $5^4 = 625$ phần tử và không tìm thấy ước của không nào. Phần cốt lõi của nó là vòng lặp dưới đây. Ở đây `G` là $\mathbb{Q}(i)$ với phép liên hợp phức, `q(3, 1)` là số hữu tỉ $3$, và `IsZeroDivisor` kiểm tra xem ma trận của $y \mapsto x y$ trên $\mathbb{Q}$ có định thức bằng $0$ hay không.

```go file=examples/A18/cyclic/cyclic_test.go region=search
C, _ := NewCyclic(G, q(3, 1))
found := 0
for a0 := int64(-2); a0 <= 2; a0++ {
    for a1 := int64(-2); a1 <= 2; a1++ {
        for b0 := int64(-2); b0 <= 2; b0++ {
            for b1 := int64(-2); b1 <= 2; b1++ {
                z := C.Zero()
                z[0], z[1] = G.FromInts(a0, a1), G.FromInts(b0, b1)
                if !C.IsZero(z) && C.IsZeroDivisor(z) {
                    found++
                }
            }
        }
    }
}
```

3. Phép tìm kiếm chỉ thấy hữu hạn phần tử, còn đại số có vô hạn phần tử. @ex:divr-gaussian bao quát mọi phần tử. Ta cũng có thể thấy điều này bằng tay: $(\alpha + \beta u)(\sigma(\alpha) - \beta u) = N(\alpha) - 3 N(\beta)$ với $\alpha, \beta \in K$, và $N(\alpha) = 3 N(\beta)$ với $\beta \neq 0$ sẽ làm cho $3 = N(\alpha/\beta)$ là một tổng của hai bình phương, điều mà @exr:divr-three-squares loại trừ.
:::

::: solution exr:divr-tensor
1. Ánh xạ này là một đồng cấu $F$-đại số, vì $\tau$ có tính nhân. Ảnh của nó là một $K$-không gian con của $K^n$, vì $(x \otimes 1)z$ được đưa tới $x$ nhân với ảnh của $z$. Nếu ảnh nhỏ hơn $K^n$, thì một dạng $K$-tuyến tính khác không $(c_\tau)$ sẽ triệt tiêu trên ảnh: $\sum_\tau c_\tau \, x \, \tau(y) = 0$ với mọi $x, y$. Với $x = 1$, điều này mâu thuẫn với @prop:divr-independence. Vậy $\varphi$ là toàn ánh. Cả hai vế đều có số chiều $n^2$ trên $F$, nên $\varphi$ là song ánh.
2. $e^2 = e$, vì $(1, 0, \dots, 0)$ là lũy đẳng. Cả $(x \otimes 1) e$ và $(1 \otimes x) e$ đều được đưa tới $(x, 0, \dots, 0)$, vì thành phần tại $\tau = 1$ của $\varphi(1 \otimes x)$ là $x$.
3. Phép liên hợp bởi $u^i \otimes u'^j$ tác động lên $K \otimes K$ như $\sigma^i \otimes \sigma^j$. Vì $G$ là nhóm abel, $\sigma^i(x) \, \tau\sigma^j(y) = \sigma^i\bigl(x \, \rho(y)\bigr)$ với $\rho = \sigma^{-i}\tau\sigma^j = \tau \sigma^{j-i}$. Vậy thành phần tại $\tau$ của $\varphi((\sigma^i \otimes \sigma^j) z)$ là ảnh qua $\sigma^i$ của thành phần của $\varphi(z)$ tại $\tau\sigma^{j-i}$. Với $z = e$, thành phần này khác không chỉ khi $\tau = \sigma^{i-j}$. Do đó $(\sigma^i \otimes \sigma^j)(e) = e_{\sigma^{i-j}}$, phần tử lũy đẳng có số $1$ tại $\sigma^{i-j}$. Với $i = j$, điều này cho $w e w^{-1} = e$. Với $i \neq j$, ta có $e (u^i \otimes u'^j) e = e \, e_{\sigma^{i-j}} (u^i \otimes u'^j) = 0$, vì $e \, e_{\sigma^{i-j}} = 0$.
4. $R$ được sinh trên $K \otimes K$ bởi các $u^i \otimes u'^j$, và $e (K \otimes K) = (K \otimes 1) e$ theo bước 2. Theo bước 3, chỉ các số hạng với $i = j$ còn lại trong $e R e$, và $u^i \otimes u'^i = w^i$. Vậy $e R e$ được sinh trên $(K \otimes 1) e$ bởi các $e w^i$, $0 \leq i < n$, và $\dim_F e R e \leq n^2$. Trong vành $e R e$ có đơn vị $e$, phần tử $W = e w$ thỏa $W (x \otimes 1) e = (\sigma(x) \otimes 1) e \, W$ và $W^n = (u^n \otimes u'^n) e = b b' e$. Vậy $\sum_i x_i v^i \mapsto \sum_i (x_i \otimes 1) e \, W^i$ là một đồng cấu từ $C$. Đồng cấu này đưa $1$ tới $e \neq 0$, và $C$ là đại số đơn, nên nó là đơn ánh. Vì $\dim_F C = n^2 \geq \dim_F e R e$, nó là một đẳng cấu.
5. $R$ là đại số đơn tâm trên $F$ (A6, @thm:csa-tensor), nên $R \cong M_r(D) = \operatorname{End}_D(V)$ với $V = D^r$, một $D$-không gian phải. Phần tử lũy đẳng $e$ trở thành một phép chiếu $P$ có ảnh $W \neq 0$ với số chiều $k \geq 1$, và $V = W \oplus \ker P$. Phép thu hẹp $g \mapsto g|_W$ là một đẳng cấu từ $P \operatorname{End}_D(V) P$ lên $\operatorname{End}_D(W)$, với ánh xạ ngược $h \mapsto h P$. Vậy $C \cong e R e \cong M_k(D)$. Khi đó $M_r(C) \cong M_{rk}(D) \cong M_k(R)$, và $R$ và $C$ tương đương Brauer với nhau (A6, @def:csa-brauer-equivalence).

Với $K = \mathbb{Q}(i)$, ta tìm được $e = \tfrac12 (1 \otimes 1 - i \otimes i)$. Các phép kiểm tra kiểm tra các bước 2 đến 4 với $n = 2$ và sáu cặp $(b, b')$, trong đó có $(-1, -1)$ và $(3, 5)$, với $\dim_{\mathbb{Q}} e R e = 4$.
:::

::: solution exr:divr-finite-field
Theo @thm:divr-crossed-product, $A = (K, G, c)$ là đại số đơn tâm trên $F$ có số chiều $n^2$, và theo định lý Wedderburn (A6, @thm:artw-wedderburn), $A \cong M_r(D)$ với một vành chia $D$. Vì $A$ hữu hạn, $D$ hữu hạn, và theo định lý nhỏ Wedderburn (A6, @thm:csa-little-wedderburn), $D$ là một trường. Tâm của $M_r(D)$ là $D$, và tâm của $A$ là $F$, nên $D \cong F$ và $\dim_F D = 1$. Vậy $n^2 = r^2$, $r = n$ và $A \cong M_n(F)$.
:::

::: solution exr:divr-reduced-norm
1. $R_x$ là $K$-tuyến tính, vì $(a y) x = a (y x)$. Với @eq:divr-cyclic-rules và $u^3 = b$, ta có
$$ 1 \cdot x = a + p u + q u^2 , \quad u x = b \sigma(q) + \sigma(a) u + \sigma(p) u^2 , \quad u^2 x = b \sigma^2(p) + b \sigma^2(q) u + \sigma^2(a) u^2 . $$
Vậy ma trận, với các ảnh là các hàng, là
$$ \begin{pmatrix} a & p & q \\ b \sigma(q) & \sigma(a) & \sigma(p) \\ b \sigma^2(p) & b \sigma^2(q) & \sigma^2(a) \end{pmatrix} . $$
2. Khai triển theo hàng thứ nhất cho
$$ N(a) + b N(p) + b^2 N(q) - b \bigl( a \sigma(p) \sigma^2(q) + \sigma(a) \sigma^2(p) q + \sigma^2(a) p \sigma(q) \bigr) . $$
Ba số hạng cuối là $y, \sigma(y), \sigma^2(y)$ với $y = a \sigma(p) \sigma^2(q)$, nên tổng của chúng là $\operatorname{Tr}(y)$. Các chuẩn và các vết nằm trong $F$, nên $\operatorname{Nrd}(x) \in F$.
3. Nếu $x$ là một phần tử khả nghịch, thì $R_{x^{-1}}$ là ánh xạ ngược của $R_x$, nên $\operatorname{Nrd}(x) \neq 0$. Nếu $\operatorname{Nrd}(x) \neq 0$, thì $R_x$ là song ánh, nên $y x = 1$ với một $y$ nào đó. Khi đó $R_x(x y - 1) = x y x - x = 0$, và vì $R_x$ là đơn ánh, $x y = 1$.
4. Với $b = 2$, đại số này là một đại số chia theo @prop:divr-degree-three. Vậy mọi $x \neq 0$ là một phần tử khả nghịch, và $\operatorname{Nrd}(x) \neq 0$ theo phần 3. Theo phần 2, đây chính là khẳng định cần chứng minh.

Các phép kiểm tra so sánh định thức trên $K$ với công thức của phần 2 trên các phần tử ngẫu nhiên. Chúng cũng kiểm tra rằng định thức trên $\mathbb{Q}$ của $R_x$ bằng $\operatorname{Nrd}(x)^3$.
:::

::: solution exr:divr-lean
```lean
example (x y : Quaternion ℝ) (h : x * y = 0) : x = 0 ∨ y = 0 := by
  have h2 : Quaternion.normSq x * Quaternion.normSq y = 0 := by
    rw [← map_mul Quaternion.normSq x y, h, map_zero]
  rcases mul_eq_zero.mp h2 with hx | hy
  · exact Or.inl (Quaternion.normSq_eq_zero.mp hx)
  · exact Or.inr (Quaternion.normSq_eq_zero.mp hy)
```

`Quaternion.normSq` là một đồng cấu vị nhóm có phần tử không, nên `map_mul` biến tích của các chuẩn thành chuẩn của $x y$, và `map_zero` cho $0$. Trong $\mathbb{R}$, một tích bằng $0$ chỉ khi có một nhân tử bằng $0$, và đó là `mul_eq_zero`. Chuẩn của một quaternion bằng $0$ chỉ với quaternion $0$, và đó là `Quaternion.normSq_eq_zero`. Mathlib cũng có một cấu trúc vành chia trên `Quaternion ℝ`. Với cấu trúc đó, `mul_eq_zero.mp h` cho ngay khẳng định, nhưng bài tập đòi hỏi lập luận qua chuẩn.
:::
