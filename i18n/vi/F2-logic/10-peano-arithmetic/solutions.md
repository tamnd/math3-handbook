---
title: Lời giải
source: content/F2-logic/10-peano-arithmetic/solutions.md
source_hash: "8c672023"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pa-two-kinds
1. Hàm kế tiếp là đơn ánh trên $\mathbb{N}$ và biến $\infty$ thành chính nó, nên nó là đơn ánh, và $0$ không là một giá trị. Tiên đề quy nạp không đúng: $\mathbb{N}$ chứa $0$ và đóng với $s$, nhưng không chứa $\infty$.
2. Câu đó là $\bigl( (0 = 0 \vee \exists y \, (0 = S(y))) \wedge \forall x \, (\varphi(x) \to \varphi(S(x))) \bigr) \to \forall x \, \varphi(x)$. Nó đúng trong $\mathfrak{N}$ vì kết luận của nó đúng: mỗi $n$ là $0$ hoặc là $m + 1$.
3. Với các tham số $\bar{b}$, câu $\mathrm{I}_\varphi$ bắt đầu bằng $\forall \bar{y}$, và nó đúng trong $\mathfrak{N}$, nên nó đúng trong $\mathfrak{M}$ với mỗi cách chọn $\bar{b}$. Nếu $\varphi(x, \bar{b})$ định nghĩa tập $A$, nó sẽ đúng tại $0$ và truyền từ $x$ sang $S(x)$, nên $\mathrm{I}_\varphi$ sẽ buộc nó đúng tại $c$.
:::

::: answer chk:pa-axioms
1. $\bar{1} + \bar{1} = \bar{1} + S(0) = S(\bar{1} + 0)$ theo Q5, và $S(\bar{1} + 0) = S(\bar{1}) = \bar{2}$ theo Q4.
2. Q1 không đúng, vì $S(-1) = 0$. Q8 không cho thứ tự: $x + S(z) = y$ có nghiệm $z = y - x - 1$ trong $\mathbb{Z}$ với mọi $x$ và $y$, nên Q8 sẽ làm $x < y$ đúng với mọi cặp.
3. $\mathrm{I}_\varphi$ là $\forall y \, \bigl( (y + 0 = 0 + y \wedge \forall x \, (y + x = x + y \to y + S(x) = S(x) + y)) \to \forall x \, (y + x = x + y) \bigr)$. Với một $y$ cố định trong một mô hình, nó nói về tập các $x$ giao hoán với $y$.
:::

::: answer chk:pa-proves
1. Tiên đề $\mathrm{I}_\varphi$ với $\varphi(x)$ là $0 + x = x$, không có tham số.
2. $x \neq 0 \wedge \forall d < S(x) \; \bigl( (\exists w < S(x) \; (d \cdot w = x) \wedge d \neq \bar{1}) \to \exists v < d \; (d = v + v) \bigr)$.
3. Nó không bị chặn, vì $\forall x$ không bị chặn. Nó đúng trong $\mathfrak{N}$. $\mathsf{PA}$ chứng minh nó theo @prop:pa-division, vì thương $q$ thỏa $q \leq x$.
:::

::: answer chk:pa-nonstandard
1. $c \neq 0$, nên $c = S(d)$ theo Q3, và $d = c - \bar{1}$. Nếu $d$ là chuẩn, thì $c = S(d)$ cũng vậy. Vậy không có phần tử không chuẩn nhỏ nhất.
2. Nếu $a = \bar{m}$ và $b = \bar{n}$, thì $a + b = \overline{m + n}$ theo @prop:pa-numerals.
3. Không. $c \cdot c = c \cdot (c - \bar{1}) + c$ theo Q7, và $c \cdot (c - \bar{1}) \geq c - \bar{1}$ là không chuẩn. Vậy $c \cdot c$ nằm trên $c$ một khoảng không chuẩn, như trong chứng minh của @thm:pa-order-type.
:::

