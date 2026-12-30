---
title: Định lý cơ bản của đại số
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/02-fundamental-theorem.md
source_hash: "c3ebe480"
translator: agent
reviewed_by: ""
---

Đa thức thực $x^2 + 1$ không có nghiệm thực. Số phức được tạo ra để cho nó một nghiệm, đó là số $i$. Một câu hỏi mới nảy sinh. Liệu ta lại cần một loại số mới cho $z^2 = i$, hay cho $z^5 + z + 1 = 0$? Chương 10 đã cho thấy $z^n = w$ luôn có nghiệm trong $\mathbb{C}$. Câu trả lời cũng như vậy với mọi đa thức.

::: theorem thm:fta-fundamental (Định lý cơ bản của đại số)
Mọi đa thức bậc $n \ge 1$ với hệ số phức đều có ít nhất một nghiệm phức.
:::

Ta gọi khẳng định này là **định lý cơ bản của đại số**. Mục 3 giải thích vì sao nó đúng, bằng hình ảnh các đường tròn và ảnh của chúng. Lời giải thích đó dùng hai sự kiện về hàm số liên tục, và các tập sau sẽ chứng minh chúng. Gauss công bố một chứng minh đầy đủ năm 1816 (xem phần ghi chú).

::: lean thm:fta-fundamental
:::

Định lý cho một nghiệm. Sau đó định lý về nghiệm và nhân tử cho tất cả các nghiệm.

