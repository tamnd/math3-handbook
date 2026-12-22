---
title: Hàm, tập con và từ
source: content/D1-discrete-mathematics/01-counting/04-functions-subsets-words.md
source_hash: "7589f558"
translator: agent
reviewed_by: ""
---

Một ổ khóa xe đạp có ba bánh số, mỗi bánh mang các chữ số từ 0 đến 9. Một cách đặt khóa là một danh sách ba chữ số, chẳng hạn 0 4 7, và quy tắc nhân cho $10^3 = 1000$ cách đặt. Các chữ số có thể lặp lại và thứ tự của chúng có ý nghĩa: 0 4 7 và 7 4 0 mở những ổ khóa khác nhau. Các danh sách loại này xuất hiện ở khắp nơi trong phép đếm, nên chúng được đặt một cái tên.

::: definition def:word (Từ)
Cho $A$ là một tập hữu hạn, gọi là [bảng chữ cái]{.idx}, và cho $k \ge 0$ là một số nguyên. Một **từ** độ dài $k$ trên $A$ là một danh sách $(a_1, a_2, \dots, a_k)$ các phần tử của $A$, viết là $a_1a_2 \cdots a_k$. Tập các từ này là $A^k$. Với $k = 0$ có đúng một từ, đó là [từ rỗng]{.idx}.
:::

::: lean def:word
:::

Các cách đặt khóa là các từ độ dài 3 trên $\{0, 1, \dots, 9\}$. Các [từ nhị phân]{.idx} độ dài 3 là các từ trên $\{0, 1\}$: 000, 001, 010, 011, 100, 101, 110, 111. Một chuỗi DNA là một từ trên $\{\mathrm{A}, \mathrm{C}, \mathrm{G}, \mathrm{T}\}$. Một phản ví dụ: tập $\{0, 4, 7\}$ không phải là một từ, vì nó không có thứ tự, và $\{0, 4, 7\} = \{7, 4, 0\}$.

Một từ $a_1 \cdots a_k$ cũng chính là một hàm từ $[k]$ tới $A$, cụ thể là $i \mapsto a_i$, giống như cách F1 Chương 5 hiểu một dãy. Vậy đếm các từ là một trường hợp của đếm các hàm.

## Đếm các hàm

@fig:function-arrows vẽ tất cả các hàm từ $\{1, 2\}$ tới $\{a, b, c\}$. Mỗi hàm gửi 1 tới một chỗ nào đó và gửi 2 tới một chỗ nào đó. Viết hàm dưới dạng từ $f(1)f(2)$. Chín từ $aa, ab, \dots, cc$ là tất cả các từ độ dài 2 trên $\{a, b, c\}$, và có $3 \cdot 3 = 9$ từ như thế.

::: figure fig:function-arrows {fig=d1-function-arrows width=0.95}
Chín hàm từ $\{1, 2\}$ tới $\{a, b, c\}$, mỗi hàm được gọi tên bằng từ $f(1)f(2)$ của nó. Phần tử 1 có ba chỗ để đi tới, và với mỗi chỗ đó, phần tử 2 có ba chỗ để đi tới.
:::

::: theorem thm:count-functions (Đếm các hàm)
Cho $A$ và $B$ là các tập hữu hạn với $\lvert A \rvert = m$ và $\lvert B \rvert = n$. Tập $B^A$ gồm tất cả các hàm từ $A$ tới $B$ có $n^m$ phần tử. Đặc biệt, $\lvert A^k \rvert = \lvert A \rvert^k$.
:::

::: proof
Liệt kê các phần tử của $A$ là $a_1, \dots, a_m$. Một hàm $f \colon A \to B$ cho danh sách $(f(a_1), \dots, f(a_m))$, và mỗi danh sách $(b_1, \dots, b_m)$ các phần tử của $B$ đến từ đúng một hàm, đó là hàm có $f(a_i) = b_i$. Vậy $f \mapsto (f(a_1), \dots, f(a_m))$ là một song ánh từ $B^A$ tới tập các danh sách độ dài $m$ trên $B$. Mỗi vị trí của một danh sách như thế có $n$ khả năng, bất kể các vị trí khác chứa gì, nên quy tắc nhân (@thm:product-rule) đếm được $n^m$ danh sách. @prop:cnt-same-size cho $\lvert B^A \rvert = n^m$. Các từ độ dài $k$ trên $A$ là các hàm từ $[k]$ tới $A$, nên $\lvert A^k \rvert = \lvert A \rvert^k$.
:::

