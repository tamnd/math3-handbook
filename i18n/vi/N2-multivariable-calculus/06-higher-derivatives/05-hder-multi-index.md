---
title: Công thức Taylor cấp cao
source: content/N2-multivariable-calculus/06-higher-derivatives/05-hder-multi-index.md
source_hash: "316067ba"
translator: agent
reviewed_by: ""
---

Với các cấp trên hai, các tổng theo các chỉ số $i_1, \dots, i_m$ trở nên dài. Theo @prop:hder-order-free, thứ tự của các chỉ số không quan trọng đối với một hàm thuộc lớp $C^m$; chỉ có số lần mỗi chỉ số xuất hiện là quan trọng. Các đa chỉ số ghi lại các số này.

::: definition def:multi-index (Đa chỉ số)
Một **đa chỉ số** độ dài $n$ là một dãy $\alpha = (\alpha_1, \dots, \alpha_n)$ các số nguyên $\alpha_i \ge 0$. Cấp của nó là $|\alpha| = \alpha_1 + \dots + \alpha_n$, và giai thừa của nó là $\alpha! = \alpha_1! \cdots \alpha_n!$. Với $\mathbf{h} \in \mathbb{R}^n$ ta viết $\mathbf{h}^\alpha = h_1^{\alpha_1} \cdots h_n^{\alpha_n}$. Với một hàm $f$ thuộc lớp $C^{|\alpha|}$ ta viết
$$ \partial^\alpha f = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n} f , $$
là đạo hàm riêng với $\alpha_i$ lần lấy đạo hàm theo $x_i$ với mỗi $i$, theo thứ tự bất kỳ.
:::

::: lean def:multi-index
:::

Chẳng hạn, với hai biến, đa chỉ số $\alpha = (1, 2)$ có cấp $3$ và giai thừa $1! \, 2! = 2$, và $\mathbf{h}^\alpha = h k^2$ và $\partial^\alpha f = f_{xyy}$ với $\mathbf{h} = (h, k)$. Đa chỉ số $(0, 0)$ cho $\partial^{(0,0)} f = f$. @fig:hder-multi-index-grid vẽ các đa chỉ số cấp không quá 3 với hai biến.

::: figure fig:hder-multi-index-grid {fig=n2-multi-index-grid width=0.55}
Các đa chỉ số $\alpha = (\alpha_1, \alpha_2)$ cấp không quá 3 với hai biến, biểu diễn bằng các điểm của một lưới. Mỗi điểm mang đơn thức $x^{\alpha_1} y^{\alpha_2}$ của nó. Các điểm cấp $m$ nằm trên đường thẳng $\alpha_1 + \alpha_2 = m$, và có $m + 1$ điểm như vậy.
:::

Số các đa chỉ số cấp $m$ với $n$ biến là số cách viết $m$ thành một tổng có thứ tự của $n$ số nguyên $\ge 0$, bằng $\binom{m + n - 1}{n - 1}$. Với hai biến số này là $m + 1$, như trong hình. Định lý đa thức, viết theo ký hiệu này, là
$$ (h_1 + \dots + h_n)^m = \sum_{|\alpha| = m} \frac{m!}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-multinomial}
Hệ số $m!/\alpha!$ đếm các dãy chỉ số $(i_1, \dots, i_m)$ trong đó mỗi $i$ xuất hiện $\alpha_i$ lần. Có $m!$ thứ tự của $m$ vị trí, và $\alpha_i!$ thứ tự của các vị trí chứa $i$ cho cùng một dãy.

::: lemma lem:hder-derivatives-along-segment (Các đạo hàm dọc theo một đoạn thẳng) {lean="none: phát biểu dùng đa chỉ số và các đạo hàm riêng theo đa chỉ số, mà thư viện này chưa định nghĩa"}
Cho $f$ thuộc lớp $C^m$ trên một tập mở $U \subseteq \mathbb{R}^n$, và cho $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ trên một khoảng mở các giá trị $t$ với $\mathbf{a} + t\mathbf{h} \in U$. Khi đó
$$ \frac{\varphi^{(m)}(t)}{m!} = \sum_{|\alpha| = m} \frac{\partial^\alpha f(\mathbf{a} + t\mathbf{h})}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-phi-m}
:::

::: proof
Ta chứng minh bằng quy nạp theo $j \le m$ rằng
$$ \varphi^{(j)}(t) = \sum_{i_1, \dots, i_j = 1}^{n} h_{i_1} \cdots h_{i_j} \, \partial_{i_j} \cdots \partial_{i_1} f(\mathbf{a} + t\mathbf{h}) . $$
Với $j = 0$ đây là định nghĩa của $\varphi$. Nếu nó đúng với $j < m$, mỗi số hạng là một hằng số nhân với một hàm $g(\mathbf{a} + t\mathbf{h})$ với $g$ thuộc lớp $C^1$. Theo @eq:chain-along-curve đạo hàm của nó là $\sum_{i} h_{i} \, \partial_{i} g(\mathbf{a} + t\mathbf{h})$, và điều này cho công thức với $j + 1$. Với $j = m$, nhóm các dãy $(i_1, \dots, i_m)$ theo đa chỉ số $\alpha$ đếm các chỉ số của chúng. Theo @prop:hder-order-free mọi dãy trong một nhóm cho cùng một đạo hàm $\partial^\alpha f$ và cùng một tích $\mathbf{h}^\alpha$, và theo phép đếm ở trên một nhóm có $m!/\alpha!$ dãy. Chia cho $m!$.
:::

