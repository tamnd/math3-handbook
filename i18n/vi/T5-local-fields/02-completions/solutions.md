---
title: "Lời giải"
source: content/T5-local-fields/02-completions/solutions.md
source_hash: "0b692f73"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcmp-opening
1. Đặt $y_4 = 1 + 4t + 6t^2 + 4t^3$. Hệ số của $t^4$ trong $y_4^2$ là $2 \cdot 4 \cdot 4 + 6 \cdot 6 = 68 = 5$ trong $\mathbb{F}_7$. Vậy $2s = -5 = 2$ và $s = 1$.
2. Bình phương của $(1 + t)^4$ là $(1 + t)^8 = (1 + t)(1 + t)^7 = (1 + t)(1 + t^7)$, vì phép lấy lũy thừa bậc bảy có tính cộng trong đặc số 7. Modulo $t^7$, đa thức này là $1 + t$. Các hệ số của $(1 + t)^4$ là $1, 4, 6, 4, 1$, rồi $0, 0$ cho tới $t^6$. Mỗi bước của quy tắc có đúng một nghiệm. Vậy đây là bảy hệ số đầu của $\sqrt{1 + t}$.
3. Ngay ở bước đầu tiên. Ẩn $s$ xuất hiện dưới dạng $2s$, và $2 = 0$ trong $\mathbb{F}_2$. Phương trình là $0 = c$, trong đó $c$ là hệ số của sai số. Với $1 + t$, phương trình là $0 = 1$, và nó vô nghiệm. Tổng quát, một bình phương trong $\mathbb{F}_2[[t]]$ chỉ chứa các lũy thừa chẵn của $t$.
:::

::: answer chk:lcmp-completion
1. Ta có $\lvert 50 \rvert = \frac{1}{25}$, và $\lvert x - 50 \rvert < \lvert 50 \rvert$. Vậy $\lvert x \rvert = \frac{1}{25}$.
2. Theo @prop:lcmp-invariants với $c = 9$, vành này đẳng cấu với $\mathbb{Z}_3/9\mathbb{Z}_3$. Nó có chín phần tử, là các lớp của $0, 1, \ldots, 8$.
3. Có. Gọi $L$ là bổ sung đầy đủ. Bao đóng của $\mathbb{Q}$ trong $L$ là $\mathbb{Q}_7$, theo @prop:lcmp-extension. Đa thức $x^2 - 2$ có hai nghiệm trong $\mathbb{Q}_7$, nên căn $\sqrt 2 \in L$ là một trong hai nghiệm đó. Do đó $\mathbb{Q}(\sqrt 2) \subseteq \mathbb{Q}_7$, và $\mathbb{Q}_7$ đầy đủ, nên nó đóng trong $L$. Nó chứa một trường con trù mật của $L$, nên $L = \mathbb{Q}_7$.
:::

::: answer chk:lcmp-series
1. Tổng là $\frac{1}{1 - 5} = -\frac14$, và các chữ số là $1, 1, 1, 1$.
2. Có. Lấy $a_0 = 1$, $a_1 = 2$ và mọi số hạng khác bằng 0. Tổng bằng 3. Công thức cho giá trị tuyệt đối của tổng đòi hỏi số hạng lớn nhất chỉ xuất hiện một lần.
3. Dùng @cor:lcmp-product với $a_n = b_n = x^n$. Tổng bên trong có $n + 1$ số hạng $x^n$, nên vế phải là $\sum_{n \geq 0} (n + 1)x^n$. Vế trái là $\frac{1}{(1 - x)^2}$ theo @eq:lcmp-geometric.
:::

::: answer chk:lcmp-expansion
1. Với $S = \{0, 1, 2, 3, 4\}$, chữ số đầu tiên là 3, và $x_1 = \frac15(-2 - 3) = -1$. Chữ số của $-1$ là 4, và phần tử tiếp theo lại là $\frac15(-1 - 4) = -1$. Vậy các chữ số là $3, 4, 4, 4, \ldots$ Với $S = \{-2, -1, 0, 1, 2\}$, các chữ số là $-2, 0, 0, \ldots$
2. Trong $S = \{1, 2, 3, 4, 5\}$, lớp 0 có đại diện là 5. Phần tử 5 là $1 \cdot 5 + 0$, và $0 = 5 + 4 \cdot 5 + 4 \cdot 5^2 + \cdots$ Vậy 5 có khai triển $1 \cdot 5 + 5 \cdot 5^2 + 4 \cdot 5^3 + 4 \cdot 5^4 + \cdots$ với $m = 1$. Nó có một khai triển khác với $m = 0$, đó là $5 + 5 \cdot 5 + 4 \cdot 5^2 + 4 \cdot 5^3 + \cdots$ Hai khai triển ứng với cùng một phần tử, và $x$ không xác định $m$.
3. $t^3 = t \cdot t^2 = t(P - 1) = -t + tP$. Các chữ số là $2t$, $t$ rồi 0.
:::

