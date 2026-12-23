---
title: "Bộ kiểm chứng và NP"
source: content/D12-algorithms/11-np-reductions/03-npc-np.md
source_hash: "fdc5ee73"
translator: agent
reviewed_by: ""
---

## Chứng chỉ và bộ kiểm chứng

Không có thuật toán thời gian đa thức nào được biết cho CLIQUE. Nhưng nếu ai đó khẳng định rằng $G$ có một clique gồm $k$ đỉnh và nêu ra các đỉnh, thì khẳng định đó dễ kiểm tra: kiểm tra rằng có $k$ đỉnh khác nhau và mỗi cặp được nối với nhau. Danh sách các đỉnh là một chứng chỉ của câu trả lời có. Phép kiểm tra nhanh, và chứng chỉ ngắn.

::: definition def:npc-verifier (Bộ kiểm chứng)
Một **bộ kiểm chứng** cho một bài toán quyết định $L$ là một thuật toán $V$ có hai đầu vào, cùng với một đa thức $p$, sao cho $V$ chạy trong thời gian đa thức theo $|x|$ và, với mọi $x$,
$$
x \in L \iff \text{có } y \in \{0, 1\}^* \text{ với } |y| \le p(|x|) \text{ và } V(x, y) = 1 .
$$
Một xâu $y$ có $V(x, y) = 1$ là một chứng chỉ cho $x$.
:::

::: lean def:npc-verifier
:::

Cả hai chiều đều quan trọng. Một thể hiện có có ít nhất một chứng chỉ. Một thể hiện không không có chứng chỉ nào, nên không xâu nào có thể đánh lừa bộ kiểm chứng. Định nghĩa không nói gì về cách tìm một chứng chỉ.

::: definition def:npc-class-np (Lớp NP)
**Lớp NP** là tập các bài toán quyết định có một bộ kiểm chứng.
:::

::: lean def:npc-class-np
:::

Tên này là viết tắt của thời gian đa thức không tất định (nondeterministic polynomial time). Một máy Turing không tất định có thể có nhiều bước đi trong một cấu hình, và nó chấp nhận $x$ nếu có một lần chạy nào đó chấp nhận. Một bài toán thuộc NP khi và chỉ khi một máy không tất định quyết định nó trong thời gian đa thức. Chứng chỉ là bản ghi các lựa chọn của một lần chạy chấp nhận. Chương này dùng các bộ kiểm chứng, vốn không cần một loại máy mới.

## Bốn bài toán trong NP

@fig:npc-verifier cho thấy bộ kiểm chứng cho CLIQUE. Chứng chỉ của nó là một danh sách $k$ đỉnh, nhiều nhất $n \lceil \log_2 (n + 1) \rceil$ bit. Nó kiểm tra rằng các đỉnh phân biệt và đôi một kề nhau, với $O(k^2)$ lần tra trong ma trận.

::: figure fig:npc-verifier {fig=d12-npc-verifier width=0.95}
Một bộ kiểm chứng cho CLIQUE. Thể hiện là một đồ thị và $k = 4$, và chứng chỉ là danh sách 1, 2, 4, 5. Bộ kiểm chứng kiểm tra sáu cặp trong một số bước bị chặn và trả lời có.
:::

::: algorithm alg:npc-verify-clique (Kiểm chứng một clique)
Đầu vào: một đồ thị $G$, một số $k$ và một danh sách $c$.

1. nếu $c$ không có $k$ phần tử: trả về 0
2. với mỗi cặp vị trí $i < j$ trong $c$:
3. $\quad$ nếu $c_i = c_j$ hoặc $c_i c_j$ không là một cạnh của $G$: trả về 0
4. trả về 1
:::

```go file=examples/D12/np/verify.go region=verify-clique
if len(c) != k {
    return false
}
for i, u := range c {
    if u < 0 || u >= len(g) {
        return false
    }
    for _, v := range c[:i] {
        if u == v || !g[u][v] { // distinct and adjacent
            return false
        }
    }
}
return true
```

Với HAM-CYCLE, chứng chỉ là một thứ tự $v_1, \dots, v_n$ của các đỉnh. Bộ kiểm chứng kiểm tra rằng mỗi đỉnh xuất hiện một lần và $v_i v_{i+1}$ là một cạnh với mỗi $i$, với $v_{n+1} = v_1$. Khi đó thứ tự này là một [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle). Đồ thị cần ít nhất 3 đỉnh cho điều này.

::: algorithm alg:npc-verify-hamiltonian (Kiểm chứng một chu trình Hamilton)
Đầu vào: một đồ thị $G$ có $n \ge 3$ đỉnh và một danh sách $c$ độ dài $n$.

1. với $i = 1, \dots, n$:
2. $\quad$ nếu $c_i$ đã được thấy trước đó: trả về 0
3. $\quad$ đánh dấu $c_i$ là đã thấy; nếu $c_i c_{i+1}$ không là một cạnh, với $c_{n+1} = c_1$: trả về 0
4. trả về 1
:::

```go file=examples/D12/np/verify.go region=verify-hamiltonian
n := len(g)
if n < 3 || len(c) != n {
    return false
}
seen := make([]bool, n)
for i, v := range c {
    if v < 0 || v >= n || seen[v] {
        return false
    }
    seen[v] = true
    if !g[v][c[(i+1)%n]] {
        return false
    }
}
return true
```

