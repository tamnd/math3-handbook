---
title: Nghịch thế và mã Lehmer
source: content/D2-combinatorics/03-permutation-statistics/02-pst-inversions.md
source_hash: "bb26a9df"
translator: agent
reviewed_by: ""
---

Một nghịch thế là một cặp phần tử đứng sai thứ tự. A1 định nghĩa dấu của một hoán vị bằng tính chẵn lẻ của số nghịch thế, và D1 đếm chúng để đo công việc của sắp xếp chèn. Mục này tìm phân phối của chúng. Một mã có một chữ số cho mỗi vị trí biến phép đếm thành một tích, và tích đó là đa thức sinh.

## Nghịch thế

::: definition def:pst-inversion (Nghịch thế)
Một **nghịch thế** của một hoán vị $w = w_1 \cdots w_n$ là một cặp vị trí $(i, j)$ với $i < j$ và $w_i > w_j$. Ta viết $\operatorname{inv}(w)$ cho số nghịch thế của $w$.
:::

::: lean def:pst-inversion
:::

Hoán vị đồng nhất không có nghịch thế nào. Hoán vị $n (n - 1) \cdots 1$ có cả $\binom{n}{2}$ cặp là nghịch thế, và nó là hoán vị duy nhất có nhiều đến thế. @fig:pst-inversion-diagram cho thấy hai hình ảnh về các nghịch thế của $w = 35142$. Trong đồ thị điểm của $w$, mỗi nghịch thế là một cặp chấm với chấm bên trái cao hơn. Trong các sợi dây từ vị trí đến giá trị, mỗi nghịch thế là một chỗ cắt nhau, như trong A1 (@def:permutation-sign).

::: figure fig:pst-inversion-diagram {fig=d2-pst-inversion-diagram width=1.0}
Sáu nghịch thế của $w = 35142$, được tô màu. Trái: các chấm $(i, w_i)$; mỗi nghịch thế là một đoạn đi xuống từ trái sang phải. Phải: sợi dây từ vị trí $i$ đến giá trị $w_i$; hai sợi dây cắt nhau đúng khi các vị trí của chúng tạo thành một nghịch thế.
:::

A1 định nghĩa $\operatorname{sgn} w = (-1)^{\operatorname{inv}(w)}$. Chương 8 của D1 viết $w$ thành một tích các chu trình. Mệnh đề sau nối hai cách nhìn này.