::: corollary cor:fta-linear-factors (Các nhân tử bậc một)
Cho $p$ là một đa thức bậc $n \ge 1$ với hệ số phức và hệ số cao nhất $a_n$. Khi đó có các số phức $z_1, z_2, \dots, z_n$, không nhất thiết phân biệt, sao cho
$$ p(z) = a_n\,(z - z_1)(z - z_2) \cdots (z - z_n). $$ {#eq:fta-linear-factors}
Các nghiệm của $p$ là các số $z_1, \dots, z_n$, và không có số nào khác.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 1$, $a_1 z + a_0 = a_1\left(z - \left(-\frac{a_0}{a_1}\right)\right)$. Cho $n \ge 2$. Theo @thm:fta-fundamental, $p$ có một nghiệm $z_1$, và theo @thm:fta-factor, $p(z) = (z - z_1)\,q(z)$, trong đó $q$ có bậc $n - 1$ và hệ số cao nhất $a_n$. Theo giả thiết quy nạp, $q(z) = a_n(z - z_2) \cdots (z - z_n)$. Với khẳng định cuối, thay $z = c$ vào @eq:fta-linear-factors. Tích bằng $0$ khi và chỉ khi có một thừa số $c - z_j$ bằng $0$.
:::

::: lean cor:fta-linear-factors
:::

Một số có thể xuất hiện nhiều lần trong dãy $z_1, \dots, z_n$. Chẳng hạn, $z^3 - 3z + 2 = (z - 1)^2(z + 2)$. Số lần $c$ xuất hiện là [bội]{.idx} của nghiệm $c$. Ở đây $1$ là nghiệm bội $2$, và $-2$ là nghiệm bội $1$. Nếu ta đếm mỗi nghiệm một số lần bằng bội của nó, thì một đa thức bậc $n$ có đúng $n$ nghiệm.

::: example ex:fta-z4-minus-1
Các nghiệm của $z^4 - 1$ là các căn bậc bốn của đơn vị $1, i, -1, -i$. Vậy
$$ z^4 - 1 = (z - 1)(z - i)(z + 1)(z + i). $$
Tương tự, $z^n - 1 = (z - 1)(z - \omega)(z - \omega^2) \cdots (z - \omega^{n - 1})$ với mọi $n \ge 1$.
:::

Các nhân tử cũng cho biết độ lớn của $p(z)$. Lấy môđun hai vế của @eq:fta-linear-factors:
$$ |p(z)| = |a_n|\,|z - z_1|\,|z - z_2| \cdots |z - z_n|. $$ {#eq:fta-distances}
Mỗi $|z - z_j|$ là khoảng cách từ $z$ đến nghiệm $z_j$. Vậy $|p(z)|$ bằng $|a_n|$ nhân với tích các khoảng cách từ $z$ đến các nghiệm (@fig:fta-product). Nó bằng $0$ đúng tại các nghiệm, và có giá trị nhỏ ở gần một nghiệm.

::: figure fig:fta-product {fig=s23-fta-product width=0.5}
Với $p(z) = z^3 - z + 1$ và $z = 1 + i$, tích $d_1 d_2 d_3$ của các khoảng cách đến ba nghiệm bằng $|p(1 + i)| = |-2 + i| = \sqrt{5}$.
:::

## Đa thức với hệ số thực

Một đa thức với hệ số thực cũng là một đa thức với hệ số phức, nên nó có $n$ nghiệm phức. Các nghiệm này có một tính đối xứng.

::: theorem thm:fta-conjugate-roots (Nghiệm liên hợp)
Cho $p$ là một đa thức với hệ số thực. Nếu $c$ là một nghiệm của $p$ thì $\overline{c}$ cũng là một nghiệm của $p$.
:::

::: proof
Liên hợp của một tổng bằng tổng các liên hợp, và liên hợp của một tích bằng tích các liên hợp (Chương 6, @prop:cx-conj-rules). Một số thực $a$ có $\overline{a} = a$. Vậy
$$ \overline{p(c)} = \overline{a_n}\,\overline{c}^{\,n} + \dots + \overline{a_1}\,\overline{c} + \overline{a_0} = a_n\,\overline{c}^{\,n} + \dots + a_1\,\overline{c} + a_0 = p(\overline{c}). $$
Nếu $p(c) = 0$ thì $p(\overline{c}) = \overline{0} = 0$.
:::

::: lean thm:fta-conjugate-roots
:::

Như vậy các nghiệm của một đa thức thực đối xứng nhau qua trục thực. Hình (a) của @fig:fta-conjugate cho thấy năm nghiệm của $z^5 + z + 1$. Hai trong số đó là các căn bậc ba của đơn vị $\omega$ và $\overline{\omega}$, vì $z^5 + z + 1 = (z^2 + z + 1)(z^3 - z^2 + 1)$.

::: figure fig:fta-conjugate {fig=s23-fta-conjugate width=0.8}
(a) Các nghiệm của $z^5 + z + 1$ đi theo từng cặp liên hợp, cộng thêm một nghiệm thực. (b) Các nghiệm của $z^3 - i$ là $-i$ và $\pm\frac{\sqrt{3}}{2} + \frac{1}{2}\,i$. Số liên hợp $i$ của nghiệm $-i$ không phải là nghiệm.
:::

::: pitfall pit:fta-real-coefficients (Các hệ số phải là số thực)
@thm:fta-conjugate-roots cần các hệ số thực. Đa thức $z - i$ có nghiệm $i$, nhưng không có nghiệm $-i$. Hình (b) của @fig:fta-conjugate vẽ $z^3 - i$: nghiệm $-i$ có ở đó, nhưng số liên hợp của nó thì không. Trước khi dùng nghiệm liên hợp, hãy kiểm tra rằng mọi hệ số đều là số thực.
:::

Với một cặp nghiệm liên hợp $c$ và $\overline{c}$, tích của hai nhân tử là một đa thức thực:
$$ (z - c)(z - \overline{c}) = z^2 - (c + \overline{c})\,z + c\,\overline{c} = z^2 - 2\operatorname{Re} c \; z + |c|^2. $$ {#eq:fta-real-quadratic}
Điều này cho một cách phân tích chỉ dùng số thực.

::: corollary cor:fta-real-factors (Các nhân tử thực)
Mọi đa thức bậc $n \ge 1$ với hệ số thực đều là tích của một số thực, các nhân tử thực $x - r$, và các nhân tử thực $x^2 + bx + d$ với $b^2 - 4d < 0$.
:::

::: proof
Ta quy nạp theo $n$. Nếu $p$ có một nghiệm thực $r$ thì $p(x) = (x - r)\,q(x)$. Phép chia trong chứng minh của @thm:fta-factor chỉ dùng các hệ số của $p$ và số $r$, nên $q$ có hệ số thực. Nếu không, theo @thm:fta-fundamental, $p$ có một nghiệm $c$ không thực, và $\overline{c} \ne c$ cũng là một nghiệm. Áp dụng @thm:fta-factor hai lần, $p(x) = (x - c)(x - \overline{c})\,q(x)$, và tích của hai nhân tử đầu là đa thức bậc hai thực $s(x)$ của @eq:fta-real-quadratic. Đa thức này không có nghiệm thực, nên $b^2 - 4d < 0$. Bây giờ ta chứng tỏ $q$ cũng có hệ số thực. Thật vậy, gọi $\overline{q}$ là đa thức có các hệ số là liên hợp của các hệ số của $q$. Khi đó $s\,\overline{q} = \overline{p} = p = s\,q$, nên $s\,(q - \overline{q})$ là đa thức không. Nếu $q - \overline{q}$ khác đa thức không thì tích sẽ có hệ số cao nhất khác $0$. Vậy $q = \overline{q}$. Áp dụng giả thiết quy nạp cho $q$.
:::

::: lean cor:fta-real-factors
:::

::: example ex:fta-leibniz
Phân tích $x^4 + 1$ thành các nhân tử thực.

Các nghiệm của $z^4 = -1$ là $\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$ và $-\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$. Với cặp thứ nhất, $2\operatorname{Re} c = \sqrt{2}$ và $|c|^2 = 1$. Với cặp thứ hai, $2\operatorname{Re} c = -\sqrt{2}$ và $|c|^2 = 1$. Theo @eq:fta-real-quadratic,
$$ x^4 + 1 = \left(x^2 - \sqrt{2}\,x + 1\right)\left(x^2 + \sqrt{2}\,x + 1\right). $$
Kiểm tra: tích bằng $(x^2 + 1)^2 - 2x^2 = x^4 + 1$. @fig:fta-real-factors vẽ hai cặp nghiệm.
:::

::: figure fig:fta-real-factors {fig=s23-fta-real-factors width=0.55}
Bốn nghiệm của $x^4 + 1$. Mỗi cặp liên hợp cho một nhân tử bậc hai thực.
:::

Các nhân tử bậc hai có bậc chẵn. Vậy một đa thức thực bậc lẻ phải có một nhân tử $x - r$.

::: corollary cor:fta-odd-degree (Bậc lẻ)
Mọi đa thức bậc lẻ với hệ số thực đều có ít nhất một nghiệm thực.
:::

::: proof
Trong @cor:fta-real-factors, bậc của $p$ bằng số nhân tử $x - r$ cộng hai lần số nhân tử bậc hai. Nếu bậc là số lẻ thì số nhân tử $x - r$ là số lẻ, nên nó ít nhất bằng $1$, và $r$ là một nghiệm thực.
:::

::: lean cor:fta-odd-degree
:::

Đồ thị thực cũng cho thấy điều này: với bậc lẻ và $a_n > 0$, $p(x)$ âm khi $x$ âm và có giá trị tuyệt đối lớn, và dương khi $x$ dương và lớn, nên đồ thị cắt trục $x$. Hình (a) của @fig:fta-opening là một ví dụ. Với bậc chẵn thì không có quy tắc như vậy: $x^4 + 1$ không có nghiệm thực.

::: check chk:fta-fundamental
1. Một đa thức với hệ số thực có các nghiệm $3$ và $2 - i$. Hãy chỉ ra thêm một nghiệm nữa.
2. Phân tích $z^2 + 2z + 5$ thành các nhân tử bậc $1$, và $x^3 - 8$ thành các nhân tử thực.
3. Một đa thức bậc $3$ với hệ số thực có thể có đúng hai nghiệm thực, mỗi nghiệm có bội $1$, hay không? Giải thích.
:::
