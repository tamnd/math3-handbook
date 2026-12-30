---
title: "Phần tử sinh, hệ thức và một cơ sở"
source: content/A18-noncommutative-rings/01-weyl-algebra/02-weya-basis.md
source_hash: "a93bbd2c"
translator: agent
reviewed_by: ""
---

Trong A6, vành $A_1(k)$ nằm bên trong các tự đồng cấu của $k[x]$. Ở đây ta định nghĩa đại số Weyl bằng phần tử sinh và hệ thức. Định nghĩa đó dùng được với $n$ biến và trên mọi trường. Sau đó ta chứng minh rằng các đơn thức ở thứ tự chuẩn lập thành một cơ sở, và ta so sánh vành mới với vành các toán tử.

## Định nghĩa

Với hai phần tử $a, b$ của một vành, hoán tử là $[a,b] = ab - ba$. Nó song tuyến tính, $[b,a] = -[a,b]$, và với ba phần tử nó tuân theo hai quy tắc tích

$$
[a, bc] = [a, b]\, c + b\, [a, c], \qquad [ab, c] = a\, [b, c] + [a, c]\, b .
$$ {#eq:weya-leibniz}

Để kiểm tra quy tắc thứ nhất, hãy khai triển hai vế: mỗi vế bằng $abc - bca$. Quy tắc thứ hai được kiểm tra theo cùng cách. Vậy với $a$ cố định, ánh xạ $b \mapsto [a, b]$ thỏa mãn quy tắc tích. Dưới đây, $\delta_{ij}$ bằng $1$ khi $i = j$ và bằng $0$ trong các trường hợp khác.

::: definition def:weya-weyl-algebra (Đại số Weyl $n$ biến) {lean="none: Mathlib has no Weyl algebra by generators and relations; Polynomial.derivative gives the one-variable operator"}
Cho $k$ là một trường và $n \geq 1$. Ta gọi **đại số Weyl n biến** $A_n(k)$ là thương của [[free-algebra|đại số tự do]] $k\langle x_1, \dots, x_n, \partial_1, \dots, \partial_n \rangle$ theo iđêan hai phía sinh bởi các phần tử

$$
x_i x_j - x_j x_i, \qquad \partial_i \partial_j - \partial_j \partial_i, \qquad \partial_i x_j - x_j \partial_i - \delta_{ij}
$$

với mọi $i, j$ từ $1$ đến $n$. Ta cũng dùng các tên $x_i$ và $\partial_i$ cho các lớp của chúng trong $A_n(k)$. Ta đặt $A_0(k) = k$, và viết $A_n$ khi trường đã rõ.
:::

Vậy trong $A_n(k)$, các $x_i$ giao hoán với nhau, các $\partial_i$ giao hoán với nhau, và

$$
[\partial_i, x_j] = \delta_{ij} .
$$ {#eq:weya-relations}

Định nghĩa cho các ánh xạ đi ra từ $A_n(k)$. Cho $R$ là một $k$-đại số có các phần tử $X_1, \dots, X_n, D_1, \dots, D_n$ thỏa mãn cùng các hệ thức. Đại số tự do trên $2n$ chữ là đại số tensor của $k^{2n}$, nên theo @thm:talg-universal có một đồng cấu $k$-đại số từ nó vào $R$ biến $x_i$ thành $X_i$ và $\partial_i$ thành $D_i$. Đồng cấu này biến mỗi hệ thức thành $0$, nên nó triệt tiêu trên iđêan, và theo @prop:rquo-universal nó phân tích qua $A_n(k)$. Điều này cho một đồng cấu duy nhất $A_n(k) \to R$ với $x_i \mapsto X_i$ và $\partial_i \mapsto D_i$. Trong chương này ta dùng tính chất đó nhiều lần.

## Thứ tự chuẩn

Với một đa chỉ số $a = (a_1, \dots, a_n)$ gồm các số nguyên $a_i \geq 0$, ta viết $x^a = x_1^{a_1} \cdots x_n^{a_n}$, $\partial^b = \partial_1^{b_1} \cdots \partial_n^{b_n}$, $\lvert a \rvert = a_1 + \dots + a_n$, $a! = a_1! \cdots a_n!$, và $e_i$ cho đa chỉ số có $1$ ở vị trí $i$ và $0$ ở mọi vị trí khác. Đơn thức $x^a \partial^b$ có mọi chữ $x$ của nó ở bên trái. Một đa thức $f$ của $n$ biến cho phần tử $f(x)$ của $A_n(k)$, vì các $x_i$ giao hoán. Cũng vậy, một đa thức $g$ cho phần tử $g(\partial)$.

::: lemma lem:weya-span (Các đơn thức ở thứ tự chuẩn sinh ra đại số) {lean="none: Mathlib has no Weyl algebra; the spanning argument rewrites words"}
Với mọi trường $k$, các đơn thức $x^a \partial^b$ sinh ra $A_n(k)$ như một không gian vectơ trên $k$.
:::

::: proof
Các từ theo các chữ $x_i, \partial_j$ sinh ra đại số tự do, nên các lớp của chúng sinh ra $A_n(k)$. Với một từ $w$, gọi $\ell(w)$ là độ dài của nó và $t(w)$ là số cặp chữ trong đó một $\partial_j$ nào đó đứng bên trái một $x_i$ nào đó. Ta chứng minh bằng quy nạp theo cặp $(\ell(w), t(w))$, sắp thứ tự trước hết theo $\ell$ rồi theo $t$, rằng $w$ là một tổ hợp của các đơn thức ở thứ tự chuẩn. Nếu $t(w) = 0$, từ đó có mọi $x_i$ ở bên trái. Các $x_i$ giao hoán và các $\partial_j$ giao hoán, nên ta sắp xếp được chúng, và $w = x^a \partial^b$. Nếu $t(w) > 0$, từ đó chứa hai chữ kề nhau $\partial_j x_i$. Theo @eq:weya-relations, ta thay chúng bằng $x_i \partial_j + \delta_{ij}$. Điều này viết $w$ thành $w' + \delta_{ij} w''$, trong đó $w'$ có cùng độ dài và có số cặp ít hơn của $w$ đúng một, còn $w''$ ngắn hơn. Theo giả thiết quy nạp, cả hai là tổ hợp của các đơn thức ở thứ tự chuẩn.
:::

Các quy tắc của bổ đề tiếp theo đúng trong mọi đặc số. Chúng nói rằng việc lấy móc với $\partial_i$ hay với $x_i$ tác động lên một dạng chuẩn như một đạo hàm riêng theo các hệ số và các số mũ của nó.

::: lemma lem:weya-brackets (Móc với các phần tử sinh) {lean="none: Mathlib has no Weyl algebra; Derivation would hold the map b to [a, b]"}
Cho $k$ là một trường bất kỳ, và cho $P = \sum c_{ab}\, x^a \partial^b$ là một tổng hữu hạn trong $A_n(k)$. Khi đó

$$
[\partial_i, P] = \sum c_{ab}\, a_i\, x^{a - e_i} \partial^b, \qquad [P, x_i] = \sum c_{ab}\, b_i\, x^a \partial^{b - e_i},
$$

trong đó một số hạng với $a_i = 0$, hay với $b_i = 0$, được hiểu là $0$. Nói riêng, $[\partial_i, f(x)] = \frac{\partial f}{\partial x_i}(x)$ với mọi đa thức $f$.
:::

::: proof
Cả hai ánh xạ đều tuyến tính, nên chỉ cần xét một đơn thức. Theo @eq:weya-leibniz, ánh xạ $D = [\partial_i, \cdot\,]$ tuân theo $D(uv) = D(u) v + u D(v)$. Nó biến $x_i$ thành $1$, $x_j$ thành $0$ với $j \neq i$, và mọi $\partial_j$ thành $0$. Quy nạp theo $m$ cho $D(x_i^m) = m x_i^{m-1}$, vì $D(x_i^{m+1}) = D(x_i^m) x_i + x_i^m$. Khi đó quy tắc tích cho $D(x^a) = a_i x^{a - e_i}$ và $D(x^a \partial^b) = D(x^a) \partial^b + x^a D(\partial^b) = a_i x^{a - e_i} \partial^b$. Công thức thứ hai có được bằng cùng lập luận cho ánh xạ $u \mapsto [u, x_i]$; ánh xạ này tuân theo quy tắc thứ hai của @eq:weya-leibniz, biến $\partial_i$ thành $1$ và biến các phần tử sinh khác thành $0$.
:::

## Định lý về cơ sở

Các đơn thức sinh ra đại số theo @lem:weya-span, nên ta phải chỉ ra rằng chúng độc lập. Tác động lên $k[x]$ không cho thấy điều này trong đặc số $p$, theo @prop:weya-operators dưới đây, nên ta dùng một không gian lớn hơn.

::: proposition prop:weya-basis (Cơ sở của đại số Weyl) {lean="none: Mathlib has no Weyl algebra by generators and relations"}
Với mọi trường $k$ và mọi $n \geq 1$, các đơn thức $x^a \partial^b$, trong đó $a$ và $b$ chạy qua mọi đa chỉ số, lập thành một cơ sở của $A_n(k)$ trên $k$.
:::

::: proof
Theo @lem:weya-span, các đơn thức sinh ra đại số, nên ta chứng minh rằng chúng độc lập. Cho $V = k[x_1, \dots, x_n, y_1, \dots, y_n]$, một vành đa thức $2n$ biến. Trên $V$, gọi $X_i$ là phép nhân với $x_i$, và đặt $D_i = \frac{\partial}{\partial x_i} + y_i$, tức là đạo hàm theo $x_i$ cộng với phép nhân với $y_i$. Đây là các ánh xạ $k$-tuyến tính của $V$.

Ta kiểm tra các hệ thức. Các $X_i$ giao hoán. Phép nhân với $y_j$ giao hoán với $\frac{\partial}{\partial x_i}$, vì $y_j$ là một hằng số đối với đạo hàm đó. Vậy $D_i D_j$ khai triển thành bốn số hạng đối xứng theo $i$ và $j$, và $D_i D_j = D_j D_i$. Cuối cùng, $[D_i, X_j] = [\frac{\partial}{\partial x_i}, x_j] + [y_i, x_j] = \delta_{ij} + 0$ theo quy tắc tích. Vậy có một đồng cấu $\rho \colon A_n(k) \to \operatorname{End}_k(V)$ với $\rho(x_i) = X_i$ và $\rho(\partial_i) = D_i$.

Bây giờ áp dụng $\rho(x^a \partial^b)$ vào đa thức $1$. Với một đa thức $h(y)$ chỉ theo các biến $y$, ta có $D_i h = y_i h$, vì $h$ có đạo hàm $0$ theo $x_i$. Vậy $\rho(\partial^b)(1) = y^b$ và $\rho(x^a \partial^b)(1) = x^a y^b$. Giả sử $\sum c_{ab}\, x^a \partial^b = 0$ trong $A_n(k)$. Áp dụng $\rho$ và lấy giá trị tại $1$: ta được $\sum c_{ab}\, x^a y^b = 0$ trong $V$. Các đơn thức $x^a y^b$ đôi một khác nhau và độc lập trong $V$, nên mọi $c_{ab}$ bằng $0$.
:::

Chứng minh không chia cho số nguyên nào, nên nó đúng trong mọi đặc số. Ngay lập tức có hai hệ quả. Vành đa thức $k[x_1, \dots, x_n]$ nhúng vào $A_n(k)$ bằng $f \mapsto f(x)$, và $k[\partial_1, \dots, \partial_n]$ cũng vậy. Ngoài ra $A_m(k) \subseteq A_n(k)$ với $m \leq n$, như bao tuyến tính của các đơn thức theo $m$ cặp chữ đầu tiên. @fig:weya-basis vẽ cơ sở của $A_1(k)$ thành một lưới, với hai móc của @lem:weya-brackets là các mũi tên.

::: figure fig:weya-basis {fig=a18-weya-basis width=0.7}
Cơ sở của $A_1(k)$ dưới dạng một lưới: điểm $(a, b)$ đại diện cho $x^a \partial^b$. Mũi tên sang trái là móc $[\partial, \cdot\,]$, biến $x^a \partial^b$ thành $a\, x^{a-1} \partial^b$. Mũi tên đi xuống là $[\,\cdot, x]$, biến nó thành $b\, x^a \partial^{b-1}$.
:::

## Vành các toán tử

Biểu diễn thứ hai là biểu diễn của A6. Các đạo hàm $\frac{\partial}{\partial x_i}$ giao hoán với nhau và thỏa mãn $[\frac{\partial}{\partial x_i}, x_j] = \delta_{ij}$ trên $k[x_1, \dots, x_n]$. Vậy có một đồng cấu duy nhất

$$
\theta \colon A_n(k) \to \operatorname{End}_k(k[x_1, \dots, x_n])
$$

với $\theta(x_i)$ là phép nhân với $x_i$ và $\theta(\partial_i) = \frac{\partial}{\partial x_i}$. Trên các đơn thức, $\theta(\partial^b)(x^c) = \prod_i c_i (c_i - 1) \cdots (c_i - b_i + 1)\, x^{c - b}$, và giá trị này bằng $0$ khi có một $b_i > c_i$.

::: proposition prop:weya-operators (Đại số Weyl như vành các toán tử) {lean="none: Mathlib has Polynomial.derivative in one variable but no Weyl algebra to map"}
Cho $k$ là một trường.

1. Nếu $k$ có đặc số $0$, thì $\theta$ là đơn ánh. Vậy $A_n(k)$ đẳng cấu với vành con của $\operatorname{End}_k(k[x_1, \dots, x_n])$ sinh bởi $k$, các $x_i$ và các $\frac{\partial}{\partial x_i}$. Với $n = 1$, đây là vành $A_1(k)$ của @def:lmod-weyl-algebra.
2. Nếu $k$ có đặc số $p > 0$, thì $\theta(\partial_i^p) = 0$ trong khi $\partial_i^p \neq 0$, nên $\theta$ không là đơn ánh.
:::

::: proof
(1) Giả sử $P \neq 0$ và $\theta(P) = 0$. Theo @prop:weya-basis, ta viết $P = \sum_b f_b(x)\, \partial^b$ với các đa thức $f_b$ không đồng thời bằng $0$. Chọn $b$ với $f_b \neq 0$ và với $\lvert b \rvert$ nhỏ nhất có thể. Áp dụng $\theta(P)$ vào $x^b$. Với một đa chỉ số $b' \neq b$ có $f_{b'} \neq 0$, ta có $\lvert b' \rvert \geq \lvert b \rvert$, nên $b'_i > b_i$ với một $i$ nào đó, và khi đó $\theta(\partial^{b'})(x^b) = 0$. Số hạng ứng với chính $b$ cho $f_b \cdot b!$. Vậy $\theta(P)(x^b) = b!\, f_b$, và phần tử này khác $0$ vì $b!$ là một số nguyên khác không và $k$ có đặc số $0$. Điều này mâu thuẫn với $\theta(P) = 0$. Vậy $\theta$ là đơn ánh, và $A_n(k)$ đẳng cấu với ảnh của nó, tức là vành sinh bởi ảnh của các phần tử sinh.

(2) Với mọi đa chỉ số $c$, ta có $\theta(\partial_i^p)(x^c) = c_i(c_i - 1) \cdots (c_i - p + 1)\, x^{c - p e_i}$. Tích của $p$ số nguyên liên tiếp chia hết cho $p$, nên nó bằng $0$ trong $k$. Do đó $\theta(\partial_i^p) = 0$. Nhưng theo @prop:weya-basis, $\partial_i^p$ là một vectơ cơ sở của $A_n(k)$, nên nó khác $0$.
:::

::: pitfall pit:weya-two-definitions (Hai vành cùng một tên trong đặc số p)
Trong đặc số $p$, vành của A6 không phải là $A_1(k)$: nó là thương của $A_1(k)$ theo hạt nhân của $\theta$, và ảnh của $\partial^p$ trong nó bằng $0$. Trong cuốn sách này, $A_n(k)$ luôn là vành của @def:weya-weyl-algebra.
:::

::: check chk:weya-basis
1. Viết $\partial_1 x_1 x_2 \partial_2$ trong $A_2(k)$ thành một tổ hợp của các đơn thức $x^a \partial^b$.
2. Theo @lem:weya-brackets, $[\partial, x^3 \partial^2 + x \partial]$ trong $A_1(k)$ bằng bao nhiêu?
3. Trong chứng minh của @prop:weya-basis, $\rho(\partial^2 x)(1)$ bằng bao nhiêu khi $n = 1$?
4. Trong đặc số $3$, $\theta$ biến $\partial^3 + x$ thành toán tử nào?
:::
