---
title: "Các chỗ của k(t)"
source: content/T5-local-fields/01-absolute-values/06-labs-rational-functions.md
source_hash: "2d4586c5"
translator: agent
reviewed_by: ""
---

## Cấp tại một đa thức

Cho $k$ là một trường và $K = k(t)$. Trên $\mathbb{C}$, các thừa số $t - a$ cho các chỗ. Trên các trường khác, các đa thức bất khả quy bậc cao hơn cũng cho các chỗ.

Cho $P \in k[t]$ là một đa thức bất khả quy có hệ số cao nhất 1. Với $f \in K^\times$, gọi $\operatorname{ord}_P(f)$ là số mũ của $P$ trong phép phân tích $f$ thành các đa thức bất khả quy, với số mũ âm cho mẫu số. Viết $f = \frac gh$ với $g, h \in k[t]$. Ta đặt $\operatorname{ord}_\infty(f) = \deg h - \deg g$. Số này chỉ phụ thuộc vào $f$. Ta cố định $c > 1$ và định nghĩa, với $f \neq 0$,
$$ \lvert f \rvert_P = c^{-\deg(P) \operatorname{ord}_P(f)} , \qquad \lvert f \rvert_\infty = c^{-\operatorname{ord}_\infty(f)} = c^{\deg g - \deg h} . $$ {#eq:labs-place-values}
Nếu $k$ hữu hạn với $q$ phần tử thì cách chọn thông thường là $c = q$. Khi đó $\lvert P \rvert_P = \frac{1}{q^{\deg P}}$, và $q^{\deg P}$ là số phần tử của $k[t]/(P)$. Vậy điều này giống như $\lvert p \rvert_p = \frac1p$.

Đây là các giá trị tuyệt đối phi Archimedes. Với $P$, lý do giống như với một số nguyên tố. Hai hàm $f_1, f_2$ với $\operatorname{ord}_P \geq n$ là $P^n$ nhân với các phân thức có mẫu số không chia hết cho $P$, và tổng của chúng cũng vậy. Với vô cực, ta đặt $t = \frac1u$. Một đa thức $a_nt^n + \dots + a_0$ với $a_n \neq 0$ trở thành $u^{-n}(a_n + \dots + a_0u^n)$, và biểu thức trong ngoặc không chia hết cho $u$. Vậy $\operatorname{ord}_\infty$ trên $k(t)$ là cấp tại đa thức $u$ trên $k(u)$.

::: theorem thm:labs-rational-places (Các chỗ của $k(t)$ tầm thường trên $k$)
Cho $k$ là một trường, và cho $\lvert f \rvert$ là một giá trị tuyệt đối không tầm thường trên $k(t)$ với $\lvert a \rvert = 1$ với mọi $a \in k^\times$. Khi đó đúng một trong hai trường hợp sau xảy ra:

1. $\lvert f \rvert$ tương đương với $\lvert f \rvert_P$ với đúng một đa thức bất khả quy $P \in k[t]$ có hệ số cao nhất 1;
2. $\lvert f \rvert$ tương đương với $\lvert f \rvert_\infty$.

Trường thặng dư là $k[t]/(P)$ trong trường hợp thứ nhất và là $k$ trong trường hợp thứ hai.
:::

::: lean thm:labs-rational-places
:::

Kế hoạch giống như của định lý Ostrowski. Nếu $t$ không lớn thì các đa thức nhỏ tạo thành một iđêan nguyên tố, và iđêan này cho $P$. Nếu $t$ lớn thì hạng tử bậc cao nhất quyết định độ lớn, và ta ở vô cực.

::: proof
Các số nguyên $n \cdot 1$ nằm trong $k$, nên độ lớn của chúng không vượt quá $1$. Theo @prop:padl-nonarchimedean, giá trị tuyệt đối là phi Archimedes.

*Trường hợp 1: $\lvert t \rvert \leq 1$.* Khi đó $\lvert g \rvert \leq 1$ với mọi $g \in k[t]$ theo bất đẳng thức tam giác mạnh. Đặt $\mathfrak{a} = \{g \in k[t] : \lvert g \rvert < 1\}$. Đây là một iđêan, và $1 \notin \mathfrak{a}$. Nếu $g, h \notin \mathfrak{a}$ thì $\lvert gh \rvert = 1$ và $gh \notin \mathfrak{a}$. Vậy $\mathfrak{a}$ là một iđêan nguyên tố. Nó khác $0$, vì nếu không thì mọi đa thức khác không và mọi thương của chúng đều có độ lớn $1$. Vậy $\mathfrak{a} = (P)$ với đúng một đa thức bất khả quy $P$ có hệ số cao nhất 1. Mỗi $f \in K^\times$ có dạng $P^n\frac gh$ với $n = \operatorname{ord}_P(f)$ và các đa thức $g, h$ không chia hết cho $P$. Vậy $\lvert g \rvert = \lvert h \rvert = 1$ và $\lvert f \rvert = \lvert P \rvert^{\operatorname{ord}_P(f)}$. Vì $0 < \lvert P \rvert < 1$, đây là một lũy thừa của $\lvert f \rvert_P$ với số mũ dương.

*Trường hợp 2: $\lvert t \rvert > 1$.* Cho $g = a_nt^n + \dots + a_0$ với $a_n \neq 0$. Các hạng tử khác không có các độ lớn $\lvert t \rvert^i$, và $\lvert t \rvert^n$ lớn hơn các độ lớn khác. Vậy $\lvert g \rvert = \lvert t \rvert^{\deg g}$. Với $f = \frac gh$, ta được $\lvert f \rvert = \lvert t \rvert^{-\operatorname{ord}_\infty(f)}$, một lũy thừa của $\lvert f \rvert_\infty$ với số mũ dương.

*Không có hai giá trị nào tương đương.* Đa thức $P$ có $\lvert P \rvert_P < 1$ và $\lvert P \rvert_\infty > 1$. Với một đa thức bất khả quy khác $Q$ có hệ số cao nhất 1, ta có $\lvert P \rvert_Q = 1$. Hai giá trị tuyệt đối tương đương luôn cho cùng một câu trả lời khi ta hỏi một độ lớn có nhỏ hơn $1$ hay không.

*Trường thặng dư.* Gọi $\mathcal{O}$ là vành định giá của $P$ với iđêan tối đại $\mathfrak{m}$. Ánh xạ $k[t] \to \mathcal{O}/\mathfrak{m}$ có hạt nhân $(P)$. Nó là toàn ánh: cho $\frac gh \in \mathcal{O}$ với $P \nmid h$. Vì $k[t]/(P)$ là một trường, có $h' \in k[t]$ với $hh' \equiv 1 \pmod P$, và $\frac gh - gh' = \frac{g(1 - hh')}{h} \in \mathfrak{m}$. Vậy trường thặng dư là $k[t]/(P)$. Chỗ $\infty$ là chỗ $u$ của $k(u)$, với trường thặng dư $k[u]/(u) = k$.
:::

