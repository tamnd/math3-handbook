---
title: Cây phẳng
source: content/D2-combinatorics/12-lagrange-inversion/03-lgi-plane-trees.md
source_hash: "7dab18d3"
translator: agent
reviewed_by: ""
---

Hệ số $t_3 = \phi_0 \phi_1^2 + \phi_0^2 \phi_2$ của @sec:lgi-equations có một tích cho mỗi cây phẳng có ba nút. Mục này chứng minh rằng điều đó đúng với mọi $n$, và đếm các cây phẳng với số con cho trước bằng bổ đề vòng của Chương 1. Khi đó công thức của Lagrange suy ra từ định lý đa thức. Đây là chứng minh của Raney, và nó giải thích thừa số $1/n$: trong $n$ phép quay của một từ, có đúng một phép quay là một cây.

## Từ Łukasiewicz

Một cây phẳng có một thứ tự trên các con của mỗi nút. [Thứ tự trước]{.idx} của nó liệt kê gốc trước, rồi đến các cây con của các con từ trái sang phải, mỗi cây con theo thứ tự trước.

::: definition def:lgi-lukasiewicz-word (Từ Łukasiewicz)
**Từ Łukasiewicz** của một cây phẳng là dãy các số con của các nút của nó, theo thứ tự trước. Từ của một dãy các cây phẳng, tức là một [rừng phẳng]{.idx}, là phép ghép nối các từ của các cây của nó.
:::

::: lean def:lgi-lukasiewicz-word
:::

Một cây có $n$ nút có $n - 1$ cạnh, và mỗi cạnh nối một nút với cha của nó. Vậy các chữ của từ của nó có tổng $n - 1$. @fig:lgi-lukasiewicz cho thấy một cây có chín nút và từ $3\,0\,2\,0\,1\,0\,1\,1\,0$. Đọc từ từ bên trái, và ghi lại số $p_j$ các cây con còn phải đọc sau $j$ chữ. Lúc đầu $p_0 = 1$, là cả cây. Một chữ $c$ đọc một nút và mở ra $c$ cây con của nó, nên $p_j = p_{j-1} + c_j - 1$.

::: figure fig:lgi-lukasiewicz {fig=d2-lgi-lukasiewicz width=1.0}
Một cây phẳng có chín nút, được đánh số theo thứ tự trước, và từ Łukasiewicz $3\,0\,2\,0\,1\,0\,1\,1\,0$ của nó. Bên phải là đường đi của các số $p_j$ các cây con còn phải đọc, từ $p_0 = 1$ đến $p_9 = 0$. Màu của một nút và của bước tương ứng cho biết số con của nút đó, và đường đi ở độ cao 1 trở lên cho đến bước cuối cùng.
:::

::: proposition prop:lgi-lukasiewicz (Từ của rừng) {lean="none: part 2 is the cycle lemma, long"}
Cho $c_1, \dots, c_N$ là các số nguyên $c_i \ge 0$, cho $k \ge 1$, và cho $p_j = k + (c_1 - 1) + \dots + (c_j - 1)$.

1. Từ $c_1 \cdots c_N$ là từ Łukasiewicz của một dãy gồm $k$ cây phẳng khi và chỉ khi $p_j > 0$ với $j < N$ và $p_N = 0$. Khi đó dãy cây là duy nhất.
2. Nếu $(c_1 - 1) + \dots + (c_N - 1) = -k$ thì có đúng $k$ trong $N$ phép quay của $c_1 \cdots c_N$ là từ của các dãy gồm $k$ cây phẳng.
:::

::: proof
1. Đọc rừng theo thứ tự trước, và giữ một danh sách các chỗ trống cho cây, bắt đầu với $k$ chỗ cho $k$ gốc. Một nút có $c_i$ con lấp chỗ trống đầu tiên và đặt $c_i$ chỗ mới cho các con của nó vào đầu danh sách. Vậy $p_j$ là độ dài của danh sách sau $j$ nút. Nó dương khi vẫn còn nút, và bằng 0 ở cuối. Ngược lại, cho một từ có tính chất này, ta chạy cùng các bước: luôn có một chỗ trống để lấp, vì $p_j > 0$ với $j < N$, và ở cuối không còn chỗ trống nào. Mỗi bước là bắt buộc, nên có đúng một rừng có từ đó.

