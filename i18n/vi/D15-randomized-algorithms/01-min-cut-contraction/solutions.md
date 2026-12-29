---
title: "Lời giải"
source: content/D15-randomized-algorithms/01-min-cut-contraction/solutions.md
source_hash: "3449dfe9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcut-kinds

1. Nó là một thuật toán Monte Carlo: nó dừng sau một bước và câu trả lời của nó có thể sai. Nó đúng khi chọn được phần tử lớn nhất, nên $q(n) = 1/n$.
2. Câu trả lời “hợp số” luôn đúng, vì thuật toán chỉ cho câu trả lời này với các hợp số. Câu trả lời “số nguyên tố” có thể sai với một hợp số. Sai số là một phía.
3. Mỗi đỉnh của $K_4$ có bậc 3, và mỗi lát cắt có $s(4 - s) \ge 3$ cạnh, trong đó $s$ là kích thước của một phía. Vậy $\lambda(K_4) = 3$. Phương pháp tính $n - 1 = 3$ luồng, từ một đỉnh cố định tới mỗi đỉnh khác.
:::

::: answer chk:mcut-amplify

1. Theo @thm:markov-inequality, xác suất nhiều nhất là $100/1000 = 1/10$.
2. Cận đòi hỏi $k \ge 3 \ln 1000 \approx 20.72$, tức là 21 lần chạy. Dạng chính xác đòi hỏi $k \ge \ln 1000/\ln(3/2) \approx 17.04$, tức là 18 lần chạy.
3. Thời gian trung bình nhiều nhất là $(10 + 5)/(1/4) = 60$ bước.
:::

::: answer chk:mcut-contraction

1. Đa đồ thị ở giữa có các đỉnh $ab$, $c$ và $d$, hai cạnh giữa $ab$ và $c$, hai cạnh giữa $ab$ và $d$, và cạnh $cd$. Phép co $cd$ bỏ cạnh này và để lại 4 cạnh song song giữa $ab$ và $cd$. Chúng tạo thành lát cắt với các phía $\{a, b\}$ và $\{c, d\}$, có 4 cạnh và không phải là một lát cắt nhỏ nhất.
2. Với $n = 5$, cận là $2/(5 \cdot 4) = 1/10$, và với $n = 20$ cận là $2/(20 \cdot 19) = 1/190$.
3. Ít nhất $10 \cdot 4/2 = 20$ cạnh.
:::

::: answer chk:mcut-count

1. $C_5$ có $\binom{5}{2} = 10$ lát cắt nhỏ nhất. Lát cắt với các phía $\{1, 2\}$ và $\{3, 4, 5\}$ gồm các cạnh $23$ và $51$, nên nó là một trong số đó. Mỗi lát cắt trong 10 lát cắt xuất hiện với xác suất đúng bằng $1/10$.
2. Ở đây $r = 4$, và cận là $(2^3 - 1)\binom{10}{4} = 7 \cdot 210 = 1470$, so với $10^4 = 10000$.
3. Vì một lần chạy trả về một lát cắt, các biến cố “lần chạy trả về $C$” ứng với các lát cắt $C$ khác nhau rời nhau. Vậy tổng các xác suất của chúng nhiều nhất là 1, và số lát cắt nhiều nhất là 1 chia cho xác suất nhỏ nhất trong các xác suất đó.
:::

::: answer chk:mcut-karger-stein

1. Các kích thước là $30, 23, 18, 14, 11, 9, 8, 7, 6$, nên $D = 8$.
2. $q_1 = \frac{1}{15} - \frac14 \cdot \frac{1}{225} = \frac{60 - 1}{900} = \frac{59}{900}$.
3. Mỗi lát cắt của $H$ là một lát cắt của $G$ với cùng các cạnh, nên $\lambda(H) \ge \lambda(G)$. Nếu không lát cắt nhỏ nhất nào của $G$ sống sót, thì mỗi lát cắt của $H$ là một lát cắt của $G$ không phải nhỏ nhất, và lát cắt nhỏ nhất của $H$ cũng vậy. Nếu có một lát cắt nhỏ nhất của $G$ sống sót, thì $\lambda(H) = \lambda(G)$, và mỗi lát cắt nhỏ nhất của $H$ có $\lambda(G)$ cạnh trong $G$.
:::

::: answer chk:mcut-kruskal

