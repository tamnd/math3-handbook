---
title: Đồ thị sai khác đẳng cấu
source: content/D2-combinatorics/10-polya/05-pol-graphs.md
source_hash: "f31a122a"
translator: agent
reviewed_by: ""
---

D1 đã đếm các đồ thị trên tập đỉnh $[n]$: có $2^{\binom{n}{2}}$ đồ thị, mỗi đồ thị ứng với một tập các cặp. Hai đồ thị chỉ khác nhau ở tên các đỉnh là [[graph-isomorphism|đẳng cấu]], và việc đếm các đồ thị sai khác đẳng cấu là một bài toán khó hơn. Định lý Pólya giải nó với một nhóm thích hợp.

## Đồ thị như các cách tô màu

Cho $X_n$ là tập gồm $\binom{n}{2}$ cặp $\{u, v\}$ các đỉnh trong $[n]$. Một đồ thị trên $[n]$ là một cách tô $X_n$ bằng hai màu: một cặp hoặc là một cạnh hoặc không. Một hoán vị $\sigma$ của $[n]$ di chuyển các cặp theo $\{u, v\} \mapsto \{\sigma(u), \sigma(v)\}$, và các hoán vị này của $X_n$ tạo thành một nhóm hoán vị $S_n^{(2)}$, gọi là [nhóm cặp]{.idx}. Hai đồ thị đẳng cấu khi và chỉ khi có một phép đặt lại nhãn $\sigma$ đưa các cạnh của đồ thị này thành các cạnh của đồ thị kia. Vậy các đồ thị sai khác đẳng cấu là các quỹ đạo của các cách tô màu $X_n$ dưới $S_n^{(2)}$.

Với $n \ge 3$, hai hoán vị khác nhau của $[n]$ di chuyển các cặp theo hai cách khác nhau, nên nhóm cặp có $n!$ phần tử và chỉ số chu trình của nó là một trung bình trên $S_n$. Các chu trình của $\sigma$ trên các cặp chỉ phụ thuộc vào các chu trình của $\sigma$ trên các đỉnh.

::: proposition prop:pol-pairs-cycle-index (Chỉ số chu trình của nhóm cặp) {lean="none: the cycles on pairs, long"}
Cho $\sigma \in S_n$ có kiểu chu trình $m$. Khi đó $\sigma$ di chuyển các cặp như sau.

1. Một chu trình của $\sigma$ có độ dài lẻ $j$ cho $(j - 1)/2$ chu trình độ dài $j$ trên các cặp nằm trong nó.
2. Một chu trình có độ dài chẵn $j$ cho $j/2 - 1$ chu trình độ dài $j$ và một chu trình độ dài $j/2$ trên các cặp nằm trong nó.
3. Hai chu trình có độ dài $j$ và $l$ cho $\gcd(j, l)$ chu trình độ dài $\operatorname{lcm}(j, l)$ trên các cặp có một đỉnh trong mỗi chu trình.

