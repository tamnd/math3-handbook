---
title: "Tập độc lập, clique và phủ đỉnh"
source: content/D12-algorithms/12-cook-levin/04-ckl-independent-set.md
source_hash: "8682b034"
translator: agent
reviewed_by: ""
---

## Khối ghép

Một phép quy dẫn từ 3-SAT về một bài toán trên đồ thị phải diễn đạt hai loại lựa chọn. Mỗi biến nhận một trong hai giá trị, và mỗi mệnh đề tuyển chọn một literal làm nó đúng. Các phép quy dẫn của chương này dựng một mảnh nhỏ của thể hiện đích cho mỗi biến và cho mỗi mệnh đề tuyển, và nối các mảnh sao cho các lựa chọn của chúng khớp nhau. Một mảnh như vậy là một **khối ghép**. Nghệ thuật của một phép quy dẫn nằm ở các khối ghép, và chứng minh rằng nó đúng kiểm tra từng khối ghép một.

Phép quy dẫn đầu tiên chỉ cần một khối ghép: một tam giác cho mỗi mệnh đề tuyển.

## Từ 3-SAT về tập độc lập

Cho $\varphi$ là một công thức của 3-SAT với các mệnh đề tuyển $C_1, \dots, C_m$. Đồ thị $G_\varphi$ có một đỉnh cho mỗi literal của mỗi mệnh đề tuyển, nên có $3m$ đỉnh. Nó có hai loại cạnh:

1. ba đỉnh của mỗi mệnh đề tuyển tạo thành một tam giác;
2. hai đỉnh được nối khi các literal của chúng đối nhau, $x_i$ và $\neg x_i$, trong các mệnh đề tuyển khác nhau.

Phép quy dẫn ánh xạ $\varphi$ thành cặp $(G_\varphi, m)$. @fig:ckl-independent-set cho thấy đồ thị của ví dụ xuyên suốt (@ex:ckl-running).

::: figure fig:ckl-independent-set {fig=d12-ckl-independent-set width=0.85}
Đồ thị $G_\varphi$ của ví dụ xuyên suốt. Mỗi mệnh đề tuyển là một tam giác, và các literal đối nhau được nối với nhau. Ba đỉnh được tô, $x_1$ trong $C_1$, $x_2$ trong $C_2$ và $\neg x_3$ trong $C_3$, tạo thành một tập độc lập, và chúng đến từ phép gán $x_1 = x_2 = 1$, $x_3 = 0$.
:::

::: proposition prop:ckl-independent-set (Tập độc lập là NP-đầy đủ) {lean="none: thư viện này chỉ có sự tương đương với tính thoả được, chưa có việc bài toán là NP-đầy đủ"}
$\varphi$ thỏa được khi và chỉ khi $G_\varphi$ có một [[independent-set|tập độc lập]] gồm $m$ đỉnh. Vậy INDEPENDENT-SET là NP-đầy đủ.
:::

::: proof
Cho một phép gán thỏa mãn $\varphi$. Chọn trong mỗi mệnh đề tuyển một literal mà phép gán làm đúng, và cho $I$ là tập $m$ đỉnh được chọn. Hai đỉnh bất kỳ trong số đó nằm trong các tam giác khác nhau. Chúng không đối nhau, vì cả hai literal đều đúng. Vậy $I$ là độc lập.

Ngược lại, cho $I$ là một tập độc lập gồm $m$ đỉnh. Một tam giác chứa nhiều nhất một đỉnh của $I$, nên mỗi tam giác chứa đúng một đỉnh. Các literal của $I$ không chứa cặp đối nhau nào. Vậy phép gán làm mỗi literal của $I$ đúng được xác định tốt. Cho các biến còn lại giá trị bất kỳ. Phép gán làm một literal của mỗi mệnh đề tuyển đúng, nên nó thỏa mãn $\varphi$. Đồ thị có $3m$ đỉnh và $O(m^2)$ cạnh và được dựng trong thời gian đa thức. INDEPENDENT-SET thuộc NP theo Chương 11, nên nó là NP-đầy đủ theo @thm:npc-complete-in-p.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-independent-set
m := len(f.Clauses)
g := np.NewGraph(3*m, nil) // the vertex 3j+t is the literal t of the clause j
join := func(u, v int) { g[u][v], g[v][u] = true, true }
for j := range m {
    join(3*j, 3*j+1)
    join(3*j, 3*j+2)
    join(3*j+1, 3*j+2)
}
for u := range 3 * m {
    for v := range 3 * m {
        if f.Clauses[u/3][u%3] == f.Clauses[v/3][v%3]^1 {
            join(u, v) // opposite literals
        }
    }
}
return g, m
```

Khối ghép làm hai việc cùng lúc. Tam giác cho phép một đỉnh từ mỗi mệnh đề tuyển, và các cạnh giữa các literal đối nhau buộc các lựa chọn khớp nhau. Phép dựng này là từ bài báo năm 1972 của R. M. Karp [@karp1972], trong đó tính thỏa được quy dẫn về CLIQUE với phần bù của đồ thị này.

::: corollary cor:ckl-clique-cover (Clique và phủ đỉnh) {lean="none: chứng minh cần tính NP-đầy đủ của 3-SAT, mà thư viện này chưa phát biểu"}
CLIQUE và VERTEX-COVER là NP-đầy đủ.
:::

::: proof
Cả hai đều thuộc NP. INDEPENDENT-SET quy dẫn về CLIQUE theo @prop:npc-independent-clique và về VERTEX-COVER theo @prop:npc-cover-independent. Phần 2 của @thm:npc-complete-in-p hoàn tất chứng minh.
:::

Ba bài toán khác nhau khi ta hỏi về xấp xỉ. Một phủ đỉnh có kích thước nhiều nhất hai lần kích thước nhỏ nhất được tìm trong thời gian đa thức, từ một cặp ghép cực đại. Với clique, không thừa số hằng nào là khả thi trừ khi $\mathrm{P} = \mathrm{NP}$, và D25 Chứng minh kiểm tra được theo xác suất giải thích vì sao. Tính NP-đầy đủ của một bài toán quyết định không quyết định dạng tối ưu hóa của nó xấp xỉ được tốt đến mức nào.

::: check chk:ckl-independent-set
1. $G_\varphi$ có bao nhiêu đỉnh và cạnh với ví dụ xuyên suốt?
2. Tìm một tập độc lập khác gồm ba đỉnh trong @fig:ckl-independent-set, và đọc ra phép gán.
3. Vì sao mỗi tam giác phải chứa đúng một đỉnh của một tập độc lập gồm $m$ đỉnh?
:::
