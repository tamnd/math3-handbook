---
title: "Lần lượt từng đường đi ngắn nhất"
source: content/C7-combinatorial-optimization/04-flows-cuts/05-fcut-successive.md
source_hash: "c32c8405"
translator: agent
reviewed_by: ""
---

Bạn muốn gửi 4 đơn vị từ $s$ đến $t$ sao cho rẻ nhất. Đơn vị đầu tiên đi theo một đường đi rẻ nhất. Đơn vị thứ hai làm gì? Nó đi theo một đường đi rẻ nhất trong mạng thặng dư, ở đó nó còn có thể đẩy trả lại phần mà đơn vị đầu tiên đã gửi. Kế hoạch đơn giản này là đúng. Việc của mục này là xem vì sao, và giữ cho mọi lần tìm kiếm không gặp chi phí âm.

## Ba vòng làm bằng tay

| cung | $sa$ | $sb$ | $ab$ | $at$ | $bt$ |
| --- | --- | --- | --- | --- | --- |
| khả năng thông qua | 2 | 2 | 2 | 2 | 3 |
| chi phí | 1 | 3 | 1 | 4 | 1 |

*Vòng 1.* Đường đi rẻ nhất là $s, a, b, t$ với chi phí 3. Nó đủ chỗ cho 2 đơn vị.

*Vòng 2.* Bây giờ $sa$ và $ab$ đều đầy. Đường đi $s, b, t$ tốn 4, và nó chỉ có chỗ cho 1 đơn vị, vì sau đó $bt$ đầy.

*Vòng 3.* Lối duy nhất là $s, b, a, t$. Nó đi ngược lại dọc theo $ab$, và tốn $3 - 1 + 4 = 6$. Nó lấy 1 đơn vị ra khỏi $ab$ và gửi đơn vị ấy dọc theo $at$.

Tổng cộng là $2 \cdot 3 + 1 \cdot 4 + 1 \cdot 6 = 16$. @fig:fcut-successive cho thấy các vòng. Chi phí của các đường đi tăng dần: 3, 4, 6. Cung ngược từ $b$ đến $a$ có chi phí $-1$. Vậy thuật toán Dijkstra không thể chạy thẳng trên $D_f$. Các thế (@def:spst-potential) sửa được điều này.

::: figure fig:fcut-successive {fig=c7-fcut-successive width=0.95}
Ba vòng. Con số ở một đỉnh là thế của nó sau vòng đó, và các cung nét đậm là đường đi của vòng. Một cung có hai con số cho biết luồng của nó sau vòng đó và chi phí của nó. Các cung không có luồng được vẽ bằng nét đứt. Ở vòng thứ ba, đường đi chạy ngược lại dọc theo cung $ab$. Thế của $t$ là chi phí của đường đi: 3, 4 và 6.
:::

## Thuật toán

::: algorithm alg:fcut-successive (Các đường đi ngắn nhất liên tiếp) {lean="none: được các phép thử Go kiểm tra"}
Đầu vào: một đồ thị có hướng $D$ với các khả năng thông qua $0 \le u \le \infty$ và các chi phí $c$, hai đỉnh $s \ne t$, một lượng $k \ge 0$, và một hàm $\pi$ có $c_\pi(a) \ge 0$ với mỗi cung $a$ có $u(a) > 0$.

1. Đặt $f = 0$.
2. Chừng nào giá trị của $f$ còn nhỏ hơn $k$:
   1. Tìm các khoảng cách $d(v)$ từ $s$ trong $D_f$ với các chi phí $c_\pi$ bằng @alg:dijkstra. Nếu $d(t) = \infty$, dừng: không có luồng nào có giá trị $k$.
   2. Cộng $\min(d(v), d(t))$ vào $\pi(v)$ với mỗi đỉnh $v$.
   3. Gửi nhiều nhất có thể dọc theo một đường đi ngắn nhất từ $s$ đến $t$ vừa tìm được, nhưng không quá phần còn thiếu để đủ $k$.
3. Trả về $f$ và $\pi$.
:::

Nếu mọi chi phí đều không âm, hãy bắt đầu với $\pi = 0$. Nếu có chi phí âm mà không có chu trình âm, một lần chạy thuật toán Bellman-Ford cho $\pi$ đầu tiên (@thm:gra-bellman-ford). Ở bước 2.2, một số đỉnh có thể có $d(v) = \infty$. Chúng được cộng thêm $d(t)$, như trong chứng minh của @thm:spst-duality.

