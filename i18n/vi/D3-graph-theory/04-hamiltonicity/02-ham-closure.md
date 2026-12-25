---
title: Bao đóng
source: content/D3-graph-theory/04-hamiltonicity/02-ham-closure.md
source_hash: "cb0460f6"
translator: agent
reviewed_by: ""
---

Chứng minh định lý Ore thêm cạnh cho tới khi đồ thị sắp trở thành đồ thị Hamilton. Bondy và Chvátal đảo ngược điều này [@bondy1976]. Họ thêm các cạnh không thể thay đổi câu trả lời, và họ xem xét đồ thị cuối cùng.

## Từng cạnh một

Bổ đề bắt chéo cho nhiều hơn định lý Ore. Nó nói rằng một cạnh giữa hai đỉnh có tổng bậc lớn không quan trọng.

::: theorem thm:ham-closure (Bondy và Chvátal) {lean="none: rests on the crossing lemma"}
Cho $G$ có $n \ge 3$ đỉnh, và cho $u$ và $v$ là hai đỉnh không kề nhau, với $\deg(u) + \deg(v) \ge n$. Khi đó $G$ là đồ thị Hamilton khi và chỉ khi $G + uv$ là đồ thị Hamilton.
:::

::: proof
Nếu $G$ là đồ thị Hamilton thì $G + uv$ cũng vậy. Ngược lại, cho $C$ là một chu trình Hamilton của $G + uv$. Nếu $C$ không dùng $uv$, nó là một chu trình Hamilton của $G$. Ngược lại $C - uv$ là một đường đi Hamilton của $G$ từ $u$ tới $v$, và @lem:ham-crossing cho một chu trình Hamilton của $G$.
:::

Vậy ta có thể thêm những cạnh như thế, rồi thêm nữa với các bậc mới, chừng nào còn một cạnh như vậy.

::: definition def:ham-closure (Bao đóng)
Cho $G$ có $n$ đỉnh. Thêm một cạnh $uv$ giữa hai đỉnh không kề nhau với $\deg(u) + \deg(v) \ge n$, với các bậc trong đồ thị hiện tại, chừng nào còn một cặp như thế. Kết quả là **bao đóng của đồ thị** $G$, ký hiệu $\operatorname{cl}(G)$.
:::

::: lean def:ham-closure
:::

Định nghĩa phụ thuộc vào một cách chọn thứ tự của các cạnh. Mệnh đề tiếp theo cho thấy kết quả thì không.

::: proposition prop:ham-closure-unique (Bao đóng được định nghĩa tốt) {lean="none: Mathlib has no Hamiltonian closure; the proof that it is unique is long"}
Mọi thứ tự thêm cạnh đều cho cùng một đồ thị $\operatorname{cl}(G)$.
:::

::: proof
Cho hai thứ tự thêm các cạnh $e_1, \dots, e_r$ và $f_1, \dots, f_s$, và cho $G_1 = G + \{e_1, \dots, e_r\}$ và $G_2 = G + \{f_1, \dots, f_s\}$ là các đồ thị cuối cùng. Ta chỉ ra rằng mọi $e_i$ đều nằm trong $G_2$. Nếu không, gọi $e_i = uv$ là cạnh đầu tiên không nằm trong đó. Khi đó $G + \{e_1, \dots, e_{i-1}\}$ là một đồ thị con của $G_2$. Trong đồ thị thứ nhất, $\deg(u) + \deg(v) \ge n$, vì thứ tự thứ nhất đã thêm $uv$. Các bậc trong $G_2$ ít nhất cũng lớn như vậy, nên $u$ và $v$ không kề nhau trong $G_2$ và có tổng bậc ít nhất là $n$. Khi đó thứ tự thứ hai có thể thêm $uv$, và nó đã không dừng. Đây là một mâu thuẫn. Vậy $G_1 \subseteq G_2$, và tương tự $G_2 \subseteq G_1$.
:::

Mỗi bước thêm một cạnh thỏa điều kiện của @thm:ham-closure, nên định lý truyền dọc theo toàn bộ chuỗi.

::: corollary cor:ham-dirac-again (Tiêu chuẩn bao đóng) {lean="none: rests on thm:ham-closure"}
Một đồ thị $G$ có $n \ge 3$ đỉnh là đồ thị Hamilton khi và chỉ khi $\operatorname{cl}(G)$ là đồ thị Hamilton. Đặc biệt, $G$ là đồ thị Hamilton nếu $\operatorname{cl}(G) = K_n$.
:::

