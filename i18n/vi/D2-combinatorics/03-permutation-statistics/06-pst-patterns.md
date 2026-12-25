---
title: Mẫu
source: content/D2-combinatorics/03-permutation-statistics/06-pst-patterns.md
source_hash: "57c4d0b5"
translator: agent
reviewed_by: ""
---

Hoán vị $41532$ có các phần tử $1, 5, 3$ ở các vị trí 2, 3 và 4, theo thứ tự tương đối thấp, cao, giữa. Ta nói rằng $41532$ chứa mẫu $132$. Mục này đếm các hoán vị tránh một mẫu độ dài 3, và chứng minh rằng các hoán vị mà một ngăn xếp sắp xếp được chính là các hoán vị tránh $231$. Câu hỏi của Knuth về ngăn xếp năm 1968 đã mở ra chủ đề này.

## Chứa và tránh

::: definition def:pst-pattern (Mẫu)
Cho $p \in S_k$ và $w \in S_n$. Ta nói $w$ chứa mẫu $p$ nếu có các vị trí $i_1 < i_2 < \dots < i_k$ sao cho $w_{i_a} < w_{i_b}$ đúng khi $p_a < p_b$, với mọi $a, b \in [k]$. Ngược lại, $w$ **tránh** $p$. Ta viết $\operatorname{Av}_n(p)$ cho tập các $w \in S_n$ tránh $p$.
:::

::: lean def:pst-pattern
:::

Vậy $w$ chứa $p$ khi có $k$ phần tử của $w$ chuẩn hóa thành $p$, theo nghĩa của @ex:pst-records. Mọi $w$ đều chứa $1$, và $w$ tránh $21$ chỉ khi nó là hoán vị đồng nhất. Hàm `Contains(w, p)` của `examples/D2/permstat` kiểm tra việc chứa mẫu bằng tìm kiếm.

Ba ánh xạ của $S_n$ tác động lên các mẫu. Phép đảo ngược $w_n \cdots w_1$, phép lấy bù $(n + 1 - w_1) \cdots (n + 1 - w_n)$ và phép lấy nghịch đảo $w^{-1}$ đều đưa các lần xuất hiện của $p$ trong $w$ đến các lần xuất hiện của nghịch đảo thứ tự, phần bù hoặc nghịch đảo của $p$. Vậy, chẳng hạn, $|\operatorname{Av}_n(132)| = |\operatorname{Av}_n(231)|$, nhờ phép đảo ngược. Sáu mẫu độ dài 3 chia thành hai lớp dưới các ánh xạ này: $\{123, 321\}$ và $\{132, 231, 213, 312\}$.

## Các mẫu độ dài 3

::: theorem thm:pst-avoid-132 (Các hoán vị tránh 132) {lean="none: a Catalan decomposition of avoiders, long"}
Với mỗi $n \ge 0$, $|\operatorname{Av}_n(132)| = C_n$, số Catalan. Điều tương tự đúng với các mẫu $231$, $213$ và $312$.
:::

::: proof
Cho $w \in \operatorname{Av}_n(132)$ với $n \ge 1$, và giả sử $n$ đứng ở vị trí $k$. Viết $w = L \, n \, R$, với $L$ độ dài $k - 1$ và $R$ độ dài $n - k$. Nếu một phần tử $a$ của $L$ nhỏ hơn một phần tử $b$ của $R$, thì $a, n, b$ sẽ là một lần xuất hiện của $132$. Vậy mọi phần tử của $L$ lớn hơn mọi phần tử của $R$: $L$ dùng các giá trị $n - k + 1, \dots, n - 1$ và $R$ dùng các giá trị $1, \dots, n - k$. Cả hai đều tránh $132$.

Ngược lại, cho $L$ và $R$ tránh $132$, với $L$ trên các giá trị $n - k + 1, \dots, n - 1$ và $R$ trên $1, \dots, n - k$. Giả sử $L \, n \, R$ có một lần xuất hiện $a, c, b$ với $a < b < c$, theo thứ tự vị trí này. Chữ $a$ không phải $n$, vì $a < c$. Nếu $a$ nằm trong $L$, thì $b > a$ không thể nằm trong $R$, và $b \ne n$ vì $b < c$. Vậy $b$ nằm trong $L$, và $c$, đứng giữa $a$ và $b$, cũng nằm trong $L$. Nếu $a$ nằm trong $R$, cả ba đều nằm trong $R$. Cả hai trường hợp đều mâu thuẫn với cách chọn $L$ và $R$. Vậy $w = L \, n \, R$ tránh $132$.