::: lean thm:count-functions
:::

Định lý này giải thích ký hiệu $B^A$: số phần tử của nó là $\lvert B \rvert^{\lvert A \rvert}$. Hãy chú ý chiều: cơ số là số phần tử của tập đích. Một hàm từ một tập 3 phần tử tới một tập 4 phần tử thực hiện 3 lựa chọn, mỗi lựa chọn có 4 khả năng, nên có $4^3 = 64$ hàm như thế, trong khi có $3^4 = 81$ hàm theo chiều ngược lại.

Các trường hợp nhỏ cũng theo đúng quy tắc này. Nếu $A = \varnothing$, có đúng một hàm từ $A$ tới $B$, đó là hàm rỗng, và $n^0 = 1$. Nếu $A$ khác rỗng và $B = \varnothing$, không có hàm nào, và $0^m = 0$ với $m \ge 1$. Trường hợp $A = B = \varnothing$ có một hàm, và đó là lý do phép đếm quy ước $0^0 = 1$.

## Đếm các tập con

Mỗi tập con $S$ của một tập $A$ trả lời một câu hỏi có hay không cho mỗi phần tử: phần tử đó có thuộc $S$ không? Viết 1 cho có và 0 cho không. Với $A = [3]$, tập con $\{1, 3\}$ trở thành từ 101, và tập rỗng trở thành 000. @fig:subsets-bits liệt kê cả tám tập con của $[3]$ cùng với các từ của chúng.

::: figure fig:subsets-bits {fig=d1-subsets-bits width=0.7}
Tám tập con của $\{1, 2, 3\}$ và các từ nhị phân của chúng. Vị trí $i$ của từ là 1, một ô được tô, khi và chỉ khi $i$ thuộc tập con. Các hàng đi theo các số nhị phân từ 0 đến 7 đọc từ phải sang trái, đúng thứ tự của @alg:enumerate-subsets.
:::

Quy tắc “1 nếu thuộc $S$, 0 nếu không” là [hàm chỉ thị]{.idx} của $S$, tức là hàm $\chi_S \colon A \to \{0, 1\}$ với $\chi_S(x) = 1$ khi $x \in S$ và $\chi_S(x) = 0$ khi $x \notin S$.

::: theorem thm:count-subsets (Đếm các tập con)
Cho $A$ là một tập hữu hạn có $n$ phần tử. [[power-set|Tập lũy thừa]] $\mathcal{P}(A)$ của nó có $2^n$ phần tử.
:::

::: proof
Ánh xạ $S \mapsto \chi_S$ gửi mỗi tập con của $A$ tới một hàm từ $A$ tới $\{0, 1\}$. Nó là một song ánh. Ánh xạ ngược của nó gửi một hàm $g \colon A \to \{0, 1\}$ tới tập con $\{x \in A : g(x) = 1\}$, và hai ánh xạ triệt tiêu lẫn nhau: tập con ứng với $\chi_S$ là $S$, và hàm chỉ thị của $\{x : g(x) = 1\}$ là $g$. Theo @thm:count-functions, có $2^n$ hàm từ $A$ tới $\{0, 1\}$, nên $\lvert \mathcal{P}(A) \rvert = 2^n$ theo @prop:cnt-same-size.
:::

::: lean thm:count-subsets
:::

Các điều kiện trên tập con thường trở thành các vị trí cố định của từ. Các tập con của $[10]$ chứa 1 và không chứa 2 có các từ bắt đầu bằng 10. Tám vị trí còn lại tự do, nên có $2^8 = 256$ tập con như thế.

## Liệt kê bằng một chương trình

Chứng minh của @thm:count-subsets cũng là một phương pháp liệt kê các tập con. Duyệt qua các số từ 0 đến $2^n - 1$ và đọc mỗi số ở dạng nhị phân: bit $i$ cho biết phần tử $i + 1$ có thuộc tập con hay không.

