---
title: "Nghiệm và lớp"
source: content/T5-local-fields/11-hilbert-symbol/07-lqfm-classification.md
source_hash: "620ea63f"
translator: agent
reviewed_by: ""
---

Hạng, biệt thức và bất biến Hasse quyết định xem một dạng có nghiệm hay không, và chúng quyết định lớp của dạng đó. Ta bắt đầu với các giá trị của một dạng hạng $2$.

::: lemma lem:lqfm-binary-values (Các giá trị của một dạng hai biến) {lean="none: chứng minh cần ký hiệu như một điều kiện chuẩn, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$, cho $Q$ là một dạng không suy biến hạng $2$ trên $K$ và $x \in K^\times$. Khi đó
$$ Q \text{ biểu diễn } x \quad \text{khi và chỉ khi} \quad \bigl( x, -d(Q) \bigr) = \varepsilon(Q) . $$ {#eq:lqfm-binary-values}
Nếu $d(Q) \neq -1$ thì các số $x$ mà $Q$ biểu diễn lập thành hợp của đúng một nửa số lớp bình phương.
:::

::: proof
Cho $Q = \langle a, b \rangle$. Phương trình $ax_1^2 + bx_2^2 = x$ có nghiệm khi và chỉ khi $\langle xa, xb \rangle$ biểu diễn $x^2$, hay nói cách khác, biểu diễn $1$. Vậy điều kiện là $(xa, xb) = 1$. Theo các quy tắc cho ký hiệu, ta có $(xa, xb) = (x, x)(x, ab)(a, b) = (x, -ab)(a, b)$. Điều này chứng minh khẳng định thứ nhất. Nếu $-ab$ không phải là một bình phương thì trên $K^\times/K^{\times 2}$, ánh xạ $x \mapsto (x, -ab)$ nhận hai giá trị với số lần bằng nhau theo @thm:lqfm-symbol.
:::

::: theorem thm:lqfm-isotropy (Khi nào một dạng có nghiệm?) {lean="none: chứng minh cần các giá trị của dạng nhị phân và định lý giản ước Witt, mà thư viện này chưa phát biểu"}
Cho $Q$ là một dạng toàn phương không suy biến hạng $n \geq 1$ trên một trường địa phương $K$ có đặc số khác $2$, với $d = d(Q)$ và $\varepsilon = \varepsilon(Q)$. Khi đó $Q$ đẳng hướng khi và chỉ khi xảy ra một trong các trường hợp sau:

- hạng $n = 2$ và $d = -1$;
- hạng $n = 3$ và $\varepsilon = (-1, -d)$;
- hạng $n = 4$, và $d \neq 1$ hoặc $\varepsilon = (-1, -1)$;
- hạng $n \geq 5$.
:::

::: proof
*Kế hoạch.* Trường hợp hạng $3$ là một phép tính với một ký hiệu. Khi hạng bằng $4$, ta hỏi hai dạng hai biến có một giá trị chung hay không, và @lem:lqfm-binary-values biến câu hỏi này thành đại số tuyến tính trên $\mathbb{F}_2$. Khi hạng bằng $5$, ta tách ra một biến sao cho phần còn lại có $d \neq 1$.

*Hạng $1$ và $2$.* Với $n = 1$, không có nghiệm nào. Với $n = 2$, khẳng định là phần 2 của @prop:lqfm-isotropic.

*Hạng $3$.* Cho $Q = \langle a, b, c \rangle$. Theo @eq:lqfm-ternary, điều kiện là $(-ac, -bc) = 1$. Ta khai triển ký hiệu này. Các nhân tử $(-1, c)$, $(c, -1)$ và $(c, c)$ bằng nhau, nên chúng chỉ tính như một nhân tử $(-1, c)$, và ta được
$$ (-ac, -bc) = (-1, -1)\,(-1, abc)\,(a, b)(a, c)(b, c) = (-1, -d)\,\varepsilon . $$
Tích này bằng $1$ khi và chỉ khi $\varepsilon = (-1, -d)$.

*Hạng $4$, một giá trị chung.* Cho $Q = \langle a_1, a_2, a_3, a_4 \rangle$, và đặt $R = \langle a_1, a_2 \rangle$ và $S = \langle -a_3, -a_4 \rangle$. Ta khẳng định rằng $Q$ đẳng hướng khi và chỉ khi có một $x \in K^\times$ mà cả $R$ và $S$ đều biểu diễn. Nếu có một $x$ như vậy thì $R(y) = x = S(z)$ cho nghiệm $(y, z)$ của $Q$. Bây giờ cho $(y, z)$ là một nghiệm của $Q$, và $t = R(y) = S(z)$. Nếu $t \neq 0$, ta lấy $x = t$. Nếu $t = 0$ thì một trong hai dạng $R$ và $S$ có nghiệm, vì $y$ và $z$ không đồng thời bằng $0$. Dạng này là dạng phổ dụng, nên nó biểu diễn mỗi giá trị của dạng kia.

*Hạng $4$, đại số tuyến tính.* Đặt $r = -d(R) = -a_1a_2$ và $s = -d(S) = -a_3a_4$. Theo @lem:lqfm-binary-values, ta tìm một $x$ với
$$ (x, r) = \varepsilon(R) \quad \text{và} \quad (x, s) = \varepsilon(S) . $$ {#eq:lqfm-common-value}
Mỗi điều kiện trong hai điều kiện đều có nghiệm, vì mỗi dạng đều biểu diễn một phần tử nào đó.

- Nếu $r = 1$ thì điều kiện thứ nhất đúng với một $x$ và không phụ thuộc vào $x$. Vậy nó đúng với mọi $x$, và có một nghiệm chung. Trường hợp $s = 1$ cũng như vậy.
- Nếu $r$ và $s$ khác $1$ và $r \neq s$ thì @cor:lqfm-duality cho một nghiệm chung.
- Nếu $r = s \neq 1$ thì có nghiệm chung khi và chỉ khi $\varepsilon(R) = \varepsilon(S)$.

Nếu $d \neq 1$ thì $r \neq s$, vì $d = a_1a_2a_3a_4 = rs$. Vậy $Q$ đẳng hướng. Bây giờ cho $d = 1$, nên $r = s$. Trong trường hợp này, $Q$ đẳng hướng khi và chỉ khi $\varepsilon(R) = \varepsilon(S)$. Điều này cũng đúng với $r = s = 1$, vì khi đó cả hai dấu đều bằng $1$.

*Hạng $4$, dấu.* Giả sử $d = 1$, và đặt $D = a_1a_2 = a_3a_4$. Theo @eq:lqfm-hasse-sum, và theo @eq:lqfm-hasse-scale với $c = -1$ cho $S$, ta có $\varepsilon = \varepsilon(R)(a_3, a_4)(D, D)$ và $\varepsilon(S) = (a_3, a_4)(-1, -1)(-1, D)$. Vì $(D, D) = (D, -1)$ nên ta được $\varepsilon = \varepsilon(R)\,\varepsilon(S)\,(-1, -1)$. Vậy $\varepsilon(R) = \varepsilon(S)$ có nghĩa là $\varepsilon = (-1, -1)$.

*Hạng ít nhất là $5$.* Chỉ cần tìm một nghiệm với $n = 5$, vì ta có thể đặt các biến khác bằng $0$. Theo @lem:lqfm-binary-values, dạng $\langle a_1, a_2 \rangle$ biểu diễn ít nhất một nửa số lớp bình phương. Có ít nhất $4$ lớp, nên nó biểu diễn ít nhất $2$ lớp. Một trong các lớp đó là một lớp $a \neq d(Q)$. Theo @eq:lqfm-split, ta có $Q \cong \langle a \rangle \perp Q'$, trong đó $Q'$ có hạng $4$ và $d(Q') = a\,d(Q) \neq 1$. Vậy $Q'$ đẳng hướng, và $Q$ cũng vậy.
:::

Chứng minh này không dùng tính chất nào của trường thặng dư. Vậy nó cũng đúng với $\mathbb{Q}_2$ và các mở rộng của trường này.

::: example ex:lqfm-sums-of-squares (Tổng các bình phương)
Cho $Q_n = x_1^2 + \dots + x_n^2$ trên $\mathbb{Q}_p$. Khi đó $d = 1$ và $\varepsilon = 1$.

- Với $n = 3$: có nghiệm khi và chỉ khi $(-1, -1) = 1$. Điều này đúng với $p$ lẻ và sai với $p = 2$.
- Với $n = 4$: vì $d = 1$ nên điều kiện vẫn là $1 = (-1, -1)$. Vậy $x^2 + y^2 + z^2 + w^2$ có nghiệm với $p$ lẻ, và nó không có nghiệm trong $\mathbb{Q}_2$.
- Với $n = 5$: có nghiệm trong mỗi $\mathbb{Q}_p$. Trong $\mathbb{Q}_2$, một nghiệm là $(2, 1, 1, 1, \sqrt{-7})$, vì $4 + 1 + 1 + 1 = 7$ và $-7 \equiv 1 \pmod 8$.

Trên $\mathbb{R}$, không dạng $Q_n$ nào có nghiệm. Vậy trường hợp cuối cùng của định lý sai đối với $\mathbb{R}$.
:::

::: corollary cor:lqfm-values (Những số nào được biểu diễn?) {lean="none: chứng minh cần định lý về tính đẳng hướng, mà thư viện này chưa phát biểu"}
Cho $Q$ như trong định lý, và $a \in K^\times$. Khi đó $Q$ biểu diễn $a$ khi và chỉ khi xảy ra một trong các trường hợp sau:

- hạng $n = 1$ và $a = d$;
- hạng $n = 2$ và $(a, -d) = \varepsilon$;
- hạng $n = 3$, và $a \neq -d$ hoặc $\varepsilon = (-1, -d)$;
- hạng $n \geq 4$.

Đặc biệt, mỗi dạng có hạng ít nhất là $4$ đều là dạng phổ dụng.
:::

::: proof
Trường hợp $n = 1$ là hiển nhiên, và trường hợp $n = 2$ là bổ đề trên. Với $n \geq 3$, ta dùng @cor:lqfm-represents: ta hỏi $Q' = Q \perp \langle -a \rangle$ có đẳng hướng hay không. Với $n \geq 4$, hạng của $Q'$ ít nhất là $5$. Với $n = 3$, dạng $Q'$ có $d(Q') = -ad$ và $\varepsilon(Q') = \varepsilon \cdot (d, -a)$. Nếu $a \neq -d$ thì $d(Q') \neq 1$, và $Q'$ đẳng hướng. Nếu $a = -d$ thì điều kiện là $\varepsilon \cdot (d, d) = (-1, -1)$. Điều này có nghĩa là $\varepsilon = (-1, -1)(-1, d) = (-1, -d)$.
:::

Vậy một dạng hạng $3$ biểu diễn mọi lớp, hoặc mọi lớp trừ một lớp. Nếu nó không có nghiệm thì lớp còn thiếu là $-d$. Chẳng hạn, $x^2 + y^2 + z^2$ trên $\mathbb{Q}_2$ biểu diễn mỗi số không có dạng $-1$ nhân với một bình phương. Các số còn thiếu này là $4^m(8t + 7)$ với $m \in \mathbb{Z}$ và $t \in \mathbb{Z}_2$. Định lý về ba bình phương trong $\mathbb{Z}$, được chứng minh ở Chương 12, có cùng các ngoại lệ đó.

::: example ex:lqfm-ternary-places (Các dạng $\langle 1, 1, -a \rangle$)
Với những $a$ nào thì $x^2 + y^2 = az^2$ có nghiệm? Điều kiện là $(a, -1) = 1$. @fig:lqfm-ternary cho thấy các lớp $a$ có tính chất này tại năm chỗ. Với $p = 5$, cả bốn lớp đều tốt, vì $-1$ là một bình phương. Với $p = 3$ và $p = 7$, các lớp có định giá chẵn là tốt. Với $p = 2$, đó là các lớp $1$, $5$, $2$ và $10$. Với $a = 3$, các chỗ xấu là $2$ và $3$, như ta đã biết. Với $a = 105$, đó là $3$ và $7$. Chỗ $5$ là tốt, và chỗ $2$ là tốt vì $105 \equiv 1 \pmod 8$.
:::

::: figure fig:lqfm-ternary {fig=t5-lqfm-ternary width=0.95}
Các lớp bình phương $a$ tại các chỗ $2, 3, 5, 7$ và $\infty$. Một ô được tô đậm có nghĩa là $x^2 + y^2 = az^2$ có nghiệm trong trường này. Với $p = 3$ và $p = 7$, lớp $-1$ là lớp của các phần tử khả nghịch không phải là bình phương, còn với $p = 5$, lớp này là $2$.
:::

## Sự phân loại

::: theorem thm:lqfm-classification (Hạng, biệt thức và bất biến Hasse) {lean="none: chứng minh cần định lý về tính đẳng hướng, mà thư viện này chưa phát biểu"}
Cho hai dạng toàn phương không suy biến trên một trường địa phương $K$ có đặc số khác $2$. Chúng tương đương với nhau khi và chỉ khi chúng có cùng hạng, cùng biệt thức và cùng bất biến Hasse.
:::

::: proof
Các dạng tương đương có cùng các bất biến, theo @def:form-congruent và @thm:lqfm-hasse-invariant. Để chứng minh chiều ngược lại, giả sử $Q$ và $Q'$ có cùng hạng $n$, cùng $d$ và cùng $\varepsilon$. Ta quy nạp theo $n$. Với $n = 1$, cả hai dạng đều là $\langle d \rangle$.

Giả sử $n \geq 2$. Theo @cor:lqfm-values, các số mà một dạng biểu diễn chỉ phụ thuộc vào $n$, $d$ và $\varepsilon$. Vậy có một $a \in K^\times$ mà cả hai dạng đều biểu diễn. Theo @eq:lqfm-split, ta có $Q \cong \langle a \rangle \perp Q_1$ và $Q' \cong \langle a \rangle \perp Q_1'$. Cả $Q_1$ và $Q_1'$ đều có hạng $n - 1$ và biệt thức $ad$. Theo @eq:lqfm-remove-one, chúng có cùng bất biến Hasse $\varepsilon \cdot (a, ad)$. Theo giả thiết quy nạp, ta có $Q_1 \cong Q_1'$. Vậy $Q \cong Q'$.
:::

::: proposition prop:lqfm-existence (Những bất biến nào xuất hiện) {lean="none: chứng minh cần định lý về tính đẳng hướng, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$. Với $n \geq 1$, $d \in K^\times/K^{\times 2}$ và $\varepsilon \in \{1, -1\}$, luôn có một dạng hạng $n$ với các bất biến này, trừ hai trường hợp:

- hạng $n = 1$ và $\varepsilon = -1$;
- hạng $n = 2$, $d = -1$ và $\varepsilon = -1$.

Nếu $K^\times/K^{\times 2}$ có $N$ phần tử thì có $N$ lớp hạng $1$, $2N - 1$ lớp hạng $2$, và $2N$ lớp với mỗi hạng $n \geq 3$.
:::

::: proof
Với $n = 1$, ta có $\varepsilon = 1$ theo định nghĩa, và $\langle d \rangle$ có biệt thức $d$.

Cho $n = 2$. Nếu $d = -1$ thì dạng đó là $H$, và $\varepsilon(H) = 1$. Nếu $d \neq -1$ thì theo @thm:lqfm-symbol có một $a$ với $(a, -d) = \varepsilon$. Dạng $\langle a, ad \rangle$ có biệt thức $d$ và bất biến Hasse $(a, ad) = (a, -d) = \varepsilon$, theo @eq:lqfm-rules.

Cho $n = 3$. Ta chọn một lớp $a \neq -d$. Theo trường hợp $n = 2$, có một dạng $Q'$ hạng $2$ với $d(Q') = ad \neq -1$ và $\varepsilon(Q') = \varepsilon \cdot (a, ad)$. Khi đó $\langle a \rangle \perp Q'$ có các bất biến $d$ và $\varepsilon$.

Với $n \geq 4$, ta thêm $n - 3$ hệ số $1$ vào một dạng hạng $3$. Điều này không làm thay đổi $d$ và $\varepsilon$, vì $(1, c) = 1$. Số các lớp suy ra từ @thm:lqfm-classification.
:::

::: example ex:lqfm-counts (Số các lớp trên $\mathbb{Q}_p$)
Với $p$ lẻ, ta có $N = 4$. Vậy có $4$, $7$, $8$ và $8$ lớp với hạng $1$, $2$, $3$ và $4$. Với $p = 2$, ta có $N = 8$, và các số này là $8$, $15$, $16$ và $16$. Trên $\mathbb{R}$, có $n + 1$ lớp hạng $n$ theo @thm:form-sylvester.

@fig:lqfm-classes cho một dạng chéo với mỗi lớp trên $\mathbb{Q}_5$. Có $4$, $6$, $4$ và $1$ lớp không đẳng hướng với hạng từ $1$ đến $4$. Mỗi lớp đó là tổng của các dạng khác nhau trong danh sách $\langle 1 \rangle$, $\langle 2 \rangle$, $\langle 5 \rangle$, $\langle 10 \rangle$.
:::

::: figure fig:lqfm-classes {fig=t5-lqfm-classes width=1.0}
Các lớp dạng toàn phương trên $\mathbb{Q}_5$ theo hạng, biệt thức $d$ và bất biến Hasse $\varepsilon$, với một dạng chéo cho mỗi lớp. Các ô được tô đậm là các lớp không đẳng hướng. Các ô gạch chéo là những giá trị không xuất hiện. Khi hạng bằng $1$, đó là $\varepsilon = -1$, và khi hạng bằng $2$, đó là $d = -1 = 1$ với $\varepsilon = -1$.
:::

::: corollary cor:lqfm-anisotropic (Các dạng không đẳng hướng) {lean="none: chứng minh cần sự phân loại theo hạng, biệt thức và bất biến Hasse, mà thư viện này chưa phát biểu"}
Cho $K$ như trên, và cho $K^\times/K^{\times 2}$ có $N$ phần tử. Sai khác một phép tương đương, có $N$ dạng không đẳng hướng hạng $1$, $2(N - 1)$ dạng hạng $2$, $N$ dạng hạng $3$, và đúng một dạng hạng $4$. Không có dạng nào có hạng từ $5$ trở lên. Dạng hạng $4$ có $d = 1$ và $\varepsilon = -(-1, -1)$.
:::

::: proof
Đây là một phép đếm với @thm:lqfm-isotropy và @prop:lqfm-existence. Khi hạng bằng $2$, mọi lớp với $d \neq -1$ đều không đẳng hướng. Khi hạng bằng $3$, có một giá trị của $\varepsilon$ với mỗi $d$. Khi hạng bằng $4$, chỉ còn lại $d = 1$ với $\varepsilon = -(-1, -1)$.
:::

::: check chk:lqfm-classification
1. Những dạng nào sau đây có nghiệm trong $\mathbb{Q}_2$: $\langle 1, 1, 7 \rangle$, $\langle 3, 3, 3 \rangle$, $\langle 1, 1, 1, 5 \rangle$, $\langle 1, 1, 2, 2 \rangle$?
2. Hai dạng $\langle 1, 2, 3 \rangle$ và $\langle 1, 1, 6 \rangle$ có tương đương trên $\mathbb{Q}_2$, trên $\mathbb{Q}_3$ và trên $\mathbb{Q}_5$ hay không?
3. Dạng $\langle 1, 3, 3 \rangle$ trên $\mathbb{Q}_3$ không biểu diễn lớp nào?
:::
