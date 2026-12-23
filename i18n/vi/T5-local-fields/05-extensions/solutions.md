---
title: "Lời giải"
source: content/T5-local-fields/05-extensions/solutions.md
source_hash: "158e1993"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lext-opening
1. $(1 + \sqrt3)(1 - \sqrt3) = -2$ và $(3 + \sqrt3)(3 - \sqrt3) = 6$. Vậy cả hai đều có độ lớn $2^{-1/2}$.
2. Ta cần $\lvert a \rvert \leq 1$ và $\lvert b \rvert \leq 2^{1/2}$. Vì $\lvert b \rvert$ là một lũy thừa của $2$ với số mũ nguyên nên cả $a$ và $b$ đều thuộc $\mathbb{Z}_2$. Vậy câu trả lời là $\mathbb{Z}_2 + \mathbb{Z}_2\sqrt2$.
3. Cho $c \in \mathbb{Z}_7$ với $c^2 = 2$. Các ánh xạ $\sqrt2 \mapsto c$ và $\sqrt2 \mapsto -c$ nhúng $\mathbb{Q}(\sqrt2)$ vào $\mathbb{Q}_7$, và mỗi phép nhúng cho một giá trị tuyệt đối.
:::

::: answer chk:lext-norms
1. Ta có $\lvert y \rvert \leq \max(\lvert x \rvert, \lvert x - y \rvert)$, từ đó ta được bất đẳng thức thứ nhất. Từ $\lvert x - y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$, ta được bất đẳng thức thứ hai. Tại $(1, 1)$, cả hai chuẩn đều bằng $1$. Tại $(0, 1)$, chúng bằng $1$ và $3$.
2. Với các cơ sở và các chuẩn cực đại tương ứng, ánh xạ thỏa mãn $\lVert Ax \rVert \leq C\lVert x \rVert$ với một hằng số $C$ tính từ ma trận. Mọi chuẩn đều tương đương, nên có một cận như vậy đối với mọi chuẩn.
3. Có. Các phần tử $1, \alpha$ là một phần của một cơ sở của $L$ trên $K$. Sự hội tụ trong $L$ là sự hội tụ của mọi tọa độ.
:::

::: answer chk:lext-extension
1. Số $-1$ là một bình phương trong $\mathbb{Q}_5$, nên $\mathbb{Q}_5(i) = \mathbb{Q}_5$. Câu trả lời phụ thuộc vào cách chọn nghiệm $i$. Nếu $i \equiv 3 \pmod 5$ thì $\lvert 2 + i \rvert = \frac15$, còn nếu $i \equiv 2$ thì $\lvert 2 + i \rvert = 1$. Chuẩn trên $\mathbb{Q}$ không phải là chuẩn trên $\mathbb{Q}_5$.
2. Trường $\mathbb{Q}$ không đầy đủ. Bước không còn đúng là @cor:lhen-ends. Phần tử $\frac{3 + \sqrt2}{3 - \sqrt2}$ có chuẩn $1$, nhưng đa thức tối tiểu $x^2 - \frac{22}7x + 1$ của nó có một hệ số không thuộc $\mathbb{Z}_{(7)}$.
3. Mọi phần tử liên hợp của $a$ có cùng độ lớn, và độ lớn này nhỏ hơn $1$. Các hệ số, sai khác dấu, là tổng của các tích của các phần tử liên hợp.
:::

::: answer chk:lext-ef
1. $e = 2$ do $\sqrt3$ và $f = 2$ do $i$, nên bậc bằng $4$. Một cơ sở là $1, i, \sqrt3, i\sqrt3$.
2. $(1, l)$ và $(l, 1)$ với bậc $l$.
3. Cả hai bổ sung đầy đủ đều là $\mathbb{F}_p((t))$, vì các đa thức theo $t$ và $t^{-1}$ trù mật trong trường này. Vậy bậc bằng $1$.
:::

