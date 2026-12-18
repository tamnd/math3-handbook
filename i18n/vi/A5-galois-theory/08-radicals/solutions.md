---
title: Lời giải
source: content/A5-galois-theory/08-radicals/solutions.md
source_hash: "04210d12"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:kumm-radicals
1. Ở đây $p = 6$ và $q = -20$, nên $q^2/4 + p^3/27 = 100 + 8 = 108$ và $d = \sqrt{108} = 6\sqrt 3$. Vì $(1 + \sqrt 3)^3 = 1 + 3\sqrt 3 + 9 + 3\sqrt 3 = 10 + 6\sqrt 3$, ta có thể lấy $u = 1 + \sqrt 3$. Khi đó $v = -2/(1 + \sqrt 3) = 1 - \sqrt 3$, và nghiệm thứ nhất là $u + v = 2$. Hai nghiệm còn lại là $\omega u + \omega^2 v = (\omega + \omega^2) + \sqrt 3(\omega - \omega^2) = -1 + 3i$ và liên hợp của nó $-1 - 3i$. Thật vậy $x^3 + 6x - 20 = (x - 2)(x^2 + 2x + 10)$.
2. Lấy $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt 2) \subseteq \mathbb{Q}(\sqrt 2, \sqrt 5) \subseteq \mathbb{Q}(\sqrt 2, \sqrt 5, \gamma)$ với $\gamma = \sqrt[3]{1 + \sqrt 5}$. Các số mũ là 2, 2 và 3, vì $\gamma^3 = 1 + \sqrt 5$ nằm trong trường thứ hai. Đỉnh của tháp chứa $\sqrt 2 + \gamma$.
3. Nó là mở rộng căn, theo tháp $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt 2) \subseteq \mathbb{Q}(\sqrt 2, \sqrt 3)$ với các số mũ 2 và 2. Nó chuẩn tắc, vì nó là trường phân rã của $(x^2 - 2)(x^2 - 3)$.
:::

::: answer chk:kumm-pure
1. Đa thức $x^3 - 5$ bất khả quy trên $\mathbb{Q}(\omega)$: một nghiệm nằm trong đó sẽ có bậc không quá 2 trên $\mathbb{Q}$, nhưng $\sqrt[3]{5}$ có bậc 3. Vậy nhóm là cyclic cấp 3, sinh bởi $\sqrt[3]{5} \mapsto \omega\sqrt[3]{5}$. Đa thức $x^3 - 8$ có các nghiệm $2$, $2\omega$ và $2\omega^2$, đều nằm trong $\mathbb{Q}(\omega)$, nên $d = 1$ và nhóm tầm thường.
2. Vì $(1 + i)^2 = 2i$, ta được $(1 + i)^4 = -4$, nên $\alpha = 1 + i$ là một nghiệm của $x^4 + 4$. Nó nằm trong $\mathbb{Q}(i)$, nên $d = 1$ và $\alpha^1 \in \mathbb{Q}(i)$. Bốn nghiệm là $\pm 1 \pm i$.
3. Cho $f(k) = 2k + 1$ và $g(k) = 3k$. Khi đó $f(g(k)) = 6k + 1 = k + 1$ và $g(f(k)) = 6k + 3 = k + 3$ trong $\mathbb{Z}/5$. Hai hợp thành khác nhau, nên $F_{20}$ không abel. Cả hai đều là phép tịnh tiến, phù hợp với việc $F_{20}/T$ là abel.
:::

::: answer chk:kumm-cyclic
1. Ở đây $n = 2$, $\zeta = -1$ và $\sigma$ giữ cố định $\sqrt 2$. Vậy $(-1, \sqrt 2 + \sqrt 3) = (\sqrt 2 + \sqrt 3) - (\sqrt 2 - \sqrt 3) = 2\sqrt 3$, và bình phương của nó là $12 \in K$. Vậy $L = K(\sqrt{12})$.
2. $(1, \theta) = \theta + \sigma(\theta) + \dots + \sigma^{n-1}(\theta) = \operatorname{Tr}_{L/K}(\theta)$, nằm trong $K$. Nó chỉ sinh ra $K$. Chứng minh của @thm:kumm-cyclic cần $\zeta$ nguyên thủy, để $\sigma$ di chuyển giải thức.
3. Theo phép tính sau @def:kumm-resolvent, $\sigma(r_1) = \omega^{-1}r_1 = \omega^2 r_1$ và $\sigma(r_2) = \omega^{-2}r_2 = \omega r_2$. Tính trực tiếp, $\sigma(r_1) = a_2 + \omega a_4 + \omega^2 a_1 = \omega^2(a_1 + \omega a_2 + \omega^2 a_4)$.
:::