Với bổ đề này, định lý của N1 mở rộng cho mọi cấp, theo cùng cách như trong @sec:hder-taylor.

::: theorem thm:taylor-higher-order-rn (Công thức Taylor cấp $k$) {lean="none: phát biểu dùng đa chỉ số và các đạo hàm riêng theo đa chỉ số, mà thư viện này chưa định nghĩa"}
Cho $U \subseteq \mathbb{R}^n$ mở, $k \ge 1$, và $[\mathbf{a}, \mathbf{a} + \mathbf{h}] \subseteq U$.

1. Nếu $f$ thuộc lớp $C^{k+1}$ trên $U$, tồn tại một điểm $\mathbf{c}$ trên đoạn thẳng $[\mathbf{a}, \mathbf{a} + \mathbf{h}]$ sao cho
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + \sum_{|\alpha| = k + 1} \frac{\partial^\alpha f(\mathbf{c})}{\alpha!} \, \mathbf{h}^\alpha . $$ {#eq:hder-taylor-k-lagrange}
2. Nếu $f$ thuộc lớp $C^k$ trên $U$, thì khi $\mathbf{h} \to \mathbf{0}$
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + o(\lVert \mathbf{h} \rVert^k) . $$ {#eq:hder-taylor-k-peano}
:::

::: proof
1. Hàm $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ khả vi $k + 1$ lần trên một khoảng mở chứa $[0, 1]$. Theo @thm:taylor-lagrange tồn tại $\tau \in (0, 1)$ sao cho
$$ \varphi(1) = \sum_{m=0}^{k} \frac{\varphi^{(m)}(0)}{m!} + \frac{\varphi^{(k+1)}(\tau)}{(k+1)!} . $$
Thay mỗi số hạng bằng @eq:hder-phi-m, và đặt $\mathbf{c} = \mathbf{a} + \tau\mathbf{h}$.
2. Lấy một quả cầu $B(\mathbf{a}, r) \subseteq U$ và $\lVert \mathbf{h} \rVert < r$. Phần 1 với $k - 1$ thay cho $k$ (với $k = 1$ đây là định lý giá trị trung bình (@prop:chain-mvt-scalar)) cho một điểm $\mathbf{c}$ trên đoạn thẳng sao cho
$$ f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \frac{\partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha + \sum_{|\alpha| = k} \frac{\partial^\alpha f(\mathbf{c}) - \partial^\alpha f(\mathbf{a})}{\alpha!} \, \mathbf{h}^\alpha . $$
Mỗi tọa độ thỏa mãn $|h_i| \le \lVert \mathbf{h} \rVert$, nên $|\mathbf{h}^\alpha| \le \lVert \mathbf{h} \rVert^k$ với $|\alpha| = k$. Vì $\alpha! \ge 1$, tổng cuối cùng không vượt quá $\lVert \mathbf{h} \rVert^k$ nhân với $\sum_{|\alpha| = k} |\partial^\alpha f(\mathbf{c}) - \partial^\alpha f(\mathbf{a})|$, và tổng hữu hạn số hạng này dần tới 0 khi $\mathbf{h} \to \mathbf{0}$, do tính liên tục của các đạo hàm cấp $k$ tại $\mathbf{a}$.
:::

Với $k = 2$, tổng theo $|\alpha| = 2$ là $\tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h}$, và định lý cho lại @thm:taylor-second-order-rn với độ trơn cao hơn một cấp ở phần 1. Với hai biến, các số hạng cấp $m$ là
$$ \sum_{j=0}^{m} \frac{1}{j! \, (m - j)!} \, \frac{\partial^m f}{\partial x^j \, \partial y^{m-j}}(\mathbf{a}) \, h^j k^{m-j} = \frac{1}{m!} \sum_{j=0}^{m} \binom{m}{j} \frac{\partial^m f}{\partial x^j \, \partial y^{m-j}}(\mathbf{a}) \, h^j k^{m-j} , $$
với các hệ số nhị thức của N1.

::: example ex:hder-taylor-three (Một đa thức Taylor cấp ba)
Cho $f(x, y) = e^x \cos y$ tại gốc tọa độ. Các đạo hàm cấp 3 là $f_{xxx} = e^x \cos y$, $f_{xxy} = -e^x \sin y$, $f_{xyy} = -e^x \cos y$ và $f_{yyy} = e^x \sin y$, với các giá trị $1, 0, -1, 0$ tại gốc tọa độ. Các đa chỉ số $(3, 0)$ và $(1, 2)$ có giai thừa $6$ và $2$. Vậy các số hạng cấp 3 là $x^3/6 - xy^2/2$, và
$$ T_3(x, y) = 1 + x + \tfrac12 (x^2 - y^2) + \tfrac16 (x^3 - 3xy^2) . $$
Tại $(0.1, 0.2)$ đa thức này cho $1.0831667$, so với giá trị $1.0831411$ của $f$. Sai số đã giảm từ $0.0019$ đối với $T_2$ xuống $0.000026$.
:::

::: check chk:hder-multi-index
1. Liệt kê các đa chỉ số cấp 2 với ba biến, cùng với giai thừa của chúng. Có bao nhiêu đa chỉ số như vậy?
2. Trong đa thức Taylor cấp 4 của một hàm hai biến, hệ số của $h^2 k^2$ là bao nhiêu?
:::
