---
title: "Các trường đóng thực"
source: content/F8-model-theory/06-real-closed-fields/03-rcfm-closed.md
source_hash: "3cf21565"
translator: agent
reviewed_by: ""
---

Trường $\mathbb{R}$ có thứ tự, và không có mở rộng đại số lớn hơn nào có thứ tự: trường kế tiếp ở trên $\mathbb{R}$ là $\mathbb{C}$. Mục này lấy tính chất ấy làm định nghĩa và chứng minh rằng tính chất ấy có bốn dạng. Một trong bốn dạng là tính chất giá trị trung gian cho các đa thức, và phương pháp của Sturm cần tính chất này.

::: definition def:rcfm-real-closed (Trường đóng thực)
Một trường $R$ là một **trường đóng thực** nếu $R$ là thực hình thức và không có mở rộng đại số $L \neq R$ nào của $R$ là thực hình thức.
:::

Khi $-1$ không phải là một bình phương trong $R$, ta viết $R(i)$ cho trường $R[x] / (x^2 + 1)$, và viết $i$ cho lớp của $x$. Các phần tử của trường này là $u + v i$ với $u, v \in R$. Trong một trường sắp thứ tự, khoảng $(a, b)$ là tập các $x$ với $a < x < b$, và $\lvert x \rvert$ là phần tử lớn hơn trong hai phần tử $x$ và $-x$.

Chứng minh dưới đây dùng một ước lượng, nên ta chứng minh ước lượng ấy trước.

::: lemma lem:rcfm-root-bound (Giá trị tại các đối số lớn)
Cho $K$ là một trường sắp thứ tự, và cho $p = x^n + c_{n-1} x^{n-1} + \dots + c_0$ với $n \geq 1$ và $c_j \in K$. Đặt $M = 1 + \lvert c_0 \rvert + \dots + \lvert c_{n-1} \rvert$. Nếu $\lvert x \rvert \geq M$ thì $p(x)$ có dấu của $x^n$. Nói riêng, mọi nghiệm của $p$ trong $K$ đều thuộc $(-M, M)$.
:::

::: proof
Giả sử $\lvert x \rvert \geq M$. Khi đó $\lvert x \rvert \geq 1$, nên $\lvert x \rvert^j \leq \lvert x \rvert^{n-1}$ với $j \leq n - 1$. Do đó
$$ \lvert c_{n-1} x^{n-1} + \dots + c_0 \rvert \leq (\lvert c_{n-1} \rvert + \dots + \lvert c_0 \rvert) \, \lvert x \rvert^{n-1} < M \lvert x \rvert^{n-1} \leq \lvert x \rvert^n . $$
Vậy $p(x) = x^n + (\text{một số hạng có giá trị tuyệt đối nhỏ hơn } \lvert x^n \rvert)$ có dấu của $x^n$.
:::

## Bốn điều kiện tương đương

::: theorem thm:rcfm-equivalents (Các trường đóng thực)
Với một trường $R$, các điều kiện sau tương đương.

1. Trường $R$ là đóng thực.
2. Trường $R$ là thực hình thức, với mỗi $a \in R$ một trong hai phần tử $a$ và $-a$ là một bình phương, và mỗi đa thức bậc lẻ trên $R$ có một nghiệm trong $R$.
3. Phần tử $-1$ không phải là một bình phương trong $R$, và $R(i)$ là đóng đại số.
4. Trường $R$ có một thứ tự với tính chất giá trị trung gian cho các đa thức: nếu $p \in R[x]$, $a < b$ và $p(a) < 0 < p(b)$ thì $p(c) = 0$ với một $c \in (a, b)$ nào đó.
:::

::: proof
Ta chứng minh $1 \Rightarrow 2 \Rightarrow 3 \Rightarrow 1$, rồi $3 \Rightarrow 4 \Rightarrow 2$.