::: answer chk:kumm-hilbert90
1. $N(3 + 2\sqrt 2) = (3 + 2\sqrt 2)(3 - 2\sqrt 2) = 9 - 8 = 1$. Với $\gamma = 2 + \sqrt 2$,
$$ \frac{\gamma}{\sigma(\gamma)} = \frac{2 + \sqrt 2}{2 - \sqrt 2} = \frac{(2 + \sqrt 2)^2}{2} = \frac{6 + 4\sqrt 2}{2} = 3 + 2\sqrt 2 . $$
2. Ta cần $m^2 - n^2 = 7$ và $2mn = 24$. Cặp $(m, n) = (4, 3)$ cho $16 - 9 = 7$, $24$ và $16 + 9 = 25$.
3. Các giá trị của nó tại $0, 1, 2$ là $-1$, $-1$ và $5 = 2$ trong $\mathbb{F}_3$. Một đa thức bậc ba không có nghiệm thì bất khả quy. Nó là $x^p - x - a$ với $p = 3$ và $a = 1$. Vậy theo @prop:kumm-artin-schreier, trường phân rã $\mathbb{F}_3(\beta) = \mathbb{F}_{27}$ của nó là cyclic bậc 3 trên $\mathbb{F}_3$, với phần tử sinh $\beta \mapsto \beta + 1$. Vì $\beta^3 = \beta + 1$, phần tử sinh này là tự đẳng cấu Frobenius.
:::

::: answer chk:kumm-criterion
1. Tháp $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt[3]{2})$ có $\alpha_1 = \sqrt[3]{2}$, $n_1 = 3$ và $m_1 = x^3 - 2$. Với $n = 3$, chứng minh lấy $M$ là trường phân rã của $(x^3 - 1)(x^3 - 2)$, tức là $\mathbb{Q}(\omega, \sqrt[3]{2})$ có bậc 6. Tháp $\mathbb{Q} \subseteq \mathbb{Q}(\omega) \subseteq \mathbb{Q}(\omega, \sqrt[3]{2})$ là tháp căn, và các liên hợp khác $\omega\sqrt[3]{2}$ và $\omega^2\sqrt[3]{2}$ chỉ thêm các bước bậc 1.
2. Cho $L = \mathbb{Q}(\sqrt[4]{2}, i)$, và cho $\sigma$ là phần tử với $\sigma(\sqrt[4]{2}) = i\sqrt[4]{2}$ và $\sigma(i) = i$, có cấp 4. Lấy $D_4 \supset \langle\sigma\rangle \supset \langle\sigma^2\rangle \supset 1$. Khi đó $\sigma^2(\sqrt[4]{2}) = -\sqrt[4]{2}$, nên $\sigma^2$ giữ cố định $\sqrt 2$ và $i$. Các trường cố định là $\mathbb{Q} \subset \mathbb{Q}(i) \subset \mathbb{Q}(i, \sqrt 2) \subset L$, có bậc 1, 2, 4 và 8. Mỗi bước thêm một căn bậc hai: của $-1$, của $2$ và của $\sqrt 2$.
3. Mỗi bước $E_i/E_{i-1}$ là cyclic cấp nguyên tố $p_i$, và @thm:kumm-cyclic cần một căn nguyên thủy bậc $p_i$ của đơn vị trong $E_{i-1}$. Trường $K(\zeta)$ cung cấp $\zeta^{n/p_i}$ chỉ khi $p_i$ chia hết $n$. Vì $p_i$ chia hết $\lvert H\rvert$, chỉ cần $\lvert H\rvert$ chia hết $n$ là đủ.
:::

::: answer chk:kumm-cubic-quartic
1. Với $p = -3$ và $q = 1$, $\delta^2 = -4p^3 - 27q^2 = 108 - 27 = 81 = 9^2$. Vậy $\delta \in \mathbb{Q}$, và mọi phần tử của nhóm giữ cố định $\delta$, nên nhóm nằm trong $A_3$. Đa thức bậc ba này bất khả quy, nên nhóm là $A_3 \cong \mathbb{Z}/3$, như trong @ex:kumm-cyclic-cubic.
2. Ở đây $p = 4$, $q = 0$ và $r = 2$, nên $R(z) = z^3 - 8z^2 + 8z = z(z^2 - 8z + 8)$, với các nghiệm $0$ và $4 \pm 2\sqrt 2$. Để kiểm tra, các nghiệm thỏa $x^2 = -2 \pm \sqrt 2$. Với hai nghiệm có $x_2 = -x_1$, $\theta = 0$. Với $x_1^2 = -2 + \sqrt 2$ và $x_3^2 = -2 - \sqrt 2$, $x_1x_3 = \pm\sqrt 2$ và $(x_1 + x_3)^2 = -4 \pm 2\sqrt 2$, nên $\theta = 4 \mp 2\sqrt 2$.
3. Một hoán vị $\pi$ giữ cố định $x_1 + x_2$ khi $\pi$ ánh xạ $\{1, 2\}$ vào chính nó. Đó là $e$, $(1\,2)$, $(3\,4)$ và $(1\,2)(3\,4)$. Chỉ $e$ và $(1\,2)(3\,4)$ nằm trong $V_4$.
:::

