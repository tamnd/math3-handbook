---
title: "Sự trội"
source: content/C21-game-theory/01-strategic-games/03-sgam-dominance.md
source_hash: "695fd708"
translator: agent
reviewed_by: ""
---

Trong thế lưỡng nan của người tù, chiến lược $D$ tốt hơn $C$ trước mọi lựa chọn của đối thủ, nên một người chơi duy lý không chơi $C$. Mục này làm cho ý tưởng đó chính xác, với các chiến lược hỗn hợp đóng vai chiến lược trội, và loại bỏ dần từng bước các chiến lược bị trội. Mọi trò chơi trong mục này đều hữu hạn.

## Chiến lược bị trội và niềm tin

::: definition def:sgam-dominated (Chiến lược bị trội) {lean="none: không dự định nối với Lean"}
Cho $s_i \in S_i$ và $\sigma_i \in \Delta(S_i)$. Chiến lược hỗn hợp $\sigma_i$ trội ngặt $s_i$ nếu $u_i(\sigma_i, s_{-i}) > u_i(s_i, s_{-i})$ với mọi $s_{-i} \in S_{-i}$. Khi đó $s_i$ là một **chiến lược bị trội ngặt**. Nếu $u_i(\sigma_i, s_{-i}) \ge u_i(s_i, s_{-i})$ với mọi $s_{-i}$, và bất đẳng thức là ngặt với ít nhất một $s_{-i}$, thì $\sigma_i$ trội yếu $s_i$, và $s_i$ là một **chiến lược bị trội yếu**.
:::

Trong thế lưỡng nan của người tù, $D$ trội ngặt $C$ với mỗi người chơi. Định nghĩa chỉ kiểm tra $\sigma_i$ với các bộ chiến lược thuần $s_{-i}$. Khi đó các bất đẳng thức đúng với mỗi trung bình trên $S_{-i}$, như ta dùng ngay sau đây.

Một niềm tin của người chơi $i$ là một [[probability-measure]] trên tập hữu hạn $S_{-i}$, tức là một phần tử $\mu \in \Delta(S_{-i})$. Niềm tin có thể có tương quan: trong một trò chơi có từ ba người chơi trở lên, $\mu$ không nhất thiết là tích của các chiến lược hỗn hợp của những người chơi khác. Với $t \in S_i$ và $\sigma_i \in \Delta(S_i)$ ta viết
$$ u_i(t, \mu) = \sum_{s_{-i} \in S_{-i}} \mu(s_{-i}) \, u_i(t, s_{-i}) , \qquad u_i(\sigma_i, \mu) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \mu) . $$

