---
title: Cùng cỡ
source: content/F1-proofs/10-cardinality/01-same-size.md
source_hash: "e07dff41"
translator: agent
reviewed_by: ""
---

Làm sao kiểm tra một hội trường có số ghế bằng số người mà không cần đếm? Hãy mời mọi người ngồi xuống. Nếu mỗi người có một ghế và không ghế nào trống, thì hai số đó bằng nhau. Bạn so sánh hai tập bằng cách ghép cặp các phần tử của chúng, và không hề dùng đến một con số nào. Phép ghép cặp đó là một song ánh từ tập những người tới tập các ghế. Ý tưởng này cũng dùng được cho các tập vô hạn, nơi ta không thể đếm.

## Các tập cùng lực lượng

::: definition def:equinumerous (Các tập cùng lực lượng)
Hai tập $A$ và $B$ là **cùng lực lượng**, hay có cùng cỡ, nếu có một song ánh $f \colon A \to B$. Ta viết $A \approx B$.
:::

::: lean def:equinumerous
:::

Để chứng minh $A \approx B$, bạn tìm một hàm $f \colon A \to B$ rồi chứng minh nó là đơn ánh và toàn ánh. Thường thì dễ hơn khi tìm một hàm $g \colon B \to A$ và kiểm tra $g \circ f = \operatorname{id}_A$ và $f \circ g = \operatorname{id}_B$; khi đó $f$ là một song ánh theo @thm:bijective-iff-inverse. Để chứng minh $A \not\approx B$, bạn phải chỉ ra rằng không có hàm nào từ $A$ tới $B$ là song ánh. Một hàm không phải là song ánh thì không chứng minh được gì.

::: example ex:card-small-sets (Các ví dụ hữu hạn)
1. $\{a, b, c\} \approx \{1, 2, 3\}$ nhờ song ánh $a \mapsto 1$, $b \mapsto 2$, $c \mapsto 3$. Giữa hai tập này có $3 \cdot 2 \cdot 1 = 6$ song ánh, và chỉ cần một là đủ.
2. $\{1, 2, 3\} \not\approx \{1, 2\}$. Một hàm từ $\{1, 2, 3\}$ tới $\{1, 2\}$ cho hai trong ba phần tử cùng một giá trị, nên nó không phải là đơn ánh. @sec:finite-sets chứng minh dạng phát biểu này trong trường hợp tổng quát.
3. $\varnothing \approx \varnothing$ nhờ hàm rỗng, và $\varnothing \not\approx \{1\}$, vì không có hàm nào từ $\{1\}$ tới $\varnothing$.
:::

::: example ex:card-hilbert-hotel (Khách sạn viết bằng ký hiệu)
Cho $P = \{1, 2, 3, \dots\}$ là tập các số nguyên dương. Lần chuyển phòng thứ nhất trong khách sạn Hilbert là hàm $s \colon P \to P \setminus \{1\}$, $s(n) = n + 1$. Nó là đơn ánh, vì $n + 1 = n' + 1$ cho $n = n'$. Nó là toàn ánh, vì mỗi $m \geq 2$ bằng $s(m - 1)$ với $m - 1 \in P$. Vậy $P \approx P \setminus \{1\}$. Tập $P$ có cùng cỡ với một phần của chính nó, phần thiếu đi một phần tử.
:::

::: example ex:card-even-numbers (Các số chẵn)
Cho $E = \{0, 2, 4, \dots\}$ là tập các số tự nhiên chẵn. Hàm $d \colon \mathbb{N} \to E$, $d(n) = 2n$, là một song ánh: hàm ngược của nó là $m \mapsto m / 2$, hàm này đưa $E$ tới $\mathbb{N}$. Vậy $\mathbb{N} \approx E$, dù $E$ thiếu mọi số lẻ.
:::

::: example ex:card-integers (Các số nguyên)
Liệt kê các số nguyên theo thứ tự $0, 1, -1, 2, -2, 3, -3, \dots$. Vị trí của mỗi số nguyên trong danh sách cho ta hàm $z \colon \mathbb{N} \to \mathbb{Z}$,
$$ z(n) = \begin{cases} n/2 & \text{nếu } n \text{ chẵn}, \\ -(n + 1)/2 & \text{nếu } n \text{ lẻ}. \end{cases} $$
Như vậy $z(0) = 0$, $z(1) = -1$, $z(2) = 1$, $z(3) = -2$, $z(4) = 2$. Các số chẵn đi tới các số nguyên $\geq 0$, và các số lẻ đi tới các số nguyên âm. Trên mỗi phần trong hai phần đó, $z$ là một hàm bậc nhất có hàm ngược: $k \mapsto 2k$ với $k \geq 0$ và $k \mapsto -2k - 1$ với $k < 0$. Ghép lại, chúng cho hàm ngược của $z$, nên $z$ là một song ánh và $\mathbb{N} \approx \mathbb{Z}$.
:::

Trong mỗi ví dụ, một tập vô hạn có cùng cỡ với một tập con thực sự của chính nó. Điều này không thể xảy ra với một tập hữu hạn, như @sec:finite-sets chứng minh, và đó là điều bất ngờ đầu tiên của chủ đề này.

## Khoảng và đường thẳng

Song ánh giữa các tập số thực có thể thay đổi độ dài của một khoảng, và thậm chí có thể kéo giãn một khoảng bị chặn ra phủ cả đường thẳng.

