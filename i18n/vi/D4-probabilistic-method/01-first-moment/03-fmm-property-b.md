---
title: Siêu đồ thị và tính chất B
source: content/D4-probabilistic-method/01-first-moment/03-fmm-property-b.md
source_hash: "cfa4b486"
translator: agent
reviewed_by: ""
---

Một đồ thị là một họ các tập 2 phần tử. Nhiều bài toán cần các tập lớn hơn, chẳng hạn các đường thẳng của một hình học hữu hạn hay các danh sách của một phép tô màu theo danh sách. Mục này tô màu các điểm của một họ như vậy sao cho không tập nào của họ là [[monochromatic]], và tìm xem cần bao nhiêu tập để chặn mọi cách tô màu.

## Siêu đồ thị

::: definition def:fmm-hypergraph (Siêu đồ thị)
Một **siêu đồ thị** $H = (V, E)$ là một tập hữu hạn $V$ gồm các điểm, còn gọi là các đỉnh, cùng với một tập $E$ gồm các tập con khác rỗng của $V$, gọi là các cạnh. Cho $k \ge 1$. Siêu đồ thị $H$ là một **siêu đồ thị k-đều** khi mọi cạnh có đúng $k$ điểm. Một **siêu đồ thị đều** là một siêu đồ thị $k$-đều với một $k$ nào đó.
:::

::: lean def:fmm-hypergraph
:::

Một siêu đồ thị 2-đều là một đồ thị đơn. Các đường thẳng của mặt phẳng qua 7 điểm trong @fig:fmm-fano tạo thành một siêu đồ thị 3-đều với 7 cạnh. Mọi tập con $k$ phần tử của một tập $n$ điểm tạo thành siêu đồ thị $k$-đều đầy đủ, với $\binom{n}{k}$ cạnh.

::: definition def:fmm-property-b (Tính chất B)
Một siêu đồ thị $H = (V, E)$ có **tính chất B** nếu có một cách tô $V$ bằng hai màu, đỏ và xanh, sao cho không cạnh nào đơn sắc. Một cách tô như vậy là tốt cho $H$.
:::

::: lean def:fmm-property-b
:::

Tên gọi này để vinh danh F. Bernstein (1908). Một đồ thị có tính chất B khi và chỉ khi nó là một [[bipartite-graph|đồ thị hai phía]]. Bỏ bớt cạnh vẫn bảo toàn tính chất B, nên ta hỏi một siêu đồ thị $k$-đều không có tính chất B có thể có ít cạnh đến mức nào.

::: definition def:fmm-m-k (Số $m(k)$)
Với $k \ge 2$, cho $m(k)$ là số cạnh nhỏ nhất của một siêu đồ thị $k$-đều không có tính chất B.
:::

::: lean def:fmm-m-k
:::

Tam giác không có phép tô hai màu nào trên các đỉnh của nó mà mọi cạnh đều có đủ hai màu, và mọi đồ thị có nhiều nhất 2 cạnh là một rừng, nên là đồ thị hai phía. Vậy $m(2) = 3$. Siêu đồ thị $k$-đều đầy đủ trên $2k - 1$ điểm không có tính chất B: trong mọi cách tô, có một màu chiếm ít nhất $k$ điểm, và các điểm này chứa một cạnh. Vậy $m(k) \le \binom{2k-1}{k} < 4^k$.

## Một cách tô màu ngẫu nhiên

::: theorem thm:fmm-property-b-lower (Erdős)
Cho $k \ge 2$. Mọi siêu đồ thị $k$-đều có ít hơn $2^{k-1}$ cạnh đều có tính chất B. Do đó $m(k) \ge 2^{k-1}$.
:::

::: proof
Cho $H = (V, E)$ là $k$-đều với $|E| < 2^{k-1}$. Tô mỗi điểm màu đỏ hoặc xanh bằng một đồng xu cân đối, một cách độc lập. Một cạnh $e$ là đơn sắc khi $k$ điểm của nó đều đỏ hoặc đều xanh, với xác suất $2 \cdot 2^{-k} = 2^{1-k}$. Cho $X$ là số cạnh đơn sắc. Theo @eq:fmm-mean-count,
$$
\mathbb{E} X = |E| \, 2^{1-k} < 1.
$$
Theo @eq:fmm-first-moment, $\mathbb{P}(X = 0) > 0$. Vậy có một cách tô không có cạnh đơn sắc nào, và $H$ có tính chất B.
:::

::: lean thm:fmm-property-b-lower
:::