::: answer chk:pa-overspill
1. Cho $\varphi(x)$ là $x \cdot x < d$, với tham số $d$. Với $n$ chuẩn, $\bar{n} \cdot \bar{n} = \overline{n^2}$ là chuẩn nên nằm dưới $d$. Theo nguyên lý tràn, $\varphi[c]$ đúng với một $c$ không chuẩn nào đó.
2. Không có $y \neq 0$, phần tử chứng $y = 0$ dùng được cho mọi $x$, vì mỗi $z$ chia hết $0$. Khi đó $d = 0$ sẽ không phải là không chuẩn.
3. Các phần tử chẵn được định nghĩa bởi $\exists y \, (x = y + y)$. Tập các phần tử chẵn chuẩn không định nghĩa được: nếu $\psi$ định nghĩa nó, thì $\psi(x) \vee \exists y \, (x = S(y) \wedge \psi(y))$ sẽ định nghĩa phần chuẩn, trái với @prop:pa-standard-not-definable.
:::

::: answer chk:pa-presburger
1. Có: $\exists z \, (x = z + z + z + S(0))$.
2. Không. Nếu các số nguyên tố tuần hoàn từ $N$ với chu kỳ $p$, lấy một số nguyên tố $q \geq N$. Khi đó $q + p$, $q + 2p$, $\dots$ đều là số nguyên tố. Nhưng $q + qp = q(1 + p)$ không phải là số nguyên tố.
3. Để có $n^2 + p < (n + 1)^2$ ta cần $p < 2n + 1$, điều này đúng khi $n \geq p$.
:::

::: answer chk:pa-independent
1. $35 = 2^5 + 2 + 1 = 2^{2^2 + 1} + 2 + 1$. Vậy $\beta_2(35) = 3^{3^3 + 1} + 3 + 1 = 3^{28} + 4 = 22\,876\,792\,454\,965$.
2. $2 = 2^1$ trở thành $3$, nên $g_1 = 2$. Trong cơ số $3$, $2$ là một chữ số, nên $g_2 = 1$ và $g_3 = 0$.
3. Theo @cor:henk-strong-completeness, $\mathsf{PA} \not\models$ câu đó. Vậy có một mô hình của $\mathsf{PA}$ thỏa phủ định của nó. Trong mô hình đó, dãy Goodstein bắt đầu từ một phần tử nào đó không bao giờ chạm tới $0$.
:::

## Bài tập

::: solution exr:pa-numerals
1. $\bar{2} + \bar{2} = S(\bar{2} + \bar{1})$ theo Q5, $\bar{2} + \bar{1} = S(\bar{2} + 0)$ theo Q5, và $\bar{2} + 0 = \bar{2}$ theo Q4. Vậy $\bar{2} + \bar{2} = S(S(\bar{2})) = \bar{4}$. Tiếp theo, $\bar{2} \cdot \bar{2} = \bar{2} \cdot \bar{1} + \bar{2}$ theo Q7, $\bar{2} \cdot \bar{1} = \bar{2} \cdot 0 + \bar{2}$ theo Q7, $\bar{2} \cdot 0 = 0$ theo Q6, và $0 + \bar{2} = \bar{2}$ theo Q5 và Q4 hai lần. Vậy $\bar{2} \cdot \bar{2} = \bar{2} + \bar{2} = \bar{4}$.
2. Nếu $S(0) = S(\bar{2})$, thì $0 = \bar{2} = S(\bar{1})$ theo Q2, trái với Q1.
3. Với $z = \bar{1}$: $\bar{1} + S(\bar{1}) = S(\bar{1} + \bar{1}) = S(\bar{2}) = \bar{3}$ theo Q5 và phép tính của @chk:pa-axioms. Theo Q8, $\bar{1} < \bar{3}$.
:::

::: solution exr:pa-bounded
1. Công thức thứ nhất và thứ hai là bị chặn: công thức thứ hai là $\forall y < x \; (y + y < x + x)$. Công thức thứ ba thì không, vì cận $y$ chính là biến bị lượng hóa. Công thức thứ tư thì không.
2. $\exists z < S(y) \; (x \cdot z = y)$; $\exists y < S(x) \; (y \cdot y = x)$. Với ước chung lớn nhất: $z$ chia hết $x$ và $y$, và mỗi $w < S(x + y)$ chia hết $x$ và $y$ đều chia hết $z$, trong đó "chia hết" là công thức thứ nhất.
3. Câu đó bị chặn và đúng trong $\mathfrak{N}$, với $y = 3$. Theo @prop:pa-delta-zero-absolute, $\mathsf{Q}$ chứng minh nó.
:::

