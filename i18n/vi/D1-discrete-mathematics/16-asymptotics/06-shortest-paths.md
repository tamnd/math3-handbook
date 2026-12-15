---
title: Đường đi ngắn nhất
source: content/D1-discrete-mathematics/16-asymptotics/06-shortest-paths.md
source_hash: "b35bbfb6"
translator: agent
reviewed_by: ""
---

Một bản đồ đường sá là một đồ thị mà các cạnh có độ dài. Để tìm tuyến đường ngắn nhất từ một thị trấn đến mọi thị trấn khác, tìm kiếm theo chiều rộng là không đủ: nó đếm cạnh, mà một tuyến đường có nhiều cạnh hơn vẫn có thể ngắn hơn. Năm 1956, E. W. Dijkstra tìm ra một phương pháp giải bài toán này sau khoảng hai mươi phút suy nghĩ, và ông công bố nó vào năm 1959 [@dijkstra1959]. Ngày nay nó vẫn là nền tảng của các trình lập lộ trình.

## Khoảng cách có trọng số

Cho $G$ là một đồ thị trong đó mỗi cạnh $e$ có một trọng số $w(e) \ge 0$, như trong các đồ thị có trọng số của Chương 11. Độ dài của một hành trình là tổng các trọng số của các cạnh của nó, mỗi cạnh được tính bằng số lần hành trình dùng nó. Khoảng cách $d_w(s, v)$ là độ dài nhỏ nhất của một hành trình từ $s$ đến $v$, và $d_w(s, v) = \infty$ khi không có hành trình nào từ $s$ đến được $v$. Khi mọi trọng số bằng 1, đây là khoảng cách của @def:graph-distance.

Độ dài nhỏ nhất tồn tại. Một hành trình từ $s$ đến $v$ chứa một đường đi từ $s$ đến $v$ (@prop:walk-contains-path), mà các cạnh của nó là một số cạnh của hành trình. Vì các trọng số không âm, đường đi không dài hơn hành trình. Có hữu hạn đường đi, nên một trong số chúng có độ dài nhỏ nhất, và không hành trình nào ngắn hơn. Một đường đi như vậy là một đường đi ngắn nhất.

