---
title: "Vành Hensel"
source: content/T5-local-fields/03-hensels-lemma/07-lhen-henselian.md
source_hash: "61373cda"
translator: agent
reviewed_by: ""
---

Trong chương này, tính đầy đủ chỉ được dùng cho một mục đích, đó là làm cho các dãy hội tụ. Bản thân các kết quả chỉ nói về nghiệm và nhân tử. Những vành nào có các kết quả này mà không đầy đủ?

::: definition def:lhen-henselian (Vành Hensel)
Cho $A$ là một vành địa phương giao hoán với iđêan tối đại $\mathfrak{m}$ và trường thặng dư $k$. $A$ là một **vành Hensel** nếu với mọi $f \in A[x]$ có hệ số cao nhất 1, mỗi nghiệm đơn của $\bar f$ trong $k$ là rút gọn của một nghiệm của $f$ trong $A$. Một giá trị tuyệt đối phi Archimedes trên một trường $K$ có tính chất Hensel nếu vành định giá $\mathcal{O}_K$ của nó là một vành Hensel.
:::

::: lean def:lhen-henselian
:::

Nghiệm được nâng là duy nhất trong mọi vành địa phương. Nếu $b$ và $b + h$ là các nghiệm với $h \in \mathfrak{m}$ và $f'(b)$ khả nghịch thì $0 = f(b + h) = h(f'(b) + gh)$ với $g \in A$, và nhân tử thứ hai khả nghịch.

Mọi vành địa phương đầy đủ là vành Hensel theo @prop:acmp-hensel của A7. Vành định giá của một trường đầy đủ là vành Hensel theo @prop:lhen-newton, kể cả khi nhóm giá trị trù mật. Vành $\mathbb{Z}_{(p)}$ không phải là vành Hensel. Đa thức $x^2 + x + p$ có các nghiệm đơn $0$ và $-1$ modulo $p$. Nó không có nghiệm hữu tỉ, vì biệt thức $1 - 4p$ của nó là số âm.

::: theorem thm:lhen-henselian (Các dạng của tính chất Hensel) {lean="none: Mathlib có vành địa phương Hensel với dạng cho nghiệm đơn, nhưng không có các dạng khác của định lý"}
Cho $K$ là một trường với một giá trị tuyệt đối phi Archimedes và với vành định giá $\mathcal{O}$. Các điều kiện sau tương đương với nhau.

1. $\mathcal{O}$ là vành Hensel.
2. Cho $f \in \mathcal{O}[x]$ có hệ số cao nhất 1, và giả sử $\bar f = g_1h_1$ với $g_1, h_1 \in k[x]$ nguyên tố cùng nhau và có hệ số cao nhất 1. Khi đó có $g, h \in \mathcal{O}[x]$ có hệ số cao nhất 1 với $f = gh$, $\bar g = g_1$ và $\bar h = h_1$.
3. Cho $f \in \mathcal{O}[x]$ và $a \in \mathcal{O}$ với $\lvert f(a) \rvert < \lvert f'(a) \rvert^2$. Khi đó $f$ có một nghiệm $\xi \in \mathcal{O}$ với $\lvert \xi - a \rvert < \lvert f'(a) \rvert$.
:::

::: proof
*Kế hoạch.* Từ (2) và từ (3), ta suy ra ngay (1). Đối với (1) $\Rightarrow$ (3), ta đổi biến. Đối với (1) $\Rightarrow$ (2), ta phân tích trên bổ sung đầy đủ và chứng tỏ rằng các hệ số của các nhân tử nằm trong $K$. Để làm điều này, ta dựng từ $f$ các đa thức có một nghiệm đơn modulo $\mathfrak{m}$.

*(2) $\Rightarrow$ (1).* Nếu $\alpha$ là một nghiệm đơn của $\bar f$ thì $\bar f = (x - \alpha)h_1$ với các nhân tử nguyên tố cùng nhau. Nhân tử $g$ nằm trên $x - \alpha$ có bậc $1$ và cho nghiệm cần tìm.

*(3) $\Rightarrow$ (1).* Nếu $a$ đại diện cho một nghiệm đơn thì $\lvert f(a) \rvert < 1 = \lvert f'(a) \rvert^2$.