::: solution exr:pa-periodic
1. Tuần hoàn từ $0$ với chu kỳ $3$; định nghĩa được bởi $\exists y \, (x = y + y + y)$.
2. Tuần hoàn từ $0$ với chu kỳ $10$; định nghĩa được.
3. Không tuần hoàn, theo câu trả lời của @chk:pa-presburger; không định nghĩa được.
4. Tuần hoàn từ $10$ với chu kỳ $1$; định nghĩa được.
5. Không tuần hoàn: khoảng cách giữa $2^k$ và $2^{k + 1}$ tăng dần. Không định nghĩa được, theo @prop:dfn-presburger-periodic.
:::

::: solution exr:pa-successor
1. Với $x = 0$, $S(0) \neq 0$ theo Q1. Nếu $S(S(x)) = S(x)$, thì $S(x) = x$ theo Q2. Vậy bước quy nạp đúng, và quy nạp cho khẳng định.
2. Nếu $x + y = x$ và $y = S(z)$, thì $x + S(z) = x$, nên $x < x$ theo Q8, trái với phần 1 của @prop:pa-order. Vậy $y = 0$ theo Q3. Nếu $x + y = 0$ và $y = S(z)$, thì $S(x + z) = 0$, trái với Q1. Vậy $y = 0$, và $x = x + 0 = 0$.
3. Trong mô hình của @prop:pa-q-not-commutative, $a + \bar{1} = a$ và $\bar{1} \neq 0$.
:::

::: solution exr:pa-q-model
1. Với $x = a$, $y = 3$: $a \cdot 4 = a$, và $a \cdot 3 + a = a + a = a$. Với $x = 2$, $y = b$: $2 \cdot S(b) = 2 \cdot b = b$, và $2 \cdot b + 2 = b + 2 = b$.
2. $0 + a = a$ và $0 + b = b$, nên có. Phép nhân không giao hoán: $a \cdot b = a$ và $b \cdot a = b$.
3. Lấy $\varphi(x, y)$ là $y + x = x + y$. Với $y = a$, nó đúng tại $0$, vì $a + 0 = a = 0 + a$. Nếu $a + n = n + a$ với $n \in \mathbb{N}$, thì cả hai vế cũng là $a$ tại $n + 1$; và với $x$ mới, bước quy nạp đúng vì $S(x) = x$. Nhưng nó sai tại $x = b$. Vậy $\mathrm{I}_\varphi$ sai.
:::

::: solution exr:pa-sigma-one
1. Phần tử chứng là $x = 4$: $16 = 8 + 8$. Công thức $\bar{4} \cdot \bar{4} = \bar{2} \cdot \bar{4} + \bar{8}$ bị chặn và đúng, nên $\mathsf{Q}$ chứng minh nó, và do đó chứng minh $\sigma$.
2. Trong mô hình của @prop:pa-q-not-commutative, $S(a) = a$. Vậy mô hình đó của $\mathsf{Q}$ thỏa câu này, và $\mathsf{Q}$ không chứng minh được phủ định của nó. Vậy $\mathsf{Q}$ chứng minh mọi câu $\Sigma_1$ đúng nhưng không bác bỏ được mọi câu $\Sigma_1$ sai.
3. Có, theo @exr:pa-successor.
:::

::: solution exr:pa-no-sup
1. Mỗi $c$ không chuẩn là một cận trên của phần chuẩn (@prop:pa-standard-initial), và $c - \bar{1}$ cũng vậy, phần tử này không chuẩn theo @chk:pa-nonstandard. Vậy không có cận trên nào là nhỏ nhất. Một phần tử chuẩn không phải là cận trên, vì phần tử kế tiếp của nó là chuẩn.
2. Nếu $c$ là nhỏ nhất, thì $c - \bar{1}$ sẽ nhỏ hơn và không chuẩn.
3. Nguyên lý số nhỏ nhất chỉ áp dụng cho các tập được định nghĩa bởi một công thức. Tập các phần tử không chuẩn không định nghĩa được (@prop:pa-standard-not-definable).
:::