1. Thuật toán Kruskal đi tiếp sau vị trí 7: các cạnh ở các vị trí 8 và 9 nằm trong cây bên phải và bị bỏ, và cạnh $12$ ở vị trí 10 nối hai cây. Vậy cây khung có cạnh $12$ là cạnh cuối cùng và nặng nhất của nó, và hai cây thiếu đúng cạnh này.
2. Một tập cạnh của $C_n$ chứa một chu trình chỉ khi nó có cả $n$ cạnh. Vậy thuật toán Kruskal lấy mỗi cạnh trong $n - 2$ cạnh đầu tiên của thứ tự, và khi đó còn hai cây. Lát cắt gồm hai cạnh ở các vị trí $n - 1$ và $n$. Trong một thứ tự đều, cặp này là một cặp cạnh được chọn đều, nên một lát cắt nhỏ nhất cố định xuất hiện với xác suất $1/\binom{n}{2}$.
3. Việc co xuống $t$ nhóm, tức là hàm `Contract` với $t$ này, và đó là dòng 5 của @alg:mcut-karger-stein. Chứng minh của @prop:mcut-kruskal cho cùng phân phối đó cho các nhóm.
:::

## Bài tập

::: solution exr:mcut-cycle-four
Mỗi lát cắt của $C_4$ có một số chẵn cạnh, ít nhất là 2, nên $\lambda(C_4) = 2$. Phép co đầu tiên biến $C_4$ thành một tam giác, và phép co thứ hai biến tam giác thành hai đỉnh được nối bằng hai cạnh song song. Vậy mỗi lần chạy trả về một lát cắt có 2 cạnh, tức là một lát cắt nhỏ nhất. 6 lát cắt nhỏ nhất có các phía $\{1\}$, $\{2\}$, $\{3\}$, $\{4\}$, $\{1, 2\}$ và $\{2, 3\}$, mỗi lát cắt ứng với một cặp cạnh. Theo @thm:mcut-karger, mỗi lát cắt có xác suất ít nhất là $1/6$. Tổng của 6 xác suất bằng 1, nên mỗi xác suất đúng bằng $1/6$.
:::

::: solution exr:mcut-tree
Một cây liên thông, nên $\lambda(T) \ge 1$. Với một cạnh $e$, rừng $T - e$ có hai thành phần, và lát cắt giữa chúng là $\{e\}$. Vậy $\lambda(T) = 1$. Một lát cắt chỉ có cạnh $e$ không có cạnh nào khác giữa hai phía của nó, nên mỗi thành phần của $T - e$ nằm ở một phía, và hai phía là hai thành phần. Vậy các lát cắt nhỏ nhất tương ứng một-một với $n - 1$ cạnh.

Phép co một cạnh $uv$ của một cây cho một cây. Nó không tạo ra các cạnh song song, vì hai cạnh $uz$ và $vz$ sẽ tạo thành một chu trình cùng với $uv$. Vậy hai đỉnh cuối cùng được nối bằng một cạnh, và mỗi lần chạy trả về một lát cắt nhỏ nhất. Theo cách nhìn của @prop:mcut-kruskal, thuật toán Kruskal không bao giờ bỏ một cạnh của một cây. Nó lấy $n - 2$ cạnh đầu tiên của thứ tự, và lát cắt là cạnh cuối cùng của thứ tự. Trong một thứ tự đều, cạnh này có phân phối đều, nên mỗi lát cắt nhỏ nhất xuất hiện với xác suất $1/(n - 1)$.
:::

::: solution exr:mcut-complete
Một phía gồm $s$ đỉnh, $1 \le s \le n - 1$, cho một lát cắt có $s(n - s)$ cạnh. Ta có $s(n - s) - (n - 1) = (s - 1)(n - s - 1) \ge 0$, với dấu bằng khi và chỉ khi $s = 1$ hoặc $s = n - 1$. Vậy $\lambda(K_n) = n - 1$, và các lát cắt nhỏ nhất là các lát cắt có một phía gồm một đỉnh. Với $n \ge 3$, đây là $n$ lát cắt khác nhau, mỗi đỉnh một lát cắt. $K_2$ có một lát cắt, và nó nhỏ nhất; ở đó hai đỉnh cho cùng một lát cắt. Cận $\binom{n}{2}$ của @cor:mcut-count lớn hơn $n$ với $n \ge 4$, và bằng $n$ với $n = 3$, khi $K_3 = C_3$.
:::

