---
title: "Chuỗi"
source: content/T5-local-fields/02-completions/03-lcmp-series.md
source_hash: "001e4695"
translator: agent
reviewed_by: ""
---

## Sự hội tụ

Trong $\mathbb{R}$, các số hạng $\frac1n$ tiến tới 0 mà tổng $\sum \frac1n$ là vô hạn. Trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes, điều này không thể xảy ra. T2 đã chứng minh như vậy cho $\mathbb{Q}_p$ (@lem:padl-terms). Chứng minh tổng quát cũng thế, và ta thêm một khẳng định về thứ tự các số hạng.

::: proposition prop:lcmp-series (Chuỗi có các số hạng tiến tới 0)
Cho $K$ đầy đủ với một giá trị tuyệt đối phi Archimedes, và cho $a_0, a_1, a_2, \ldots \in K$.

1. Chuỗi $\sum a_n$ hội tụ khi và chỉ khi $a_n \to 0$. Khi đó $\lvert \sum a_n \rvert \leq \max_n \lvert a_n \rvert$, và dấu bằng xảy ra nếu có đúng một số hạng có giá trị tuyệt đối lớn nhất.
2. Nếu chuỗi hội tụ và $n \mapsto \sigma(n)$ là một song ánh của tập chỉ số thì $\sum a_{\sigma(n)}$ hội tụ tới cùng một tổng.
:::