Chứng minh $1 \Rightarrow 2$. Một trường đóng thực là thực hình thức. Cho $s \neq 0$ là một tổng bình phương, và giả sử $s$ không phải là một bình phương. Khi đó $L = R(\sqrt{s}) = R[x]/(x^2 - s)$ là một mở rộng bậc $2$. Nếu $-1 = \sum_j (u_j + v_j \sqrt{s})^2$ thì phần không chứa $\sqrt{s}$ cho ta $-1 = \sum_j u_j^2 + s \sum_j v_j^2$, và đây là một tổng bình phương trong $R$. Vậy $L$ là thực hình thức, trái với 1. Do đó mỗi tổng bình phương là một bình phương.

Bây giờ cho $a \in R$, và giả sử $a$ không phải là một bình phương. Như trên, $R(\sqrt{a})$ không phải là thực hình thức, nên $-1 = \sum_j u_j^2 + a \sum_j v_j^2$ với $u_j, v_j \in R$. Ở đây $w = \sum_j v_j^2$ khác $0$, vì $R$ là thực hình thức. Khi đó $-a = (1 + \sum_j u_j^2) / w$ là một tổng bình phương, vì $1/w = w \cdot (1/w)^2$. Vậy $-a$ là một bình phương.

Giả sử có một đa thức bậc lẻ không có nghiệm trong $R$, và gọi $f$ là một đa thức như vậy có bậc $d$ nhỏ nhất. Khi đó $d > 1$. Nếu $f$ phân tích được thì có một nhân tử bậc lẻ nhỏ hơn $d$, và nhân tử này có một nghiệm trong $R$; vậy $f$ là bất khả quy. Khi đó $L = R[x]/(f)$ là một trường có bậc $d$ trên $R$, và theo 1, trường này không phải là thực hình thức. Vậy có các $g_j \in R[x]$ có bậc không quá $d - 1$ với
$$ 1 + \sum_j g_j^2 = h f \quad \text{với một } h \in R[x] . $$
Gọi $m$ là bậc lớn nhất của các $g_j$. Nếu $m \geq 1$, hệ số của $x^{2m}$ ở vế trái là một tổng các bình phương khác $0$. Nếu $m = 0$, vế trái là một hằng số $1 + \sum_j g_j^2$. Trong cả hai trường hợp, phần tử này khác $0$, vì $R$ là thực hình thức. Vậy vế trái có bậc chẵn $2m \leq 2d - 2$, và $h$ có bậc lẻ $2m - d \leq d - 2$. Theo cách chọn $d$, đa thức $h$ có một nghiệm $c \in R$. Khi đó $1 + \sum_j g_j(c)^2 = 0$, điều này sai trong một trường thực hình thức.

Chứng minh $2 \Rightarrow 3$. Vì $R$ là thực hình thức, $-1$ không phải là một bình phương. Một tổng $a^2 + b^2$ là một bình phương: nếu không thì $-(a^2 + b^2) = c^2$, và đẳng thức $a^2 + b^2 + c^2 = 0$ với $a \neq 0$ hoặc $b \neq 0$ cho ta cách viết $-1$ thành một tổng bình phương. Vậy các bình phương tạo thành một nón $P$ với $P \cup (-P) = R$, và như trong chứng minh của @lem:rcfm-maximal-cone, chúng là các phần tử $\geq 0$ của một thứ tự. Trong thứ tự này, mỗi $a \geq 0$ có một căn bậc hai $\sqrt{a} \geq 0$.

Trước hết, mỗi $z = a + bi$ trong $R(i)$ là một bình phương. Đặt $r = \sqrt{a^2 + b^2}$. Khi đó $r \geq \lvert a \rvert$, nên $(r + a)/2$ và $(r - a)/2$ là $\geq 0$. Đặt $x = \sqrt{(r + a)/2}$ và $y = \pm \sqrt{(r - a)/2}$. Khi đó $x^2 - y^2 = a$ và $(2xy)^2 = r^2 - a^2 = b^2$, nên ta có thể chọn dấu của $y$ sao cho $2xy = b$. Khi đó $(x + yi)^2 = z$. Có các căn bậc hai thì mỗi phương trình bậc hai trên $R(i)$ đều có nghiệm, vì đặc số là $0$. Vậy $R(i)$ không có mở rộng bậc $2$ nào.