2. Áp dụng bổ đề vòng, @thm:invol-cycle-lemma, cho từ đảo ngược với các bước $x_j = 1 - c_{N + 1 - j}$. Mỗi bước nhiều nhất là 1, và các bước có tổng $k$. Tổng riêng $s_j = x_1 + \dots + x_j$ là tổng của $j$ giá trị $1 - c_i$ cuối cùng, tức là $p_{N - j}$. Vậy từ đảo ngược là tốt khi và chỉ khi $p_0, \dots, p_{N-1}$ đều dương, tức là khi $c_1 \cdots c_N$ là một từ của rừng. Một phép quay của $c_1 \cdots c_N$ khi đảo ngược thành một phép quay của $x$, và bổ đề vòng cho đúng $k$ phép quay tốt của $x$.
:::

@fig:lgi-cycle-lemma-proof minh họa phần 2 cho một từ có bảy chữ và $k = 1$.

::: figure fig:lgi-cycle-lemma-proof {fig=d2-lgi-cycle-lemma-proof width=1.0}
Bảy phép quay của từ $0\,0\,2\,0\,1\,3\,0$, có các chữ với tổng 6. Mỗi phép quay được vẽ thành đường đi $p_0, \dots, p_7$ của nó, từ độ cao 1 đến độ cao 0. Chỉ có phép quay được tô màu $2\,0\,1\,3\,0\,0\,0$ ở trên 0 trước bước cuối cùng, và cây của nó được vẽ bên cạnh.
:::

## Cây với số con cho trước

