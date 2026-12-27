---
title: "Một hàm zeta có dạng phân thức"
source: content/T5-local-fields/10-positive-characteristic/05-lpos-zeta.md
source_hash: "19f3bfc6"
translator: agent
reviewed_by: ""
---

Hàm zeta của Riemann là một tổng trên mọi số nguyên dương. Ta làm điều tương tự với mọi đa thức monic.

## Hàm zeta của vành đa thức

Với $s \in \mathbb{C}$ và $\operatorname{Re}s > 1$, đặt $\zeta_A(s) = \sum_a \lvert a \rvert^{-s}$, trong đó tổng được lấy trên mọi đa thức monic $a \in A$. Giá trị tuyệt đối chỉ nhận các giá trị $q^n$, nên mọi thứ đều là hàm của $u = q^{-s}$. Có $q^n$ đa thức monic bậc $n$. Do đó, với $Z(u) = \sum_a u^{\deg a}$, ta có
$$ Z(u) = \sum_{n = 0}^\infty q^nu^n = \frac1{1 - qu} , \qquad \zeta_A(s) = \frac1{1 - q^{1 - s}} . $$ {#eq:lpos-zeta}
Sự phân tích duy nhất thành nhân tử cho tích Euler
$$ Z(u) = \prod_P \frac1{1 - u^{\deg P}} . $$ {#eq:lpos-euler-product}
Khi xem là chuỗi theo $u$, cả hai công thức đều là đồng nhất thức và không đặt ra vấn đề hội tụ, vì chỉ có hữu hạn $P$ có một bậc cho trước. Khi xem là hàm, chúng đúng với $\lvert u \rvert < \frac1q$.

Vậy hàm zeta có một cực điểm tại $u = \frac1q$ và không có không điểm nào. Như thế là đủ để đếm chính xác các phần tử nguyên tố. Gọi $N_d$ là số các đa thức bất khả quy monic bậc $d$. Ta lấy $u\frac d{du}\log$ của cả hai công thức. Kết quả là $\sum_n q^nu^n = \sum_d dN_d\sum_{k \geq 1} u^{dk}$ với $n \geq 1$, tức là
$$ q^n = \sum_{d \mid n} d\,N_d . $$ {#eq:lpos-count}
Với $n = 2$, ta được $N_2 = \frac{q^2 - q}2$. Tổng quát, $N_n = \frac{q^n}n$ với sai số không vượt quá $\frac{2q^{n/2}}n$ (@chk:lpos-zeta). Đối với số các số nguyên tố không vượt quá $x$, so với $\int_2^x \frac{ds}{\log s}$, giả thuyết Riemann sẽ cho một sai số không vượt quá một hằng số nhân với $\sqrt x\log x$.

## Hàm L của một mở rộng bậc hai

Cho $q$ lẻ, và cho $g \in A$ là một đa thức không có nhân tử bình phương, có bậc $n \geq 1$ và hệ số cao nhất $c$. Sự phân rã của các chỗ trong $F(\sqrt g)$ được chứa trong một hàm duy nhất,
$$ L(u, g) = \sum_{a \text{ monic}} \left(\frac ga\right)u^{\deg a} = \prod_P \frac1{1 - \left(\frac gP\right)u^{\deg P}} . $$ {#eq:lpos-l}

::: proposition prop:lpos-zeta (Hàm L là một đa thức) {lean="none: Mathlib không có hàm L của các đặc trưng của vành đa thức"}
1. Hàm $L(u, g)$ là một đa thức theo $u$ có các hệ số nguyên và có bậc không vượt quá $n - 1$.
2. Nếu $n$ chẵn thì $1 - \chi(c)u$ là ước của $L(u, g)$.
:::

::: proof
Viết $g = cg_1$ với một đa thức monic $g_1$, và cho $a$ là đa thức monic bậc $m$. Nếu $a$ và $g_1$ không có nhân tử chung thì theo @eq:lpos-constant và @cor:lpos-jacobi, ta có
$$ \left(\frac ga\right) = \chi(c)^m\left(\frac{g_1}a\right) = \chi(c)^m(-1)^{\frac{q - 1}2nm}\left(\frac a{g_1}\right) . $$ {#eq:lpos-flip}
Nếu chúng có một nhân tử chung thì cả hai vế đều bằng $0$. Vậy hệ số của $u^m$ trong $L(u, g)$ là $\pm S_m$ với $S_m = \sum \left(\frac a{g_1}\right)$, trong đó tổng được lấy trên các đa thức monic $a$ bậc $m$.

*Phần 1.* Cho $m \geq n$. Mỗi lớp modulo $g_1$ chứa đúng $q^{m - n}$ đa thức monic bậc $m$. Vậy $S_m$ bằng $q^{m - n}$ lần tổng của $\left(\frac a{g_1}\right)$ trên mọi lớp $a$ modulo $g_1$. Ta sẽ chứng tỏ tổng này, gọi là $T$, bằng $0$. Cho $P$ là một nhân tử nguyên tố của $g_1$. Theo định lý phần dư Trung Hoa, có một $b$ không phải là bình phương modulo $P$ và bằng $1$ modulo $\frac{g_1}P$. Ở đây ta dùng giả thiết rằng $g$ không có nhân tử bình phương. Khi đó $\left(\frac b{g_1}\right) = -1$. Phép nhân với $b$ hoán vị các phần tử khả nghịch modulo $g_1$. Vậy $T = -T$, và $T = 0$.

*Phần 2.* Cho $n$ chẵn. Khi đó dấu trong @eq:lpos-flip là $\chi(c)^m$. Vậy với $\varepsilon = \chi(c)$, ta có $L(\varepsilon, g) = \sum_{m < n} S_m$, và đây là tổng của $\left(\frac a{g_1}\right)$ trên mọi đa thức monic $a$ với $\deg a < n$. Mỗi lớp khác không modulo $g_1$ có dạng $c'a$ với đúng một $a$ như vậy và đúng một $c' \in \mathbb{F}_q^\times$, và $\left(\frac{c'}{g_1}\right) = \chi(c')^n = 1$. Vậy $T = (q - 1)L(\varepsilon, g)$. Vì $T = 0$ nên $L(\varepsilon, g) = 0$.
:::

Nhân tử trong phần 2 ứng với chỗ $\infty$. Theo @prop:lpos-quadratic, chỗ $\infty$ phân rã khi $\chi(c) = 1$ và trơ khi $\chi(c) = -1$. Nếu ta thêm nhân tử ứng với $\infty$ vào tích Euler thì hai nhân tử này triệt tiêu nhau.

::: example ex:lpos-l-functions (Hai hàm L trên $\mathbb{F}_3$)
Cho $q = 3$. Theo phần 1, một đa thức bậc ba $g$ có $L(u, g) = 1 + a_1u + a_2u^2$. Hệ số $a_1$ là tổng của $\chi(g(x))$ với $x \in \mathbb{F}_3$, vì $\left(\frac g{t - x}\right) = \chi(g(x))$. Hệ số $a_2$ là một tổng trên chín đa thức. Sáu trong số đó là tích của hai đa thức bậc nhất, và ba đa thức là bất khả quy. Ta dùng các ký hiệu từ @ex:lpos-two-cubics.

- Với $g_1 = t^3 - t$, mọi ký hiệu của các đa thức bậc nhất đều bằng $0$, còn các đa thức bất khả quy bậc $2$ có ký hiệu $1$. Vậy $L(u, g_1) = 1 + 3u^2$.
- Với $g_2 = t^3 - t + 1$, các đa thức bậc nhất có ký hiệu $1$, còn các đa thức bất khả quy bậc $2$ có ký hiệu $-1$. Vậy $a_1 = 3$ và $a_2 = 6 - 3 = 3$, và $L(u, g_2) = 1 + 3u + 3u^2$.

Các nghiệm là $\pm\frac i{\sqrt3}$ trong trường hợp thứ nhất và $\frac{-3 \pm i\sqrt3}6$ trong trường hợp thứ hai. Cả bốn nghiệm đều có giá trị tuyệt đối $\frac1{\sqrt3}$.
:::

Hệ số $a_1$ đếm các điểm. Với mỗi $x$, phương trình $y^2 = g(x)$ có $1 + \chi(g(x))$ nghiệm $y$. Vậy nó có $q + a_1$ nghiệm trong $\mathbb{F}_q^2$: ba nghiệm với $g_1$ và sáu nghiệm với $g_2$.

Việc cả bốn nghiệm nằm trên một đường tròn không phải là ngẫu nhiên. Năm 1948, Weil đã chứng minh rằng điều này luôn xảy ra.

*Phát biểu, không chứng minh ở đây* [@weil1948b]. *Cho $g$ là một đa thức không có nhân tử bình phương, có bậc $n \geq 1$. Mỗi nghiệm $u$ của $L(u, g)$ với $u \neq \pm1$ đều có $\lvert u \rvert = q^{-1/2}$.*

Với $u = q^{-s}$, điều này nói rằng $\operatorname{Re}s = \frac12$. Vậy ở cột bên phải, giả thuyết Riemann là một định lý. Với cột bên trái, một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố một chứng minh [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Trong @fig:lpos-zeta có các nghiệm ứng với nhiều $g$. Chứng minh của Weil dùng hình học của đường cong $y^2 = g(x)$. Với các đa thức bậc $3$, @exr:lpos-weil-cubic rút ra bán kính chính xác từ một ước lượng yếu hơn. Cuốn [@rosen2002] có một chứng minh không cần đến hình học của các mặt.

::: figure fig:lpos-zeta {fig=t5-lpos-zeta width=0.95}
Các nghiệm của $L(u, g)$ với mọi đa thức monic $g$ không có nhân tử bình phương trên $\mathbb{F}_3$, có bậc $3$ (bên trái) và bậc $5$ (bên phải). Có lần lượt $18$ và $162$ đa thức, và nhiều đa thức có cùng một hàm L. Mọi nghiệm đều nằm trên đường tròn bán kính $3^{-1/2}$. Đường tròn nét chấm có bán kính $1$.
:::

::: check chk:lpos-zeta
1. Hãy tìm $N_3$ và $N_4$ với $q = 2$, và liệt kê các đa thức bậc $3$.
2. Dùng @eq:lpos-count, hãy chứng tỏ rằng $q^n - 2q^{n/2} \leq nN_n \leq q^n$. Nói riêng, $N_n > 0$ với mỗi $n$.
3. Hãy tính $L(u, g)$ với $g = t$ và với $g = c$, một hằng số không phải là bình phương. Trong trường hợp thứ hai, định nghĩa @eq:lpos-l vẫn có nghĩa, nhưng mệnh đề không áp dụng được.
:::