::: answer chk:lcmp-laurent
1. Tại 0: $\frac{1}{t(t - 1)} = -\frac1t \cdot \frac{1}{1 - t} = -\sum_{i \geq -1} t^i$. Tại vô cực, đặt $u = \frac1t$. Khi đó $\frac{1}{t^2(1 - u)} = \frac{u^2}{1 - u} = u^2 + u^3 + u^4 + \cdots$
2. Không. Dãy có vô hạn số hạng bằng 1, và khoảng cách giữa hai số 1 liên tiếp lần lượt là $1, 3, 5, 7, \ldots$ Trong một dãy tuần hoàn kể từ một vị trí nào đó, các khoảng cách này bị chặn. Theo @prop:lcmp-rational, chuỗi không thuộc $\mathbb{F}_2(t)$.
3. Trong $\mathbb{F}_3$, các hệ số là $1, -1, 1, -1, \ldots$ Vậy phần tử đó là $\frac{1}{1 + t}$.
:::

::: answer chk:lcmp-local-fields
1. Trường thứ nhất là compact địa phương, vì nó là $\mathbb{F}_5((\frac1t))$. Trường thứ hai là $\mathbb{Q}((t))$. Trường thặng dư $\mathbb{Q}$ của nó là vô hạn, nên nó không compact địa phương. Trường thứ ba không đầy đủ: nó trù mật trong $\mathbb{F}_5((t))$ và không bằng trường này. Vậy nó không compact địa phương.
2. Khi chọn $a \neq 0$ với $\lvert a \rvert \leq r$. Với giá trị tuyệt đối tầm thường và $r < 1$, không có $a$ nào như vậy.
3. $\lvert 50 \rvert_K = \frac{1}{25}$. Vì $t^3 - t = -t(1 - t^2)$ và $1 - t^2$ khả nghịch, $\lvert t^3 - t \rvert_K = \lvert t \rvert_K = \frac13$.
:::

::: answer chk:lcmp-units
1. $\frac{18}{25} = 3^2 \cdot \frac{2}{25} = (-3)^2 \cdot \frac{2}{25}$. Phần tử khả nghịch là như nhau trong hai trường hợp, vì số mũ là chẵn.
2. Chỉ số là $q - 1$, số phần tử của $k^\times$. Phép rút gọn $U_K \to k^\times$ là toàn ánh với hạt nhân $U_K^{(1)}$.
3. Nhóm con này đóng: mỗi tập mở $5^nU_K$ chứa đúng một phần tử của nó, và các tập này phủ $\mathbb{Q}_5^\times$. Nó không mở, vì nó không chứa $U_K^{(n)}$ nào.
:::

::: answer chk:lcmp-global
1. Đặt $a = \sqrt[3]{2}$. Khi đó $\lvert a \rvert^3 = \lvert 2 \rvert$, và $\lvert 2 \rvert$ sinh ra nhóm giá trị của $\mathbb{Q}$. Vậy lớp của $\lvert a \rvert$ có cấp 3 trong nhóm thương của hai nhóm giá trị, và $e$ chia hết cho 3. Cùng với $ef \leq 3$, ta được $e = 3$ và $f = 1$.
2. Nó không phải là một mở rộng hữu hạn của $\mathbb{Q}$, vì $t$ không đại số trên $\mathbb{Q}$. Nó có đặc số 0, nên nó không phải là một mở rộng của $\mathbb{F}_q(t)$. Bổ sung đầy đủ tại $t$ là $\mathbb{Q}((t))$, và trường thặng dư của trường này là vô hạn.
3. Giá trị tuyệt đối của $K$ cũng tầm thường. Cả hai nhóm giá trị là $\{1\}$, nên $e = 1$. Các trường thặng dư là $L$ và $K$, nên $f = n$.
:::

::: answer chk:lcmp-computing
1. Vì $7 \equiv 1 \pmod 3$, ta bắt đầu với $w = 1$. Với $n = 2$, ta được $1 \cdot (2 - 7) = -5 \equiv 4 \pmod 9$. Với $n = 4$, ta được $4(2 - 28) = -104 \equiv 58 \pmod{81}$. Kiểm tra: $7 \cdot 58 = 406 = 1 + 5 \cdot 81$. Các chữ số của 58 là $1, 1, 0, 2$.
2. Sáu vòng, vì $2^5 < 50 \leq 2^6$.
3. Bước 2 không tìm được $w$ nào, vì $uw \equiv 0$ với mọi $w$. Chương trình trả về một lỗi.
:::

