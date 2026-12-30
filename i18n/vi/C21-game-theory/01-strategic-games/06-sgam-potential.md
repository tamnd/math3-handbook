---
title: "Trò chơi thế năng và sự tắc nghẽn"
source: content/C21-game-theory/01-strategic-games/06-sgam-potential.md
source_hash: "33f32e23"
translator: agent
reviewed_by: ""
---

Những người lái xe chọn tuyến đường, và thời gian đi trên một con đường tăng theo số người lái xe trên đường đó. Các trò chơi loại này có cân bằng thuần, và một quá trình đơn giản tìm ra chúng: cho từng người chơi một, lần lượt, đổi sang một chiến lược tốt hơn. Lý do là có một hàm duy nhất đo mọi phần lợi của mọi người chơi.

## Thế năng chính xác

::: definition def:sgam-exact-potential (Thế năng chính xác) {lean="none: không dự định nối với Lean"}
Một hàm $\Phi : S \to \mathbb{R}$ là một thế năng chính xác của trò chơi $G$ nếu với mỗi người chơi $i$, mỗi $s \in S$ và mỗi $t \in S_i$,
$$ u_i(t, s_{-i}) - u_i(s) = \Phi(t, s_{-i}) - \Phi(s) . $$ {#eq:sgam-potential}
Một trò chơi có một thế năng chính xác là một **trò chơi thế năng**.
:::

Thế lưỡng nan của người tù là một trò chơi thế năng, với $\Phi(C, C) = 0$, $\Phi(C, D) = \Phi(D, C) = 2$ và $\Phi(D, D) = 3$. Với người chơi hàng, việc đổi từ $C$ sang $D$ được lợi $5 - 3 = 2$ khi đối thủ chơi $C$ và $1 - 0 = 1$ khi đối thủ chơi $D$, và $\Phi$ tăng $2 - 0$ và $3 - 2$. Với người chơi cột cũng vậy, do tính đối xứng. Trò khớp đồng xu không là một trò chơi thế năng: đi quanh bốn ô, phần lợi của các người chơi đổi chiến lược là $2$, $2$, $2$ và $2$, nên một thế năng sẽ tăng $8$ sau một vòng kín.

Một đường cải thiện là một dãy các bộ chiến lược trong đó mỗi bộ có được từ bộ trước nó khi một người chơi đổi chiến lược, và người này được lợi một lượng dương nhờ lần đổi đó.

::: proposition prop:sgam-potential-pure (Cân bằng thuần của trò chơi thế năng) {lean="none: một dạng Lean là bài tập exr:sgam-lean-potential"}
Cho $G$ là một trò chơi hữu hạn có một thế năng chính xác $\Phi$. Mỗi điểm cực đại của $\Phi$ trên $S$ là một cân bằng thuần, và mỗi đường cải thiện là hữu hạn. Nói riêng, $G$ có một cân bằng thuần.
:::

::: proof
Cho $s$ là một điểm cực đại của $\Phi$ trên tập hữu hạn $S$. Theo @eq:sgam-potential, $u_i(t, s_{-i}) - u_i(s) = \Phi(t, s_{-i}) - \Phi(s) \le 0$ với mọi $i$ và $t$, nên $s$ là một cân bằng thuần. Dọc theo một đường cải thiện, $\Phi$ tăng ngặt ở mỗi bước, đúng bằng phần lợi của người chơi đổi chiến lược. Vậy không bộ chiến lược nào xuất hiện hai lần, và đường đó có nhiều nhất $\lvert S \rvert$ bộ chiến lược.
:::

## Trò chơi tắc nghẽn

::: definition def:sgam-congestion-game (Trò chơi tắc nghẽn) {lean="none: không dự định nối với Lean"}
Một **trò chơi tắc nghẽn** có một tập hữu hạn $R$ các tài nguyên, các người chơi $N = \{1, \dots, n\}$, và với mỗi tài nguyên $r$ một hàm chi phí $c_r : \{1, \dots, n\} \to \mathbb{R}$. Mỗi người chơi $i$ có một tập hữu hạn khác rỗng $S_i$ gồm các tập con khác rỗng của $R$, gọi là các tuyến đường của người đó. Với một bộ chiến lược $s$, tải của $r$ là $n_r(s) = \lvert \{ i : r \in s_i \} \rvert$, và chi phí của người chơi $i$ là
$$ C_i(s) = \sum_{r \in s_i} c_r(n_r(s)) . $$
Lợi ích của người chơi $i$ là $u_i = -C_i$.
:::

Chi phí của một tài nguyên chỉ phụ thuộc vào số người chơi dùng nó, không phụ thuộc vào đó là những ai. Các tài nguyên có thể là các con đường, các liên kết của một mạng hoặc các máy.

::: theorem thm:sgam-rosenthal (Định lý Rosenthal) {lean="none: không dự định nối với Lean"}
Trong một trò chơi tắc nghẽn, đặt
$$ P(s) = \sum_{r \in R} \sum_{k = 1}^{n_r(s)} c_r(k) . $$ {#eq:sgam-rosenthal}
Khi đó $C_i(t, s_{-i}) - C_i(s) = P(t, s_{-i}) - P(s)$ với mỗi $i$, $s$ và $t \in S_i$. Vậy $-P$ là một thế năng chính xác, và trò chơi có một cân bằng thuần.
:::

::: proof
Đặt $s' = (t, s_{-i})$. Một tài nguyên nằm trong cả $s_i$ và $t$, hoặc không nằm trong tập nào, có cùng tải trong $s$ và $s'$. Một tài nguyên $r \in t \setminus s_i$ có $n_r(s') = n_r(s) + 1$, và một tài nguyên $r \in s_i \setminus t$ có $n_r(s') = n_r(s) - 1$. Trong tổng kép @eq:sgam-rosenthal, chỉ số hạng cuối của mỗi tài nguyên có tải thay đổi là thay đổi, nên
$$ P(s') - P(s) = \sum_{r \in t \setminus s_i} c_r(n_r(s) + 1) - \sum_{r \in s_i \setminus t} c_r(n_r(s)) . $$
Trong $C_i(s') - C_i(s)$, các số hạng của các tài nguyên trong $s_i \cap t$ triệt tiêu nhau, vì tải của chúng không đổi, và các số hạng còn lại giống như ở trên. Khẳng định cuối suy ra từ @prop:sgam-potential-pure.
:::

Định lý này là của [@rosenthal1973]; xem thêm [@monderershapley1996, Theorem 3.1]. Monderer và Shapley đã chứng minh một chiều ngược lại, mà ta phát biểu không chứng minh: mọi trò chơi thế năng hữu hạn đều đẳng cấu với một trò chơi tắc nghẽn [@monderershapley1996, Theorem 3.2]. Hàm `Potential` tính @eq:sgam-rosenthal từ các tải, và `BetterResponse` cho các người chơi lần lượt chuyển sang một tuyến đường rẻ hơn ngặt, cho đến khi không người chơi nào được lợi gì nữa.

```go file=examples/C21/strategic/strategic.go region=potential
n := g.Loads(s)
phi := new(big.Rat)
for r := range g.Cost {
    for k := 1; k <= n[r]; k++ {
        phi.Add(phi, g.Cost[r][k-1])
    }
}
```

```go file=examples/C21/strategic/strategic.go region=better
for idle, i := 0, 0; idle < p; i = (i + 1) % p {
    own := g.moveCost(s, n, i, s[i])
    bestA, best := s[i], own
    for a := range g.Routes[i] {
        if c := g.moveCost(s, n, i, a); c.Cmp(best) < 0 {
            bestA, best = a, c
        }
    }
    if bestA == s[i] {
        idle++ // player i cannot gain; after p idle players in a row, s is an equilibrium
        continue
    }
    for _, r := range g.Routes[i][s[i]] {
        n[r]--
    }
    for _, r := range g.Routes[i][bestA] {
        n[r]++
    }
    s[i], idle, moves = bestA, 0, moves+1
}
```

::: example ex:sgam-three-routes (Ba người lái xe và ba tuyến đường)
Ba người lái xe chọn giữa các tuyến đường $\{ a, b \}$, $\{ a, c \}$ và $\{ d \}$, với $c_a(k) = c_b(k) = c_c(k) = k$ và $c_d(k) = 3 + k$. Bắt đầu với cả ba người trên $\{ a, b \}$. Mỗi người trả $3 + 3 = 6$, và $P = 2 (1 + 2 + 3) = 12$. Người lái xe $1$ chuyển sang $\{ a, c \}$ và trả $3 + 1 = 4$, và $P$ giảm đúng bằng phần lợi $2$ của người đó, còn $10$. Người lái xe $2$ bây giờ trả $3 + 2 = 5$; người này chuyển sang $\{ d \}$ và trả $4$, và $P$ giảm còn $9$. Bây giờ các chi phí là $3$, $4$ và $3$, và không người lái xe nào được lợi gì. Các người lái xe trên $\{ a, c \}$ và trên $\{ a, b \}$ sẽ trả $4$ trên tuyến còn lại trong hai tuyến này và $5$ trên $\{ d \}$. Người lái xe $2$ sẽ trả $5$ trên mỗi tuyến khác. `BetterResponse` thực hiện đúng hai lần chuyển này rồi dừng.
:::

## Hai mạng

Thời gian có cùng đơn vị với mọi người lái xe, nên ở đây một tổng các chi phí có nghĩa: đó là tổng thời gian của mọi người lái xe. Các cân bằng không nhất thiết làm cho tổng đó nhỏ.

::: remark rem:sgam-pigou (Mạng của Pigou)
Cho $n$ là số chẵn. Mỗi người trong $n$ người lái xe đi từ $s$ đến $t$ trên một trong hai con đường: đường $U$ mất $1$ giờ, và đường $V$ mất $k/n$ giờ khi có $k$ người lái xe dùng nó. Nếu mọi người lái xe đi $V$, mỗi người mất $1$ giờ, và một người chuyển sang $U$ vẫn mất $1$ giờ, nên đây là một cân bằng với thời gian trung bình $1$. Nếu một nửa số người lái xe đi mỗi đường, thời gian trung bình là $\frac12 \cdot 1 + \frac12 \cdot \frac12 = \frac34$. Tỉ số giữa chi phí của cân bằng tồi nhất và chi phí nhỏ nhất có thể là cái giá của tình trạng vô chính phủ, một chủ đề của cuốn sách về thiết kế cơ chế.
:::

Braess đã tìm ra một mạng trong đó một con đường mới làm mọi người lái xe đi chậm hơn [@braess1968], với một bản dịch tiếng Anh trong [@braess2005]. Sau đây là một dạng với $4000$ người lái xe đi từ $s$ đến $t$ (@fig:sgam-braess). Các đường $s \to A$ và $B \to t$ mất $T/100$ phút khi có $T$ người lái xe dùng chúng, và các đường $A \to t$ và $s \to B$ mất $45$ phút.

::: figure fig:sgam-braess {fig=c21-sgam-braess width=0.9}
(a) Mạng có hai tuyến đường; ở cân bằng, mỗi tuyến có $2000$ người lái xe đi, và mỗi người mất $65$ phút. (b) Đường mới $A \to B$ không mất thời gian; ở cân bằng, cả $4000$ người lái xe đi $s \to A \to B \to t$, và mỗi người mất $80$ phút.
:::

Trước khi có đường mới, cho mỗi tuyến có $2000$ người lái xe đi. Mỗi người mất $20 + 45 = 65$ phút, và một người đổi tuyến mất $45 + 2001/100 > 65$, nên đây là một cân bằng. Bây giờ thêm một đường $A \to B$ mất $0$ phút. So sánh tuyến $s \to A \to B \to t$ với $s \to A \to t$ đối với một người lái xe, khi những người khác giữ nguyên: cả hai tuyến dùng $s \to A$ với cùng tải, và $B \to t$ mất nhiều nhất $4000/100 = 40 < 45$ phút. Cũng vậy, tuyến mới tốt hơn $s \to B \to t$, vì $s \to A$ mất nhiều nhất $40 < 45$ phút. Vậy tuyến mới trội ngặt hai tuyến cũ, và cân bằng duy nhất đặt mọi người lái xe lên tuyến đó. Bây giờ mỗi người mất $40 + 0 + 40 = 80$ phút, và một người rời tuyến đó mất $40 + 45 = 85$. Đây là **nghịch lý Braess**: con đường mới làm mọi người lái xe đi chậm hơn, từ $65$ lên $80$ phút, như trong thế lưỡng nan của người tù. Phép kiểm thử của gói kiểm tra $65$, $80$ và $85$ bằng `Braess` và `BetterResponse`.

::: check chk:sgam-potential
1. Chứng minh rằng trận chiến giới tính là một trò chơi thế năng, và tìm một thế năng.
2. Trong @ex:sgam-three-routes, tính $P$ tại bộ chiến lược trong đó các người lái xe $1$, $2$ và $3$ đi $\{ a, b \}$, $\{ a, c \}$ và $\{ d \}$.
3. Trong mạng của Braess khi chưa có đường mới, cho $2100$ người lái xe đi $s \to A \to t$. Một người lái xe có thể được lợi gì nhờ đổi tuyến không?
:::
