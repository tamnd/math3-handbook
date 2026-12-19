---
title: Lời giải
source: content/A5-galois-theory/11-algebraic-closure/solutions.md
source_hash: "aaa879f9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:aclo-closed
1. Trên $\mathbb{F}_2$, $x^2 + x + 1$ nhận giá trị 1 tại 0 và tại 1. Trên $\mathbb{F}_5$, $a^4 = 1$ với $a \neq 0$, nên $x^4 + 1$ nhận các giá trị 1 và 2 và không có nghiệm. Nó vẫn khả quy: $x^4 + 1 = (x^2 + 2)(x^2 + 3)$ trong $\mathbb{F}_5[x]$.
2. $\mathbb{C}$ đóng đại số, nên điều kiện (1) đúng, và điều kiện (3) suy ra theo @thm:aclo-closed-equiv. Trong $\mathbb{R}[x]$, đa thức $x^2 + 1$ bất khả quy, vì một phân tích sẽ cho một nghiệm thực.
3. $\alpha^2 - 1 = \sqrt[3]{2}$, nên $(\alpha^2 - 1)^3 = 2$. Khai triển cho $x^6 - 3x^4 + 3x^2 - 3$, đa thức này nhận $\alpha$ làm nghiệm.
:::

::: answer chk:aclo-closure
1. $\mathbb{C}$ thì không, vì $\pi \in \mathbb{C}$ không đại số trên $\mathbb{Q}(i)$. $\overline{\mathbb{Q}}$ thì có: nó chứa $\mathbb{Q}(i)$, nó đại số trên $\mathbb{Q}$ và do đó trên $\mathbb{Q}(i)$, và nó đóng đại số theo @prop:aclo-qbar-closed.
2. Các đa thức monic là $x$ và $x + 1$ bậc 1, và $x^2$, $x^2 + 1$, $x^2 + x$, $x^2 + x + 1$ bậc 2, mỗi đa thức một biến. Trong trường $E_1$, lớp của $x_x$ là 0, lớp của $x_{x+1}$ là 1, lớp của $x_{x^2}$ là 0 và lớp của $x_{x^2+1}$ là 1, vì $x^2 + 1 = (x + 1)^2$. Lớp của $x_{x^2+x}$ là 0 hoặc 1, tùy theo $\mathfrak{m}$. Lớp của $x_{x^2+x+1}$ không nằm trong $\mathbb{F}_2$, vì $x^2 + x + 1$ không có nghiệm trong đó.
3. Ta cần $5$, $8$ và $9$ chia hết $n!$. Số $5! = 120$ không chia hết cho 9, còn $6! = 720 = 16 \cdot 45$ chia hết cho cả ba số. Vậy $n = 6$.
:::

::: answer chk:aclo-countable
1. Bảy số: $(\sqrt 3 - 1)/2 \approx 0.366$ từ $2x^2 + 2x - 1$, $\sqrt 2 - 1 \approx 0.414$ từ $x^2 + 2x - 1$, $1/2$ từ $2x - 1$, $(\sqrt 5 - 1)/2 \approx 0.618$ từ $x^2 + x - 1$, $\sqrt 2/2 \approx 0.707$ từ $2x^2 - 1$, $\sqrt 3 - 1 \approx 0.732$ từ $x^2 + 2x - 2$, và $(\sqrt{17} - 1)/4 \approx 0.781$ từ $2x^2 + x - 2$.
2. $f = 2x - 1$ và $f' = 2$, nên $M = 2$ và $c = 1/2$, với $d = 1$. Với $p/q = 1/3$: $|1/2 - 1/3| = 1/6$ và $c/q = 1/6$. Cận đúng với dấu bằng.
3. $L = 0.110001000000000000000001000000\dots$, với các chữ số 1 ở các vị trí 1, 2, 6 và 24. Với $n = 4$, $n! = 24$ và $(n+1)! = 120$. Các số mũ là $96 - 120 = -24$ với $d = 4$ và $120 - 120 = 0$ với $d = 5$.
:::

