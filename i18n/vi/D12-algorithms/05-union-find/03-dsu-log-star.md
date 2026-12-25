---
title: "Nén đường đi và cận log* n"
source: content/D12-algorithms/05-union-find/03-dsu-log-star.md
source_hash: "bc2967ad"
translator: agent
reviewed_by: ""
---

Một lần tìm leo một đường đi từ một nút lên gốc của nó. Sau lần leo, lần tìm biết gốc, và nó có thể treo mỗi nút của đường đi ngay dưới gốc. Đây là **nén đường đi**. Nó làm chi phí của lần tìm tăng nhiều nhất gấp đôi, và các lần tìm về sau từ các nút này tốn một bước.

::: algorithm alg:dsu-find (Find với nén đường đi)
Đầu vào: một phần tử $x$ của một rừng các tập rời nhau.

1. đặt $r = x$
2. chừng nào $p(r) \neq r$: đặt $r = p(r)$
3. chừng nào $p(x) \neq r$:
4. $\quad$ đặt $y = p(x)$, rồi đặt $p(x) = r$, rồi đặt $x = y$
5. trả về $r$
:::

Các dòng 1 và 2 leo lên gốc. Các dòng 3 và 4 leo đường đi lần thứ hai và đặt mỗi nút cha bằng gốc. @fig:dsu-compression cho thấy tác dụng trên một đường đi gồm năm nút. Đây là lần tìm trong Go:

```go file=examples/D12/unionfind/forest.go region=find
root := x
f.Steps++
for f.parent[root] != root { // climb to the root
    root = f.parent[root]
    f.Steps++
}
for f.parent[x] != root { // path compression: hang each node of the path below the root
    next := f.parent[x]
    f.parent[x] = root
    f.Changes++
    x = next
}
return root
```

::: figure fig:dsu-compression {fig=d12-dsu-compression width=0.9}
Một lần tìm tại $x_0$ trước và sau nén đường đi. Đường đi $x_0, x_1, x_2, x_3, x_4$ leo lên gốc $x_4$, và các cây con $T_0, \dots, T_3$ treo ở nó. Sau lần tìm, mỗi nút của đường đi là con của gốc. Các hạng, ghi trong các nút, không thay đổi.
:::

Với nén đường đi, cận của @sec:dsu-rank vẫn đúng, vì phép nén không thay đổi hạng. Giờ cận này còn xa mới chặt. Hình mở đầu cho thấy đường đi trung bình của một lần tìm vẫn ở gần 2 nút với $n = 10^6$. Mục này chứng minh cận $O(m \log^{*} n)$ của J. E. Hopcroft và J. D. Ullman [@hopcroft1973b]. @sec:dsu-alpha chứng minh cận tốt hơn $O(m \, \alpha(n))$.

## Lôgarit lặp

::: definition def:dsu-log-star (Lôgarit lặp và hàm tháp)
Đặt $\log_2^{(0)} x = x$ và $\log_2^{(i)} x = \log_2 \log_2^{(i-1)} x$, chừng nào $\log_2^{(i-1)} x > 0$. **Lôgarit lặp** của một số thực $x \geq 1$ là
$$ \log^{*} x = \min \{ i \geq 0 : \log_2^{(i)} x \le 1 \} . $$
Hàm tháp là $t(0) = 1$ và $t(j) = 2^{t(j-1)}$ với $j \geq 1$.
:::

::: lean def:dsu-log-star
:::

Lôgarit lặp đếm số lần phải áp dụng $\log_2$ để đưa $x$ xuống nhiều nhất bằng 1. Hàm tháp bắt đầu bằng $1, 2, 4, 16, 65536, 2^{65536}$, và $t(5)$ có 19,729 chữ số thập phân. Hai hàm này ngược nhau theo nghĩa sau: $\log^{*} x \le j$ đúng khi $x \le t(j)$. Để thấy điều này, dùng quy nạp theo $j$. Trường hợp $j = 0$ là định nghĩa. Với $x > 1$, $\log^{*} x = 1 + \log^{*}(\log_2 x)$, và $\log_2 x \le t(j - 1)$ đúng khi $x \le t(j)$.

Vậy $\log^{*} x = 4$ với $17 \le x \le 65536$, và $\log^{*} x = 5$ với $65536 < x \le 2^{65536}$. Số nguyên tử trong vũ trụ quan sát được khoảng $10^{80} < 2^{266}$, nên $\log^{*}$ của mỗi số mà một máy tính có thể chứa nhiều nhất là 5.

## Các khối hạng

Hopcroft và Ullman cắt các hạng thành các khối. Hạng $r$ nằm trong khối $B(r) = \log^{*} r$ với $r \geq 1$, và hạng 0 nằm trong khối 0. Vậy khối 0 là $\{0, 1\}$, và với $j \geq 1$, khối $j$ là khoảng từ $t(j - 1) + 1$ tới $t(j)$. @fig:dsu-rank-blocks cho thấy năm khối đầu tiên.

