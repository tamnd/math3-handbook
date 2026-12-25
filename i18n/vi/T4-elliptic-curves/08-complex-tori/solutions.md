---
title: "Lời giải"
source: content/T4-elliptic-curves/08-complex-tori/solutions.md
source_hash: "af4ba27b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctor-recall
1. $\Phi(z)$ có $Y = \wp'(z) = 0$ đúng tại ba nửa chu kỳ $\omega_1/2$, $\omega_2/2$ và $(\omega_1 + \omega_2)/2$, theo @prop:ell-distinct-roots. 2. Tổng $z_1 + z_2 + z_3$ nằm trong $\Lambda$, nên $z_3 = -2z$. Đường thẳng cắt đường cong hai lần tại $\Phi(z)$, nên nó là tiếp tuyến tại đó. 3. Ở đây $a = -1$ và $b = 0$, nên $\Delta = -16(4a^3 + 27b^2) = -16 \cdot (-4) = 64$. Với $X = x$ và $Y = 2y$ ta được $Y^2 = 4X^3 - 4X$, nên $g_2 = 4$, $g_3 = 0$ và $g_2^3 - 27g_3^2 = 64$.
:::

::: answer chk:ctor-uniformization
1. Với $a_6 = -2$ và $a_i = 0$ cho các chỉ số còn lại, ta được $b_2 = b_4 = 0$ và $b_6 = -8$. Do đó $c_4 = 0$ và $c_6 = -216b_6 = 1728$. Khi đó $g_2 = 0$, $g_3 = 1728/216 = 8$, $\Delta = -27 \cdot 64 = -1728$ và $j = 0$. 2. Cả hai đường cong đều có $j = 0$, nên các dàn của chúng vị tự với nhau theo @prop:ctor-homothetic-iso. Phép đổi biến $x = u^2x'$, $y = u^3y'$ đưa $y^2 = x^3 + 1$ về $y'^2 = x'^3 + u^{-6}$, nên ta cần $u^6 = -\tfrac12$, chẳng hạn $u = i \cdot 2^{-1/6}$. Hai đường cong đẳng cấu trên $\mathbb{Q}(i, 2^{1/6})$, và không đẳng cấu trên $\mathbb{R}$, nơi $u^6 < 0$ vô nghiệm. 3. Theo @eq:ell-scaling, $g_2(\Lambda') = (2i)^{-4}g_2(\Lambda) = g_2(\Lambda)/16$ và $g_3(\Lambda') = (2i)^{-6}g_3(\Lambda) = -g_3(\Lambda)/64$.
:::

::: answer chk:ctor-torsion
1. $E[5]$ có $25$ điểm, và mọi điểm trừ $O$ đều có cấp đúng bằng 5. Vậy có $24$ điểm. 2. Một điểm hữu tỉ $T$ cấp 2 được giữ cố định bởi mọi $\sigma$, nên mọi $\rho_2(\sigma)$ giữ cố định vectơ khác không ứng với $T$. Một phần tử cấp 3 trong $\mathrm{GL}_2(\mathbb{Z}/2\mathbb{Z})$ hoán vị vòng quanh ba vectơ khác không và không giữ cố định vectơ nào, nên nó không nằm trong ảnh. 3. Ba điểm $(e_i, -\tfrac12)$ đều thực, nên phép liên hợp giữ cố định từng điểm, và $\rho_2$ của nó là ma trận đơn vị.
:::

::: answer chk:ctor-periods
1. Ở đây $a_1 = 0$ và $a_3 = 1$, nên $\omega = dx/(2y + 1)$. Vì $b_2 = 0$, các tọa độ của @eq:ctor-37a là $X = x$ và $Y = 2y + 1$, và $\omega = dX/Y$. 2. Cả hai mảnh đều cho $\omega_1$, nên ô van cũng đóng góp $3.1$, và $\Omega_E = 6.2$. 3. Các nghiệm là $1, 0, -1$, nên $\sqrt{e_1 - e_3} = \sqrt2$ và $\sqrt{e_1 - e_2} = 1$. Ba bước AGM cho $M = 1.19814023\ldots$, nên $\omega_1 = \pi/M = 2.62205755\ldots$ và $\Omega_E = 2\omega_1 = 5.24411510\ldots$, vì $\Delta = 64 > 0$.
:::