Vậy các hoán vị tránh $132$ có $n$ ở vị trí $k$ tương ứng với các cặp hoán vị tránh mẫu có độ dài $k - 1$ và $n - k$, và
$$ |\operatorname{Av}_n(132)| = \sum_{k=1}^{n} |\operatorname{Av}_{k-1}(132)| \; |\operatorname{Av}_{n-k}(132)| , $$
với $|\operatorname{Av}_0(132)| = 1$. Đây là hệ thức truy hồi @eq:gf-catalan-rule của các số Catalan, với cùng giá trị ban đầu, nên $|\operatorname{Av}_n(132)| = C_n$. Phép đảo ngược, phép lấy bù và phép lấy nghịch đảo đưa $132$ đến $231$, $312$ và $132$, và đảo ngược của $312$ là $213$.
:::

Chứng minh cho một song ánh với các đường Dyck của Chương 1 (@def:invol-dyck-path). Gửi hoán vị rỗng đến đường rỗng, và $w = L \, n \, R$ đến đường $U \, D(L) \, D \, D(R)$, trong đó $D(L)$ là đường của $L$ sau khi chuẩn hóa. Mỗi đường Dyck có độ dài dương tách theo đúng một cách thành $U P D Q$ tại lần đầu tiên nó trở về trục, nên ánh xạ này là một song ánh từ $\operatorname{Av}_n(132)$ đến các đường Dyck độ dài $2n$.

Lớp $\{123, 321\}$ cũng cho các số Catalan, nhưng chứng minh cần một ý khác. Simion và Schmidt tìm ra một song ánh từ $\operatorname{Av}_n(123)$ đến $\operatorname{Av}_n(132)$ giữ nguyên giá trị và vị trí của các cực tiểu từ trái sang phải, tức các phần tử nhỏ hơn mọi phần tử đứng trước chúng [@simion1985]. @exr:pst-simion-schmidt yêu cầu bạn dựng song ánh đó. Vậy cả sáu mẫu độ dài 3 đều có $C_n$ hoán vị tránh chúng. Phép thử `TestPatterns` kiểm tra điều này với $n \le 8$.

## Sắp xếp bằng ngăn xếp

Một [ngăn xếp]{.idx} giữ các chữ chồng lên nhau. Ta có thể đẩy một chữ lên đỉnh, và lấy ra chữ ở đỉnh. Để sắp xếp bằng một ngăn xếp, đọc $w$ từ trái sang phải. Trước khi đẩy mỗi chữ, lấy ra đầu ra mọi chữ ở đỉnh nhỏ hơn nó. Cuối cùng, lấy ra tất cả các chữ còn lại.

::: algorithm alg:pst-stack-sort (Sắp xếp bằng ngăn xếp)
1. đầu vào: một hoán vị $w = w_1 \cdots w_n$
2. với $i = 1, 2, \dots, n$:
3. | khi ngăn xếp chưa rỗng và đỉnh của nó nhỏ hơn $w_i$: lấy đỉnh ra đầu ra
4. | đẩy $w_i$ vào
5. lấy mọi chữ của ngăn xếp ra đầu ra
:::

```go file=examples/D2/permstat/pattern.go region=stacksort
for _, x := range w {
    for len(stack) > 0 && stack[len(stack)-1] < x { // pop the smaller tops
        out = append(out, stack[len(stack)-1])
        stack = stack[:len(stack)-1]
    }
    stack = append(stack, x)
}
for len(stack) > 0 {
    out = append(out, stack[len(stack)-1])
    stack = stack[:len(stack)-1]
}
```

Các chữ trên ngăn xếp luôn tăng từ đỉnh xuống, vì một chữ chỉ được đẩy vào sau khi mọi chữ nhỏ hơn ở đỉnh đã ra hết. @fig:pst-stack-sort chạy thuật toán trên $231$ và $312$.