Với SUBSET-SUM, chứng chỉ là tập $S$ các chỉ số, và bộ kiểm chứng cộng các $a_i$ với $i \in S$ và so sánh tổng với $t$. Tổng có nhiều nhất $\log_2 n$ bit nhiều hơn $a_i$ lớn nhất, nên các phép cộng mất thời gian đa thức theo kích thước của đầu vào.

::: algorithm alg:npc-verify-subset-sum (Kiểm chứng một tổng tập con)
Đầu vào: các số $a_1, \dots, a_n$, một giá trị đích $t$ và một danh sách $c$ các chỉ số.

1. đặt $\sigma = 0$; với mỗi $i$ trong $c$:
2. $\quad$ nếu $i$ không thuộc $\{1, \dots, n\}$ hoặc đã xuất hiện trước đó trong $c$: trả về 0
3. $\quad$ đặt $\sigma = \sigma + a_i$
4. trả về 1 nếu $\sigma = t$, ngược lại trả về 0
:::

```go file=examples/D12/np/verify.go region=verify-subset-sum
used := make([]bool, len(a))
sum := 0
for _, i := range c {
    if i < 0 || i >= len(a) || used[i] {
        return false
    }
    used[i] = true
    sum += a[i]
}
return sum == t
```

Bài toán thứ tư là COMPOSITE, tập các hợp số $x \ge 4$, viết ở dạng nhị phân. Một chứng chỉ là một ước $d$ với $1 < d < x$. Bộ kiểm chứng chia $x$ cho $d$ và kiểm tra rằng số dư bằng 0. Phép chia dài các số $N$ bit mất $O(N^2)$ thao tác bit, nên COMPOSITE thuộc NP. Phần bù của nó, các số nguyên tố, cũng có chứng chỉ ngắn, nhưng chúng khó tìm hơn. Mục Liên kết ở cuối chương đưa ra chúng.

Các phép thử trong `np_test.go` kiểm tra rằng mỗi bộ kiểm chứng chấp nhận một chứng chỉ đúng và từ chối các chứng chỉ đã bị thay đổi: một đỉnh lặp lại, một cạnh bị thiếu, một chỉ số được dùng hai lần. Với CLIQUE, chúng so sánh bộ kiểm chứng với một phép kiểm tra trực tiếp trên các đồ thị ngẫu nhiên.

## P, NP và EXP

::: theorem thm:npc-p-in-np (P nằm trong NP) {lean="none: chứng minh biến một máy quyết định thành một bộ kiểm chứng bỏ qua chứng chỉ, mà Mathlib không có phép hợp thành các máy với nhiều ngăn xếp"}
$\mathrm{P} \subseteq \mathrm{NP}$.
:::

::: proof
Cho một máy $M$ quyết định $L$ trong thời gian đa thức. Cho $V(x, y)$ chạy $M$ trên $x$ và bỏ qua $y$, và cho $p = 0$. Khi đó $V$ chạy trong thời gian đa thức. Nếu $x \in L$, xâu rỗng là một chứng chỉ. Nếu $x \notin L$, thì $V(x, y) = 0$ với mọi $y$.
:::

Cho EXP là tập các bài toán mà một máy quyết định trong thời gian $O(2^{n^k})$ với một hằng số $k$. Các chứng chỉ cho một cận cho NP.

::: theorem thm:npc-np-in-exp (NP nằm trong EXP) {lean="none: chứng minh chạy bộ kiểm chứng trên mọi chứng chỉ, mà Mathlib không có phép hợp thành các máy với nhiều ngăn xếp"}
$\mathrm{NP} \subseteq \mathrm{EXP}$.
:::

::: proof
Cho $V$ và $p$ là một bộ kiểm chứng cho $L$, trong đó $V$ mất nhiều nhất $q(n)$ bước trên các đầu vào $x$ độ dài $n$. Trên đầu vào $x$, chạy $V(x, y)$ với mỗi xâu $y$ có độ dài nhiều nhất $p(n)$, và chấp nhận nếu có một lần chạy trả về 1. Việc này quyết định $L$ theo @def:npc-verifier. Có $2^{p(n) + 1} - 1$ xâu $y$, và mỗi lần chạy mất $q(n)$ bước, cộng thời gian để viết $y$. Tổng là $O(2^{p(n) + 1} (q(n) + p(n)))$, tức là $O(2^{n^k})$ với một $k$ thích hợp.
:::

Với hầu hết các bài toán trong NP, thuật toán tốt nhất được biết là phép tìm kiếm qua mọi chứng chỉ, sai khác các cải tiến ở cơ số của hàm mũ. Một ví dụ là bảng $O(2^n n^2)$ của @thm:dyp-held-karp so với $(n - 1)!$ lộ trình. Câu hỏi liệu $\mathrm{P} = \mathrm{NP}$ hay không vẫn còn mở. Hầu hết các nhà nghiên cứu tin rằng $\mathrm{P} \ne \mathrm{NP}$: việc tìm một chứng chỉ có thể khó hơn nhiều so với việc kiểm tra một chứng chỉ [@fortnow2009].

::: check chk:npc-np
1. Đưa ra một chứng chỉ rằng đồ thị của @fig:npc-verifier có một chu trình Hamilton.
2. Một chứng chỉ cho bài toán “$G$ có một tập độc lập gồm $k$ đỉnh không” là gì? Nó dài bao nhiêu?
3. Với thể hiện $(3, 34, 4, 12, 5, 2;\ 9)$ của SUBSET-SUM, hãy đưa ra hai chứng chỉ.
:::
