---
title: "Chu trình Hamilton"
source: content/D12-algorithms/12-cook-levin/06-ckl-hamiltonian.md
source_hash: "f51cd9c6"
translator: agent
reviewed_by: ""
---

## Các hàng cho các biến

Một [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle) đi qua mỗi đỉnh một lần. Trong một đồ thị có hướng nó phải đi theo các cung. DIR-HAM-CYCLE hỏi một đồ thị có hướng có chu trình Hamilton hay không, và HAM-CYCLE hỏi cùng câu hỏi cho một đồ thị. Phép quy dẫn từ 3-SAT trước hết dựng một đồ thị có hướng $D_\varphi$. Cho $\varphi$ có các biến $x_1, \dots, x_n$ và các mệnh đề tuyển $C_1, \dots, C_m$.

1. Biến $x_i$ có một hàng gồm $3m + 3$ nút, đánh số $0, \dots, 3m + 2$, với các cung theo cả hai chiều giữa các nút kề nhau. Mệnh đề tuyển $C_j$ sở hữu các nút $3j - 1$ và $3j$ của mỗi hàng. Các nút khác là nút đệm, và các nút $0$ và $3m + 2$ là hai đầu của hàng.
2. Một nút bắt đầu $s$ có cung tới cả hai đầu của hàng 1. Cả hai đầu của hàng $i$ có cung tới cả hai đầu của hàng $i + 1$, và cả hai đầu của hàng $n$ có cung tới một nút kết thúc $t$. Có một cung từ $t$ tới $s$.
3. Mỗi mệnh đề tuyển $C_j$ có một nút $c_j$. Nếu $x_i$ là một literal của $C_j$, có các cung từ nút $3j - 1$ của hàng $i$ tới $c_j$ và từ $c_j$ tới nút $3j$. Nếu $\neg x_i$ là một literal của $C_j$, các cung đi từ nút $3j$ tới $c_j$ và từ $c_j$ tới nút $3j - 1$.

Một hàng được duyệt từ trái sang phải nghĩa là $x_i = 1$, và từ phải sang trái nghĩa là $x_i = 0$. Một nút mệnh đề tuyển có thể được ghé thăm bằng một đường vòng từ một hàng, theo chiều làm literal của nó đúng. @fig:ckl-hamiltonian cho thấy đồ thị cho một mệnh đề tuyển.

::: figure fig:ckl-hamiltonian {fig=d12-ckl-hamiltonian width=0.95}
Đồ thị có hướng cho một mệnh đề tuyển duy nhất $C_1 = (x_1 \vee \neg x_2 \vee x_3)$, với một hàng sáu nút cho mỗi biến. Chu trình được tô sáng đi sang phải trong các hàng của $x_1$ và $x_3$ và sang trái trong hàng của $x_2$, và ghé thăm $c_1$ bằng một đường vòng từ hàng của $x_1$.
:::

::: lemma lem:ckl-detour (Đường vòng quay trở lại) {lean="none: chứng minh theo dõi một chu trình Hamilton qua đồ thị của các khối ghép, và chứng minh này dài"}
Nếu một chu trình Hamilton $H$ của $D_\varphi$ đi vào $c_j$ từ một nút $a$ của hàng $i$, thì nó rời $c_j$ tới nút $b$ của hàng $i$ mà mệnh đề tuyển $C_j$ ghép cặp với $a$.
:::

::: proof
Giả sử $H$ rời $c_j$ tới một nút khác. Các cung đi vào $b$ đến từ $a$, từ $c_j$ và từ nút đệm $d$ ở phía bên kia của $b$. Cung đi ra khỏi $a$ trong $H$ đi tới $c_j$, và cung đi ra khỏi $c_j$ không đi tới $b$. Vậy $H$ đi vào $b$ từ $d$. Nó không thể quay lại $d$, vì $H$ có nhiều hơn hai nút, nên nó đi từ $b$ tới $a$. Bây giờ cho $e$ là nút đệm ở phía bên kia của $a$. Các láng giềng duy nhất của nó là $a$ và một nút hàng nữa $e'$, và $a$ đã được đi vào từ $b$ và đi ra tới $c_j$. Vậy $H$ phải đi vào $e$ từ $e'$ và rời nó tới $e'$, điều mà một chu trình qua mọi nút không thể làm.
:::

## Phép quy dẫn