::: solution exr:mcut-runs-fifty
Ở đây $\binom{50}{2} = 1225$. Cận $e^{-k/1225} \le 10^{-6}$ đòi hỏi $k \ge 1225 \ln 10^6 \approx 16924.0004$, tức là 16925 lần chạy. Dạng chính xác đòi hỏi $k \ge \ln 10^6/(-\ln(1 - 1/1225)) \approx 16917.1$, tức là 16918 lần chạy. Chương trình của chúng tôi tính cả hai số này.
:::

::: solution exr:mcut-stop-time
Gọi $T$ là thời gian chạy trên đầu vào đó, nên $T \ge 0$ và $\mathbb{E}[T] = \tau$. Thuật toán thất bại khi $T > c\tau$. Theo @thm:markov-inequality, $\mathbb{P}(T > c\tau) \le \mathbb{P}(T \ge c\tau) \le \tau/(c\tau) = 1/c$. Giá trị $c = 2$ cho sai số $1/2$ của @prop:mcut-stop-early.
:::

::: solution exr:mcut-product

1. Với $n = 2$, cả hai vế bằng 1. Nếu công thức đúng với $n$, thì
$$ \prod_{i=3}^{n+1} \Bigl(1 - \frac{2}{i}\Bigr) = \frac{2}{n(n - 1)} \cdot \frac{n - 1}{n + 1} = \frac{2}{(n + 1)n} . $$
2. Thừa số ứng với $i$ là $(i - r)/i$. Các tử số chạy từ $1$ đến $n - r$, và các mẫu số từ $r + 1$ đến $n$. Vậy tích là $(n - r)! \, r!/n! = 1/\binom{n}{r}$.
:::

::: solution exr:mcut-st-cut

1. Phía $\{s\}$ cắt $n - 2$ cạnh tại $s$. $n - 2$ đường đi $s x t$ qua các đỉnh giữa $x$ không có cạnh chung, và mỗi lát cắt $s$-$t$ chứa một cạnh của mỗi đường đi. Vậy $n - 2$ là kích thước nhỏ nhất của một lát cắt $s$-$t$. Mỗi đỉnh giữa có bậc 2, và mỗi lát cắt có ít nhất 2 cạnh, nên $\lambda(G) = 2$.
2. Lần chạy trả về lát cắt này khi và chỉ khi nó không bao giờ chọn một cạnh tại $s$. Giả sử $j$ vòng đầu chỉ chọn các cạnh tại $t$, nên nhóm của $t$ gồm $t$ và $j$ đỉnh giữa. Khi đó $n - 2 - j$ cạnh nối nhóm này với các đỉnh giữa khác, và cả $n - 2$ cạnh tại $s$ vẫn còn. Lần chọn tiếp theo tránh $s$ với xác suất $(n - 2 - j)/(2n - 4 - j)$. Vậy xác suất cần tìm là
$$ \prod_{j=0}^{n-3} \frac{n - 2 - j}{2n - 4 - j} = \frac{(n - 2)!}{(2n - 4)!/(n - 2)!} = \binom{2n-4}{n-2}^{-1} . $$
Với $a = n - 2 \ge 2$, ta có $\binom{2a}{a} = \prod_{j=1}^{a} \frac{a + j}{j}$, trong đó mỗi thừa số ít nhất là 2 và thừa số ứng với $j = 1$ thì lớn hơn 2. Vậy $\binom{2a}{a} > 2^a$.
3. Cận về bậc không còn đúng. Chứng minh dùng việc mỗi đỉnh có bậc ít nhất bằng kích thước của lát cắt, còn ở đây các đỉnh giữa có bậc $2 < n - 2$. Vậy $G$ không nhất thiết có $(n - j)(n - 2)/2$ cạnh: nó có $2n - 4$ cạnh, và lần chọn đầu tiên trúng lát cắt với xác suất đúng bằng $1/2$.
:::

::: solution exr:mcut-six-vertices
Không có đồ thị nào như vậy. Chương trình của chúng tôi duyệt cả $2^{15} = 32768$ đồ thị đơn trên các đỉnh $0, \dots, 5$, giữ các đồ thị liên thông và đếm các lát cắt nhỏ nhất của chúng bằng cách duyệt 31 lát cắt. Đúng 60 đồ thị có 15 lát cắt nhỏ nhất, và chúng là 60 chu trình đi qua cả sáu đỉnh, $6!/12 = 60$. Mỗi đồ thị liên thông khác có nhiều nhất 9 lát cắt nhỏ nhất. Số lớn nhất này đạt được, chẳng hạn, ở đồ thị có các cạnh $02, 03, 04, 05, 14, 15, 23$, với 9 lát cắt có kích thước 2.