## Bài tập

::: solution exr:kumm-cardano-example
Ở đây $p = -6$ và $q = -9$, nên $q^2/4 + p^3/27 = 81/4 - 8 = 49/4$ và $d = 7/2$. Khi đó $-q/2 + d = 9/2 + 7/2 = 8$, nên $u = 2$ và $v = 6/6 = 1$. Các nghiệm là $u + v = 3$ và
$$ \omega u + \omega^2 v = 2\omega + \omega^2 = \omega - 1 = \frac{-3 + i\sqrt 3}{2}, \qquad \omega^2 u + \omega v = \frac{-3 - i\sqrt 3}{2} , $$
nhờ $\omega + \omega^2 = -1$. Các nghiệm của $x^2 + 3x + 3$ là $(-3 \pm \sqrt{9 - 12})/2 = (-3 \pm i\sqrt 3)/2$, khớp với trên.
:::

::: solution exr:kumm-pure-degree
Lấy $\zeta = -\omega^2$ và $n = 6$. Với $x^6 - 8$, lấy $\alpha = \sqrt 2$, vì $(\sqrt 2)^6 = 8$. Trường $\mathbb{Q}(\omega) = \mathbb{Q}(\sqrt{-3})$ không chứa $\sqrt 2$, nên $d = [K(\sqrt 2) : K] = 2$, nhóm là $\mathbb{Z}/2$, và $\alpha^2 = 2 \in K$. Trên $\mathbb{Q}$, $x^6 - 8 = (x^2 - 2)(x^4 + 2x^2 + 4)$.

Với $x^6 - 9$, lấy $\alpha = \sqrt[3]{3}$, vì $\alpha^6 = 9$. Bậc $[K(\alpha) : \mathbb{Q}]$ chia hết cho 2 và cho 3, và $[K(\alpha) : K] \leq 3$. Vậy $d = 3$, nhóm là $\mathbb{Z}/3$, và $\alpha^3 = 3 \in K$. Trên $\mathbb{Q}$, $x^6 - 9 = (x^3 - 3)(x^3 + 3)$.
:::

::: solution exr:kumm-ferrari-exercise
Ở đây $p = -4$, $q = 8$ và $r = -4$. Khi đó
$$ R(z) = z^3 + 8z^2 + 32z + 64 = (z + 4)(z^2 + 4z + 16) , $$
với các nghiệm $-4$ và $-2 \pm 2i\sqrt 3$. Đa thức bậc ba theo $m$ là $m^3 - 4m^2 + 8m - 8 = (m - 2)(m^2 - 2m + 4)$. Lấy $m = -\theta/2 = 2$ ứng với $\theta = -4$. Khi đó $s = \sqrt 4 = 2$ và $t = q/(2s) = 2$. Các đa thức bậc hai là
$$ x^2 - 2x + (-2 + 2 + 2) = x^2 - 2x + 2, \qquad x^2 + 2x + (-2 + 2 - 2) = x^2 + 2x - 2 . $$
Tích của chúng là $x^4 - 4x^2 + 8x - 4$, và các nghiệm là $1 \pm i$ và $-1 \pm \sqrt 3$. Cặp $1 \pm i$ có tổng $s = 2$, đúng như phải thế.
:::

::: solution exr:kumm-norm-examples
1. $N(17 + 12\sqrt 2) = 289 - 288 = 1$. Lấy $\gamma = 3 + 2\sqrt 2$, có liên hợp $3 - 2\sqrt 2$ là nghịch đảo của nó. Khi đó $\gamma/\sigma(\gamma) = \gamma^2 = 9 + 12\sqrt 2 + 8 = 17 + 12\sqrt 2$.
2. $N((-7 + 24i)/25) = (49 + 576)/625 = 1$. Như trong @prop:kumm-pythagorean, ta cần $m^2 - n^2 = -7$ và $2mn = 24$, nên $(m, n) = (3, 4)$. Với $\gamma = 3 + 4i$,
$$ \frac{\gamma}{\bar\gamma} = \frac{(3 + 4i)^2}{25} = \frac{-7 + 24i}{25} . $$
:::