::: solution exr:pa-descending
1. Cho $c_{k + 1}$ là phần tử $d$ trong chứng minh của @thm:pa-order-type với $c = c_k$: $c_k = d + d$ hoặc $c_k = d + d + \bar{1}$. Chứng minh đó cho thấy $c_{k + 1}$ không chuẩn và nằm trong một khối thấp hơn.
2. Cho $c_{k + 1}' = c_k' + c_k'$, bắt đầu với $c_0' = c$.
3. Trong $\mathbb{N}$, tập các số hạng của dãy có một phần tử nhỏ nhất, phần tử này kết thúc dãy. Trong $\mathfrak{M}$, tập $\{c_0, c_1, \dots\}$ không định nghĩa được, nên nguyên lý số nhỏ nhất không áp dụng được cho nó.
:::

::: solution exr:pa-goodstein-hand
1. $35 = 2^{2^2 + 1} + 2 + 1$ và $100 = 2^6 + 2^5 + 2^2 = 2^{2^2 + 2} + 2^{2^2 + 1} + 2^2$.
2. $5 = 2^2 + 1$ cho $3^3 + 1 - 1 = 27$. Trong cơ số $3$, $27 = 3^3$ cho $4^4 - 1 = 255$. Trong cơ số $4$, $255 = 3 \cdot 4^3 + 3 \cdot 4^2 + 3 \cdot 4 + 3$ cho $3 \cdot 125 + 3 \cdot 25 + 3 \cdot 5 + 3 - 1 = 467$. Vậy dãy mở đầu bằng $5, 27, 255, 467$.
3. Với $m \geq 4$, hạng đầu của $m$ là $2^e$ với $e \geq 2$, và nó trở thành $3^{\beta_2(e)} \geq 3^e \geq 2^e + 2$. Các hạng còn lại không nhỏ đi. Vậy $\beta_2(m) \geq m + 2$ và $g_1 \geq m + 1$.
:::

::: solution exr:pa-compute
1. Các dãy là $1, 0$; $2, 2, 1, 0$; và $3, 3, 3, 2, 1, 0$. Bắt đầu từ $4$, các số hạng đầu là $4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348, \dots$; chẳng hạn $41 = 2 \cdot 4^2 + 2 \cdot 4 + 1$ trong cơ số $4$.
2. Số hạng đầu tiên lớn hơn $10^4$ là $g_{88} = 10\,085$, viết trong cơ số $90$. Số hạng đầu tiên lớn hơn $10^5$ là $g_{305} = 100\,465$, trong cơ số $307$.
3. Danh sách gồm $0$, $1$ và các số nguyên tố nhỏ hơn $100$. Với $x = 0$ không có $y < 0$ nào, và với $x = 1$ tích duy nhất là $0 \cdot 0 = 0$. Vậy công thức đúng tại cả hai, và "nguyên tố" cần thêm vế hội $\bar{1} < x$.
:::

::: solution exr:pa-arith-laws
1. Quy nạp theo $z$: với $z = 0$ dùng Q4. Nếu $x + S(z) = y + S(z)$, thì $S(x + z) = S(y + z)$ theo Q5, và $x + z = y + z$ theo Q2.
2. Trước hết là luật phân phối $x \cdot (y + z) = x \cdot y + x \cdot z$, bằng quy nạp theo $z$, với Q6, Q7 và tính kết hợp của $+$. Sau đó $0 \cdot x = 0$ bằng quy nạp theo $x$. Sau đó $S(x) \cdot y = x \cdot y + y$ bằng quy nạp theo $y$: bước quy nạp là $S(x) \cdot S(y) = S(x) \cdot y + S(x) = x \cdot y + y + S(x) = x \cdot y + x + S(y) = x \cdot S(y) + S(y)$, theo các luật của $+$. Tính giao hoán suy ra bằng quy nạp theo $y$ từ hai luật này, như trong @prop:pa-add-commutative. Tính kết hợp suy ra bằng quy nạp theo $z$ cùng với luật phân phối.
3. Nếu $x + S(u) = y$, thì $(x + z) + S(u) = y + z$ theo các luật của $+$. Với tích, $y \cdot z = (x + S(u)) \cdot z = x \cdot z + S(u) \cdot z$, và $S(u) \cdot z = u \cdot z + z$ với $z = S(v)$, nên $S(u) \cdot z = S(u \cdot z + v)$ và $x \cdot z < y \cdot z$.
:::

