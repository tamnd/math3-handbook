---
title: Lời giải
source: content/A5-galois-theory/01-field-extensions/solutions.md
source_hash: "47e98eb2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fext-examples
1. Nhân với $1 + \sqrt 2$: $1/(1 - \sqrt 2) = (1 + \sqrt 2)/(1 - 2) = -1 - \sqrt 2$.
2. $(\sqrt 2 + \sqrt 3)^2 = 5 + 2\sqrt 6$, và $(\sqrt 2 + \sqrt 6)\sqrt 3 = \sqrt 6 + \sqrt{18} = 3\sqrt 2 + \sqrt 6$.
3. $(1 + \theta)^3 = 1 + 3\theta + 3\theta^2 + \theta^3 = 3 + 3\theta + 3\theta^2$.
4. $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$, vì $1 + 1 = 0$ và $\alpha^2 = \alpha + 1$. Và $\alpha(\alpha + 1) = \alpha^2 + \alpha = 1$, nên $\alpha^{-1} = \alpha + 1$.
:::

::: answer chk:fext-extensions
1. Không, vì $i$ không phải là số thực. Có: nó là một tập con của $\mathbb{C}$ đóng với các phép toán trường.
2. Cả hai đều là 1, với cơ sở $1$.
3. $\mathbb{F}_4/\mathbb{F}_2$.
4. Giao $E$ là một trường nằm giữa $\mathbb{Q}$ và $\mathbb{Q}(\sqrt 2)$, nên nó là một không gian con có số chiều 1 hoặc 2 của $\mathbb{Q}(\sqrt 2)$. Số chiều 2 sẽ cho $E = \mathbb{Q}(\sqrt 2)$ và $\sqrt 2 \in \mathbb{Q}(\sqrt 3)$, điều mà @exr:fext-sqrt6-sqrt3 loại trừ. Vậy $E$ có số chiều 1, và $E = \mathbb{Q}$.
:::

