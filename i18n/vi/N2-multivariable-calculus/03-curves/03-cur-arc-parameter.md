---
title: Tham số hóa lại theo độ dài cung
source: content/N2-multivariable-calculus/03-curves/03-cur-arc-parameter.md
source_hash: "5f2b0a78"
translator: agent
reviewed_by: ""
---

Một con đường có hình dạng không phụ thuộc vào việc ta lái xe nhanh hay chậm trên đó. Một đường cong có vận tốc phụ thuộc vào tốc độ. Trong mục này ta tách hai điều đó: ta đổi tham số sao cho tốc độ bằng 1, và tham số trở thành quãng đường dọc theo đường cong.

::: definition def:reparametrization (Tham số hóa lại)
Cho $\boldsymbol{\gamma} \colon I \to \mathbb{R}^n$ là một đường cong lớp $C^1$ và cho $\varphi \colon J \to I$ là một song ánh giữa các khoảng, lớp $C^1$, với $\varphi'(u) \ne 0$ với mỗi $u \in J$. Đường cong $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi \colon J \to \mathbb{R}^n$ là một **tham số hóa lại** của $\boldsymbol{\gamma}$. Nó giữ hướng nếu $\varphi' > 0$ và đảo hướng nếu $\varphi' < 0$.
:::

::: lean def:reparametrization
:::

Hai đường cong có cùng vết. Theo quy tắc dây chuyền vận tốc của $\boldsymbol{\delta}$ là $\boldsymbol{\delta}'(u) = \varphi'(u) \, \boldsymbol{\gamma}'(\varphi(u))$, một bội của vận tốc của $\boldsymbol{\gamma}$ tại cùng điểm. Vậy tiếp tuyến không đổi, và một tham số hóa lại của một đường cong chính quy là chính quy. Vì $\varphi'$ liên tục và không bao giờ bằng 0, nó có một dấu trên $J$ theo định lý giá trị trung gian.

::: proposition prop:cur-length-invariant (Độ dài không phụ thuộc vào tham số)
Một tham số hóa lại $\boldsymbol{\delta} = \boldsymbol{\gamma} \circ \varphi$ của một đường cong $\boldsymbol{\gamma}$ lớp $C^1$ trên một khoảng đóng có cùng độ dài với $\boldsymbol{\gamma}$.
:::

::: proof
Cho $\varphi \colon [c, d] \to [a, b]$ giữ hướng, nên $\varphi' > 0$, $\varphi(c) = a$ và $\varphi(d) = b$. Theo @thm:arc-length-integral và quy tắc đổi biến của N1 (@thm:substitution),
$$ L(\boldsymbol{\delta}) = \int_c^d \lVert \boldsymbol{\gamma}'(\varphi(u)) \rVert \, \varphi'(u) \, du = \int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt = L(\boldsymbol{\gamma}) . $$
Nếu $\varphi' < 0$ thì $|\varphi'| = -\varphi'$, hai đầu đổi chỗ cho nhau, và cùng phép tính cho cùng kết quả.
:::

::: lean prop:cur-length-invariant
:::

## Hàm độ dài cung

Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một đường cong chính quy. **Hàm độ dài cung** của nó đo quãng đường dọc theo đường cong tính từ điểm đầu:
$$ s(t) = \int_a^t \lVert \boldsymbol{\gamma}'(u) \rVert \, du , \qquad a \le t \le b . $$ {#eq:cur-arc-length-function}
Theo @thm:arc-length-integral, $s(t)$ là độ dài của $\boldsymbol{\gamma}$ trên $[a, t]$. Định lý cơ bản dạng thứ nhất của N1 (@thm:ftc-first) cho $s'(t) = \lVert \boldsymbol{\gamma}'(t) \rVert$, và đại lượng này dương vì đường cong chính quy. Vậy $s$ tăng từ $s(a) = 0$ tới $s(b) = L$, độ dài của đường cong.

::: definition def:unit-speed (Tốc độ đơn vị)
Một đường cong $\boldsymbol{\beta}$ lớp $C^1$ có **tốc độ đơn vị**, hay được tham số hóa theo độ dài cung, nếu $\lVert \boldsymbol{\beta}'(s) \rVert = 1$ với mỗi $s$.
:::

::: lean def:unit-speed
:::

Với một đường cong tốc độ đơn vị trên $[0, L]$, độ dài của mảnh từ $s_0$ tới $s_1$ là $\int_{s_0}^{s_1} 1 \, ds = s_1 - s_0$. Khi đó tham số là quãng đường dọc theo đường cong, như các cột cây số dọc một con đường.

::: theorem thm:arc-length-parametrization (Tham số hóa lại theo độ dài cung) {lean="none: chứng minh cần một hàm ngược lớp C^1 của hàm độ dài cung, và nó dài"}
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một đường cong chính quy có độ dài $L$, và cho $s$ là hàm độ dài cung của nó. Khi đó $s$ là một song ánh từ $[a, b]$ lên $[0, L]$ có hàm ngược $t = s^{-1}$ lớp $C^1$, và tham số hóa lại
$$ \boldsymbol{\beta}(\sigma) = \boldsymbol{\gamma}(t(\sigma)) , \qquad 0 \le \sigma \le L , $$
có tốc độ đơn vị.
:::