::: theorem thm:ckl-hamiltonian (Chu trình Hamilton là NP-đầy đủ) {lean="none: chứng minh cần bổ đề về các đường vòng, mà thư viện này chưa phát biểu"}
$\varphi$ thỏa được khi và chỉ khi $D_\varphi$ có một chu trình Hamilton. Vậy DIR-HAM-CYCLE là NP-đầy đủ.
:::

::: proof
DIR-HAM-CYCLE thuộc NP theo Chương 11. Đồ thị có $n(3m + 3) + m + 2$ nút và được dựng trong thời gian đa thức.

Cho một phép gán thỏa mãn $\varphi$. Bắt đầu tại $s$, và đi qua các hàng theo thứ tự, mỗi hàng từ đầu này tới đầu kia: từ trái sang phải nếu $x_i = 1$, và từ phải sang trái nếu $x_i = 0$. Sau đó đi tới $t$ và quay về $s$. Với mỗi mệnh đề tuyển chọn một literal đúng. Nếu đó là $x_i$, hàng $i$ được duyệt sang phải và đi từ nút $3j - 1$ tới nút $3j$, nên thay cung này bằng đường vòng qua $c_j$. Nếu đó là $\neg x_i$, hàng $i$ được duyệt sang trái và đi từ nút $3j$ tới nút $3j - 1$, và đường vòng có cùng chiều. Kết quả là một chu trình Hamilton.

Ngược lại, cho $H$ là một chu trình Hamilton. Theo @lem:ckl-detour, mỗi đường vòng qua $c_j$ quay lại hàng mà nó đã rời. Thay mỗi đường vòng bằng cung của hàng giữa hai đầu của nó. Kết quả $H'$ là một chu trình Hamilton của đồ thị không có các nút mệnh đề tuyển. Trong đồ thị đó các nút bên trong của một hàng chỉ có cung tới hai láng giềng của chúng trong hàng. Vậy $H'$ đi qua mỗi hàng thành một đoạn liền, từ đầu này tới đầu kia. Nó đi từ $s$ qua các hàng $1, 2, \dots, n$ theo thứ tự, vì các cung rời một hàng đi từ hai đầu của nó tới hai đầu của hàng tiếp theo, hoặc tới $t$ từ hàng $n$. Đặt $x_i = 1$ khi hàng $i$ được duyệt sang phải. Nút $c_j$ được ghé thăm bằng một đường vòng từ một hàng $i$ nào đó. Nếu literal của nó là $x_i$, đường vòng đi từ nút $3j - 1$ tới nút $3j$, theo chiều của hàng, nên $x_i = 1$. Nếu nó là $\neg x_i$, thì $x_i = 0$. Trong cả hai trường hợp $C_j$ được thỏa mãn.
:::

```go file=examples/D12/sat/reduce.go region=three-sat-to-hamiltonian
n, m := f.N, len(f.Clauses)
L := 3*m + 3 // the row: an end, a buffer, then per clause two nodes and a buffer, an end
row := func(i, k int) int { return i*L + k }
s, t := n*L, n*L+1 // the start and the end of the chain of rows
clause := func(j int) int { return n*L + 2 + j }
g := graphs.New(n*L + 2 + m)
arc := func(u, v int) { g.AddArc(u, v, 0) }
for i := range n {
    for k := 0; k+1 < L; k++ {
        arc(row(i, k), row(i, k+1)) // to the right: x_i is true
        arc(row(i, k+1), row(i, k)) // to the left: x_i is false
    }
    ends := []int{row(i, 0), row(i, L-1)}
    for _, e := range ends {
        if i == 0 {
            arc(s, e)
        }
        if i+1 < n {
            arc(e, row(i+1, 0))
            arc(e, row(i+1, L-1))
        } else {
            arc(e, t)
        }
    }
}
arc(t, s)
for j, c := range f.Clauses {
    for _, l := range c {
        a, b := row(l>>1, 3*j+2), row(l>>1, 3*j+3)
        if l&1 == 1 {
            a, b = b, a // a negated literal is visited while going left
        }
        arc(a, clause(j))
        arc(clause(j), b)
    }
}
return g
```

Các nút đệm là quan trọng. Nếu không có nút đệm giữa đầu của một hàng và cặp nút đầu tiên, chứng minh của @lem:ckl-detour hỏng ở đầu đó, vì một đầu có cung tới các hàng khác. Các phép kiểm thử chạy `HasDirectedHamiltonianCycle`, một phép tìm kiếm bằng quay lui, trên đồ thị của 400 công thức ngẫu nhiên và của 12 công thức có tám mệnh đề tuyển trên ba biến, một số trong đó không thỏa được. Chúng so sánh các câu trả lời với `BruteSAT`.