::: answer chk:fext-adjoin
1. $\sqrt 6 = \sqrt 2 \cdot \sqrt 3$ nằm trong vế trái, và $\sqrt 3 = \sqrt 6/\sqrt 2$ nằm trong vế phải. Vậy mỗi trường chứa các phần tử sinh của trường kia.
2. Có. Chứng minh của @prop:fext-sqrt2-sqrt3 vẫn đúng khi thay $\sqrt 3$ bằng $-\sqrt 3$, vì $\mathbb{Q}(\sqrt 2, -\sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$.
3. $\mathbb{R}(i) = \mathbb{C}$, vì mọi $a + bi$ được dựng từ $a$, $b$ và $i$.
:::

::: answer chk:fext-algebraic
1. Trên $\mathbb{Q}$, nó là $x^2 - 5$, đa thức không có nghiệm hữu tỉ. Trên $\mathbb{Q}(\sqrt 5)$, nó là $x - \sqrt 5$.
2. 5, vì $x^5 - 3$ bất khả quy theo tiêu chuẩn Eisenstein tại 3.
3. Có: $\sqrt 2$ là một nghiệm của $x^2 - 2$. Có: $\pi$ là một nghiệm của $x^2 - \pi^2$, một đa thức có hệ số trong $\mathbb{Q}(\pi^2)$.
4. $x^4 - 2$ bất khả quy theo tiêu chuẩn Eisenstein tại 2, nên bậc là 4, với cơ sở $1$, $\sqrt[4]{2}$, $\sqrt 2$, $\sqrt[4]{8}$.
:::

::: answer chk:fext-compute
1. $(1 + \theta)^2 = 1 + 2\theta + \theta^2$, và $\theta^4 = \theta \cdot \theta^3 = 2\theta$.
2. $N(\theta^2) = N(\theta)^2 = 4$. Trên cơ sở $1, \theta, \theta^2$, ảnh qua phép nhân với $\theta^2$ là $\theta^2$, $2$ và $2\theta$, nên đường chéo của ma trận bằng không và $\operatorname{Tr}(\theta^2) = 0$. Ngoài ra $\theta^2$ có đa thức tối tiểu $x^3 - 4$.
3. $N(3 + 4i) = 9 + 16 = 25$. Phần tử $\beta = 2 + i$ có $\beta^2 = 4 + 4i - 1 = 3 + 4i$, và $N(\beta)^2 = 5^2 = 25$.
:::

::: answer chk:fext-tower
1. Không. Bậc của nó chia hết 6 theo @cor:fext-degree-divides, và 4 không chia hết 6.
2. $\mathbb{Q}(\sqrt[4]{2})$ có bậc 4, và nó là thực, nên $i \notin \mathbb{Q}(\sqrt[4]{2})$ và $x^2 + 1$ bất khả quy trên nó. Bậc là $4 \cdot 2 = 8$.
3. $\sqrt 8 = 2\sqrt 2$, nên $\mathbb{Q}(\sqrt 8) = \mathbb{Q}(\sqrt 2)$, và trường hợp thành là $\mathbb{Q}(\sqrt 2)$, có bậc 2.
:::

::: answer chk:fext-finite-algebraic
1. Bậc của $\sqrt 3$ và $\sqrt[4]{5}$ là 2 và 4, nên bậc không quá 8 theo @thm:fext-algebraic-subfield.
2. Có. Nếu $\alpha^3 = 2 + \sqrt 5$, thì $(\alpha^3 - 2)^2 = 5$, nên $\alpha$ là một nghiệm của $x^6 - 4x^3 - 1$.
3. Có: nó là $\overline{\mathbb{Q}} \cap \mathbb{R}$, giao của hai trường con của $\mathbb{C}$. Nó không hữu hạn trên $\mathbb{Q}$, vì nó chứa $\sqrt[n]{2}$ bậc $n$ với mọi $n$, như trong @pit:fext-algebraic-not-finite.
:::

## Bài tập

::: solution exr:fext-sqrt5-i
$\mathbb{Q}(\sqrt 5)$ có bậc 2 và là thực, nên $i \notin \mathbb{Q}(\sqrt 5)$ và $x^2 + 1$ bất khả quy trên nó. Công thức tháp cho bậc 4, với cơ sở $1, \sqrt 5, i, i\sqrt 5$. Ba trường trung gian bậc 2 là $\mathbb{Q}(\sqrt 5)$, $\mathbb{Q}(i)$ và $\mathbb{Q}(i\sqrt 5) = \mathbb{Q}(\sqrt{-5})$.
:::

::: solution exr:fext-minpoly-1-sqrt3
Với $\alpha = 1 + \sqrt 3$, $(\alpha - 1)^2 = 3$ cho $\alpha^2 - 2\alpha - 2 = 0$. Đa thức $x^2 - 2x - 2$ không có nghiệm hữu tỉ, vì $\alpha$ vô tỉ, nên nó là đa thức tối tiểu. Với $\beta = (1 + \sqrt 3)/2$, $(2\beta - 1)^2 = 3$ cho $\beta^2 - \beta - \tfrac12 = 0$, nên $m_\beta = x^2 - x - \tfrac12$. Trên $\mathbb{Q}(\sqrt 3)$, phần tử $1 + \sqrt 3$ nằm trong trường, nên đa thức tối tiểu của nó là $x - 1 - \sqrt 3$.
:::

::: solution exr:fext-inverse-2-sqrt3
$1/(2 + \sqrt 3) = (2 - \sqrt 3)/(4 - 3) = 2 - \sqrt 3$, và $1/(1 - 2\sqrt 3) = (1 + 2\sqrt 3)/(1 - 12) = -\tfrac{1}{11} - \tfrac{2}{11}\sqrt 3$. Các mẫu số $1$ và $-11$ là các chuẩn $N(2 + \sqrt 3) = 4 - 3$ và $N(1 - 2\sqrt 3) = 1 - 12$.
:::

::: solution exr:fext-sqrt6-sqrt3
Giả sử $(a + b\sqrt 6)^2 = 2$ với $a$ và $b$ hữu tỉ. Khi đó $a^2 + 6b^2 + 2ab\sqrt 6 = 2$, nên $ab = 0$, vì $\sqrt 6$ vô tỉ. Nếu $b = 0$, thì $a^2 = 2$; nếu $a = 0$, thì $6b^2 = 2$ và $(3b)^2 = 3$. Cả hai đều không thể xảy ra. Cùng phép tính đó với $\sqrt 3$ cho $a^2 = 2$ hoặc $3b^2 = 2$, tức là $(3b)^2 = 6$, lại không thể xảy ra. Vậy $\mathbb{Q}(\sqrt 2)$ khác hai trường kia. Nếu $\mathbb{Q}(\sqrt 3) = \mathbb{Q}(\sqrt 6)$, thì $\sqrt 2 = \sqrt 6/\sqrt 3$ sẽ nằm trong trường đó, điều mà bước đầu đã loại trừ.
:::

::: solution exr:fext-pi-ring
Giả sử $1/\pi = f(\pi)$. Khi đó $\pi f(\pi) - 1 = 0$, nên $\pi$ là một nghiệm của $xf(x) - 1$. Đa thức này khác không, vì hạng tử tự do của nó là $-1$. Điều đó mâu thuẫn với tính siêu việt của $\pi$. Vậy $1/\pi \in \mathbb{Q}(\pi)$ không nằm trong $\mathbb{Q}[\pi]$.
:::

::: solution exr:fext-sqrt23-minpoly
1. Theo @prop:fext-sqrt2-sqrt3, $\mathbb{Q}(\sqrt 2 + \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 3)$, trường có bậc 4. Theo @thm:fext-degree-minpoly, đa thức tối tiểu có bậc 4. Đa thức monic $x^4 - 10x^2 + 1$ có nghiệm $\sqrt 2 + \sqrt 3$ và có bậc 4, nên nó là đa thức tối tiểu.
2. Một nghiệm hữu tỉ sẽ là một số nguyên chia hết 1, và $f(\pm 1) = -8 \neq 0$. Giả sử $f = (x^2 + ax + b)(x^2 + cx + d)$ trong $\mathbb{Z}[x]$. Hệ số của $x^3$ cho $c = -a$, và $bd = 1$ cho $b = d = \pm 1$. Hệ số của $x$ là $a(d - b) = 0$, và hệ số của $x^2$ là $b + d - a^2 = -10$. Vậy $a^2 = 10 \pm 2$, tức là 12 hoặc 8, và không số nào là số chính phương.

Trên $\mathbb{Q}(\sqrt 2)$, $f = (x^2 - 1)^2 - 8x^2 = (x^2 - 2\sqrt 2x - 1)(x^2 + 2\sqrt 2x - 1)$.
:::

::: solution exr:fext-sqrt2-sqrt3-not-iso
Một đồng cấu vành $\varphi$ giữ nguyên $1$, nên nó giữ nguyên mọi số hữu tỉ. Khi đó $\varphi(\sqrt 2)^2 = \varphi(2) = 2$, nên $\varphi(\sqrt 2)$ là một căn bậc hai của 2 trong $\mathbb{Q}(\sqrt 3)$. Theo @exr:fext-sqrt6-sqrt3, không có căn nào như vậy.
:::

::: solution exr:fext-cbrt2-sqrt2
Trường này chứa $\mathbb{Q}(\sqrt[3]{2})$ và $\mathbb{Q}(\sqrt 2)$, có bậc 3 và 2, nên bậc của nó là 6 theo @prop:fext-compositum-degree. Cho $\rho = \sqrt[6]{2}$. Khi đó $\rho^2 = \sqrt[3]{2}$ và $\rho^3 = \sqrt 2$, và ngược lại $\rho = \sqrt 2/\sqrt[3]{2}$. Vậy hai trường bằng nhau. Đa thức tối tiểu của $\rho$ là $x^6 - 2$, bất khả quy theo tiêu chuẩn Eisenstein tại 2, như bậc 6 của nó xác nhận.
:::

::: solution exr:fext-norm-cubic
Các ảnh là $\beta \cdot 1 = a + b\theta + c\theta^2$, $\beta\theta = 2c + a\theta + b\theta^2$ và $\beta\theta^2 = 2b + 2c\theta + a\theta^2$. Vậy
$$ \mu_\beta = \begin{pmatrix} a & 2c & 2b \\ b & a & 2c \\ c & b & a \end{pmatrix}, $$
với vết $3a$. Khai triển theo hàng đầu cho
$$ a(a^2 - 2bc) - 2c(ab - 2c^2) + 2b(b^2 - ac) = a^3 + 2b^3 + 4c^3 - 6abc . $$
Với $1 + \theta$, giá trị này là $1 + 2 = 3$, và với $1 + \theta + \theta^2$, nó là $1 + 2 + 4 - 6 = 1$. Theo @eq:fext-cbrt-inverse, $(1 + \theta + \theta^2)(\theta - 1) = 1$, nên tích của hai chuẩn là $N(1) = 1$; và $N(\theta - 1) = -1 + 2 = 1$.
:::

::: solution exr:fext-norm-conjugates
1. Ghép các nhân tử thành cặp: $(x - \sqrt 2 - \sqrt 3)(x + \sqrt 2 + \sqrt 3) = x^2 - 5 - 2\sqrt 6$, và $(x - \sqrt 2 + \sqrt 3)(x + \sqrt 2 - \sqrt 3) = x^2 - 5 + 2\sqrt 6$. Tích của chúng là $(x^2 - 5)^2 - 24 = x^4 - 10x^2 + 1$.
2. Trên $\mathbb{C}$, $m_\alpha = \prod (x - \alpha_i)$. Hạng tử tự do của nó là $(-1)^n\alpha_1 \cdots \alpha_n$, và hệ số của $x^{n-1}$ của nó là $-(\alpha_1 + \dots + \alpha_n)$. Quy tắc 4 của @prop:fext-norm-multiplicative cho cả hai công thức.
3. Phần tử $1 + \theta$ với $\theta = \sqrt 2 + \sqrt 3$ sinh ra $\mathbb{Q}(\sqrt 2, \sqrt 3)$, và đa thức tối tiểu của nó là $m_\theta(x - 1)$, với các nghiệm $1 \pm \sqrt 2 \pm \sqrt 3$. Theo 2, chuẩn của nó là tích của các nghiệm này, và tích đó là $m_\theta(-1) = 1 - 10 + 1 = -8$.
:::

::: solution exr:fext-sqrt2-cbrt3-minpoly
Viết $r = \sqrt 2$ và $c = \sqrt[3]{3}$, nên $r^2 = 2$ và $c^3 = 3$. Trong cơ sở $1, c, c^2, r, rc, rc^2$, các lũy thừa của $\gamma = r + c$ là

| lũy thừa | $1$ | $c$ | $c^2$ | $r$ | $rc$ | $rc^2$ |
|---|---|---|---|---|---|---|
| $\gamma^0$ | 1 | 0 | 0 | 0 | 0 | 0 |
| $\gamma^1$ | 0 | 1 | 0 | 1 | 0 | 0 |
| $\gamma^2$ | 2 | 0 | 1 | 0 | 2 | 0 |
| $\gamma^3$ | 3 | 6 | 0 | 2 | 0 | 3 |
| $\gamma^4$ | 4 | 3 | 12 | 12 | 8 | 0 |
| $\gamma^5$ | 60 | 20 | 3 | 4 | 15 | 20 |
| $\gamma^6$ | 17 | 90 | 60 | 120 | 24 | 18 |

Sáu hàng đầu độc lập, vì $\gamma$ có bậc 6 (@ex:fext-sqrt2-cbrt3). Hàng cuối là $6\gamma^4 + 6\gamma^3 - 12\gamma^2 + 36\gamma - 1$: ở cột đầu, $24 + 18 - 24 - 1 = 17$, và các cột khác kiểm tra theo cùng cách. Vậy $m_\gamma = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1$. Khi đó $N(\gamma) = m_\gamma(0) = 1$, và $\operatorname{Tr}(\gamma) = 0$, vì $m_\gamma$ không có số hạng chứa $x^5$. Phép thử `TestSqrt2PlusCbrt3` của gói kiểm tra đa thức này.
:::

::: solution exr:fext-lean-tower
Viết lại mục tiêu bằng công thức tháp, đọc từ phải sang trái, rồi bằng hai giả thiết:

```lean
example (F K L : Type*) [Field F] [Field K] [Field L] [Algebra F K] [Algebra K L] [Algebra F L]
    [IsScalarTower F K L] (h1 : Module.finrank F K = 2) (h2 : Module.finrank K L = 3) :
    Module.finrank F L = 6 := by
  rw [← Module.finrank_mul_finrank F K L, h1, h2]
```

Mục tiêu trở thành `2 * 3 = 6`, và `rw` đóng nó bằng cách tính giá trị. Phát biểu này ứng với @ex:fext-sqrt2-cbrt3, với $K = \mathbb{Q}(\sqrt 2)$, và với tháp qua $\mathbb{Q}(\omega)$ của @ex:fext-cbrt2-omega. Trong Mathlib, `finrank` bằng 0 với một không gian vô hạn chiều, nên các giả thiết cũng nói rằng các bước là hữu hạn.
:::

::: solution exr:fext-simple-structure-direct
1. Mỗi $f(\alpha)$ bằng $r(\alpha)$, trong đó $r$ là số dư của $f$ khi chia cho $m$, có bậc nhỏ hơn $n$. Vậy các $\alpha^i$ với $i < n$ là một hệ sinh. Một quan hệ phụ thuộc $\sum_{i<n} c_i\alpha^i = 0$ là một đa thức bậc nhỏ hơn $n$ có nghiệm $\alpha$, nên nó bằng không theo tính tối tiểu của $m$.
2. Cho $f(\alpha) \neq 0$. Khi đó $m \nmid f$, và vì $m$ bất khả quy, $\gcd(m, f) = 1$. Vậy $sm + tf = 1$ với các $s, t \in K[x]$ nào đó, và $t(\alpha)f(\alpha) = 1$.
3. Theo 2, $K[\alpha]$ là một trường chứa $K$ và $\alpha$, nên $K(\alpha) \subseteq K[\alpha]$. Bao hàm ngược lại đúng vì một trường chứa $K$ và $\alpha$ thì chứa mọi $f(\alpha)$. Theo 1, $[K(\alpha) : K] = n$.
:::

::: solution exr:fext-sum-module
1. $\alpha \cdot \alpha^i\beta^j = \alpha^{i+1}\beta^j$. Với $i + 1 < d$, đây là một tích trong danh sách. Với $i + 1 = d$, viết $\alpha^d$ thành một tổ hợp của $1, \dots, \alpha^{d-1}$ nhờ $m_\alpha(\alpha) = 0$. Cách đó cũng đúng với $\beta$.
2. $\gamma V = (\alpha + \beta)V \subseteq \alpha V + \beta V \subseteq V$. Vậy $v \mapsto \gamma v$ là một ánh xạ tuyến tính của $V$, không gian có số chiều không quá $de$.
3. Theo định lý Cayley-Hamilton, $\chi(\mu_\gamma) = 0$ trên $V$. Mà $\chi(\mu_\gamma) = \mu_{\chi(\gamma)}$, và áp dụng vào $1 \in V$ nó cho $\chi(\gamma) = 0$. Đa thức $\chi$ là monic, nên nó khác không.
4. Ở đây $V = \mathbb{Q}(\sqrt 2, \sqrt 3)$ với cơ sở $1, \sqrt 2, \sqrt 3, \sqrt 6$. Theo @prop:fext-operator-minpoly, $\chi$ là đa thức đặc trưng của $\mu_\gamma$ trên $\mathbb{Q}(\gamma)$, tức là $m_\gamma = x^4 - 10x^2 + 1$.
:::

::: solution exr:fext-prime-degree
1. Nếu $E$ là trường trung gian, thì $[E : K]$ chia hết $p$, nên nó là 1 hoặc $p$. Trong trường hợp đầu, $E = K$. Trong trường hợp sau, $[L : E] = 1$ và $E = L$.
2. $K(\alpha)$ là trường trung gian và khác $K$, nên nó là $L$.
3. Một nghiệm $\alpha$ của $x^3 - 2$ trong $E$ sẽ có bậc 3 trên $\mathbb{Q}$, vì $x^3 - 2$ bất khả quy. Khi đó 3 sẽ chia hết $[E : \mathbb{Q}] = 2$.
:::

::: solution exr:fext-norm-tower
1. Sắp thứ tự cơ sở là $e_1\ell_1, \dots, e_s\ell_1, e_1\ell_2, \dots, e_s\ell_r$. Nếu $\beta e_i = \sum_k a_{ki}e_k$ với $a_{ki} \in K$, thì $\beta e_i\ell_j = \sum_k a_{ki}e_k\ell_j$. Vậy các vectơ của khối $j$ đi tới các tổ hợp của cùng khối đó, với ma trận $A = (a_{ki})$ của $\beta$ trên $E$.
2. Ma trận là chéo khối với $r$ bản sao của $A$. Định thức của nó là $(\det A)^r$ và vết của nó là $r\operatorname{tr} A$.
3. $N_{\mathbb{Q}(\sqrt 2)/\mathbb{Q}}(\sqrt 2) = 0^2 - 2 \cdot 1^2 = -2$, và theo 2 với $r = 2$, $N_{\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}}(\sqrt 2) = (-2)^2 = 4$. Từ $\mathbb{Q}(\sqrt 2)$ xuống chính nó, ma trận của $\sqrt 2$ là ma trận $1 \times 1$ $(\sqrt 2)$.
:::