::: answer chk:aclo-independence
1. Nếu $f(x^2, y^3) = 0$ thì đa thức $f(X^2, Y^3)$ trong $\mathbb{Q}[X, Y]$ bằng 0. Các đơn thức phân biệt $X^aY^b$ của $f$ đi tới các đơn thức phân biệt $X^{2a}Y^{3b}$, nên $f = 0$. Với $u = x^2$, $v = y^3$ và $w = xy$, hệ thức $w^6 = u^3v^2$ chỉ ra rằng ba phần tử này phụ thuộc.
2. $\{x, y\}$ độc lập, và $x + y \in \mathbb{Q}(x, y)$ đại số trên $\mathbb{Q}(x, y)$. Theo @lem:aclo-adjoin, $\{x, y, x + y\}$ phụ thuộc. Đa thức $x_3 - x_1 - x_2$ triệt tiêu trên nó.
3. $S' = \{x\}$. Phần tử $t = xy$ nằm trong $\mathbb{Q}(x, y)$, nên nó đại số trên $K(S)$. Nếu nó đại số trên $\mathbb{Q}(x)$ thì $y = t/x$ cũng vậy. Đa thức $xY - t$ trên $\mathbb{Q}(x, t)$ có nghiệm $y$.
:::

::: answer chk:aclo-bases
1. Trường này là $\mathbb{Q}(x, y, z)$, vì $xy/z$ nằm trong nó. Một cơ sở là $\{x, y, z\}$, và bậc siêu việt là 3.
2. Các hàng là $(2x, -2y)$ và $(1, -1)$, với định thức $2y - 2x \neq 0$. Hạng là 2, nên hai đa thức độc lập. Thật vậy, $x + y = (x^2 - y^2)/(x - y)$, nên chúng sinh ra $\mathbb{Q}(x, y)$.
3. Một bao đóng đại số của $\mathbb{Q}(t)$ đếm được theo @exr:aclo-countable-closure, còn $\mathbb{C}$ thì không. Theo ngôn ngữ bậc, bao đóng đó có bậc siêu việt 1 trên $\mathbb{Q}$, còn $\mathbb{C}$ có bậc siêu việt không đếm được.
:::

::: answer chk:aclo-luroth
1. $t^3$ và $t + 1$ nguyên tố cùng nhau, nên bậc là $\max(3, 1) = 3$. Với $(2t + 1)/(t - 3)$, $ad - bc = -6 - 1 = -7 \neq 0$, nên bậc là 1 và $\mathbb{Q}(u) = \mathbb{Q}(t)$.
2. Đặt $s = t^2$. Khi đó $M = \mathbb{Q}(s^3, s^2 + s) \subseteq \mathbb{Q}(s)$. Bậc $[\mathbb{Q}(s) : M]$ chia hết $[\mathbb{Q}(s) : \mathbb{Q}(s^3)] = 3$ và $[\mathbb{Q}(s) : \mathbb{Q}(s^2 + s)] = 2$, nên nó bằng 1. Vậy $u = t^2$.
3. $x = (1 - 1/9)/(1 + 1/9) = 4/5$ và $y = (2/3)/(10/9) = 3/5$. Với $t = q/p = 1/3$, công thức cho $(8, 6, 10)$, gấp đôi bộ ba $(4, 3, 5)$.
:::

## Bài tập

::: solution exr:aclo-real-algebraic
$x^2 + 1$ không có nghiệm trong $A \subseteq \mathbb{R}$. Cho $\alpha \in \overline{\mathbb{Q}}$. Số liên hợp $\bar\alpha$ của nó là một nghiệm của cùng đa thức hữu tỉ, nên $\bar\alpha \in \overline{\mathbb{Q}}$. Vì $i \in \overline{\mathbb{Q}}$, các số thực $a = (\alpha + \bar\alpha)/2$ và $b = (\alpha - \bar\alpha)/2i$ nằm trong $\overline{\mathbb{Q}}$, do đó nằm trong $A$. Khi đó $\alpha = a + bi \in A(i)$. Ngược lại, $A(i) \subseteq \overline{\mathbb{Q}}$. Vậy $\overline{\mathbb{Q}} = A(i)$, và $[\overline{\mathbb{Q}} : A] = 2$.
:::