::: theorem thm:fcut-successive (Các đường đi ngắn nhất liên tiếp) {lean="none: Mathlib không có luồng trên mạng; được các phép thử Go kiểm tra"}
Sau mỗi vòng của @alg:fcut-successive, luồng $f$ có chi phí nhỏ nhất trong mọi luồng từ $s$ đến $t$ có cùng giá trị, và $\pi$ là một thế chấp nhận được cho $D_f$. Chi phí $c(P)$ của các đường đi không bao giờ giảm từ vòng này sang vòng sau. Nếu các khả năng thông qua và $k$ là số nguyên, thì mọi luồng đều nguyên và có nhiều nhất $k$ vòng. Với một dạng đơn giản của @alg:dijkstra, mỗi vòng cần $O(n^2 + m)$ bước.
:::

::: proof
Lúc bắt đầu, $\pi$ là một thế chấp nhận được cho $D_f = D_0$, mạng này chỉ có các cung có $u(a) > 0$. Giả sử trước một vòng, $\pi$ chấp nhận được cho $D_f$. Vậy $c_\pi \ge 0$, và thuật toán Dijkstra đúng (@thm:dijkstra-correct, định lý này cũng đúng cho đồ thị có hướng). Cho $d'(v) = \min(d(v), d(t))$ và $\pi' = \pi + d'$. Phép tính sau @eq:spst-cut-off cho thấy $d'(w) - d'(v) \le c_\pi(e)$ với mỗi cung thặng dư $e = (v, w)$. Vậy $c_{\pi'}(e) = c_\pi(e) + d'(v) - d'(w) \ge 0$, và $\pi'$ cũng chấp nhận được cho $D_f$.

Trên đường đi ngắn nhất $P$, mọi khoảng cách nhiều nhất là $d(t)$, vì $c_\pi \ge 0$. Vậy $d' = d$ trên $P$. Mỗi cung $e = (v, w)$ của $P$ có $d(w) = d(v) + c_\pi(e)$, và do đó $c_{\pi'}(e) = 0$. Khi ta gửi luồng dọc theo $P$, mọi cung thặng dư mới đều là cung ngược của các cung của $P$. Chi phí rút gọn của chúng là $-0 = 0$. Vậy $\pi'$ chấp nhận được cho mạng thặng dư mới. Theo @thm:fcut-optimality, luồng mới là rẻ nhất trong các luồng có cùng giá trị.

Theo @eq:spst-telescope, $c(P) = \pi'(t) - \pi'(s)$. Giá trị $\pi(s)$ không bao giờ thay đổi, vì $d(s) = 0$, và $\pi(t)$ không bao giờ giảm. Vậy các chi phí $c(P)$ không bao giờ giảm.

Nếu $d(t) = \infty$, thì $D_f$ không có đường đi nào từ $s$ đến $t$, và $f$ là một luồng lớn nhất theo @thm:flw-max-flow-min-cut. Vậy không có luồng nào có giá trị $k$. Với dữ liệu nguyên, mọi lượng đều là số nguyên, nên mỗi vòng làm giá trị tăng thêm ít nhất 1.
:::

*Một lần chạy cho luôn một luồng rẻ nhất với mỗi giá trị gặp trên đường.* Cho $\gamma(k)$ là chi phí nhỏ nhất của một luồng có giá trị $k$. Trong một vòng, hàm $\gamma$ tuyến tính với hệ số góc $c(P)$, và các hệ số góc không bao giờ giảm. Vậy $\gamma$ là hàm lồi: mỗi xe tải thêm vào tốn ít nhất bằng xe trước nó.

Đây là một vòng trong Go. Hàm `dijkstra` trả về các khoảng cách với các chi phí rút gọn và cung cuối cùng trên đường đến mỗi đỉnh.

```go file=examples/C7/flows/mincost.go region=successive
dist, last := r.dijkstra(s, pot) // distances for the reduced costs
if dist[t] == Infinite {
    break
}
for v := range pot {
    pot[v] += min(dist[v], dist[t])
}
x := value
for v := t; v != s; v, _ = r.Ends(last[v]) {
    x = min(x, r.Room[last[v]])
}
for v := t; v != s; v, _ = r.Ends(last[v]) {
    r.Push(last[v], x)
}
value -= x
```

