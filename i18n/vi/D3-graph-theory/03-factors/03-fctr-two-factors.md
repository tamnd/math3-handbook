---
title: 2-nhân tử
source: content/D3-graph-theory/03-factors/03-fctr-two-factors.md
source_hash: "9a05bb05"
translator: agent
reviewed_by: ""
---

Một đồ thị chính quy bậc chẵn có thể có số đỉnh lẻ, và khi đó nó không có 1-nhân tử. Một 2-nhân tử không gặp vật cản như vậy. Petersen chứng minh rằng mọi đồ thị chính quy bậc chẵn đều có một 2-nhân tử. Ý tưởng của ông nối các chu trình Euler với định lý Kőnig.

## Định lý 2-nhân tử của Petersen

::: theorem thm:fctr-petersen-two-factor (Định lý 2-nhân tử của Petersen) {lean="none: needs Euler tours and Kőnig's theorem on regular bipartite graphs; the proof is long"}
Cho $k \ge 1$. Mọi đồ thị $2k$-chính quy đều có một 2-nhân tử.
:::

::: proof
Mọi đỉnh của $G$ có bậc chẵn, nên mỗi thành phần của $G$ có một chu trình Euler theo @thm:euler-trail. Đi dọc các chu trình này và định hướng mỗi cạnh theo chiều đi. Mỗi lần đi qua một đỉnh thì vào đỉnh đó một lần và ra một lần, và điều này cũng đúng tại điểm xuất phát, vì chu trình là khép kín. Vậy mỗi đỉnh có $k$ cung ra và $k$ cung vào.

Dựng một đồ thị hai phía $H$ với hai bản sao $v^+$ và $v^-$ của mỗi đỉnh $v$. Với mỗi cung từ $u$ tới $v$, nối $u^+$ với $v^-$. Mỗi đỉnh của $H$ có bậc $k$, nên $H$ có một cặp ghép hoàn hảo $N$ theo @cor:match-regular.

Với mỗi đỉnh $u$, cặp ghép $N$ chứa một cạnh $u^+ v^-$ và một cạnh $w^+ u^-$. Chúng đến từ một cung $u v$ ra khỏi $u$ và một cung $w u$ đi vào $u$. Đây là hai cạnh khác nhau của $G$: nếu chúng là cùng một cạnh, thì $v = w$, và cạnh $uv$ sẽ mang hai cung, mỗi cung một chiều. Vậy các cạnh của $G$ đến từ $N$ cho mỗi đỉnh bậc đúng bằng 2. Chúng tạo thành một 2-nhân tử.
:::

@fig:fctr-euler-split theo dõi chứng minh trên khối bát diện, và @fig:fctr-two-factor cho thấy kết quả.

::: figure fig:fctr-euler-split {fig=d3-fctr-euler-split width=0.8}
Trái: khối bát diện, một đồ thị 4-chính quy, với chu trình Euler $0\,1\,3\,5\,1\,2\,3\,4\,5\,0\,2\,4\,0$ vẽ bằng các mũi tên. Phải: đồ thị $H$ với một cạnh $u^+ v^-$ cho mỗi mũi tên từ $u$ tới $v$. Nó là 2-chính quy, và các cạnh đậm tạo thành một cặp ghép hoàn hảo của nó.
:::

::: figure fig:fctr-two-factor {fig=d3-fctr-two-factor width=0.4}
Cặp ghép hoàn hảo của @fig:fctr-euler-split gửi $0 \to 2 \to 4 \to 0$ và $1 \to 3 \to 5 \to 1$, nên 2-nhân tử là hai tam giác (nét liền). Các cạnh còn lại tạo thành lục giác $0\,1\,2\,3\,4\,5$ (nét đứt), một 2-nhân tử thứ hai.
:::

::: corollary cor:fctr-two-factorable (Đồ thị chính quy bậc chẵn) {lean="none: rests on Petersen's 2-factor theorem"}
Mọi đồ thị $2k$-chính quy với $k \ge 1$ đều phân tích được thành 2-nhân tử.
:::

