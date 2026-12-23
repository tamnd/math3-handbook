---
title: "Lời giải"
source: content/T4-elliptic-curves/09-isogenies/solutions.md
source_hash: "f3a0393e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:isog-isogenies
1. Có. Nếu $y^2 = x^3 - x$ thì ảnh $(X, Y) = (x + 1, y)$ thỏa mãn $Y^2 = (X - 1)^3 - (X - 1)$, và $O$ đi tới $O$. Ánh xạ này có bậc 1 và nghịch đảo $(x - 1, y)$, nên nó là một đẳng cấu, một phép đổi tọa độ chấp nhận được. 2. Với $[-1](x, y) = (x, -y)$, $r = x$ và $s = -1$. Với $[i](x, y) = (-x, iy)$, $r = -x$ và $s = i$. 3. Định nghĩa đòi hỏi một ánh xạ không phải hằng. Ánh xạ hằng là phần tử 0 của $\operatorname{Hom}(E, E')$, được thêm vào các đẳng giống một cách thủ công.
:::

::: answer chk:isog-degree
1. Cả hai đều có $r = \pm x$, nên có bậc 1, và $r' = \pm1 \neq 0$, nên cả hai đều tách được. 2. Không: $c_{[3]} = 3 = 0$ trong $\mathbb{F}_3$. Vậy $\#E[3] < 9$ theo @thm:isog-kernel-degree, và thật ra $\#E[3]$ bằng 1 hoặc 3 theo @prop:isog-deg-n. 3. Hợp thành có bậc 15 theo @lem:isog-field-degree và tách được vì $c_{\psi\phi} = c_\psi c_\phi \neq 0$. Vậy $\#\ker(\psi\phi) = 15$.
:::

::: answer chk:isog-velu
1. Ở đây $f = x^3 + x$, $x_Q = 0$ có cấp 2, $v = f'(0) = 1$ và $w = 0$. Vậy $E'$ là $y^2 = x^3 - 4x$. 2. $\deg \phi = \#E[2] = 4$. Cả $\phi$ và $[2]$ đều có hạt nhân $E[2]$, nên $\phi = \lambda[2]$ với $\lambda$ là một đẳng cấu theo @lem:isog-factor, và $E/E[2] \cong E$. 3. Một đẳng giống như vậy có hạt nhân $\{O, (e, 0)\}$ với $e \in \mathbb{F}_p$, và $(e, 0)$ là một điểm cấp 2 trong $E(\mathbb{F}_p)$. Khi đó $2 \mid \#E(\mathbb{F}_p)$ theo định lý Lagrange.
:::

::: answer chk:isog-dual
1. $\deg[i] = 1$ và $(-[i])[i] = -[-1] = 1$, nên $\widehat{[i]} = -[i] = [-i]$. 2. $\hat{\phi}\phi = 5$, nên $\hat{\phi}\phi\hat{\phi} = 5\hat{\phi}$. 3. Không. Theo phần 3 của @prop:isog-deg-n, trong đặc số 7, $E[7]$ là tầm thường hoặc cyclic cấp 7.
:::

::: answer chk:isog-endomorphisms
1. $\hat{\alpha} = 1 - [i]$, nên $t = 2$ và $\deg \alpha = 2$. Phương trình là $\alpha^2 - 2\alpha + 2 = 0$; thật vậy, $(1 + [i])^2 = 1 + 2[i] - 1 = 2[i]$. 2. $\deg(1 - \varphi) = 1 + 3 + 5 = 9$ theo @lem:ecff-char-poly. Vì $1 - \varphi$ tách được, đây là số điểm của $E(\mathbb{F}_5)$. 3. Với $p \equiv 1 \pmod 4$, $i \in \mathbb{F}_p$, nên $i^p = i$ và $\varphi[i] = [i]\varphi$. Khi đó $E$ là đường cong thường, vì $a_p = 2A \neq 0$ theo @sec:ecff-supersingular và $|a_p| \leq 2\sqrt{p} < p$. Vậy vành tự đồng cấu của nó giao hoán.
:::

::: answer chk:isog-weil
1. $e_3(2P, Q) = 4^2 = 2$. Với $P + Q$ và $P - Q$, $ad - bc = -1 - 1 = -2 \equiv 1$, nên giá trị là 4. 2. Trên $\mathbb{F}_{13}$ điều này có thể xảy ra, vì $4 \mid 12$. Chẳng hạn, $y^2 = x^3 + 5$ có 16 điểm trên $\mathbb{F}_{13}$, tất cả đều bị 4 triệt tiêu. Trên $\mathbb{F}_{11}$ thì không thể, vì $4 \nmid 10$. 3. $c(\zeta) = \zeta^{-1}$ với mọi căn của đơn vị, nên $\det \rho_\ell(c) = \chi_\ell(c) = -1$.
:::

::: answer chk:isog-link-a6
1. $\det \varphi_\ell = \deg \varphi = 5$ và $\operatorname{tr} \varphi_\ell = a = -3$. Để kiểm tra lại, $\det(I - \varphi_\ell) = 1 + 3 + 5 = 9 = \#E(\mathbb{F}_5)$. 2. $[2]$ tác động bởi $2I$, và ánh xạ @eq:isog-tate-rep là đơn ánh.
:::

## Bài tập

::: solution exr:isog-two-kernel
(a) Ở đây $r = (x^2 - 1)/x$ có mẫu số $x$. Vậy $\phi(P) = O'$ đúng khi $x(P) = 0$ hoặc $P = O$, và $\ker \phi = \{O, (0, 0)\}$. (b) Tại $x = \pm1$ ta có $x - 1/x = 0$ và $y = 0$, nên cả hai điểm đều đi tới $(0, 0)$. (c) Theo @thm:isog-homomorphism, $\phi(Q) = \phi(P)$ đúng khi $Q - P \in \ker \phi$, tức là $Q \in \{P, P + (0, 0)\}$.
:::

::: solution exr:isog-deg-three
Chương 3 chỉ phát biểu $x([3]P) = (x\psi_3^2 - \psi_2\psi_4)/\psi_3^2$ trong đặc số 0 (@prop:tors-division-recursion). Công thức này đúng trong mọi đặc số khác 2, với tử số và mẫu số nguyên tố cùng nhau [@washington2008, Section 3.2]. Theo phần 1 của mệnh đề đó, $\psi_3^2$ có hạng tử cao nhất $9x^8$. Ngoài ra $\psi_2\psi_4 = 8y^2(x^6 + \dots) = 8x^9 + \dots$, nên tử số có hạng tử cao nhất $x^9$, và $\deg[3] = 9$. Với $p \neq 3$, $c_{[3]} = 3 \neq 0$, nên $[3]$ tách được và $\#E[3] = 9$ theo @thm:isog-kernel-degree. 8 điểm cấp 3 có $y \neq 0$, vì chúng không có cấp 2. Chúng tạo thành 4 cặp $\pm P$, mỗi cặp ứng với một nghiệm của $\psi_3$, nên $\psi_3$ có 4 nghiệm phân biệt.
:::

::: solution exr:isog-negation
Theo luật nhóm, $-(x, y) = (x, -y)$, nên ánh xạ này là $[-1]$. Nó có $r = x$ và $s = -1$, nên có bậc 1 và $c_{[-1]} = r'/s = -1$. Theo phần 5 của @thm:isog-dual, $\widehat{[-1]} = [-1]$. Trực tiếp, $[-1][-1] = 1 = [\deg[-1]]$.
:::

::: solution exr:isog-frobenius-degrees
(a) Theo @lem:ecff-char-poly, $\deg(r + s\varphi) = r^2 - 3rs + 5s^2$. Điều này cho $1 + 3 + 5 = 9$, $1 - 3 + 5 = 3$ và $9 - 9 + 5 = 5$. (b) Vì $\varphi$ có $r(x) = x^5$, $r' = 0$ và $c_\varphi = 0$. Theo @lem:isog-differential, $c_{r + \varphi} = r$, bằng $-1$, $1$ hoặc $3$, và khác không trong $\mathbb{F}_5$. Vậy cả ba đều tách được, với các hạt nhân có 9, 3 và 5 điểm. (c) Trên $E(\mathbb{F}_5)$, ánh xạ $\varphi$ là ánh xạ đồng nhất, nên $\varphi + 3$ tác động như $4$. Nhóm này có cấp 9, và $\gcd(4, 9) = 1$, nên $4P = O$ buộc $P = O$.
:::

::: solution exr:isog-lean-partner
Ta có $a'^2 - 4b' = 4a^2 - 4a^2 + 16b = 16b$. Đường cong ảnh là $y^2 = x(x^2 + a'x + b')$. Đa thức bậc ba của nó có các nghiệm phân biệt đúng khi $b' \neq 0$ và $a'^2 - 4b' \neq 0$. Ở đây $b' = a^2 - 4b \neq 0$ và $b \neq 0$, vì $E$ không kỳ dị, và $16 \neq 0$ vì $p \neq 2$.

```lean
import Mathlib.Tactic.Ring

example (a b : ℤ) : (-2 * a) ^ 2 - 4 * (a ^ 2 - 4 * b) = 16 * b := by
  ring
```
:::

::: solution exr:isog-image-x3-x2-x
(a) Với $a = b = 1$, @prop:isog-two-isogeny cho $y^2 = x^3 - 2x^2 - 3x = x(x - 3)(x + 1)$. Công thức Vélu với $x_Q = 0$ cho $v = f'(0) = 1$ và $w = 0$, nên $y^2 = x^3 + x^2 - 4x - 4 = (x + 1)(x^2 - 4)$. Phép thế $x \mapsto x - 1$ biến các nghiệm $-1, 2, -2$ thành $0, 3, -1$, nên hai kết quả khớp nhau. (b) Với $y^2 = x^3 + ax^2 + bx$, $j = 256(a^2 - 3b)^3/(b^2(a^2 - 4b))$. Vậy $j(E) = 256 \cdot (-8)/(-3) = 2048/3$ và $j(E') = 256 \cdot 13^3/(9 \cdot 16) = 35152/9$. Các bất biến j khác nhau, nên hai đường cong không đẳng cấu trên $\overline{\mathbb{Q}}$.
:::

