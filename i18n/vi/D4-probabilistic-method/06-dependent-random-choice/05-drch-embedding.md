---
title: Nhúng đồ thị hai phía
source: content/D4-probabilistic-method/06-dependent-random-choice/05-drch-embedding.md
source_hash: "0cbccaa4"
translator: agent
reviewed_by: ""
---

Mục này tìm một bản sao của một đồ thị hai phía thưa nhờ tập $U$ của @thm:drch-lemma. Phép ánh xạ là tham lam: một phần của $H$ đi vào $U$ theo cách nào cũng được, và phần kia đi vào các lân cận chung, lần lượt từng đỉnh một.

::: lemma lem:drch-embedding (Nhúng vào một tập giàu) {lean="none: a greedy embedding of a bipartite graph; the proof is long"}
Cho $H$ là một [[bipartite-graph|đồ thị hai phía]] với hai phần $A$ và $B$, trong đó $\lvert A \rvert = a$ và $\lvert B \rvert = b$, và cho $r \ge 1$. Giả sử mỗi đỉnh của $B$ có không quá $r$ đỉnh kề. Cho $G$ là một đồ thị có một tập đỉnh $U$ sao cho $\lvert U \rvert \ge \max(a, r)$ và mỗi $r$ đỉnh của $U$ có ít nhất $a + b$ đỉnh kề chung. Khi đó $G$ chứa $H$.
:::

::: proof
Ta dựng một đơn ánh $f$ từ $V(H)$ vào $V(G)$ biến mỗi cạnh của $H$ thành một cạnh của $G$. Vì $\lvert U \rvert \ge a$, ta có thể đưa $A$ vào $U$ bằng một đơn ánh bất kỳ. Liệt kê $B$ thành $b_1, \dots, b_b$, và ánh xạ các đỉnh này theo thứ tự đó.

Ở bước $j$, đặt $S = f(N(b_j))$, tập ảnh của các đỉnh kề của $b_j$. Khi đó $S \subseteq U$ và $\lvert S \rvert \le r$. Vì $\lvert U \rvert \ge r$, tập $S$ nằm trong một tập $R$ gồm $r$ đỉnh của $U$. Mỗi đỉnh kề chung của $R$ là một đỉnh kề chung của $S$, nên $\lvert N(S) \rvert \ge \lvert N(R) \rvert \ge a + b$. Đến lúc này mới có $a + j - 1 < a + b$ đỉnh đã dùng. Vậy $N(S)$ có một đỉnh chưa dùng $w$, và ta đặt $f(b_j) = w$.

Ánh xạ $f$ là đơn ánh, vì mỗi bước lấy một đỉnh chưa dùng. Mỗi cạnh của $H$ nối một $b_j$ nào đó với một đỉnh $x \in A$. Khi đó $f(x) \in S$ và $f(b_j) \in N(S)$, nên $f(x) f(b_j)$ là một cạnh của $G$.
:::

Nếu $b_j$ không có đỉnh kề nào thì $S = \emptyset$ và $N(S) = V(G)$. Chứng minh vẫn đúng: có $r$ đỉnh nào đó của $U$ có $a + b$ đỉnh kề chung, nên $G$ có ít nhất $a + b$ đỉnh. Điều kiện $\lvert U \rvert \ge r$ là cần thiết: theo @pit:drch-small-u, một tập có ít hơn $r$ đỉnh có tính chất đó một cách hiển nhiên, và khi đó $S$ có thể không có đỉnh kề chung nào.

@fig:drch-embedding minh họa bổ đề cho chu trình độ dài 6. Ở đây $a = b = 3$ và $r = 2$, nên mỗi cặp của $U$ cần $6$ đỉnh kề chung.

::: figure fig:drch-embedding {fig=d4-drch-embedding width=1}
(a) Chu trình độ dài 6 $H$ như một đồ thị hai phía, với $A = \{a_1, a_2, a_3\}$ và $B = \{b_1, b_2, b_3\}$. (b) Một đồ thị có một tập $U = \{u_1, u_2, u_3\}$ và thêm 8 đỉnh $w_1, \dots, w_8$ ở hàng dưới, từ trái sang phải, trong đó mỗi cặp của $U$ có đúng 6 đỉnh kề chung. Ánh xạ đưa $a_i$ tới $u_i$, và $b_1, b_2, b_3$ tới $w_1, w_2, w_3$, các đỉnh kề chung chưa dùng đầu tiên của ảnh các đỉnh kề của chúng.
:::

## Phép nhúng như một chương trình

Chứng minh là một thuật toán. Nó không cần tìm kiếm, vì mọi cách chọn một đỉnh kề chung chưa dùng đều được.

::: algorithm alg:drch-embed (Phép nhúng tham lam)
1. đưa đỉnh thứ $i$ của $A$ tới đỉnh thứ $i$ của $U$, và đánh dấu các đỉnh này là đã dùng
2. với mỗi đỉnh $b_j$ của $B$ theo thứ tự: gọi $S$ là tập ảnh của các đỉnh kề của $b_j$
3. đưa $b_j$ tới đỉnh chưa dùng đầu tiên của $N(S)$, và đánh dấu nó là đã dùng; nếu không có đỉnh nào như vậy thì báo thất bại
4. trả về ánh xạ
:::

Hàm `Embed` trong `examples/D4/dependent` làm theo các bước trên. Đồ thị $H$ được cho bởi $a$ và một danh sách `hb`, trong đó `hb[j]` chứa các đỉnh kề trong $A$ của đỉnh thứ $j$ của $B$.

```go file=examples/D4/dependent/dependent.go region=embed
used := make([]bool, g.N)
f = make([]int, a+len(hb))
for i := 0; i < a; i++ {
    f[i] = u[i]
    used[u[i]] = true
}
s := []int{}
for j, nb := range hb {
    s = s[:0]
    for _, i := range nb {
        s = append(s, f[i])
    }
    found := false
    for _, w := range g.CommonNeighbors(s) {
        if !used[w] {
            f[a+j], used[w], found = w, true, true
            break
        }
    }
    if !found {
        return nil, false
    }
}
```

Các phép kiểm thử chạy `Choose` rồi `Embed` trên $G(60, 0.7)$ (hạt giống 3) cho $K_{3,3}$, $Q_3$ và phép chia nhỏ bậc 1 của $K_5$, và kiểm tra rằng mỗi ánh xạ là đơn ánh và biến cạnh thành cạnh. Một phép kiểm thử cuối kiểm tra rằng `Embed` báo thất bại với $K_{2,2}$ và một cặp $U$ chỉ có một đỉnh kề chung.

Chứng minh dùng ít hơn $a + b$ đỉnh kề chung một chút. Ở bước $j$ chỉ có $a + j - 1$ đỉnh đã dùng, và các đỉnh của $S$ trong số đó không phải là đỉnh kề chung của $S$. @exr:drch-embedding-tight chỉ ra rằng $a + b - 1$ đỉnh kề chung là đủ.

::: check chk:drch-embedding
1. Chứng minh của @lem:drch-embedding dùng $\lvert U \rvert \ge r$ ở đâu?
2. Những đỉnh nào của $G$ có thể là ảnh của $b_j$, và vì sao cách chọn $f$ trên $A$ là tự do?
3. Trong @fig:drch-embedding, vì sao $b_3$ được đưa tới $w_3$ mà không tới $w_2$?
:::
