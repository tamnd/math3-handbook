---
title: "Ứng dụng"
source: content/D12-algorithms/05-union-find/07-dsu-applications.md
source_hash: "8a7518d8"
translator: agent
reviewed_by: ""
---

## Thuật toán Kruskal

Thuật toán Kruskal (@alg:kruskal) sắp xếp $m$ cạnh của một đồ thị trên $n$ đỉnh và lấy mỗi cạnh có hai đầu nằm trong hai cây khác nhau. D1 đã chứng minh rằng nó trả về một cây khung nhỏ nhất (@thm:kruskal-correct). Với một rừng các tập rời nhau, phép thử là một lần hợp báo cho biết hai gốc có khác nhau không:

```go file=examples/D12/unionfind/apps.go region=kruskal
f := New(n, Compress)
var tree []Edge
total := 0.0
for _, e := range sorted { // the edges by increasing weight
    if f.Union(e.U, e.V) { // the ends lie in different trees: take e
        tree = append(tree, e)
        total += e.W
    }
}
```

Vòng lặp thực hiện $n$ thao tác MakeSet và $m$ lần hợp, nên nó tốn $O(m \, \alpha(n))$ theo @thm:dsu-alpha. Phép sắp xếp tốn $O(m \log m)$ bước và chiếm phần lớn. Vậy thuật toán Kruskal mất $O(m \log m)$ bước, và $O(m \, \alpha(n))$ bước nếu các cạnh đến đã được sắp xếp. @fig:dsu-kruskal cho thấy các cây của rừng trong một lần chạy trên một lưới.

::: figure fig:dsu-kruskal {fig=d12-dsu-kruskal width=0.9}
Thuật toán Kruskal trên một đồ thị lưới 8 nhân 8 với các trọng số ngẫu nhiên. Bên trái, rừng sau 40 cạnh đầu tiên của cây, với mỗi cây một màu riêng và các đỉnh đơn lẻ màu xám. Bên phải, cây khung nhỏ nhất với 63 cạnh của nó.
:::

## Tổ tiên chung thấp nhất ngoại tuyến

Trong một cây có gốc, tổ tiên chung thấp nhất của hai nút $u$ và $v$ là nút sâu nhất là tổ tiên của cả hai. Một nút là tổ tiên của chính nó. Trong bài toán ngoại tuyến, cây và một danh sách $q$ cặp được cho trước, và các câu trả lời có thể đến theo thứ tự bất kỳ. Thuật toán sau đi qua cây một lần theo thứ tự chiều sâu. CLRS gọi nó là thuật toán ngoại tuyến của Tarjan [@cormen2022, Problem 19-3]. Nó giữ các nút của mỗi cây con đã xong trong một tập, cùng với tổ tiên $\mathrm{anc}$ dùng làm tên của tập.

::: algorithm alg:dsu-offline-lca (Tổ tiên chung thấp nhất ngoại tuyến)
Đầu vào: một cây có gốc với $n$ nút, và một danh sách các cặp nút $\{u, v\}$.

1. Visit($u$):
2. $\quad$ $\mathrm{MakeSet}(u)$, và đặt $\mathrm{anc}(u) = u$
3. $\quad$ với mỗi con $v$ của $u$:
4. $\quad\quad$ Visit($v$)
5. $\quad\quad$ $\mathrm{Union}(u, v)$, và đặt $\mathrm{anc}(\mathrm{Find}(u)) = u$
6. $\quad$ đánh dấu $u$ là đã xong
7. $\quad$ với mỗi cặp $\{u, v\}$ của danh sách sao cho $v$ đã xong:
8. $\quad\quad$ câu trả lời cho $\{u, v\}$ là $\mathrm{anc}(\mathrm{Find}(v))$
9. gọi Visit tại gốc
:::

Đây là thân của Visit trong Go. Rừng tạo các tập của mọi nút lúc bắt đầu:

```go file=examples/D12/unionfind/apps.go region=lca
anc[u] = u
for _, v := range children[u] {
    visit(v)
    f.Union(u, v) // the finished subtree of v joins the set of u
    anc[f.Find(u)] = u
}
done[u] = true
for _, i := range ask[u] {
    v := queries[i][0] + queries[i][1] - u
    if done[v] {
        ans[i] = anc[f.Find(v)]
    }
}
```