## Bài tập

::: solution exr:lcmp-digits
Ta dùng quy tắc @eq:lcmp-digit-step. Với $x_0 = \frac17$, chữ số $s$ thỏa mãn $7s \equiv 1 \pmod 5$, nên $s = 3$ và $x_1 = \frac15\bigl(\frac17 - 3\bigr) = -\frac47$. Mọi phần tử tiếp theo có dạng $\frac a7$ với $a$ là một số nguyên, và chữ số là số $s$ có $7s \equiv a \pmod 5$. Các tử số và các chữ số là
$$ \begin{array}{c|cccccc} a & 1 & -4 & -5 & -1 & -3 & -2 \\ \hline s & 3 & 3 & 0 & 2 & 1 & 4 \end{array} $$
trong đó tử số tiếp theo là $\frac15(a - 7s)$. Sáu chữ số đầu của $\frac17$ là $3, 3, 0, 2, 1, 4$. Với $-1$, chữ số là 4, và lại có $\frac15(-1 - 4) = -1$. Vậy mọi chữ số đều là 4.
:::

::: solution exr:lcmp-series-coefficients
Các hệ số thỏa mãn $a_n = a_{n - 1} + a_{n - 3}$ trong $\mathbb{F}_2$, với $a_0 = 1$ và $a_n = 0$ khi $n < 0$. Vậy $a_1 = 1$, $a_2 = 1$, $a_3 = a_2 + a_0 = 0$, $a_4 = a_3 + a_1 = 1$, $a_5 = a_4 + a_2 = 0$. Sáu hệ số đầu là $1, 1, 1, 0, 1, 0$. Tiếp theo, $a_6 = a_5 + a_3 = 0$, $a_7 = a_6 + a_4 = 1$, $a_8 = a_7 + a_5 = 1$ và $a_9 = a_8 + a_6 = 1$. Ba hệ số $a_7, a_8, a_9$ bằng $a_0, a_1, a_2$, và ba hệ số xác định mọi hệ số sau. Vậy 7 là một chu kỳ. Chu kỳ nhỏ nhất là một ước của 7 và khác 1. Vậy chu kỳ là 7.
:::

::: solution exr:lcmp-residue-field
Đa thức $P$ không có nghiệm trong $\mathbb{F}_2$, nên nó bất khả quy. Theo @prop:lcmp-invariants, trường thặng dư là $\mathbb{F}_2[t]/(P)$, một trường có bốn phần tử. Các đa thức $0, 1, t, t + 1$ là một hệ đại diện. Phép chia cho $P$ cho $t^3 = (t + 1)P + 1$, vì $(t + 1)(t^2 + t + 1) = t^3 + 1$. Các chữ số của $t^3$ là $1, t + 1$ rồi 0. Theo @def:lcmp-normalized với $q = 4$, ta có $\lvert P \rvert_K = \frac14$.
:::

::: solution exr:lcmp-which-converge
Theo @prop:lcmp-series, ta chỉ cần xét các số hạng.

(a) Định giá của $\frac{3^n}{n^2}$ là $n - 2v_3(n)$, và $v_3(n) \leq \log_3 n$. Định giá này tiến tới vô cực, và chuỗi hội tụ.

(b) Ta chứng tỏ rằng $2^{3^n} = -1 + 3^{n + 1}u_n$ với $u_n$ là một số nguyên. Với $n = 0$, lấy $u_0 = 1$. Nếu điều này đúng với $n$ thì, với $h = 3^{n + 1}u_n$, lập phương là $(-1 + h)^3 = -1 + 3h - 3h^2 + h^3$, và $3h$, $3h^2$ và $h^3$ chia hết cho $3^{n + 2}$. Vậy các số hạng tiến tới 0, và chuỗi hội tụ.

(c) Giá trị tuyệt đối của $\frac{1}{n(n + 1)}$ ít nhất là 1, nên chuỗi phân kỳ. Trong $\mathbb{R}$, cùng chuỗi này hội tụ, với tổng 1.
:::