::: solution exr:isog-i-squared
(a) Nếu $y^2 = x^3 - x$ thì $(iy)^2 = -y^2 = (-x)^3 - (-x)$, và $O$ đi tới $O$. Khi đó $[i]^2(x, y) = [i](-x, iy) = (x, i^2y) = (x, -y) = [-1](x, y)$. (b) $r = -x$ và $s = i$, nên $\deg[i] = 1$ và $c_{[i]} = -1/i = i$. (c) $(-[i])[i] = -[-1] = 1 = [\deg[i]]$, nên $\widehat{[i]} = -[i]$ theo phần 1 của @thm:isog-dual. Ngoài ra $-[i](x, y) = (-x, -iy) = [-i](x, y)$ và $[i]^3 = [-1][i] = -[i]$.
:::

::: solution exr:isog-three-isogenous
(a) $\psi_3 = 3x(x^3 + 4)$, nên các nghiệm còn lại có $x_0^3 = -4$. Vì $-4$ không phải là lập phương trong $\mathbb{Q}$, $x_0 \notin \mathbb{Q}$, và ba nhóm con bị nhóm Galois hoán vị. Vậy không nhóm con nào trong số đó được định nghĩa trên $\mathbb{Q}$. (b) Ở đây $g = 3x_0^2$, $v = 6x_0^2$, $u = 4(x_0^3 + 1) = -12$ và $w = -12 + 6x_0^3 = -36$. Vậy $a_4 = -30x_0^2$ và $a_6 = 1 + 252 = 253$. (c) $4a_4^3 = -4 \cdot 27000 \cdot 16 = -1728000$ và $27 \cdot 253^2 = 1728243$, có tổng bằng 243. Vậy $j = 1728 \cdot (-1728000)/243 = -12288000$ với mỗi $x_0$.
:::