::: solution exr:kumm-cyclic-quartic
Vì $\beta^2 = 2 + \sqrt 2$, tháp $\mathbb{Q} \subseteq \mathbb{Q}(\sqrt 2) \subseteq \mathbb{Q}(\sqrt 2, \beta)$ là tháp căn, và $\sqrt 2 = \beta^2 - 2$ nằm trong $L$, nên đỉnh của tháp là $L$. Phần tử $\beta$ là một nghiệm của $(x^2 - 2)^2 - 2 = x^4 - 4x^2 + 2$, đa thức bất khả quy theo tiêu chuẩn Eisenstein tại 2. Vậy $[L : \mathbb{Q}] = 4$.

Cho $\beta' = \sqrt{2 - \sqrt 2}$. Khi đó $\beta\beta' = \sqrt{4 - 2} = \sqrt 2$, nên $\beta' = \sqrt 2/\beta \in L$. Bốn nghiệm của $x^4 - 4x^2 + 2$ là $\pm\beta$ và $\pm\beta'$, đều nằm trong $L$. Vậy $L$ là một trường phân rã, và $L/\mathbb{Q}$ là Galois bậc 4. Cho $\sigma$ là phần tử với $\sigma(\beta) = \beta'$. Khi đó $\sigma(\sqrt 2) = \beta'^2 - 2 = -\sqrt 2$, và
$$ \sigma^2(\beta) = \sigma(\sqrt 2/\beta) = -\sqrt 2/\beta' = -\beta . $$
Vậy $\sigma^2 \neq 1$, và $\sigma$ có cấp 4. Nhóm là cyclic.

@thm:kumm-cyclic cần một căn nguyên thủy bậc bốn của đơn vị trong trường cơ sở, mà $i \notin \mathbb{Q}$. Thực ra $L \neq \mathbb{Q}(\alpha)$ với mọi $\alpha$ có $\alpha^4 \in \mathbb{Q}$. Nếu không, đa thức tối tiểu của $\alpha$ sẽ là $x^4 - \alpha^4$, và vì $L$ chuẩn tắc nên nó sẽ chứa $i\alpha$. Nhưng $L \subseteq \mathbb{R}$, và $i\alpha$ không thực.
:::

::: solution exr:kumm-x6-minus-2
Cho $\alpha = \sqrt[6]{2}$ là số thực và $\zeta = \zeta_6 = (1 + i\sqrt 3)/2$. Trường phân rã là $L = \mathbb{Q}(\alpha, \zeta)$. Theo tiêu chuẩn Eisenstein, $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 6$. Vì $\mathbb{Q}(\alpha) \subseteq \mathbb{R}$ và $\zeta$ không thực, $[L : \mathbb{Q}(\alpha)] = 2$, và $[L : \mathbb{Q}] = 12$.

Như với $x^5 - 2$, mỗi $\sigma$ có $\sigma(\zeta) = \zeta^a$ với $a \in (\mathbb{Z}/6)^\times = \{1, 5\}$ và $\sigma(\alpha) = \zeta^b\alpha$, và khi đó $\sigma(\zeta^k\alpha) = \zeta^{ak + b}\alpha$. Ánh xạ từ nhóm vào các ánh xạ $k \mapsto ak + b$ là đơn ánh. Cả hai phía đều có $2 \cdot 6 = 12$ phần tử, nên nó là toàn ánh. Một dây chuyền với các thương abel là $G \supset T \supset 1$, trong đó $T$ là nhóm cyclic các phép tịnh tiến $k \mapsto k + b$, có trường cố định $\mathbb{Q}(\zeta)$, và $G/T \cong (\mathbb{Z}/6)^\times$ có cấp 2. Phép kiểm thử `TestDerivedSeries` kiểm tra rằng các ánh xạ $k \mapsto ak + b$ tạo thành một nhóm cấp 12.
:::

::: solution exr:kumm-x7-minus-3
Cho $\alpha = \sqrt[7]{3}$ và $\zeta = \zeta_7$. Theo tiêu chuẩn Eisenstein tại 3, $[\mathbb{Q}(\alpha) : \mathbb{Q}] = 7$, và $[\mathbb{Q}(\zeta) : \mathbb{Q}] = 6$. Cả hai đều chia hết $[L : \mathbb{Q}]$, số này không quá $6 \cdot 7 = 42$. Vậy cấp là 42, và như trong @prop:kumm-x5-minus-2, nhóm là nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/7$ với $a \neq 0$.