::: solution exr:lcmp-exponential
Theo công thức Legendre (@thm:cheb-legendre-formula), $v_p(n!) = \frac{n - s_p(n)}{p - 1}$, trong đó $s_p(n)$ là tổng các chữ số của $n$ trong cơ số $p$. Vậy với $n \geq 1$,
$$ v_p\Bigl( \frac{p^n}{n!} \Bigr) = n - \frac{n - s_p(n)}{p - 1} > n \cdot \frac{p - 2}{p - 1} . $$
Với $p$ lẻ, định giá này tiến tới vô cực, nên các số hạng tiến tới 0 và chuỗi hội tụ. Với $p = 2$, định giá là $s_2(n)$. Nó bằng 1 với mọi $n = 2^j$. Vậy các số hạng không tiến tới 0, và chuỗi phân kỳ.
:::

::: solution exr:lcmp-product
Giả sử $a_n \to 0$. Có $N$ với $\lvert a_n \rvert < 1$ khi $n > N$. Khi đó $\lvert 1 + a_n \rvert = 1$, nên $\lvert P_n \rvert = \lvert P_N \rvert$ với mọi $n \geq N$. Bây giờ $P_n - P_{n - 1} = P_{n - 1}a_n$ có giá trị tuyệt đối $\lvert P_N \rvert \lvert a_n \rvert$ khi $n > N$, và giá trị này tiến tới 0. Theo @prop:lcmp-series, chuỗi $P_0 + \sum_{n \geq 1} (P_n - P_{n - 1})$ hội tụ, và các tổng riêng của nó là các $P_n$. Giới hạn $P$ có $\lvert P \rvert = \lvert P_N \rvert \neq 0$.

Ngược lại, giả sử $P_n \to P \neq 0$. Khi đó $1 + a_n = \frac{P_n}{P_{n - 1}} \to \frac PP = 1$, và $a_n \to 0$.
:::

::: solution exr:lcmp-density
Ta cắt khai triển của $y$ sau chữ số của $2^{N - 1}$. Ta được một số hữu tỉ $y'$ với $\lvert y - y' \rvert_2 \leq 2^{-N}$. Chọn $M$ với $\frac{2^N}{3^M} < \varepsilon$. Khi $j$ chạy trên các số nguyên, các số $y' + \frac{2^Nj}{3^M}$ cách đều nhau trên đường thẳng thực, với khoảng cách nhỏ hơn $\varepsilon$. Vậy một trong các số đó, gọi là $r$, có $\lvert r - x \rvert < \varepsilon$. Vì 3 khả nghịch trong $\mathbb{Z}_2$, ta có $\lvert r - y' \rvert_2 \leq 2^{-N}$, và suy ra $\lvert r - y \rvert_2 \leq 2^{-N}$.

Với các số trong bài tập, ta lấy $y' = 0$ và $M = 4$. Với $j = 10$, ta được $r = \frac{80}{81}$. Khi đó $\lvert r - 1 \rvert = \frac{1}{81} < \frac{1}{10}$, và $\lvert r \rvert_2 = \frac{1}{16} \leq \frac18$.
:::

::: solution exr:lcmp-compact-subgroup
Hàm $\lvert x \rvert$ liên tục trên $H$, nên nó bị chặn trên tập compact này. Giả sử có $x \in H$ với $\lvert x \rvert \neq 1$. Khi đó $\lvert x \rvert > 1$ hoặc $\lvert x^{-1} \rvert > 1$, và $x^{-1} \in H$. Các lũy thừa của phần tử có giá trị tuyệt đối lớn hơn 1 thuộc $H$, và giá trị tuyệt đối của chúng không bị chặn. Đây là một mâu thuẫn. Vậy $\lvert x \rvert = 1$ với mọi $x \in H$, và $H \subseteq U_K$. Với một trường địa phương, chính $U_K$ là compact theo @prop:lcmp-units.
:::

::: solution exr:lcmp-index
Cho $S$ là một hệ đại diện với $0 \in S$. Nó có $q$ phần tử. Các tổng $s_0 + s_1\pi + \cdots + s_{n - 1}\pi^{n - 1}$ với $s_i \in S$ đại diện cho mỗi lớp modulo $\pi^n$ đúng một lần. Để thấy điều này, lấy $x \in \mathcal{O}_K$. Các chữ số trong @eq:lcmp-digit-step cho một tổng như vậy trong lớp của $x$, theo @eq:lcmp-digits. Phần 3 của @thm:lcmp-expansion, áp dụng trong $\hat K$, cho thấy các tổng khác nhau thuộc các lớp khác nhau. Vậy có $q^n$ lớp.

Cho $K$ là một trường địa phương và $x = \pi^nu$ với $n \geq 0$ và $u$ khả nghịch. Khi đó $x\mathcal{O}_K = \pi^n\mathcal{O}_K$, và chỉ số là $q^n = \lvert x \rvert_K^{-1}$.
:::