::: solution exr:pa-underspill
1. Nếu $\varphi$ sai tại những phần tử chuẩn vượt quá mọi cận, cho $\chi(x)$ là $\exists y \, (x \leq y \wedge \neg \varphi(y, \bar{b}))$. Khi đó $\chi$ đúng tại mỗi phần tử chuẩn. Theo nguyên lý tràn, $\chi$ đúng tại một $c$ không chuẩn nào đó, nên $\neg \varphi$ đúng tại một $y \geq c$ nào đó, và $y$ không chuẩn. Điều này mâu thuẫn với giả thiết.
2. Cho $\chi(x)$ là công thức trong gợi ý. Nó đúng tại mỗi $\bar{n}$ chuẩn, nhờ một $y \geq \bar{n}$ chuẩn. Theo nguyên lý tràn, nó đúng tại một $c$ không chuẩn nào đó, và khi đó $\varphi$ đúng tại một $y \geq c$ nào đó, và $y$ không chuẩn.
:::

::: solution exr:pa-nonstandard-prime
1. Với mỗi $n$ có một số nguyên tố $q > n$ trong $\mathbb{N}$, nên câu $\Sigma_1$ đó đúng trong $\mathfrak{N}$, với phần thân bị chặn. Theo @prop:pa-delta-zero-absolute, nó đúng trong $\mathfrak{M}$.
2. Cho $\varphi(x)$ là $\exists p \, (x < p \wedge \pi(p))$. Nó đúng tại mỗi phần tử chuẩn theo phần 1. Theo nguyên lý tràn, nó đúng tại một $c$ không chuẩn, điều này cho một số nguyên tố $p > c$ của $\mathfrak{M}$, và $p$ không chuẩn.
3. Nếu $d$ chia hết $p$ với $d \neq \bar{1}, p$, thì $p = d \cdot w$ với $d, w < p$, điều mà $\pi(p)$ loại trừ. Một $\bar{n}$ chuẩn với $n \geq 2$ không phải là $p$ và không phải là $\bar{1}$, nên nó không chia hết $p$.
:::

::: solution exr:pa-divisible-induction
1. Với $x = 0$ lấy $y = \bar{1}$. Nếu $y$ dùng được cho $x$, thì $y \cdot S(x)$ dùng được cho $S(x)$: mỗi $z \leq x$ chia hết $y$, và $S(x)$ chia hết $y \cdot S(x)$.
2. Lấy $x$ không chuẩn và một phần tử chứng $y$. Mỗi $\bar{n}$ chuẩn với $n \geq 1$ đều không vượt quá $x$, nên nó chia hết $y$. Như trong chứng minh của @prop:pa-divisible-element, $y$ không chuẩn.
3. Nếu $\bar{n}$ với $n \geq 2$ chia hết $k d + \bar{1}$, thì, vì nó chia hết $k d$, nó sẽ chia hết $\bar{1}$.
:::