::: solution exr:aclo-qpi
Không: $\pi$ siêu việt theo @prop:aclo-hermite-lindemann. Vậy $\{\pi\}$ là một cơ sở siêu việt, và bậc siêu việt là 1. Ánh xạ $t \mapsto \pi$ là một đẳng cấu $\mathbb{Q}(t) \to \mathbb{Q}(\pi)$, nên $[\mathbb{Q}(\pi) : \mathbb{Q}(\pi^2)] = [\mathbb{Q}(t) : \mathbb{Q}(t^2)] = 2$ theo @lem:aclo-rational-degree. Có: $\pi^2$ cũng siêu việt, nên cả hai trường đều đẳng cấu với $\mathbb{Q}(t)$.
:::

::: solution exr:aclo-basis-examples
1. Trường này đại số trên $\mathbb{Q}(x, y, z)$, vì $\sqrt{xy}$ là một nghiệm của $X^2 - xy$ và $(x + y)/z$ nằm trong $\mathbb{Q}(x, y, z)$. Một cơ sở là $\{x, y, z\}$, và bậc là 3.
2. Trường này đại số trên $\mathbb{Q}(x)$, nên bậc là 1 với cơ sở $\{x\}$. Nó bằng $\mathbb{Q}(x^{1/6})$, vì $x^{1/6} = x^{1/2}/x^{1/3}$, nên $\{x^{1/6}\}$ là một cơ sở khác.
3. Trường này chứa $x = ((x + y) + (x - y))/2$ và $y$, nên nó là $\mathbb{Q}(x, y)$, có bậc 2. Cả $\{x, y\}$ lẫn $\{x + y, x - y\}$ đều là cơ sở.
:::

::: solution exr:aclo-sin-one
Giả sử $\sin 1$ là số đại số. Khi đó $\cos 1$ là một nghiệm của $X^2 - (1 - \sin^2 1)$, đa thức có các hệ số đại số, nên $\cos 1 \in \overline{\mathbb{Q}}$ theo @prop:aclo-qbar-closed. Khi đó $e^i = \cos 1 + i \sin 1$ là số đại số. Nhưng $i$ là số đại số khác không, nên $e^i$ siêu việt theo @prop:aclo-hermite-lindemann. Cùng lập luận đó đúng với $\cos 1$. Nếu $\ln 3$ là số đại số thì nó khác không, và $e^{\ln 3} = 3$ sẽ siêu việt.
:::

::: solution exr:aclo-fp-count
Một phần tử có bậc nhỏ hơn 4 trên $\mathbb{F}_2$ nằm trong một trường con thực sự của $\mathbb{F}_{16}$, tức là $\mathbb{F}_4$ hoặc $\mathbb{F}_2$. Vậy có $16 - 4 = 12$ phần tử có bậc đúng bằng 4. Một phần tử có bậc là một ước thực sự của 12 nằm trong $\mathbb{F}_{2^6}$ hoặc $\mathbb{F}_{2^4}$, hai trường có giao là $\mathbb{F}_{2^2}$. Vậy có $4096 - (64 + 16 - 4) = 4020$ phần tử có bậc đúng bằng 12. Mỗi đa thức monic bất khả quy bậc 12 có 12 phần tử trong số đó làm nghiệm, nên có $4020/12 = 335$ đa thức như vậy.
:::

::: solution exr:aclo-two-factorial
Cho $b \geq 2$, $q_n = b^{n!}$ và $p_n/q_n = \sum_{k=1}^{n} b^{-k!}$. Phần còn lại của chuỗi dương và không quá
$$ \sum_{j \geq (n+1)!} b^{-j} = \frac{b}{b - 1}\,b^{-(n+1)!} \leq \frac{2}{q_n^{\,n+1}} . $$
Bất đẳng thức thứ nhất là ngặt, vì chuỗi bỏ qua nhiều lũy thừa. Cho trước $m$, lấy $n \geq m$. Vì $q_n \geq 2$, $2/q_n^{n+1} \leq 1/q_n^n \leq 1/q_n^m$. Vậy $0 < |x - p_n/q_n| < 1/q_n^m$ với $q_n \geq 2$. Với $b = 2$, đây là khẳng định thứ nhất.
:::

