---
title: Hoán vị không điểm bất động
source: content/D1-discrete-mathematics/05-inclusion-exclusion/03-derangements.md
source_hash: "8f5ad0cc"
translator: agent
reviewed_by: ""
---

Tại một bữa tiệc, $n$ vị khách gửi mũ ở cửa. Khi tiệc tan, các chiếc mũ được trả lại theo một thứ tự ngẫu nhiên. Trong $n!$ thứ tự đó, có bao nhiêu thứ tự mà không ai nhận lại mũ của mình? Câu hỏi này được P. R. de Montmort và N. Bernoulli đặt ra và giải quyết vào đầu thế kỷ mười tám, và đó là thành công lớn đầu tiên của nguyên lý bao hàm và loại trừ.

## Hoán vị không có điểm bất động

Đánh số các vị khách và các chiếc mũ của họ bằng $1, \dots, n$. Một cách trả mũ là một hoán vị $\sigma$ của $[n]$: khách $i$ nhận mũ $\sigma(i)$. Khách $i$ nhận lại mũ của mình khi $\sigma(i) = i$.

::: definition def:derangement (Hoán vị không điểm bất động)
Cho $\sigma$ là một hoán vị của một tập hữu hạn $A$. Một điểm bất động của $\sigma$ là một phần tử $a \in A$ với $\sigma(a) = a$. Một **hoán vị không điểm bất động** của $A$ là một hoán vị của $A$ không có điểm bất động nào. Ta ký hiệu $D_n$ là số hoán vị không điểm bất động của $[n]$.
:::

::: lean def:derangement
:::

Hoán vị đồng nhất của $[n]$ không phải là hoán vị không điểm bất động khi $n \ge 1$, vì mọi phần tử đều là điểm bất động. Hoán vị $\sigma$ của $[4]$ với $\sigma(1), \sigma(2), \sigma(3), \sigma(4) = 2, 1, 4, 3$, mà ta viết thành từ 2143 như ở Chương 2, là một hoán vị không điểm bất động. Từ 2134 thì không, vì $\sigma(3) = 3$. Hoán vị duy nhất của $\varnothing$ là hàm rỗng, và nó không có điểm bất động nào, nên $D_0 = 1$. Ngoài ra $D_1 = 0$, $D_2 = 1$ (từ 21) và $D_3 = 2$ (các từ 231 và 312). @fig:ie-hats liệt kê các hoán vị không điểm bất động của $[4]$.

::: figure fig:ie-hats {fig=d1-derangements-hats width=0.85}
Chín hoán vị không điểm bất động của $[4]$. Trong mỗi ô, một đoạn thẳng nối khách $i$ (ở trên) với chiếc mũ $\sigma(i)$ mà khách đó nhận (ở dưới), và không đoạn nào đi thẳng xuống. Các từ dưới các ô được xếp theo thứ tự từ điển.
:::

## Số đếm

::: theorem thm:derangement-count (Đếm các hoán vị không điểm bất động)
Với mọi $n \ge 0$,
$$ D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!} = n! \left( 1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \dots + \frac{(-1)^n}{n!} \right) . $$ {#eq:ie-derangements}
:::

::: proof
Gọi $U$ là tập các hoán vị của $[n]$, và với $i \in [n]$, gọi $A_i$ là tập các hoán vị có $\sigma(i) = i$. Các hoán vị không điểm bất động là các hoán vị không thuộc tập $A_i$ nào. Với $J \subseteq [n]$, một hoán vị thuộc $A_J$ khi nó giữ cố định mọi phần tử của $J$. Một hoán vị như thế chính là một hoán vị của $n - \lvert J \rvert$ phần tử còn lại, vì nó phải biến $[n] \setminus J$ lên chính nó. Vậy theo @thm:count-permutations, $\lvert A_J \rvert = (n - \lvert J \rvert)!$, chỉ phụ thuộc vào $\lvert J \rvert$. Theo @cor:ie-symmetric,
$$ D_n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)! = \sum_{k=0}^{n} (-1)^k \frac{n!}{k!} . $$
:::

::: lean thm:derangement-count
:::

Với $n = 4$, công thức cho $24 - 24 + 12 - 4 + 1 = 9$, khớp với @fig:ie-hats. Các giá trị đầu tiên được cho dưới đây.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $D_n$ | 1 | 0 | 1 | 2 | 9 | 44 | 265 | 1854 | 14833 |

Công thức này cũng cho một cách nhanh để đi từ một giá trị tới giá trị kế tiếp.

::: proposition prop:ie-derangement-step (Một hệ thức truy hồi đầu tiên)
Với $n \ge 1$, $D_n = n D_{n-1} + (-1)^n$.
:::

::: proof
Theo @eq:ie-derangements, $D_n$ là tổng của $(-1)^k n!/k!$ với $k = 0, \dots, n$. Các số hạng với $k \le n - 1$ bằng $n$ lần các số hạng của $D_{n-1}$, vì $n!/k! = n \cdot (n-1)!/k!$. Số hạng cuối cùng là $(-1)^n n!/n! = (-1)^n$.
:::