Bây giờ cho $f \in R(i)[x]$ là một đa thức khác hằng, và cho $\alpha$ là một nghiệm của $f$ trong một bao đóng đại số của $R(i)$ (@thm:aclo-existence). Khi đó $\alpha$ là đại số trên $R$. Gọi $L$ là trường phân rã trên $R$ của $(x^2 + 1) g$, trong đó $g$ là đa thức tối tiểu của $\alpha$ trên $R$. Ở đặc số $0$, mỗi đa thức đều tách được (@thm:sepn-perfect-fields), nên $L$ là một mở rộng Galois hữu hạn của $R$, và $L$ chứa $R(i)$ và $\alpha$. Gọi $G$ là nhóm Galois của mở rộng này, có cấp $2^k m$ với $m$ lẻ. Một $2$-nhóm con Sylow $H$ (@thm:syl-first) có chỉ số $m$, nên trường cố định $F$ của $H$ có bậc $m$ trên $R$ (@thm:ftgt-fundamental). Theo định lý phần tử nguyên thủy (@thm:sepn-primitive-element), ta có $F = R(\beta)$, và đa thức tối tiểu của $\beta$ là bất khả quy, có bậc lẻ $m$. Theo 2, đa thức này có một nghiệm trong $R$, nên $m = 1$. Vậy $G$ có cấp $2^k$, và $\operatorname{Gal}(L / R(i))$ có cấp $2^{k-1}$. Nếu $k \geq 2$, nhóm này có một nhóm con chỉ số $2$ (@exr:syl-wielandt-general, phần 4), và trường cố định của nhóm con ấy là một mở rộng bậc $2$ của $R(i)$. Điều này không thể xảy ra, nên $L = R(i)$, và $\alpha \in R(i)$.

Chứng minh $3 \Rightarrow 1$. Đặt $\sigma(u + vi) = u - vi$, một tự đẳng cấu của $R(i)$ trên $R$, và đặt $N(z) = z \, \sigma(z)$. Khi đó $N(u + vi) = u^2 + v^2$ và $N(zw) = N(z) N(w)$. Cho $a, b \in R$. Theo 3, có $z = x + yi$ với $z^2 = a + bi$, và do đó $a^2 + b^2 = N(z^2) = (x^2 + y^2)^2$. Bằng quy nạp, mỗi tổng bình phương trong $R$ là một bình phương. Vì $-1$ không phải là một bình phương, $R$ là thực hình thức.

Cho $L$ là một mở rộng đại số thực hình thức của $R$. Khi đó $-1$ không phải là một bình phương trong $L$, và $L(i) = L[x]/(x^2 + 1)$ chứa một bản sao của $R(i)$. Trường $L(i)$ là đại số trên $R(i)$, và một trường đóng đại số không có mở rộng đại số thực sự nào. Vậy $L(i)$ có bậc $2$ trên $R$. Vì $L(i)$ có bậc $2$ trên $L$, ta được $L = R$.

Chứng minh $3 \Rightarrow 4$. Từ bước trước, ta biết rằng $R$ là thực hình thức và các tổng bình phương là các bình phương. Nếu $a \in R$ thì $a = (x + yi)^2$ với $x, y \in R$ nào đó, nên $2xy = 0$, và $a = x^2$ hoặc $a = -y^2$. Như trong $2 \Rightarrow 3$, các bình phương là các phần tử $\geq 0$ của một thứ tự. Cho $q \in R[x]$ là bất khả quy và $z$ là một nghiệm của $q$ trong $R(i)$. Khi đó $R(z) \subseteq R(i)$, nên $q$ có bậc $1$ hoặc $2$. Nếu $q = x^2 + bx + c$ thì $q = (x + b/2)^2 + (c - b^2/4)$, và $c - b^2/4$ không có dạng $-w^2$, vì nếu có thì $q = (x + b/2 - w)(x + b/2 + w)$. Vậy $c - b^2/4$ là một bình phương $\neq 0$, nên là $> 0$, và $q(t) > 0$ với mọi $t$. Do đó
$$ p = \kappa \, (x - c_1) \cdots (x - c_r) \, q_1 \cdots q_s $$
với $\kappa \in R$, $c_j \in R$, và các $q_k$ là đa thức bậc hai chỉ có giá trị dương. Nếu $p(a) < 0 < p(b)$ thì có một nhân tử $t - c_j$ có dấu khác nhau tại $t = a$ và $t = b$. Vậy $a < c_j < b$, và $p(c_j) = 0$.