::: answer chk:lext-newton-polygon
1. Các điểm là $(0, 2)$, $(1, 2)$, $(3, 1)$, $(4, 0)$. Đoạn thẳng từ $(0, 2)$ đến $(4, 0)$ nằm phía dưới hai điểm còn lại. Vậy cả bốn nghiệm đều có định giá $\frac12$.
2. Các điểm $(i, v(a_i))$ với $0 < i < n$ phải nằm phía trên đoạn thẳng từ $(0, 1)$ đến $(n, 0)$, và điều này có nghĩa là $v(a_i) \geq 1$. Vậy đây là trường hợp của một đa thức Eisenstein.
3. Đa thức thặng dư là $y^2 + 1 = (y + 1)^2$, và mệnh đề không cho kết luận nào về nó. Phép thế cho $4(z^2 + z - 1)$, với đa thức thặng dư $y^2 + y + 1$. Đa thức này bất khả quy trên $\mathbb{F}_2$. Vậy $\mathbb{Q}_2(\sqrt5)$ có $e = 1$ và $f = 2$.
:::

::: answer chk:lext-krasner
1. Phần tử liên hợp còn lại cách $a$ một khoảng $\lvert 2\sqrt3 \rvert = 1$. Vậy bổ đề áp dụng được với $\lvert b - a \rvert < 1$, ví dụ $b = 5 + \sqrt3$.
2. Phần tử $a$ không tách được. Nó không có phần tử liên hợp nào khác, nên điều kiện @eq:lext-krasner đúng với mọi $b$. Kết luận không đúng với $b = 0$, vì $a \notin K$.
3. Ở đây $\rho = \lvert 2\sqrt5 \rvert = \frac12$ và $R = 1$, nên cận là $\frac14$. Với $x^2 - 9$, ta có $\lVert g - h \rVert = \lvert 4 \rvert = \frac14$, và $x^2 - 9$ khả quy.
:::

::: answer chk:lext-several
1. Các lập phương modulo $13$ là $0, 1, 5, 8, 12$, và $10$ không nằm trong số đó. Vậy $x^3 - 10$ bất khả quy modulo $13$. Có một chỗ, với $e = 1$ và $f = 3$.
2. Với $m \equiv 1 \pmod 8$, có hai chỗ với $e = f = 1$. Với $m \equiv 5 \pmod 8$, có một chỗ với $e = 1$ và $f = 2$. Với $m \equiv 2, 3 \pmod 4$, có một chỗ với $e = 2$ và $f = 1$.
3. Với $y \in L^\times$, tích trên mọi $w \mid v$ là $\lvert N_{L/\mathbb{Q}}(y) \rvert_v$. Tích trên mọi $v$ bằng $1$ theo công thức tích cho số hữu tỉ $N_{L/\mathbb{Q}}(y)$.
:::

::: answer chk:lext-galois
1. Nhóm $D_w$ có cấp $1$, và $L_w = K_v$.
2. Với $p = 2$ và $p = 3$, không số nào trong các số $2, 3, 6$ là một bình phương trong $\mathbb{Q}_p$, nên $D_w = G$ có cấp $4$. Với $p = 5$, chỉ có $6$ là một bình phương, và $D_w$ có cấp $2$ và giữ nguyên $\sqrt6$. Với $p = 23$, ta có $5^2 \equiv 2$ và $7^2 \equiv 3$, nên $D_w$ có cấp $1$.
3. Đây không phải là một mở rộng Galois, theo phần 3 của @thm:lext-decomposition.
:::

::: answer chk:lext-complex
1. Theo lập luận trong chứng minh, $\mathbb{Q}_p(s_m)$ chứa $a_1, \dots, a_m$. Tất cả chúng đều là lũy thừa của một căn của đơn vị có cấp $p^{m!} - 1$, và $a_m$ là một căn như vậy. Vậy $\mathbb{Q}_p(s_m) = \mathbb{Q}_p(a_m)$. Đa thức tối tiểu của lớp của $a_m$ có bậc $m!$, và nó được nâng thành một nhân tử của $x^N - 1$ có cùng bậc. Vậy bậc bằng $m!$.
2. Trong đặc số $p$. Khi đó bổ sung đầy đủ của một bao đóng đại số của $\mathbb{F}_p((t))$ là đóng đại số, chứ không chỉ đóng đối với các mở rộng tách được.
3. Không. Một mở rộng hữu hạn của $\mathbb{Q}_p$ là đầy đủ, nên nó là bổ sung đầy đủ của chính nó. Hợp đó sẽ nằm trong $\bar{\mathbb{Q}}_p \neq \mathbb{C}_p$.
:::

## Bài tập