::: solution exr:lcmp-not-isomorphic
1. Cho $\zeta \in \mathbb{Q}_p$ là một căn của đơn vị. Khi đó $\lvert \zeta \rvert_p = 1$. Lớp của $\zeta$ modulo $p$ có cấp là một ước của $p - 1$, nên $\eta = \zeta^{p - 1}$ thuộc $U_K^{(1)}$ với $K = \mathbb{Q}_p$. Ta chứng tỏ rằng $\eta = 1$. Nếu không, một lũy thừa của $\eta$ có cấp là một số nguyên tố $r$. Ta viết lũy thừa đó thành $1 + h$ với $0 < \lvert h \rvert_p \leq \frac1p$. Khi đó
$$ 0 = (1 + h)^r - 1 = rh + \binom r2h^2 + \cdots + h^r . $$
Nếu $r \neq p$ thì số hạng đầu có giá trị tuyệt đối $\lvert h \rvert_p$, và mọi số hạng khác có giá trị tuyệt đối nhiều nhất là $\lvert h \rvert_p^2 < \lvert h \rvert_p$. Nếu $r = p$ thì số hạng đầu có giá trị tuyệt đối $\frac1p\lvert h \rvert_p$. Các số hạng ở giữa có thừa số $p$ trong hệ số nhị thức, nên giá trị tuyệt đối của chúng nhiều nhất là $\frac1p\lvert h \rvert_p^2$. Số hạng cuối có $\lvert h \rvert_p^p \leq p^{-(p - 1)}\lvert h \rvert_p < \frac1p\lvert h \rvert_p$, vì $p \geq 3$. Trong cả hai trường hợp, có đúng một số hạng lớn nhất, nên tổng khác 0. Đây là một mâu thuẫn.

2. Cho cả hai số nguyên tố đều lẻ, và giả sử hai trường đẳng cấu. Theo @prop:padl-roots-of-unity, các nghiệm của $x^{l - 1} = 1$ trong $\mathbb{Q}_l$ tạo thành một nhóm có $l - 1$ phần tử. Một nhóm con hữu hạn của nhóm nhân của một trường là nhóm xiclic. Vậy $\mathbb{Q}_l$, và do đó cả $\mathbb{Q}_p$, chứa một căn của đơn vị có cấp $l - 1$. Theo phần 1, $l - 1$ là một ước của $p - 1$. Tương tự, $p - 1$ là một ước của $l - 1$, nên $p = l$, mâu thuẫn.

Bây giờ, cho $p = 2$ và cho $l$ lẻ. Một đẳng cấu giữa hai trường sẽ cho một đẳng cấu từ $\mathbb{Q}_2^\times$ modulo các bình phương tới $\mathbb{Q}_l^\times$ modulo các bình phương. Theo @prop:padl-squares, hai nhóm này có 8 và 4 phần tử.
:::

::: solution exr:lcmp-infinite-algebraic
Giá trị tuyệt đối của $L$ không tầm thường và phi Archimedes, nên $L$ là một trường địa phương theo @thm:lcmp-locally-compact. Gọi $\Pi$ là một phần tử đơn trị hóa của $L$ và $\pi$ là một phần tử đơn trị hóa của $K$. Khi đó $\lvert \pi \rvert = \lvert \Pi \rvert^e$ với một số nguyên $e \geq 1$. Trường thặng dư $\ell$ của $L$ hữu hạn, nên nó có bậc hữu hạn $f$ trên $k$. Cho $x_1, \ldots, x_f \in \mathcal{O}_L$ đại diện cho một cơ sở của $\ell$ trên $k$, và cho $S$ là một hệ đại diện của $K$ với $0 \in S$. Khi đó các tổng $\sum_i s_ix_i$ với $s_i \in S$ tạo thành một hệ đại diện $S'$ của $L$, và $0 \in S'$.

Với $n \geq 0$, ta viết $n = me + j$ với $0 \leq j < e$, và đặt $\Pi_n = \pi^m\Pi^j$. Khi đó $\lvert \Pi_n \rvert = \lvert \Pi \rvert^n$. Lấy $z \in \mathcal{O}_L$. Như trong chứng minh của @thm:lcmp-expansion, ta tìm được $c_n \in S'$ với $z - \sum_{n < N} c_n\Pi_n \in \Pi^N\mathcal{O}_L$ với mọi $N$: ta chia hiệu này cho $\Pi_N$, và lớp của thương cho ta $c_N$ tiếp theo. Vậy $z = \sum c_n\Pi_n$. Ta viết $c_n = \sum_i s_{ni}x_i$. Theo @lem:lcmp-double-series, ta có thể đổi thứ tự, và
$$ z = \sum_{i = 1}^f \sum_{j = 0}^{e - 1} \Bigl( \sum_{m \geq 0} s_{me + j, \, i} \, \pi^m \Bigr) x_i\Pi^j . $$
Các chuỗi bên trong hội tụ trong $K$, vì $K$ đầy đủ. Vậy $ef$ phần tử $x_i\Pi^j$ sinh ra không gian vectơ $L$ trên $K$: với mỗi $z \in L$, có một $\pi^mz$ thuộc $\mathcal{O}_L$. Do đó $L$ là một mở rộng hữu hạn của $K$. Một mở rộng đại số vô hạn không phải là một mở rộng hữu hạn, nên nó không compact địa phương.
:::