Các đường đi ngắn nhất có một tính chất hữu ích: mỗi phần của một đường đi ngắn nhất là một đường đi ngắn nhất giữa hai đầu của nó. Nếu một phần có thể được thay bằng một hành trình ngắn hơn, cả đường đi sẽ trở nên ngắn hơn. Đặc biệt, nếu cạnh cuối của một đường đi ngắn nhất từ $s$ đến $v$ là $uv$, thì
$$ d_w(s, v) = d_w(s, u) + w(uv) . $$ {#eq:asy-last-edge}

## Thuật toán

Thuật toán Dijkstra tìm các đỉnh theo thứ tự khoảng cách của chúng tới $s$. Nó giữ một tập $F$ các đỉnh đã hoàn tất, có khoảng cách đã biết, và với mỗi đỉnh $v$ khác, một khoảng cách tạm thời $D(v)$: độ dài của hành trình tốt nhất tới $v$ tìm được cho đến lúc đó. Trong mỗi vòng, nó hoàn tất đỉnh chưa hoàn tất có khoảng cách tạm thời nhỏ nhất, rồi xét các cạnh đi ra từ đỉnh này.

::: algorithm alg:dijkstra (Thuật toán Dijkstra)
Đầu vào: một đồ thị với các trọng số $w(e) \ge 0$ và một đỉnh $s$.

1. đặt $D(s) = 0$, và $D(v) = \infty$ với $v \ne s$; đặt $F = \emptyset$
2. chừng nào có một đỉnh $v \notin F$ với $D(v) < \infty$:
3. $\quad$ chọn một đỉnh $u$ như vậy có $D(u)$ nhỏ nhất, và thêm $u$ vào $F$
4. $\quad$ với mỗi cạnh $uv$ có $v \notin F$:
5. $\quad\quad$ nếu $D(u) + w(uv) < D(v)$: đặt $D(v) = D(u) + w(uv)$ và $P(v) = u$
6. trả về $D$ và $P$
:::

Dòng 5 được gọi là nới lỏng cạnh $uv$: hành trình tới $u$ tìm được cho đến lúc đó, tiếp theo là cạnh $uv$, là một hành trình tốt hơn tới $v$. Đỉnh $P(v)$ là đỉnh đứng trước $v$ trên hành trình này. @fig:dijkstra-steps cho thấy một lần chạy trên một đồ thị có sáu đỉnh.

::: figure fig:dijkstra-steps {fig=d1-dijkstra-steps width=1.0}
Thuật toán Dijkstra từ $s$ trong bốn khung hình. Các đỉnh đã hoàn tất được tô kín, và mỗi đỉnh mang khoảng cách tạm thời $D$ của nó. Các cạnh từ $P(v)$ đến $v$ được vẽ đậm, và một khoảng cách đã giảm so với khung hình trước được tô màu. (a) Sau khi $s$ hoàn tất. (b) Sau $b$: khoảng cách của $a$ giảm từ 4 xuống 3. (c) Sau $a$ và $c$. (d) Lúc kết thúc; các cạnh đậm tạo thành một cây các đường đi ngắn nhất.
:::

Trong lần chạy này, thuật toán hoàn tất $s$ (0), $b$ (1), $a$ (3), $c$ (8), $d$ (10) và $t$ (13). Bốn khoảng cách tạm thời giảm xuống. Khi $b$ hoàn tất, $D(a)$ giảm từ 4 xuống 3, và khi $a$ hoàn tất, $D(c)$ giảm từ 9 xuống 8. Khi $c$ hoàn tất, $D(d)$ giảm từ 11 xuống 10, và khi $d$ hoàn tất, $D(t)$ giảm từ 14 xuống 13. Đường đi từ $t$ ngược lại theo $P$ là $t, d, c, a, b, s$, có độ dài $3 + 2 + 5 + 2 + 1 = 13$.

::: theorem thm:dijkstra-correct (Thuật toán Dijkstra là đúng)
Cho $G$ là một đồ thị hữu hạn với các trọng số $w(e) \ge 0$, và $s$ là một đỉnh. Khi thuật toán Dijkstra dừng, $D(v) = d_w(s, v)$ với mọi đỉnh $v$. Với mỗi $v \ne s$ có $D(v) < \infty$, hành trình ngược từ $v$ theo $P$ đến được $s$, và khi đảo ngược, nó là một đường đi ngắn nhất từ $s$ đến $v$.
:::

::: proof
Gọi một hành trình từ $s$ đến $v$ là một $F$-hành trình nếu mọi đỉnh của nó, có thể trừ $v$, đều nằm trong $F$. Ta chỉ ra rằng thuật toán giữ ba bất biến.

(I1) Nếu $D(v) < \infty$, thì $D(v)$ là độ dài của một hành trình từ $s$ đến $v$; với $v \ne s$, hành trình đó kết thúc bằng cạnh từ $P(v)$ đến $v$, và $D(v) = D(P(v)) + w(P(v) v)$ với $P(v) \in F$. Đặc biệt $D(v) \ge d_w(s, v)$.

(I2) $D(u) = d_w(s, u)$ với mọi $u \in F$.

(I3) Với $v \notin F$ khi $F \ne \emptyset$, $D(v)$ là độ dài nhỏ nhất của một $F$-hành trình từ $s$ đến $v$, hoặc là $\infty$ nếu không có hành trình nào như vậy.

Lúc bắt đầu, $F$ rỗng, $D(s) = 0$ là độ dài của hành trình không có cạnh nào, và cả ba bất biến đều đúng. Xét một vòng trong đó $u$ được thêm vào $F$.

Trước hết, $D(u) = d_w(s, u)$. Trong vòng đầu tiên, $u = s$ và $D(s) = 0$. Trong một vòng sau đó, lấy một hành trình $W$ bất kỳ từ $s$ đến $u$. Nó bắt đầu trong $F$, vì $s$ được hoàn tất đầu tiên, và nó kết thúc ngoài $F$. Gọi $y$ là đỉnh đầu tiên của nó nằm ngoài $F$. Phần của $W$ từ $s$ đến $y$ là một $F$-hành trình, nên theo (I3), độ dài của nó ít nhất bằng $D(y)$, và $D(y) \ge D(u)$ theo cách chọn $u$ ở dòng 3. Phần còn lại của $W$ có độ dài ít nhất bằng 0, vì các trọng số không âm. Vậy $W$ có độ dài ít nhất bằng $D(u)$, và theo (I1), $D(u)$ là độ dài của một hành trình. Vậy $D(u) = d_w(s, u)$, và (I2) đúng với $F \cup \{u\}$.

Tiếp theo, (I3) đúng sau vòng đó. Cho $v \notin F \cup \{u\}$, và gọi $W$ là một $(F \cup \{u\})$-hành trình ngắn nhất từ $s$ đến $v$. Nếu $W$ không đi qua $u$, nó là một $F$-hành trình, và độ dài của nó ít nhất bằng $D(v)$ cũ. Nếu đỉnh đứng trước $v$ trên $W$ là $u$, độ dài của nó ít nhất bằng $d_w(s, u) + w(uv) = D(u) + w(uv)$. Nếu $W$ đi qua $u$ sớm hơn, thì đỉnh $x$ đứng trước $v$ nằm trong $F$. Thay phần của $W$ cho đến $x$ bằng một đường đi ngắn nhất từ $s$ đến $x$. Theo (I1) và (I2), áp dụng vào lúc $x$ được hoàn tất, một đường đi như vậy chạy theo $P$ bên trong các đỉnh được hoàn tất trước $x$. Hành trình mới không dài hơn và tránh $u$, nên độ dài của nó lại ít nhất bằng $D(v)$ cũ. Vậy độ dài nhỏ nhất của một $(F \cup \{u\})$-hành trình tới $v$ là giá trị nhỏ hơn trong $D(v)$ cũ và $D(u) + w(uv)$, và đây là $D(v)$ mới sau các dòng 4 và 5. Dòng 5 cũng giữ (I1).

Vòng lặp chạy nhiều nhất một lần cho mỗi đỉnh, nên nó dừng. Khi đó $D(v) = d_w(s, v)$ với $v \in F$, theo (I2). Cho $v \notin F$. Khi đó $D(v) = \infty$ theo điều kiện ở dòng 2. Nếu có một hành trình nào đó đi từ $s$ đến $v$, đỉnh đầu tiên $y$ của nó nằm ngoài $F$ sẽ có $D(y) < \infty$ theo (I3), và vòng lặp đã không dừng. Vậy $d_w(s, v) = \infty = D(v)$. Cuối cùng, theo (I1), các giá trị $D(P(v)), D(P(P(v))), \dots$ giảm xuống, hoặc giữ nguyên dọc theo các cạnh có trọng số 0, và mỗi bước theo $P$ đi tới một đỉnh được hoàn tất sớm hơn. Vậy hành trình ngược theo $P$ đến được $s$ mà không lặp lại đỉnh nào. Độ dài của nó là $D(v) = d_w(s, v)$, nên nó là một đường đi ngắn nhất.
:::

::: pitfall pit:asy-negative-weights (Trọng số âm)
Chứng minh dùng $w(e) \ge 0$ ở chỗ nói rằng phần còn lại của $W$ không âm. Không có điều này, thuật toán có thể sai. Lấy các đỉnh $s$, $a$, $b$ và các trọng số $w(sa) = 2$, $w(sb) = 3$ và $w(ab) = -2$. Thuật toán hoàn tất $s$, rồi $a$ với $D(a) = 2$, rồi $b$ với $D(b) = 0$. Nhưng đường đi $s, b, a$ có độ dài $3 - 2 = 1 < 2$. (Trong đồ thị này, hành trình $a, b, a, b, \dots$ thậm chí có độ dài âm tùy ý, nên $d_w$ không được định nghĩa.)
:::

## Thời gian chạy

Giả sử đồ thị có $n$ đỉnh và $m$ cạnh. Vòng lặp chạy nhiều nhất $n$ lần. Nếu dòng 3 duyệt qua mọi đỉnh chưa hoàn tất, nó mất nhiều nhất $n$ bước mỗi vòng. Trong cả lần chạy, các dòng 4 và 5 xét mỗi cạnh nhiều nhất hai lần, một lần từ mỗi đầu. Vậy phiên bản đơn giản này mất $O(n^2 + m) = O(n^2)$ bước, vì $m \le \binom{n}{2}$.

Với một đồ thị có ít cạnh, chẳng hạn một bản đồ đường sá, một cách nhanh hơn để tìm $D(u)$ nhỏ nhất sẽ có ích. Một [đống nhị phân]{.idx} giữ các cặp $(D(v), v)$ trong một cây nhị phân được lấp đầy theo từng tầng. Mỗi đỉnh của cây giữ một cặp có $D$ không lớn hơn giá trị ở các con của nó, nên gốc giữ cặp nhỏ nhất. Việc chèn một cặp và việc xóa gốc mỗi việc chỉ di chuyển các cặp dọc theo một đường đi từ gốc đến một lá. Một cây nhị phân có $N$ đỉnh, được lấp đầy theo từng tầng, có chiều cao $\lfloor \log_2 N \rfloor$ (so sánh @prop:tree-binary-height), nên mỗi thao tác này mất $O(\log N)$ bước. Hàm `ShortestPaths` của `examples/D1/dijkstra` dùng đống của thư viện Go. Khi $D(v)$ giảm, nó chèn một cặp mới, và nó bỏ qua các cặp cũ của các đỉnh đã hoàn tất:

```go file=examples/D1/dijkstra/dijkstra.go region=dijkstra
for h.Len() > 0 {
    u := heap.Pop(h).(item).v // a vertex with the smallest tentative distance
    if done[u] {
        continue // an old entry, pushed before dist[u] went down
    }
    done[u] = true
    order = append(order, u)
    for _, e := range g[u] {
        if d := dist[u] + e.W; !done[e.To] && d < dist[e.To] {
            dist[e.To], prev[e.To] = d, u
            heap.Push(h, item{e.To, d})
        }
    }
}
```

Mỗi lần nới lỏng ở dòng 5 chèn một cặp, nên đống nhận nhiều nhất $1 + 2m$ cặp, và mỗi cặp bị xóa một lần. Với $\log(2m + 1) = O(\log n)$, thời gian chạy là $O((n + m) \log n)$. Với một bản đồ đường sá có một triệu thị trấn và vài triệu con đường, con số này là vài lần $10^7$ bước thay vì $10^{12}$.

::: check chk:asy-dijkstra
1. Trong @fig:dijkstra-steps, đổi trọng số của cạnh $bc$ từ 8 thành 4. Những khoảng cách nào thay đổi, và thuật toán hoàn tất các đỉnh theo thứ tự nào?
2. Vì sao thuật toán không bao giờ thay đổi $D(v)$ của một đỉnh $v$ đã hoàn tất?
3. Khi mọi trọng số bằng 1, thuật toán Dijkstra hoàn tất các đỉnh theo thứ tự nào? So sánh với tìm kiếm theo chiều rộng.
:::