::: solution exr:aclo-symmetric-independent
Đặt $E = \mathbb{Q}(x + y, xy)$. Các phần tử $x$ và $y$ là các nghiệm của $T^2 - (x + y)T + xy \in E[T]$, nên $\mathbb{Q}(x, y)$ đại số trên $E$. Theo @thm:aclo-degree-invariant, phần 1, tập $\{x + y, xy\}$ chứa một cơ sở siêu việt $B$ của $E$, và khi đó $\mathbb{Q}(x, y)$ đại số trên $\mathbb{Q}(B)$. Vậy $B$ là một cơ sở siêu việt của $\mathbb{Q}(x, y)$, và $|B| = 2$. Vậy $B = \{x + y, xy\}$, tập này độc lập. Với ba biến, $x_1, x_2, x_3$ là các nghiệm của $T^3 - e_1T^2 + e_2T - e_3$, và cùng lập luận đó cho $|B| = 3$.
:::

::: solution exr:aclo-cone
Viết $R = \mathbb{Q}[x, y]$. Thương $R[z]/(z^2 - x^2 - y^2)$ là một $R$-môđun tự do với cơ sở $1, z$, nên $R$ ánh xạ đơn ánh vào nó, và $x$ và $y$ độc lập trong $F$. Trường $F$ là $\mathbb{Q}(x, y)(z)$ với $z^2 = x^2 + y^2$, đại số trên $\mathbb{Q}(x, y)$. Vậy $\operatorname{trdeg}_{\mathbb{Q}} F = 2$.

Trong $F$, $z \neq 0$. Đặt $u = x/z$ và $v = y/z$, nên $u^2 + v^2 = 1$ và $F = \mathbb{Q}(z, u, v)$. Trường $F$ đại số trên $\mathbb{Q}(z, u)$, vì $v^2 = 1 - u^2$, nên $\{z, u\}$ là một cơ sở siêu việt, và $u$ siêu việt trên $K = \mathbb{Q}(z)$. Vậy $K(u, v)$ là trường hàm của đường tròn trên $K$. Theo @prop:aclo-circle, $K(u, v) = K(t)$ với
$$ t = \frac{v}{1 + u} = \frac{y/z}{1 + x/z} = \frac{y}{z + x} . $$
Vậy $F = \mathbb{Q}(z, t)$. Nó có bậc siêu việt 2 và hai phần tử sinh, nên $z$ và $t$ độc lập, và $F$ siêu việt thuần túy.
:::

::: solution exr:aclo-t-squared
Với $u = t^2$, @lem:aclo-rational-degree với $f = t^2$, $g = 1$ cho bậc 2 và đa thức tối tiểu $X^2 - t^2$. Với $u = t^3/(t + 1)$, các đa thức $t^3$ và $t + 1$ nguyên tố cùng nhau, vì $-1$ không là nghiệm của $t^3$. Bậc là $\max(3, 1) = 3$, và đa thức tối tiểu là $X^3 - u(X + 1) = X^3 - uX - u$. Với $u = (at + b)/(ct + d)$ và $ad - bc \neq 0$, tử số và mẫu số nguyên tố cùng nhau và $u \notin \mathbb{Q}$, nên bậc là 1 và $\mathbb{Q}(u) = \mathbb{Q}(t)$. Nếu $ad - bc = 0$ thì $u$ là một hằng số hoặc không xác định.
:::