Nói riêng, $\sigma$ có
$$ c(m) = \sum_{j} m_j \Bigl\lfloor \frac{j}{2} \Bigr\rfloor + \sum_{j} j \binom{m_j}{2} + \sum_{j < l} m_j m_l \gcd(j, l) $$ {#eq:pol-pair-cycles}
chu trình trên các cặp.
:::

::: proof
Cho $A = (a_0 \, a_1 \cdots a_{j-1})$ là một chu trình của $\sigma$, với các chỉ số lấy theo môđun $j$. Một cặp nằm trong $A$ có dạng $\{a_i, a_{i+t}\}$ với $1 \le t \le j - 1$, và $\sigma$ đưa nó thành $\{a_{i+1}, a_{i+1+t}\}$. Vậy $\sigma$ giữ nguyên khoảng cách $\min(t, j - t)$ dọc theo chu trình. $j$ cặp có khoảng cách $t < j/2$ tạo thành một chu trình độ dài $j$, và có $\lfloor (j - 1)/2 \rfloor$ khoảng cách như vậy. Với $j$ chẵn, $j/2$ cặp có khoảng cách $j/2$ tạo thành một chu trình độ dài $j/2$, vì $\sigma^{j/2}$ đổi chỗ hai đầu của mỗi cặp.

Cho $B$ là một chu trình thứ hai, có độ dài $l$. Một cặp $\{a, b\}$ với $a \in A$ và $b \in B$ trở về chính nó dưới $\sigma^s$ khi và chỉ khi $\sigma^s(a) = a$ và $\sigma^s(b) = b$, vì $\sigma^s(a)$ luôn nằm trong $A$. Điều đó xảy ra khi $j \mid s$ và $l \mid s$, nên chu trình của cặp có độ dài $\operatorname{lcm}(j, l)$. $j l$ cặp như vậy tạo thành $j l / \operatorname{lcm}(j, l) = \gcd(j, l)$ chu trình. Đếm các cặp chu trình: có $\binom{m_j}{2}$ cặp gồm hai chu trình độ dài $j$, mỗi cặp cho $j$ chu trình, và $m_j m_l$ cặp có độ dài $j < l$. Gộp hai trường hợp $j$ lẻ và chẵn, mỗi chu trình cho $\lfloor j/2 \rfloor$ chu trình bên trong nó.
:::

Với $n = 4$, năm kiểu chu trình của $S_4$ trong @eq:pol-s3-s4 di chuyển 6 cặp như sau. Phép đồng nhất cho $p_1^6$. Một phép chuyển vị $(1\,2)$ giữ cố định $\{1, 2\}$ và $\{3, 4\}$ và đổi chỗ bốn cặp còn lại thành hai chu trình độ dài 2. Hai phép chuyển vị rời nhau cũng vậy. Một chu trình độ dài 3 cho hai chu trình độ dài 3, và một chu trình độ dài 4 cho một chu trình độ dài 4 và một chu trình độ dài 2. Vậy
$$ Z(S_4^{(2)}) = \tfrac{1}{24} \bigl( p_1^6 + 9 p_1^2 p_2^2 + 8 p_3^2 + 6 p_2 p_4 \bigr) . $$ {#eq:pol-pairs-4}

## Phép đếm

::: theorem thm:pol-graph-count (Đồ thị sai khác đẳng cấu) {lean="none: rests on Pólya and the pair group"}
Số các đồ thị trên $n$ đỉnh sai khác đẳng cấu là
$$ g_n = \sum_m \frac{2^{c(m)}}{z_m} , $$ {#eq:pol-graph-count}
lấy tổng trên các kiểu chu trình $m$ của $S_n$, với $c(m)$ từ @eq:pol-pair-cycles và $z_m$ từ @lem:pol-cycle-type-count. Các đồ thị có $j$ cạnh sai khác đẳng cấu được đếm bởi hệ số của $y^j$ trong chỉ số chu trình của $S_n^{(2)}$ với $p_k = 1 + y^k$.
:::

::: proof
Theo @lem:pol-cycle-type-count, có $n!/z_m$ hoán vị có kiểu chu trình $m$, và theo @prop:pol-pairs-cycle-index mỗi hoán vị đó có $c(m)$ chu trình trên các cặp. Áp dụng @eq:pol-colour-count với $k = 2$ cho nhóm cặp, và @thm:pol-polya với các màu “không có cạnh” và “có cạnh” có trọng số $1$ và $y$.
:::

Với $n = 4$, @eq:pol-pairs-4 tại $p_k = 2$ cho $(64 + 144 + 32 + 24)/24 = 11$. Với $p_k = 1 + y^k$, nó cho
$$ 1 + y + 2 y^2 + 3 y^3 + 2 y^4 + y^5 + y^6 . $$
@fig:pol-graphs-4 vẽ 11 đồ thị. Dãy các số đếm đối xứng, vì phần bù của một đồ thị có $j$ cạnh có $6 - j$ cạnh.

::: figure fig:pol-graphs-4 {fig=d2-pol-graphs-4 width=1.0}
11 đồ thị trên 4 đỉnh sai khác đẳng cấu, xếp thành các cột theo số cạnh, từ 0 đến 6. Các cỡ cột $1, 1, 2, 3, 2, 1, 1$ là các hệ số của bảng kê. Các đồ thị có 3 cạnh là tam giác cùng một đỉnh cô lập, đường đi và hình sao; chúng được tô màu.
:::

Tổng trong @eq:pol-graph-count chạy trên các phân hoạch số nguyên của $n$, ít hơn rất nhiều so với $n!$ hoán vị. @alg:pol-graph-count là toàn bộ phép tính.

::: algorithm alg:pol-graph-count (Đồ thị sai khác đẳng cấu)
1. đầu vào: một số $n \ge 1$
2. $s \gets 0$
3. với mỗi kiểu chu trình $m$ có $\sum_j j \, m_j = n$:
4. | $c \gets$ số chu trình của @eq:pol-pair-cycles
5. | $s \gets s + 2^{c} / z_m$
6. trả về $s$
:::

Hàm `GraphCount` trong `examples/D2/polya` chạy vòng lặp với các số hữu tỉ chính xác. Các kiểu chu trình đến từ `Partitions`, và `PairType` tìm các chu trình trên các cặp theo @prop:pol-pairs-cycle-index:

```go file=examples/D2/polya/count.go region=graphcount
sum := new(big.Rat)
for _, m := range Partitions(n) {
    c := 0
    for _, x := range PairType(m) {
        c += x
    }
    pow := new(big.Int).Lsh(big.NewInt(1), uint(c))
    sum.Add(sum, new(big.Rat).SetFrac(pow, Z(m)))
}
```

Phép kiểm thử so sánh các giá trị với $n \le 10$ với dãy A000088 của OEIS, và so sánh chúng với một phép đếm vét cạn với $n \le 6$. Phép vét cạn đưa mỗi đồ thị trong $2^{\binom{n}{2}}$ đồ thị về mẫu bit nhỏ nhất trên mọi cách đặt lại nhãn, và đếm các đồ thị vốn đã nhỏ nhất.

## Tốc độ tăng và đồ thị liên thông

Các giá trị đầu tiên của $g_n$ là
$$ 1, 2, 4, 11, 34, 156, 1044, 12346, 274668, 12005168 \qquad (n = 1, \dots, 10) . $$
Số hạng của phép đồng nhất trong @eq:pol-graph-count là $2^{\binom{n}{2}}/n!$, và nó chiếm phần lớn tổng. Với $n = 10$, nó xấp xỉ $9{,}695{,}870$ so với $12{,}005{,}168$, và tỉ số dần tới 1 khi $n$ tăng [@harary1973]. Vậy hầu hết các đồ thị trên $n$ đỉnh không có đối xứng nào ngoài phép đồng nhất, và $n!$ cách gán nhãn của chúng đều khác nhau.

Một đồ thị là đa tập các thành phần liên thông của nó, và hai đồ thị đẳng cấu khi và chỉ khi các đa tập thành phần của chúng trùng nhau sai khác đẳng cấu. Vậy các đồ thị là $\operatorname{MSET}$ của các đồ thị liên thông, với cỡ là số đỉnh, và @thm:smb-multiset cho
$$ 1 + \sum_{n \ge 1} g_n x^n = \prod_{n \ge 1} \frac{1}{(1 - x^n)^{c_n}} , $$
trong đó $c_n$ đếm các đồ thị liên thông sai khác đẳng cấu. Như với các cây có gốc ở Chương 7, công thức này tìm mỗi $c_n$ từ $g_1, \dots, g_n$ và các $c_j$ trước đó. Các giá trị là $1, 1, 2, 6, 21, 112, 853, 11117, 261080, 11716571$. @fig:pol-graph-counts so sánh hai số đếm này với số đếm có nhãn của D1.

::: figure fig:pol-graph-counts {fig=d2-pol-graph-counts width=0.85}
Số các đồ thị trên $n$ đỉnh sai khác đẳng cấu, $g_n$, và số các đồ thị liên thông, $c_n$, với $n = 1, \dots, 10$, trên thang lôgarit. Đường nét đứt là $2^{\binom{n}{2}}/n!$, số hạng của phép đồng nhất. Ba đường xích lại gần nhau khi $n$ tăng.
:::

::: check chk:pol-graphs
1. Tìm các chu trình trên các cặp của hoán vị $(1\,2\,3)(4\,5)$ của $[5]$.
2. Dùng @eq:pol-pairs-4 để đếm các đồ thị trên 4 đỉnh có 3 cạnh.
3. Tìm $c_4$ từ $g_1, \dots, g_4$, và liệt kê 6 đồ thị liên thông trên 4 đỉnh.
:::