::: proof
1. Đặt $s_n = a_0 + \cdots + a_n$. Nếu $s_n \to s$ thì $a_n = s_n - s_{n - 1} \to 0$. Ngược lại, giả sử $a_n \to 0$. Cho $\varepsilon > 0$, và chọn $N$ sao cho $\lvert a_i \rvert \leq \varepsilon$ với mọi $i > N$. Với $m > n \geq N$,
$$ \lvert s_m - s_n \rvert = \lvert a_{n + 1} + \cdots + a_m \rvert \leq \max_{n < i \leq m} \lvert a_i \rvert \leq \varepsilon . $$ {#eq:lcmp-cauchy}
Vậy các tổng riêng tạo thành một dãy Cauchy, và chúng hội tụ. Đặt $M = \max_n \lvert a_n \rvert$, giá trị này tồn tại vì $a_n \to 0$. Mọi tổng riêng thỏa mãn $\lvert s_n \rvert \leq M$, và giới hạn cũng vậy. Nếu có đúng một số hạng $a_j$ với $\lvert a_j \rvert = M$ thì tổng của các số hạng khác có giá trị tuyệt đối nhỏ hơn $M$, vì giá trị tuyệt đối lớn nhất của chúng nhỏ hơn $M$. Khi đó $\lvert s \rvert = M$ theo @eq:padl-isosceles.

2. Lấy $\varepsilon$ và $N$ như trong phần 1, và gọi $s$ là tổng. Theo @eq:lcmp-cauchy, $\lvert s - s_N \rvert \leq \varepsilon$. Với $n$ đủ lớn, các chỉ số $\sigma(0), \ldots, \sigma(n)$ chứa tất cả các số $0, \ldots, N$. Các số hạng khác trong số đó có $\lvert a_i \rvert \leq \varepsilon$. Vậy $a_{\sigma(0)} + \cdots + a_{\sigma(n)}$ khác $s_N$ nhiều nhất là $\varepsilon$, và khác $s$ nhiều nhất là $\varepsilon$.
:::

::: lean prop:lcmp-series
:::

Nếu $K$ không đầy đủ thì một chuỗi có các số hạng tiến tới 0 có tổng trong $\hat K$, và tổng này có thể nằm ngoài $K$.

::: example ex:lcmp-geometric (Chuỗi hình học)
Giả sử $\lvert x \rvert < 1$. Khi đó $(1 - x)(1 + x + \cdots + x^n) = 1 - x^{n + 1} \to 1$, nên
$$ \sum_{n \geq 0} x^n = \frac{1}{1 - x} . $$ {#eq:lcmp-geometric}
Trong $\mathbb{Q}_3$ với $x = -3$, các tổng riêng là $1, -2, 7, -20, 61, \ldots$ và tổng là $\frac14$. @fig:lcmp-series cho thấy các tổng riêng này. Ta có $\frac14 - s_n = \frac{(-3)^{n + 1}}{4}$, nên mỗi số hạng mới đưa tổng riêng vào một đĩa có bán kính nhỏ hơn 3 lần. Trong $\mathbb{R}$, nhiều bước nhỏ cộng lại có thể thành một bước lớn. Ở đây, một tổng của các bước có độ lớn nhiều nhất là $r$ vẫn ở trong đĩa bán kính $r$.
:::

::: figure fig:lcmp-series {fig=t5-lcmp-series width=0.95}
Các tổng riêng $s_0 = 1$, $s_1 = -2$, $s_2 = 7$, $s_3 = -20$ của $\sum (-3)^n$ trong $\mathbb{Z}_3$. Mỗi thanh là một đĩa và được cắt thành ba đĩa có bán kính tiếp theo. Đĩa được tô trong hàng $n$ có tâm $\frac14$ và bán kính $3^{-n - 1}$. Mọi tổng riêng từ $s_n$ trở đi nằm trong đĩa này.
:::

::: example ex:lcmp-diverge (Các số hạng không tiến tới 0)
Trong $\mathbb{Q}_3$, các số hạng $\frac1n$ có $\lvert \frac1n \rvert \geq 1$, nên $\sum \frac1n$ cũng phân kỳ ở đó. Trong $\mathbb{F}_3((t))$, trường của @sec:lcmp-laurent, cùng công thức này không có nghĩa, vì $3 = 0$. Chuỗi $\sum 2^n$ hội tụ trong $\mathbb{Q}_2$, với tổng $\frac{1}{1 - 2} = -1$. Trong $\mathbb{Q}_3$, nó phân kỳ, vì $\lvert 2^n \rvert = 1$ với mọi $n$.
:::

## Chuỗi kép và tích

Ta thường có các số hạng $b_{ij}$ với hai chỉ số và muốn cộng chúng theo hàng hoặc theo cột. Để làm như vậy, chỉ biết rằng mỗi hàng và mỗi cột tiến tới 0 là chưa đủ.

::: lemma lem:lcmp-double-series (Chuỗi kép)
Cho $K$ đầy đủ với một giá trị tuyệt đối phi Archimedes. Với $i, j \geq 0$, cho $b_{ij} \in K$, và giả sử với mỗi $\varepsilon > 0$ chỉ có hữu hạn cặp $(i, j)$ thỏa mãn $\lvert b_{ij} \rvert > \varepsilon$. Khi đó chuỗi $\sum_j b_{ij}$ với mỗi $i$, chuỗi $\sum_i b_{ij}$ với mỗi $j$, và các chuỗi của những tổng này đều hội tụ, và
$$ \sum_i \Bigl( \sum_j b_{ij} \Bigr) = \sum_j \Bigl( \sum_i b_{ij} \Bigr) . $$ {#eq:lcmp-double}
Cả hai vế đều là tổng của tất cả các $b_{ij}$, xếp theo thứ tự bất kỳ thành một chuỗi.
:::

::: proof
Với $i$ cố định, ta có $b_{ij} \to 0$ khi $j \to \infty$, nên $r_i = \sum_j b_{ij}$ tồn tại. Ta viết tất cả các cặp thành một dãy. Theo giả thiết, các số hạng tiến tới 0, nên chuỗi có một tổng $s$. Chỉ cần chứng tỏ $\sum_i r_i = s$, vì chứng minh cho các cột cũng như vậy.

Cho $\varepsilon > 0$, và chọn $N$ sao cho mọi cặp có $\lvert b_{ij} \rvert > \varepsilon$ đều có $i, j \leq N$. Đặt $S = \sum_{i, j \leq N} b_{ij}$, một tổng hữu hạn. Phần còn lại của chuỗi gồm các số hạng có độ lớn nhiều nhất là $\varepsilon$, nên $\lvert s - S \rvert \leq \varepsilon$. Với $n \geq N$, tổng $r_0 + \cdots + r_n$ khác $S$ một tổng của $n + 1$ chuỗi hội tụ mà các số hạng có độ lớn nhiều nhất là $\varepsilon$. Vậy $\lvert r_0 + \cdots + r_n - S \rvert \leq \varepsilon$, và $\lvert r_0 + \cdots + r_n - s \rvert \leq \varepsilon$.
:::

::: lean lem:lcmp-double-series
:::

::: pitfall pit:lcmp-rows (Các hàng và các cột tiến tới 0)
Đặt $b_{ii} = 1$, $b_{i, i + 1} = -1$ và mọi $b_{ij}$ khác bằng 0. Mỗi hàng và mỗi cột có nhiều nhất hai số hạng khác 0. Mọi tổng theo hàng bằng 0, nên tổng của chúng bằng 0. Cột đầu tiên có tổng 1 và mọi cột khác có tổng 0, nên tổng của các tổng theo cột bằng 1. Giả thiết của @lem:lcmp-double-series không được thỏa mãn, vì có vô hạn số hạng có giá trị tuyệt đối 1.
:::

::: corollary cor:lcmp-product (Tích của hai chuỗi)
Cho $K$ như trong bổ đề, và cho $a_n \to 0$ và $b_n \to 0$. Khi đó
$$ \Bigl( \sum_i a_i \Bigr) \Bigl( \sum_j b_j \Bigr) = \sum_{n \geq 0} \; \sum_{i + j = n} a_ib_j . $$ {#eq:lcmp-cauchy-product}
:::

::: proof
Gọi $M$ là một cận chung của mọi $\lvert a_i \rvert$ và $\lvert b_j \rvert$. Nếu $\lvert a_ib_j \rvert > \varepsilon$ thì $\lvert a_i \rvert > \frac{\varepsilon}{M}$ và $\lvert b_j \rvert > \frac{\varepsilon}{M}$ (với $M = 0$ thì không có gì để chứng minh). Điều này chỉ đúng với hữu hạn cặp. Theo bổ đề, tổng theo hàng, tức là vế trái, là tổng theo thứ tự bất kỳ. Ở vế phải, các cặp được xếp theo thứ tự của $i + j$.
:::

::: lean cor:lcmp-product
:::

Đối với các chuỗi số thực, sự hội tụ của hai thừa số chưa đủ để có công thức cuối cùng. Ở đây thì đủ. Trong @sec:lcmp-opening, ta đã dùng công thức này mà không nói ra: các tổng $c_n$ của @fig:lcmp-opening là các tổng bên trong của @eq:lcmp-cauchy-product.

::: check chk:lcmp-series
1. Tìm tổng của $1 + 5 + 25 + \cdots$ trong $\mathbb{Q}_5$ và bốn chữ số đầu của nó.
2. Cho $a_n \to 0$ trong $\mathbb{Q}_3$ với $\lvert a_0 \rvert = \lvert a_1 \rvert = 1$ và $\lvert a_n \rvert < 1$ với $n \geq 2$. Tổng có thể có giá trị tuyệt đối $\frac13$ không?
3. Chứng tỏ rằng $\sum_{n \geq 1} nx^{n - 1} = \frac{1}{(1 - x)^2}$ với $\lvert x \rvert < 1$ trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes.
:::