::: solution exr:aclo-countable-closure
Cho $E/K$ đại số với $K$ đếm được. Vành $K[x]$ đếm được, vì một đa thức là một danh sách hữu hạn các phần tử của $K$ (@prop:card-finite-sequences). Mỗi $\alpha \in E$ là một nghiệm của một đa thức khác không trong $K[x]$, và mỗi đa thức như vậy có hữu hạn nghiệm trong $E$. Vậy $E$ là một hợp đếm được của các tập hữu hạn, và nó đếm được theo @prop:card-countable-union. Điều này áp dụng cho $\overline{\mathbb{F}}_p$ và $\overline{\mathbb{Q}}$, và cho một bao đóng đại số của $\mathbb{Q}(t)$, vì $\mathbb{Q}(t)$ đếm được, là một tập các thương của các cặp đa thức. Trường $\mathbb{C}$ không đếm được, nên nó không đẳng cấu với trường nào trong số đó.
:::

::: solution exr:aclo-compute
1. `Digits(30)` là `110001000000000000000001000000`. Các tổng riêng là $p_1/q_1 = 1/10$, $p_2/q_2 = 11/100$, $p_3/q_3 = 110001/10^6$ và $p_4/q_4 = 110001000000000000000001/10^{24}$.
2. Số mũ $d \cdot n! - (n+1)!$, với $d = 2, 3, 4$, là: $0, 1, 2$ với $n = 1$; $-2, 0, 2$ với $n = 2$; $-12, -6, 0$ với $n = 3$; $-72, -48, -24$ với $n = 4$. Đại lượng nằm giữa $10^e$ và $2 \cdot 10^e$ với số mũ $e$. Vậy nó nhỏ hơn $10^{-20}$ đúng khi $n = 4$ và $d = 2, 3, 4$.
3. `SqrtTwoMin(1000)` là $0.3431\dots = 6 - 4\sqrt 2$, đạt tại $q = 2$. Cận là $1/(2\sqrt 2 + 1) = 0.2612\dots$, nên cận đúng với khoảng dư rộng.
4. Với `Elementary(3, k)` và `PowerSum(3, 2)`, hạng là 3, nên bậc là 3. Đa thức duy nhất $x^2 + y^2 + z^2$ cho hạng 1, và bậc 1.
:::

::: solution exr:aclo-lean
Bổ đề cho một số Liouville với $m = 10$, với điều kiện phụ $2 \leq 10$ được chứng minh bằng `norm_num`. Sau đó `Liouville.transcendental` biến nó thành tính siêu việt trên $\mathbb{Z}$.

```lean
example : Transcendental ℤ (liouvilleNumber 10) := by
  exact (liouville_liouvilleNumber (by norm_num)).transcendental
```
:::

::: solution exr:aclo-countable-construction
Mỗi $E_n$ hữu hạn trên $E_{n-1}$, nên hợp $E$ đại số trên $K$ theo @thm:fext-algebraic-tower. Nó là một trường, vì là hợp của một xích. Cho $f \in E[x]$ có bậc ít nhất 1, và cho $\beta$ là một nghiệm của $f$ trong một mở rộng nào đó của $E$ (@cor:rquo-root-exists). Khi đó $\beta$ đại số trên $E$, do đó đại số trên $K$, theo @thm:fext-algebraic-tower. Đa thức tối tiểu của nó trên $K$ là monic bậc ít nhất 1, nên nó là $f_N$ với một $N$ nào đó. Đa thức $f_N$ phân rã trên $E_N$ thành $\prod_i (x - \gamma_i)$, và $\beta$ là một nghiệm của nó, nên $\beta = \gamma_i$ với một $i$ nào đó. Vậy $\beta \in E_N \subseteq E$, và $E$ đóng đại số.
:::

::: solution exr:aclo-cbrt2
Nếu $|\alpha - p/q| \geq 1$ thì cận đúng. Nếu không thì $|p/q| < \alpha + 1$. Số nguyên $p^3 - 2q^3$ khác 0, vì $\alpha$ vô tỉ, nên
$$ \Big|\alpha - \frac pq\Big| = \frac{|p^3 - 2q^3|}{q^3\,|p^2/q^2 + \alpha p/q + \alpha^2|} \geq \frac{1}{q^3\big((\alpha + 1)^2 + \alpha(\alpha + 1) + \alpha^2\big)} . $$
Mẫu số là $(3\alpha^2 + 3\alpha + 1)q^3 \approx 9.54\,q^3$, điều này cho $0.105/q^3$. Chứng minh của @thm:aclo-liouville dùng $f = x^3 - 2$ và $M = 3(\alpha + 1)^2 \approx 15.32$, nên nó chỉ cho $c \approx 0.065$. Giá trị nhỏ nhất thực sự của $q^3|\alpha - p/q|$ với $q \leq 2000$ là $0.2599$, tại $p = q = 1$.
:::