::: figure fig:pst-stack-sort {fig=d2-pst-stack-sort width=1.0}
Một lượt qua ngăn xếp. Mỗi hình cho thấy đầu ra ở bên trái, ngăn xếp, và các chữ chưa đọc ở bên phải. Trên: $231$ cho $213$, với chữ 1 ra quá muộn, được tô màu. Dưới: $312$ cho $123$.
:::

::: definition def:pst-stack-sortable (Hoán vị sắp được bằng ngăn xếp)
Một hoán vị $w$ là **sắp được bằng ngăn xếp** nếu @alg:pst-stack-sort cho ra $1 2 \cdots n$.
:::

::: lean def:pst-stack-sortable
:::

::: theorem thm:pst-stack-sortable (Định lý Knuth về ngăn xếp) {lean="none: rests on the stack algorithm and on thm:pst-avoid-132"}
Một hoán vị sắp được bằng ngăn xếp khi và chỉ khi nó tránh $231$. Vậy có $C_n$ hoán vị của $[n]$ sắp được bằng ngăn xếp.
:::

::: proof
Giả sử $w$ chứa $231$, với các phần tử $b, c, a$ theo thứ tự vị trí này và $a < b < c$. Đầu ra chỉ được sắp xếp nếu $a$ ra trước $b$. Khi $c$ đến, $a$ chưa đến, nên $b$ hoặc đã ra hoặc đang ở trên ngăn xếp. Nếu $b$ ở trên ngăn xếp, các chữ phía trên nó đều nhỏ hơn $b$, nên $c$ lấy chúng ra rồi lấy $b$ ra. Trong cả hai trường hợp $b$ ra trước khi $a$ đến, và đầu ra không được sắp xếp.

Giả sử đầu ra không được sắp xếp. Khi đó có một $b$ ra trước một $a < b$ nào đó. Nếu $a$ ở trên ngăn xếp khi $b$ ra, thì theo thứ tự của ngăn xếp, $a$ nằm trên $b$ và sẽ ra trước. Nếu $a$ đã ra rồi, nó ra trước $b$. Vậy $a$ chưa đến khi $b$ ra. Khi đó $b$ không ra ở bước cuối, nên nó bị lấy ra khi một chữ $c > b$ đến. Các phần tử $b, c, a$ tạo thành một lần xuất hiện của $231$.

Phép đếm suy ra từ @thm:pst-avoid-132 cho $231$.
:::

Knuth đặt câu hỏi này cho ngăn xếp và hàng đợi năm 1968 [@knuth1968, Section 2.2.1]. Phép thử `TestPatterns` kiểm tra định lý với $n \le 8$.

## Tốc độ tăng

Với một mẫu độ dài 3, số hoán vị tránh nó tăng như $4^n$, vì $C_n \le 4^n$. Với các mẫu dài hơn, công thức đếm chính xác rất hiếm. Bóna đếm các hoán vị tránh $1342$, số này tăng như $8^n$ [@bona1997], và số hoán vị tránh $1234$ tăng như $9^n$. Với $1324$ chưa có công thức nào được biết. Stanley và Wilf phỏng đoán rằng mọi mẫu chỉ có không quá số mũ hoán vị tránh nó, và Marcus và Tardos chứng minh điều đó năm 2004.

::: theorem thm:pst-marcus-tardos (Định lý Marcus-Tardos) {lean="none: the Füredi-Hajnal argument, long"}
Với mỗi mẫu $p$ có một hằng số $c_p$ sao cho $|\operatorname{Av}_n(p)| \le c_p^{\,n}$ với mọi $n$.
:::

Ta không chứng minh định lý này. Chứng minh chuyển câu hỏi thành một câu hỏi về ma trận 0-1: một ma trận tránh ma trận hoán vị của $p$ có không quá một hằng số nhân $n$ số 1 [@marcus2004]. So sánh với $|S_n| = n!$, tăng nhanh hơn mọi $c^n$. Vậy các hoán vị tránh một mẫu bất kỳ chiếm một phần tiến về 0 của $S_n$.

::: check chk:pst-patterns
1. $w = 41532$ có chứa $231$ không? Nó có chứa $123$ không?
2. Chạy @alg:pst-stack-sort trên $w = 4213$ và trên $w = 2341$. Hoán vị nào sắp được bằng ngăn xếp?
:::