Chu trình $C_6$ với mỗi cạnh được nhân đôi là một đa đồ thị có 15 lát cắt nhỏ nhất. Mỗi lát cắt có kích thước gấp đôi kích thước của nó trong $C_6$, nên cùng 15 lát cắt đó là nhỏ nhất. Một đồ thị không liên thông có thể có nhiều lát cắt có kích thước nhỏ nhất hơn thế. Đồ thị có 6 đỉnh và không có cạnh nào có 31 lát cắt có kích thước 0, và đó là lý do @cor:mcut-count đòi hỏi một đa đồ thị liên thông.
:::

::: solution exr:mcut-ks-recurrence

1. Viết $q = q_h = 4/(z_h + 1)$. Khi đó
$$ q_{h+1} = q\Bigl(1 - \frac{q}{4}\Bigr) = \frac{4}{z_h + 1} \cdot \frac{z_h}{z_h + 1} , \qquad z_{h+1} = \frac{(z_h + 1)^2}{z_h} - 1 = z_h + 1 + \frac{1}{z_h} . $$
Ở đây $z_0 = 59$. Vậy các $z_h$ tăng, mỗi bước cộng thêm một số từ 1 đến $1 + 1/59$, và $h + 59 \le z_h \le h + 59 + h/59$.
2. Từ $n_{d+1} = \lceil 1 + n_d/\sqrt{2} \, \rceil > n_d/\sqrt{2}$ ta được $n_d \ge n/2^{d/2}$, với bất đẳng thức ngặt khi $d \ge 1$. Với $D \ge 1$, $n_D \le 6$ cho $2^{D/2} > n/6$. Với $D = 0$ ta có $n \le 6$, và cận đúng vì $\log_2(n/6) \le 0$.
3. Theo phần 1, $q_D = 4/(z_D + 1)$ nằm giữa $4/(D + 60 + D/59)$ và $4/(D + 60)$. Theo phần 2 và chứng minh của @thm:mcut-karger-stein, $2\log_2 n - 2\log_2 6 \le D < 2\log_2 n + 6.09$. Vậy $D/\log_2 n \to 2$, và $q_D \log_2 n \to 4/2 = 2$.
:::

::: solution exr:mcut-bridge-exact
Khóa của một hàng là phân hoạch, được viết dưới dạng nhóm của mỗi đỉnh, với các nhóm được đánh số theo thứ tự đỉnh đầu tiên của chúng. Từ mỗi hàng có $k$ nhóm, chương trình đếm các cạnh giữa mỗi cặp nhóm, và chuyển xác suất của hàng sang các phân hoạch đã gộp theo tỷ lệ với các số đếm này. Sau mức có hai nhóm, mỗi hàng là một lát cắt.

```go file=examples/D15/mincut/mincut.go region=law
func Law(g Graph) map[uint64]*big.Rat {
    start := make([]byte, g.N)
    for v := range start {
        start[v] = byte(v)
    }
    level := map[string]*big.Rat{string(start): big.NewRat(1, 1)}
    for k := g.N; k > 2; k-- { // from k groups to k - 1 groups
        next := map[string]*big.Rat{}
        for key, p := range level {
            count := map[[2]byte]int64{} // the multiplicity of each pair of groups
            var m int64                  // the number of edges between groups
            for _, e := range g.Edges {
                a, b := key[e.U], key[e.V]
                if a != b {
                    count[[2]byte{min(a, b), max(a, b)}]++
                    m++
                }
            }
            if m == 0 {
                panic("mincut: Law needs a connected multigraph")
            }
            for pair, c := range count {
                q := new(big.Rat).Mul(p, big.NewRat(c, m))
                nk := merge(key, pair[0], pair[1])
                if old, ok := next[nk]; ok {
                    old.Add(old, q)
                } else {
                    next[nk] = q
                }
            }
        }
        level = next
    }
    law := map[uint64]*big.Rat{}
    for key, p := range level {
        var mask uint64
        for v := 0; v < g.N; v++ {
            if key[v] != key[0] {
                mask |= 1 << v
            }
        }
        law[mask] = p
    }
    return law
}
```