::: theorem thm:lgi-plane-trees-degrees (Cây phẳng với bậc cho trước) {lean="none: rests on the cycle lemma"}
Cho $n_0, n_1, n_2, \dots$ là các số nguyên $n_i \ge 0$, chỉ hữu hạn số khác không, với $N = \sum_i n_i$ và $\sum_i (1 - i) \, n_i = k \ge 1$. Số các dãy gồm $k$ cây phẳng có $n_i$ nút với $i$ con, với mỗi $i$, là
$$ \frac{k}{N} \binom{N}{n_0, n_1, n_2, \dots} = \frac{k}{N} \cdot \frac{N!}{n_0! \, n_1! \, n_2! \cdots} . $$ {#eq:lgi-degrees}
Với $k = 1$, nó đếm các cây phẳng có $N$ nút và $n_i$ nút với $i$ con.
:::

::: proof
Cho $W$ là tập các từ có $n_i$ chữ $i$ với mỗi $i$. Theo D1, $\lvert W \rvert$ là hệ số đa thức. Đếm các cặp $(w, r)$ với $w \in W$, $0 \le r < N$, và phép quay của $w$ đi $r$ là một từ của rừng. Theo @prop:lgi-lukasiewicz, mỗi từ có đúng $k$ giá trị $r$ như vậy, nên có $k \lvert W \rvert$ cặp. Mỗi từ của rừng $g$ là phép quay đi $r$ của đúng một từ, phép quay của $g$ đi $N - r$, với mỗi giá trị trong $N$ giá trị của $r$. Vậy có $k \lvert W \rvert / N$ từ của rừng, và theo @prop:lgi-lukasiewicz có bấy nhiêu rừng.
:::

@fig:lgi-degrees cho thấy trường hợp các từ với các chữ $2, 1, 0, 0$. Có $4!/(1! \, 1! \, 2!) = 12$ từ chia thành ba lớp, mỗi lớp bốn phép quay, và mỗi lớp chứa một cây.

::: figure fig:lgi-degrees {fig=d2-lgi-degrees width=1.0}
12 từ với các chữ $2, 1, 0, 0$, xếp thành ba hàng, mỗi hàng bốn phép quay. Trong mỗi hàng, từ được tô màu là từ Łukasiewicz của một cây, được vẽ ở bên phải. Vậy có $\frac{1}{4} \cdot 12 = 3$ cây phẳng có một nút với hai con, một nút với một con và hai lá.
:::

## Chứng minh bằng cây

::: proof
Ta chứng minh lại @thm:lgi-lagrange-powers. Gán cho một cây phẳng $t$ trọng số $\omega(t) = \prod_v \phi_{c(v)}$, trong đó $v$ chạy qua các nút của $t$ và $c(v)$ là số con của $v$. Có hữu hạn cây phẳng có $n$ nút, nên
$$ S(x) = \sum_t \omega(t) \, x^{\lvert t \rvert} $$
là một chuỗi lũy thừa hình thức, trong đó $\lvert t \rvert$ là số nút. Một cây là một gốc có $c$ con cùng với một dãy gồm $c$ cây, và trọng số của nó là $\phi_c$ nhân với trọng số của $c$ cây đó. Vậy $S = x \sum_c \phi_c S^c = x \, \phi(S)$, và $S = T$ theo @thm:lgi-unique-solution.

Giờ $T^k$ là tổng của $\omega(t_1) \cdots \omega(t_k) \, x^{\lvert t_1 \rvert + \dots + \lvert t_k \rvert}$ trên các dãy gồm $k$ cây phẳng. Nhóm các rừng có $n$ nút theo các số $n_i$ nút có $i$ con. Các số này thỏa mãn $\sum n_i = n$ và $\sum i \, n_i = n - k$, và mỗi rừng trong nhóm có trọng số $\prod_i \phi_i^{n_i}$. Theo @thm:lgi-plane-trees-degrees,
$$ [x^n] \, T^k = \sum_{(n_i)} \frac{k}{n} \binom{n}{n_0, n_1, \dots} \prod_i \phi_i^{n_i} . $$
Mặt khác, $\phi(w)^n$ là một tích của $n$ thừa số. Một số hạng của $[w^{n-k}] \, \phi(w)^n$ chọn số hạng $\phi_i w^i$ trong $n_i$ thừa số, với $\sum n_i = n$ và $\sum i \, n_i = n - k$. Theo định lý đa thức của D1 (@thm:sel-multinomial-theorem), $[w^{n-k}] \, \phi(w)^n$ là cùng tổng đó nhưng không có thừa số $k/n$.
:::

Chứng minh đúng với mọi số $\phi_i$, và cả với các biến hình thức. Vậy @eq:lgi-powers là một đồng nhất thức đa thức theo $\phi_0, \phi_1, \dots$, và cả hai chứng minh đều cho thấy các hệ số của nó là các số nguyên không âm chia cho $n$.

## Các số Fuss-Catalan

Một [cây m-phân]{.idx}, với $m \ge 1$, là một cây phẳng trong đó mỗi nút có 0 hoặc $m$ con. Các nút có $m$ con là nút trong, và các nút còn lại là lá. Trường hợp $m = 2$ cho các cây trong đó mỗi nút có 0 hoặc 2 con, và trường hợp $m = 3$ cho các cây tam phân.

::: definition def:lgi-fuss-catalan (Số Fuss-Catalan)
Với $m \ge 1$ và $n \ge 0$, **số Fuss-Catalan** là
$$ C^{(m)}_n = \frac{1}{(m - 1) n + 1} \binom{mn}{n} . $$
:::

::: lean def:lgi-fuss-catalan
:::

Với $m = 2$, đây là các số Catalan $C_n$, và với $m = 3$, chúng là $1, 1, 3, 12, 55, 273, \dots$.

::: theorem thm:lgi-fuss-catalan (Đếm các cây m-phân) {lean="none: rests on the plane tree count"}
Số các cây $m$-phân có $n$ nút trong là $C^{(m)}_n$.
:::

::: proof
Một cây $m$-phân có $n$ nút trong thì có $mn$ cạnh, nên nó có $mn + 1$ nút và $(m - 1) n + 1$ lá. Theo @thm:lgi-plane-trees-degrees với $n_m = n$ và $n_0 = (m - 1) n + 1$, số cây là
$$ \frac{1}{mn + 1} \cdot \frac{(mn + 1)!}{n! \, \bigl((m - 1) n + 1\bigr)!} = \frac{(mn)!}{n! \, \bigl((m - 1) n + 1\bigr)!} = \frac{1}{(m - 1) n + 1} \binom{mn}{n} . $$
:::

Công thức của Lagrange cho cùng số đếm từ chuỗi. Đếm các cây $m$-phân theo số nút trong. Một cây là một lá, hoặc một nút trong với $m$ cây con, nên chuỗi của nó thỏa mãn $B = 1 + x B^m$. Chuỗi $T = B - 1$ thỏa mãn $T = x \, (1 + T)^m$, và @eq:lgi-lagrange cho
$$ [x^n] \, T = \frac{1}{n} [w^{n-1}] \, (1 + w)^{mn} = \frac{1}{n} \binom{mn}{n - 1} = C^{(m)}_n . $$
@fig:lgi-fuss-catalan cho thấy 12 cây tam phân có ba nút trong.

::: figure fig:lgi-fuss-catalan {fig=d2-lgi-fuss-catalan width=1.0}
$C^{(3)}_3 = 12$ cây tam phân có ba nút trong. Các nút trong được tô đặc, và 7 lá của mỗi cây để rỗng. Các cây được nhóm theo các cây con của gốc chứa hai nút trong còn lại. Trong ba nhóm đầu, cả hai nút nằm trong cây con trái, cây con giữa hoặc cây con phải, và trong nhóm cuối, chúng nằm trong hai cây con khác nhau. Mỗi nhóm có một màu riêng.
:::

## Một cây phẳng ngẫu nhiên đều

@prop:lgi-lukasiewicz cũng cho một cách lấy ngẫu nhiên một cây phẳng có $n$ nút, với mọi cây trong $C_{n-1}$ cây có cùng xác suất. Các từ $c_1 \cdots c_n$ với $c_i \ge 0$ và tổng $n - 1$ là các cách sắp xếp $n - 1$ sao và $n - 1$ vạch. Ở đây $c_1$ là số sao trước vạch thứ nhất, $c_i$ là số sao giữa vạch thứ $(i-1)$ và vạch thứ $i$, và $c_n$ là số sao sau vạch cuối cùng. Có $\binom{2n-2}{n-1}$ từ như vậy, và mọi phép quay của chúng là các từ cùng loại. Vì tổng $n - 1$ và độ dài $n$ không có ước chung, $n$ phép quay của một từ là các từ khác nhau. Vậy mỗi lớp phép quay có $n$ từ và đúng một cây, và một từ ngẫu nhiên đều cho một cây ngẫu nhiên đều.

::: algorithm alg:lgi-random-tree (Một cây phẳng ngẫu nhiên đều)
1. đầu vào: số nút $n \ge 1$
2. chọn ngẫu nhiên đều $n - 1$ trong $2n - 2$ vị trí cho các sao, và đặt vạch vào các vị trí còn lại
3. $c_i \leftarrow$ số sao giữa vạch thứ $(i-1)$ và vạch thứ $i$, với $i = 1, \dots, n$, trong đó vạch thứ 0 là điểm đầu và vạch thứ $n$ là điểm cuối
4. $x_j \leftarrow 1 - c_{n + 1 - j}$ với $j = 1, \dots, n$
5. $r \leftarrow$ phép quay tốt của $x$, theo @alg:invol-cycle-lemma
6. quay $x$ đi $r$, đảo ngược nó, và trả về từ có các chữ $1 - x_j$
:::

Thuật toán dùng $O(n)$ lựa chọn ngẫu nhiên và $O(n)$ bước khác. Hàm Go `RandomPlaneTree` làm theo nó với `GoodShifts` từ `examples/D2/involution`. Phép kiểm thử của nó lấy $200{,}000$ cây có năm nút và kiểm tra rằng mỗi cây trong 14 cây có tần suất cách $1/14$ không quá $0.004$.

```go file=examples/D2/lagrange/lagrange.go region=random-tree
star := make([]bool, 2*n-2)
for _, p := range r.Perm(2*n - 2)[:n-1] {
    star[p] = true
}
d := make([]int, n)
i := 0
for _, s := range star {
    if s {
        d[i]++
    } else {
        i++
    }
}
x := make([]int, n) // the steps 1 - d, read backwards
for j := range x {
    x[j] = 1 - d[n-1-j]
}
g := involution.GoodShifts(x)[0] // exactly one good rotation, as the sum is 1
w := make([]int, n)
for j := range w { // rotate x by g, then read it backwards again
    w[n-1-j] = 1 - x[(g+j)%n]
}
```

::: check chk:lgi-plane-trees
1. Viết từ Łukasiewicz của cây phẳng có gốc với hai con, con thứ nhất là một lá và con thứ hai có ba lá làm con.
2. Phép quay nào của $0\,1\,0\,0\,3$ là một từ của cây?
3. Có bao nhiêu cây phẳng có 7 nút, trong đó một nút có ba con, một nút có hai con, một nút có một con, và các nút còn lại là lá?
:::