::: proof
Quy nạp theo $k$. Lấy một 2-nhân tử $F$ theo @thm:fctr-petersen-two-factor. Khi đó $G - F$ là $2(k - 1)$-chính quy. Với $k = 1$ nó không có cạnh nào. Với $k \ge 2$ nó phân tích được thành 2-nhân tử theo giả thiết quy nạp, và $F$ bổ sung cho đủ phân tích.
:::

## Thuật toán

Chứng minh là một thuật toán, và mã dùng lại hai chương trình của D1.

::: algorithm alg:fctr-two-factor (Một 2-nhân tử từ một chu trình Euler)
1. tìm một chu trình Euler của mỗi thành phần bằng @alg:hierholzer
2. với mỗi bước từ $u$ tới $v$ của một chu trình, thêm cạnh $u^+ v^-$ vào một đồ thị hai phía $H$
3. tìm một cặp ghép hoàn hảo $N$ của $H$ bằng @alg:bipartite-matching
4. trả về các cạnh $uv$ của $G$ với $u^+ v^- \in N$
:::

Đây là hàm `TwoFactor` của `examples/D3/factors`. Phía trái của $H$ chứa các đỉnh $u^+$ và phía phải chứa các đỉnh $v^-$.

```go file=examples/D3/factors/factors.go region=twofactor
n := g.N()
b := matching.Graph{L: n, R: n, Adj: make([][]int, n)}
for _, comp := range components(g) {
    local := make(map[int]int, len(comp)) // the number of each vertex inside its component
    for i, v := range comp {
        local[v] = i
    }
    var edges [][2]int
    for _, e := range g.Edges() {
        if i, ok := local[e[0]]; ok {
            edges = append(edges, [2]int{i, local[e[1]]})
        }
    }
    walk := euler.Circuit(len(comp), edges)
    for s := 0; s+1 < len(walk); s++ { // the step u -> v of the circuit
        u, v := comp[walk[s]], comp[walk[s+1]]
        b.Adj[u] = append(b.Adj[u], v)
    }
}
matchL, _, _ := matching.Max(b)
factor := make([][2]int, n)
for u, v := range matchL {
    factor[u] = [2]int{u, v} // u leaves by the edge uv
}
return factor
```

Theo D1, chu trình Euler và cặp ghép hai phía tốn thời gian nhiều nhất tỉ lệ với $nm$. Hàm `TwoFactorization` gọi `TwoFactor` $k$ lần và bỏ đi mỗi nhân tử, như trong @cor:fctr-two-factorable. Phép thử dựng 300 đồ thị $2k$-chính quy ngẫu nhiên dưới dạng hợp của các chu trình Hamilton ngẫu nhiên, một số có hai thành phần. Nó kiểm tra rằng các nhân tử là 2-chính quy và phân hoạch tập cạnh.

## Phân tích Hamilton

Phân tích 2-nhân tử tốt nhất chỉ dùng các chu trình Hamilton.

::: definition def:fctr-hamiltonian-decomposition (Phân tích Hamilton)
Một **phân tích Hamilton** của một đồ thị là một phân tích 2-nhân tử trong đó mỗi 2-nhân tử là một chu trình Hamilton.
:::

::: lean def:fctr-hamiltonian-decomposition
:::

Đồ thị đầy đủ $K_{2k+1}$ là $2k$-chính quy, và Walecki tìm ra một phân tích Hamilton của nó vào những năm 1880. Đặt $2k$ đỉnh trên một đường tròn và một đỉnh $\infty$ ở tâm. Một đường zíc zắc gồm các dây cung song song cắt qua đường tròn, khép lại qua $\infty$, là một chu trình Hamilton. $k$ phép quay của nó dùng mỗi cạnh đúng một lần, như trong @fig:fctr-walecki.

::: figure fig:fctr-walecki {fig=d3-fctr-walecki width=0.85}
Phân tích của Walecki cho $K_7$ thành ba chu trình Hamilton, với 6 đóng vai $\infty$. Chu trình $i$ đi từ 6 tới $i$, chạy zíc zắc qua lục giác dọc các dây cung song song tới $i + 3$, rồi quay về 6. Đỉnh 6 được đặt lệch khỏi tâm, để không đường kính nào đi qua nó.
:::