Hàng có các nhóm $\{0, 1, 2, 3\}$ và $\{4, 5, 6, 7\}$, tức là hai bản sao của $K_4$, có xác suất $6571/15015$. Phép thử `TestBridge` kiểm tra giá trị này bằng phân số.
:::

::: solution exr:mcut-weighted
Chứng minh của @thm:mcut-karger vẫn dùng được với các trọng số. Cho $C$ là một lát cắt nhỏ nhất, với $w(C) = \lambda_w(G) = k > 0$. Giả sử $j$ vòng đầu không chọn cạnh nào của $C$, và gọi $H$ là đa đồ thị có trọng số sau các vòng đó. Như trước, $C$ là một lát cắt của $H$, và mỗi lát cắt của $H$ là một lát cắt của $G$ có cùng trọng số, nên $\lambda_w(H) \ge k$. Với mỗi đỉnh $z$ của $H$, tập $\{z\}$ là một phía của một lát cắt, nên tổng các trọng số tại $z$ ít nhất là $k$. Tổng trên $n - j$ đỉnh đếm mỗi trọng số hai lần, nên $W \ge (n - j)k/2$. Vòng tiếp theo chọn một cạnh của $C$ với xác suất $w(C)/W \le 2/(n - j)$. Phần còn lại là tích trong chứng minh của @thm:mcut-karger.
:::

::: solution exr:mcut-cycle-near
Mỗi lát cắt của $C_n$ có một số chẵn cạnh, theo lập luận của Mục 1.5. Vậy một lát cắt có nhiều nhất $3k/2 = 3$ cạnh có đúng 2 cạnh, và số đếm được là số $\binom{n}{2}$ các lát cắt nhỏ nhất. Với $\alpha = 3/2$ ta có $r = 3$, và cận là $(2^2 - 1)\binom{n}{3} = n(n - 1)(n - 2)/2$, nhỏ hơn $n^3$. Tỷ số của số đếm được với cận là $1/(n - 2)$, nên cận là chính xác với $n = 3$ và yếu với $n$ lớn.
:::

::: solution exr:mcut-kruskal-ties

1. Gọi $\pi$ là thứ tự nhận được. Với một thứ tự cố định $\sigma$ của các cạnh, xét biến cố $\pi = \sigma$. Đổi tên các cạnh bằng một hoán vị $\rho$. Các trọng số độc lập và có cùng phân phối, nên các trọng số sau khi đổi tên có cùng phân phối đồng thời. Thứ tự ngẫu nhiên của các cạnh có trọng số bằng nhau là đều, nên nó cũng giữ phân phối của nó. Do đó $\mathbb{P}(\pi = \sigma) = \mathbb{P}(\pi = \sigma \circ \rho)$ với mỗi $\rho$, và cả $m!$ thứ tự có cùng xác suất.
2. Gọi $A$ là biến cố $m$ trọng số phân biệt. Hai cạnh cố định nhận cùng một trọng số với xác suất $1/K$, nên $\mathbb{P}(A) \ge 1 - \binom{m}{2}/K$ theo @thm:union-bound. Khi biết $A$, quy tắc cho các trọng số bằng nhau không bao giờ được dùng, và thứ tự là đều theo lập luận của phần 1. Vậy lần chạy trả về một lát cắt nhỏ nhất cố định với xác suất ít nhất là $\mathbb{P}(A) \cdot 2/(n(n - 1)) \ge 2/(n(n - 1)) - \binom{m}{2}/K$.
3. Lấy $K = 1$ và tam giác có các cạnh $12$, $23$ và $13$ theo thứ tự cố định này. Mọi trọng số đều là 1, nên thuật toán Kruskal lấy $12$ rồi dừng, và nó luôn trả về lát cắt có một phía là $\{3\}$. @alg:mcut-contract trả về mỗi lát cắt trong ba lát cắt với xác suất $1/3$.
:::

::: solution exr:mcut-any-alpha