::: proposition prop:pst-sign-inversions (Dấu qua nghịch thế và qua chu trình)
Với mỗi $w \in S_n$,
$$ \operatorname{sgn} w = (-1)^{\operatorname{inv}(w)} = (-1)^{n - \operatorname{cyc}(w)} . $$ {#eq:pst-sign}
:::

::: proof
Đẳng thức thứ nhất là định nghĩa của A1. Với đẳng thức thứ hai, gọi $w'$ là $w$ với các phần tử ở vị trí $a$ và $b$ được đổi chỗ, nên $w' = w \circ (a \; b)$. Theo @lem:sign-exchange, $(-1)^{\operatorname{inv}(w')} = -(-1)^{\operatorname{inv}(w)}$. Ta chứng minh rằng $\operatorname{cyc}(w') = \operatorname{cyc}(w) \pm 1$.

Nếu $a$ và $b$ nằm trong cùng một chu trình của $w$, viết nó là $(a \; x_1 \cdots x_r \; b \; y_1 \cdots y_s)$. Khi đó $w'(a) = w(b) = y_1$ và $w'(b) = w(a) = x_1$, và $w'$ trùng với $w$ ở những chỗ khác. Vậy $w'$ có hai chu trình $(a \; y_1 \cdots y_s)$ và $(b \; x_1 \cdots x_r)$ thay cho một. Nếu $a$ và $b$ nằm trong hai chu trình khác nhau, cùng phép tính đó đọc ngược lại gộp chúng thành một chu trình. Trong cả hai trường hợp $(-1)^{n - \operatorname{cyc}}$ đổi dấu.

Mọi $w$ đều nhận được từ hoán vị đồng nhất bằng các phép đổi chỗ hai phần tử, chẳng hạn bằng một phép sắp xếp. Cả hai vế của đẳng thức thứ hai đều bằng 1 tại hoán vị đồng nhất, và cả hai đều đổi dấu sau mỗi phép đổi chỗ. Vậy chúng bằng nhau với mọi $w$.
:::

::: lean prop:pst-sign-inversions
:::

Mệnh đề nói rằng dấu của $w$ là tính chẵn lẻ của $n$ trừ số chu trình, nên một chu trình độ dài $\ell$ đóng góp $(-1)^{\ell - 1}$. Với $w = 35142$ các chu trình là $(1 \; 3)(2 \; 5)(4)$, và $5 - 3 = 2$ cùng $\operatorname{inv}(w) = 6$ đều chẵn.

## Mã Lehmer

::: definition def:pst-lehmer-code (Mã Lehmer)
**Mã Lehmer** của $w \in S_n$ là dãy $L(w) = (c_1, \dots, c_n)$ trong đó $c_i$ là số vị trí $j > i$ với $w_j < w_i$.
:::

::: lean def:pst-lehmer-code
:::

Vậy $c_i$ đếm các nghịch thế có đầu trái tại vị trí $i$, và
$$ \operatorname{inv}(w) = c_1 + c_2 + \dots + c_n . $$ {#eq:pst-inv-code}
Có $n - i$ vị trí sau $i$, nên $0 \le c_i \le n - i$. Với $w = 35142$ mã là $(2, 3, 0, 1, 0)$: sau số 3 là các phần tử nhỏ hơn 1 và 2, sau số 5 là 1, 4 và 2, và cứ thế.

::: proposition prop:pst-lehmer-bijection (Mã Lehmer là một song ánh) {lean="none: no Lehmer code in Mathlib; injectivity is a long proof"}
Ánh xạ $w \mapsto L(w)$ là một song ánh từ $S_n$ đến tập các dãy số nguyên $(c_1, \dots, c_n)$ với $0 \le c_i \le n - i$.
:::

::: proof
Cả hai tập đều có $n!$ phần tử, vì có $n - i + 1$ cách chọn $c_i$. Vậy chỉ cần khôi phục $w$ từ $c = L(w)$. Các phần tử $w_i, w_{i+1}, \dots, w_n$ là các giá trị chưa được $w_1, \dots, w_{i-1}$ dùng. Trong số đó, đúng $c_i$ giá trị nhỏ hơn $w_i$, cụ thể là những giá trị đứng sau vị trí $i$. Vậy $w_i$ là giá trị có đúng $c_i$ giá trị chưa dùng nhỏ hơn nó, và $c$ xác định $w_1$, rồi $w_2$, và cứ thế.
:::

Chứng minh này là một thuật toán. @fig:pst-lehmer chạy nó trên $c = (2, 3, 0, 1, 0)$.

::: algorithm alg:pst-lehmer (Một hoán vị từ mã Lehmer của nó)
1. đầu vào: một dãy $(c_1, \dots, c_n)$ với $0 \le c_i \le n - i$
2. $F \leftarrow (1, 2, \dots, n)$, các giá trị còn trống theo thứ tự tăng
3. với $i = 1, 2, \dots, n$:
4. | $w_i \leftarrow$ phần tử của $F$ ở vị trí $c_i + 1$
5. | bỏ $w_i$ khỏi $F$
6. trả về $w_1 \cdots w_n$
:::

```go file=examples/D2/permstat/permstat.go region=lehmer
free := make([]int, n) // the values not used yet, in increasing order
for i := range free {
    free[i] = i + 1
}
w := make([]int, n)
for i, ci := range c {
    w[i] = free[ci] // the value with ci smaller free values
    free = append(free[:ci], free[ci+1:]...)
}
```

::: figure fig:pst-lehmer {fig=d2-pst-lehmer width=0.95}
Giải mã mã Lehmer $(2, 3, 0, 1, 0)$. Hàng $i$ cho thấy các giá trị còn trống; ô được tô màu có $c_i$ giá trị còn trống ở bên trái nó và trở thành $w_i$. Kết quả là $w = 35142$.
:::

Mã này cũng giữ thứ tự. Nếu $w$ đứng trước $v$ theo thứ tự từ điển, thì $L(w)$ đứng trước $L(v)$. Thật vậy, vị trí đầu tiên mà $w$ và $v$ khác nhau cũng là vị trí đầu tiên mà mã của chúng khác nhau, và phần tử nhỏ hơn ở đó có ít giá trị còn trống nhỏ hơn nó hơn. Vậy thứ hạng của $w$ trong danh sách theo thứ tự từ điển của $S_n$, đếm từ 0, là
$$ c_1 (n - 1)! + c_2 (n - 2)! + \dots + c_{n-1} 1! , $$
tức là viết thứ hạng trong [hệ đếm giai thừa]{.idx}. Phép thử `TestLehmer` kiểm tra song ánh, @eq:pst-inv-code và thứ tự với $n \le 7$.

## Đa thức sinh

::: theorem thm:pst-inversion-gf (Đa thức nghịch thế) {lean="none: needs the insertion bijection on `Perm (Fin n)`"}
Với mỗi $n \ge 1$,
$$ \sum_{w \in S_n} q^{\operatorname{inv}(w)} = (1)(1 + q)(1 + q + q^2) \cdots (1 + q + \dots + q^{n-1}) . $$ {#eq:pst-inversion-gf}
:::

::: proof
Theo @eq:pst-inv-code và @prop:pst-lehmer-bijection,
$$ \sum_{w \in S_n} q^{\operatorname{inv}(w)} = \sum_{c_1 = 0}^{n-1} \sum_{c_2 = 0}^{n-2} \cdots \sum_{c_n = 0}^{0} q^{c_1 + c_2 + \dots + c_n} = \prod_{i=1}^{n} \bigl(1 + q + \dots + q^{n-i}\bigr) . $$
Thừa số ứng với $i$ có $n - i + 1$ số hạng. Đọc từ $i = n$ xuống $i = 1$, các thừa số là các thừa số của @eq:pst-inversion-gf.
:::

Với $n = 4$ tích là $(1 + q)(1 + q + q^2)(1 + q + q^2 + q^3) = 1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$, tức kích thước các hàng của @fig:pst-opening. Đa thức này đối xứng: các hệ số của $q^k$ và $q^{\binom{n}{2} - k}$ bằng nhau. Ánh xạ $w \mapsto w_n \cdots w_1$ cho thấy điều này, vì nó biến mỗi cặp đúng thứ tự thành một cặp sai thứ tự. Phép thử `TestInversionAndMajor` so sánh tích với phép đếm trên $S_n$ với $n \le 9$.

## Sắp xếp nổi bọt

[Sắp xếp nổi bọt]{.idx} đi qua danh sách hết lần này đến lần khác và đổi chỗ hai phần tử kề nhau mỗi khi chúng sai thứ tự. @fig:pst-bubble-sort cho thấy nó chạy trên $4132$.

```go file=examples/D2/permstat/permstat.go region=bubble
for pass := len(a) - 1; pass > 0; pass-- {
    for i := 0; i < pass; i++ {
        if a[i] > a[i+1] { // an inversion of neighbours
            a[i], a[i+1] = a[i+1], a[i]
            swaps++
        }
    }
}
```

::: figure fig:pst-bubble-sort {fig=d2-pst-bubble-sort width=1.0}
Sắp xếp nổi bọt trên $4132$, vẽ thành các cột có chiều cao $w_i$. Các cột được tô màu là các cột đổi chỗ tiếp theo. Mỗi phép đổi chỗ bỏ đi một nghịch thế, nên có $\operatorname{inv}(4132) = 4$ phép đổi chỗ.
:::

Một phép đổi chỗ hai phần tử kề nhau $w_i > w_{i+1}$ bỏ đi nghịch thế $(i, i + 1)$ và không thay đổi cặp nào khác, như trong chứng minh của @lem:sign-exchange. Vậy sắp xếp nổi bọt thực hiện đúng $\operatorname{inv}(w)$ phép đổi chỗ, bằng số lần dịch chuyển của sắp xếp chèn trong @prop:asy-insertion-cost. Không phương pháp nào chỉ đổi chỗ các phần tử kề nhau có thể làm tốt hơn, vì mỗi phép đổi chỗ như vậy thay đổi $\operatorname{inv}$ đúng 1. Vậy $\operatorname{inv}(w)$ là số ít nhất các phép đổi chỗ hai phần tử kề nhau để sắp xếp $w$. Theo ngôn ngữ nhóm, đó là độ dài của $w$ khi viết thành tích các phép chuyển vị $(i \; i + 1)$.

::: check chk:pst-inversions
1. Tìm mã Lehmer của $w = 2413$ và kiểm tra @eq:pst-inv-code.
2. Hoán vị nào của $[5]$ có mã Lehmer $(4, 0, 2, 0, 0)$? Nó có bao nhiêu nghịch thế?
3. Kiểm tra @eq:pst-sign với $w = 2413$: đếm các chu trình của nó.
:::
