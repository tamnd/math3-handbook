---
title: "Nâng một phép phân tích nhân tử"
source: content/T5-local-fields/03-hensels-lemma/02-lhen-factorization.md
source_hash: "7a4edbec"
translator: agent
reviewed_by: ""
---

Một nghiệm $a$ của một đa thức là một nhân tử $x - a$. Vậy một bổ đề về các nhân tử chứa bổ đề về các nghiệm. Ta xét một đa thức không có nghiệm nào modulo $5$.

::: example ex:lhen-quartic (Một đa thức bậc bốn modulo các lũy thừa của 5)
Xét $f(x) = x^4 + 1$ trên $\mathbb{Z}_5$. Các bình phương modulo $5$ là $0, 1, 4$, và $f(x) \equiv (x^2 + 2)(x^2 + 3)$. Các nhân tử này nguyên tố cùng nhau. Ta tìm một phép phân tích modulo $25$ và đặt
$$ g = x^2 + 2 + 5s , \qquad h = x^2 + 3 + 5t . $$
Khi đó $gh \equiv x^4 + 5(1 + s + t)x^2 + 6 + 5(3s + 2t) \pmod{25}$. Đây là $x^4 + 1$ khi và chỉ khi $s + t \equiv -1$ và $3s + 2t \equiv -1 \pmod 5$. Nghiệm là $s = 1$, $t = 3$, nên
$$ x^4 + 1 \equiv (x^2 + 7)(x^2 + 18) \pmod{25} . $$
Hai điều kiện này là tuyến tính, và định thức của hệ khác $0$ modulo $5$. Chính ở đây ta cần các nhân tử nguyên tố cùng nhau. Bước tiếp theo dùng cùng hệ đó với một vế phải khác. Lặp lại vô hạn lần, ta được $x^4 + 1 = (x^2 + i)(x^2 - i)$ với căn bậc hai của $-1$
$$ i = 2 + 1 \cdot 5 + 2 \cdot 5^2 + 1 \cdot 5^3 + 3 \cdot 5^4 + \cdots \in \mathbb{Z}_5 . $$ {#eq:lhen-i}
Bảng trong @fig:lhen-lift cho các chữ số sau mỗi bước.
:::

::: figure fig:lhen-lift {fig=t5-lhen-lift width=0.9}
Các hạng tử tự do của hai nhân tử của $x^4 + 1$ trên $\mathbb{Z}_5$, với các chữ số trong cơ số $5$ sau mỗi bước. Một bước xác định thêm một chữ số trong mỗi nhân tử và không thay đổi các chữ số trước đó.
:::

Nếu nhóm giá trị của $K$ trù mật thì không có phần tử đơn trị hóa và không có chữ số tiếp theo. Chứng minh dưới đây thay $\pi$ bằng một hệ số của sai số đầu tiên. Nhờ ý tưởng này, ta không cần giả thiết rằng nhóm giá trị rời rạc.

::: theorem thm:lhen-factorization (Bổ đề Hensel cho phân tích nhân tử) {lean="none: Mathlib có bổ đề Hensel cho nghiệm, nhưng không có cho phân tích nhân tử"}
Cho $K$ là trường đầy đủ, và cho $f \in \mathcal{O}[x]$ với $\bar f \neq 0$. Giả sử $\bar f = g_1h_1$ trong $k[x]$ với các đa thức nguyên tố cùng nhau $g_1, h_1$. Khi đó có $g, h \in \mathcal{O}[x]$ với
$$ f = gh , \qquad \bar g = g_1 , \qquad \bar h = h_1 , \qquad \deg g = \deg g_1 . $$ {#eq:lhen-factorization}
Nếu $g_1$ có hệ số cao nhất 1 thì có đúng một cặp như vậy với $g$ có hệ số cao nhất 1.
:::

Đây là **bổ đề Hensel cho phân tích nhân tử**. Bậc của $h$ là $\deg f - \deg g$, và nó có thể lớn hơn $\deg h_1$. Ta không thể đòi hỏi cả hai nhân tử giữ nguyên bậc, vì $\bar f$ có thể có bậc nhỏ hơn $f$.

::: proof
*Kế hoạch.* Ta bắt đầu với các đa thức nâng $g_0, h_0$ bất kỳ, và gọi $c$ là hệ số lớn nhất trong hai sai số mà ta mắc phải. Sau đó, ta cải thiện các nhân tử modulo $c^2, c^3, \dots$ Mỗi bước giải một phương trình tuyến tính modulo $c$. Tính duy nhất là @cor:lhen-unique-factors dưới đây.

*Bắt đầu.* Đặt $m = \deg g_1$ và $d = \deg f$. Ta chuyển hệ số cao nhất của $g_1$ sang $h_1$ và giả sử $g_1$ có hệ số cao nhất 1. Cuối cùng, ta chuyển một phần tử nâng của hệ số đó trở lại. Khi đó $\deg h_1 = \deg \bar f - m \leq d - m$. Chọn $g_0, h_0 \in \mathcal{O}[x]$ có rút gọn $g_1$ và $h_1$, với $g_0$ có bậc $m$ và hệ số cao nhất 1, và $\deg h_0 \leq d - m$. Vì $g_1$ và $h_1$ nguyên tố cùng nhau, có $a, b \in \mathcal{O}[x]$ với $\bar ag_1 + \bar bh_1 = 1$. Các hệ số của
$$ f - g_0h_0 \qquad \text{và} \qquad ag_0 + bh_0 - 1 $$ {#eq:lhen-errors}
nằm trong $\mathfrak{m}$. Gọi $c$ là một hệ số trong đó có giá trị tuyệt đối lớn nhất. Nếu $c = 0$ thì $f = g_0h_0$ và chứng minh kết thúc. Nếu không, $0 < \lvert c \rvert < 1$. Đối với đa thức, một đồng dư thức modulo $c^n$ có nghĩa là mọi hệ số của hiệu đều nằm trong $c^n\mathcal{O}$. Vậy $f \equiv g_0h_0$ và $ag_0 + bh_0 \equiv 1 \pmod c$.

*Một bước.* Cho $n \geq 1$, và giả sử $g, h$ thỏa mãn $f \equiv gh \pmod{c^n}$, $g \equiv g_0$ và $h \equiv h_0 \pmod c$, với $g$ có bậc $m$ và hệ số cao nhất 1, và $\deg h \leq d - m$. Ta tìm $u, w \in \mathcal{O}[x]$ với $\deg u < m$ và $\deg w \leq d - m$ sao cho $g + c^nu$ và $h + c^nw$ đúng modulo $c^{n + 1}$. Ta viết $f - gh = c^nr$ với $r \in \mathcal{O}[x]$ và $\deg r \leq d$. Ta có
$$ f - (g + c^nu)(h + c^nw) = c^n(r - gw - hu) - c^{2n}uw , $$
nên chỉ cần $g_0w + h_0u \equiv r \pmod c$.

Ta nhân $1 \equiv ag_0 + bh_0$ với $r$ và chia $br$ cho đa thức $g_0$ có hệ số cao nhất 1. Ta được $br = sg_0 + u$ với $\deg u < m$, và
$$ r \equiv arg_0 + brh_0 = (ar + sh_0)g_0 + uh_0 \pmod c . $$ {#eq:lhen-step}
Gọi $w$ là đa thức $ar + sh_0$ sau khi bỏ các hạng tử có hệ số nằm trong $c\mathcal{O}$. Khi đó $g_0w + h_0u \equiv r \pmod c$. Đa thức $r - h_0u$ có bậc không vượt quá $d$. Vì $g_0$ có hệ số cao nhất 1, $g_0w$ có cùng hệ số cao nhất với $w$, và hệ số này không nằm trong $c\mathcal{O}$. Vậy $\deg w \leq d - m$.

*Giới hạn.* Ta bắt đầu với $g_0, h_0$ và lặp lại bước này với $n = 1, 2, \dots$ Các nhân tử sau bước $n$ sai khác các nhân tử trước bước đó một bội của $c^n$. Các bậc bị chặn, $\lvert c \rvert^n \to 0$ và $K$ đầy đủ, nên các hệ số hội tụ. Vành $\mathcal{O}$ đóng trong $K$. Các giới hạn $g, h \in \mathcal{O}[x]$ thỏa mãn $f \equiv gh \pmod{c^n}$ với mọi $n$, nên $f = gh$. Chúng có các rút gọn $g_1, h_1$, và $g$ có bậc $m$ và hệ số cao nhất 1.
:::

Với một nhóm giá trị rời rạc, ta cũng có thể lấy $c = \pi$. Với một nhóm giá trị trù mật, không có $\lvert c \rvert < 1$ lớn nhất, nhưng hai đa thức chỉ có hữu hạn hệ số, và như vậy là đủ.

## Các nhân tử nguyên tố cùng nhau

Các nhân tử trong định lý không chỉ nguyên tố cùng nhau trên $K$. Chúng sinh ra iđêan đơn vị của $\mathcal{O}[x]$. Để thấy điều này, ta cần [[resultant|kết thức]]. Nếu $g$ là đa thức bậc $m$ có hệ số cao nhất 1 trên một vành $A$ thì $A[x]/(g)$ là một $A$-môđun tự do với cơ sở $1, x, \dots, x^{m - 1}$. Ta định nghĩa
$$ \operatorname{Res}(g, h) = \det\bigl( A[x]/(g) \to A[x]/(g) , \; r \mapsto hr \bigr) . $$ {#eq:lhen-resultant}
Với $A = K$ và $g = \prod(x - \alpha_i)$ trên một bao đóng đại số, định thức này bằng $\prod h(\alpha_i)$, vì các $h(\alpha_i)$ là các giá trị riêng của ánh xạ, kể cả bội. Vậy nó trùng với @def:splf-resultant. Định thức bằng $1$ khi $m = 0$.

::: lemma lem:lhen-coprime (Các rút gọn nguyên tố cùng nhau) {lean="none: Mathlib có kết thức, nhưng không có liên hệ của nó với các rút gọn nguyên tố cùng nhau trên một vành địa phương"}
Cho $A$ là một vành địa phương giao hoán với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k$. Cho $g, h \in A[x]$, với $g$ có hệ số cao nhất 1. Các rút gọn $\bar g, \bar h$ nguyên tố cùng nhau trong $k[x]$ khi và chỉ khi $\operatorname{Res}(g, h)$ là một phần tử khả nghịch của $A$. Trong trường hợp này có $a, b \in A[x]$ với $ag + bh = 1$.
:::

::: proof
Rút gọn của $\operatorname{Res}(g, h)$ là $\operatorname{Res}(\bar g, \bar h)$. Định thức này khác $0$ khi và chỉ khi phép nhân với $\bar h$ là song ánh trên $k[x]/(\bar g)$, tức là khi $\bar h$ khả nghịch modulo $\bar g$. Một phần tử của $A$ khả nghịch khi và chỉ khi rút gọn của nó khác $0$. Nếu định thức khả nghịch thì phép nhân với $h$ trên $A[x]/(g)$ là song ánh, nên $bh = 1$ trong vành này với một $b$ nào đó.
:::

::: corollary cor:lhen-unique-factors (Chỉ có một cách nâng) {lean="none: chứng minh cần bổ đề về các rút gọn nguyên tố cùng nhau, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành địa phương giao hoán, và cho $f = gh = g'h'$ trong $A[x]$ với $g, g'$ có hệ số cao nhất 1. Nếu $\bar g = \bar g'$ và $\bar h = \bar h'$, và $\bar g, \bar h$ nguyên tố cùng nhau, thì $g = g'$ và $h = h'$.
:::

::: proof
Các đa thức $\bar g$ và $\bar h'$ nguyên tố cùng nhau. Theo @lem:lhen-coprime, có $a, b$ với $ag + bh' = 1$. Vậy $g' = ag g' + bh'g' = g(ag' + bh)$. Các đa thức $g$ và $g'$ có hệ số cao nhất 1 và có cùng bậc, nên $g = g'$. Khi đó $g(h - h') = 0$ với $g$ có hệ số cao nhất 1, nên $h = h'$.
:::

Chứng minh của @thm:lhen-factorization kết thúc ở đây. Hệ quả này không cần tính đầy đủ và cũng đúng với các vành $\mathcal{O}/\pi^n$. Vậy các chữ số trong @fig:lhen-lift là bắt buộc: chỉ có một phép phân tích $x^4 + 1$ modulo $5^n$ thành các nhân tử có hệ số cao nhất 1 với các rút gọn đã cho.

::: example ex:lhen-cubic-first (Bước đầu tiên đối với đa thức bậc ba)
Trên $\mathbb{Z}_2$, đa thức $P(x)$ của @eq:lhen-cubic có rút gọn $x^2 \cdot (x + 1)$ với các nhân tử nguyên tố cùng nhau. Vậy $P(x) = Q(x)(x - \xi)$ với $\xi \equiv 1 \pmod 2$ và một đa thức $Q(x) \equiv x^2$ có hệ số cao nhất 1. Theo @eq:lhen-cubic-split và @cor:lhen-unique-factors, áp dụng cho $\mathbb{Z}/8$, ta có
$$ Q(x) \equiv x(x + 2) , \qquad \xi \equiv 1 \pmod 8 . $$ {#eq:lhen-cubic-q}
Các bước tiếp theo cho $Q(x) \equiv x^2 + 170x + 56$ và $\xi \equiv 169 \pmod{256}$. Định lý không nói gì về các nhân tử của $Q(x)$, vì $x^2$ không phải là tích của các đa thức nguyên tố cùng nhau khác hằng số. Để tìm hai nghiệm của $Q(x)$, ta cần @sec:lhen-several.
:::

::: pitfall pit:lhen-degree (Nhân tử kia có thể có bậc lớn hơn)
Xét $f(x) = 5x^2 + x + 1$ trên $\mathbb{Z}_5$. Rút gọn của nó là $x + 1$, có bậc $1$. Với $g_1 = x + 1$ và $h_1 = 1$, định lý cho $f = gh$ với $g$ có bậc $1$ và hệ số cao nhất 1. Nhân tử $h$ rút gọn thành $1$, nhưng nó có bậc $1$ và hệ số cao nhất $5$. Vậy $f(x)$ có một nghiệm trong $\mathbb{Z}_5$, còn nghiệm kia có giá trị tuyệt đối $5$. Nếu ta đòi hỏi $\deg h = \deg h_1$ thì không có phép phân tích nào như vậy.
:::

::: check chk:lhen-factorization
1. Tiếp tục @ex:lhen-quartic: tìm phép phân tích của $x^4 + 1$ modulo $125$.
2. @thm:lhen-factorization cho những phép phân tích nào đối với $f(x) = x^2 - 6$ trên $\mathbb{Z}_5$, và những phép phân tích nào đối với $x^2 - 5$?
3. Định lý nói gì nếu $g_1$ là một hằng số?
:::