::: example ex:card-intervals (Hai khoảng)
Cho các số thực $a < b$ và $c < d$. Hàm $f(x) = c + \frac{d - c}{b - a}(x - a)$ là hàm bậc nhất với $f(a) = c$ và $f(b) = d$. Nó đồng biến, nó đưa $(a, b)$ lên $(c, d)$, và hàm ngược của nó là $y \mapsto a + \frac{b - a}{d - c}(y - c)$. Vậy hai khoảng mở bất kỳ đều cùng lực lượng. Chẳng hạn, $(0, 1) \approx (-1, 1)$ nhờ $x \mapsto 2x - 1$, và $(0, 1) \approx (0, 100)$ nhờ $x \mapsto 100x$.
:::

::: example ex:card-interval-line (Một khoảng và đường thẳng)
Hàm $k \colon \mathbb{R} \to (-1, 1)$, $k(t) = \frac{t}{1 + \lvert t \rvert}$, là một song ánh. Trước hết, $\lvert k(t) \rvert = \frac{\lvert t \rvert}{1 + \lvert t \rvert} < 1$, nên $k(t)$ nằm trong $(-1, 1)$. Tiếp theo, cho $h \colon (-1, 1) \to \mathbb{R}$, $h(s) = \frac{s}{1 - \lvert s \rvert}$, hàm này xác định vì $\lvert s \rvert < 1$. Vì $1 - \lvert k(t) \rvert = \frac{1}{1 + \lvert t \rvert}$, ta được
$$ h(k(t)) = \frac{t}{1 + \lvert t \rvert} \cdot (1 + \lvert t \rvert) = t . $$
Tương tự, $1 + \lvert h(s) \rvert = \frac{1}{1 - \lvert s \rvert}$, nên $k(h(s)) = s$. Do đó $h$ là hàm ngược của $k$, và $\mathbb{R} \approx (-1, 1)$. Cùng với @ex:card-intervals, đường thẳng $\mathbb{R}$ có cùng cỡ với mỗi khoảng mở.
:::

@fig:interval-to-line cho một hình ảnh của một song ánh khác từ $(-1, 1)$ lên $\mathbb{R}$. Uốn khoảng thành một nửa đường tròn rồi chiếu nó từ tâm đường tròn xuống đường thẳng. Các điểm gần hai đầu của khoảng đi rất xa trên đường thẳng.

::: figure fig:interval-to-line {fig=f1-interval-to-line width=0.8}
Một song ánh từ $(-1, 1)$ lên $\mathbb{R}$ bằng phép chiếu. Điểm $s$ của khoảng rơi xuống điểm $P$ của nửa dưới đường tròn tâm $C = (0, 1)$, bán kính 1. Tia từ $C$ qua $P$ cắt đường thẳng tại $s / \sqrt{1 - s^2}$. Mỗi điểm của đường thẳng được chạm tới đúng một lần.
:::

## Cùng cỡ là một quan hệ tương đương

::: proposition prop:card-equinumerous-equivalence (Cùng lực lượng là một quan hệ tương đương)
Với mọi tập $A$, $B$ và $C$:

1. $A \approx A$;
2. nếu $A \approx B$ thì $B \approx A$;
3. nếu $A \approx B$ và $B \approx C$ thì $A \approx C$.
:::

::: proof
1. Hàm đồng nhất $\operatorname{id}_A$ là một song ánh từ $A$ tới $A$.
2. Cho $f \colon A \to B$ là một song ánh. Theo @thm:bijective-iff-inverse, nó có hàm ngược $f^{-1} \colon B \to A$, và $f^{-1}$ là một song ánh, vì $f$ là hàm ngược của nó.
3. Cho $f \colon A \to B$ và $g \colon B \to C$ là các song ánh. Khi đó $g \circ f \colon A \to C$ là một song ánh theo @cor:fun-comp-bijective.
:::

::: lean prop:card-equinumerous-equivalence
:::

Mệnh đề nói rằng $\approx$ có ba tính chất của một quan hệ tương đương (@def:equivalence-relation). Có một điểm khác: $\approx$ không phải là một quan hệ trên một tập cho trước, vì không có tập của mọi tập (@thm:russell). Trong thực hành, mệnh đề cho phép bạn dựng song ánh theo từng bước. Trong @ex:card-intervals và @ex:card-interval-line, ta đã có $(0, 1) \approx (-1, 1)$ và $(-1, 1) \approx \mathbb{R}$, nên $(0, 1) \approx \mathbb{R}$, nhờ hàm hợp $t \mapsto h(2t - 1)$.

::: pitfall pit:card-one-map
Để chứng minh $A \not\approx B$, tìm một hàm từ $A$ tới $B$ không phải là song ánh thì chưa đủ. Hàm $n \mapsto n + 1$ từ $\mathbb{N}$ tới $\mathbb{N}$ là đơn ánh và không là toàn ánh, nhưng $\mathbb{N} \approx \mathbb{N}$ nhờ hàm đồng nhất. Bạn phải chứng minh rằng không có song ánh nào, và chứng minh đó cần một lập luận về mọi hàm, như trong @thm:no-injection-succ và @thm:cantor-diagonal.
:::

::: pitfall pit:card-proper-subset
Với các tập hữu hạn, một tập con thực sự có ít phần tử hơn. Với các tập vô hạn, quy tắc này sai: $E \subsetneq \mathbb{N}$ nhưng $E \approx \mathbb{N}$ trong @ex:card-even-numbers. Một chứng minh về các tập vô hạn không được dùng “phần thì nhỏ hơn toàn thể”.
:::

::: check chk:card-same-size
1. Cho một song ánh từ $\{1, 2, 3, \dots\}$ tới $\mathbb{N}$.
2. Cho một song ánh từ $(0, 1)$ tới $(3, 7)$, và hàm ngược của nó.
3. Tính $k(3)$ và $h(-\frac12)$ với các hàm của @ex:card-interval-line.
:::