::: solution exr:isog-weil-two
(a) $f_{2,T_i} = \ell_{T_i,T_i}/v_O$. Tiếp tuyến tại $T_i$ là đường thẳng đứng, vì $2T_i = O$, nên $\ell_{T_i,T_i} = x - e_i$, và $v_O = 1$. (b) $e_2(T_i, T_j) = (e_j - e_i)/(e_i - e_j) = -1$. (c) $T_1 + T_2 = T_3$, nên vế trái là $e_2(T_3, T_1) = -1$. Vế phải là $1 \cdot (-1) = -1$.
:::

::: solution exr:isog-velu-compute
(a) Các nghiệm là 17 và 28. (b) Nghiệm 28 cho $y^2 = x^3 + 4x + 84$ với $j = 15$, và 17 cho $y^2 = x^3 + 7x + 62$ với $j = 82$. Cả hai đều có 105 điểm, như @exr:isog-isogenous-count dự đoán. (c) $f(28)$ là một số chính phương trong $\mathbb{F}_{101}$, nên hạt nhân có 3 điểm hữu tỉ và ảnh của $E(\mathbb{F}_{101})$ có 35 điểm. $f(17)$ không phải số chính phương, nên hạt nhân giao $E(\mathbb{F}_{101})$ chỉ tại $O$, và ánh xạ là một song ánh $E(\mathbb{F}_{101}) \to E'(\mathbb{F}_{101})$. Phép kiểm thử `TestThreeIsogenyFp` kiểm tra các đường cong, bất biến j của chúng, số điểm của hạt nhân và kích thước của ảnh. (d) Đường cong có $j = 74$, và thành phần của nó có 12 đỉnh. Các bất biến j 28, 30 và 65 tạo thành một tam giác. Mỗi đỉnh có thêm một láng giềng, 27, 98 và 60, và mỗi đỉnh trong số này có hai lá: 45 và 68, 22 và 74, 39 và 62. Đường cong $y^2 = x^3 + 2x + 3$ có 96 điểm, nên có vết 6. Phép kiểm thử `TestVolcano101` kiểm tra hình dạng này.
:::