::: answer chk:ctor-real
1. $y^2 = x^3 - x$ có $\Delta = 64$ và $y^2 + y = x^3 - x$ có $\Delta = 37$, nên cả hai đều có dàn chữ nhật. $y^2 = x^3 - 2$ có $\Delta = -1728$, nên nó có dàn hình thoi. 2. Đó là $\omega_1/2$, trên nhánh $E^0(\mathbb{R})$ với $X = e_1$, cùng $\omega_2/2$ và $(\omega_1 + \omega_2)/2$, trên ô van với $X = e_3$ và $X = e_2$. 3. Theo @thm:ctor-real-components, $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z}$, nhóm này có phần tử cấp 2 duy nhất là $\tfrac12$. Theo ngôn ngữ của đa thức bậc ba, nó có một nghiệm thực và hai nghiệm phức liên hợp.
:::

::: answer chk:ctor-maps
1. Theo @thm:ctor-maps, một đẳng cấu cần có $\alpha\Lambda = \Lambda$, và khi đó $|\alpha|^2 = [\Lambda : \alpha\Lambda] = 1$. Các $\alpha$ trong $\Lambda$ có giá trị tuyệt đối 1 là $\pm1$ và $\pm i$, và mỗi số đó đều thỏa mãn $\alpha\Lambda = \Lambda$. 2. $R_2$ có bậc 4, và $R_2 = (x^4 - 2ax^2 - 8bx + a^2)/\big(4(x^3 + ax + b)\big)$, vì $\phi_2 = x^4 - 2ax^2 - 8bx + a^2$ và $\psi_2^2 = 4y^2$. 3. Nếu $\alpha\Lambda \subseteq \Lambda$ thì $\alpha = \alpha \cdot 1 \in \Lambda$, nên $\alpha = a + b\sqrt2\,i$ với $a, b \in \mathbb{Z}$. Ngược lại, một $\alpha$ như vậy có $\alpha \cdot \sqrt2\,i = -2b + a\sqrt2\,i \in \Lambda$. Vậy câu trả lời là mọi $\alpha \in \mathbb{Z} + \mathbb{Z}\sqrt2\,i$.
:::

::: answer chk:ctor-link-g3
1. $\mathbb{C}/\Lambda$ có giống 1, nên $\chi = 2 - 2 \cdot 1 = 0$ theo @prop:ggb-genus-chi. 2. Có. Gradient $(3x^2, 3y^2, -3z^2)$ chỉ triệt tiêu tại $0$, nên đường cong bậc ba không kỳ dị. Tại $[1 : 0 : 1]$ tiếp tuyến là $x = z$, nó cắt đường cong tại nơi $y^3 = 0$, nên điểm đó là một điểm uốn hữu tỉ. Khi đó @thm:glaw-cubic-to-weierstrass cho một phương trình Weierstrass trên $\mathbb{Q}$.
:::

## Bài tập

::: solution exr:ctor-square-two-torsion
Các điểm đó là $0$, $\tfrac12$, $\tfrac i2$ và $\tfrac{1 + i}2$. Phép nhân với $i$ đưa $\tfrac12$ thành $\tfrac i2$, và $\tfrac i2$ thành $-\tfrac12 \equiv \tfrac12$. Nó đưa $\tfrac{1 + i}2$ thành $\tfrac{i - 1}2 \equiv \tfrac{1 + i}2$. Vậy $0$ và $\tfrac{1 + i}2$ được giữ cố định, còn hai điểm kia đổi chỗ cho nhau.
:::

::: solution exr:ctor-j-1728
Với $a = -1$, $b = 0$ ta được $c_4 = -48a = 48$, $c_6 = -864b = 0$ và $\Delta = 64$. Vậy $j = 48^3/64 = 110592/64 = 1728$. Với $\Lambda = \mathbb{Z} + \mathbb{Z}i$, @eq:ell-scaling cho $g_3(i\Lambda) = i^{-6}g_3(\Lambda) = -g_3(\Lambda)$. Vì $i\Lambda = \Lambda$, điều này nói rằng $g_3 = -g_3$, nên $g_3 = 0$. Khi đó $g_2 \neq 0$, vì $g_2^3 - 27g_3^2 \neq 0$, và $j = 1728g_2^3/g_2^3 = 1728$.
:::

