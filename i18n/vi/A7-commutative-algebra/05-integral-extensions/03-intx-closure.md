---
title: "Bao đóng nguyên"
source: content/A7-commutative-algebra/05-integral-extensions/03-intx-closure.md
source_hash: "6efede4c"
translator: agent
reviewed_by: ""
---

Theo @prop:intx-tower, các phần tử nguyên của $B$ tạo thành một vành. Vành này là đối tượng chính của chương.

::: definition def:intx-closure (Bao đóng nguyên)
Cho $A \subseteq B$. **Bao đóng nguyên** của $A$ trong $B$ là vành con gồm các phần tử của $B$ nguyên trên $A$. Vành $A$ là đóng nguyên trong $B$ khi bao đóng nguyên của nó trong $B$ chính là $A$. Với một miền nguyên $A$ có trường các thương $K$, bao đóng nguyên của $A$ có nghĩa là bao đóng nguyên $\overline{A}$ của nó trong $K$.
:::

::: lean def:intx-closure
:::

::: definition def:intx-normal (Miền đóng nguyên)
Một miền nguyên $A$ là một **miền đóng nguyên** khi nó đóng nguyên trong trường các thương của nó, tức là khi $\overline{A} = A$. Một tên gọi khác là miền chuẩn tắc.
:::

::: lean def:intx-normal
:::

Bao đóng nguyên $C$ của $A$ trong $B$ là đóng nguyên trong $B$. Thật vậy, một phần tử của $B$ nguyên trên $C$ thì nguyên trên $A$ theo phần 4 của @prop:intx-tower, nên nó nằm trong $C$. Với một trường số $K$, bao đóng nguyên của $\mathbb{Z}$ trong $K$ là vành các số nguyên của $K$ mà Dedekind đã chọn (@sec:intx-opening), ký hiệu là $\mathcal{O}_K$.

## Miền phân tích duy nhất

::: proposition prop:intx-ufd-normal (Một miền phân tích duy nhất là đóng nguyên)
Mọi miền phân tích duy nhất đều là một miền đóng nguyên.
:::

::: proof
Cho $A$ là một miền phân tích duy nhất có trường các thương $K$. Cho $x \in K$ nguyên trên $A$, với một phương trình @eq:intx-integral-equation. Viết $x = a/b$ với $a, b \in A$, $b \neq 0$, và không có phần tử nguyên tố nào chia hết cả hai. Nhân phương trình với $b^n$ ta được
$$ a^n = -b\,(a_1 a^{n-1} + a_2 a^{n-2} b + \dots + a_n b^{n-1}) . $$
Nếu $b$ không khả nghịch, thì có một phần tử nguyên tố $p$ chia hết $b$, do đó chia hết $a^n$, do đó chia hết $a$. Điều này mâu thuẫn với cách chọn $a$ và $b$. Vậy $b$ khả nghịch và $x \in A$.
:::

::: lean prop:intx-ufd-normal
:::

Vậy $\mathbb{Z}$, $k[x_1, \dots, x_n]$ và $\mathbb{Z}[i]$ là đóng nguyên. Đặc biệt, một số hữu tỉ nguyên trên $\mathbb{Z}$ là một số nguyên, và $\tfrac12$ không nguyên. Vành $k[x^2, x^3]$ không đóng nguyên, vì $x = x^3/x^2$ nằm trong trường các thương của nó và là nghiệm của $T^2 - x^2$ (@exr:intx-cusp).

Trên một miền đóng nguyên, đa thức tối tiểu của một phần tử nguyên có các hệ số nằm trong miền đó. Đây là công cụ cho mọi phép tính cụ thể.

::: lemma lem:intx-minpoly (Đa thức tối tiểu của phần tử nguyên)
Cho $A$ là một miền đóng nguyên có trường các thương $K$, cho $L$ là một trường chứa $K$, và cho $b \in L$ nguyên trên $A$. Khi đó $b$ đại số trên $K$, và đa thức tối tiểu $m_b$ của nó trên $K$ nằm trong $A[x]$.
:::