::: lean prop:ie-derangement-step
:::

Vậy $D_5 = 5 \cdot 9 - 1 = 44$ và $D_6 = 6 \cdot 44 + 1 = 265$. @exr:ie-derangement-recurrence chứng minh một hệ thức truy hồi thứ hai bằng phép đếm, không dùng công thức, và Chương 7 tìm lại công thức bằng một hàm sinh.

::: example ex:ie-fixed-points (Đúng $k$ điểm bất động)
Có bao nhiêu hoán vị của $[n]$ có đúng $k$ điểm bất động? Chọn tập $K$ các điểm bất động theo $\binom{n}{k}$ cách. Khi đó hoán vị phải di chuyển mọi phần tử của $[n] \setminus K$, và nó biến tập này lên chính nó, nên nó là một hoán vị không điểm bất động của một tập có $n - k$ phần tử. Theo quy tắc nhân, có $\binom{n}{k} D_{n-k}$ hoán vị như thế. Với $n = 4$, các số đếm ứng với $k = 0, 1, 2, 3, 4$ là $9$, $4 \cdot 2 = 8$, $6 \cdot 1 = 6$, $4 \cdot 0 = 0$ và $1$. Tổng của chúng bằng $24 = 4!$, đúng như phải thế, và không hoán vị nào có đúng $n - 1$ điểm bất động.
:::

Các kiểm thử của `examples/D1/sieve` tính $D_n$ bằng @prop:ie-derangement-step và so sánh với một phép đếm trên tất cả các hoán vị với $n \le 9$. Ví dụ trong cùng gói in ra

```text
[0 1 2 9 44 265 1854 14833 133496 1334961]
```

cho $D_1, \dots, D_{10}$.

::: check chk:ie-derangements
1. Liệt kê các hoán vị không điểm bất động của $[3]$ dưới dạng từ.
2. Tính $D_7$ từ bảng và @prop:ie-derangement-step.
3. Có bao nhiêu hoán vị của $[5]$ có đúng hai điểm bất động?
:::

## Tỉ lệ $1/e$ {#sec:ie-derangement-limit link=N1}

Phần này dùng số $e$ và [[exponential-function|hàm mũ]] của N1, và không phần nào sau đó trong chương phụ thuộc vào nó. Chia @eq:ie-derangements cho $n!$:
$$ \frac{D_n}{n!} = \sum_{k=0}^{n} \frac{(-1)^k}{k!} . $$
Vế phải là một tổng riêng của chuỗi của $\exp(-1) = 1/e$ (N1, @prop:elem-exp-one và @thm:exp-add). Nếu các chiếc mũ được trả lại theo một thứ tự ngẫu nhiên và mọi thứ tự đều đồng khả năng, thì $D_n / n!$ là xác suất để không ai nhận lại mũ của mình, và nó dần tới $1/e \approx 0.3679$.

::: proposition prop:ie-derangement-limit (Hoán vị không điểm bất động và $1/e$)
Với mọi $n \ge 1$,
$$ \left\lvert \frac{D_n}{n!} - \frac{1}{e} \right\rvert \le \frac{1}{(n+1)!} , $$
và $D_n$ là số nguyên gần $n!/e$ nhất.
:::

::: proof
Chuỗi $\sum_k (-1)^k / k!$ là một [[alternating-series|chuỗi đan dấu]] có các số hạng $1/k!$ giảm dần tới 0. Theo tiêu chuẩn Leibniz cho chuỗi đan dấu (N1, @thm:alternating-series-test), khoảng cách từ tổng $1/e$ của chuỗi tới tổng riêng tính đến $k = n$ không vượt quá số hạng tiếp theo, $1/(n+1)!$. Nhân với $n!$: $\lvert D_n - n!/e \rvert \le 1/(n+1)$, và số này nhỏ hơn $1/2$ khi $n \ge 2$. Với $n = 1$, $D_1 = 0$ và $1/e < 1/2$. Vậy không có số nguyên nào khác $D_n$ gần $n!/e$ bằng nó.
:::

::: lean prop:ie-derangement-limit
:::

@fig:ie-ratio cho thấy tỉ lệ này ổn định nhanh đến mức nào. Chỉ với 6 vị khách, xác suất để không ai nhận lại mũ của mình đã là $265/720 = 0.3681$, và với một trăm vị khách thì nó trùng với giá trị giới hạn tới hơn một trăm chữ số thập phân. Đáp số hầu như không phụ thuộc vào số khách, và điều này làm phần lớn mọi người ngạc nhiên khi gặp nó lần đầu.

::: figure fig:ie-ratio {fig=d1-derangement-ratio width=0.8}
Tỉ lệ $D_n / n!$ với $n = 1, \dots, 10$ và đường nét đứt ở mức $1/e$. Các tỉ lệ lần lượt nằm trên và dưới đường này, cách nó không quá $1/(n+1)!$.
:::
