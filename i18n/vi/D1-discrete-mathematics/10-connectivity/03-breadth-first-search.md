---
title: Khoảng cách và tìm kiếm theo chiều rộng
source: content/D1-discrete-mathematics/10-connectivity/03-breadth-first-search.md
source_hash: "8f796caf"
translator: agent
reviewed_by: ""
---

Chuyến đi ngắn nhất từ một thị trấn tới một thị trấn khác cần đổi tàu bao nhiêu lần? Trong một đồ thị, câu hỏi này hỏi số bước ít nhất của một hành trình. Mục này định nghĩa khoảng cách giữa hai đỉnh và đưa ra thuật toán tính tất cả các khoảng cách từ một đỉnh.

## Khoảng cách

::: definition def:graph-distance (Khoảng cách)
Cho $u$ và $v$ là các đỉnh của một đồ thị $G$. **Khoảng cách** $d(u, v)$ là độ dài nhỏ nhất của một hành trình từ $u$ tới $v$. Khi $v$ không đi tới được từ $u$, ta đặt $d(u, v) = \infty$.
:::

::: lean def:graph-distance
:::

Theo @prop:walk-contains-path, một hành trình ngắn nhất là một đường đi, nên $d(u, v)$ cũng là độ dài nhỏ nhất của một đường đi từ $u$ tới $v$. Khoảng cách có các tính chất của khoảng cách trong hình học: $d(u, v) = 0$ khi và chỉ khi $u = v$, $d(u, v) = d(v, u)$, và
$$ d(u, w) \le d(u, v) + d(v, w) , $$ {#eq:conn-triangle}
vì một hành trình ngắn nhất từ $u$ tới $v$ nối tiếp bởi một hành trình ngắn nhất từ $v$ tới $w$ là một hành trình từ $u$ tới $w$. [Đường kính]{.idx} của một đồ thị liên thông là khoảng cách lớn nhất giữa hai đỉnh của nó. Trong $C_n$ đường kính là $\lfloor n/2 \rfloor$, và trong siêu lập phương $Q_d$ đường kính là $d$, vì khoảng cách giữa hai từ là số vị trí mà chúng khác nhau.

## Phép tìm kiếm

Cố định một đỉnh xuất phát $s$. Các đỉnh ở khoảng cách 1 là các đỉnh kề của $s$. Các đỉnh ở khoảng cách 2 là các đỉnh kề của những đỉnh này mà chưa được thấy trước đó, và cứ thế tiếp tục. Phép tìm kiếm đi theo ý tưởng này là **tìm kiếm theo chiều rộng**. Nó giữ các đỉnh đã tìm thấy nhưng chưa xét tới trong một [hàng đợi]{.idx}. Các phần tử mới vào cuối hàng đợi, và phần tử tiếp theo được xử lý lấy từ đầu hàng đợi.

::: algorithm alg:bfs (Tìm kiếm theo chiều rộng từ s)
1. đặt $\mathrm{dist}(s) = 0$, và $\mathrm{dist}(v) = -1$ với mỗi đỉnh $v$ khác; cho $s$ vào hàng đợi
2. trong khi hàng đợi chưa rỗng:
3. $\quad$ lấy đỉnh $u$ ở đầu hàng đợi
4. $\quad$ với mỗi đỉnh kề $v$ của $u$ có $\mathrm{dist}(v) = -1$:
5. $\quad\quad$ đặt $\mathrm{dist}(v) = \mathrm{dist}(u) + 1$ và $\mathrm{parent}(v) = u$, và cho $v$ vào cuối hàng đợi
:::

::: lean alg:bfs
:::

Giá trị $-1$ đánh dấu một đỉnh mà phép tìm kiếm chưa tìm thấy. Hàm `Search` của `examples/D1/bfs` thực hiện các bước này trên kiểu đồ thị của Chương 9:

```go file=examples/D1/bfs/bfs.go region=bfs
dist[s] = 0
queue := []int{s}
for len(queue) > 0 {
    u := queue[0] // take the vertex at the front of the queue
    queue = queue[1:]
    for _, v := range g.Neighbors(u) {
        if dist[v] == -1 { // v is new: it goes into the next layer
            dist[v] = dist[u] + 1
            parent[v] = u
            queue = append(queue, v)
        }
    }
}
```

Mỗi đỉnh vào hàng đợi nhiều nhất một lần, vì dấu của nó không còn là $-1$ khi nó vào hàng đợi. Khi $u$ rời hàng đợi, phép tìm kiếm xét $\deg(u)$ đỉnh kề của nó. Vì vậy thời gian chạy tỉ lệ với $n + \sum_u \deg(u) = n + 2m$ theo @thm:handshake: phép tìm kiếm đọc mỗi danh sách kề một lần. Các cạnh nối mỗi đỉnh $v \ne s$ với đỉnh cha của nó tạo thành [cây tìm kiếm]{.idx}, được vẽ bằng màu trong @fig:bfs-layers.

::: figure fig:bfs-layers {fig=d1-bfs-layers width=0.85}
Tìm kiếm theo chiều rộng từ $s$. Mỗi đỉnh đứng trong cột ứng với khoảng cách của nó tới $s$, được ghi ở bên dưới. Các cạnh tô màu nối mỗi đỉnh với đỉnh cha của nó; các cạnh màu xám là các cạnh còn lại của đồ thị. Không có cạnh nào nhảy qua một cột.
:::

## Vì sao phép tìm kiếm đúng

Phép tìm kiếm tìm thấy các đỉnh theo thứ tự khoảng cách của chúng tới $s$. Chứng minh đi theo ý tưởng này.

::: theorem thm:bfs-distance (Tìm kiếm theo chiều rộng tìm ra các khoảng cách)
Khi @alg:bfs dừng, $\mathrm{dist}(v) = d(s, v)$ với mọi đỉnh $v$ đi tới được từ $s$, và $\mathrm{dist}(v) = -1$ với các đỉnh còn lại. Với mỗi $v \ne s$ có $\mathrm{dist}(v) \ge 0$, hành trình đi ngược theo các đỉnh cha, $(v, \mathrm{parent}(v), \mathrm{parent}(\mathrm{parent}(v)), \dots, s)$, là một đường đi ngắn nhất từ $v$ tới $s$.
:::

::: proof
Thứ nhất, $\mathrm{dist}(v) \ge d(s, v)$ với mọi đỉnh $v$ đã tìm thấy. Thật vậy, các đỉnh cha cho một hành trình từ $v$ tới $s$ có độ dài $\mathrm{dist}(v)$, vì mỗi đỉnh kề với đỉnh cha của nó và giá trị của nó lớn hơn giá trị của đỉnh cha đúng 1.

Thứ hai, các giá trị trong hàng đợi không bao giờ giảm, và tại mỗi thời điểm chúng nhận nhiều nhất hai giá trị liền nhau $t$ và $t + 1$. Điều này đúng lúc bắt đầu, khi hàng đợi chỉ chứa $s$. Một bước lấy từ đầu hàng đợi một đỉnh $u$ có giá trị nhỏ nhất $t$ và cho vào cuối hàng đợi các đỉnh có giá trị $t + 1$. Vì vậy hai tính chất vẫn đúng. Suy ra các đỉnh rời hàng đợi theo một thứ tự mà $\mathrm{dist}$ không giảm.

Thứ ba, $\mathrm{dist}(v) \le d(s, v)$. Giả sử không phải vậy, và trong các đỉnh đi tới được mà bất đẳng thức này sai, chọn $v$ có $d(s, v) = k$ nhỏ nhất. Khi đó $v \ne s$, nên $k \ge 1$. Gọi $u$ là đỉnh đứng trước $v$ trên một đường đi ngắn nhất từ $s$ tới $v$. Khi đó $d(s, u) = k - 1$, nên $\mathrm{dist}(u) = k - 1$ theo cách chọn $v$, và $u$ rời hàng đợi tại một thời điểm nào đó. Tại thời điểm đó, hoặc $v$ đã được tìm thấy, hoặc $u$ tìm thấy nó. Nếu $u$ tìm thấy nó, $\mathrm{dist}(v) = k$. Nếu $v$ đã được tìm thấy trước đó, nó được tìm thấy bởi một đỉnh $w$ rời hàng đợi trước $u$, nên $\mathrm{dist}(v) = \mathrm{dist}(w) + 1 \le \mathrm{dist}(u) + 1 = k$. Trong cả hai trường hợp $\mathrm{dist}(v) \le k$, mâu thuẫn. Đặc biệt, mọi đỉnh đi tới được đều được tìm thấy.

Một đỉnh không đi tới được thì không bao giờ được tìm thấy, vì phép tìm kiếm chỉ di chuyển theo các cạnh. Vì vậy $\mathrm{dist}(v) = d(s, v)$ với các đỉnh đi tới được, và hành trình theo các đỉnh cha có độ dài $d(s, v)$, nên nó là một hành trình ngắn nhất và do đó là một đường đi.
:::

::: lean thm:bfs-distance
:::

Định lý có một hình ảnh trực quan: trong @fig:bfs-layers không có cạnh nào nối hai cột không đứng cạnh nhau. Một cạnh $uv$ cho $d(s, v) \le d(s, u) + 1$ theo @eq:conn-triangle, và cả chiều ngược lại, nên hai khoảng cách chênh nhau nhiều nhất 1.

## Phép tìm kiếm cho ta những gì

Hàm `Path` của `examples/D1/bfs` trả về hành trình theo các đỉnh cha theo thứ tự từ $s$ tới $t$, một đường đi ngắn nhất. Hàm `Components` chạy phép tìm kiếm từ mỗi đỉnh mà chưa phép tìm kiếm nào trước đó tìm thấy, và gán cho mỗi đỉnh số hiệu thành phần của nó. Thời gian chạy của nó lại tỉ lệ với $n + m$, vì mỗi đỉnh được tìm thấy bởi đúng một phép tìm kiếm.

::: example ex:conn-bfs-run (Một phép tìm kiếm bằng tay)
Lấy chu trình $C_6$ với các đỉnh $0, \dots, 5$ theo thứ tự, và thêm cạnh $14$. Bắt đầu tại $s = 0$, với các đỉnh kề theo thứ tự tăng dần. Hàng đợi là $(0)$, rồi $(1, 5)$, rồi $(5, 2, 4)$ sau khi 1 tìm thấy 2 và 4, rồi $(2, 4)$, vì 5 không tìm thấy đỉnh mới nào, rồi $(4, 3)$ và $(3)$. Các khoảng cách là $0, 1, 2, 3, 2, 1$ với các đỉnh $0, \dots, 5$, và đường đi tới 3 theo các đỉnh cha là $(0, 1, 2, 3)$.
:::

::: pitfall pit:conn-mark-early (Đánh dấu một đỉnh khi nó vào hàng đợi)
Phép tìm kiếm đặt $\mathrm{dist}(v)$ khi $v$ vào hàng đợi, không phải khi nó ra khỏi hàng đợi. Nếu chờ tới lúc đó, một đỉnh có hai đỉnh kề trong cùng một lớp sẽ vào hàng đợi hai lần, và trong một đồ thị dày, hàng đợi có thể lớn tới cỡ $m$ phần tử.
:::

::: check chk:conn-bfs
1. Tìm các khoảng cách từ một đỉnh của đồ thị Petersen tới tất cả các đỉnh khác. Đường kính của đồ thị Petersen là bao nhiêu?
2. Trong @ex:conn-bfs-run, điều gì thay đổi nếu phép tìm kiếm lấy các đỉnh kề theo thứ tự giảm dần?
3. Vì sao một phép tìm kiếm dùng ngăn xếp, trong đó phần tử tiếp theo lấy từ cuối, không tìm ra các khoảng cách?
:::