::: solution exr:isog-isogenous-count
(a) Viết $\phi = (R_1, R_2)$ với các hệ số trong $\mathbb{F}_q$. Khi đó $R_i(x, y)^q = R_i(x^q, y^q)$, nên $\varphi_{E'}\phi = \phi\varphi_E$. Vì $\phi$ là một đồng cấu, $(\varphi_{E'} - 1)\phi = \phi(\varphi_E - 1)$. Lấy bậc hai vế, $\deg(\varphi_{E'} - 1) = \deg(\varphi_E - 1)$. Cả hai ánh xạ đều tách được, nên các bậc này là $\#E'(\mathbb{F}_q)$ và $\#E(\mathbb{F}_q)$. (b) Ở đây $e = 100 = -1$ và $v = f'(-1) = 5$. Vậy $a_4 = 2 - 25 = 78$ và $a_6 = 3 - 7 \cdot (-1) \cdot 5 = 38$, và $E'$ là $y^2 = x^3 + 78x + 38$. Đếm trực tiếp cho 96 điểm trên mỗi đường cong.
:::

::: solution exr:isog-homomorphism-tori
(a) Theo @thm:ctor-maps, ánh xạ giữa các xuyến là $z \mapsto cz$ với $c\Lambda \subseteq \Lambda'$. Các phép đều hóa là các đẳng cấu nhóm, và $z \mapsto cz$ có tính cộng, nên $\phi$ là một đồng cấu. (b) $z + \Lambda$ nằm trong hạt nhân đúng khi $cz \in \Lambda'$. Vậy $\ker \phi = c^{-1}\Lambda'/\Lambda$, và phép nhân với $c$ ánh xạ nó một cách đẳng cấu lên $\Lambda'/c\Lambda$. (c) Với $[n]$, $c = n$ và $\ker[n] = \tfrac1n\Lambda/\Lambda$ có $n^2$ phần tử.
:::

::: solution exr:isog-deg-quadratic
Theo @thm:isog-dual, các phần 1 và 4, $\deg(\phi + \psi) = (\hat{\phi} + \hat{\psi})(\phi + \psi) = \deg \phi + \hat{\phi}\psi + \hat{\psi}\phi + \deg \psi$. Điều này cũng đúng khi $\phi + \psi = 0$. Vậy $B(\phi, \psi) = \hat{\phi}\psi + \hat{\psi}\phi$, là một số nguyên vì các số hạng còn lại là số nguyên. Nó đối xứng, và tuyến tính theo $\psi$ vì phép hợp thành phân phối đối với tổng và phép lấy đối ngẫu có tính cộng. Ngoài ra $B(\phi, \phi) = 2\hat{\phi}\phi = 2\deg \phi$. Một $\phi$ khác không thì không phải hằng, nên $\deg \phi \geq 1$. Bất đẳng thức suy ra như trong @lem:ecff-quadratic: dạng $r^2\deg \phi - rsB(\phi, \psi) + s^2\deg \psi = \deg(r\phi - s\psi)$ không âm trên $\mathbb{Z}^2$, do đó trên $\mathbb{R}^2$, nên biệt thức của nó không lớn hơn 0.
:::

::: solution exr:isog-roots-of-unity
(a) Đặt $\zeta = e_n(P, Q)$ với $P, Q \in E[n] \subseteq E(K)$. Mỗi tự đẳng cấu $\sigma$ của $\overline{K}$ trên $K$ cố định $P$ và $Q$, nên $\sigma(\zeta) = \zeta$ theo phần 4. Vì $p \nmid n$, $\zeta$ tách được trên $K$, nên $\zeta \in K$. Theo phần 3, mọi phần tử của $\mu_n$ đều là một giá trị như vậy. (b) Các căn của 1 duy nhất trong $\mathbb{Q}$ là $\pm1$, nên $\mu_n \subseteq \mathbb{Q}$ buộc $n \leq 2$. (c) $x^n - 1$ và đạo hàm $nx^{n - 1}$ của nó không có nghiệm chung, nên $\mu_n$ có $n$ phần tử. Nó là một nhóm con của $\mathbb{F}_q^{\times}$, nên $n \mid q - 1$. (d) Không, vì $5 \nmid 18$.
:::

::: solution exr:isog-no-zero-divisors
(a) Nếu $\alpha\beta = 0$ thì $\deg \alpha \deg \beta = 0$ theo @lem:isog-field-degree, nên $\alpha = 0$ hoặc $\beta = 0$. (b) $\deg(n\phi) = \deg[n]\deg \phi = n^2\deg \phi$ theo @prop:isog-deg-n. Nếu $n\phi = 0$ thì bậc này bằng 0, nên $\phi = 0$. (c) Nếu $\alpha\beta = 1$ thì $\deg \alpha \deg \beta = 1$, nên $\deg \alpha = 1$. Nếu $\deg \alpha = 1$ thì $\hat{\alpha}\alpha = 1$ và $\alpha\hat{\alpha} = 1$ theo @thm:isog-dual, nên $\alpha$ là một phần tử khả nghịch. Với $y^2 = x^3 - x$, bốn phần tử khả nghịch $\pm1$ và $\pm[i]$ có bậc 1.
:::

::: solution exr:isog-dual-frobenius
(a) Theo @lem:ecff-char-poly, $\hat{\varphi} = a - \varphi$. Theo @lem:isog-differential, $c_{\hat{\varphi}} = c_{[a]} - c_\varphi = a - 0 = a$. (b) Ánh xạ $\varphi$ là một song ánh trên $E(\overline{\mathbb{F}}_p)$, vì $x \mapsto x^p$ là một song ánh của $\overline{\mathbb{F}}_p$. Vậy $\#E[p] = \#\ker \hat{\varphi}$, trong đó $\deg \hat{\varphi} = p$. Nếu $p \nmid a$ thì $\hat{\varphi}$ tách được, và $\#E[p] = p$ theo @thm:isog-kernel-degree. Nếu $p \mid a$ thì $\hat{\varphi}$ không tách được và $\#E[p] < p$. Theo @prop:isog-deg-n, $E[p]$ là tầm thường. (c) Đường cong là siêu kỳ dị đúng khi $p \mid a$, nên các đường cong siêu kỳ dị trên $\mathbb{F}_p$ không có điểm nào cấp $p$, còn các đường cong thường có $p$ điểm như vậy, tính cả $O$.
:::

::: solution exr:isog-velu1971
(a) Viết $f(x) = (x - e)g(x)$, nên $g(e) = f'(e)$, và $g(x) - g(e) = (x - e)(x + 2e + a_2)$. Dây cung qua $P$ và $T$ có hệ số góc $\lambda = y/(x - e)$, nên $\lambda^2 = g(x)/(x - e) = f'(e)/(x - e) + x + 2e + a_2$. Khi đó $x(P + T) = \lambda^2 - a_2 - x - e = e + f'(e)/(x - e)$. (b) Với $S = \{T\}$ ta có $v_T = f'(e)$ và $u_T = 4f(e) = 0$, nên @eq:isog-velu-map là $X = x + f'(e)/(x - e)$, tức là $x(P) + x(P + T) - e$. (c) Vì $2T = O$, $X(P + T) = x(P + T) + x(P) - e = X(P)$. (d) Ở đây $v = b$ và $w = 0$, nên $E'$ là $y^2 = x^3 + ax^2 - 4bx - 4ab = (x + a)(x^2 - 4b)$. Thay $x$ bởi $x - a$ cho $x(x^2 - 2ax + a^2 - 4b)$, tức đường cong $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$.
:::

::: solution exr:isog-deuring1941
(a) Theo @exr:isog-i-squared, $\hat{\beta} = -\beta$. Vì $a_p = 0$, $\hat{\gamma} = -\gamma$, và $\widehat{\beta\gamma} = \hat{\gamma}\hat{\beta} = \gamma\beta = -\beta\gamma$. Vậy $\hat{\alpha} = a - b\beta - c\gamma - d\beta\gamma$. (b) Đặt $X = b\beta + c\gamma + d\beta\gamma$, nên $\deg \alpha = (a - X)(a + X) = a^2 - X^2$. Ta có $\beta^2 = -1$, $\gamma^2 = -p$ và $(\beta\gamma)^2 = -\beta^2\gamma^2 = -p$. Các số hạng chéo triệt tiêu nhau: $\beta\gamma + \gamma\beta = 0$, $\beta(\beta\gamma) + (\beta\gamma)\beta = -\gamma + \gamma = 0$, và $\gamma(\beta\gamma) + (\beta\gamma)\gamma = -\beta\gamma^2 + \beta\gamma^2 = 0$. Vậy $X^2 = -b^2 - pc^2 - pd^2$, và $\deg \alpha = a^2 + b^2 + p(c^2 + d^2)$. (c) Nếu $\alpha = 0$ thì $\deg \alpha = 0$, điều này buộc $a = b = c = d = 0$. (d) Với $\beta\gamma$, $t = \beta\gamma - \beta\gamma = 0$ và $\deg = p$, nên $(\beta\gamma)^2 + p = 0$. Với $1 + \gamma$, $t = 2$ và $\deg = 1 + p$, và $(1 + \gamma)^2 - 2(1 + \gamma) + 1 + p = \gamma^2 + p = 0$.
:::