Chứng minh cho nhiều hơn một cách tô. Một cách tô ngẫu nhiên là tốt với xác suất ít nhất $1 - |E| \, 2^{1-k}$. Nếu ta rút các cách tô cho đến khi được một cách tốt, số lần rút có phân phối hình học, với trung bình nhiều nhất là $1/(1 - |E| \, 2^{1-k})$.

::: algorithm alg:fmm-random-coloring (Tô màu ngẫu nhiên cho đến khi được một cách tốt)
```go file=examples/D4/propertyb/propertyb.go region=randomcoloring
// RandomColoring colors each point red or blue by a fair coin, and tries
// again while some edge is monochromatic, at most tries times. It returns the
// set of red points and the number of colorings drawn; ok is false when all
// tries failed.
func RandomColoring(rng *rand.Rand, h Hypergraph, tries int) (red uint64, used int, ok bool) {
    for used = 1; used <= tries; used++ {
        red = rng.Uint64() >> uint(64-h.N)
        if h.Monochromatic(red) == 0 {
            return red, used, true
        }
    }
    return 0, tries, false
}
```
:::

Phép thử của gói lấy một họ 5-đều gồm 15 cạnh ngẫu nhiên trên 20 điểm, nên cận nói rằng mỗi lần rút là tốt với xác suất ít nhất $1/16$. Trong $10\,000$ lần chạy với bộ sinh PCG(2, 0), số lần rút trung bình là khoảng $2.27$. Cận $|E| \, 2^{1-k}$ đếm hai lần một cách tô có hai cạnh xấu, nên xác suất thực sự để một lần rút là tốt lớn hơn nhiều.

## Một siêu đồ thị ngẫu nhiên

::: theorem thm:fmm-property-b-upper (Erdős) {lean="none: a random choice of edges and an optimization in `n`, with an asymptotic constant; the proof is long"}
Với mọi $k \ge 2$, $m(k) < k^2 2^k$. Hơn nữa $m(k) \le (1 + o(1)) \frac{\sqrt e \ln 2}{2} k^2 2^k$ khi $k \to \infty$.
:::

::: proof
Đặt $v = k^2$ khi $k$ chẵn và $v = k^2 + 1$ khi $k$ lẻ. Khi đó $v = 2u$ là số chẵn, và $u \ge k$. Cho $V$ là một tập gồm $v$ điểm, và đặt
$$
p = \frac{2 \binom{u}{k}}{\binom{v}{k}}.
$$
Chọn các tập con $k$ phần tử $F_1, \dots, F_m$ của $V$, mỗi tập chọn đều trong tất cả $\binom{v}{k}$ tập như vậy, một cách độc lập. Cho phép lặp lại.

Cố định một cách tô $\chi$ của $V$ với $a$ điểm đỏ và $v - a$ điểm xanh. Một tập con $k$ phần tử chọn đều là đơn sắc dưới $\chi$ với xác suất $f(a)/\binom{v}{k}$, trong đó $f(a) = \binom{a}{k} + \binom{v-a}{k}$. Theo quy tắc Pascal, $f(a + 1) - f(a) = \binom{a}{k-1} - \binom{v-a-1}{k-1}$. Với $a < u$ ta có $a \le u - 1 < u \le v - a - 1$, nên $f(a + 1) \le f(a)$. Vì $f(a) = f(v - a)$, giá trị nhỏ nhất của $f$ là $f(u) = 2\binom{u}{k}$. Vậy mỗi $F_i$ là đơn sắc dưới $\chi$ với xác suất ít nhất $p$, và
$$
\mathbb{P}(\text{không có } F_i \text{ nào đơn sắc dưới } \chi) \le (1 - p)^m \le e^{-pm}.
$$
Có $2^v$ cách tô. Theo cận hợp (@thm:union-bound), xác suất để có một cách tô tốt cho mọi $F_i$ nhiều nhất là $2^v e^{-pm}$. Số này nhỏ hơn 1 khi $m > v \ln 2/p$. Lấy $m = \lfloor v \ln 2/p \rfloor + 1$. Khi đó có một cách chọn $F_1, \dots, F_m$ không có cách tô tốt nào. Các tập phân biệt trong chúng tạo thành một siêu đồ thị $k$-đều có nhiều nhất $m$ cạnh và không có tính chất B, nên $m(k) \le m$.