::: solution exr:fext-quadratic
1. Lấy $\beta \in L \setminus K$. Khi đó $L = K(\beta)$, và $m_\beta = x^2 + bx + c$. Đặt $\alpha = \beta + b/2$, điều này cần $2 \neq 0$. Khi đó $\alpha^2 = b^2/4 - c = d \in K$, và $L = K(\alpha)$. Nếu $d = e^2$ với $e \in K$, thì $\alpha = \pm e \in K$, điều này sai.
2. Nếu $d/d' = e^2$, thì $\sqrt d = \pm e\sqrt{d'}$, và hai trường trùng nhau. Ngược lại, cho $\sqrt d = u + v\sqrt{d'}$. Bình phương lên cho $d = u^2 + v^2d' + 2uv\sqrt{d'}$, nên $uv = 0$. Nếu $v = 0$, thì $d = u^2$ là một bình phương, điều này sai. Vậy $u = 0$ và $d/d' = v^2$.
3. Trong một trường có đặc số 2, $(a + b)^2 = a^2 + b^2$, nên $x \mapsto x^2$ là đơn ánh trên $\mathbb{F}_4$. Bình phương của $0$ và $1$ là $0$ và $1$, nên không phần tử nào của $\mathbb{F}_4 \setminus \mathbb{F}_2$ có bình phương nằm trong $\mathbb{F}_2$.
:::

::: solution exr:fext-kronecker
1. Theo @thm:fext-simple-structure, $\mathbb{Q}[x]/(x^3 - 2) \cong \mathbb{Q}(\rho)$ với mỗi nghiệm $\rho$ của $x^3 - 2$, qua ánh xạ $t \mapsto \rho$. Một đồng cấu $L_0 \to \mathbb{C}$ giữ nguyên $\mathbb{Q}$, nên nó được xác định bởi ảnh của $t$, và ảnh đó là một nghiệm của $x^3 - 2$. Có ba nghiệm.
2. Mỗi trường $\mathbb{Q}(\omega^k\sqrt[3]{2})$ là ảnh của một trong các ánh xạ ở 1, nên nó đẳng cấu với $L_0$. Chỉ có $\sqrt[3]{2}$ là số thực, và $\mathbb{Q}(\omega\sqrt[3]{2})$ không nằm trong $\mathbb{R}$.
3. Một nghiệm trong $L_0$ sẽ sinh ra một trường bậc 2 bên trong $L_0$, mà 2 không chia hết 3. Vậy $x^2 + x + 1$ bất khả quy trên $L_0$, và $L_0[y]/(y^2 + y + 1)$ là một trường bậc 2 trên $L_0$, nên có bậc 6 trên $\mathbb{Q}$. Trong trường đó, với $s$ là lớp của $y$, ba lớp $t$, $st$ và $s^2t$ là các nghiệm của $x^3 - 2$.
:::

::: solution exr:fext-steinitz
1. $K$ vô hạn và chỉ có hữu hạn trường trung gian, nên $K(\alpha + c\beta) = K(\alpha + c'\beta) = E$ với $c \neq c'$ nào đó. Khi đó $E$ chứa $(\alpha + c\beta) - (\alpha + c'\beta) = (c - c')\beta$, do đó chứa $\beta$, và rồi chứa $\alpha = (\alpha + c\beta) - c\beta$. Vậy $E = L$.
2. Một mở rộng hữu hạn $L/K$ là $K(\alpha_1, \dots, \alpha_r)$ với một cơ sở. Mỗi $K(\alpha_1, \dots, \alpha_i)$ là trường trung gian, nên nó cũng chỉ có hữu hạn trường trung gian. Theo quy nạp, $K(\alpha_1, \dots, \alpha_{r-1}) = K(\theta')$, và 1 áp dụng cho $K(\theta', \alpha_r)$ cho $\theta$.
3. $c = 1$ thỏa mãn. Phép thử `TestOmega` của gói tìm ra rằng $\sqrt[3]{2} + \omega$ có đa thức tối tiểu bậc 6, nên $\mathbb{Q}(\sqrt[3]{2} + \omega)$ có bậc 6 và là toàn bộ trường.
:::