::: figure fig:dsu-rank-blocks {fig=d12-dsu-rank-blocks width=0.9}
Các hạng từ 0 tới 65536 được cắt thành các khối của $\log^{*}$. Khối $j \geq 1$ chạy từ $t(j - 1) + 1$ tới $t(j)$, và độ rộng của các khối 2 tới 4 đi theo $\log_2 \log_2$ của hạng. Dưới mỗi khối là cận $n/t(j)$ cho số nút của nó từ @lem:dsu-rank-count, và cận $t(j)$ cho số lần tính phí cho mỗi nút.
:::

Theo @prop:dsu-rank-properties, mỗi hạng nhiều nhất bằng $\log_2 n$. Với $n \geq 2$, khối lớn nhất khi đó nhiều nhất là $\log^{*}(\log_2 n) = \log^{*} n - 1$, nên các hạng dùng nhiều nhất $\log^{*} n$ khối. Khối $j \ge 1$ chứa ít nút, theo @lem:dsu-rank-count:
$$ \sum_{r = t(j-1)+1}^{t(j)} \frac{n}{2^r} < \frac{n}{2^{t(j-1)}} = \frac{n}{t(j)} . $$

::: theorem thm:dsu-log-star (Hopcroft và Ullman) {lean="none: chứng minh cần chi phí của phép nén đường đi trên một dãy thao tác, mà thư viện này chưa phát biểu"}
Dùng hợp theo hạng và nén đường đi trên $n \geq 2$ phần tử. Khi đó $m$ thao tác thăm nhiều nhất $2m(\log^{*} n + 1) + n \log^{*} n$ nút trên các đường đi tìm của chúng, nên chúng tốn $O(m \log^{*} n)$ bước.
:::

::: proof
Mỗi thao tác làm nhiều nhất hai lần tìm, và phần còn lại của mỗi thao tác tốn $O(1)$ bước. Lấy một lần tìm có đường đi là $x_0, x_1, \dots, x_s$, trong đó $x_s$ là gốc. Tính phí mỗi nút của đường đi cho lần tìm hoặc cho chính nút đó.

Tính phí gốc $x_s$ và con $x_{s-1}$ của nó cho lần tìm. Cũng tính phí cho lần tìm mỗi nút $x_i$ có nút cha $x_{i+1}$ nằm trong một khối khác. Hạng tăng dọc theo đường đi theo @prop:dsu-rank-properties, nên khối thay đổi nhiều nhất $\log^{*} n - 1$ lần. Vậy mỗi lần tìm có nhiều nhất $\log^{*} n + 1$ lần tính phí, và mọi lần tìm có nhiều nhất $2m(\log^{*} n + 1)$.

Tính phí mỗi nút $x_i$ khác cho chính nút đó. Một nút như vậy và nút cha của nó không phải là gốc, và chúng nằm trong cùng một khối. Phép nén đường đi làm gốc $x_s$ thành nút cha mới của $x_i$. Nút cha cũ $x_{i+1}$ không phải là gốc, nên hạng của nút cha của $x_i$ tăng ít nhất 1.

Giờ đếm số lần tính phí cho một nút $x$ có hạng $r$. Vì $x$ không phải là gốc, $r$ giữ cố định. Mỗi lần tính phí xảy ra khi $\mathrm{rank}(p(x))$ nằm trong khối của $r$, và mỗi lần tính phí làm tăng $\mathrm{rank}(p(x))$. Khối 0 có 2 hạng, nên $x$ bị tính phí nhiều nhất 1 lần nếu $r$ nằm trong khối đó. Một hạng $r$ trong khối $j \geq 1$ để lại ít hơn $t(j)$ hạng lớn hơn trong khối, nên $x$ bị tính phí ít hơn $t(j)$ lần.

Các nút bị tính phí không phải là gốc ở cuối, và chúng giữ nguyên hạng. Theo tổng ở trên, khối $j \geq 1$ chứa ít hơn $n/t(j)$ nút như vậy, nên tổng cộng chúng bị tính phí ít hơn $n$ lần. Khối 0 chứa nhiều nhất $n$ nút, mỗi nút bị tính phí nhiều nhất 1 lần. Có nhiều nhất $\log^{*} n$ khối, nên các nút bị tính phí nhiều nhất $n \log^{*} n$ lần. Cộng thêm các lần tính phí cho các lần tìm, và dùng $n \le m$.
:::

Chứng minh không dùng thứ tự của các thao tác. Nó chỉ cần ba sự kiện: hạng tăng dọc theo các đường đi, ít nút có hạng cao, và mỗi lần tính phí cho một nút làm tăng hạng của nút cha của nó. Chứng minh của @sec:dsu-alpha dùng cùng ba sự kiện đó, nhưng đo mức tăng hạng của nút cha bằng một hàm tăng nhanh hơn nhiều so với hàm tháp.

::: check chk:dsu-log-star
1. Tính $\log^{*} 3$, $\log^{*} 16$, $\log^{*} 17$ và $\log^{*} 10^{9}$.
2. Các hạng 1, 2, 5 và 20 nằm trong những khối nào?
3. Trong chứng minh, tại sao gốc $x_s$ được tính phí cho lần tìm, chứ không cho một nút?
:::