::: pitfall pit:fcut-many-rounds (Số vòng)
Cận $k$ vòng không phải là đa thức, vì $k$ chỉ có khoảng $\log_2 k$ chữ số. Hãy lấy mạng của @fig:flw-slow với mọi chi phí bằng 0. Khi đó mọi đường đi đều là ngắn nhất. Nếu chọn không khéo khi bằng nhau, thuật toán cần $2C$ vòng với các khả năng thông qua $C$ và 1. Với các khả năng thông qua thực, chọn không khéo khi bằng nhau thì nó có thể không bao giờ dừng.
:::

## Phép phân công

Ba người thợ làm ba việc, mỗi người một việc. Bảng sau cho số giờ mà mỗi người thợ cần.

| | việc 1 | việc 2 | việc 3 |
| --- | --- | --- | --- |
| thợ 1 | 3 | 1 | 4 |
| thợ 2 | 5 | 2 | 6 |
| thợ 3 | 4 | 4 | 8 |

Nếu luôn lấy số nhỏ nhất còn lại, bạn được $1 + 4 + 6 = 11$. Có cách nào tốt hơn không? Tổng quát, cho $C = (c_{ij})$ là một ma trận $n \times n$ gồm các số thực. *Bài toán phân công* yêu cầu tìm một hoán vị $\sigma$ có tổng $\sum_i c_{i\sigma(i)}$ nhỏ nhất.

Hãy dựng một mạng trong đó mọi khả năng thông qua bằng 1. Cung từ người thợ $i$ đến việc $j$ có chi phí $c_{ij}$. Các cung từ $s$ đến mỗi người thợ và từ mỗi việc đến $t$ có chi phí 0. Các luồng nguyên có giá trị $n$ chính là các phép phân công. Theo @thm:fcut-successive, thuật toán tìm được một luồng rẻ nhất có giá trị $n$, và luồng này nguyên. Vậy nó là một phép phân công rẻ nhất. Mỗi vòng làm giá trị tăng thêm đúng 1. *Bài toán phân công cần $n$ đường đi ngắn nhất*, và với dạng đơn giản của @alg:dijkstra, tổng cộng là $O(n^3)$ bước. Các chi phí có thể âm. Ta bắt đầu với $\pi = 0$ tại $s$ và các người thợ, với $\pi(j) = \min_i c_{ij}$ tại việc $j$, và với $\pi(t) = \min_j \pi(j)$. Khi đó mọi cung có chi phí rút gọn không âm.

::: example ex:fcut-assignment (Ba người thợ)
Vòng thứ nhất dùng ô rẻ nhất, thợ 1 làm việc 2, với chi phí 1. Ở vòng thứ hai, thợ 3 nhận việc 1, với chi phí 4 (một đường đi khác có cùng chi phí). Ở vòng thứ ba, thợ 2 nhận việc 2, và thợ 1 chuyển từ việc 2 sang việc 3. Đường đi này tốn $2 - 1 + 4 = 5$. Tổng là $1 + 4 + 5 = 10$: thợ 1 làm việc 3, thợ 2 làm việc 2 và thợ 3 làm việc 1. Các ô là $4 + 2 + 4$.

Các thế cuối cùng chứng minh rằng 10 là tốt nhất. Chúng là 1, 0, 0 với các người thợ và 4, 2, 5 với các việc. Với mỗi ô, $\pi(j) - \pi(i) \le c_{ij}$. Một phép phân công dùng mỗi hàng và mỗi cột một lần, nên tổng của nó ít nhất là $(4 + 2 + 5) - (1 + 0 + 0) = 10$.
:::

::: check chk:fcut-successive
1. Gửi 3 đơn vị trong ví dụ có ba vòng tốn bao nhiêu? Và vì sao không có luồng nào có giá trị 5?
2. Trong @ex:fcut-assignment, bây giờ thợ 2 chỉ cần 3 giờ cho việc 1. Tổng tốt nhất là bao nhiêu, và chứng chỉ nào chứng minh điều đó?
3. Vì sao bước 2.2 của @alg:fcut-successive cộng $\min(d(v), d(t))$ mà không cộng $d(v)$? Hãy đưa ra hai lý do.
:::
