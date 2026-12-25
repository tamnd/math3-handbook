---
title: "Định lý Erdős-Selfridge"
source: content/D4-probabilistic-method/11-derandomization/03-drnd-games.md
source_hash: "c82b06af"
translator: agent
reviewed_by: ""
---

Trong một trò chơi, các nước đi của đối thủ không ngẫu nhiên. Dù vậy, một trung bình có điều kiện vẫn có thể dẫn đường cho một người chơi, như P. Erdős và J. Selfridge đã chỉ ra năm 1973 [@erdosselfridge1973].

## Trò chơi Maker-Breaker

::: definition def:drnd-maker-breaker (Trò chơi Maker-Breaker) {lean="none: games and strategies are not modeled"}
Cho $V$ là một tập hữu hạn các điểm, và cho $\mathcal{F}$ là một họ các tập con của $V$, gọi là các tập thắng. Trong **trò chơi Maker-Breaker** trên $(V, \mathcal{F})$, hai người chơi Maker và Breaker lần lượt đi, và Maker đi trước. Mỗi nước đi, một người chơi chiếm một điểm mà chưa ai chiếm. Maker thắng nếu Maker chiếm hết các điểm của một tập thắng nào đó. Breaker thắng nếu mọi điểm đã bị chiếm và Maker không có tập thắng nào.
:::

Khác với cờ ca rô ba ô, Breaker không cần có tập thắng của riêng mình. Một *chiến lược* cho nước đi tiếp theo ở mọi vị trí, và nó là chiến lược thắng nếu người chơi thắng trước mọi nước đi của người kia.

## Hàm thế