::: solution exr:aclo-tower-additive
Hai tập rời nhau, vì mỗi phần tử của $B$ nằm trong $L$ và đại số trên $L$, còn $C$ độc lập trên $L$.

Tính độc lập. Cho $f$ là một đa thức trên $K$ với $f(b_1, \dots, b_r, c_1, \dots, c_s) = 0$ với các $b_i \in B$ và $c_j \in C$ phân biệt. Viết $f = \sum_\gamma g_\gamma(X)\,Y^\gamma$ thành một tổng theo các đơn thức $Y^\gamma$ của các biến ứng với $c$. Vì $C$ độc lập trên $L$ và $g_\gamma(b) \in L$, mọi $g_\gamma(b) = 0$. Vì $B$ độc lập trên $K$, mọi $g_\gamma = 0$. Vậy $f = 0$.

Tính đại số. Các phần tử của $M$ đại số trên $K(B \cup C)$ tạo thành một trường. Trường này chứa $C$, và nó chứa $L$, vì $L$ đại số trên $K(B)$. Vậy nó chứa $L(C)$. Trường $M$ đại số trên $L(C)$, nên nó đại số trên $K(B \cup C)$ theo @thm:fext-algebraic-tower. Vậy $B \cup C$ là một cơ sở siêu việt, và $|B \cup C| = |B| + |C|$ vì hợp này rời nhau.
:::