::: theorem thm:dsu-lca (Tổ tiên chung thấp nhất ngoại tuyến) {lean="none: thư viện này chưa phát biểu thuật toán ngoại tuyến của Tarjan cho tổ tiên chung thấp nhất"}
@alg:dsu-offline-lca cho tổ tiên chung thấp nhất của mỗi cặp của danh sách. Với một cây $n$ nút và $q$ cặp, nó mất $O((n + q) \, \alpha(n))$ bước.
:::

::: proof
Tại mỗi thời điểm, cho $a_0, a_1, \dots, a_d$ là các nút mà lần thăm đã bắt đầu và chưa kết thúc, từ gốc $a_0$ trở xuống. Với mỗi $i$, cho $S_i$ là $a_i$ cùng với các cây con của các con đã xong của $a_i$. Ta khẳng định rằng các tập của rừng chứa các nút đã bắt đầu chính là $S_0, \dots, S_d$, và rằng $\mathrm{anc}(\mathrm{Find}(z)) = a_i$ với mỗi $z$ trong $S_i$.

Khẳng định đúng sau dòng 2, khi $u$ trở thành $a_d$ với $S_d = \{u\}$. Khi Visit($v$) kết thúc, mọi con của $v$ đều đã xong, nên tập của $v$ là toàn bộ cây con của $v$. Dòng 5 nối cây con này vào tập của $u$ và đặt tên cho tập hợp bằng $u$. Đó là $S_d$ mới với $u = a_d$.

Bây giờ lấy cặp $\{u, v\}$ ở dòng 8. Ở đó $u = a_d$ và $v$ đã xong. Cho $v$ nằm trong $S_i$. Nếu $i = d$, thì $v$ nằm trong cây con của $u$, và câu trả lời là $u$. Nếu $i < d$, thì $v$ nằm trong cây con của $a_i$ nhưng không nằm trong cây con của con $a_{i+1}$ của nó, cây con chứa $u$. Trong cả hai trường hợp, $a_i$ là tổ tiên chung thấp nhất. Mỗi cặp nhận câu trả lời của nó ở cuối lần thăm nút thứ hai của cặp, vì khi đó nút thứ nhất đã xong.

Lần thăm tốn $O(n + q)$ bước bên ngoài rừng. Rừng thực hiện $n$ thao tác MakeSet, $n - 1$ lần hợp và nhiều nhất $n - 1 + q$ lần tìm nữa. Theo @thm:dsu-alpha, chúng tốn $O((n + q) \, \alpha(n))$ bước.
:::

A. V. Aho, J. E. Hopcroft và J. D. Ullman cũng giải bài toán ngoại tuyến bằng các tập rời nhau năm 1976 [@aho1976].

## Sự thấm

Mở mỗi vị trí của một lưới $L$ nhân $L$ với xác suất $p$, một cách độc lập. Hai vị trí mở có chung một cạnh được nối với nhau, và các cụm là các thành phần của các vị trí mở. S. R. Broadbent và J. M. Hammersley đưa ra mô hình này của một hòn đá xốp năm 1957 [@broadbent1957]. Một chất lỏng đi vào ở hàng trên cùng và chảy qua các vị trí mở. Câu hỏi là có một cụm nối hàng trên cùng với hàng dưới cùng không. Với $L$ lớn, điều này xảy ra với xác suất gần 0 khi $p$ dưới một ngưỡng $p_c$, và gần 1 khi ở trên ngưỡng đó.

M. E. J. Newman và R. M. Ziff mở các vị trí từng cái một theo một thứ tự ngẫu nhiên và giữ các cụm trong một rừng các tập rời nhau [@newman2000]. Mỗi vị trí mới mở được nối với các vị trí kề đang mở của nó bằng các lần hợp. Hai phần tử thêm đại diện cho hàng trên cùng và hàng dưới cùng, nên một phép thử cho biết một cụm có đi xuyên qua không.

::: algorithm alg:dsu-percolation (Ngưỡng thấm của một lần chạy)
Đầu vào: kích thước $L$ của một lưới có $L^2$ vị trí.