::: proof
Cho $f \in A[x]$ monic với $f(b) = 0$. Vậy $b$ đại số trên $K$, và $m_b$ chia hết $f$ trong $K[x]$ theo A5, @def:fext-minimal-polynomial. Trong một trường phân rã $M$ của $m_b$ trên $L$, viết $m_b = (x - b_1) \cdots (x - b_r)$. Mỗi $b_j$ là một nghiệm của $f$, nên nó nguyên trên $A$. Các hệ số của $m_b$, sai khác dấu, là các đa thức đối xứng sơ cấp của $b_1, \dots, b_r$. Theo phần 3 của @prop:intx-tower, chúng nguyên trên $A$. Chúng nằm trong $K$, nên chúng nằm trong $A$.
:::

::: lean lem:intx-minpoly
:::

## Trường bậc hai

Cho $d \neq 0, 1$ là một số nguyên không có nhân tử bình phương. Mọi phần tử của $\mathbb{Q}(\sqrt d)$ có dạng $x = r + s\sqrt d$ với $r$ và $s$ hữu tỉ. Số liên hợp của nó là $\bar x = r - s\sqrt d$, còn vết và chuẩn của nó là
$$ t = x + \bar x = 2r , \qquad n = x\bar x = r^2 - ds^2 . $$ {#eq:intx-trace-norm}
Vậy $x$ là nghiệm của $X^2 - tX + n$. Với $s \neq 0$, đây là đa thức tối tiểu của nó trên $\mathbb{Q}$. Cho đến hết chứng minh của @prop:intx-quadratic, chữ $n$ chỉ chuẩn này, không chỉ một bậc.

::: proposition prop:intx-quadratic (Số nguyên của trường bậc hai)
Cho $d \neq 0, 1$ không có nhân tử bình phương. Bao đóng nguyên của $\mathbb{Z}$ trong $\mathbb{Q}(\sqrt d)$ là
$$ \mathcal{O} = \begin{cases} \mathbb{Z}[\sqrt d] & \text{nếu } d \equiv 2, 3 \pmod 4, \\ \mathbb{Z}\bigl[\tfrac{1 + \sqrt d}{2}\bigr] & \text{nếu } d \equiv 1 \pmod 4. \end{cases} $$ {#eq:intx-quadratic}
:::

::: proof
Trường hợp $d \equiv 0 \pmod 4$ không xảy ra, vì $d$ không có nhân tử bình phương. Với $d \equiv 1 \pmod 4$, số $(1 + \sqrt d)/2$ có $t = 1$ và $n = (1 - d)/4$, nên nó là nghiệm của đa thức monic hệ số nguyên $X^2 - X + (1 - d)/4$. Số $\sqrt d$ là nghiệm của $X^2 - d$. Vậy vành ở vế phải của @eq:intx-quadratic là nguyên, theo phần 3 của @prop:intx-tower.

Ngược lại, cho $x = r + s\sqrt d$ nguyên trên $\mathbb{Z}$. Nếu $s = 0$, thì $x$ là một số hữu tỉ nguyên trên $\mathbb{Z}$, nên $x \in \mathbb{Z}$ theo @prop:intx-ufd-normal. Nếu $s \neq 0$, @lem:intx-minpoly cho $t, n \in \mathbb{Z}$. Đặt $w = 2s$, khi đó $4n = t^2 - dw^2$ và $dw^2 \in \mathbb{Z}$. Viết $w = u/v$ dưới dạng tối giản với $v > 0$. Khi đó $v^2$ chia hết $du^2$, nên $v^2$ chia hết $d$, và $v = 1$ vì $d$ không có nhân tử bình phương. Vậy $t, w \in \mathbb{Z}$ với
$$ t^2 \equiv d w^2 \pmod 4 . $$
Các số chính phương đồng dư với $0$ hoặc $1$ modulo $4$. Nếu $d \equiv 2, 3 \pmod 4$ và $w$ lẻ, thì $t^2 \equiv d$ là không thể. Vậy $w$ chẵn, kéo theo $t$ chẵn, và $x = t/2 + (w/2)\sqrt d \in \mathbb{Z}[\sqrt d]$. Nếu $d \equiv 1 \pmod 4$, thì $t^2 \equiv w^2$, nên $t \equiv w \pmod 2$, và
$$ x = \frac{t + w\sqrt d}{2} = \frac{t - w}{2} + w \cdot \frac{1 + \sqrt d}{2} \in \mathbb{Z}\Bigl[\frac{1 + \sqrt d}{2}\Bigr] . $$
:::

::: lean prop:intx-quadratic
:::

Với $d = -1$ và $d = -5$, vành các số nguyên là $\mathbb{Z}[i]$ và $\mathbb{Z}[\sqrt{-5}]$. Với $d = -3$, nó là $\mathbb{Z}[\omega]$, như trong @sec:intx-opening, và với $d = 5$, nó là $\mathbb{Z}[(1 + \sqrt 5)/2]$, nên $\mathbb{Z}[\sqrt 5]$ không đóng nguyên (@fig:intx-quadratic).

::: figure fig:intx-quadratic {fig=a7-intx-quadratic width=0.95}
Vành các số nguyên của $\mathbb{Q}(\sqrt{-1})$, $\mathbb{Q}(\sqrt{-3})$, $\mathbb{Q}(\sqrt{-5})$ và $\mathbb{Q}(\sqrt 2)$. Ba vành đầu được vẽ trong mặt phẳng phức. Với $\mathbb{Q}(\sqrt 2)$, điểm $a + b\sqrt 2$ được vẽ tại $(a, b)$. Với $d = -3$, các chấm rỗng là các số nguyên nằm ngoài $\mathbb{Z}[\sqrt{-3}]$.
:::

Chứng minh trên trở thành một phép kiểm tra: phần tử $x$ nguyên đúng khi vết và chuẩn của nó là các số nguyên. Với $s = 0$, phép kiểm tra cũng đúng, vì khi đó $t = 2x$ và $n = x^2$, và một số hữu tỉ $x$ với $x^2 \in \mathbb{Z}$ là một số nguyên.

::: algorithm alg:intx-quadratic (Số $(a + b\sqrt d)/c$ có nguyên trên $\mathbb{Z}$ không?)
Đầu vào: các số nguyên $a, b, c, d$ với $c > 0$ và $d$ không chính phương. Đầu ra: vết $t$ và chuẩn $n$ của $x = (a + b\sqrt d)/c$, và câu trả lời $x$ có nguyên trên $\mathbb{Z}$ hay không.

```go file=examples/A7/integral/integral.go region=quadratic
t = Trace(x) // the sum of x and its conjugate
n = Norm(x)  // the product of x and its conjugate
// x is a root of the monic X^2 - tX + n, and x is integral exactly when t and n are integers
return t, n, t.IsInt() && n.IsInt()
```
:::

Các bài kiểm thử trong `examples/A7/integral` tìm ra $t = n = 1$ cho $\omega$, chuẩn $\tfrac34$ cho $\sqrt{-3}/2$, và chuẩn $\tfrac32$ cho $(1 + \sqrt{-5})/2$. Chúng cũng chạy phép kiểm tra trên mọi số $(a + b\sqrt d)/c$ với $c \le 6$ và $\lvert a \rvert, \lvert b \rvert \le 12$, cho mười lăm giá trị của $d$, rồi so sánh câu trả lời với @eq:intx-quadratic.

## Bao đóng nguyên có tính địa phương

::: proposition prop:intx-normal-local (Bao đóng nguyên và địa phương hóa)
1. Cho $A \subseteq B$, cho $C$ là bao đóng nguyên của $A$ trong $B$, và cho $S \subseteq A$ là một tập nhân. Khi đó $S^{-1}C$ là bao đóng nguyên của $S^{-1}A$ trong $S^{-1}B$.
2. Với một miền nguyên $A$, các điều sau tương đương: $A$ đóng nguyên; $A_{\mathfrak{p}}$ đóng nguyên với mọi iđêan nguyên tố $\mathfrak{p}$; $A_{\mathfrak{m}}$ đóng nguyên với mọi iđêan tối đại $\mathfrak{m}$.
:::

::: proof
1. Phép địa phương hóa biến ánh xạ đơn ánh thành ánh xạ đơn ánh (A6, @prop:injf-localization-exact), nên $S^{-1}A \subseteq S^{-1}C \subseteq S^{-1}B$. Cho $c \in C$ thỏa @eq:intx-integral-equation và $s \in S$. Chia cho $s^n$ ta được
$$ \Bigl(\frac cs\Bigr)^n + \frac{a_1}{s}\Bigl(\frac cs\Bigr)^{n-1} + \dots + \frac{a_n}{s^n} = 0 , $$
nên $c/s$ nguyên trên $S^{-1}A$. Ngược lại, cho $b/s \in S^{-1}B$ nguyên trên $S^{-1}A$, với một phương trình mà các hệ số có mẫu số $s_1, \dots, s_n$. Nhân phương trình với $(st)^n$, trong đó $t = s_1 \cdots s_n$. Ta được $(tb)^n + \alpha_1 (tb)^{n-1} + \dots + \alpha_n = 0$ trong $S^{-1}B$ với $\alpha_i \in A$. Vậy có $u \in S$ triệt tiêu vế trái trong $B$, theo @eq:lclz-equivalence. Nhân với $u^{n-1}$ cho thấy $utb$ là nghiệm của $X^n + u\alpha_1 X^{n-1} + \dots + u^n \alpha_n$. Vậy $utb \in C$, và $b/s = utb/(uts) \in S^{-1}C$.
2. Cho $K$ là trường các thương của $A$ và $C$ là bao đóng nguyên của $A$ trong $K$. Với một iđêan nguyên tố $\mathfrak{p}$ và $S = A \setminus \mathfrak{p}$, ta có $S^{-1}K = K$, nên theo phần 1, bao đóng nguyên của $A_{\mathfrak{p}}$ là $C_{\mathfrak{p}}$. Nếu $C = A$, thì $C_{\mathfrak{p}} = A_{\mathfrak{p}}$ với mọi $\mathfrak{p}$. Điều kiện thứ hai kéo theo điều kiện thứ ba. Nếu $C_{\mathfrak{m}} = A_{\mathfrak{m}}$ với mọi $\mathfrak{m}$ tối đại, thì $A$-môđun $C/A$ có $(C/A)_{\mathfrak{m}} = C_{\mathfrak{m}}/A_{\mathfrak{m}} = 0$, nên $C/A = 0$ theo @prop:lclz-exact-local.
:::

::: lean prop:intx-normal-local
:::

Vậy trong lớp các miền nguyên, tính đóng nguyên là một tính chất địa phương (@def:lclz-local-property), như Chương 2 đã báo trước. Vành phải là miền nguyên ngay từ đầu: các vành địa phương của $k \times k$ là các trường, nhưng $k \times k$ không phải là miền nguyên. Chương 10 dùng điều này để đưa các câu hỏi về vành các số nguyên về các vành địa phương.

::: check chk:intx-closure
1. Số $(3 + \sqrt{-7})/2$ có nguyên trên $\mathbb{Z}$ không? Số $(1 + \sqrt{-7})/4$ thì sao?
2. Vành nào trong các vành $\mathbb{Z}[\sqrt 3]$, $\mathbb{Z}[\sqrt{13}]$ và $\mathbb{Z}[\sqrt{-6}]$ là đóng nguyên?
3. Chứng minh rằng $\mathbb{Z}_{(2)}[\sqrt{-3}]$ không đóng nguyên, còn $\mathbb{Z}_{(3)}[\sqrt{-3}]$ thì đóng nguyên. Dùng phần 1 của @prop:intx-normal-local.
:::