::: solution exr:lext-root-minus-three
Số $-3 \equiv 5 \pmod 8$ không phải là một bình phương trong $\mathbb{Q}_2$, và nó cũng không phải là một bình phương trong $\mathbb{Q}_3$ vì định giá của nó là số lẻ. Vậy cả hai mở rộng đều có bậc $2$. Chuẩn của $1 + \sqrt{-3}$ là $4$, từ đó ta được các độ lớn $\lvert 4 \rvert_2^{1/2} = \frac12$ và $\lvert 4 \rvert_3^{1/2} = 1$. Chuẩn của $\sqrt{-3}$ là $3$, từ đó ta được $1$ và $3^{-1/2}$. Thật ra $\frac{1 + \sqrt{-3}}2$ là một căn của đơn vị có cấp $6$.
:::

::: solution exr:lext-quartic-polygon
Các điểm là $(0, 3)$, $(2, 1)$ và $(4, 0)$, và tất cả đều là đỉnh. Các hệ số góc là $-1$ và $-\frac12$, mỗi cạnh có độ dài $2$. Vậy hai nghiệm có định giá $1$, và hai nghiệm có định giá $\frac12$. Đa thức thặng dư của cạnh thứ nhất là $1 + y^2$, bất khả quy trên $\mathbb{F}_3$. Vậy nhân tử tương ứng có $e = 1$ và $f = 2$. Nhân tử ứng với cạnh thứ hai có $e = 2$ và $f = 1$.
:::

::: solution exr:lext-two-quadratic
Số $2$ không phải là một bình phương modulo $5$. Vậy $\mathbb{Q}_5(\sqrt2)$ có $f = 2$ và $e = 1$, phần tử đơn trị hóa $5$ và cơ sở $1, \sqrt2$. Trong $\mathbb{Q}_5(\sqrt5)$, phần tử $\sqrt5$ có định giá $\frac12$. Vậy $e = 2$ và $f = 1$, với phần tử đơn trị hóa $\sqrt5$ và cơ sở $1, \sqrt5$.
:::

::: solution exr:lext-quintic-valuations
Trên $\mathbb{Q}_5$, các đỉnh là $(0, 2)$, $(2, 1)$ và $(5, 0)$. Vậy hai nghiệm có định giá $\frac12$ và ba nghiệm có định giá $\frac13$. Theo @prop:lext-residual, các nhân tử bậc $2$ và bậc $3$ bất khả quy, với $e = 2$ và $e = 3$. Trên $\mathbb{Q}_2$, các điểm là $(0, 0)$, $(2, 1)$, $(5, 0)$. Đa giác có một cạnh với hệ số góc $0$, và mọi nghiệm đều có định giá $0$.
:::

::: solution exr:lext-dumas
1. Ta có thể chuyển sang bổ sung đầy đủ của $K$, vì một đa thức bất khả quy trên đó thì bất khả quy trên $K$. Đặt $h = v(a_0) - v(a_n)$. Theo @thm:lext-newton-polygon, một nghiệm $\alpha$ có định giá $\frac hn$, và phân số này tối giản. Vậy $n$ là ước của chỉ số phân nhánh của $K(\alpha)/K$, và bậc của $\alpha$ ít nhất là $n$.
2. Cho $v(a_n) = 0$, $v(a_0) = 1$ và $v(a_i) \geq 1$ với $0 < i < n$. Đoạn thẳng từ $(0, 1)$ đến $(n, 0)$ nằm phía dưới độ cao $1$ khi $i > 0$. Vậy nó là đa giác, và $1$ nguyên tố cùng nhau với $n$.
3. Các điểm ứng với số nguyên tố $2$ là $(0, 2)$, $(1, 2)$ và $(3, 0)$. Đoạn thẳng từ $(0, 2)$ đến $(3, 0)$ có độ cao $\frac43$ tại $1$, nên nó là đa giác. Vì $2$ nguyên tố cùng nhau với $3$ nên đa thức này bất khả quy. Không áp dụng được tiêu chuẩn Eisenstein, vì $4$ là ước của hạng tử tự do.
:::