*(1) $\Rightarrow$ (3).* Đặt $\delta = f'(a)$ và $f(a) = c\delta^2$ với $\lvert c \rvert < 1$. Nếu $c = 0$, lấy $\xi = a$. Nếu không, ta khai triển $f(a + \delta y)$ theo các lũy thừa của $y$. Hệ số của $y^i$ nằm trong $\delta^i\mathcal{O}$, nên
$$ f(a + \delta y) = \delta^2\Bigl( c + y + \sum_{i = 2}^{n} e_iy^i \Bigr) , \qquad e_i \in \mathcal{O} , \quad n \geq 2 . $$
Ta đặt $y = c/w$, nhân biểu thức trong ngoặc với $w^n/c$, và được đa thức có hệ số cao nhất 1
$$ G(w) = w^n + w^{n - 1} + \sum_{i = 2}^{n} e_ic^{i - 1}w^{n - i} \in \mathcal{O}[w] . $$ {#eq:lhen-reversed}
Rút gọn của nó là $w^{n - 1}(w + 1)$, với nghiệm đơn $-1$. Theo (1), nó có một nghiệm $w \equiv -1$, và $w$ khả nghịch. Vậy $\xi = a + \delta c/w$ là một nghiệm của $f$ với $\lvert \xi - a \rvert = \lvert \delta c \rvert < \lvert \delta \rvert$.

*(1) $\Rightarrow$ (2).* Nếu giá trị tuyệt đối tầm thường thì $\mathcal{O} = k$ và không có gì phải chứng minh. Giả sử nó không tầm thường. Khi đó $\mathfrak{m}$ vô hạn. Gọi $\hat K$ là bổ sung đầy đủ, với vành định giá $\hat{\mathcal{O}}$. Nó có cùng trường thặng dư $k$ theo @prop:lcmp-invariants. Theo @thm:lhen-factorization, có $g, h \in \hat{\mathcal{O}}[x]$ có hệ số cao nhất 1 với $f = gh$, $\bar g = g_1$ và $\bar h = h_1$. Ta chứng tỏ rằng $g \in K[x]$.

Đặt $d = \deg f$, $m = \deg g$, và gọi $\alpha_1, \dots, \alpha_d$ là các nghiệm của $f$ trong một bao đóng đại số của $\hat K$. Với $w \in \mathcal{O}[x]$, đặt
$$ F_w(T) = \prod_{S} \Bigl( T - \prod_{i \in S} w(\alpha_i) \Bigr) , $$ {#eq:lhen-resolvent}
trong đó $S$ chạy qua các tập con có $m$ phần tử của $\{1, \dots, d\}$. Các hệ số của $F_w$ đối xứng theo các $\alpha_i$. Vậy chúng là các đa thức với hệ số nguyên theo các hệ số của $f$ và $w$, và $F_w \in \mathcal{O}[T]$. Cùng công thức đó với các nghiệm của $\bar f$ cho rút gọn $\bar F_w$.

Các đa thức $g_1$ và $h_1$ nguyên tố cùng nhau. Vậy có $u \in \mathcal{O}[x]$ với $\bar u \equiv 1$ modulo $g_1$ và $\bar u \equiv 0$ modulo $h_1$. Với $c \in \mathfrak{m}$, đặt $w = u \cdot (1 + cx)$. Khi đó $\bar w = \bar u$ có giá trị $1$ tại $m$ nghiệm của $g_1$ và giá trị $0$ tại $d - m$ nghiệm của $h_1$. Tích trên $S$ bằng $1$ nếu $S$ gồm các nghiệm của $g_1$, và bằng $0$ với mọi $S$ khác. Vậy
$$ \bar F_w(T) = (T - 1)\,T^{N - 1} , \qquad N = \binom dm . $$
Theo (1), có một nghiệm $\theta \in \mathcal{O}$ của $F_w$ với $\theta \equiv 1$. Trong $\hat{\mathcal{O}}$, ta đã biết một nghiệm khác của $F_w$ có rút gọn $1$, đó là tích trên các nghiệm của $g$, tức là $\operatorname{Res}(g, w)$. Một nghiệm đơn chỉ có một cách nâng, nên
$$ \rho(c) := \operatorname{Res}(g, w) = \operatorname{Res}(g, u)\prod_{g(\alpha) = 0}(1 + c\alpha) \in \mathcal{O} . $$ {#eq:lhen-rho}

Với $c = 0$, điều này nói rằng $\rho(0) = \operatorname{Res}(g, u)$ nằm trong $\mathcal{O}$, và nó khả nghịch. Vậy
$$ \frac{\rho(c)}{\rho(0)} = 1 + s_1c + s_2c^2 + \dots + s_mc^m \in \mathcal{O} \qquad \text{với mọi } c \in \mathfrak{m} , $$
trong đó các $s_i$ là các đa thức đối xứng sơ cấp của các nghiệm của $g$. Ta lấy $m + 1$ phần tử khác nhau $c \in \mathfrak{m}$. Hệ Vandermonde với các ẩn $1, s_1, \dots, s_m$ có mọi hệ số và mọi vế phải nằm trong $K$, nên mọi $s_i$ nằm trong $K$. Sai khác dấu, chúng là các hệ số của $g$, nên $g \in K[x]$. Bằng phép chia, $h \in K[x]$. Các hệ số nằm trong $\hat{\mathcal{O}} \cap K = \mathcal{O}$.
:::

Vậy mọi kết quả của chương này suy ra từ điều kiện của Newton với một ẩn đều đúng với các giá trị tuyệt đối có tính chất Hensel: @prop:lhen-roots-of-unity khi trường thặng dư hữu hạn, @prop:lhen-powers và phần 1 của @prop:lhen-smooth.

## Một vành Hensel không đầy đủ

::: proposition prop:lhen-algebraic (Các số nguyên $p$-adic đại số) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Gọi $A$ là tập tất cả các phần tử của $\mathbb{Z}_p$ đại số trên $\mathbb{Q}$. Khi đó $A$ là một vành định giá rời rạc và là vành Hensel, với iđêan tối đại $pA$ và trường thặng dư $\mathbb{F}_p$, và $A$ không đầy đủ.
:::

::: proof
Các phần tử của $\mathbb{Q}_p$ đại số trên $\mathbb{Q}$ tạo thành một trường $K_0$, và $A = K_0 \cap \mathbb{Z}_p$ là vành định giá của trường này đối với hạn chế của giá trị tuyệt đối lên nó. Nhóm giá trị trùng với nhóm giá trị của $\mathbb{Q}_p$, vì $p \in K_0$. Trường thặng dư là $\mathbb{F}_p$, vì $\mathbb{Z} \subseteq A$.

Cho $f \in A[x]$ có hệ số cao nhất 1 và có một nghiệm đơn modulo $p$. Theo @thm:padl-hensel, nghiệm này được nâng thành một nghiệm $\xi \in \mathbb{Z}_p$. Phần tử $\xi$ đại số trên $K_0$, và $K_0$ đại số trên $\mathbb{Q}$, nên $\xi$ đại số trên $\mathbb{Q}$ và nằm trong $A$. Vậy $A$ là vành Hensel.

Chỉ có đếm được phần tử đại số, còn $\mathbb{Z}_p$ không đếm được. Vậy $A \neq \mathbb{Z}_p$. Tập $A$ chứa $\mathbb{Z}$, và $\mathbb{Z}$ trù mật trong $\mathbb{Z}_p$. Nếu $A$ đầy đủ thì nó đóng và bằng $\mathbb{Z}_p$, nên $A$ không đầy đủ.
:::

@fig:lhen-henselian so sánh ba vành với $p = 7$. Vành $\mathbb{Z}_{(7)}$ chứa nghiệm của $3x - 1$, và chỉ $A$ và $\mathbb{Z}_7$ chứa các nghiệm của $x^2 - 2$. Số $\sum_n 7^{n!}$ nằm trong $\mathbb{Z}_7$. Nó không phải là số đại số, theo lập luận của Liouville (@exr:lhen-liouville). Vậy $A$ không chứa số này.

::: figure fig:lhen-henselian {fig=t5-lhen-henselian width=0.95}
Ba vành có cùng trường thặng dư $\mathbb{F}_7$: địa phương hóa của $\mathbb{Z}$ tại $7$, vành $A$ gồm các phần tử đại số của $\mathbb{Z}_7$, và $\mathbb{Z}_7$. Mỗi dòng ứng với một vành và nêu một đa thức có một nghiệm nằm trong vành đó nhưng không nằm trong vành nào nhỏ hơn trong ba vành. Hai cột cho biết vành có phải là vành Hensel hay không và có đầy đủ hay không.
:::

Mọi vành Hensel nằm giữa $\mathbb{Z}_{(p)}$ và $\mathbb{Z}_p$ đều chứa $A$. Đây là một định lý [@nagata1962], và ta không cần tới nó. Vành $A$ được gọi là Hensel hóa của $\mathbb{Z}_{(p)}$. Hình học đại số dùng các Hensel hóa vì các phần tử của chúng là đại số, nên đến từ các mở rộng hữu hạn, còn các bổ sung đầy đủ làm mất tính chất này.

::: pitfall pit:lhen-monic-needed (Nghiệm nguyên và mọi nghiệm)
Khẳng định (2) của @thm:lhen-henselian nói về các đa thức có hệ số cao nhất 1, còn @thm:lhen-factorization nói về mọi $f$ với $\bar f \neq 0$. Đừng hiểu (1) là một khẳng định về mọi nghiệm. Đa thức $(x - 1)(x^2 - 5)$ trên $\mathbb{Z}_5$ có rút gọn $(x - 1)x^2$. Nghiệm đơn $1$ được nâng, nhưng nghiệm kép $0$ không phải là rút gọn của một nghiệm trong $\mathbb{Z}_5$.
:::

::: check chk:lhen-henselian
1. Một trường có phải là một vành Hensel không?
2. Dùng một đa thức $x^2 - c$ để chứng tỏ rằng $\mathbb{Z}_{(2)}$ không thỏa mãn (3) của @thm:lhen-henselian.
3. Với $p = 7$, vành $A$ của @prop:lhen-algebraic có chứa một căn bậc hai của $2$, của $3$ và của $15$ hay không?
:::