Thương của nó theo các phép tịnh tiến $T$ là $(\mathbb{Z}/7)^\times$, là abel, nên nhóm con hoán tử nằm trong $T$. Hoán tử của $k \mapsto 3k$ và $k \mapsto k + 1$ là một phép tịnh tiến khác phần tử đơn vị, và $T$ có cấp nguyên tố 7, nên nhóm con hoán tử là $T$. Khi đó $T' = 1$. Dãy dẫn xuất là $G \supset T \supset 1$, có cấp 42, 7, 1, như `TestDerivedSeries` kiểm tra. Các phép tịnh tiến giữ cố định $\zeta$, và $\lvert T\rvert = 7 = [L : \mathbb{Q}(\zeta)]$, nên $T$ có trường cố định $\mathbb{Q}(\zeta)$. Các ánh xạ $k \mapsto ak$ giữ cố định $\alpha_0 = \alpha$, và có $6 = [L : \mathbb{Q}(\alpha)]$ ánh xạ như vậy, nên chúng tạo thành nhóm con có trường cố định $\mathbb{Q}(\alpha)$.
:::

::: solution exr:kumm-pythagorean-triples
1. $(m, n) = (3, 2)$ cho $(5, 12, 13)$. Tiếp theo $(4, 1)$ cho $(15, 8, 17)$, và $(5, 2)$ cho $(21, 20, 29)$. Trong hai bộ này, cạnh góc vuông chẵn $2mn$ đứng thứ hai, nên hai cạnh góc vuông đổi chỗ.
2. Cho một số nguyên tố $\ell$ chia hết $m^2 + n^2$ và $2mn$. Vì $m - n$ lẻ, một trong hai số $m, n$ chẵn và số kia lẻ, nên $m^2 + n^2$ lẻ và $\ell \neq 2$. Khi đó $\ell$ chia hết $mn$, chẳng hạn $\ell \mid m$. Từ $\ell \mid m^2 + n^2$ ta được $\ell \mid n^2$, nên $\ell \mid n$, mâu thuẫn với $\gcd(m, n) = 1$. Vậy ngay $2mn$ và $m^2 + n^2$ đã không có nhân tử nguyên tố chung.
:::

::: solution exr:kumm-casus-x3-3x-1
Ở đây $p = -3$ và $q = 1$, nên $q^2/4 + p^3/27 = 1/4 - 1 = -3/4$, và $d = i\sqrt 3/2$. Khi đó $u^3 = -1/2 + i\sqrt 3/2 = \omega$. Lấy $u = \zeta = e^{2\pi i/9}$, nên $\zeta^3 = \omega$. Khi đó $v = 1/u = \zeta^{-1}$, và với $\omega = \zeta^3$ các nghiệm là
$$ \zeta + \zeta^{-1} = 2\cos\tfrac{2\pi}{9}, \qquad \zeta^4 + \zeta^{-4} = 2\cos\tfrac{8\pi}{9}, \qquad \zeta^7 + \zeta^{-7} = 2\cos\tfrac{4\pi}{9} . $$
Đây là $a_1$, $a_4$ và $a_2$ của @ex:kumm-cyclic-cubic. Ở đó $r_1 = 3\zeta$, nên $u = r_1/3$, như nhận xét sau @thm:kumm-cubic nói. Căn bậc ba $u$ là một căn bậc chín của đơn vị: công thức lấy căn của đơn vị $\zeta_9$ làm căn thức của nó.
:::

::: solution exr:kumm-norm-f9
Nhóm của $\mathbb{F}_9/\mathbb{F}_3$ là $\{1, \sigma\}$ với $\sigma(\beta) = \beta^3$. Theo @prop:kumm-norm-product, $N(\beta) = \beta\beta^3 = \beta^4$. Các phần tử có chuẩn 1 là các nghiệm của $x^4 - 1$, tức là $1, -1, i, -i$. Với $\gamma \neq 0$, $\gamma/\sigma(\gamma) = \gamma^{-2}$. Vậy:

- $\gamma = 1$ cho 1, và $\gamma = i$ cho $i^{-2} = -1$;
- $\gamma = 1 + i$ có $(1 + i)^2 = 2i$, nên nó cho $(2i)^{-1} = 2 \cdot (-i) = i$;
- $\gamma = 1 - i$ có $(1 - i)^2 = -2i = i$, nên nó cho $i^{-1} = -i$.
:::