Còn lại là chặn dưới $p$. Ta có
$$
\frac{\binom{u}{k}}{\binom{v}{k}} = \prod_{i=0}^{k-1} \frac{u - i}{2u - i} = 2^{-k} \prod_{i=0}^{k-1} (1 - x_i), \qquad x_i = \frac{i}{v - i}.
$$
Vì $v - i \ge k^2 - k + 1$, mỗi $x_i \le (k - 1)/(k^2 - k + 1) < 1/k \le 1/2$. Ngoài ra $\sum_i x_i \le \frac{k(k-1)/2}{k^2 - k + 1} < \frac12$ và $\sum_i x_i^2 \le \frac1k \sum_i x_i < \frac{1}{2k}$. Với $0 \le x \le 1/2$, chuỗi $\ln(1 - x) = -x - x^2/2 - x^3/3 - \cdots$ ít nhất bằng $-x - \frac{x^2}{2}(1 + x + x^2 + \cdots) = -x - \frac{x^2}{2(1-x)} \ge -x - x^2$. Vậy $1 - x \ge e^{-x - x^2}$, và
$$
p \ge 2^{1-k} \exp\Big(-\sum_i x_i - \sum_i x_i^2\Big) \ge 2^{1-k} e^{-1/2 - 1/(2k)}.
$$
Do đó
$$
m \le \frac{v \ln 2}{p} + 1 \le (k^2 + 1) \ln 2 \cdot 2^{k-1} e^{1/2 + 1/(2k)} + 1.
$$ {#eq:fmm-property-b-upper}
Chia cho $k^2 2^k$. Với $k = 2$, thương là $\frac54 \cdot \frac{\ln 2}{2} e^{3/4} + \frac{1}{16} < 0.92 + 0.07 < 1$. Với $k \ge 3$, thương nhiều nhất là $\frac{10}{9} \cdot \frac{\ln 2}{2} e^{2/3} + \frac{1}{72} < 0.77$. Vậy $m(k) < k^2 2^k$. Khi $k \to \infty$, $(k^2 + 1)/k^2 \to 1$ và $e^{1/(2k)} \to 1$, và điều này cho khẳng định thứ hai.
:::

Hằng số là $\sqrt e \ln 2/2 \approx 0.571$. Vậy hai cận của $m(k)$ chênh nhau một thừa số cỡ $k^2$. @fig:fmm-property-b vẽ chúng với $k$ nhỏ.

::: figure fig:fmm-property-b {fig=d4-fmm-property-b width=0.85}
Các cận của $m(k)/2^k$ trên thang lôgarit cơ số 2, với $k = 2, \dots, 14$. Đường nét đứt $1/2$ là cận dưới của @thm:fmm-property-b-lower. Các chấm là số $m$ trong chứng minh của @thm:fmm-property-b-upper, nằm giữa các đường cong $k^2$ và $0.571 k^2$. Các chấm rỗng là các giá trị thực $m(2) = 3$ và $m(3) = 7$.
:::

Chứng minh dùng được với mọi $k$, nhưng nó thô với $k$ nhỏ: nó cho $m(2) \le 9$, $m(3) \le 42$ và $m(4) \le 145$. Phép thử của gói rút các họ ngẫu nhiên gồm các tập 3 phần tử trên $v = 10$ điểm với bộ sinh PCG(3, 0). Trong 1000 họ có 42 cạnh, 944 họ không có tính chất B. Trong 1000 họ có 20 cạnh, 59 họ không có.

## Mặt phẳng Fano

Với $k = 3$ có một ví dụ nhỏ và nổi tiếng. Trên các thặng dư modulo 7, lấy bảy đường thẳng $\{i, i + 1, i + 3\}$. Các hiệu của $0, 1, 3$ là $\pm 1$, $\pm 2$, $\pm 3$, tức là mọi thặng dư khác không. Vậy hai điểm bất kỳ nằm trên đúng một đường thẳng, và hai đường thẳng cắt nhau tại nhiều nhất một điểm. Mỗi điểm nằm trên 3 đường thẳng, vì các đường thẳng qua nó phủ 6 điểm còn lại theo từng cặp.

::: figure fig:fmm-fano {fig=d4-fmm-fano width=0.9}
Mặt phẳng với 7 điểm và 7 đường thẳng, xem như một siêu đồ thị 3-đều không có tính chất B. (a) Các đường thẳng $\{i, i + 1, i + 3\}$ modulo 7: ba cạnh, ba đường trung tuyến và đường tròn. (b) Một cách tô với một đường thẳng đơn sắc, là đường thẳng màu xanh $\{0, 1, 3\}$. Trong cả 128 cách tô, không cách nào có ít hơn một đường thẳng đơn sắc.
:::

::: proposition prop:fmm-m3 (Giá trị của $m(3)$) {lean="none: `m(3) ≤ 7` is a finite check, but `m(3) ≥ 7` ranges over all vertex sets"}
Bảy đường thẳng của @fig:fmm-fano tạo thành một siêu đồ thị 3-đều không có tính chất B, và $m(3) = 7$.
:::

::: proof
Tô 7 điểm bằng màu đỏ và xanh, và cho $C$ là một lớp màu có ít nhất 4 điểm. Nếu $|C| \ge 5$, lớp còn lại có nhiều nhất 2 điểm. Có nhiều nhất $3 + 3 - 1 = 5$ đường thẳng đi qua một trong hai điểm cho trước, nên có một đường thẳng nằm trong $C$. Cho $|C| = 4$ và giả sử $C$ không chứa đường thẳng nào. Khi đó mỗi đường thẳng cắt $C$ tại nhiều nhất 2 điểm, nên 6 cặp điểm của $C$ nằm trên 6 đường thẳng phân biệt, mỗi đường chứa 2 điểm của $C$. Chúng cho 12 cặp gồm một điểm của $C$ và một đường thẳng qua điểm đó. Vì mỗi điểm nằm trên 3 đường thẳng, có đúng $4 \cdot 3 = 12$ cặp như vậy. Vậy đường thẳng thứ bảy không gặp $C$, và nó chính là lớp màu còn lại. Trong mọi trường hợp đều có một đường thẳng đơn sắc, và $m(3) \le 7$.

Để chứng minh $m(3) \ge 7$, cho $H$ là một siêu đồ thị 3-đều có nhiều nhất 6 cạnh và không có tính chất B. Ta có thể giả sử rằng bỏ đi một cạnh bất kỳ thì được tính chất B, và ta bỏ các điểm không nằm trên cạnh nào. Khi đó mỗi điểm nằm trên ít nhất 2 cạnh. Thật vậy, giả sử $v$ chỉ nằm trên một cạnh $e$. Một cách tô tốt của $H$ khi bỏ $e$ hoặc là tốt cho $H$, hoặc làm $e$ đơn sắc, và khi đó việc đổi màu của $v$ làm $e$ tốt và không thay đổi cạnh nào khác. Vậy $3|E| \ge 2|V|$, và $H$ có nhiều nhất 9 điểm. Thêm cạnh thì vẫn không có tính chất B. Vậy ta được 6 cạnh phân biệt trên các điểm $0, \dots, 8$, trong đó có $\{0, 1, 2\}$, không có tính chất B. Chương trình thử mọi cách chọn thêm 5 cạnh từ 83 bộ ba còn lại, gồm $\binom{83}{5} = 29\,034\,396$ họ, và tìm được một cách tô tốt cho mỗi họ bằng @alg:fmm-property-b-search. Mâu thuẫn này chứng tỏ $m(3) \ge 7$.
:::

::: algorithm alg:fmm-property-b-search (Tìm một cách tô tốt)
```go file=examples/D4/propertyb/propertyb.go region=search
// PropertyB goes through all 2^N colorings, N <= 30, and returns the set of
// red points of a coloring with no monochromatic edge; ok is false when there
// is none. The point N-1 stays blue, since swapping the colors keeps a good
// coloring good.
func PropertyB(h Hypergraph) (red uint64, ok bool) {
    for red = 0; red < 1<<uint(h.N-1); red++ {
        if h.Monochromatic(red) == 0 {
            return red, true
        }
    }
    return 0, false
}
```
:::

Mặt phẳng Fano là một ví dụ tối tiểu theo một nghĩa mạnh. Bỏ đi một đường thẳng $L$ bất kỳ, tô các điểm của $L$ màu đỏ và bốn điểm còn lại màu xanh. Mỗi đường thẳng khác cắt $L$ tại đúng một điểm, nên nó có một điểm đỏ và hai điểm xanh. Một phép tìm kiếm bằng máy tính cho $m(4) = 23$, và $m(k)$ chưa được biết với $k \ge 5$. Radhakrishnan và Srinivasan nâng cận dưới lên $c \sqrt{k/\ln k} \, 2^k$, và cận trên $C k^2 2^k$ vẫn là cận tốt nhất đã biết.

::: check chk:fmm-property-b
1. Một siêu đồ thị có một cạnh gồm một điểm có tính chất B không?
2. Dùng @thm:fmm-property-b-lower để chứng minh rằng mọi siêu đồ thị 4-đều có 7 cạnh đều có tính chất B.
3. Trong chứng minh của @thm:fmm-property-b-upper với $k = 2$, tính $v$, $u$ và $p$.
:::