::: proof
Hàm $s$ liên tục và tăng, vì $s' > 0$, nên nó là một song ánh từ $[a, b]$ lên $[0, L]$. Theo định lý về hàm ngược (@thm:inverse-derivative) hàm ngược $t$ của nó khả vi với
$$ t'(\sigma) = \frac{1}{s'(t(\sigma))} = \frac{1}{\lVert \boldsymbol{\gamma}'(t(\sigma)) \rVert} , $$
liên tục vì là hợp của các hàm liên tục. Vậy $t$ thuộc lớp $C^1$ và $t' > 0$, và $\boldsymbol{\beta}$ là một tham số hóa lại giữ hướng. Theo quy tắc dây chuyền,
$$ \lVert \boldsymbol{\beta}'(\sigma) \rVert = \lVert \boldsymbol{\gamma}'(t(\sigma)) \rVert \, t'(\sigma) = 1 . $$
:::

Tham số mới $\sigma$ là $s(t)$, quãng đường tính từ điểm đầu, và từ nay ta cũng viết $s$ cho nó. Một đường cong chính quy có một tham số hóa theo độ dài cung cho mỗi cách chọn điểm đầu và hướng: @exr:cur-unit-speed-unique cho thấy hai tham số hóa tốc độ đơn vị của cùng một đường cong sai khác nhau bởi $s \mapsto \pm s + c$.

::: example ex:cur-arc-length-examples (Các đường cong theo độ dài cung)
1. Đường tròn $(r\cos t, r\sin t)$ có tốc độ $r$, nên $s = rt$ và $\boldsymbol{\beta}(s) = (r\cos(s/r), r\sin(s/r))$.
2. Đường đinh ốc $(r\cos t, r\sin t, ct)$ có tốc độ $w = \sqrt{r^2 + c^2}$, nên $s = wt$ và $\boldsymbol{\beta}(s) = \big( r\cos(s/w), \, r\sin(s/w), \, cs/w \big)$.
3. Đường xoắn ốc $\boldsymbol{\gamma}(t) = (e^t\cos t, e^t\sin t)$ có tốc độ $\sqrt{2} \, e^t$, nên $s(t) = \sqrt{2}(e^t - 1)$ tính từ $t = 0$. Hàm ngược là $t = \ln(1 + s/\sqrt{2})$, và $\boldsymbol{\beta}(s) = (1 + s/\sqrt{2}) \big( \cos\ln(1 + s/\sqrt{2}), \, \sin\ln(1 + s/\sqrt{2}) \big)$.
:::

::: pitfall pit:cur-arc-length-explicit (Tham số độ dài cung hiếm khi tường minh)
Với parabol $(t, t^2)$ hàm độ dài cung là $s(t) = \tfrac{1}{2} t\sqrt{1 + 4t^2} + \tfrac{1}{4}\ln\big(2t + \sqrt{1 + 4t^2}\big)$, và không có công thức nào bằng các hàm sơ cấp cho hàm ngược của nó. Với elip, chính hàm $s$ đã không sơ cấp. Vậy trong các ví dụ ta tính với tham số đã cho, và ta dùng tham số độ dài cung trong các định nghĩa và chứng minh. Mục tiếp theo định nghĩa độ cong bằng tham số độ dài cung rồi đưa ra các công thức cho mọi tham số.
:::

::: remark rem:cur-regular-needed (Vì sao đường cong phải chính quy)
Đường cong $\boldsymbol{\gamma}(t) = (t^3, t^3)$ trên $[-1, 1]$ vạch một đoạn của đường chéo, và vận tốc $(3t^2, 3t^2)$ của nó bằng $\mathbf{0}$ tại $t = 0$. Hàm độ dài cung của nó tính từ $t = 0$ là $s = \sqrt{2} \, t^3$, nên $t = (s/\sqrt{2})^{1/3}$, không có đạo hàm tại $s = 0$. Ở đây tham số hóa tốc độ đơn vị $(s/\sqrt{2}, s/\sqrt{2})$ vẫn tồn tại, nhưng nó không phải là một tham số hóa lại theo nghĩa của @def:reparametrization. Với đường xicloit, vốn dừng lại tại các điểm lùi của nó, vectơ tiếp tuyến đơn vị nhảy tại đó, và không có tham số hóa tốc độ đơn vị lớp $C^1$ nào gần một điểm lùi.
:::

::: check chk:cur-arc-parameter
1. Tìm hàm độ dài cung của đường cong $(3\cos t, 3\sin t, 4t)$ tính từ $t = 0$ và tham số hóa theo độ dài cung của nó.
2. $\boldsymbol{\gamma}(t) = (\cos t^2, \sin t^2)$, $t \ge 0$, có phải là một tham số hóa lại của đường tròn $(\cos u, \sin u)$, $u \ge 0$ không? Nó có chính quy không?
:::