::: solution exr:lext-exponential
1. Định giá của $1/k!$ với $k = 0, \dots, 6$ là $0, 0, -1, -1, -3, -3, -4$. Các đỉnh là $(0, 0)$, $(4, -3)$ và $(6, -4)$. Vậy bốn nghiệm có định giá $\frac34$, và hai nghiệm có định giá $\frac12$.
2. Các độ cao là $-v_p(k!)$. Hệ số góc đầu tiên là $-m_1$ với $m_1 = \max_{k \geq 1} \frac{v_p(k!)}k < \frac1{p - 1}$, và $m_1$ là định giá lớn nhất của một nghiệm. Vì $p \mid n$ nên $v_p(n!) > v_p(k!)$ với mọi $k < n$. Vậy cạnh cuối đi xuống, và mọi hệ số góc đều âm. Do đó mọi nghiệm đều có định giá dương.
3. Chọn một số nguyên tố $p$ là ước của $n$. Một nghiệm hữu tỉ sẽ có định giá nguyên $m$ với $0 < m < 1$. Điều này vô lý.
:::

::: solution exr:lext-not-equivalent
Một giá trị tuyệt đối thác triển giá trị tuyệt đối của $\mathbb{Q}$ là một chuẩn. Đặt $y = 3 - \sqrt2$. Khi đó $y(3 + \sqrt2) = 7$. Ta có $\lvert y \rvert_2 = \lvert 3 + c \rvert = 1$, vì $3 + c \equiv 6$. Vậy ảnh $3 - c$ của $y$ qua ánh xạ thứ nhất có định giá $1$, và $\lvert y \rvert_1 = \frac17$. Do đó $\lvert y^m \rvert_1 = 7^{-m}$ và $\lvert y^m \rvert_2 = 1$ với mọi $m$. Không có $a > 0$ nào để $a\lvert x \rvert_2 \leq \lvert x \rvert_1$ với mọi $x$.
:::

::: solution exr:lext-gaussian-tensor
Ta phân tích $x^2 + 1$. Với $p = 2$, phép thế $x = z + 1$ cho $z^2 + 2z + 2$, nên đại số này là trường $\mathbb{Q}_2(i)$ với $e = 2$ và $f = 1$. Với $p = 3$, đa thức bất khả quy modulo $3$, nên đại số là trường $\mathbb{Q}_3(i)$ với $e = 1$ và $f = 2$. Với $p = 5$, có $c \in \mathbb{Z}_5$ với $c^2 = -1$. Đại số là $\mathbb{Q}_5 \times \mathbb{Q}_5$, qua $i \mapsto (c, -c)$. Phần tử $\frac12(1 \otimes 1 - i \otimes c)$ được ánh xạ thành $\frac12(1 - c^2, 1 + c^2) = (1, 0)$.
:::

::: solution exr:lext-krasner-root-two
1. Phần tử liên hợp còn lại là $-\sqrt2$, cách $\sqrt2$ một khoảng $\lvert 2\sqrt2 \rvert = 2^{-3/2}$. Vậy bổ đề đúng với mọi $r \leq 2^{-3/2}$.
2. Đặt $s = \lvert \sqrt{10} - \sqrt2 \rvert$ và $t = \lvert \sqrt{10} + \sqrt2 \rvert$. Khi đó $st = \lvert 8 \rvert = 2^{-3}$, và hiệu của hai phần tử này có độ lớn $2^{-3/2}$. Nếu $s \neq t$ thì số lớn hơn bằng $2^{-3/2}$, và khi đó số còn lại cũng bằng $2^{-3/2}$, vô lý. Vậy $s = t = 2^{-3/2}$. Trường $\mathbb{Q}_2(\sqrt{10})$ không chứa $\sqrt2$, vì $5$ không phải là một bình phương trong $\mathbb{Q}_2$. Với một $r$ lớn hơn, khẳng định không đúng với $b = \sqrt{10}$.
:::

::: solution exr:lext-trace-onto
Cho $w_1, \dots, w_n \in \mathcal{O}_L$ có các lớp là một cơ sở của $\ell$ trên $k$. Theo @thm:lext-ef, chúng là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$, vì $e = 1$. Với $y \in \mathcal{O}_L$, rút gọn modulo $\pi$ của ma trận của phép nhân với $y$ là ma trận của phép nhân với $\bar y$ trên $\ell$. Vậy $\operatorname{Tr}_{L/K}(y)$ có lớp $\operatorname{Tr}_{\ell/k}(\bar y)$. Đối với một mở rộng tách được, vết không đồng nhất bằng 0. Vậy có $y$ sao cho $u = \operatorname{Tr}_{L/K}(y)$ khả nghịch. Với $c \in \mathcal{O}_K$, ta được $\operatorname{Tr}_{L/K}(cu^{-1}y) = c$.

