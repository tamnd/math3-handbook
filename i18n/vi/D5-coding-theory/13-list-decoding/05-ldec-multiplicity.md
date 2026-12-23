---
title: "Các không điểm có bội cao"
source: content/D5-coding-theory/13-list-decoding/05-ldec-multiplicity.md
source_hash: "695dfddc"
translator: agent
reviewed_by: ""
---

Trong @fig:ldec-sudan, tại chỗ hai nhân tử gặp nhau, $Q$ có một không điểm kép. Guruswami và Sudan đòi hỏi các không điểm bội tại mọi điểm nhận được. Khi đó mỗi điểm tốn nhiều điều kiện tuyến tính hơn, nhưng mỗi vị trí trùng khớp cũng cho nhiều không điểm hơn của $Q(x, f(x))$. Trước hết ta định nghĩa không điểm bội của một đa thức hai biến.

Cho $F$ là một trường và $Q = \sum q_{ij} x^i y^j \in F[x, y]$. Định lý nhị thức cho
$$ Q(x + a, y + b) = \sum_{u, v} \Bigl( \sum_{i, j} \binom{i}{u} \binom{j}{v} q_{ij} a^{i-u} b^{j-v} \Bigr) x^u y^v , $$ {#eq:ldec-shift}
trong đó tổng bên trong gồm các số hạng với $i \ge u$ và $j \ge v$.

::: definition def:ldec-hasse (Đạo hàm Hasse)
Với $u, v \ge 0$, **đạo hàm Hasse** cấp $(u, v)$ của $Q$ là
$$ Q^{[u,v]}(x, y) = \sum_{i \ge u, \, j \ge v} \binom{i}{u} \binom{j}{v} q_{ij} x^{i-u} y^{j-v} . $$
Vậy $Q^{[u,v]}(a, b)$ là hệ số của $x^u y^v$ trong $Q(x + a, y + b)$.
:::

::: lean def:ldec-hasse
:::

Với đa thức một biến, $g^{[u]} = \sum_i \binom{i}{u} g_i x^{i-u}$ thỏa mãn $u! \, g^{[u]} = g^{(u)}$, đạo hàm cấp $u$ thông thường. Nếu $u! = 0$ trong $F$ thì $g^{(u)}$ luôn bằng 0, nhưng $g^{[u]}$ thì không nhất thiết. Một ví dụ là $g = x^2$ trên $\mathbb{F}_2$. Đạo hàm hình thức (@def:sepn-formal-derivative) là $2x = 0$, và đạo hàm cấp hai cũng bằng 0. Nhưng $g^{[2]} = 1$, và điều này cho thấy nghiệm 0 có bội 2 chứ không lớn hơn.

::: definition def:ldec-multiplicity (Bội tại một điểm)
Cho $Q \in F[x, y]$ với $Q \ne 0$. **Bội tại một điểm** $(a, b) \in F^2$ của $Q$ là bậc toàn phần $u + v$ nhỏ nhất của một đơn thức $x^u y^v$ trong $Q(x + a, y + b)$.
:::

::: lean def:ldec-multiplicity
:::

Một đơn thức có mặt trong một đa thức nếu hệ số của nó khác 0. Bội là dương khi và chỉ khi $Q(a, b) = 0$. Chẳng hạn, $xy$ có bội 2 tại $(0, 0)$, bội 1 tại $(1, 0)$ và bội 0 tại $(1, 1)$. Trong @fig:ldec-multiplicity, ta thấy các điều kiện cho bội 3.

::: figure fig:ldec-multiplicity {fig=d5-ldec-multiplicity width=0.55}
Bội ít nhất 3 tại một điểm. Sáu đạo hàm Hasse $Q^{[u,v]}$ với $u + v \le 2$, vẽ bằng các điểm tô đặc, phải bằng 0 tại đó. Các đạo hàm còn lại là tự do.
:::

::: proposition prop:ldec-hasse-conditions (Các điều kiện cho bội r) {lean="none: chứng minh cần đạo hàm Hasse của đa thức hai biến, mà Mathlib không có"}
Cho $Q \ne 0$ và $r \ge 1$. Bội của $Q$ tại $(a, b)$ là giá trị $u + v$ nhỏ nhất với $Q^{[u,v]}(a, b) \ne 0$. Nó ít nhất bằng $r$ khi và chỉ khi $Q^{[u,v]}(a, b) = 0$ với mọi $u, v \ge 0$ mà $u + v < r$. Đây là $r(r + 1)/2$ điều kiện tuyến tính đối với các hệ số của $Q$.
:::

::: proof
Theo @eq:ldec-shift, hệ số của $x^u y^v$ trong $Q(x + a, y + b)$ là $Q^{[u,v]}(a, b)$. Điều này cho hai khẳng định đầu. Với $a$ và $b$ cố định, số này là một hàm tuyến tính của các $q_{ij}$. Với mỗi $m$ mà $0 \le m < r$, có $m + 1$ cặp với $u + v = m$, và $1 + 2 + \dots + r = r(r + 1)/2$.
:::

::: proposition prop:ldec-composition (Bội dọc theo một đường cong)
Cho $Q \ne 0$ có bội ít nhất $r$ tại $(a, b)$, và cho $f \in F[x]$ với $f(a) = b$. Khi đó $(x - a)^r$ là ước của $Q(x, f(x))$.
:::

::: proof
Đặt $c_{uv} = Q^{[u,v]}(a, b)$. Trong @eq:ldec-shift, thay $x$ bởi $x - a$ và $y$ bởi $y - b$. Ta được
$$ Q(x, y) = \sum_{u + v \ge r} c_{uv} (x - a)^u (y - b)^v . $$
Thay $y = f(x)$. Vì $f(a) = b$, định lý về nghiệm và nhân tử (@prop:pring-factor-theorem) cho $f(x) - b = (x - a) h(x)$ với một $h \in F[x]$ nào đó. Vậy số hạng ứng với $(u, v)$ là $c_{uv} h^v (x - a)^{u + v}$, và $u + v \ge r$.
:::

::: lean prop:ldec-composition
:::

Vậy nếu $Q(x, f(x)) \ne 0$ thì $a$ là một nghiệm có bội ít nhất $r$ (@def:pgr-multiplicity). Định lý tiếp theo là dạng của @prop:ldec-divides cho các bội.

::: theorem thm:ldec-multiplicity (Nhiều không điểm cho một nhân tử)
Cho $k \ge 2$ và $r \ge 1$. Cho $Q \in \mathbb{F}_q[x, y]$, $Q \ne 0$, có bậc có trọng số không quá $D$ và có bội ít nhất $r$ tại mỗi điểm $(\alpha_i, y_i)$. Nếu $\deg f < k$ và $f(\alpha_i) = y_i$ với $t$ chỉ số $i$, trong đó $rt > D$, thì $y - f(x)$ là ước của $Q(x, y)$.
:::

::: proof
Đặt $g(x) = Q(x, f(x))$. Nó có bậc không quá $D$, hoặc bằng 0. Theo @prop:ldec-composition, $(x - \alpha_i)^r$ là ước của $g$ với mỗi chỉ số trong $t$ chỉ số đó. Các điểm là phân biệt, nên $t$ lũy thừa này đôi một không có nhân tử chung, và tích của chúng là ước của $g$. Tích này có bậc $rt > D$. Vậy $g = 0$, và $y - f$ là ước của $Q$ như trong chứng minh của @prop:ldec-divides.
:::

::: lean thm:ldec-multiplicity
:::

Ta được lợi gì? Với $r = 1$, ta cần khoảng $\sqrt{2n(k - 1)}$ vị trí trùng khớp. Bội $r$ tốn $nr(r + 1)/2$ điều kiện. Vậy $D$ vào khoảng $\sqrt{nr(r + 1)(k - 1)}$, và chỉ cần $t > D/r$ vị trí trùng khớp. Số vị trí này vào khoảng $\sqrt{(1 + 1/r) \, n(k - 1)}$. Với $r$ lớn, số này gần $\sqrt{n(k - 1)}$, và ta tiết kiệm được một thừa số $\sqrt{2}$.

::: check chk:ldec-multiplicity
1. Cho $Q = y^2 - x^3$ trên $\mathbb{F}_5$. Tìm bội của nó tại $(0, 0)$, tại $(1, 1)$ và tại $(1, 2)$.
2. Tìm $g^{[1]}$, $g^{[2]}$ và $g^{[3]}$ với $g = x^3$ trên $\mathbb{F}_3$. So sánh với các đạo hàm thông thường.
3. Bội 3 tại mỗi điểm trong 32 điểm cho bao nhiêu điều kiện tuyến tính? Dòng nào của bảng trong Mục 13.1 có số này?
:::