Ở một vị trí của ván chơi, gọi một tập thắng là *chết* nếu Breaker sở hữu một điểm của nó, và *sống* trong trường hợp ngược lại. Với một tập sống $A$, gọi $f(A)$ là số điểm của nó còn tự do. Hàm thế của vị trí là
$$ \Phi = \sum_{A \text{ sống}} 2^{-f(A)} . $$ {#eq:drnd-potential}
Nó là một trung bình có điều kiện: nếu mỗi điểm tự do thuộc về Maker với xác suất $1/2$, một cách độc lập, thì một tập sống trở thành tập thắng của Maker với xác suất $2^{-f(A)}$. Vậy $\Phi$ là số trung bình các tập thắng của Maker sau một kết thúc ngẫu nhiên của ván chơi.

Với một điểm tự do $y$, gọi trọng số $w(y)$ là tổng của $2^{-f(A)}$ trên các tập sống $A$ đi qua $y$. Khi Breaker chiếm $y$, các tập này chết, và $\Phi$ giảm đi $w(y)$. Khi Maker chiếm $x$, các số hạng của các tập sống đi qua $x$ tăng gấp đôi, và $\Phi$ tăng thêm $w(x)$.

::: algorithm alg:drnd-breaker (Chiến lược của Erdős và Selfridge)
1. ở mỗi nước đi của Breaker, tính trọng số $w(y)$ của mỗi điểm tự do $y$
2. chiếm một điểm tự do có trọng số lớn nhất
:::

::: theorem thm:drnd-erdos-selfridge (Erdős và Selfridge) {lean="none: rests on def:drnd-maker-breaker"}
Cho $\mathcal{F}$ là một họ các tập thắng trên một tập hữu hạn $V$ với
$$ \sum_{A \in \mathcal{F}} 2^{-\lvert A \rvert} < \frac12 . $$ {#eq:drnd-es-condition}
Khi đó chiến lược của @alg:drnd-breaker giúp Breaker thắng trò chơi Maker-Breaker trên $(V, \mathcal{F})$.
:::

::: proof
Lúc bắt đầu, mọi tập đều sống với $f(A) = \lvert A \rvert$, nên $\Phi_0 < 1/2$ theo @eq:drnd-es-condition. Nước đi đầu tiên của Maker chiếm một điểm $x$ nào đó, và $\Phi$ tăng thêm $w(x) \le \Phi_0$, vì $w(x)$ là một phần của tổng $\Phi_0$. Vậy sau nước đi đầu tiên, $\Phi \le 2 \Phi_0 < 1$.

Bây giờ lấy một nước đi $y$ của Breaker và nước đáp lại $x$ của Maker, với các trọng số $w$ trước vòng đó. Nước đi của Breaker làm $\Phi$ giảm đi $w(y)$. Sau nước đi này, các tập sống đi qua $x$ là các tập sống trước đó không chứa $y$, nên trọng số mới là $w'(x) \le w(x) \le w(y)$, theo cách chọn $y$. Nước đi của Maker làm $\Phi$ tăng thêm $w'(x)$, nên vòng đó không làm $\Phi$ tăng.

Do đó $\Phi < 1$ sau mọi nước đi. Nếu tại một thời điểm nào đó Maker sở hữu một tập thắng $A$, thì $A$ sẽ sống với $f(A) = 0$, và $\Phi \ge 2^0 = 1$. Vậy Maker không bao giờ sở hữu một tập thắng, và Breaker thắng.
:::

Chứng minh này chính là phương pháp kỳ vọng có điều kiện ở dạng làm cực tiểu. Hàm `BreakerMove` giữ các trọng số dưới dạng số nguyên, nhân với $2^L$ với $L$ là kích thước của tập thắng lớn nhất. Bước chính của nó là:

```go file=examples/D4/derandom/derandom.go region=breaker
weight := make([]*big.Int, len(owner))
for y := range weight {
    weight[y] = new(big.Int)
}
for _, a := range sets {
    free, alive := 0, true
    for _, x := range a {
        alive = alive && owner[x] != Breaker
        if owner[x] == Free {
            free++
        }
    }
    if !alive || free == 0 {
        continue
    }
    w := new(big.Int).Lsh(big.NewInt(1), uint(maxLen-free))
    for _, x := range a {
        if owner[x] == Free {
            weight[x].Add(weight[x], w)
        }
    }
}
best := -1
for y, o := range owner {
    if o == Free && (best < 0 || weight[y].Cmp(weight[best]) > 0) {
        best = y
    }
}
```

Phép kiểm thử chơi trên 300 bàn chơi ngẫu nhiên có tổng trong @eq:drnd-es-condition nhỏ hơn $1/2$, gặp một Maker ngẫu nhiên và một Maker tham lam; Breaker không bao giờ thua. Cận ngặt là cần thiết. Trên các điểm $\{0, 1, 2\}$ với các tập thắng $\{0, 1\}$ và $\{0, 2\}$, tổng bằng $1/2$, và Maker thắng bằng cách chiếm 0 trước. Nếu Breaker đi trước thì chỉ cần $\Phi_0 < 1$ (@exr:drnd-breaker-first). @fig:drnd-game và @fig:drnd-potential cho thấy hai ván chơi.

::: figure fig:drnd-game {fig=d4-drnd-game width=1}
Trò chơi Maker-Breaker trên 15 cạnh của $K_6$, với các tập cạnh của 15 bản sao $K_4$ làm tập thắng, nên $\Phi_0 = 15/64$. Maker chiếm một điểm có trọng số lớn nhất, và Breaker chơi theo @alg:drnd-breaker; khi hòa thì chọn cạnh đứng trước theo thứ tự từ điển. (a) Cuối ván: 8 cạnh của Maker vẽ liền, 7 cạnh của Breaker vẽ nét đứt. (b) Hàm thế sau mỗi nước đi. Nó tăng lên $21/64$ sau nước đi đầu tiên của Maker và bằng 0 từ nước đi thứ 8 trở đi, khi mọi $K_4$ đều chứa một cạnh của Breaker.
:::

::: figure fig:drnd-potential {fig=d4-drnd-potential width=1}
Hàm thế trong một ván 40 nước đi trên 40 điểm, với 120 tập thắng ngẫu nhiên, mỗi tập 8 điểm (hạt giống 2026), nên $\Phi_0 = 15/32$. Breaker chơi theo @alg:drnd-breaker. Gặp một Maker chiếm điểm có trọng số lớn nhất, $\Phi$ đạt đỉnh $77/128 \approx 0.60$ sau nước đi đầu tiên và về 0 ở nước đi thứ 22. Gặp một Maker chiếm một điểm tự do ngẫu nhiên (hạt giống 7), nó đạt đỉnh $147/256 \approx 0.57$ và về 0 ở nước đi thứ 18. Một vòng gồm một nước đi của Breaker và nước đi tiếp theo của Maker, và không vòng nào làm hàm thế tăng.
:::

## Trò chơi Ramsey

Cho các điểm là các cạnh của $K_n$, và các tập thắng là các tập cạnh của các bản sao $K_k$. Cuối ván, Maker có khoảng một nửa số cạnh. Một nửa ngẫu nhiên sẽ chứa một clique có kích thước gần $2 \log_2 n$ (@thm:smm-clique-two-point). Breaker có thể ngăn điều này.

::: proposition prop:drnd-ramsey-game (Trò chơi Ramsey) {lean="none: rests on thm:drnd-erdos-selfridge"}
Cho $n \ge 1$ và $k \ge 3$ là các số nguyên với $k \ge 2 \log_2 n$. Trong trò chơi Maker-Breaker trên các cạnh của $K_n$ với các tập thắng là các bản sao $K_k$, Breaker có một chiến lược thắng.
:::

::: proof
Có $\binom{n}{k}$ tập thắng, mỗi tập có kích thước $\binom{k}{2}$. Theo $\binom{n}{k} \le n^k / k!$ và $n \le 2^{k/2}$,
$$ \sum_{A} 2^{-\lvert A \rvert} = \binom{n}{k} 2^{-\binom{k}{2}} \le \frac{1}{k!} \big( n \, 2^{-(k-1)/2} \big)^k \le \frac{1}{k!} \big( 2^{1/2} \big)^k = \frac{2^{k/2}}{k!} . $$
Đặt $g(k) = 2^{k/2}/k!$. Khi đó $g(3) = 2^{3/2}/6 \approx 0.471 < 1/2$, và $g(k+1)/g(k) = 2^{1/2}/(k + 1) < 1$. Vậy $g(k) < 1/2$ với mọi $k \ge 3$, và @thm:drnd-erdos-selfridge áp dụng được.
:::

Vậy Breaker giữ Maker ở dưới các clique có kích thước $2 \log_2 n$, kích thước mà một nửa ngẫu nhiên của các cạnh sẽ cho.

::: check chk:drnd-games
1. Tính $\Phi_0$ cho trò chơi trên các cạnh của $K_5$ với các bản sao $K_4$ làm tập thắng. Có áp dụng được @thm:drnd-erdos-selfridge không?
2. Ở một vị trí, các tập sống đi qua một điểm tự do $y$ là $\{y, z\}$ với $z$ tự do và $\{y, u, v\}$ với $u$ thuộc về Maker và $v$ tự do. Tính $w(y)$.
3. Tại sao chứng minh cần xử lý nước đi đầu tiên của Maker tách riêng khỏi các vòng?
:::
