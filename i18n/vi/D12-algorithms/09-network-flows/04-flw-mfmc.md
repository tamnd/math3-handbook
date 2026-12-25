---
title: "Định lý luồng cực đại lát cắt cực tiểu"
source: content/D12-algorithms/09-network-flows/04-flw-mfmc.md
source_hash: "bc703f05"
translator: agent
reviewed_by: ""
---

Khi phương pháp Ford-Fulkerson dừng, mạng thặng dư không có đường đi nào từ $s$ tới $t$. Khi đó các đỉnh mà $s$ vẫn tới được trong $N_f$ tạo thành một phía của một lát cắt, và lát cắt này đầy. Chỉ một nhận xét này chứng minh định lý chính của chương.

## Định lý

Một luồng cực đại tồn tại với mọi khả năng thông qua thực. Các luồng tạo thành một tập đóng và bị chặn trong không gian $\mathbb{R}^{n^2}$ các hàm trên các cặp, vì các điều kiện của @def:flw-flow là hữu hạn bất đẳng thức và phương trình. Giá trị $|f|$ là một hàm liên tục trên tập này, nên nó đạt giá trị lớn nhất. **Định lý luồng cực đại lát cắt cực tiểu** nói rằng giá trị này là khả năng thông qua nhỏ nhất của một lát cắt.

::: theorem thm:flw-max-flow-min-cut (Luồng cực đại lát cắt cực tiểu) {lean="none: thư viện này chỉ có một số phép suy ra, chưa có việc luồng cực đại có một lát cắt cùng giá trị"}
Với một luồng $f$ trong một mạng $N$, ba điều kiện sau là tương đương.

1. $f$ là một luồng cực đại.
2. Mạng thặng dư $N_f$ không có đường đi nào từ $s$ tới $t$.
3. $|f| = c(S, T)$ với một lát cắt $(S, T)$ nào đó.

Đặc biệt, giá trị lớn nhất của một luồng bằng khả năng thông qua nhỏ nhất của một lát cắt.
:::

::: proof
1 kéo theo 2. Nếu $N_f$ có một đường đi từ $s$ tới $t$, thì tăng luồng dọc theo nó sẽ cho một luồng có giá trị lớn hơn, theo @prop:flw-augment. Khi đó $f$ không phải là một luồng cực đại.

2 kéo theo 3. Cho $S$ là tập các đỉnh mà $s$ tới được trong $N_f$, và cho $T = V \setminus S$. Khi đó $s \in S$ và, theo 2, $t \in T$, nên $(S, T)$ là một lát cắt. Cho $u \in S$ và $v \in T$. Khi đó $(u, v)$ không phải là một cung của $N_f$, vì nếu không thì $s$ sẽ tới được $v$. Vậy
$$0 = c_f(u, v) = \bigl( c(u, v) - f(u, v) \bigr) + f(v, u).$$
Cả hai số hạng trong tổng đều ít nhất là 0, nên cả hai bằng 0: $f(u, v) = c(u, v)$ và $f(v, u) = 0$. Theo @lem:flw-cut-flow, $|f| = f(S, T) - f(T, S) = c(S, T) - 0$.

3 kéo theo 1. Đây là @prop:flw-weak-duality.

Với khẳng định cuối, lấy một luồng cực đại $f$. Theo 1 và 3, một lát cắt nào đó có khả năng thông qua $|f|$, và theo @prop:flw-weak-duality, không lát cắt nào có khả năng thông qua nhỏ hơn.
:::

Chứng minh của “2 kéo theo 3” là một thuật toán. Khi một luồng không còn đường tăng nào, một phép tìm kiếm trong $N_f$ cho một lát cắt cực tiểu.

::: algorithm alg:flw-min-cut (Một lát cắt cực tiểu từ một luồng cực đại)
Đầu vào: một mạng $N$ và một luồng cực đại $f$.

1. tìm kiếm trong $N_f$ từ $s$, theo chiều rộng hoặc theo chiều sâu
2. cho $S$ là tập các đỉnh tới được, và $T = V \setminus S$
3. trả về lát cắt $(S, T)$
:::

Phép tìm kiếm mất $O(n + m)$ bước. Trong Go, `MinCut` gọi `Distances`, một phép tìm kiếm theo chiều rộng qua các cung có khả năng thông qua thặng dư dương, và đặt mỗi đỉnh có khoảng cách hữu hạn vào phía của $s$.