::: solution exr:kumm-artin-schreier-fp
Mọi $c \in \mathbb{F}_p$ có $c^p - c = 0 \neq a$, nên đa thức không có nghiệm trong $\mathbb{F}_p$. Theo @prop:kumm-artin-schreier, nó bất khả quy, và trường phân rã $\mathbb{F}_p(\beta)$ của nó có bậc $p$ trên $\mathbb{F}_p$, nên đó là $\mathbb{F}_{p^p}$. Tự đẳng cấu Frobenius gửi $\beta$ thành $\beta^p = \beta + a$, nên lũy thừa bậc $k$ của nó gửi $\beta$ thành $\beta + ka$. Đây là $\beta + 1$ khi $ka = 1$ trong $\mathbb{F}_p$. Vậy $\beta \mapsto \beta + 1$ là $\operatorname{Fr}^k$ với $k \equiv a^{-1} \pmod p$.
:::

::: solution exr:kumm-compute-formulas
Các đa thức bậc ba là `Cubic(1, -2, 5)` và `Cubic(-3, 0, 7)`, và các đa thức bậc bốn là `Ferrari(1, 1, 1, 1)` và `Ferrari(0, 5, 0, 4)`. Phép kiểm thử `TestAgainstNewton` chạy bốn trường hợp này và kiểm tra rằng mỗi danh sách khớp với `NewtonRoots` tới $10^{-7}$, sai khác thứ tự. Đa thức bậc bốn $x^4 + 5x^2 + 4 = (x^2 + 1)(x^2 + 4)$ có các nghiệm $\pm i$ và $\pm 2i$. Với đa thức bậc bốn thứ nhất, $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$, nên các nghiệm của nó là $e^{2\pi ik/5}$ với $k = 1, 2, 3, 4$. Phép kiểm thử `TestFifthRoots` kiểm tra rằng các nghiệm từ `Ferrari` có lũy thừa bậc năm bằng 1 và khác 1.
:::

::: solution exr:kumm-lean-x5-minus-2
Bổ đề nhận $n$ và $a$ một cách tường minh.

```lean
open Polynomial in
example : Group.IsSolvable ((X ^ 5 - C (2 : ℚ)).Gal) := by
  exact gal_X_pow_sub_C_isSolvable 5 2
```

Chứng minh của nó trong Mathlib đi theo @sec:kumm-pure. Trường phân rã chứa trường phân rã của $x^n - 1$, có nhóm abel, và trên trường đó nhóm của $x^n - a$ cũng abel.
:::

::: solution exr:kumm-xp-minus-a
Nếu $a = 0$ thì 0 là một nghiệm. Cho $a \neq 0$, và cho $\alpha$ là một nghiệm trong một trường phân rã $E$. $p$ nghiệm của $x^p - a$ trong $E$ phân biệt, vì đạo hàm $px^{p-1}$ chỉ triệt tiêu tại 0. Thương của chúng với $\alpha$ là các căn bậc $p$ của đơn vị, nên các nghiệm là $\eta\alpha$ với $\eta^p = 1$. Giả sử $x^p - a = gh$ với $g$ monic bậc $d$, $0 < d < p$. Hệ số tự do của $g$ là $\pm$ tích của $d$ nghiệm, nên nó là $\pm\eta\alpha^d$ với một $\eta$ nào đó có $\eta^p = 1$. Vậy $b = \eta\alpha^d$ nằm trong $K$, và $b^p = \alpha^{dp} = a^d$. Vì $p$ nguyên tố và $0 < d < p$, có các số nguyên $u, v$ với $ud + vp = 1$. Khi đó $c = b^ua^v \in K$, và
$$ c^p = a^{du}a^{vp} = a , $$
nên $c$ là một nghiệm của $x^p - a$ trong $K$.
:::

::: solution exr:kumm-same-field
Theo @exr:kumm-xp-minus-a, $x^p - a$ và $x^p - b$ bất khả quy, vì một nghiệm trong $K$ sẽ làm $a$ hoặc $b$ thành một lũy thừa bậc $p$. Vậy $K(\alpha)$ và $K(\beta)$ có bậc $p$ trên $K$, và theo @thm:kumm-pure cả hai đều là Galois và cyclic.

Giả sử $b = a^kc^p$. Khi đó $(\alpha^kc)^p = b$, nên $\alpha^kc$ là một nghiệm của $x^p - b$. Các nghiệm khác là $\eta\alpha^kc$ với các căn bậc $p$ của đơn vị $\eta \in K$. Vậy $\beta \in K(\alpha)$, và $K(\beta) = K(\alpha)$, vì cả hai đều có bậc $p$.

