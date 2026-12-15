---
title: "Đi qua gốc tọa độ"
source: content/S9-ratio-and-rate/09-proportional/03-through-the-origin.md
source_hash: "4775538c"
translator: agent
reviewed_by: ""
---

Một cặp giá trị $(x, y)$ là một điểm trên một lưới: đi sang ngang $x$ và đi lên $y$. Điểm $(0, 0)$, nơi hai trục gặp nhau, được gọi là gốc tọa độ của lưới. Ở Chương 4 các điểm của một vận tốc đều nằm trên một đường thẳng đi qua gốc tọa độ. Điều này đúng với mọi quan hệ tỉ lệ thuận.

## Một đường thẳng đi qua 0

::: proposition prop:prp-line (Đồ thị là một đường thẳng đi qua gốc tọa độ)
Cho $y = k \times x$, với $k$ lớn hơn 0. Khi đó các điểm $(x, y)$ nằm trên một đường thẳng đi qua gốc tọa độ. Với mỗi bước 1 sang ngang, đường thẳng đi lên $k$. Đường thẳng đi qua điểm $(1, k)$.
:::

::: proof
Với $x = 0$, $y = k \times 0 = 0$, nên gốc tọa độ nằm trên đồ thị. Với $x = 1$, $y = k$, nên $(1, k)$ nằm trên đồ thị. Lấy hai giá trị bất kỳ $x$ và $x + 1$. Các giá trị $y$ của chúng là $k \times x$ và $k \times x + k$, nên một bước 1 sang ngang đi lên $k$, dù bước đó bắt đầu ở đâu. Cũng vậy, một bước $\tfrac{1}{2}$ sang ngang đi lên $\tfrac{k}{2}$, và một bước $h$ sang ngang đi lên $k \times h$. Mọi bước sang ngang cùng độ dài đều đi lên cùng một lượng, nên đồ thị không bao giờ bị gãy: nó là một đường thẳng.
:::

@fig:prp-steps cho thấy các bước với $y = 1.5 \times x$. Mỗi bước đi 1 sang ngang và 1.5 lên trên, và các bước tạo thành một cầu thang dưới đường thẳng.

::: figure fig:prp-steps {fig=s9-prp-steps width=1}
Đồ thị của $y = 1.5 \times x$. Mỗi bước 1 sang ngang đi lên 1.5. Mọi bước đều như nhau, nên các điểm nằm trên một đường thẳng đi qua gốc tọa độ và qua $(1, 1.5)$.
:::

## Đọc $k$ từ một đồ thị

Điểm của đường thẳng ở trên $x = 1$ là $(1, k)$. Vậy bạn có thể đọc $k$ tại $x = 1$. Khi khó đọc điểm đó, hãy lấy một điểm bất kỳ $(x, y)$ của đường thẳng với $x$ khác 0, và chia: $k = y \div x$.

$k$ càng lớn thì đường thẳng càng đi lên nhiều cho mỗi bước sang ngang. Vậy $k$ lớn hơn cho một đường thẳng dốc hơn. @fig:prp-steep cho thấy ba đường thẳng.

::: figure fig:prp-steep {fig=s9-prp-steep width=1}
Ba quan hệ tỉ lệ thuận trên một lưới: $y = 0.5 \times x$, $y = x$ và $y = 2 \times x$. Cả ba đều đi qua gốc tọa độ. Ở trên $x = 1$ chúng ở 0.5, 1 và 2, là ba hệ số tỉ lệ. Hệ số càng lớn, đường thẳng càng dốc.
:::

::: example ex:prp-two-cars (Hai ô tô trên một đồ thị)
@fig:prp-compare cho thấy quãng đường của hai ô tô đi với vận tốc đều. Ô tô nào nhanh hơn, và nhanh hơn bao nhiêu?

Ô tô A đi qua điểm $(2, 160)$, nên hệ số của nó là $160 \div 2 = 80$: nó đi 80 km mỗi giờ. Ô tô B đi qua $(3, 180)$, nên hệ số của nó là $180 \div 3 = 60$. Ô tô A nhanh hơn $80 - 60 = 20$ km/h. Đường thẳng của nó là đường dốc hơn.
:::

::: figure fig:prp-compare {fig=s9-prp-compare width=1}
Quãng đường theo thời gian của hai ô tô đi với vận tốc đều. Ô tô A đi qua $(2, 160)$, và ô tô B đi qua $(3, 180)$. Đường thẳng của ô tô A dốc hơn, nên ô tô A nhanh hơn.
:::

## Mọi đường thẳng đi qua gốc tọa độ

Điều ngược lại cũng đúng: một đường thẳng đi qua gốc tọa độ luôn là đồ thị của một quan hệ tỉ lệ thuận.

::: proposition prop:prp-line-converse (Một đường thẳng đi qua gốc tọa độ là tỉ lệ thuận)
Cho các điểm $(x, y)$ của một quan hệ nằm trên một đường thẳng đi qua gốc tọa độ, và đường thẳng đó không phải là trục đứng. Khi đó $y$ tỉ lệ thuận với $x$.
:::

::: proof
Đường thẳng không phải là trục đứng, nên nó gặp đường thẳng đứng qua $x = 1$ tại một điểm. Gọi điểm đó là $(1, k)$. Theo @prop:prp-line, đồ thị của $y = k \times x$ là một đường thẳng đi qua $(0, 0)$ và $(1, k)$. Chỉ có một đường thẳng đi qua hai điểm cho trước. Vậy đường thẳng của quan hệ là đồ thị của $y = k \times x$, và mọi cặp đều có $y = k \times x$. Theo @prop:prp-equation, $y$ tỉ lệ thuận với $x$.
:::

::: pitfall pit:prp-straight-not-enough (Một đường thẳng là chưa đủ)
Một đường thẳng không đi qua gốc tọa độ không phải là đồ thị của một quan hệ tỉ lệ thuận. Chiếc taxi ở @sec:same-ratio-every-time có các điểm $(1, 7)$, $(2, 9)$ và $(3, 11)$. Chúng nằm trên một đường thẳng, nhưng đường thẳng gặp trục đứng tại 5, không phải tại 0. Hãy kiểm tra cả hai: một đường thẳng, và gốc tọa độ.
:::

::: check chk:prp-graph
1. Đường thẳng của một quan hệ tỉ lệ thuận đi qua $(4, 10)$. Hãy tìm $k$, và giá trị của $y$ tại $x = 6$.
2. Đường thẳng nào dốc hơn, $y = 3 \times x$ hay $y = 2.5 \times x$? Hãy đưa ra một lý do.
3. Một đường thẳng đi qua $(0, 0)$ và $(5, 3)$. Hãy viết phương trình của nó.
:::