::: solution exr:pa-order-only
1. Theo @exr:dfn-ehrenfeucht, $\mathbb{N} + \mathbb{Z} \equiv (\mathbb{N}, <)$, nên nó là một mô hình của $\operatorname{Th}(\mathbb{N}, <)$. Các phần tử không chuẩn của nó là các phần tử của bản sao của $\mathbb{Z}$, chúng tạo thành một khối.
2. Các bước "không có khối nhỏ nhất", "không có khối lớn nhất" và "tính trù mật" dùng $d$ với $c = d + d$ hoặc $d + d + 1$, phần tử $c + c$, và $a + f$. Tất cả đều dùng phép cộng. Trong $\mathbb{N} + \mathbb{Z}$, khối duy nhất vừa nhỏ nhất vừa lớn nhất, nên hai bước đầu không còn đúng.
3. Có. Duplicator thắng trò chơi $n$ vòng trên $\mathbb{N} + \mathbb{Z}$ và $\mathbb{N} + \mathbb{Z} + \mathbb{Z}$ bằng chiến lược cho $\mathbb{N}$ và $\mathbb{N} + \mathbb{Z}$. Hai điểm trong hai khối khác nhau cách nhau một khoảng lớn hơn $2^n$, và vì vậy trông giống như hai điểm cách xa nhau trong cùng một khối.
:::

::: solution exr:pa-paris-harrington
Giả sử với $n$, $k$ và $m$, mỗi $N$ có một cách tô màu xấu $C_N$: không có tập $H \subseteq \{1, \dots, N\}$ nào với $|H| \geq m$ và $|H| \geq \min H$ có các tập con $n$ phần tử cùng một màu. Các cách tô màu các tập con của $\{1, \dots, N\}$ tạo thành một cây phân nhánh hữu hạn theo quan hệ thu hẹp, và bổ đề König cho một cách tô màu $C$ các tập con $n$ phần tử của $\mathbb{N}$ mà thu hẹp của nó trên mỗi $\{1, \dots, N\}$ là xấu. Theo định lý Ramsey vô hạn, $C$ có một tập vô hạn $H$ cùng một màu. Lấy $\max(m, \min H)$ phần tử đầu tiên của $H$, và $N$ là phần tử lớn nhất trong số đó. Tập này là tốt cho thu hẹp của $C$ trên $\{1, \dots, N\}$, một mâu thuẫn. Nửa khó là tính độc lập, mà [@paris1977] chứng minh bằng các mô hình không chuẩn của $\mathsf{PA}$.
:::

::: solution exr:pa-kirby-paris
Bắt đầu từ $4$ trong cơ số $2$, $4 = 2^2$ cho số thứ tự $\omega^{\omega}$. Sau đó $26 = 2 \cdot 3^2 + 2 \cdot 3 + 2$ cho $\omega^2 \cdot 2 + \omega \cdot 2 + 2$, $41$ cho $\omega^2 \cdot 2 + \omega \cdot 2 + 1$, $60 = 2 \cdot 5^2 + 2 \cdot 5$ cho $\omega^2 \cdot 2 + \omega \cdot 2$, và $83 = 2 \cdot 6^2 + 6 + 5$ cho $\omega^2 \cdot 2 + \omega + 5$. Các số thứ tự giảm dần. [@kirby1982] chứng minh tính độc lập bằng các mô hình không chuẩn của $\mathsf{PA}$. Một lý do đằng sau: hàm gửi $m$ tới số bước của dãy bắt đầu từ $m$ tăng nhanh hơn mọi hàm mà $\mathsf{PA}$ chứng minh được là toàn phần.
:::

::: solution exr:pa-tennenbaum
Cho $p_n$ là số nguyên tố thứ $n$. Với mỗi $N$, câu nói rằng có một $c$ với $p_n \mid c$ với $n \in A$, $n < N$ và $p_n \nmid c$ với $n \in B$, $n < N$ là đúng trong $\mathfrak{N}$ và là $\Sigma_1$. Khi viết bằng một công thức liệt kê $A$ và $B$ tới một cận, nguyên lý tràn cho một $c$ dùng được cho mọi $n$ chuẩn. Cho $C$ là tập các $n$ với $p_n \mid c$. Khi đó $A \subseteq C$ và $C \cap B = \emptyset$. Nếu $+^{\mathfrak{M}}$ tính được, thì có thể tìm $c = q \cdot p_n + r$ với $r < p_n$ bằng cách tìm qua $q$ và $r$, tính $q \cdot p_n$ như tổng của $p_n$ bản sao của $q$. Vậy $C$ sẽ quyết định được, trái với cách chọn $A$ và $B$. [@kaye1991] cho các chi tiết, kể cả công thức liệt kê $A$ và $B$.
:::