Nếu $k$ hữu hạn, hoặc đại số trên một trường hữu hạn, thì mọi giá trị tuyệt đối đều tầm thường trên $k$ theo @prop:labs-characteristic-p. Vậy định lý cho mọi chỗ của $k(t)$. Không có chỗ Archimedes nào. Với $k = \mathbb{Q}$ còn có nhiều chỗ khác, như @sec:labs-definition và @sec:labs-gauss-norm cho thấy.

## Các chỗ trên trường có hai phần tử

Bậc của một chỗ của $k(t)$ là bậc của trường thặng dư của nó trên $k$. Với $P$, bậc này là $\deg P$, và với $\infty$ nó là $1$.

::: example ex:labs-places-f2 (Các chỗ bậc nhỏ của $\mathbb{F}_2(t)$)
Một đa thức bậc $2$ hoặc $3$ trên $\mathbb{F}_2$ bất khả quy khi và chỉ khi nó không có nghiệm. Để $0$ không phải là nghiệm, hạng tử tự do phải bằng $1$, và để $1$ không phải là nghiệm, số các hạng tử phải là số lẻ. Còn lại danh sách sau.

| bậc | các chỗ | trường thặng dư |
| --- | --- | --- |
| $1$ | $t$, $t + 1$, $\infty$ | $\mathbb{F}_2$ |
| $2$ | $t^2 + t + 1$ | $\mathbb{F}_4$ |
| $3$ | $t^3 + t + 1$, $t^3 + t^2 + 1$ | $\mathbb{F}_8$ |