1. Hàm $f(y) = (1 - y)^\theta$ có $f(0) = 1$, $f'(0) = -\theta$ và $f''(y) = \theta(\theta - 1)(1 - y)^{\theta - 2} \le 0$ với $0 \le y < 1$. Vậy $f$ lõm và nằm dưới tiếp tuyến $1 - \theta y$ của nó tại 0. Tại $y = 1$ ta có $f(1) = 0 \le 1 - \theta$.
2. Cho $C$ là một lát cắt $\alpha$-nhỏ nhất và $k = \lambda(G)$. Như trong chứng minh của @thm:mcut-karger, chừng nào $C$ còn sống sót và còn $i$ đỉnh, đa đồ thị có ít nhất $ik/2$ cạnh. Một lần chọn trúng $C$ với xác suất nhiều nhất là $\alpha k/(ik/2) = 2\alpha/i$. Với $i \ge r + 1 > 2\alpha$, phần 1 với $\theta = 2\alpha/r$ và $y = r/i$ cho $1 - 2\alpha/i \ge (1 - r/i)^{2\alpha/r}$. Theo @exr:mcut-product, phần 2, $C$ sống sót cho đến khi còn $r$ đỉnh với xác suất ít nhất là
$$ \prod_{i=r+1}^{n} \Bigl(1 - \frac{2\alpha}{i}\Bigr) \ge \Biggl(\prod_{i=r+1}^{n} \Bigl(1 - \frac{r}{i}\Bigr)\Biggr)^{2\alpha/r} = \binom{n}{r}^{-2\alpha/r} . $$
3. Với $r = 2$: $1 < \sqrt{2}$. Với $r = 3$: $3 < 6^{2/3} \approx 3.30$. Với $r \ge 4$ ta có $r! \ge 2^r$, bằng quy nạp từ $4! = 24 \ge 16$, nên $(r!)^{(r-1)/r} \ge 2^{r-1}$.

   Bây giờ cho $r \le n$. Dừng khi còn $r$ nhóm và chọn đều một trong $2^{r-1} - 1$ lát cắt của các nhóm, như trong @prop:mcut-near-minimum. Cách này trả về $C$ với xác suất ít nhất là $\binom{n}{r}^{-2\alpha/r}/(2^{r-1} - 1)$, và các biến cố này rời nhau với các lát cắt khác nhau. Với $\binom{n}{r} \le n^r/r!$, số lát cắt $\alpha$-nhỏ nhất nhiều nhất là
$$ (2^{r-1} - 1) \binom{n}{r}^{2\alpha/r} \le \frac{2^{r-1} - 1}{(r!)^{2\alpha/r}} \, n^{2\alpha} < n^{2\alpha} , $$
   vì $2\alpha > r - 1$ và $(r!)^{2\alpha/r} \ge (r!)^{(r-1)/r} > 2^{r-1} - 1$.

   Nếu $r > n$, thì $2\alpha > r - 1 \ge n$. Tổng số lát cắt là $2^{n-1} - 1 < n^{n-1} < n^{2\alpha}$.
:::

::: solution exr:mcut-matrix

1. Cặp $\{u, v\}$ xuất hiện với xác suất
$$ \frac{\deg(u)}{2m} \cdot \frac{M[u][v]}{\deg(u)} + \frac{\deg(v)}{2m} \cdot \frac{M[v][u]}{\deg(v)} = \frac{M[u][v]}{m} , $$
vì $M$ đối xứng. Mỗi cạnh trong $M[u][v]$ cạnh giữa $u$ và $v$ xuất hiện với xác suất $1/m$.
2. Để chọn $u$, rút một số nguyên đều $x$ với $0 \le x < 2m$, và đi qua các bậc cho đến khi tổng của chúng vượt quá $x$. Để chọn $v$, làm như vậy với hàng của $u$ và một số nguyên đều nhỏ hơn $\deg(u)$. Mỗi lần đi qua mất $O(n)$ bước. Để co $uv$, cộng hàng của $v$ vào hàng của $u$ và cột của $v$ vào cột của $u$, đặt $M[u][u] = 0$, và đánh dấu $v$ là đã bị bỏ. Khi đó $\deg(u)$ trở thành $\deg(u) + \deg(v) - 2M[u][v]$, với các giá trị cũ, và $m$ trở thành $m - M[u][v]$. Các bậc khác không đổi. Tất cả việc này mất $O(n)$ bước.
3. Một lần chạy thực hiện $n - 2$ vòng, mỗi vòng $O(n)$ bước, nên mất $O(n^2)$ bước. Bảng của $G$ là đầu vào. Việc co từ $n$ xuống $t$ đỉnh thực hiện $n - t$ vòng, cũng mất $O(n^2)$ bước. Để bắt đầu hai nhánh của @alg:mcut-karger-stein, chép bảng trong $O(n^2)$ bước; để trả về một lát cắt, giữ nhóm của mỗi đỉnh, việc này tốn $O(n)$ bước cho mỗi lần gộp.
:::

