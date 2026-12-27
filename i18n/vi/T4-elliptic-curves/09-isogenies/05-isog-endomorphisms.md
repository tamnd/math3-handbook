---
title: Vành tự đồng cấu
source: content/T4-elliptic-curves/09-isogenies/05-isog-endomorphisms.md
source_hash: "7c75674d"
translator: agent
reviewed_by: ""
---

Tổng và hợp thành của các tự đồng cấu lại là tự đồng cấu hoặc bằng không, nên chúng tạo thành một vành.

::: definition def:isog-endomorphism-ring (Vành tự đồng cấu của một đường cong eliptic)
Cho $E$ là một đường cong eliptic trên $K$. **Vành tự đồng cấu của một đường cong eliptic** $E$ là $\operatorname{End}(E) = \operatorname{Hom}(E, E)$, với $(\alpha + \beta)(P) = \alpha(P) + \beta(P)$ và tích $\alpha\beta = \alpha \circ \beta$. Các phần tử khả nghịch của nó tạo thành nhóm $\operatorname{Aut}(E)$ các tự đẳng cấu của $E$.
:::

Các tiên đề vành đúng vì mỗi $\alpha$ là một đồng cấu. Ánh xạ $n \mapsto [n]$ là một đồng cấu vành đơn ánh $\mathbb{Z} \to \operatorname{End}(E)$. Vì bậc có tính nhân, $\operatorname{End}(E)$ không có ước của không, và $\operatorname{Hom}(E, E')$ không có phần tử nào có cấp hữu hạn (@exr:isog-no-zero-divisors). Mọi tự đồng cấu ở đây đều được xét trên $\overline{K}$.

## Các vành có thể xảy ra

::: theorem thm:isog-endomorphism-classification (Vành tự đồng cấu)
Cho $E$ là một đường cong eliptic trên $K$, và $\alpha \in \operatorname{End}(E)$.

1. $t = \alpha + \hat{\alpha}$ là một số nguyên, và $\alpha^2 - t\alpha + \deg \alpha = 0$. Nếu $\alpha \notin \mathbb{Z}$ thì $t^2 < 4\deg \alpha$, và $\mathbb{Z}[\alpha]$ đẳng cấu với $\mathbb{Z}[T]/(T^2 - tT + \deg \alpha)$, một vành con của một trường bậc hai ảo.
2. Vành $\operatorname{End}(E)$ là $\mathbb{Z}$, một order trong một trường bậc hai ảo, hoặc một order trong một đại số quaternion xác định trên $\mathbb{Q}$.
3. Nếu $p = 0$ thì $\operatorname{End}(E)$ giao hoán. Với $E$ trên $\mathbb{F}_q$, nó là một order trong một đại số quaternion khi và chỉ khi $E$ siêu kỳ dị.
:::

Ở đây một *order* là một vành con đồng thời là một $\mathbb{Z}$-môđun tự do có hạng bằng số chiều của đại số; một order trong một trường bậc hai ảo chính là một vành bậc hai ảo. Một đại số quaternion xác định trên $\mathbb{Q}$ có một cơ sở $1, \beta, \gamma, \beta\gamma$ với $\beta^2 = a$, $\gamma^2 = b$ và $\gamma\beta = -\beta\gamma$, trong đó $a$ và $b$ là các số hữu tỉ âm. Ta chứng minh phần 1 và trường hợp $K \subseteq \mathbb{C}$ của phần 3, và trích dẫn phần còn lại.

::: proof
*Phần 1.* Đặt $d = \deg \alpha$. Theo @thm:isog-dual, $\widehat{1 - \alpha}(1 - \alpha) = (1 - \hat{\alpha})(1 - \alpha) = 1 - (\alpha + \hat{\alpha}) + d$. Vậy $\alpha + \hat{\alpha} = 1 + d - \deg(1 - \alpha)$ là một số nguyên $t$, và $\alpha^2 - t\alpha + d = \alpha^2 - (\alpha + \hat{\alpha})\alpha + \hat{\alpha}\alpha = 0$. Theo định nghĩa của $B$ trong @prop:isog-deg-quadratic, $B(1, -\alpha) = \deg(1 - \alpha) - 1 - d = -t$, nên $B(1, \alpha) = t$ theo tính song tuyến tính. Do đó
$$ \deg(m - n\alpha) = m^2 - tmn + dn^2 \geq 0 $$
với mọi số nguyên $m, n$, và $t^2 \leq 4d$ theo cùng mệnh đề đó. Nếu $t^2 = 4d$ thì $\deg(t - 2\alpha) = t^2 - 2t^2 + 4d = 0$, nên $2\alpha = [t]$. Nếu $t$ lẻ thì $[t]$ sẽ là một song ánh trên $E[2]$, trong khi $2\alpha$ triệt tiêu $E[2]$. Vậy $t$ chẵn, và $2(\alpha - t/2) = 0$ cho $\alpha = t/2 \in \mathbb{Z}$. Như vậy với $\alpha \notin \mathbb{Z}$ ta có $t^2 < 4d$. Khi đó dạng toàn phương này xác định dương, và $m - n\alpha \neq 0$ trừ khi $m = n = 0$. Mọi phần tử của $\mathbb{Z}[T]/(T^2 - tT + d)$ đều có dạng $m - nT$, nên $\mathbb{Z}[\alpha]$ đẳng cấu với vành đó, vành này nhúng được vào $\mathbb{Q}(\sqrt{t^2 - 4d})$.

*Phần 3.* Với $K \subseteq \mathbb{C}$, mọi đẳng giống giữa các đường cong trên $\mathbb{C}$ đều đến từ một ánh xạ chỉnh hình giữa các xuyến của chúng [@silverman2009, Theorem VI.4.1]. Khi đó theo @thm:ctor-maps, $\operatorname{End}(E)$ là vành các $c \in \mathbb{C}$ với $c\Lambda \subseteq \Lambda$, và vành này giao hoán.

Các khẳng định còn lại có trong [@silverman2009, Section III.9]. Đó là cận 4 cho hạng, danh sách ba loại vành, và trường hợp một trường tổng quát có đặc số 0. Mối liên hệ với các đường cong siêu kỳ dị là [@silverman2009, Theorem V.3.1], và Deuring đã tìm ra nó [@deuring1941].
:::

Với $\varphi$ trên $\mathbb{F}_q$, phần 1 chính là @lem:ecff-char-poly. Với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, nó cho $\varphi^2 + 3\varphi + 5 = 0$, nên $\varphi$ hành xử như $(-3 \pm \sqrt{-11})/2$.

## Các tự đồng cấu bổ sung

Cho $E$ là $y^2 = x^3 - x$, với $i \in \overline{K}$ là một căn bậc hai của $-1$. Tự đồng cấu $[i](x, y) = (-x, iy)$ có bậc 1 và $[i]^2 = [-1]$ (@exr:isog-i-squared). Vậy $a + bi \mapsto a + b[i]$ là một đồng cấu vành $\mathbb{Z}[i] \to \operatorname{End}(E)$. Ở đây $t = 0$, nên $\deg(a + b[i]) = a^2 + b^2$, đồng cấu này là đơn ánh, và $1 + [i]$ có bậc 2. Hạt nhân của nó là tập các điểm với $(-x, iy) = (x, -y)$, tức là $\{O, (0, 0)\}$.

Đó là hạt nhân của đẳng giống bậc 2 $\phi$ lên $y^2 = x^3 + 4x$ trong @prop:isog-two-isogeny. Vậy @lem:isog-factor cho $1 + [i] = \lambda\phi$ với $\lambda$ có bậc 1. Với $u = 1 + i$, nên $u^4 = -4$, ánh xạ $\lambda(x, y) = (x/u^2, \ y/u^3)$ đưa $y^2 = x^3 + 4x$ về $y^2 = x^3 - x$. Trên xuyến của Chương 8, $[i]$ là phép quay một phần tư vòng $z \mapsto iz$ (@fig:isog-i-action).

::: figure fig:isog-i-action {fig=t4-isog-i-action width=0.7}
Tự đồng cấu $[i]$ của $y^2 = x^3 - x$ trên xuyến $\mathbb{C}/(\mathbb{Z} + \mathbb{Z}i)$ của nó, sau khi co giãn. Phép nhân với $i$ quay hình vuông nét liền một phần tư vòng quanh 0 thành hình vuông nét đứt. Trong bốn điểm có cấp chia hết 2, nó giữ cố định hai điểm được khoanh tròn $0$ và $(1 + i)/2$, tức là $O$ và $(0, 0)$ trên đường cong. Nó hoán đổi $1/2$ và $i/2$, tức là $(1, 0)$ và $(-1, 0)$. Hạt nhân của $1 + [i]$ là $\{0, (1 + i)/2\}$.
:::

Trên $\mathbb{F}_5$, hai đẳng giống bậc 3 của Mục 9.3 nằm trong $\mathbb{Z}[\varphi]$. Theo @lem:ecff-char-poly, $\deg(r + s\varphi) = r^2 - 3rs + 5s^2$. Vậy $2 + \varphi$ và $1 + \varphi$ có bậc 3, và cả hai đều tách được.

1. Trên $E(\mathbb{F}_5)$, ánh xạ $\varphi$ là ánh xạ đồng nhất, nên $(2 + \varphi)P = 3P$, và hạt nhân là $\{O, (2, \pm1)\}$. Theo @lem:isog-factor, $2 + \varphi$ là đẳng giống Vélu lên $y^2 = x^3 + x + 4$, tiếp theo là một đẳng cấu trở về $E$.
2. Nếu $y^2 = 3$ thì $y^4 = 9 = -1$ trong $\mathbb{F}_5$, nên $y^5 = -y$ và $\varphi(1, y) = (1, -y)$. Vậy $\{O, (1, \pm\sqrt3)\}$ là hạt nhân của $1 + \varphi$. Tự đồng cấu Vélu có hạt nhân này bằng $(1 + \varphi)$ nhân với một tự đẳng cấu, và tự đẳng cấu đó là $\pm1$ vì $j = 2$ [@silverman2009, Theorem III.10.1]. Ánh xạ Vélu gửi $(0, 1)$ tới $(4, 2) = 2(0, 1) = (1 + \varphi)(0, 1)$, nên nó là $1 + \varphi$.

## Một vành không giao hoán

Theo @prop:ecff-x3-minus-x, $y^2 = x^3 - x$ siêu kỳ dị trên $\mathbb{F}_p$ với $p \equiv 3 \pmod 4$. Khi đó $i \notin \mathbb{F}_p$, nên $i^p = -i$. Cho $\varphi$ là tự đồng cấu Frobenius trên $\mathbb{F}_p$. Khi đó
$$ \varphi[i](x, y) = (-x^p, \ i^py^p) = (-x^p, -iy^p) , \qquad [i]\varphi(x, y) = (-x^p, \ iy^p) . $$
Vậy $\varphi[i] = -[i]\varphi$. Vì $[i]\varphi \neq 0$ và $\operatorname{End}(E)$ không có phần tử cấp 2, hai tích này khác nhau. Vết là $a_p = 0$, nên $\varphi^2 = -p$. Với $\beta = [i]$ và $\gamma = \varphi$ ta có $\beta^2 = -1$, $\gamma^2 = -p$ và $\gamma\beta = -\beta\gamma$. Một vành không giao hoán thì không phải là $\mathbb{Z}$ và cũng không phải là một order trong một trường. Vậy theo phần 2 của @thm:isog-endomorphism-classification, $\operatorname{End}(E)$ là một order trong một đại số quaternion, đúng như phần 3 dự đoán cho một đường cong siêu kỳ dị. @exr:isog-deuring1941 tính bậc trên $\mathbb{Z} + \mathbb{Z}\beta + \mathbb{Z}\gamma + \mathbb{Z}\beta\gamma$.

::: check chk:isog-endomorphisms
1. Hãy tìm $t$ và phương trình bậc hai trong phần 1 của @thm:isog-endomorphism-classification cho $\alpha = 1 + [i]$ trên $y^2 = x^3 - x$.
2. Trên $\mathbb{F}_5$, hãy tìm $\deg(1 - \varphi)$ cho $y^2 = x^3 + x + 1$, và cho biết nó đếm cái gì.
3. Vì sao $[i]$ và $\varphi$ có thể giao hoán trên $y^2 = x^3 - x$ trên $\mathbb{F}_p$ khi $p \equiv 1 \pmod 4$?
:::