@fig:labs-places cho thấy danh sách này.
:::

::: figure fig:labs-places {fig=t5-labs-places width=0.95}
Sáu chỗ của $\mathbb{F}_2(t)$ có bậc không vượt quá $3$. Độ cao là bậc. Một chỗ bậc $d$ ứng với $d$ điểm liên hợp trên một bao đóng đại số của $\mathbb{F}_2$, được vẽ thành các chấm nhỏ.
:::

Vì sao nhiều điểm lại cho một chỗ? Gọi $\alpha$ và $\alpha + 1$ là các nghiệm của $t^2 + t + 1$ trong $\mathbb{F}_4$. Một hàm $f \in \mathbb{F}_2(t)$ có không điểm tại $\alpha$ thì cũng có không điểm tại $\alpha + 1$, vì tự đẳng cấu không tầm thường của $\mathbb{F}_4$ đổi chỗ hai điểm này và không làm thay đổi các hệ số của $f$. Các hàm trên $\mathbb{F}_2$ không tách được hai điểm. Vậy chúng tạo thành một chỗ, và chỗ này được tính hai lần trong tổng các cấp.

## Công thức tích

::: proposition prop:labs-product-formula (Công thức tích cho $k(t)$) {lean="none: thư viện này chỉ có công thức cho các đa thức, không có cho các hàm hữu tỉ"}
Cho $f \in k(t)^\times$. Khi đó $\operatorname{ord}_P(f) = 0$ với mọi $P$ trừ hữu hạn đa thức, và
$$ \operatorname{ord}_\infty(f) + \sum_P \deg(P)\operatorname{ord}_P(f) = 0 , \qquad \text{tức là} \qquad \lvert f \rvert_\infty \cdot \prod_P \lvert f \rvert_P = 1 . $$ {#eq:labs-product-formula}
Ở đây $P$ chạy qua các đa thức bất khả quy có hệ số cao nhất 1 trong $k[t]$.
:::

::: proof
Do tính phân tích duy nhất, $f = a\prod_P P^{n_P}$ với $a \in k^\times$ và $n_P = \operatorname{ord}_P(f)$, trong đó hầu hết các $n_P$ bằng $0$. Bậc của tử số trừ bậc của mẫu số là $\sum_P n_P\deg P$, và số này là $-\operatorname{ord}_\infty(f)$. Dạng thứ hai suy ra từ @eq:labs-place-values.
:::

::: example ex:labs-product-f2 (Một hàm trên $\mathbb{F}_2$)
Lấy $f = \frac{t^4 + t}{t^3 + t + 1}$ trên $\mathbb{F}_2$. Tử số là $t(t^3 + 1) = t(t + 1)(t^2 + t + 1)$. Các cấp là $1$ tại $t$, tại $t + 1$ và tại $t^2 + t + 1$, là $-1$ tại $t^3 + t + 1$, và $\operatorname{ord}_\infty(f) = 3 - 4 = -1$. Tổng với các bậc làm trọng số là $1 + 1 + 2 - 3 - 1 = 0$. Không có trọng số, tổng là $1$. Với $c = 2$, các độ lớn là $\frac12, \frac12, \frac14, 8, 2$, và tích của chúng là $1$.
:::

Công thức tích có ngay một ứng dụng đầu tiên. Một hàm khác không, không có cực điểm tại chỗ nào, thì cũng không có không điểm nào (@exr:labs-no-pole).

Bổ sung đầy đủ của $k(t)$ tại chỗ $t$ là $k((t))$, và tại chỗ $\infty$ là $k((\frac 1t))$. Chương 2 mô tả bổ sung đầy đủ tại mọi chỗ.

::: check chk:labs-rational-functions
1. Tìm mọi cấp của $\frac{t^2 + 1}{t^3 + t^2 + 1}$ trên $\mathbb{F}_2$, và kiểm tra công thức tích.
2. $\mathbb{F}_3(t)$ có bao nhiêu chỗ bậc $1$ và bao nhiêu chỗ bậc $2$?
3. Các chỗ của $\mathbb{R}(t)$ tầm thường trên $\mathbb{R}$ có những bậc nào, và các trường thặng dư của chúng là gì?
:::