::: solution exr:mcut-sampling
Lời giải này theo chứng minh của Theorem 2.1 trong [@karger1999], với các hằng số khác.

1. Cho $C$ có $s$ cạnh. Khi đó $X_C$ là một tổng của $s$ đồng xu độc lập với trung bình $\mu = ps$. Hai cận cho $\mathbb{P}(|X_C - \mu| > \varepsilon\mu) \le e^{-\varepsilon^2\mu/3} + e^{-\varepsilon^2\mu/2} \le 2e^{-\varepsilon^2\mu/3}$.
2. Mỗi lát cắt có ít nhất $k > k/2$ cạnh, nên nó nằm trong đúng một nhóm $r \ge 2$. Một lát cắt trong nhóm $r$ có nhiều nhất $(r/2)k$ cạnh, nên nó là một lát cắt $(r/2)$-nhỏ nhất. Ở đây $2 \cdot (r/2) = r$ là một số nguyên và $r/2 \ge 1$, nên theo @prop:mcut-near-minimum, nhóm $r$ có ít hơn $n^r$ lát cắt.
3. Một lát cắt $C$ trong nhóm $r$ có $\mu = p|C| > p(r - 1)k/2 \ge 12(r - 1)\ln n/\varepsilon^2$. Theo phần 1, nó thất bại với xác suất nhỏ hơn $2e^{-4(r - 1)\ln n} = 2n^{-4(r-1)}$. Theo @thm:union-bound, nhóm $r$ thất bại với xác suất nhỏ hơn $n^r \cdot 2n^{-4(r-1)} = 2n^{4 - 3r}$. Trên mọi nhóm, tổng này nhiều nhất là
$$ 2\bigl(n^{-2} + n^{-5} + n^{-8} + \cdots\bigr) = \frac{2n^{-2}}{1 - n^{-3}} \le \frac{16}{7n^2} < \frac{4}{n^2} . $$

Karger phát biểu kết quả với $p = 3(d + 2)\ln n/(\varepsilon^2 k)$ cho $\varepsilon \le 1$ và sai số $O(n^{-d})$ [@karger1999, Corollary 2.4]. Chứng minh của ông xếp các lát cắt theo thứ tự kích thước của chúng thay cho các nhóm. Ông dùng mẫu này để tìm các lát cắt, các luồng và các cấu trúc khác trong một đồ thị nhỏ hơn.
:::

::: solution exr:mcut-lean-product
Chứng minh đi bằng quy nạp theo $n$ từ 2, với `Nat.le_induction`. Trường hợp cơ sở là tích rỗng, mà `norm_num` kiểm tra được. Ở bước quy nạp, `Finset.prod_Icc_succ_top` tách thừa số cuối cùng ra, và giả thiết quy nạp thay cho phần còn lại. Sau đó mục tiêu là một đẳng thức của các phân số trong $\mathbb{Q}$. Các bổ đề `one_sub_div`, `div_mul_div_comm` và `div_eq_div_iff` biến nó thành một đẳng thức của các đa thức, mà `ring` chứng minh được. Các mẫu số khác không vì $n \ge 2$.

```lean
import Mathlib

theorem prod_one_sub_two_div (n : ℕ) (hn : 2 ≤ n) :
    ∏ i ∈ Finset.Icc 3 n, (1 - 2 / (i : ℚ)) = 2 / ((n : ℚ) * (n - 1)) := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ n hn ih =>
    rw [Finset.prod_Icc_succ_top (by omega), ih]
    have h0 : (2 : ℚ) ≤ n := by exact_mod_cast hn
    have h1 : (n : ℚ) - 1 ≠ 0 := by intro h; linarith
    have h2 : (n : ℚ) ≠ 0 := by intro h; linarith
    have h3 : (n : ℚ) + 1 ≠ 0 := by intro h; linarith
    have h4 : (n : ℚ) + 1 - 1 ≠ 0 := by intro h; linarith
    push_cast
    rw [one_sub_div h3, div_mul_div_comm,
      div_eq_div_iff (mul_ne_zero (mul_ne_zero h2 h1) h3) (mul_ne_zero h3 h4)]
    ring
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