::: solution exr:ctor-order-four
$E[4]$ có $16$ điểm và $E[2]$ có $4$ điểm, nên có $12$ điểm có cấp đúng bằng 4. Với $y^2 = x^3 - x$ ta có $\Delta = 64 > 0$, nên $E(\mathbb{R})[4] \cong \mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ theo @thm:ctor-real-components. Nhóm này có 8 phần tử, trong đó 4 phần tử có cấp chia hết 2, nên có 4 điểm thực cấp 4. Đó là các điểm có $x = 1 \pm \sqrt2$, chúng thỏa mãn $R_2(x) = 1$ trong @exr:ctor-r2, nên $2P = (1, 0)$.
:::

::: solution exr:ctor-rhombic-example
Một phần tử $m + n(\tfrac12 + i) = (m + \tfrac n2) + ni$ là số thực khi $n = 0$, nên $\Lambda \cap \mathbb{R} = \mathbb{Z}$. Nó là số thuần ảo khi $m = -n/2$, nên $n = 2k$ và $\Lambda \cap i\mathbb{R} = \mathbb{Z}\,2i$. Cơ sở $1, \tfrac12 + i$ có dạng hình thoi như trong @lem:ctor-real-lattice với $v = 1$. Theo @thm:ctor-real-components, $\Delta < 0$.
:::

::: solution exr:ctor-lean-1728
Với $g_3 = 0$, số hạng $27 \cdot 0^2$ triệt tiêu, và $g_2^3 \neq 0$ được giản ước.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.NormNum

example (g₂ : ℂ) (h : g₂ ≠ 0) :
    1728 * g₂ ^ 3 / (g₂ ^ 3 - 27 * 0 ^ 2) = 1728 := by
  have h3 : g₂ ^ 3 ≠ 0 := pow_ne_zero 3 h
  norm_num [h3]