Chứng minh $4 \Rightarrow 2$. Một trường sắp thứ tự là thực hình thức. Cho $a > 0$. Khi đó $x^2 - a$ có giá trị $-a < 0$ tại $0$ và có giá trị $a^2 + a + 1 > 0$ tại $a + 1$, nên đa thức này có một nghiệm, và $a$ là một bình phương. Nếu $a < 0$ thì $-a$ là một bình phương. Một đa thức bậc lẻ, sau khi chia cho hệ số cao nhất, có dạng của @lem:rcfm-root-bound. Các giá trị của đa thức ấy tại $-M$ và $M$ có dấu của $(-M)^n < 0$ và $M^n > 0$, nên đa thức có một nghiệm.
:::

Vậy $\mathbb{R}$ là đóng thực: $\mathbb{R}$ thỏa mãn điều kiện 4 theo định lý giá trị trung gian (@thm:intermediate-value). Trường $\mathbb{R}(t)$ của @ex:rcfm-infinite không phải là đóng thực, vì cả $t$ lẫn $-t$ đều không phải là bình phương. Điều kiện 2 là định nghĩa trong Mathlib, lớp `IsRealClosed` [@mathlib2026].

## Thứ tự và các giá trị trung gian

::: corollary cor:rcfm-intermediate (Thứ tự của một trường đóng thực)
Cho $R$ là một trường đóng thực.

1. Trường $R$ có đúng một thứ tự. Trong thứ tự này, $x \geq 0$ khi và chỉ khi $x$ là một bình phương. Mỗi đẳng cấu trường giữa hai trường đóng thực đều bảo toàn thứ tự.
2. Nếu $p \in R[x]$, $a < b$, và $p(a)$ và $p(b)$ trái dấu nhau thì $p$ có một nghiệm trong $(a, b)$.
3. Nếu $p \in R[x]$ không có nghiệm trong một khoảng $I$ thì $p$ có cùng một dấu tại mọi điểm của $I$.
:::

::: proof
Một bình phương là $\geq 0$ trong mỗi thứ tự. Theo điều kiện 2 của @thm:rcfm-equivalents, với mỗi $x$, một trong hai phần tử $x$ và $-x$ là một bình phương. Vậy trong mỗi thứ tự, các phần tử thỏa mãn $x \geq 0$ chính là các bình phương. Một đẳng cấu trường đưa bình phương tới bình phương, nên bảo toàn thứ tự này. Phần 2 đã được chỉ ra trong $3 \Rightarrow 4$ cho thứ tự xác định bởi các bình phương, và đây là thứ tự duy nhất. Với trường hợp $p(a) > 0 > p(b)$, ta dùng $-p$. Phần 3 suy ra từ phần 2.
:::

Phần 1 có nghĩa là trường $R$ và trường sắp thứ tự $R$ có cùng các tự đẳng cấu. Thứ tự định nghĩa được: $x \leq y$ đúng khi và chỉ khi $\exists z \, (y - x = z^2)$. Ta thường nói “trường đóng thực $R$” và dùng thứ tự của trường này mà không nêu tên thứ tự.

::: check chk:rcfm-closed

1. Vì sao $\mathbb{Q}$ không phải là đóng thực? Nêu hai lý do, một lý do cho điều kiện 2 và một lý do cho điều kiện 4.
2. Tìm một căn bậc hai của $3 + 4i$ trong $\mathbb{R}(i) = \mathbb{C}$ bằng công thức trong chứng minh $2 \Rightarrow 3$.
3. Cho $R$ là một trường đóng thực. Chỉ ra rằng các đa thức bất khả quy của $R[x]$ là các đa thức bậc $1$ và các đa thức bậc hai $x^2 + bx + c$ với $b^2 < 4c$.
:::