```go file=examples/D12/flow/mincut.go region=min-cut
dist := g.Distances(s)
side := make([]bool, g.N())
for v, d := range dist {
    side[v] = d >= 0 // reachable from s in the residual network
}
return side
```

Với luồng của @fig:flw-opening, phép tìm kiếm từ $s$ tới được $a$, $b$ và $d$. Nó dừng ở đó, vì các cung $ac$, $dc$ và $df$ đều đầy và không cung nào có luồng đi vào $\{s, a, b, d\}$ từ bên ngoài. Vậy lát cắt là lát cắt tô bóng trong hình, có khả năng thông qua 13. Các phép thử của gói Go kiểm tra trên 500 mạng ngẫu nhiên rằng `CutCapacity` của lát cắt này bằng giá trị của luồng, và không lát cắt nào tìm được bằng cách tìm qua mọi tập con là nhỏ hơn.

## Luồng nguyên

Với các khả năng thông qua nguyên, phương pháp Ford-Fulkerson dừng tại một luồng nguyên, theo @prop:flw-ford-fulkerson-integer, và định lý cho thấy luồng này là cực đại. Đây là **định lý tính nguyên**. Đó là lý do tại sao luồng giải được các bài toán về các đối tượng nguyên vẹn, như cặp ghép và đường đi.

::: theorem thm:flw-integrality (Tính nguyên) {lean="none: chứng minh cần trường hợp nguyên của phương pháp Ford-Fulkerson, mà thư viện này chưa phát biểu"}
Nếu mọi khả năng thông qua của $N$ đều là số nguyên, thì $N$ có một luồng cực đại $f$ trong đó mỗi $f(u, v)$ là một số nguyên, và giá trị lớn nhất là một số nguyên. Phương pháp Ford-Fulkerson tìm được một luồng như vậy, với mọi cách chọn đường tăng.
:::

::: proof
Theo @prop:flw-ford-fulkerson-integer, phương pháp dừng tại một luồng nguyên $f$. Nó dừng vì $N_f$ không có đường đi nào từ $s$ tới $t$. Vậy $f$ là một luồng cực đại theo @thm:flw-max-flow-min-cut.
:::

Định lý không nói rằng mỗi luồng cực đại đều nguyên. Lấy các cung $sa$, $ab$, $ac$, $bt$ và $ct$, tất cả đều có khả năng thông qua 1. Luồng có giá trị 1 trên $sa$ và $\frac12$ trên bốn cung còn lại có giá trị lớn nhất 1, nhưng nó không nguyên. Định lý chỉ nói rằng tồn tại một luồng cực đại nguyên, và phương pháp tìm được một luồng như vậy.

Khả năng thông qua hữu tỉ quy về số nguyên. Nhân mọi khả năng thông qua với một mẫu số chung $D$, tìm một luồng cực đại, và chia nó cho $D$. Vậy phương pháp cũng dừng với các khả năng thông qua hữu tỉ. Với các khả năng thông qua vô tỉ, nó có thể không dừng. L. R. Ford và D. R. Fulkerson đưa ra một mạng có các khả năng thông qua vô tỉ và một cách chọn đường tăng mà với nó phương pháp chạy mãi mãi [@ford1962]. Tệ hơn, giá trị của các luồng hội tụ, nhưng tới một giới hạn nhỏ hơn giá trị lớn nhất. U. Zwick tìm ra các mạng nhỏ nhất có hành vi này [@zwick1995]. Quy tắc của @sec:flw-edmonds-karp tránh được vấn đề: với các đường đi ngắn nhất, phương pháp dừng sau nhiều nhất $nm$ lần tăng luồng với mọi khả năng thông qua thực.

## Các hệ quả của chứng minh

Theo @prop:flw-weak-duality, mỗi luồng cực đại làm đầy các cung thuận của mỗi lát cắt cực tiểu và để trống các cung nghịch của nó. Lát cắt của @alg:flw-min-cut có phía $S$ nhỏ nhất trong mọi lát cắt cực tiểu (@exr:flw-min-cut-from-flow). Một luồng và một lát cắt có cùng khả năng thông qua tạo thành một chứng chỉ ngắn, mà bất kỳ ai cũng có thể kiểm tra trong $O(n + m)$ bước.

::: check chk:flw-mfmc
1. Trong chứng minh của “2 kéo theo 3”, tại sao $t \notin S$?
2. Một mạng có các khả năng thông qua nguyên và một luồng cực đại có giá trị $7.5$. Tại sao điều này không thể xảy ra?
3. Tìm mọi lát cắt cực tiểu của mạng của @fig:flw-augment.
:::