::: algorithm alg:enumerate-subsets (Mọi tập con của $[n]$)
1. với mỗi số nguyên $\mathit{mask}$ từ 0 đến $2^n - 1$:
2. $\quad S \gets \varnothing$
3. $\quad$ với $i$ từ 0 đến $n - 1$: nếu bit $i$ của $\mathit{mask}$ bằng 1, thêm $i + 1$ vào $S$
4. $\quad$ xuất $S$
:::

::: lean alg:enumerate-subsets
:::

```go file=examples/D1/enumerate/enumerate.go region=subsets
for mask := 0; mask < 1<<n; mask++ {
    s := []int{}
    for i := 0; i < n; i++ {
        if mask&(1<<i) != 0 { // bit i stands for the element i + 1
            s = append(s, i+1)
        }
    }
    all = append(all, s)
}
```

Với các từ trên một bảng chữ cái có $m$ chữ cái, hãy hình dung một đồng hồ công-tơ-mét có $k$ bánh số. Mỗi bước xoay bánh cuối cùng đi một chữ cái. Khi một bánh vượt qua chữ cái cuối của nó, bánh đó quay về chữ cái đầu, và bánh bên trái nó tiến thêm một chữ cái. Danh sách kết thúc khi mọi bánh cùng quay về một lúc.

::: algorithm alg:cnt-enumerate-words (Mọi từ độ dài $k$)
1. đặt mỗi bánh trong $k$ bánh ở chữ cái đầu tiên
2. lặp lại:
3. $\quad$ xuất từ trên các bánh
4. $\quad$ từ phải sang, đưa mỗi bánh đang chỉ chữ cái cuối về chữ cái đầu
5. $\quad$ nếu không còn bánh nào, dừng; nếu còn, cho bánh kế tiếp tiến thêm một chữ cái
:::

::: lean alg:cnt-enumerate-words
:::

```go file=examples/D1/enumerate/enumerate.go region=words
for {
    for i, j := range idx {
        w[i] = alphabet[j]
    }
    all = append(all, string(w))
    i := k - 1
    for i >= 0 && idx[i] == m-1 {
        idx[i] = 0 // this wheel turns over to the first letter
        i--
    }
    if i < 0 {
        return all // every wheel turned over: the list is complete
    }
    idx[i]++
}
```

Các phép thử trong `examples/D1/enumerate/` kiểm tra các số đếm $2^n$ và $m^k$ cho các trường hợp nhỏ, và kiểm tra rằng không tập con nào và không từ nào xuất hiện hai lần. Một danh sách mọi tập con chỉ dùng được trong thực tế khi $n$ nhỏ: với $n = 30$ đã có hơn $10^9$ tập con, và với $n = 300$ số $2^{300}$ lớn hơn $10^{90}$. Phép đếm là cách để biết có bao nhiêu đối tượng mà không cần lập danh sách.

::: pitfall pit:cnt-direction (Cơ số và số mũ)
Số các hàm từ $A$ tới $B$ là $\lvert B \rvert^{\lvert A \rvert}$. Một phép thử nhanh phát hiện việc đổi chỗ: nếu $\lvert A \rvert = 1$, một hàm là việc chọn một phần tử của $B$, nên số đếm phải là $\lvert B \rvert$.
:::

::: pitfall pit:cnt-set-or-word (Tập và từ)
Tập con $\{1, 2\}$ và tập con $\{2, 1\}$ bằng nhau, nhưng các từ 12 và 21 thì khác nhau. Có 9 từ độ dài 2 trên $[3]$, còn có 3 tập con 2 phần tử của $[3]$. Trước khi đếm, hãy quyết định xem thứ tự và sự lặp lại có ý nghĩa hay không.
:::

::: check chk:cnt-functions
1. Có bao nhiêu hàm từ một tập 3 phần tử tới một tập 4 phần tử? Có bao nhiêu hàm theo chiều ngược lại?
2. Có bao nhiêu tập con của $[6]$ không chứa 1 và cũng không chứa 6?
3. Có bao nhiêu từ độ dài 5 trên $\{a, b, c\}$ bắt đầu và kết thúc bằng $a$?
:::