Dưới điều kiện Ore, mọi cặp không kề nhau đều có thể được thêm ngay, nên $\operatorname{cl}(G) = K_n$. Định lý Ore và định lý Dirac là các trường hợp đặc biệt. @fig:ham-closure cho thấy một đồ thị mà không định lý nào trong hai định lý đó áp dụng được, và bao đóng của nó vẫn đầy đủ.

::: figure fig:ham-closure {fig=d3-ham-closure width=1.0}
Bao đóng của một đồ thị $G$ có 7 đỉnh. Mỗi chấm được ghi bậc của nó. (a) Đồ thị $G$, với 11 cạnh. (b), (c), (d) Mỗi vòng thêm, bằng màu, mọi cặp không kề nhau có tổng bậc ít nhất 7 trong hình trước. Các vòng thêm 3, 4 và 3 cạnh, và bao đóng là $K_7$. Vậy $G$ là đồ thị Hamilton.
:::

## Thuật toán

Bao đóng dễ tính. Hàm `Closure` của `examples/D3/hamilton` đi theo định nghĩa.

::: algorithm alg:ham-closure (Bao đóng)
1. sao chép $G$
2. lặp lại: với mỗi cặp $u, v$ không kề nhau, thêm $uv$ nếu $\deg(u) + \deg(v) \ge n$
3. dừng sau một lượt không thêm cạnh nào, và trả về đồ thị
:::

```go file=examples/D3/hamilton/hamilton.go region=closure
n := g.N()
c := graphs.New(n)
for _, e := range g.Edges() {
    _ = c.AddEdge(e[0], e[1])
}
for added := true; added; {
    added = false
    for u := 0; u < n; u++ {
        for v := u + 1; v < n; v++ {
            if !c.HasEdge(u, v) && c.Degree(u)+c.Degree(v) >= n {
                _ = c.AddEdge(u, v)
                added = true
            }
        }
    }
}
return c
```

Một lượt mất thời gian tỉ lệ với $n^2$, và mỗi lượt trừ lượt cuối đều thêm một cạnh, nên thời gian tỉ lệ với nhiều nhất là $n^4$. Bài kiểm thử kiểm tra @cor:ham-dirac-again trên 2000 đồ thị ngẫu nhiên có nhiều nhất 10 đỉnh: phép tìm kiếm chính xác của @sec:ham-algorithms tìm được một chu trình Hamilton trong $G$ đúng khi nó tìm được một chu trình như thế trong $\operatorname{cl}(G)$.

## Điều kiện Chvátal

Điều kiện Ore xét các cặp đỉnh. Chvátal tìm ra một điều kiện chỉ xét danh sách các bậc [@chvatal1972b]. Sắp xếp các bậc của $G$ thành $d_1 \le d_2 \le \dots \le d_n$.

::: theorem thm:ham-chvatal-degree (Định lý Chvátal) {lean="none: rests on the closure theorem and a long count of degrees"}
Cho $G$ có $n \ge 3$ đỉnh và các bậc $d_1 \le \dots \le d_n$. Giả sử rằng với mọi $i$ thỏa $1 \le i < n/2$,
$$ d_i \le i \implies d_{n-i} \ge n - i . $$
Khi đó $G$ là đồ thị Hamilton.
:::

::: proof
Ta chỉ ra rằng $H = \operatorname{cl}(G)$ là đầy đủ. Trước hết, $G$ không có đỉnh cô lập. Nếu $d_1 = 0$, điều kiện với $i = 1$ cho $d_{n-1} \ge n - 1$, nên có hai đỉnh kề với mọi đỉnh khác, kể cả đỉnh cô lập. Điều này không thể xảy ra.

Giả sử $H$ không đầy đủ. Trong các cặp đỉnh không kề nhau trong $H$, chọn $u, v$ với $\deg_H(u) + \deg_H(v)$ lớn nhất có thể, và với $\deg_H(u) \le \deg_H(v)$. Vì $H$ đóng, $\deg_H(u) + \deg_H(v) \le n - 1$. Đặt $i = \deg_H(u)$. Khi đó $1 \le i \le (n - 1)/2 < n/2$.