Ngược lại, giả sử $K(\alpha) = K(\beta)$, và cho $\sigma$ sinh ra nhóm của nó, với $\sigma(\alpha) = \zeta\alpha$ cho một căn nguyên thủy bậc $p$ của đơn vị $\zeta$. Phần tử $\sigma(\beta)$ là một nghiệm của $x^p - b$, nên $\sigma(\beta) = \zeta^k\beta$ với một $k$ nào đó có $0 \leq k < p$. Ở đây $k \neq 0$, vì $\beta \notin K$ và $\sigma$ sinh ra nhóm. Khi đó
$$ \sigma(\beta/\alpha^k) = \zeta^k\beta/(\zeta^k\alpha^k) = \beta/\alpha^k , $$
nên $c = \beta/\alpha^k$ được nhóm giữ cố định và nằm trong $K$. Do đó $b = \beta^p = c^p\alpha^{kp} = a^kc^p$.
:::

::: solution exr:kumm-casus
Cho $x_1, x_2, x_3$ là các nghiệm thực, và cho $\delta = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$, một số thực với $\delta^2 \in K$. Giả sử một nghiệm nằm trong $R \subseteq \mathbb{R}$ với $R/K$ là mở rộng căn. Khi đó $R(\delta) \subseteq \mathbb{R}$, và nó là mở rộng căn trên $K' = K(\delta)$. Đa thức bậc ba vẫn bất khả quy trên $K'$: một nghiệm trong $K'$ sẽ có bậc không quá 2 trên $K$, chứ không phải 3. Vậy ta có thể thay $K$ bởi $K'$ và giả sử $\delta \in K$.

Lấy một tháp căn $K = K_0 \subseteq \dots \subseteq K_r \subseteq \mathbb{R}$ với các số mũ nguyên tố mà đỉnh chứa một nghiệm, như trong @sec:kumm-radicals. Cho $i$ là chỉ số nhỏ nhất sao cho $f$ có một nghiệm trong $K_i$. Khi đó $i \geq 1$, và $f$ bất khả quy trên $K_{i-1}$, vì một đa thức bậc ba khả quy có một nghiệm. Viết $K_i = K_{i-1}(\alpha)$ với $\alpha^p \in K_{i-1}$ và $p$ nguyên tố, và $\alpha \notin K_{i-1}$.

Đa thức $x^p - \alpha^p$ bất khả quy trên $K_{i-1}$. Nếu không, nó có một nghiệm trong $K_{i-1} \subseteq \mathbb{R}$ theo @exr:kumm-xp-minus-a. Các nghiệm thực của nó là $\alpha$ khi $p$ lẻ và $\pm\alpha$ khi $p = 2$, và không nghiệm nào nằm trong $K_{i-1}$. Vậy $[K_i : K_{i-1}] = p$. Một nghiệm $x_1 \in K_i$ có bậc 3 trên $K_{i-1}$, nên 3 chia hết $p$, và $p = 3$. Do đó $K_i = K_{i-1}(x_1)$.

Các nghiệm khác cũng nằm trong $K_i$. Thật vậy, $x_2 + x_3$ bằng $-x_1$ trừ đi hệ số của $x^2$ trong đa thức monic $f$, và $x_2 - x_3 = \delta/((x_1 - x_2)(x_1 - x_3)) = \delta/f'(x_1)$, với $\delta \in K_{i-1}$. Vậy $K_i$ là một trường phân rã của $f$ trên $K_{i-1}$, và nó chuẩn tắc. Nó chứa nghiệm $\alpha$ của đa thức bất khả quy $x^3 - \alpha^3$, nên nó chứa $\omega\alpha$. Nhưng $\omega\alpha$ không thực, mà $K_i \subseteq \mathbb{R}$. Mâu thuẫn này chứng minh khẳng định.
:::

::: solution exr:kumm-prime-degree
Cho $c$ là một chu trình độ dài $p$ và $\tau = (a\ b)$ là một chuyển vị trong $S_p$. Một lũy thừa $c^k$ nào đó gửi $a$ thành $b$. Vì $p$ nguyên tố và $c^k \neq e$, $c^k$ lại là một chu trình độ dài $p$. Đánh số các điểm để $c^k = (1\ 2\ \cdots\ p)$ và $\tau = (1\ 2)$. Liên hợp $\tau$ bởi các lũy thừa của $c^k$ cho $(i\ i{+}1)$ với mỗi $i < p$. Các chuyển vị này sinh ra mọi chuyển vị, vì $(i\ j{+}1) = (j\ j{+}1)(i\ j)(j\ j{+}1)$, và các chuyển vị sinh ra $S_p$ (@prop:alt-transpositions-generate).