1. tạo một tập cho mỗi vị trí, và hai tập $\mathit{top}$ và $\mathit{bottom}$
2. với $k = 1, \dots, L^2$, với vị trí $x$ đứng thứ $k$ trong một thứ tự ngẫu nhiên:
3. $\quad$ mở $x$
4. $\quad$ nếu $x$ ở hàng trên cùng: $\mathrm{Union}(x, \mathit{top})$; nếu $x$ ở hàng dưới cùng: $\mathrm{Union}(x, \mathit{bottom})$
5. $\quad$ với mỗi vị trí kề đang mở $y$ của $x$: $\mathrm{Union}(x, y)$
6. $\quad$ nếu $\mathrm{Find}(\mathit{top}) = \mathrm{Find}(\mathit{bottom})$: trả về $k / L^2$
:::

```go file=examples/D12/unionfind/apps.go region=percolation
top, bottom := L*L, L*L+1 // two extra elements for the top and the bottom rows
f := New(L*L+2, Compress)
open := make([]bool, L*L)
for k, x := range rnd.Perm(L * L) { // open the sites in a random order
    open[x] = true
    i, j := x/L, x%L
    if i == 0 {
        f.Union(x, top)
    }
    if i == L-1 {
        f.Union(x, bottom)
    }
    for _, y := range [4]int{x - L, x + L, x - 1, x + 1} {
        if y >= 0 && y < L*L && open[y] && (y/L == i || y%L == j) {
            f.Union(x, y)
        }
    }
    if f.Same(top, bottom) {
        return float64(k+1) / float64(L*L)
    }
}
```

Một lần chạy tốn $O(L^2 \, \alpha(L^2))$ bước, nên nó tốn khoảng một bước cho mỗi vị trí. Nó trả về tỉ lệ các vị trí mở tại thời điểm lần đi xuyên đầu tiên xuất hiện. Trung bình của tỉ lệ này qua nhiều lần chạy ước lượng $p_c$. Newman và Ziff tìm được $p_c \approx 0.59274621$ cho lưới này [@newman2000]. @fig:dsu-percolation cho thấy các cụm tại ba giá trị của $p$, và @exr:dsu-percolation-compute ước lượng $p_c$ từ 1,000 lần chạy.

::: figure fig:dsu-percolation {fig=d12-dsu-percolation width=0.9}
Một lưới 40 nhân 40 với các vị trí được mở theo một thứ tự ngẫu nhiên, tại các mật độ $p = 0.45$, $0.59$ và $0.70$. Các vị trí mở mang màu của cụm chứa chúng, như union-find tìm ra, và cụm lớn nhất có màu sẫm. Tại $p = 0.45$ các cụm nhỏ. Tại $p = 0.59$, gần $p_c$, cụm lớn nhất mảnh, nhưng nó đi xuyên từ trên xuống dưới. Tại $p = 0.70$ một cụm chứa phần lớn các vị trí mở.
:::

## Các thành phần của một ảnh

Một ảnh đen trắng là một lưới các điểm ảnh, và các điểm ảnh đen có chung một cạnh tạo thành các vùng. Cùng các lần hợp đó gán nhãn cho các vùng. Nối mỗi điểm ảnh đen với các điểm ảnh đen kề với nó ở bên phải và bên dưới, rồi đặt tên cho mỗi điểm ảnh bằng gốc của cây chứa nó. Hàm `Clusters` của examples/D12/unionfind làm việc này, và @fig:dsu-percolation được tô màu bằng nó. Nó đi qua mỗi điểm ảnh hai lần, và nó tốn $O(N \, \alpha(N))$ bước cho $N$ điểm ảnh.

::: check chk:dsu-applications
1. Thuật toán Kruskal chạy trên một đồ thị có các cạnh đến đã được sắp xếp theo trọng số. Chi phí của nó là bao nhiêu?
2. Trong @alg:dsu-offline-lca với một đường đi $1, 2, 3$ có gốc 1, cặp $\{1, 3\}$ được trả lời khi nào, và câu trả lời là gì?
3. Vì sao @alg:dsu-percolation cần hai tập thêm, chứ không tìm trên hàng trên cùng?
:::