::: definition def:sgam-best-response (Phản ứng tốt nhất) {lean="none: không dự định nối với Lean"}
Một chiến lược $t \in S_i$ là một **phản ứng tốt nhất** đối với niềm tin $\mu \in \Delta(S_{-i})$ nếu $u_i(t, \mu) \ge u_i(t', \mu)$ với mọi $t' \in S_i$. Ta viết $\mathrm{BR}_i(\mu)$ cho tập các $t$ như vậy. Một chiến lược $s_i$ là một **chiến lược không bao giờ là phản ứng tốt nhất** nếu không có niềm tin $\mu \in \Delta(S_{-i})$ nào thỏa $s_i \in \mathrm{BR}_i(\mu)$. Với một bộ chiến lược hỗn hợp $\sigma_{-i}$, ta viết $\mathrm{BR}_i(\sigma_{-i})$ cho $\mathrm{BR}_i(\mu)$ với niềm tin tích $\mu(s_{-i}) = \prod_{j \ne i} \sigma_j(s_j)$.
:::

Tập $\mathrm{BR}_i(\mu)$ không bao giờ rỗng, vì $S_i$ hữu hạn. Sau đây là một chiến lược không bao giờ là phản ứng tốt nhất, dù không chiến lược thuần nào trội nó. Người chơi hàng có các hàng $T$, $M$ và $B$, và người chơi cột có các cột $L$ và $R$:
$$ u_1(T, \cdot) = (3, 0) , \qquad u_1(M, \cdot) = (1, 1) , \qquad u_1(B, \cdot) = (0, 3) . $$
Cho $q = \mu(L)$. Khi đó $T$ cho $3q$, $M$ cho $1$ và $B$ cho $3 - 3q$. Vậy $M$ là một phản ứng tốt nhất chỉ khi $q \le \frac13$ và $q \ge \frac23$, điều không thể xảy ra. Hàng $T$ không trội $M$, vì $0 < 1$ tại $R$, và $B$ cũng không, vì $0 < 1$ tại $L$. Nhưng chiến lược hỗn hợp $\frac12 T + \frac12 B$ cho $\frac32 > 1$ tại cả hai cột. @fig:sgam-dominance cho thấy ba đường thẳng và tổ hợp này.

::: figure fig:sgam-dominance {fig=c21-sgam-dominance width=0.7}
Các lợi ích của các hàng $T$, $M$ và $B$ đối với niềm tin đặt xác suất $q$ lên $L$. Đường thẳng của $M$ nằm dưới bao trên của hai đường thẳng kia với mọi $q$, và đường nét đứt của $\frac12 T + \frac12 B$ nằm trên nó.
:::

::: theorem thm:sgam-never-best-response (Chiến lược không bao giờ là phản ứng tốt nhất thì bị trội) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn, $i$ là một người chơi và $s_i \in S_i$. Khi đó $s_i$ bị trội ngặt khi và chỉ khi $s_i$ là một chiến lược không bao giờ là phản ứng tốt nhất.
:::

::: proof
Cho $\sigma_i$ trội ngặt $s_i$, và cho $\mu$ là một niềm tin. Lấy trung bình các bất đẳng thức của định nghĩa với các trọng số $\mu(s_{-i})$, ta được $u_i(\sigma_i, \mu) > u_i(s_i, \mu)$. Vế trái là một trung bình có trọng số của các số $u_i(t, \mu)$, nên có một $t$ với $u_i(t, \mu) > u_i(s_i, \mu)$. Vậy $s_i$ không là một phản ứng tốt nhất đối với $\mu$.

Ngược lại, cho $s_i$ là một chiến lược không bao giờ là phản ứng tốt nhất. Khi đó $S_i$ có phần tử thứ hai, vì một chiến lược duy nhất là một phản ứng tốt nhất đối với mỗi niềm tin. Cho $T = S_i \setminus \{ s_i \}$, và định nghĩa ma trận $P$ với các hàng $t \in T$ và các cột $c \in S_{-i}$ bởi
$$ P_{t c} = u_i(t, c) - u_i(s_i, c) . $$
Ta dùng các ký hiệu của C4. Trong trò chơi ma trận $P$, người chơi hàng chọn $t \in T$, và một chiến lược hỗn hợp $x \in \Delta(S_{-i})$ của người chơi cột là một niềm tin của người chơi $i$, với $(P x)_t = u_i(t, x) - u_i(s_i, x)$. Vì $s_i$ không là một phản ứng tốt nhất đối với $x$, có một $t \in T$ với $(P x)_t > 0$. Vậy $\max_t (P x)_t > 0$ với mọi $x$. Theo @thm:lpsx-minimax có $y^* \in \Delta(T)$, $x^*$ và $v$ với
$$ \min_c \, (P^{\mathsf T} y^*)_c = v = \max_t \, (P x^*)_t > 0 . $$
Đặt $\sigma_i(t) = y^*_t$ với $t \in T$ và $\sigma_i(s_i) = 0$. Với mỗi $c \in S_{-i}$,
$$ u_i(\sigma_i, c) - u_i(s_i, c) = \sum_{t \in T} y^*_t P_{t c} \ge v > 0 , $$
vì các trọng số $y^*_t$ có tổng bằng $1$. Vậy $\sigma_i$ trội ngặt $s_i$.
:::

Chứng minh này theo [@osborne1994, Lemma 60.1], nơi một trò chơi cạnh tranh ngặt được dùng theo cùng cách; Osborne và Rubinstein ghi công kết quả cho [@pearce1984]. Chứng minh cũng là một thuật toán: chiến lược $s_i$ bị trội ngặt khi và chỉ khi giá trị $v$ của trò chơi ma trận $P$ dương. Hàm `Dominated` dựng $P$ và tính giá trị của nó cùng một $y^*$ tối ưu bằng một phương pháp đơn hình nhỏ, `Value`, trong số học hữu tỉ chính xác. Với trò chơi của @fig:sgam-dominance, hàm tìm được $v = \frac12$ và chiến lược trội $(\frac12, 0, \frac12)$.

```go file=examples/C21/strategic/strategic.go region=dominated
var P [][]*big.Rat // the zero-sum game M(t, c) = U[t][c] - U[s][c] for t ≠ s
var rows []int
for t := range U {
    if t != s {
        row := make([]*big.Rat, len(U[t]))
        for c := range row {
            row[c] = new(big.Rat).Sub(U[t][c], U[s][c])
        }
        P, rows = append(P, row), append(rows, t)
    }
}
v, y := Value(P)
if v.Sign() <= 0 {
    return false, nil // some belief makes s a best response
}
```

::: remark rem:sgam-independent-beliefs (Niềm tin độc lập)
Định lý dùng các niềm tin có tương quan. Trong một trò chơi hai người, mỗi niềm tin là một chiến lược hỗn hợp của người chơi kia, nên không có gì thay đổi. Trong một trò chơi ba người, một người chơi tin rằng hai người kia chọn độc lập với nhau thì có ít niềm tin hơn. Khi đó một chiến lược có thể là một phản ứng tốt nhất đối với một niềm tin có tương quan nào đó, và do đó không bị trội ngặt, nhưng không là phản ứng tốt nhất đối với niềm tin tích nào. @exr:sgam-three-player-belief cho một trò chơi như vậy.
:::

## Loại bỏ lặp

Một người chơi duy lý không bao giờ chơi một chiến lược bị trội ngặt. Nếu những người chơi khác biết điều đó, họ có thể loại bỏ nó, và khi đó các chiến lược mới có thể trở thành bị trội. Với các tập $X_i \subseteq S_i$ có $X_i \neq \emptyset$, cho $X = X_1 \times \dots \times X_n$, và cho $G_X$ là trò chơi với các tập chiến lược $X_i$ và các lợi ích $u_i$ thu hẹp lên $X$. Trong $G_X$, một chiến lược trội một chiến lược của người chơi $i$ là một chiến lược hỗn hợp trên $X_i$.

::: definition def:sgam-elimination (Loại bỏ lặp) {lean="none: không dự định nối với Lean"}
Một dãy loại bỏ là một dãy hữu hạn $S = X^0 \supsetneq X^1 \supsetneq \dots \supsetneq X^K$ các tích của các tập khác rỗng sao cho $X^{k+1}$ có được từ $X^k$ bằng cách loại bỏ một số chiến lược, mỗi chiến lược đó bị trội ngặt trong $G_{X^k}$. Dãy là cực đại nếu không chiến lược nào bị trội ngặt trong $G_{X^K}$. **Loại bỏ lặp các chiến lược bị trội ngặt** là việc đi từ $S$ đến tập cuối cùng của một dãy cực đại.
:::

Một bước có thể loại bỏ nhiều chiến lược, của một người chơi hoặc của nhiều người chơi. Một bước không bao giờ loại bỏ toàn bộ $X^k_i$: một phản ứng tốt nhất trong $X^k_i$ đối với một niềm tin trên $X^k_{-i}$ không bị trội ngặt trong $G_{X^k}$, theo nửa dễ của @thm:sgam-never-best-response. Trò chơi hữu hạn, nên các dãy cực đại tồn tại. Các dãy khác nhau loại bỏ các chiến lược theo các thứ tự khác nhau, và định lý tiếp theo nói rằng thứ tự không quan trọng.

::: theorem thm:sgam-iterated-elimination (Tính độc lập với thứ tự) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn. Mọi dãy loại bỏ cực đại đều kết thúc tại cùng một tập $X^\infty$. Mỗi $x_i \in X^\infty_i$ là một phản ứng tốt nhất, trong số mọi chiến lược thuộc $S_i$, đối với một niềm tin $\mu \in \Delta(X^\infty_{-i})$ nào đó.
:::

Kế hoạch của chứng minh:

1. tại tập cuối $Z$ của một dãy cực đại, mỗi chiến lược là một phản ứng tốt nhất trong $G_Z$, theo @thm:sgam-never-best-response;
2. một phản ứng tốt nhất trong $S_i$ đối với một niềm tin trên $Z_{-i}$ không bao giờ bị loại bỏ, nên các phản ứng tốt nhất của bước 1 là các phản ứng tốt nhất trong $S_i$;
3. bằng quy nạp, $Z$ nằm trong mỗi tập của mọi dãy loại bỏ khác;
4. khi đó hai dãy cực đại kết thúc tại cùng một tập.

::: proof
Bước 1. Cho $Z$ là tập cuối cùng của một dãy cực đại $X^0 \supsetneq \dots \supsetneq X^K$. Không chiến lược nào bị trội ngặt trong $G_Z$, nên theo @thm:sgam-never-best-response áp dụng cho $G_Z$, mỗi $z_i \in Z_i$ là một phản ứng tốt nhất trong $Z_i$ đối với một niềm tin $\mu \in \Delta(Z_{-i})$ nào đó.

Bước 2. Cố định $z_i$ và $\mu$ như vậy, và cho $t^*$ cực đại hóa $u_i(\cdot, \mu)$ trên $S_i$. Ta chứng minh $t^* \in Z_i$. Nếu không, $t^*$ đã bị loại bỏ ở một bước $k$ nào đó, vì bị trội ngặt trong $G_{X^k}$ bởi một $\sigma$ nào đó trên $X^k_i$. Niềm tin $\mu$ chỉ đặt xác suất lên $Z_{-i} \subseteq X^k_{-i}$, nên phép lấy trung bình ở nửa đầu của chứng minh @thm:sgam-never-best-response cho một $t \in X^k_i$ với $u_i(t, \mu) > u_i(t^*, \mu)$, trái với cách chọn $t^*$. Vậy $t^* \in Z_i$, và $u_i(z_i, \mu) \ge u_i(t^*, \mu) = \max_{S_i} u_i(\cdot, \mu)$. Điều này chứng minh khẳng định thứ hai của định lý cho $Z$.

Bước 3. Cho $Y^0 \supsetneq Y^1 \supsetneq \dots$ là một dãy loại bỏ bất kỳ. Ta chứng minh $Z \subseteq Y^l$ bằng quy nạp theo $l$. Với $l = 0$ điều này đúng, vì $Y^0 = S$. Cho $Z \subseteq Y^l$ và $z_i \in Z_i$. Theo bước 2, $z_i$ là một phản ứng tốt nhất trong $S_i$ đối với một niềm tin trên $Z_{-i} \subseteq Y^l_{-i}$. Theo nửa đầu của @thm:sgam-never-best-response, bây giờ trong trò chơi $G_{Y^l}$, chiến lược $z_i$ không bị trội ngặt ở đó. Vậy nó không bị loại bỏ, và $z_i \in Y^{l+1}_i$.

Bước 4. Cho $Z'$ là tập cuối cùng của một dãy cực đại thứ hai. Theo bước 3, $Z \subseteq Z'$, và khi đổi vai trò, $Z' \subseteq Z$. Vậy $Z = Z'$.
:::

Chứng minh này theo chứng minh của [@osborne1994, Proposition 61.2], và nhận xét ngay sau đó trong sách cho tính độc lập với thứ tự. Sau đây là một trò chơi mà phép loại bỏ cần một chiến lược trội hỗn hợp. Các hàng là $T$, $M$ và $B$, và các cột là $L$, $C$ và $R$:
$$ A = \begin{pmatrix} 4 & 0 & 0 \\ 1 & 1 & 3 \\ 0 & 4 & 0 \end{pmatrix} , \qquad B = \begin{pmatrix} 2 & 3 & 1 \\ 3 & 0 & 2 \\ 1 & 2 & 0 \end{pmatrix} . $$ {#eq:sgam-elimination-game}
Lúc đầu không hàng nào bị trội, vì $M$ là hàng tốt duy nhất đối với $R$. Cột $R$ bị trội ngặt bởi $L$. Trong trò chơi còn lại, hàng $M$ có các lợi ích $(1, 1)$, và tổ hợp $\frac12 T + \frac12 B$ cho $(2, 2)$; riêng $T$ hay riêng $B$ đều không trội $M$. Sau đó $L$ bị trội bởi $C$, và cuối cùng $T$ bị trội bởi $B$. Trò chơi kết thúc tại $(B, C)$, với các lợi ích $(4, 2)$. Hàm `Eliminate` loại bỏ mỗi lần một chiến lược, bằng phép thử `Dominated`, và nó kết thúc tại $(B, C)$ dù nó xét các hàng trước hay các cột trước, như định lý nói.

```go file=examples/C21/strategic/strategic.go region=eliminate
for {
    removed := false
    for pass := 0; pass < 2 && !removed; pass++ {
        player := pass
        if colsFirst {
            player = 1 - pass
        }
        own, other := rows, cols
        if player == 1 {
            own, other = cols, rows
        }
        U := make([][]*big.Rat, len(own)) // the payoffs of the player in the game that is left
        for a, s := range own {
            U[a] = make([]*big.Rat, len(other))
            for b, t := range other {
                if player == 0 {
                    U[a][b] = g.A[s][t]
                } else {
                    U[a][b] = g.B[t][s]
                }
            }
        }
        for a := range own {
            if d, sigma := Dominated(U, a); d {
                mix := map[int]*big.Rat{}
                for b, p := range sigma {
                    if p.Sign() > 0 {
                        mix[own[b]] = p
                    }
                }
                steps = append(steps, Step{player, own[a], mix})
                own = append(append([]int{}, own[:a]...), own[a+1:]...)
                removed = true
                break
            }
        }
        if player == 0 {
            rows = own
        } else {
            cols = own
        }
    }
    if !removed {
        break
    }
}
```

## Sự trội yếu phụ thuộc vào thứ tự

Định lý không còn đúng với sự trội yếu. Hãy xét trò chơi của [@osborne1994, Section 4.3]:

|  | $L$ | $R$ |
| --- | --- | --- |
| $T$ | $(1, 1)$ | $(0, 0)$ |
| $M$ | $(1, 1)$ | $(2, 1)$ |
| $B$ | $(0, 0)$ | $(2, 1)$ |

Hàng $M$ trội yếu cả $T$ lẫn $B$. Nếu ta loại bỏ $T$ trước, thì $R$ trội yếu $L$, và trò chơi kết thúc với các hàng $M$ và $B$ đối với $R$, nơi mọi lợi ích đều là $(2, 1)$. Nếu ta loại bỏ $B$ trước, thì $L$ trội yếu $R$, và trò chơi kết thúc với $T$ và $M$ đối với $L$, nơi mọi lợi ích đều là $(1, 1)$. Vậy thứ tự làm thay đổi các lợi ích ở cuối (@fig:sgam-weak-order).

::: figure fig:sgam-weak-order {fig=c21-sgam-weak-order width=0.9}
(a) Việc loại bỏ $T$ rồi loại bỏ $L$ để lại các ô được tô nền, với các lợi ích $(2, 1)$. (b) Việc loại bỏ $B$ rồi loại bỏ $R$ để lại các ô được tô nền, với các lợi ích $(1, 1)$.
:::

::: check chk:sgam-dominance
1. Cho $u_1(T, \cdot) = (4, 0)$, $u_1(M, \cdot) = (1, 1)$ và $u_1(B, \cdot) = (0, 4)$ đối với $L$ và $R$. Tìm mọi $p$ để $p T + (1 - p) B$ trội ngặt $M$.
2. Thực hiện phép loại bỏ cho @eq:sgam-elimination-game, bắt đầu với các hàng. Chiến lược nào bị loại đầu tiên?
3. Một chiến lược bị trội yếu có thể là một phản ứng tốt nhất đối với một niềm tin nào đó không?
:::