```
:::

::: solution exr:ctor-square-lattice
Ở đây $g_2 = 4$ và $g_3 = 0$, và theo @thm:ctor-j-agree có đúng một dàn có các bất biến này. Đặt $\Lambda_0 = \mathbb{Z} + \mathbb{Z}i$, với $g_3(\Lambda_0) = 0$ theo @exr:ctor-j-1728. Với $c > 0$, @eq:ell-scaling cho $g_2(c\Lambda_0) = c^{-4}g_2(\Lambda_0)$ và $g_3(c\Lambda_0) = 0$. Vậy $c\Lambda_0$ là dàn cần tìm khi $c^4 = g_2(\Lambda_0)/4 \approx 47.2682$, tức là $c = \varpi \approx 2.6221$.
:::

::: solution exr:ctor-agm-x3-x
Dạng dàn là $Y^2 = 4X^3 - 4X$ với các nghiệm $1, 0, -1$, và $\Delta = 64 > 0$. Bắt đầu với $a_0 = \sqrt2 = 1.41421356$ và $b_0 = 1$.

| $n$ | $a_n$ | $b_n$ | $a_n - b_n$ |
| --- | --- | --- | --- |
| 1 | 1.2071067812 | 1.1892071150 | 0.018 |
| 2 | 1.1981569481 | 1.1981235215 | 3.3e-5 |
| 3 | 1.1981402348 | 1.1981402347 | 1.2e-10 |

Trung bình nằm giữa $b_n$ và $a_n$, nên sau ba bước nó đúng đến khoảng 2, 5 và 10 chữ số. Khi đó $\omega_1 = \pi/M = 2.6220575543$ và $\Omega_E = 2\omega_1 = 5.2441151086$.
:::

::: solution exr:ctor-three-torsion-grid
Lưới là $\{(a + bi)/3 : 0 \leq a, b \leq 2\}$, và 8 điểm khác $0$ có cấp 3. Mỗi nhóm con cấp 3 có dạng $\{0, P, -P\}$ và chứa 2 điểm trong số đó, nên có $8/2 = 4$ nhóm con. Chúng được sinh bởi $\tfrac13$, $\tfrac i3$, $\tfrac{1 + i}3$ và $\tfrac{1 + 2i}3$. Với một dàn thực hình chữ nhật, $E(\mathbb{R})[3] \cong \mathbb{Z}/3\mathbb{Z}$ theo @thm:ctor-real-components. Vậy có 2 điểm cấp 3 là thực, đó là $\psi(\omega_1/3)$ và $\psi(2\omega_1/3)$.
:::

::: solution exr:ctor-x3-minus-2
Ở đây $\Delta = -16 \cdot 27 \cdot 4 = -1728 < 0$. Theo @thm:ctor-real-components, $E(\mathbb{R})$ gồm một mảnh và dàn là dàn hình thoi. Điểm thực cấp 2 là $\psi(\omega_1/2)$. Tọa độ $x$ của nó là nghiệm thực của $x^3 - 2$, nên điểm đó là $(2^{1/3}, 0)$.
:::

::: solution exr:ctor-r2
Với $a = -1$ và $b = 0$, @prop:ctor-multiplication-n cho
$$ R_2(x) = \frac{x^4 + 2x^2 + 1}{4(x^3 - x)} = \frac{(x^2 + 1)^2}{4x(x^2 - 1)} . $$
Tử số và mẫu số nguyên tố cùng nhau, có bậc lần lượt là 4 và 3, nên bậc bằng 4. Các điểm có $2P = (0, 0)$ thỏa mãn $R_2(x) = 0$, nên $x = \pm i$. Với $x = i$ ta được $y^2 = -2i$, nên $y = \pm(1 - i)$. Với $x = -i$ ta được $y^2 = 2i$, nên $y = \pm(1 + i)$. Bốn điểm này có cấp 4.
:::

::: solution exr:ctor-37a-compute
`PeriodsBig` cho
$$ \begin{gathered} \omega_1 = 2.9934586462319596298\ldots , \quad \omega_2 = 2.4513893819867900609\ldots\,i , \\ \Omega_E = 2\omega_1 = 5.9869172924639192597\ldots . \end{gathered} $$
Theo @eq:ctor-37a, dạng dàn là $Y^2 = 4X^3 - 4X + 1$, với $g_2 = 4$ và $g_3 = -1$. Theo @eq:ell-roots, các nghiệm của nó là các giá trị của $\wp$ tại các nửa chu kỳ. Tại $e_1 = 0.837565435283323035444$, đa thức bậc ba $4x^3 - 4x + 1$ có độ lớn dưới $10^{-20}$, như phép tính xác nhận. `Wp(w1/2, w1, w2, 4, -1)` trả về $0.8375654352833276$, khớp với $e_1$ đến $10^{-14}$ (`TestWp`).
:::

::: solution exr:ctor-torsion-galois
Ánh xạ $(a, b) \mapsto \psi((a\omega_1 + b\omega_2)/n)$ từ $\mathbb{Z}^2$ vào $E[n]$ là một đồng cấu, vì $\psi$ là đồng cấu. Nó là toàn ánh, vì mọi điểm của $\tfrac1n\Lambda$ đều có dạng này. Hạt nhân của nó là $n\mathbb{Z}^2$, vì $(a\omega_1 + b\omega_2)/n \in \Lambda$ đúng khi $n \mid a$ và $n \mid b$. Vậy $(a, b) \mapsto aP_1 + bP_2$ là một đẳng cấu từ $(\mathbb{Z}/n\mathbb{Z})^2$. Cấp của $(a, b)$ trong nhóm đó là $n/\gcd(a, b, n)$, nên nó bằng $n$ đúng khi $\gcd(a, b, n) = 1$. Với $n = p$ có $p^2 - 1$ điểm như vậy. Với $n = p^2$, các điểm có cấp đúng bằng $p^2$ là các điểm nằm ngoài $E[p]$, nên có $p^4 - p^2$ điểm.
:::

::: solution exr:ctor-automorphisms
Theo @thm:ctor-maps, một song ánh chỉnh hình giữ cố định 0 có dạng $z \mapsto \alpha z$ với $\alpha\Lambda \subseteq \Lambda$ và hạt nhân tầm thường. Do đó $[\Lambda : \alpha\Lambda] = 1$, tức là $\alpha\Lambda = \Lambda$ và $|\alpha|^2 = 1$. Ngược lại, một $\alpha$ như vậy có ánh xạ ngược $z \mapsto \alpha^{-1}z$. Theo @sec:ctor-maps, $\alpha$ là nghiệm của $T^2 - tT + \alpha\bar\alpha = T^2 - tT + 1$ với $t = \alpha + \bar\alpha \in \mathbb{Z}$ và $|t| \leq 2$. Với $t = \pm2$ ta được $\pm1$, với $t = 0$ ta được $\pm i$, và với $t = \pm1$ ta được các căn nguyên thủy bậc ba và bậc sáu của 1. Nhóm này là một nhóm con hữu hạn của đường tròn đơn vị, nên là nhóm cyclic. Nó không thể chứa đồng thời $i$ và một căn bậc ba $\rho$ của 1, vì $i\rho$ có cấp 12. Vì $-\Lambda = \Lambda$, nhóm luôn chứa $-1$, nên cấp của nó chẵn: 2, 4 hoặc 6. Nếu $i\Lambda = \Lambda$ thì $g_3(\Lambda) = 0$ như trong @exr:ctor-j-1728. Nếu $\rho\Lambda = \Lambda$ thì $g_2(\rho\Lambda) = \rho^{-4}g_2(\Lambda)$ cho $g_2 = 0$. Hãy co giãn $\mathbb{Z} + \mathbb{Z}i$ hoặc $\mathbb{Z} + \mathbb{Z}\rho$ để có cùng bất biến khác không và dùng tính duy nhất trong @thm:ctor-j-agree. Khi đó cấp bằng 4 đúng với các dàn vị tự với $\mathbb{Z} + \mathbb{Z}i$, và bằng 6 với các dàn vị tự với $\mathbb{Z} + \mathbb{Z}\rho$.
:::

::: solution exr:ctor-j-short-form
@alg:glaw-short-form cho một phép đổi biến chấp nhận được $[1, r, s, t]$ đưa về $y^2 = x^3 + ax + b$ với $a = -c_4/48$ và $b = -c_6/864$. Theo @prop:glaw-delta-scale với $u = 1$, phép đổi biến này giữ nguyên $c_4$, $c_6$ và $\Delta$, nên giữ nguyên $j$. Với $X = x$ và $Y = 2y$, dạng rút gọn trở thành $Y^2 = 4X^3 + 4aX + 4b$. Vậy $g_2 = -4a = c_4/12$ và $g_3 = -4b = c_6/216$, và
$$ j(\Lambda) = \frac{1728g_2^3}{g_2^3 - 27g_3^2} = \frac{1728 \cdot (-64a^3)}{-64a^3 - 432b^2} = 1728\,\frac{4a^3}{4a^3 + 27b^2} , $$
và đây chính là $j(E)$ theo @eq:glaw-j-short.
:::

::: solution exr:ctor-real-count
Một điểm cấp 2 có $Y = 0$, nên nó là thực đúng khi $X$ của nó là một nghiệm thực của $f(X) = 4X^3 - g_2X - g_3$. Đa thức bậc ba này có hệ số thực và các nghiệm phân biệt. Nó có ba nghiệm thực khi biệt thức $\Delta/16$ của nó dương, và có một nghiệm thực cùng một cặp nghiệm liên hợp khi biệt thức âm. Trên xuyến, phần đầu của chứng minh @thm:ctor-real-components không dùng đến $\Delta$. Phần đó cho $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ với ba điểm thực cấp 2 đối với dàn chữ nhật, và $\mathbb{R}/\mathbb{Z}$ với một điểm đối với dàn hình thoi. So sánh các số đếm, ta thấy dàn là dàn chữ nhật đúng khi $\Delta > 0$.
:::

::: solution exr:ctor-halving
Nếu $\Delta < 0$ thì $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} = E^0(\mathbb{R})$, và mọi $t$ đều bằng $2 \cdot (t/2)$. Nếu $\Delta > 0$ thì $E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, và phép nhân đôi đưa $(t, \varepsilon)$ thành $(2t, 0)$. Ảnh của nó là $\mathbb{R}/\mathbb{Z} \times \{0\} = E^0(\mathbb{R})$. Với $y^2 + y = x^3 - x$, điểm $(0, 0)$ có $X = 0 \in [e_3, e_2]$, nên nó nằm trên ô van. Nếu $(0, 0) = 2Q$ với $Q$ hữu tỉ thì $Q$ là điểm thực và $2Q \in E^0(\mathbb{R})$, điều này sai.
:::

::: solution exr:ctor-abel1827b
(a) Vì $du/ds = (1 - s^4)^{-1/2}$, hàm ngược có $s'(u) = \sqrt{1 - s^4}$, nên $s'^2 = 1 - s^4$. (b) Với $X = t^{-2}$ ta có $dX = -2t^{-3}\,dt$ và $\sqrt{4X^3 - 4X} = 2t^{-3}\sqrt{1 - t^4}$. Khi $t$ chạy từ $0$ đến $s$, $X$ chạy từ $\infty$ xuống $s^{-2}$, nên $u(s) = \int_{1/s^2}^\infty dX/\sqrt{4X^3 - 4X}$. (c) Với dàn của $Y^2 = 4X^3 - 4X$, các nghiệm là $1, 0, -1$, và $\wp$ giảm từ $\infty$ xuống $e_1 = 1$ trên $(0, \omega_1/2]$ với $\wp' = -\sqrt{f(\wp)}$. Lấy tích phân $du = -d\wp/\sqrt{f(\wp)}$ ta được $u = \int_{\wp(u)}^\infty dX/\sqrt{f(X)}$ trên khoảng đó. Cả $\wp(u)$ và $1/s(u)^2$ đều là hàm ngược của cùng một hàm giảm, nên chúng bằng nhau. Tại $s = 1$ ta được $u(1) = \int_1^\infty dX/\sqrt f = \omega_1/2$, và $\omega_1 = \varpi$ theo @exr:ctor-square-lattice. (d) Hàm $1/\wp$ là hàm phân hình và eliptic đối với $\varpi(\mathbb{Z} + \mathbb{Z}i)$, và nó bằng $s^2$ trên $(0, \varpi/2]$. Vậy nó là thác triển của $s^2$.
:::

::: solution exr:ctor-eisenstein1847
(a) Theo @prop:ell-lattice-sum, tổng $\sum'|\omega|^{-k}$ hội tụ khi $k \geq 3$. Trên một tập compact, $|z - \omega| \geq |\omega|/2$ với mọi $\omega$ trừ hữu hạn giá trị, nên chuỗi hội tụ đều trên đó sau khi bỏ đi hữu hạn số hạng, và $E_k$ là hàm phân hình. Thay $z$ bởi $z + \omega_0$ chỉ hoán vị các số hạng, nên $E_k$ là hàm eliptic. Lấy đạo hàm từng số hạng của @eq:ell-wp ta được $\wp' = -2E_3$, như trong @eq:ell-wp-prime. (b) Ánh xạ $\omega \mapsto -\omega$ hoán vị $\Lambda \setminus \{0\}$, nên $G_k = (-1)^kG_k$, và $G_k = 0$ khi $k$ lẻ. (c) Tách $G_4(\Lambda_\tau) = \sum'(m\tau + n)^{-4}$ theo $m$. Các số hạng với $m = 0$ cho $2\zeta(4) = \pi^4/45$. Các số hạng ứng với $m$ và $-m$ bằng nhau, vì lũy thừa là chẵn. Công thức Lipschitz với $m\tau$ thay cho $\tau$ cho
$$ G_4 = \frac{\pi^4}{45} + 2 \cdot \frac{16\pi^4}{6}\sum_{m, r \geq 1} r^3q^{mr} = \frac{\pi^4}{45}\Big(1 + 240\sum_{N \geq 1}\sigma_3(N)q^N\Big) , $$
vì $\tfrac{16}{3} \cdot 45 = 240$. Khi đó $g_2(\Lambda_\tau) = 60G_4 = \tfrac{4\pi^4}{3}(1 + 240\sum\sigma_3(N)q^N)$. Theo @eq:ell-scaling, $g_2(\omega_1\Lambda_\tau) = \omega_1^{-4}g_2(\Lambda_\tau)$, và $\tfrac{4\pi^4}{3} = (2\pi)^4/12$. Đây chính là @eq:ctor-q-series.
:::
