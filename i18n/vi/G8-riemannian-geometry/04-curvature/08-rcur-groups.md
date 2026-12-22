---
title: "Nhóm và phép ngập"
source: content/G8-riemannian-geometry/04-curvature/08-rcur-groups.md
source_hash: "88a9d241"
translator: agent
reviewed_by: ""
---

## Các mêtric song bất biến

::: proposition prop:rcur-biinvariant (Độ cong của một mêtric song bất biến)
Cho $G$ là một nhóm Lie với một mêtric song bất biến. Với $X, Y$ trực chuẩn trong đại số Lie của nó,
$$ K(X, Y) = \tfrac{1}{4} \, |[X, Y]|^2 . $$ {#eq:rcur-biinvariant}
:::

::: proof
Theo @exr:lcc-lie-group, ta có $R(X, Y)Y = -\frac{1}{4} [[X, Y], Y] = \frac{1}{4} [Y, [X, Y]]$. Mêtric là song bất biến, nên $\langle [Y, Z], X \rangle = -\langle Z, [Y, X] \rangle$, như trong chứng minh của @prop:lcc-biinvariant. Với $Z = [X, Y]$, điều này cho $\langle R(X, Y) Y, X \rangle = -\frac{1}{4} \langle [X, Y], [Y, X] \rangle = \frac{1}{4} |[X, Y]|^2$.
:::

Vậy $K \ge 0$, và $K(X, Y) = 0$ khi và chỉ khi $X$ và $Y$ giao hoán. Trên $SU(2)$ với mêtric của @ex:rmet-su2, tức là mặt cầu đơn vị, $K = 1$. Vậy $|[X, Y]| = 2$ với mỗi cặp trực chuẩn.

## Công thức O'Neill

Cho $\pi \colon M \to N$ là một [[riemannian-submersion|phép ngập Riemann]], và viết $v = v^H + v^V$ với phần ngang và phần thẳng đứng của một vectơ của $M$. Với một trường $X$ trên $N$, gọi $\bar{X}$ là nâng ngang của nó.

::: lemma lem:rcur-lifts (Nâng ngang của các trường)
Cho $X, Y$ là các trường trên $N$, và cho $V$ là một trường thẳng đứng.

1. Trường $[\bar{X}, V]$ là thẳng đứng.
2. Ta có $\nabla_{\bar{X}} \bar{Y} = \overline{\nabla_X Y} + \frac{1}{2} [\bar{X}, \bar{Y}]^V$.
3. Giá trị của $[\bar{X}, \bar{Y}]^V$ tại một điểm chỉ phụ thuộc vào các giá trị của $\bar{X}$ và $\bar{Y}$ tại đó.
:::

::: proof
Trường $\bar{X}$ liên hệ $\pi$ với $X$, còn trường $V$ thì với $0$ (@def:vff-related). Vậy $[\bar{X}, V]$ liên hệ $\pi$ với $[X, 0] = 0$, còn $[\bar{X}, \bar{Y}]$ thì với $[X, Y]$. Đây là 1, và nó cho thấy $[\bar{X}, \bar{Y}]^H = \overline{[X, Y]}$.

Với 2, hãy dùng công thức Koszul (@eq:lcc-koszul). Với một nâng thứ ba $\bar{Z}$, mọi số hạng của nó là các số hạng của $X, Y, Z$ trên $N$, vì $\langle \bar{X}, \bar{Y} \rangle = \langle X, Y \rangle \circ \pi$. Vậy $\langle \nabla_{\bar{X}} \bar{Y}, \bar{Z} \rangle = \langle \nabla_X Y, Z \rangle \circ \pi$. Với một trường $V$ thẳng đứng, hàm $\langle \bar{X}, \bar{Y} \rangle$ là hằng dọc theo các thớ, và các móc Lie với $V$ là thẳng đứng. Chỉ còn lại $2 \langle \nabla_{\bar{X}} \bar{Y}, V \rangle = \langle [\bar{X}, \bar{Y}], V \rangle$.

Với 3, cho $\varphi$ là một hàm trên $M$. Khi đó $[\bar{X}, \varphi \bar{Y}]^V = \varphi [\bar{X}, \bar{Y}]^V + (\bar{X}\varphi) \bar{Y}^V$, và $\bar{Y}^V = 0$. Vậy phần thẳng đứng của móc Lie tuyến tính trên các hàm đối với các trường ngang.
:::

Theo 3, ta có thể viết $[u, v]^V$ với hai vectơ ngang tại một điểm.

::: theorem thm:rcur-oneill (Công thức O'Neill)
Cho $x, y$ là các vectơ trực chuẩn tại một điểm của $N$ với các nâng ngang $\bar{x}, \bar{y}$ lên một điểm của $M$. Khi đó
$$ K_N(x, y) = K_M(\bar{x}, \bar{y}) + \tfrac{3}{4} \, \big| [\bar{x}, \bar{y}]^V \big|^2 . $$ {#eq:rcur-oneill}
:::

::: proof
Mở rộng $x, y$ thành các trường giao hoán $X, Y$ gần điểm này. Khi đó $A = [\bar{X}, \bar{Y}]$ là thẳng đứng. Trong
$$ \langle R(\bar{X}, \bar{Y}) \bar{Y}, \bar{X} \rangle = \langle \nabla_{\bar{X}} \nabla_{\bar{Y}} \bar{Y}, \bar{X} \rangle - \langle \nabla_{\bar{Y}} \nabla_{\bar{X}} \bar{Y}, \bar{X} \rangle - \langle \nabla_A \bar{Y}, \bar{X} \rangle $$
ta dùng bổ đề. Số hạng thứ nhất là $\langle \nabla_X \nabla_Y Y, X \rangle$, vì $[\bar{Y}, \bar{Y}] = 0$. Trong số hạng thứ hai, $\nabla_{\bar{X}} \bar{Y} = \overline{\nabla_X Y} + \frac{1}{2} A$, và $\langle \nabla_{\bar{Y}} A, \bar{X} \rangle = -\langle A, \nabla_{\bar{Y}} \bar{X} \rangle = \frac{1}{2} |A|^2$. Vậy số hạng thứ hai là $-\langle \nabla_Y \nabla_X Y, X \rangle - \frac{1}{4} |A|^2$. Trong số hạng thứ ba, $\nabla_A \bar{Y} = \nabla_{\bar{Y}} A + [A, \bar{Y}]$, và móc Lie này là thẳng đứng. Vậy số hạng này là $-\frac{1}{2} |A|^2$. Tổng là $K_M(\bar{x}, \bar{y}) = K_N(x, y) - \frac{3}{4} |A|^2$.
:::

Đây là **công thức O'Neill** [@oneill1966]. Một phép ngập Riemann không bao giờ làm giảm độ cong của một mặt phẳng ngang. Nói riêng, cho $G$ là một nhóm Lie compact với một mêtric song bất biến, và cho $G \to N$ là một phép ngập Riemann toàn ánh. Khi đó $N$ có $K \ge 0$ theo @prop:rcur-biinvariant. Chương 11 có nhiều thương như vậy.

## Không gian xạ ảnh phức

::: corollary cor:rcur-cpn (Độ cong của $\mathbb{C}P^n$)
Trang bị cho $\mathbb{C}P^n$ mêtric của @def:rmet-fubini-study. Cho $u, v$ là các vectơ ngang trực chuẩn tại $z \in S^{2n+1}$, và gọi $\langle \cdot, \cdot \rangle$ là tích trong thực. Mặt phẳng của các ảnh của chúng có
$$ K = 1 + 3 \langle iu, v \rangle^2 . $$ {#eq:rcur-cpn}
Với $n = 1$, số này là $4$. Với $n \ge 2$, nó nhận mọi giá trị từ $1$ đến $4$. Mêtric này là mêtric Einstein với $\operatorname{Ric} = 2(n+1) \, g$.
:::

::: proof
Không gian thẳng đứng được sinh bởi vectơ đơn vị $iz$. Mở rộng $u, v$ thành các trường ngang $U, V$. Đạo hàm của $z \mapsto iz$ dọc theo $U$ là $iU$, và $\langle V, iz \rangle = 0$. Vậy
$$ \langle [U, V], iz \rangle = \langle \bar{\nabla}_U V - \bar{\nabla}_V U, iz \rangle = -\langle V, iU \rangle + \langle U, iV \rangle = -2 \langle iU, V \rangle , $$
trong đó $\bar{\nabla}$ là đạo hàm trong $\mathbb{C}^{n+1}$. Mặt cầu có $K = 1$, nên @eq:rcur-oneill cho $1 + \frac{3}{4} \cdot 4 \langle iu, v \rangle^2$.

Vectơ $iu$ là ngang và trực giao với $u$. Với $n = 1$, không gian ngang có số chiều $2$, nên $v = \pm iu$. Với $n \ge 2$, có một vectơ ngang đơn vị $w$ trực giao với $u$ và $iu$, và $v = \cos t \, iu + \sin t \, w$ cho $1 + 3 \cos^2 t$. Với độ cong Ricci, lấy một cơ sở trực chuẩn $u, iu, w_1, \dots, w_{2n-2}$. Tổng của các độ cong là $4 + (2n - 2)$.
:::

Một đường thẳng phức có $K = 4$. Một mặt phẳng thực, với $\langle iu, v \rangle = 0$, có $K = 1$.

## Các mặt cầu Berger

::: example ex:rcur-berger (Các mặt cầu Berger)
Trên $S^3 = SU(2)$ có các $1$-dạng trực chuẩn bất biến trái với $d\sigma^1 = -2 \sigma^2 \wedge \sigma^3$ và các đẳng thức có được từ nó bằng hoán vị vòng quanh. Dạng $\sigma^3$ đối ngẫu với trường đơn vị dọc theo các thớ Hopf. Với $\varepsilon > 0$, đặt $\theta^1 = \sigma^1$, $\theta^2 = \sigma^2$, $\theta^3 = \varepsilon \sigma^3$. Mêtric $g_\varepsilon = \sum_i (\theta^i)^2$ nhân độ dài của các thớ với $\varepsilon$. Bạn có thể kiểm tra phương trình cấu trúc thứ nhất với
$$ \omega^1_2 = \big( \varepsilon - \tfrac{2}{\varepsilon} \big) \theta^3 , \qquad \omega^2_3 = -\varepsilon \, \theta^1 , \qquad \omega^3_1 = -\varepsilon \, \theta^2 . $$
Khi đó $\Omega^1_2 = (4 - 3\varepsilon^2) \, \theta^1 \wedge \theta^2$, $\Omega^2_3 = \varepsilon^2 \, \theta^2 \wedge \theta^3$ và $\Omega^3_1 = \varepsilon^2 \, \theta^3 \wedge \theta^1$. Vậy các mặt phẳng chứa hướng của thớ có $K = \varepsilon^2$, và mặt phẳng ngang có $K = 4 - 3\varepsilon^2$ (@fig:rcur-berger). Với $\varepsilon < 1$, mọi mặt phẳng có một giá trị nằm giữa hai số này. Thật vậy, với một mặt phẳng có vectơ pháp tuyến đơn vị $\nu$, đó là trung bình của ba giá trị với các trọng số $\nu_i^2$. Đáy luôn là $S^2(\frac{1}{2})$ với $K = 4$. Điều này phù hợp với @eq:rcur-oneill: $|[e_1, e_2]^V| = 2\varepsilon$, và $4 - 3\varepsilon^2 + \frac{3}{4} (2\varepsilon)^2 = 4$.
:::

::: figure fig:rcur-berger {fig=g8-rcur-berger width=1.0}
Các mặt cầu Berger. (a) Độ cong $\varepsilon^2$ của các mặt phẳng chứa hướng của thớ, và độ cong $4 - 3\varepsilon^2$ của mặt phẳng ngang. Dải trong hình chứa mọi độ cong thiết diện. (b) Độ cong vô hướng $8 - 2\varepsilon^2$, với các giá trị từ chương trình (các chấm), và thể tích $2\pi^2 \varepsilon$.
:::

Khi $\varepsilon \to 0$, thể tích tiến về $0$, nhưng mọi độ cong vẫn nằm giữa $0$ và $4$.

::: check chk:rcur-groups
1. Những mặt phẳng bất biến trái nào của $SU(2) \times SU(2)$, với một mêtric tích song bất biến, là phẳng?
2. Cho $\pi \colon M \to N$ là một phép ngập Riemann với $K_N \le 0$. Bạn biết gì về $K_M$ trên các mặt phẳng ngang?
3. Với những $\varepsilon$ nào thì $\operatorname{Ric} > 0$ đối với $g_\varepsilon$?
:::