::: solution exr:lcmp-transcendental
Giả sử $g(x) = 0$ với $g(Y) = \sum_{j = 0}^d c_jY^j$, trong đó $d \geq 1$ và $c_d \neq 0$. Sau khi nhân với một mẫu số chung, ta có thể giả sử $c_j \in k[t]$. Gọi $C$ là bậc lớn nhất của các $c_j$. Đặt $x_n = \sum_{i = 1}^n t^{i!}$, một đa thức bậc $n!$. Khi đó $g(x_n)$ là một đa thức theo $t$ có bậc nhiều nhất là $d \cdot n! + C$, hoặc nó bằng 0.

Mặt khác, $x - x_n$ chia hết cho $t^{(n + 1)!}$ trong $k[[t]]$. Hiệu $g(x) - g(x_n) = -g(x_n)$ chia hết cho $x - x_n$, nên $t^{(n + 1)!}$ chia hết $g(x_n)$. Với $n$ đủ lớn, ta có $(n + 1)! = (n + 1) \cdot n! > d \cdot n! + C$. Khi đó $g(x_n) = 0$. Vậy $g$ có vô hạn nghiệm khác nhau $x_n$ trong trường $k(t)$, và $g = 0$. Đây là một mâu thuẫn.

Cho $k$ hữu hạn hoặc đếm được. Khi đó $k(t)$ đếm được, và tập các đa thức trên $k(t)$ cũng vậy. Mỗi đa thức khác 0 trong số đó có hữu hạn nghiệm. Vậy tập các phần tử của $k((t))$ đại số trên $k(t)$ là đếm được. Nhưng $k((t))$ chứa một phần tử cho mỗi dãy các chữ số 0 và 1, và tập các dãy này không đếm được.
:::

::: solution exr:lcmp-no-subsequence
1. Chọn $x_1, x_2, \ldots \in \mathcal{O}_K$ thuộc các lớp thặng dư khác nhau. Khi đó $\lvert x_i - x_j \rvert = 1$ với $i \neq j$, nên không có dãy con nào là dãy Cauchy. Đặt $g(x) = n$ với $x \in x_n + \mathfrak{m}_K$, và $g(x) = 0$ với các $x \in \mathcal{O}_K$ khác. Các lớp modulo $\mathfrak{m}_K$ là mở, và $g$ là hằng số trên mỗi lớp. Vậy $g$ liên tục, và nó không bị chặn.

2. Tập các giá trị $\lvert x \rvert$ với $x \in \mathfrak{m}_K$ không có phần tử lớn nhất. Nếu có, chứng minh của @thm:lcmp-locally-compact cho thấy định giá là rời rạc. Gọi $s \leq 1$ là cận trên đúng của tập này. Chọn $x_n \in \mathfrak{m}_K$ với $0 < \lvert x_1 \rvert < \lvert x_2 \rvert < \cdots$ và $\lvert x_n \rvert \to s$. Với $i < j$, ta có $\lvert x_i - x_j \rvert = \lvert x_j \rvert \geq \lvert x_1 \rvert > 0$. Vậy không có dãy con nào là dãy Cauchy. Đặt $g(x) = \lvert x \rvert$ với $x \in \mathfrak{m}_K$ và $g(x) = 0$ với $\lvert x \rvert = 1$. Vì $\mathfrak{m}_K$ vừa mở vừa đóng, $g$ liên tục. Cận trên đúng của nó là $s$, và $s$ không phải là một giá trị của $g$.
:::

::: solution exr:lcmp-finite-index
1. Cho $H$ là một nhóm con có chỉ số hữu hạn $m$. Nhóm $K/H$ có $m$ phần tử, nên $mx \in H$ với mọi $x \in K$, tức là $mK \subseteq H$. Đặc số bằng 0, nên $m \neq 0$ trong trường $K$ và $mK = K$. Do đó $H = K$.