Với $\mathbb{Q}_2(\sqrt2)$, ta có $\mathcal{O}_L = \mathbb{Z}_2 + \mathbb{Z}_2\sqrt2$, và $a + b\sqrt2$ có vết $2a$. Vậy ảnh là $2\mathbb{Z}_2$.
:::

::: solution exr:lext-one-side
1. Ta có $v(\alpha) = \frac hn$, là một phân số tối giản. Vậy $n \mid e$, và từ $ef \leq n$ ta được $e = n$, $f = 1$. Định giá của $\alpha^s\pi^t$ là $\frac{sh}n + t = \frac1n$, tức là giá trị dương nhỏ nhất.
2. Đặt $h = v_L(\alpha)$. Khi đó $v(\alpha) = \frac hn$ là một phân số tối giản, và $n$ là ước của $e(K(\alpha)/K)$. Vậy $[K(\alpha) : K] \geq n$ và $K(\alpha) = L$. Đa giác của đa thức tối tiểu có một cạnh theo @cor:lext-slopes. Hệ số góc của cạnh là $-\frac hn$, và cạnh kết thúc tại $(n, 0)$, nên nó bắt đầu tại $(0, h)$.
3. Cho $\alpha^5 = 27$. Khi đó $h = 3$ và $n = 5$. Với $s = 2$ và $t = -1$, ta được $\Pi = \alpha^2/3$. Khi đó $\Pi^5 = 3^6/3^5 = 3$, và đa thức tối tiểu là $x^5 - 3$.
:::