Mọi đỉnh $w \ne v$ không kề với $v$ đều có $\deg_H(w) \le \deg_H(u) = i$, theo cách chọn cặp. Có $n - 1 - \deg_H(v) \ge i$ đỉnh như thế. Vậy ít nhất $i$ đỉnh có bậc nhiều nhất là $i$ trong $H$, và do đó trong $G$, vì $G \subseteq H$. Điều này cho $d_i \le i$, và điều kiện cho $d_{n-i} \ge n - i$.

Tương tự, mọi đỉnh $w \ne u$ không kề với $u$ đều có $\deg_H(w) \le \deg_H(v) \le n - 1 - i$. Có $n - 1 - i$ đỉnh như thế. Cùng với chính $u$, có bậc $i \le n - 1 - i$, ít nhất $n - i$ đỉnh có bậc nhiều nhất là $n - 1 - i$ trong $H$, và do đó trong $G$. Điều này cho $d_{n-i} \le n - 1 - i$, một mâu thuẫn. Vậy $H = K_n$, và @cor:ham-dirac-again hoàn tất chứng minh.
:::

@fig:ham-degree-sequence đọc điều kiện từ một biểu đồ các bậc. Một cột $i$ ở tại hoặc dưới bậc thang $d = i$ cần một bạn đồng hành: cột $n - i$ phải đạt tới chiều cao $n - i$.

::: figure fig:ham-degree-sequence {fig=d3-ham-degree-sequence width=0.7}
Các bậc $2, 3, 3, 4, 6, 6, 7, 7, 8, 8$ của một đồ thị có 10 đỉnh. Các cột $3$ và $4$ không vượt lên trên bậc thang nét đứt, nên các cột $7$ và $6$ phải đạt tới các chiều cao $7$ và $6$, và chúng đạt được. Mọi đồ thị với các bậc này đều là đồ thị Hamilton. Điều kiện Ore không thỏa với mỗi đồ thị đó: đỉnh bậc 2 không kề với 7 đỉnh, và ít nhất một trong số này có bậc nhiều nhất là 7.
:::

Hàm `Chvatal` kiểm tra điều kiện trong thời gian tỉ lệ với $n \log n$, cho việc sắp xếp.

```go file=examples/D3/hamilton/hamilton.go region=chvatal
d := g.Degrees()
slices.Sort(d)
n := len(d)
for i := 1; 2*i < n; i++ {
    if d[i-1] <= i && d[n-i-1] < n-i {
        return false
    }
}
return true
```

Bài kiểm thử xác nhận rằng bao đóng của mọi đồ thị qua được `Chvatal` đều đầy đủ. Chiều ngược lại sai. Đồ thị của @fig:ham-closure có các bậc $2, 3, 3, 3, 3, 4, 4$. Với $i = 3$, $d_3 = 3$ và $d_4 = 3 < 4$, nên điều kiện Chvátal không thỏa, nhưng bao đóng là đầy đủ.

Điều kiện Chvátal là tốt nhất có thể trong loại của nó. Nếu một dãy không thỏa nó, thì có một đồ thị nào đó với các bậc lớn ít nhất bằng từng số hạng tương ứng mà không là đồ thị Hamilton [@chvatal1972b]. Một điều kiện trước đó của Pósa [@posa1962] là một trường hợp đặc biệt.

::: corollary cor:ham-posa (Định lý Pósa) {lean="none: rests on Chvátal's theorem"}
Cho $G$ có $n \ge 3$ đỉnh. Giả sử rằng với mọi $k$ thỏa $1 \le k < (n - 1)/2$, có ít hơn $k$ đỉnh có bậc nhiều nhất là $k$, và có nhiều nhất $(n - 1)/2$ đỉnh có bậc nhiều nhất là $(n - 1)/2$. Khi đó $G$ là đồ thị Hamilton.
:::

@exr:ham-posa suy ra nó từ @thm:ham-chvatal-degree.

::: check chk:ham-closure
1. Hãy tính bao đóng của đường đi $P_4$ và của chu trình $C_5$.
2. Cho $G$ là $K_{3,3}$ bỏ đi một cạnh. Hãy tính $\operatorname{cl}(G)$.
3. Dãy $2, 2, 4, 4, 4, 4$ có thỏa điều kiện Chvátal không? Còn $3, 3, 3, 3, 3, 3, 3, 3$?
:::