2. Với $n \geq 1$, gọi $H_n$ là tập các chuỗi $\sum a_it^i$ có $a_n = 0$. Nó là hạt nhân của đồng cấu $\sum a_it^i \mapsto a_n$ từ $\mathbb{F}_q((t))$ lên $\mathbb{F}_q$, nên nó có chỉ số $q$. Nó chứa nhóm con mở $t^{n + 1}\mathbb{F}_q[[t]]$. Vậy nó là một hợp các lớp kề của một nhóm con mở, và nó mở. Các nhóm $H_n$ khác nhau, vì $t^n \in H_m$ với $m \neq n$ và $t^n \notin H_n$.
:::

::: solution exr:lcmp-closed-subgroups
Cho $H$ là một nhóm con đóng của $\mathbb{Z}_p$, và lấy $h \in H$ và $a \in \mathbb{Z}_p$. Chọn các số nguyên $a_n \to a$. Khi đó $a_nh \in H$, vì $H$ là một nhóm. Ngoài ra, $a_nh \to ah$, và $H$ đóng, nên $ah \in H$. Do đó $H$ là một iđêan. Nếu $H \neq 0$, gọi $h \in H$ là một phần tử có định giá $n$ nhỏ nhất trong $H$. Khi đó $h = p^nu$ với $u$ khả nghịch, và $H = p^n\mathbb{Z}_p$. Vậy các nhóm con đóng là 0 và các nhóm $p^n\mathbb{Z}_p$ với $n \geq 0$. Tất cả các nhóm này đều đóng.

Trong $\mathbb{F}_p[[t]]$, tập $\mathbb{F}_p$ các hằng số là một nhóm con hữu hạn, nên nó đóng. Nó không phải là một iđêan, vì $t \cdot 1$ không phải là một hằng số. Các số nguyên trù mật trong $\mathbb{Z}_p$. Trong $\mathbb{F}_p[[t]]$, các bội của 1 chỉ là $p$ hằng số, và chứng minh dừng lại ở đó.
:::