::: theorem thm:fctr-walecki (Walecki) {lean="none: Mathlib has no Hamiltonian decompositions; the explicit construction is long"}
Với mọi $k \ge 1$, đồ thị đầy đủ $K_{2k+1}$ có một phân tích Hamilton.
:::

::: proof
Lấy các đỉnh $\infty$ và $0, 1, \dots, 2k - 1$, với phép tính modulo $2k$. Với $i = 0, \dots, k - 1$, cho $P_i$ là đường đi
$$ i,\ i + 1,\ i - 1,\ i + 2,\ i - 2,\ \dots,\ i - (k - 1),\ i + k . $$
Nó đi qua $i + j$ với $0 \le j \le k$ và $i - j$ với $1 \le j \le k - 1$. Đây là $2k$ số khác nhau modulo $2k$, nên $P_i$ là một đường đi Hamilton trên các đỉnh $0, \dots, 2k - 1$, với hai đầu mút $i$ và $i + k$. Các cạnh của nó là $\{i + j, i - j\}$, có tổng $2i$, và $\{i - j, i + j + 1\}$, có tổng $2i + 1$. Cho $C_i$ là $P_i$ được khép lại bằng các cạnh $\infty i$ và $\infty (i + k)$, một chu trình Hamilton.

Một cạnh $ab$ với $a, b \ne \infty$ nằm trong $P_i$ chỉ khi $a + b \equiv 2i$ hoặc $a + b \equiv 2i + 1$. Các cặp $\{2i, 2i + 1\}$ với $i = 0, \dots, k - 1$ rời nhau, nên không cạnh nào nằm trong hai đường đi. Một cạnh $\infty a$ nằm trong $C_i$ chỉ khi $a \equiv i$ hoặc $a \equiv i + k$, điều này đúng với một $i$ duy nhất. Vậy các chu trình rời nhau về cạnh. Tổng cộng chúng có $k(2k + 1)$ cạnh, bằng số cạnh của $K_{2k+1}$. Vậy chúng phân hoạch tập cạnh.
:::

Các dây cung có cùng tổng $a + b$ song song với nhau trong hình vẽ, điều đó giải thích các đường zíc zắc của @fig:fctr-walecki.

::: algorithm alg:fctr-walecki (Cách dựng của Walecki)
1. đánh số các đỉnh $0, 1, \dots, 2k$, với $2k$ đóng vai $\infty$
2. với $i = 0, \dots, k - 1$, trả về chu trình $2k,\ i,\ i + 1,\ i - 1,\ \dots,\ i + k$, với các đỉnh còn lại lấy modulo $2k$
:::

```go file=examples/D3/factors/factors.go region=walecki
m := 2 * k
cycles := make([][]int, k)
for i := 0; i < k; i++ {
    c := []int{m, i} // the extra vertex, then the zigzag from i
    for j := 1; j < k; j++ {
        c = append(c, (i+j)%m, (i-j+m)%m)
    }
    cycles[i] = append(c, (i+k)%m)
}
return cycles
```

Phép thử kiểm tra với $k = 1, \dots, 15$ rằng mỗi chu trình là chu trình Hamilton và các chu trình dùng mỗi cạnh đúng một lần. Nó cũng kiểm tra lịch thi đấu vòng tròn của D1 cho $K_2, K_4, \dots, K_{20}$ theo cùng cách đó.

::: check chk:fctr-two-factors
1. Trong @fig:fctr-euler-split, hãy tìm một cặp ghép hoàn hảo khác của $H$. Nó cho 2-nhân tử nào?
2. Cho $k = 1$, để $G$ là một hợp của các chu trình rời nhau. Đồ thị $H$ của chứng minh là gì, và chứng minh trả về 2-nhân tử nào?
3. Viết ra chu trình $C_1$ trong cách dựng của Walecki với $k = 3$, và so sánh nó với @fig:fctr-walecki.
:::