## Từ có hướng sang vô hướng

::: proposition prop:ckl-undirected (Có thể bỏ hướng) {lean="none: chứng minh thay mỗi đỉnh bằng một đường đi gồm ba đỉnh, và chứng minh này dài"}
Cho $D$ là một đồ thị có hướng với ít nhất hai nút. Thay mỗi nút $v$ bằng một đường đi $v_{\mathrm{in}}$, $v_{\mathrm{mid}}$, $v_{\mathrm{out}}$, và mỗi cung $(u, v)$ bằng cạnh $u_{\mathrm{out}} v_{\mathrm{in}}$. Đồ thị $G$ thu được có một chu trình Hamilton khi và chỉ khi $D$ có. Vậy HAM-CYCLE là NP-đầy đủ.
:::

::: proof
Một chu trình Hamilton $v_1, \dots, v_k$ của $D$ cho chu trình đi qua ba đỉnh của mỗi $v_i$ theo thứ tự và dùng các cạnh $(v_i)_{\mathrm{out}} (v_{i+1})_{\mathrm{in}}$. Ngược lại, cho $H$ là một chu trình Hamilton của $G$. Mỗi $v_{\mathrm{mid}}$ có bậc 2, nên $H$ chứa đường đi $v_{\mathrm{in}}, v_{\mathrm{mid}}, v_{\mathrm{out}}$. Đi theo $H$ theo chiều mà nó đi qua một đường đi như vậy từ in tới out. Sau $v_{\mathrm{out}}$ nó đi theo một cạnh tới một $w_{\mathrm{in}}$ nào đó, vì mọi láng giềng khác của $v_{\mathrm{out}}$ đều là đỉnh in. Khi đó nó phải tiếp tục tới $w_{\mathrm{mid}}$ và $w_{\mathrm{out}}$. Vậy $H$ đi qua mọi đường đi từ in tới out, và thứ tự của các đường đi là một chu trình Hamilton của $D$ theo các cung của nó. Đồ thị $G$ có $3n$ đỉnh, và HAM-CYCLE thuộc NP.
:::

```go file=examples/D12/sat/reduce.go region=directed-to-undirected
n := g.N()
h := np.NewGraph(3*n, nil) // in(v) = 3v, mid(v) = 3v+1, out(v) = 3v+2
join := func(u, v int) { h[u][v], h[v][u] = true, true }
for v := range n {
    join(3*v, 3*v+1)
    join(3*v+1, 3*v+2)
    for _, a := range g.Out[v] {
        if a.To != v {
            join(3*v+2, 3*a.To)
        }
    }
}
return h
```

::: corollary cor:ckl-tsp (Bài toán người du lịch là NP-khó) {lean="none: chứng minh cần tính NP-đầy đủ của bài toán chu trình Hamilton, mà thư viện này chưa phát biểu"}
Dạng quyết định của [[travelling-salesman-problem|bài toán người du lịch]], “có một lộ trình độ dài nhiều nhất $L$ không?”, là NP-đầy đủ.
:::

::: proof
Nó thuộc NP: lộ trình là chứng chỉ. Cho một đồ thị $G$ với $n$ đỉnh, cho khoảng cách bằng 1 giữa các láng giềng và bằng 2 giữa các đỉnh khác, và cho $L = n$. Một lộ trình độ dài $n$ chỉ dùng các cạnh của $G$, nên nó là một chu trình Hamilton của $G$, và mọi chu trình Hamilton đều là một lộ trình như vậy.
:::

Vậy thời gian $O(2^n n^2)$ của @thm:dyp-held-karp không phải là ngẫu nhiên. Một phương pháp thời gian đa thức cho bài toán người du lịch sẽ cho một phương pháp như vậy cho mọi bài toán trong NP. Bài toán đường đi Hamilton HAM-PATH cũng là NP-đầy đủ (@exr:ckl-ham-path), và cùng với Chương 11 suy ra rằng mỗi bài toán trong hai bài toán đường đi quy dẫn về bài toán kia.

::: check chk:ckl-hamiltonian
1. Đếm số nút của $D_\varphi$ với ví dụ xuyên suốt (@ex:ckl-running).
2. Trong @fig:ckl-hamiltonian, những phép gán nào cho một chu trình Hamilton?
3. Vì sao phép quy dẫn từ đồ thị có hướng sang đồ thị vô hướng cần đỉnh giữa $v_{\mathrm{mid}}$?
:::