::: solution exr:lcmp-rational-exponents
1. Cho $x, y \in K$ khác 0, với các số mũ nhỏ nhất $a = v(x)$ và $b = v(y)$. Hệ số của $t^s$ trong $xy$ là tổng các tích ứng với các cặp $(r, r')$ trong hai giá có $r + r' = s$. Khi đó $r \leq s - b$ và $r' \leq s - a$, nên chỉ có hữu hạn cặp. Tương tự, chỉ có hữu hạn cặp có $r + r' < B$, nên $xy \in K$. Các quy tắc của một vành giao hoán được chứng minh như với các đa thức. Tích của các số hạng thấp nhất khác 0, nên $v(xy) = v(x) + v(y)$, và $v(x + y) \geq \min(v(x), v(y))$.

*Tính đầy đủ.* Cho $(x_n)$ là một dãy Cauchy. Với mỗi cận $B$, các hệ số của mọi $t^r$ với $r < B$ là như nhau trong mọi $x_n$ có $n \geq N(B)$. Gọi $a_r$ là hệ số cuối cùng của $t^r$. Ở dưới $B$, tổng $x = \sum a_rt^r$ trùng với $x_{N(B)}$, nên $x \in K$, và $x_n \to x$.

*Trường.* Cho $x \neq 0$. Khi đó $x = at^r(1 - h)$ với $a \in k^\times$ và $\lvert h \rvert < 1$. Chuỗi $\sum h^n$ hội tụ, vì $K$ đầy đủ, và tổng của nó là $(1 - h)^{-1}$. Vậy $x$ có một nghịch đảo.

Nhóm giá trị là tập các $c^{-r}$ với $r \in \mathbb{Q}$, và nó trù mật. Các phần tử có $v(x) \geq 0$ tạo thành $\mathcal{O}_K$, và $x \mapsto a_0$ là một đồng cấu từ $\mathcal{O}_K$ lên $k$ với hạt nhân $\mathfrak{m}_K$.

2. Lấy $x = \sum_{n \geq 1} t^{n + 1/n}$. Các số mũ tiến tới vô cực. Mẫu số của $n + \frac1n$ là $n$, còn mọi số mũ trong $k((t^{1/m}))$ có mẫu số là ước của $m$.

3. Gọi $A$ và $B$ là hai giá. Giả sử có vô hạn cặp khác nhau $(a_i, b_i)$ trong $A \times B$ có cùng tổng $s$. Khi đó các $a_i$ khác nhau. Tập các $a_i$ có một phần tử nhỏ nhất, phần còn lại của tập cũng có một phần tử nhỏ nhất, và cứ như thế. Vậy ta có thể chọn vô hạn cặp trong số đó và đánh số chúng sao cho $a_1 < a_2 < \cdots$ Khi đó các $b_i = s - a_i$ giảm ngặt, và tập các $b_i$ không có phần tử nhỏ nhất. Đây là một mâu thuẫn. Vậy mỗi hệ số của tích là một tổng hữu hạn.

Giá của tích nằm trong $A + B$. Nếu tập này không sắp tốt thì có một dãy giảm ngặt $a_i + b_i$. Dãy $(a_i)$ có một dãy con với $a_{i_1} \leq a_{i_2} \leq \cdots$: lấy một chỉ số có giá trị nhỏ nhất, rồi một chỉ số có giá trị nhỏ nhất trong số các chỉ số sau đó, và cứ như thế. Dọc theo dãy con này, các $b_i$ giảm ngặt, mâu thuẫn.

4. Các số mũ $-\frac{1}{p^n}$ tăng dần tới 0, nên giá là sắp tốt. Nó có vô hạn phần tử nhỏ hơn 0, nên $y \notin K$. Với $N \geq 1$, đặt $y = y_N + z_N$, trong đó $y_N$ là tổng các số hạng có $n \leq N$. Khi đó $y^p = y_N^p + z_N^p$ trong đặc số $p$, và $y_N^p = \sum_{n = 1}^N t^{-1/p^{n - 1}}$. Các số mũ trong $z_N$ ít nhất là $-\frac{1}{p^{N + 1}}$, nên các số mũ trong $z_N^p$ ít nhất là $-\frac{1}{p^N}$. Vậy với mỗi số mũ $s < 0$, bằng cách lấy $N$ đủ lớn, ta thấy hệ số của $t^s$ trong $y^p$ bằng hệ số trong $\frac1t + y$. Với $s \geq 0$, cả hai hệ số bằng 0, vì mọi số mũ trong $y$ và trong $y^p$ đều âm. Do đó $y^p = \frac1t + y$.
:::

::: solution exr:lcmp-thousand-digits
Chương trình `Inverse` của @sec:lcmp-computing cần 10 vòng. Phép thử `TestThousandDigits` trong `examples/T5/completion` kiểm tra các giá trị này và các tích.

| | các chữ số 0 đến 9 | các chữ số 995 đến 999 | số chữ số bằng 0 |
| --- | --- | --- | --- |
| $\frac1x$ trong $\mathbb{Z}_7$ | 1, 6, 0, 6, 6, 0, 5, 2, 4, 0 | 6, 5, 6, 5, 5 | 135 |
| $\frac1y$ trong $\mathbb{F}_7[[t]]$ | 1, 6, 1, 6, 0, 1, 5, 3, 4, 1 | 0, 3, 4, 0, 4 | 142 |

Khác biệt đầu tiên là ở vị trí 2. Cả hai nghịch đảo bắt đầu bằng $1 - \pi + \pi^2$ modulo $\pi^3$. Với $\pi = t$, đó là $1 + 6t + t^2$. Với $\pi = 7$, đó là $1 + 6 \cdot 7$, vì $-7 + 49 = 6 \cdot 7$. Nếu mọi chữ số có khả năng xuất hiện như nhau, ta dự đoán có khoảng $\frac{1000}{7} \approx 143$ chữ số 0. Cả hai số đếm đều gần số này.
:::

::: solution exr:lcmp-lean
Mathlib có khẳng định này cho các tổng theo thứ tự bất kỳ, `NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero`. Nó đòi hỏi các số hạng tiến tới 0 theo bộ lọc `cofinite`: với mỗi lân cận của 0, chỉ có hữu hạn số hạng nằm ngoài lân cận đó. Trên $\mathbb{N}$, bộ lọc này là `atTop`. Nhờ cơ chế thể hiện (instance), Lean tự tìm ra rằng nhóm cộng của $K$ là phi Archimedes và đầy đủ. Một họ khả tổng có một tổng, và các tổng riêng trên `Finset.range n` tiến tới tổng đó.

```lean
import Mathlib

open Filter Topology

example {K : Type*} [NormedField K] [IsUltrametricDist K] [CompleteSpace K]
    (a : ℕ → K) (h : Tendsto a atTop (𝓝 0)) :
    ∃ s, Tendsto (fun n => ∑ i ∈ Finset.range n, a i) atTop (𝓝 s) := by
  have hs : Summable a := by
    apply NonarchimedeanAddGroup.summable_of_tendsto_cofinite_zero
    rwa [Nat.cofinite_eq_atTop]
  exact ⟨∑' i, a i, hs.hasSum.tendsto_sum_nat⟩
```
:::