::: solution exr:aclo-c-subfield
Cho $B$ là một cơ sở siêu việt của $\mathbb{C}/\mathbb{Q}$. Nó vô hạn, vì $\mathbb{C}$ không đếm được. Lấy $b \in B$ và $B' = B \setminus \{b\}$, nên $|B'| = |B|$. Cho $L'$ là tập các số phức đại số trên $\mathbb{Q}(B')$. Nó đóng đại số theo @prop:aclo-qbar-closed, và $B'$ là một cơ sở siêu việt của $L'/\mathbb{Q}$. Vậy $\operatorname{trdeg}_{\mathbb{Q}} L' = |B'| = |B|$, và $L' \cong \mathbb{C}$ theo @prop:aclo-closed-isomorphic. Nhưng $b \notin L'$, vì $b$ siêu việt trên $\mathbb{Q}(B')$. Vậy $L'$ là một trường con thực sự.
:::

::: solution exr:aclo-galois-qbar
Đặt $F_n = \mathbb{Q}(\sqrt{p_1}, \dots, \sqrt{p_n})$. Theo giả thiết, $x^2 - p_{n+1}$ là đa thức tối tiểu của $\sqrt{p_{n+1}}$ trên $F_n$. Dựng $\sigma_n \colon F_n \to F_n$ bằng quy nạp. Cho $\sigma_0$ là ánh xạ đồng nhất của $\mathbb{Q}$. Cho trước $\sigma_n$, ánh xạ giữ cố định $p_{n+1}$, @thm:splf-extension mở rộng nó lên $F_{n+1}$ với $\sqrt{p_{n+1}} \mapsto \varepsilon_{n+1}\sqrt{p_{n+1}}$. Mỗi $\sigma_n$ là một tự đẳng cấu của $F_n$, và $\sigma_{n+1}$ mở rộng $\sigma_n$. Hợp của chúng là một tự đẳng cấu $\sigma$ của $F$. Các dãy dấu khác nhau cho các $\sigma$ khác nhau, và có không đếm được dãy.

Theo @thm:aclo-uniqueness với $L = C = \overline{\mathbb{Q}}$ và $K = F$, mỗi $\sigma$ mở rộng thành một đồng cấu $\tau \colon \overline{\mathbb{Q}} \to \overline{\mathbb{Q}}$. Phần 2 áp dụng được, vì $\overline{\mathbb{Q}}$ đại số trên $\sigma(F) = F$, nên $\tau$ là một tự đẳng cấu. Các $\sigma$ khác nhau cho các $\tau$ khác nhau.
:::

::: solution exr:aclo-luroth-subfield
Với $w = t + 1/t$, ta có $a = t^2 + t^{-2} = w^2 - 2$ và $b = t^3 + t^{-3} = w^3 - 3w = w(a - 1)$. Vậy $M \subseteq \mathbb{Q}(w)$, và $w = b/(a - 1) \in M$, vì $a \neq 1$. Vậy $M = \mathbb{Q}(w)$ với $u = t + 1/t = (t^2 + 1)/t$, và $[\mathbb{Q}(t) : M] = 2$ theo @lem:aclo-rational-degree. Trong trường hợp tổng quát, @thm:aclo-luroth cho $M = \mathbb{Q}(u)$ với $u \notin \mathbb{Q}$. Khi đó $u$ siêu việt theo @lem:aclo-rational-degree, và $\mathbb{Q}(u) \cong \mathbb{Q}(t)$ theo @prop:fext-transcendental.
:::

::: solution exr:aclo-liouville-1844
Đặt $x = \sum_k a_k 10^{-k!}$ và cho $p_n/q_n$ là tổng riêng đến $n$, với $q_n = 10^{n!}$. Phần còn lại dương và không quá $2\sum_{k > n} 10^{-k!} < 4 \cdot 10^{-(n+1)!} = 4/q_n^{n+1}$. Vì $q_n \geq 10$, giá trị này nhỏ hơn $1/q_n^n$, và lập luận của @ex:aclo-liouville-constant áp dụng được. Khai triển thập phân của $x$ có chữ số $a_k$ ở vị trí $k!$ và chữ số 0 ở mọi vị trí khác, không có chữ số 9, nên các dãy khác nhau cho các số khác nhau. Các dãy trong $\{1, 2\}$ tạo thành một tập không đếm được, nên có không đếm được số Liouville.

Về tính trù mật, cho $x$ là một số Liouville và $r = a/b$ hữu tỉ với $b \geq 1$. Cho trước $m$, lấy $p/q$ với $0 < |x - p/q| < 1/q^n$, trong đó $n$ đủ lớn để $2^{n - m} \geq b^m$. Khi đó $x + r - (pb + aq)/(qb) = x - p/q$, và $1/q^n \leq 1/(qb)^m$, vì $q^{n-m} \geq 2^{n-m} \geq b^m$. Vậy $x + r$ là một số Liouville. Các số $x + r$, $r \in \mathbb{Q}$, trù mật trong $\mathbb{R}$.
:::

::: solution exr:aclo-cantor-1874
Một đa thức có độ cao $N$ có $n \leq N$ và $|a_i| \leq N$, nên chỉ có hữu hạn đa thức như vậy. Các nghiệm của các đa thức có độ cao không quá $N$ tạo thành một tập hữu hạn, và liệt kê các tập này với $N = 1, 2, \dots$ sẽ liệt kê mọi số đại số thực.

Độ cao 1: $x$, với nghiệm 0. Độ cao 2: $x - 1$ và $x + 1$, với các nghiệm $\pm 1$; đa thức $x^2$ khả quy. Độ cao 3: $x \pm 2$ và $2x \pm 1$, với các nghiệm $\pm 2$ và $\pm 1/2$, và $x^2 + 1$ không có nghiệm thực. Các đa thức $x^2 - 1$, $x^2 \pm x$ và $x^3$ khả quy, còn $2x^2$ không nguyên bản. Độ cao 4 có 12 số thực: $\pm 3$ và $\pm 1/3$ từ $x \pm 3$ và $3x \pm 1$, $\pm\sqrt 2$ từ $x^2 - 2$, $\pm \sqrt 2/2$ từ $2x^2 - 1$, và $(\pm 1 \pm \sqrt 5)/2$ từ $x^2 \pm x - 1$.
:::
