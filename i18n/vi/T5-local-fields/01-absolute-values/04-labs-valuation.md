---
title: "Định giá"
source: content/T5-local-fields/01-absolute-values/04-labs-valuation.md
source_hash: "da2a785f"
translator: agent
reviewed_by: ""
---

## Từ độ lớn tới cấp

Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes. Khi các độ lớn nhân với nhau, các cấp của @sec:labs-opening cộng lại. Để từ độ lớn trở lại cấp, ta dùng lôgarit. Ta cố định một số $c > 1$ và đặt
$$ v(x) = -\log_c \lvert x \rvert \quad (x \neq 0), \qquad v(0) = \infty , \qquad \text{nên} \quad \lvert x \rvert = c^{-v(x)} . $$ {#eq:labs-valuation}
Các quy tắc cho $\lvert x \rvert$ trở thành
$$ v(xy) = v(x) + v(y) , \qquad v(x + y) \geq \min(v(x), v(y)) , $$ {#eq:labs-valuation-rules}
và trong quy tắc thứ hai, đẳng thức xảy ra nếu $v(x) \neq v(y)$. Vậy $v$ là một định giá theo nghĩa của @def:dede-valuation, và các giá trị của nó là các số thực. Ngược lại, mỗi định giá với giá trị thực cho một giá trị tuyệt đối phi Archimedes theo @eq:labs-valuation. Khi đổi cơ số $c$, định giá $v$ được nhân với một hằng số dương. Khi thay giá trị tuyệt đối bằng một giá trị tương đương, ta cũng thấy như vậy. Vậy một chỗ phi Archimedes chính là một định giá $v \neq 0$ với giá trị thực, nếu không phân biệt các định giá chỉ khác nhau một nhân tử dương.

::: pitfall pit:labs-sign (Cấp lớn nghĩa là độ lớn nhỏ)
Một số có định giá lớn thì nhỏ: $v_2(1024) = 10$ và $\lvert 1024 \rvert_2 = \frac{1}{1024}$. Đĩa đơn vị là $v(x) \geq 0$, và các không điểm của một hàm là các điểm mà tại đó định giá của hàm là dương.
:::

## Vành, iđêan và trường thặng dư

Đĩa đơn vị của $K$ là một vành, vì độ lớn của một tích là tích của các độ lớn và độ lớn của một tổng không vượt quá độ lớn lớn nhất của các số hạng. Ta đặt
$$ \mathcal{O}_K = \{x \in K : \lvert x \rvert \leq 1\} , \qquad \mathfrak{m}_K = \{x \in K : \lvert x \rvert < 1\} . $$ {#eq:labs-ring}
Theo @prop:dede-value-group, tập thứ nhất là một [[valuation-ring|vành định giá]] của $K$: với mỗi $x \neq 0$, nó chứa $x$ hoặc $x^{-1}$. Nó là một vành địa phương với iđêan tối đại $\mathfrak{m}_K$, và các phần tử khả nghịch của nó là các phần tử có độ lớn $1$. Vành, iđêan và các phần tử khả nghịch là các mức của $v$ (@fig:labs-same-ring).

::: figure fig:labs-same-ring {fig=t5-labs-same-ring width=0.85}
Các mức của một định giá $v$ với tập giá trị $\mathbb{Z}$. Đĩa $v \geq 0$ là vành $\mathcal{O}_K$, và đĩa $v \geq 1$ là iđêan $\mathfrak{m}_K$. Dải $v = 0$ giữa hai đĩa gồm các phần tử khả nghịch.
:::

::: definition def:labs-residue-field (Trường thặng dư)
Cho $K$ là một trường có giá trị tuyệt đối phi Archimedes. Vành $\mathcal{O}_K$ là vành định giá của $K$. Trường $k = \mathcal{O}_K/\mathfrak{m}_K$ là **trường thặng dư của một trường có giá trị tuyệt đối** $K$. Ta viết $\bar x \in k$ cho lớp của $x \in \mathcal{O}_K$.
:::

::: lean def:labs-residue-field
:::

Với giá trị tuyệt đối tầm thường, $\mathcal{O}_K = K$, $\mathfrak{m}_K = 0$ và $k = K$.

::: example ex:labs-residue-fields (Ba trường thặng dư)
- Lấy $K = \mathbb{Q}$ với $\lvert x \rvert_p$. Khi đó $\mathcal{O}_K$ gồm các phân số $\frac ab$ với $p \nmid b$. Ánh xạ $\mathcal{O}_K \to \mathbb{F}_p$, $\frac ab \mapsto \bar a\bar b^{-1}$, là toàn ánh với hạt nhân $\mathfrak{m}_K$. Vậy $k = \mathbb{F}_p$. Với $p = 5$, lớp của $\frac 23$ là $2 \cdot 2 = 4$, vì $\frac13 \equiv 2 \pmod 5$.
- Lấy $K = \mathbb{Q}_p$. Ta cũng có $k = \mathbb{F}_p$. Bổ sung đầy đủ không thêm lớp thặng dư mới nào, vì với mỗi $x \in \mathbb{Q}_p$ có một số hữu tỉ cách $x$ một khoảng nhỏ hơn $1$.
- Lấy $K = k((t))$ với một trường $k$ bất kỳ và với $\lvert f \rvert = c^{-\operatorname{ord}_0(f)}$. Khi đó $\mathcal{O}_K = k[[t]]$, và ánh xạ $f \mapsto f(0)$ cho thấy trường thặng dư là $k$.
:::

Hai phần tử $x, y \in \mathcal{O}_K$ có cùng lớp trong $k$ khi và chỉ khi $\lvert x - y \rvert < 1$. Vậy đĩa đơn vị đóng là hợp rời của các đĩa đơn vị mở, mỗi phần tử của $k$ ứng với một đĩa. Điều này giải thích số ba trong @fig:labs-tree. Nó cũng giải thích tam giác còn thiếu của @ex:labs-triangles. Nếu ba điểm của $\mathbb{Q}_2$ có các khoảng cách bằng nhau, ta có thể nhân với một lũy thừa của $2$ và chuyển một điểm về $0$. Khi đó cả ba nằm trong $\mathbb{Z}_2$ và đôi một cách nhau một khoảng bằng $1$, nên chúng thuộc ba lớp khác nhau modulo $2$. Nhưng chỉ có hai lớp.

Nếu $K$ có đặc số $p > 0$ thì $p = 0$ trong $\mathcal{O}_K$, và do đó cũng trong $k$. Nếu $K$ có đặc số $0$ thì đặc số của $k$ có thể là $0$ và cũng có thể là $p$. Trường hợp của $\mathbb{Q}_p$, với $0$ cho $K$ và $p$ cho $k$, được gọi là *đặc số hỗn hợp*.

## Rời rạc hoặc trù mật

Các độ lớn $\lvert K^\times \rvert = \{\lvert x \rvert : x \in K^\times\}$ tạo thành một nhóm con của nhóm các số thực dương. Qua $-\log_c$, nó trở thành [[value-group|nhóm giá trị]] $v(K^\times) \subseteq \mathbb{R}$. Ta dùng từ "nhóm giá trị" cho cả hai. Các nhóm con của $\mathbb{R}$ có hai loại.

::: proposition prop:labs-value-group (Rời rạc hoặc trù mật)
Cho $\Gamma \subseteq \mathbb{R}$ là một nhóm con của nhóm cộng. Khi đó hoặc $\Gamma = a\mathbb{Z}$ với đúng một $a \geq 0$, hoặc $\Gamma$ trù mật trong $\mathbb{R}$.
:::

::: proof
Cho $\Gamma \neq 0$. Khi đó $\Gamma$ có các phần tử dương. Gọi $a \geq 0$ là cận dưới đúng của chúng.

Xét trường hợp $a > 0$. Nếu $a \notin \Gamma$ thì có hai phần tử khác nhau của $\Gamma$ nằm giữa $a$ và $2a$, vì $a$ là cận dưới đúng và không đạt được. Hiệu của chúng là một phần tử của $\Gamma$ nằm giữa $0$ và $a$, và đây là một mâu thuẫn. Vậy $a \in \Gamma$. Với $\gamma \in \Gamma$, ta chọn $n \in \mathbb{Z}$ sao cho $0 \leq \gamma - na < a$. Hiệu này nằm trong $\Gamma$, nên nó bằng $0$. Vậy $\Gamma = a\mathbb{Z}$. Số $a$ là phần tử dương nhỏ nhất, nên nó là duy nhất, và $a\mathbb{Z}$ không trù mật.

Xét trường hợp $a = 0$. Với mỗi $\varepsilon > 0$, có $\gamma \in \Gamma$ với $0 < \gamma < \varepsilon$. Mọi khoảng có độ dài $\varepsilon$ đều chứa một bội của $\gamma$. Vậy $\Gamma$ trù mật.
:::

::: lean prop:labs-value-group
:::

Giá trị tuyệt đối được gọi là *rời rạc* nếu nó không tầm thường và $v(K^\times) = a\mathbb{Z}$ với $a > 0$. Khi đó ta có thể chọn nhân tử hằng số sao cho nhóm giá trị là $\mathbb{Z}$. Định giá đã chuẩn hóa này là một [[discrete-valuation|định giá rời rạc]], và ta viết $v_K$ cho nó. Một phần tử $\pi$ với $v_K(\pi) = 1$ là một [[uniformizer|phần tử đơn trị hóa]]. Mọi $x \in K^\times$ có dạng $x = \pi^nu$ với $n = v_K(x)$ và $\lvert u \rvert = 1$. Vành $\mathcal{O}_K$ là một vành định giá rời rạc, và các iđêan khác không của nó là $\pi^n\mathcal{O}_K$ với $n \geq 0$.

Nếu nhóm giá trị trù mật thì không có phần tử đơn trị hóa nào.

::: example ex:labs-dense (Một nhóm giá trị trù mật)
Cho $k$ là một trường và đặt $t_0 = t$. Với mỗi $n \geq 0$, ta thêm một căn bậc hai, $t_{n + 1}^2 = t_n$. Trường $K$ là hợp của các trường $k(t_0) \subset k(t_1) \subset k(t_2) \subset \cdots$. Trên $k(t_n)$, gọi $w_n(f)$ là cấp của $f$ tại $t_n = 0$, chia cho $2^n$. Vì $t_n = t_{n + 1}^2$, cấp tại $t_{n + 1} = 0$ gấp đôi cấp tại $t_n = 0$. Vậy $w_{n + 1}(f) = w_n(f)$ với $f \in k(t_n)$, và ta được một định giá $v$ trên $K$. Nhóm giá trị của nó là tập tất cả các phân số có mẫu số là một lũy thừa của $2$, và tập này trù mật trong $\mathbb{R}$. Trường thặng dư là $k$. Trong trường này, $\mathfrak{m}_K = \mathfrak{m}_K^2$, vì $t_n = t_{n + 1} \cdot t_{n + 1}$ và mọi phần tử của $\mathfrak{m}_K$ chia hết cho $t_n$ khi $n$ đủ lớn.
:::

Với một giá trị tuyệt đối không tầm thường, iđêan $\mathfrak{m}_K$ là iđêan chính khi và chỉ khi giá trị tuyệt đối là rời rạc. Nếu $\mathfrak{m}_K = \pi\mathcal{O}_K$ thì $\lvert \pi \rvert$ là độ lớn lớn nhất nhỏ hơn $1$, và $\pi \neq 0$. Vậy nhóm giá trị không trù mật. Chiều ngược lại ta đã thấy ở trên.

## Một chỗ là một vành

Một chỗ phi Archimedes cho một vành định giá, và không có thông tin nào bị mất.

::: proposition prop:labs-same-ring (Vành xác định chỗ)
Cho $\lvert x \rvert_1$ và $\lvert x \rvert_2$ là các giá trị tuyệt đối phi Archimedes trên một trường $K$, với các vành định giá $\mathcal{O}_1$ và $\mathcal{O}_2$.

1. Nếu $\mathcal{O}_1 \subseteq \mathcal{O}_2$ và $\mathcal{O}_2 \neq K$ thì hai giá trị tuyệt đối tương đương, và $\mathcal{O}_1 = \mathcal{O}_2$.
2. Hai giá trị tuyệt đối tương đương khi và chỉ khi $\mathcal{O}_1 = \mathcal{O}_2$.
:::

::: proof
1. Cả hai giá trị tuyệt đối đều không tầm thường, vì cả hai vành đều khác $K$. Cho $\lvert x \rvert_2 < 1$ và $x \neq 0$. Khi đó $\lvert x^{-1} \rvert_2 > 1$, nên $x^{-1} \notin \mathcal{O}_2$. Vậy $x^{-1} \notin \mathcal{O}_1$, và điều này có nghĩa là $\lvert x \rvert_1 < 1$. Vậy phần 3 của @prop:padl-equivalent đúng khi đổi chỗ hai giá trị tuyệt đối. Vậy chúng tương đương. Một lũy thừa của $\lvert x \rvert$ có cùng đĩa đơn vị, nên hai vành bằng nhau.

2. Ta đã thấy rằng các giá trị tuyệt đối tương đương có cùng một vành. Ngược lại, cho $\mathcal{O}_1 = \mathcal{O}_2$. Nếu vành này khác $K$, ta dùng phần 1. Nếu nó là $K$ thì $\lvert x \rvert \leq 1$ và $\lvert x^{-1} \rvert \leq 1$ với mọi $x \neq 0$. Vậy cả hai giá trị tuyệt đối đều tầm thường, và chúng bằng nhau.
:::

::: lean prop:labs-same-ring
:::

Phần 1 nói rằng không có vành nào khác thuộc loại này nằm giữa $\mathcal{O}_1$ và $K$. Thực ra không có vành nào nằm thực sự giữa $\mathcal{O}_K$ và $K$. Cho $R \subseteq K$ là một vành chứa $\mathcal{O}_K$ và chứa thêm một phần tử $y$ ở ngoài vành đó. Khi đó $\lvert y \rvert > 1$. Với mỗi $x \in K$, có $n$ với $\lvert x \rvert \leq \lvert y \rvert^n$. Vậy $xy^{-n} \in \mathcal{O}_K$ và $x \in R$. Ta dùng điều này trong @exr:labs-rank-two để tìm các vành định giá không đến từ giá trị tuyệt đối nào.

Vậy một chỗ phi Archimedes có ba cách mô tả: một lớp các giá trị tuyệt đối, một định giá thực (không phân biệt các định giá chỉ khác nhau một nhân tử dương), và một vành định giá.

::: check chk:labs-valuation
1. Lấy $K = \mathbb{Q}$ với $v = v_3$. Trong các số $\frac{9}{5}$, $\frac{5}{9}$, $\frac{10}{7}$, những số nào nằm trong $\mathcal{O}_K$, những số nào nằm trong $\mathfrak{m}_K$, và những số nào là phần tử khả nghịch của vành định giá? Tìm lớp của $\frac{10}{7}$ trong $\mathbb{F}_3$.
2. Nhóm giá trị của một trường có giá trị tuyệt đối chứa các độ lớn $\frac12$ và $\frac13$. Giá trị tuyệt đối có rời rạc không?
3. Cho $\lvert x \rvert_1 = \lvert x \rvert_5$ và $\lvert x \rvert_2 = \lvert x \rvert_5^2$ trên $\mathbb{Q}$. So sánh các vành định giá và các định giá đã chuẩn hóa của chúng.
:::