::: solution exr:lext-finitely-between
1. Mở rộng này tách được và nằm trong một mở rộng Galois hữu hạn $N$ của $\mathbb{Q}_p$. Các trường nằm giữa $\mathbb{Q}_p$ và $N$ ứng với các nhóm con của một nhóm hữu hạn.
2. Nhóm giá trị của $L$ chứa $v(\tau) = \frac1p$, nên $p \mid e$. Trường thặng dư của $K$ là $\mathbb{F}_p(s)$, và trường thặng dư của $L$ chứa một căn bậc $p$ của $s$, nên $p \mid f$. Bậc không vượt quá $p^2$. Do đó $e = f = p$, và bậc bằng $p^2$.
3. Ta có $(\sigma + c\tau)^p = s + c^pt \in K$. Vậy $M_c = K(\sigma + c\tau)$ có bậc không vượt quá $p$. Nếu $M_c = M_{c'}$ với $c \neq c'$ thì trường này chứa $(c - c')\tau$, nên nó chứa $\tau$ và $\sigma$. Khi đó nó bằng $L$, là trường có bậc $p^2$. Đây là một mâu thuẫn. Trường $K$ có vô hạn phần tử.
:::

::: solution exr:lext-fourth-root
1. Tại $2$, đa thức $x^4 - 2$ có một cạnh với hệ số góc $-\frac14$. Vậy có một chỗ với $e = 4$ và $f = 1$, và bổ sung đầy đủ là $\mathbb{Q}_2(\sqrt[4]2)$. Một nghiệm của $x^4 - 2$ trong một trường có đặc số $5$ có cấp $16$, vì $2$ có cấp $4$. Số $d$ nhỏ nhất với $16 \mid 5^d - 1$ là $4$, nên đa thức bất khả quy modulo $5$. Có một chỗ, với $e = 1$ và $f = 4$. Tại $7$, ta có $x^4 - 2 \equiv (x - 2)(x + 2)(x^2 + 4)$, và $-4 \equiv 3$ không phải là một bình phương modulo $7$. Vậy có ba chỗ với $e = 1$ và $f = 1, 1, 2$.
2. Chuẩn của $2 - \alpha$ là $2^4 - 2 = 14$. Tại $2$, ta có $v(\alpha) = \frac14 < v(2)$, nên $\lvert 2 - \alpha \rvert_w = 2^{-1/4}$. Lũy thừa bậc bốn là $\frac12 = \lvert 14 \rvert_2$. Tại $7$, cho $c \in \mathbb{Z}_7$ là nghiệm với $c \equiv 2$. Với $\alpha \mapsto -c$, phần tử $2 + c$ khả nghịch. Tại chỗ bậc $2$, chuẩn của $2 - \alpha$ là $4 + c^2 \equiv 1$, một phần tử khả nghịch. Ta có $(2 - c)(2 + c)(4 + c^2) = 16 - c^4 = 14$. Vậy tại chỗ ứng với $\alpha \mapsto c$, ta có $\lvert 2 - \alpha \rvert_w = \lvert 14 \rvert_7 = \frac17$, và tại các chỗ còn lại, độ lớn bằng $1$. Tích là $\frac17 = \lvert 14 \rvert_7$.
:::

::: solution exr:lext-cp-invariants
1. Theo @prop:lcmp-invariants, ta có thể thay $\mathbb{C}_p$ bằng $\bar{\mathbb{Q}}_p$. Nhóm giá trị là $p^{\mathbb{Q}}$ theo @cor:lext-conjugates. Trường thặng dư là hợp của các trường thặng dư của các mở rộng hữu hạn, nên nó đại số trên $\mathbb{F}_p$. Nó chứa các lớp của các căn của đơn vị có cấp $p^n - 1$ với mọi $n$, và do đó chứa mọi trường $\mathbb{F}_{p^n}$.
2. Trường $\bar{\mathbb{Q}}_p$ trù mật trong $\mathbb{C}_p$. Cho $\beta \in \bar{\mathbb{Q}}_p$ với đa thức tối tiểu $g(x)$ trên $\mathbb{Q}_p$. Với một đa thức $h \in \mathbb{Q}[x]$ cùng bậc, có hệ số cao nhất 1 và gần $g(x)$, @lem:lext-continuity cho một nghiệm của $h(x)$ gần $\beta$. Tập các số đại số là đếm được (@prop:aclo-countable).
3. Chọn $c \in \mathbb{C}_p$ với $0 < \lvert c \rvert \leq r$. Với các căn của đơn vị khác nhau $\zeta$, $\zeta'$ có cấp nguyên tố cùng nhau với $p$, ta có $\lvert c\zeta - c\zeta' \rvert = \lvert c \rvert$. Có vô hạn căn của đơn vị như vậy. Vậy hình cầu chứa một dãy không có dãy con hội tụ.
:::

::: solution exr:lext-henselian-unique
**Luôn có một cách thác triển.** Gọi $\hat K$ là bổ sung đầy đủ của $K$. Một mở rộng hữu hạn $L$ của $K$ có một phép nhúng trên $K$ vào một bao đóng đại số của $\hat K$, và giá trị tuyệt đối ở đó cho một giá trị tuyệt đối trên $L$.

1. Giả sử các cách thác triển là duy nhất. Khi đó $\bar K$ chỉ có một giá trị tuyệt đối thác triển giá trị tuyệt đối của $K$, và $x \mapsto \lvert \sigma(x) \rvert$ bằng giá trị tuyệt đối đó với mỗi tự đẳng cấu $\sigma$ trên $K$. Cho $g \in \mathcal{O}[x]$ là một đa thức bất khả quy có hệ số cao nhất 1, với các nghiệm $\alpha_1, \dots, \alpha_n$ trong $\bar K$. Chúng có độ lớn không vượt quá $1$, và chúng liên hợp với nhau. Một tự đẳng cấu $\sigma$ cho một tự đẳng cấu của trường thặng dư của $\bar K$ trên $k$. Vậy các lớp $\bar\alpha_i$ liên hợp với nhau trên $k$, và chúng có cùng đa thức tối tiểu $r(x)$. Mỗi nhân tử bất khả quy của $\bar g(x)$ có một nghiệm $\bar\alpha_i$, nên $\bar g(x)$ là một lũy thừa của $r(x)$.

    Bây giờ cho $f \in \mathcal{O}[x]$ là một đa thức có hệ số cao nhất 1, và cho $\bar f(x)$ có một nghiệm đơn $\bar a \in k$. Các nhân tử bất khả quy có hệ số cao nhất 1 của $f(x)$ trên $K$ có các nghiệm với độ lớn không vượt quá $1$, nên chúng thuộc $\mathcal{O}[x]$. Rút gọn của một trong các nhân tử này, gọi là $g(x)$, có nghiệm $\bar a$. Rút gọn đó là một lũy thừa của $x - \bar a$, và vì nghiệm là đơn nên $\bar g(x) = x - \bar a$. Vậy $g(x)$ có bậc $1$, và nghiệm của nó nằm trong $\mathcal{O}$, trong lớp $\bar a$. Do đó $\mathcal{O}$ là vành Hensel.
2. Giả sử một mở rộng hữu hạn $L/K$ có hai cách thác triển khác nhau của giá trị tuyệt đối. Nếu $K$ có đặc số $p$ thì mỗi $y \in L$ có một lũy thừa $y^{p^m}$ tách được trên $K$. Vậy hai giá trị tuyệt đối này khác nhau trên mở rộng con tách được cực đại. Mở rộng con này nằm trong một mở rộng Galois hữu hạn $N$ của $K$, và cả hai giá trị tuyệt đối đều thác triển lên $N$. Vậy $N$ có ít nhất hai chỗ nằm trên $v$. Giá trị tuyệt đối $v$ không tầm thường, vì giá trị tuyệt đối tầm thường chỉ có một cách thác triển lên một mở rộng hữu hạn.

    Cho $w$, $D_w$ và $Z$ như trong bài tập. Nhóm $D_w = \operatorname{Gal}(N/Z)$ hoán vị các chỗ của $N$ nằm trên $w|_Z$ một cách bắc cầu, và nó giữ nguyên $w$. Vậy một chỗ $w' \neq w$ của $N$ nằm trên $v$ có hạn chế xuống $Z$ khác với $w|_Z$. Theo định lý xấp xỉ yếu trên $Z$ (@thm:labs-weak-approximation), có $b \in Z$ như trong bài tập.

    Với $\sigma \in D_w$, ta có $\sigma(b) = b$. Với $\sigma \notin D_w$, ta có $\lvert \sigma(b) \rvert_w = \lvert b \rvert_{\sigma^{-1}w} < 1$, trong khi $\lvert b \rvert_w = 1$. Vậy mọi phần tử liên hợp của $b$, trừ $b$, đều có độ lớn nhỏ hơn $1$ tại $w$, và có ít nhất một phần tử như vậy. Đa thức tối tiểu $g(x)$ của $b$ trên $K$ có các hệ số thuộc $\mathcal{O}$, và rút gọn của nó là $x^{m - 1}(x - 1)$ với $m \geq 2$. Vậy $1$ là một nghiệm đơn của rút gọn. Nếu $\mathcal{O}$ là vành Hensel thì $g(x)$ sẽ có một nghiệm trong $K$. Nhưng $g(x)$ bất khả quy và có bậc $m \geq 2$. Vậy $\mathcal{O}$ không phải là vành Hensel.
:::

::: solution exr:lext-not-spherical
1. Ta có thể thay $r_n$ bằng giá trị lớn nhất của $\lvert x \rvert$ không vượt quá $r_n$, và các đĩa không thay đổi. Khi đó $r_1 \geq r_2 \geq \dots$, vì $D_{n+1} \subseteq D_n$. Nếu $r_n$ không tiến tới $0$ thì dãy này không đổi kể từ một $n$ nào đó. Khi đó các đĩa bằng nhau kể từ đó, vì mỗi điểm của một đĩa là một tâm. Nếu $r_n \to 0$ thì các tâm $a_n$ tạo thành một dãy Cauchy. Giới hạn của nó nằm trong mọi đĩa, vì các đĩa là đóng.
2. Theo @exr:lext-cp-invariants, có một tập con trù mật đếm được $\{c_1, c_2, \dots\}$. Đặt $r_n = p^{1/n}$. Dãy này giảm dần về $1$. Lấy $D_1$ là một đĩa bán kính $r_1$ với $c_1 \notin D_1$. Nếu đã có $D_{n - 1}$ với tâm $a$, chọn $y \in \mathbb{C}_p$ với $\lvert y \rvert = r_{n - 1}$. Các đĩa bán kính $r_n < r_{n - 1}$ với tâm $a$ và với tâm $a + y$ nằm trong $D_{n - 1}$ và không có điểm chung. Vậy một trong hai đĩa không chứa $c_n$, và ta lấy đĩa đó làm $D_n$.

    Giả sử $x$ nằm trong mọi $D_n$. Có $m$ với $\lvert x - c_m \rvert \leq 1$. Vì $1 < r_m$ và $x \in D_m$ nên $c_m \in D_m$. Đây là một mâu thuẫn.
:::

::: solution exr:lext-compute-degrees
Bảng sau đếm $99$ đa thức, và mỗi kiểu gồm các cặp $(e, f)$ của các nhân tử.

| Các nhân tử $(e, f)$ | $p = 2$ | $p = 3$ |
|---|---|---|
| $(1, 1)$, $(1, 1)$, $(1, 2)$ | $25$ | $9$ |
| $(1, 1)$, $(1, 1)$, $(2, 1)$ | $1$ | $5$ |
| $(1, 1)$, $(1, 3)$ | $0$ | $28$ |
| $(1, 1)$, $(3, 1)$ | $16$ | $17$ |
| $(1, 2)$, $(1, 2)$ | $0$ | $12$ |
| $(1, 4)$ | $25$ | $21$ |
| $(2, 2)$ | $2$ | $1$ |
| $(4, 1)$ | $28$ | $6$ |
| không quyết định được | $2$ | $0$ |

Trong mỗi trường hợp quyết định được, tổng của các tích $ef$ bằng $4$. Với $p = 2$, khi $a$ lẻ, $\bar g(x)$ cho ngay kết quả. Nếu $b$ cũng lẻ thì $\bar g(x) = x^4 + x + 1$ bất khả quy. Nếu $b$ chẵn thì $\bar g(x) = x(x + 1)(x^2 + x + 1)$.

Với $p = 2$, thuật toán không cho kết luận đối với $x^4 + 4x + 4$ và $x^4 + 8x + 4$. Đa giác có một cạnh với hệ số góc $-\frac12$, và đa thức thặng dư là $y^2 + 1 = (y + 1)^2$ trên $\mathbb{F}_2$. Để xử lý hai trường hợp này, cho $\alpha$ là một nghiệm của $x^4 + ax + 4$ với $a = 4$ hoặc $a = 8$. Khi đó $v(\alpha) = \frac12$. Ta có
$$ (\alpha^2 + 2\alpha + 2)(\alpha^2 - 2\alpha + 2) = \alpha^4 + 4 = -a\alpha . $$
Hiệu của hai thừa số là $4\alpha$, với định giá $\frac52$. Nếu định giá của hai thừa số khác nhau thì định giá nhỏ hơn sẽ bằng $\frac52$, và tổng của chúng sẽ lớn hơn $5$. Nhưng tổng này là $v(a) + \frac12 \leq \frac72$. Vậy hai định giá bằng nhau, và chúng bằng $\frac54$ với $a = 4$ và bằng $\frac74$ với $a = 8$. Do đó $4$ là ước của $e$, và cả hai đa thức đều bất khả quy với $e = 4$ và $f = 1$.
:::

::: solution exr:lext-lean-spectral
```lean
import Mathlib.Analysis.Normed.Unbundled.SpectralNorm

variable {K L : Type*} [NontriviallyNormedField K] [Field L] [Algebra K L]

theorem spectral_extends (c : K) :
    spectralNorm K L (algebraMap K L c) = ‖c‖ :=
  spectralNorm_extends c

theorem spectral_sqrt [IsUltrametricDist K] [Algebra.IsAlgebraic K L]
    {a : L} {c : K} (h : a ^ 2 = algebraMap K L c) :
    spectralNorm K L a = ‖c‖ ^ (1 / 2 : ℝ) := by
  have h2 : spectralNorm K L a ^ 2 = ‖c‖ := by
    rw [← isPowMul_spectralNorm a one_le_two, h, spectralNorm_extends]
  rw [← h2, ← Real.sqrt_eq_rpow, Real.sqrt_sq (spectralNorm_nonneg a)]
```
Định lý thứ nhất là một bổ đề của Mathlib. Với định lý thứ hai, ta dùng quy tắc lũy thừa, `isPowMul_spectralNorm`: chuẩn phổ của $a^m$ là lũy thừa bậc $m$ của chuẩn phổ của $a$. Vậy $\lvert a \rvert^2 = \lvert c \rvert$, và ta lấy căn bậc hai. Quy tắc lũy thừa không cần một trường đầy đủ. Trong Mathlib, quy tắc tích cho hai phần tử là `spectralMulAlgNorm`, và ở đó $K$ phải đầy đủ, như trong @thm:lext-extension.
:::