Nhóm Galois $G$ hoán vị $p$ nghiệm một cách trung thành, nên $G \subseteq S_p$. Vì $f$ bất khả quy, $p$ chia hết $\lvert G\rvert$ (phần 3 của @prop:ftgt-transitive), nên theo định lý Cauchy, $G$ có một phần tử cấp $p$, và đó là một chu trình độ dài $p$. Phép liên hợp phức ánh xạ trường phân rã vào chính nó và cho một phần tử của $G$. Nó giữ cố định $p - 2$ nghiệm thực và đổi chỗ hai nghiệm còn lại, nên nó là một chuyển vị. Do đó $G = S_p$. Với $p \geq 5$, nhóm $S_p$ không giải được (@thm:solv-sn), nên $f$ không giải được bằng căn thức theo @thm:kumm-criterion.

Với $x^5 - 6x + 3$, tiêu chuẩn Eisenstein tại 3 cho tính bất khả quy. Đạo hàm $5x^4 - 6$ triệt tiêu tại $\pm(6/5)^{1/4} \approx \pm 1.0466$, nơi $f$ nhận các giá trị khoảng $8.02$ và $-2.02$. Vậy $f$ có ba nghiệm thực, gần $-1.6709$, $0.5055$ và $1.4016$, và nhóm của nó là $S_5$.
:::

::: solution exr:kumm-ars-magna
1. Cho các phần là $a$, $x$, $c$ với $a/x = x/c$ và $ax = 6$. Khi đó $a = 6/x$ và $c = x^2/a = x^3/6$. Điều kiện $6/x + x + x^3/6 = 10$, nhân với $6x$, cho $36 + 6x^2 + x^4 = 60x$.
2. Ở đây $f = x^4 + 6x^2 - 60x + 36$, nên $p = 6$, $q = -60$ và $r = 36$. Đa thức bậc ba của @alg:kumm-ferrari là
$$ m^3 + 6m^2 + \frac{36 - 144}{4}m - \frac{3600}{8} = m^3 + 6m^2 - 27m - 450 . $$
Phép dịch $m = y - 2$ biến nó thành $y^3 - 39y - 380$, và công thức Cardano cho nghiệm thực $y = \sqrt[3]{190 + \sqrt{33903}} + \sqrt[3]{190 - \sqrt{33903}}$. Vậy $m \approx 7.0098$. Khi đó $s = \sqrt{2m} \approx 3.7443$ và $t = q/(2s) \approx -8.0122$. Đa thức bậc hai thứ nhất là $x^2 - sx + (3 + m + t) \approx x^2 - 3.7443x + 1.9976$, với các nghiệm $x \approx 3.0999$ và $x \approx 0.6444$. Đa thức bậc hai thứ hai không có nghiệm thực. Cả hai nghiệm đều thỏa: với $x \approx 3.0999$ các phần là khoảng $1.9356$, $3.0999$ và $4.9646$.
:::

::: solution exr:kumm-lagrange-quartic
1. $p - \theta_1 = e_2 - (x_1 + x_2)(x_3 + x_4)$, trong đó $e_2$ là tổng của cả sáu tích $x_ix_j$. Tích $(x_1 + x_2)(x_3 + x_4)$ là tổng của bốn tích $x_ix_j$ với $i \in \{1, 2\}$ và $j \in \{3, 4\}$. Phần còn lại là $x_1x_2 + x_3x_4 = \varphi_1$. Hai đẳng thức kia tương tự.
2. Các $\theta_i$ là các nghiệm của $R$, nên các $\varphi_i = p - \theta_i$ là các nghiệm của $-R(p - z)$. Khai triển,
$$ -R(p - z) = z^3 - pz^2 - 4rz + 4pr - q^2 . $$
3. $\varphi_1$ chỉ phụ thuộc vào cách chia $\{\{1, 2\}, \{3, 4\}\}$, và một hoán vị giữ cố định $\varphi_1$ đúng khi nó ánh xạ cách chia này vào chính nó. Theo phần 4 của @thm:kumm-quartic, các hoán vị này tạo thành nghịch ảnh của một nhóm con cấp 2 của $S_3$. Nghịch ảnh đó có $4 \cdot 2 = 8$ phần tử: $V_4$, $(1\,2)$, $(3\,4)$, $(1\,3\,2\,4)$ và $(1\,4\,2\,3)$. Nó là nhóm của hình vuông có các đỉnh $1, 3, 2, 4$ theo thứ tự, một nhóm nhị diện cấp 8.
:::
