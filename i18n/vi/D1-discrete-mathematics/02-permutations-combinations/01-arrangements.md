---
title: Chỉnh hợp
source: content/D1-discrete-mathematics/02-permutations-combinations/01-arrangements.md
source_hash: "b5d0bff0"
translator: agent
reviewed_by: ""
---

Một cách sắp xếp đặt một số đối tượng thành một hàng, và hai hàng gồm cùng các đối tượng nhưng theo thứ tự khác nhau được tính là khác nhau. Bục trao giải ở phần mở đầu là một cách sắp xếp 3 vận động viên trong số 8 người. Mục này đếm các cách sắp xếp bằng quy tắc nhân của Chương 1, và đưa ra một chương trình liệt kê chúng.

## Hoán vị và giai thừa giảm

::: definition def:permutation (Hoán vị)
Cho $A$ là một tập hữu hạn. Một **hoán vị** của $A$ là một song ánh từ $A$ tới $A$. Với $A = [n]$, ta viết hoán vị $\sigma$ dưới dạng từ $\sigma(1)\sigma(2)\cdots\sigma(n)$, từ này chứa mỗi phần tử của $[n]$ đúng một lần. Tổng quát hơn, với $0 \le k \le \lvert A \rvert$, một [chỉnh hợp]{.idx} chập $k$ của $A$ là một từ độ dài $k$ trên $A$ có $k$ chữ cái đôi một khác nhau.
:::

::: lean def:permutation
:::

Các hoán vị của $[3]$ là sáu từ 123, 132, 213, 231, 312 và 321, chính là các lá của @fig:permutations-tree khi thay $a, b, c$ bằng $1, 2, 3$. Từ 121 là một từ độ dài 3 trên $[3]$ nhưng không phải là một hoán vị: chữ cái 1 xuất hiện hai lần và chữ cái 3 không xuất hiện lần nào. Một chỉnh hợp chập $k$ cũng chính là một đơn ánh từ $[k]$ tới $A$, nhờ song ánh giữa các từ và các hàm ở Chương 1.

::: definition def:falling-factorial (Giai thừa giảm)
Với các số nguyên $n$ và $k \ge 0$, **giai thừa giảm** là
$$ n^{\underline{k}} = n (n - 1) (n - 2) \cdots (n - k + 1) , $$
tích của $k$ thừa số bắt đầu từ $n$ và giảm dần mỗi lần 1 đơn vị. Với $k = 0$, tích là tích rỗng và $n^{\underline{0}} = 1$.
:::

::: lean def:falling-factorial
:::

Chẳng hạn, $8^{\underline{3}} = 8 \cdot 7 \cdot 6 = 336$, $5^{\underline{5}} = 120$ và $3^{\underline{5}} = 3 \cdot 2 \cdot 1 \cdot 0 \cdot (-1) = 0$. Tổng quát, $n^{\underline{n}} = n!$, và $n^{\underline{k}} = 0$ khi $0 \le n < k$, vì khi đó một trong các thừa số bằng 0. Ký hiệu có gạch dưới số mũ lấy từ [@graham1994]; các sách khác viết $(n)_k$ hoặc $P(n, k)$.

::: theorem thm:count-injections (Đếm các đơn ánh)
Cho $A$ và $B$ là các tập hữu hạn với $\lvert A \rvert = k$ và $\lvert B \rvert = n$. Số đơn ánh từ $A$ tới $B$ là $n^{\underline{k}}$. Đặc biệt, $B$ có $n^{\underline{k}}$ chỉnh hợp chập $k$.
:::

::: proof
Liệt kê các phần tử của $A$ là $a_1, \dots, a_k$. Như trong chứng minh của @thm:count-functions, một hàm $f$ là danh sách $(f(a_1), \dots, f(a_k))$, và $f$ là đơn ánh khi và chỉ khi các phần tử của danh sách đôi một khác nhau. Ta chọn các phần tử từ trái sang phải. Sau $i - 1$ phần tử khác nhau, phần tử $f(a_i)$ có thể là bất kỳ phần tử nào của $B$ trừ $i - 1$ phần tử đó, nên nó có $n - (i - 1)$ lựa chọn, bất kể các phần tử trước là gì. Nếu $k \le n$, mọi số này đều ít nhất bằng 1, và quy tắc nhân (@thm:product-rule) cho $n (n - 1) \cdots (n - k + 1) = n^{\underline{k}}$ danh sách. Nếu $k > n$, bước thứ $n + 1$ không có lựa chọn nào, và số đếm là 0, cũng bằng $n^{\underline{k}}$.
:::

::: lean thm:count-injections
:::

Trường hợp $k > n$ nói rằng không có đơn ánh nào từ một tập hữu hạn lớn hơn tới một tập nhỏ hơn. Đây là nguyên lý chuồng bồ câu, chủ đề của Chương 4, ở đây xuất hiện dưới dạng một số đếm bằng không.

::: theorem thm:count-permutations (Đếm các hoán vị)
Một tập hữu hạn có $n$ phần tử có đúng $n!$ hoán vị.
:::

::: proof
Đặt $\lvert A \rvert = n$. Một song ánh từ $A$ tới $A$ là một đơn ánh, nên theo @thm:count-injections có nhiều nhất $n^{\underline{n}} = n!$ song ánh như thế. Ngược lại, cho $f \colon A \to A$ là một đơn ánh. Khi đó $f$ là một song ánh từ $A$ lên ảnh $f(A)$ của nó, nên $\lvert f(A) \rvert = n$ theo @prop:cnt-same-size. Các tập $f(A)$ và $A \setminus f(A)$ rời nhau và có hợp là $A$, nên quy tắc cộng cho $\lvert A \setminus f(A) \rvert = n - n = 0$. Do đó $f(A) = A$, và $f$ là toàn ánh. Vậy các hoán vị của $A$ chính là các đơn ánh từ $A$ tới $A$, và có $n!$ hoán vị.
:::

::: lean thm:count-permutations
:::

::: example ex:sel-podium (Bục trao giải và cách xếp hàng)
Bục trao giải ở phần mở đầu là một đơn ánh từ tập {vàng, bạc, đồng} tới 8 vận động viên, nên có $8^{\underline{3}} = 336$ bục trao giải. Nếu không có ai về đích cùng lúc, các vận động viên có thể về đích theo $8! = 40\,320$ thứ tự. Một cách xếp hàng 5 em nhỏ để chụp ảnh là một hoán vị của 5 em, nên có $5! = 120$ cách xếp hàng.
:::

::: example ex:sel-distinct-letters (Từ có các chữ cái khác nhau)
Từ MATHS có 5 chữ cái khác nhau, nên nó có $5! = 120$ từ đảo chữ, kể cả chính nó. Số từ độ dài 3 trên 26 chữ cái có ba chữ cái khác nhau là $26^{\underline{3}} = 15\,600$, chính là số đếm của @ex:cnt-plates khi bỏ đi các chữ số.
:::

Các số $n!$ tăng rất nhanh: $10! = 3\,628\,800$, còn $20!$ xấp xỉ $2.4 \cdot 10^{18}$. Một chương trình thử mọi thứ tự của 20 đối tượng, với tốc độ một tỷ thứ tự mỗi giây, sẽ chạy khoảng 77 năm. Một phép đếm cho ta biết trước liệu việc tìm kiếm qua mọi trường hợp có khả thi hay không.

::: pitfall pit:sel-repetition (Có lặp hay không lặp)
“Từ độ dài $k$ trên $n$ chữ cái” và “chỉnh hợp chập $k$ của $n$” nghe giống nhau nhưng khác nhau. Trường hợp thứ nhất cho phép chữ cái lặp lại, và số đếm là $n^k$. Trường hợp thứ hai không cho phép, và số đếm là $n^{\underline{k}}$. Với $n = 26$ và $k = 3$, hai số đếm là 17 576 và 15 600. Trước khi nhân, hãy hỏi xem một lựa chọn đã dùng một lần có được dùng lại hay không.
:::

## Liệt kê các hoán vị

Thứ tự từ điển so sánh hai từ như cách một cuốn từ điển làm: tại vị trí đầu tiên mà hai từ khác nhau, từ có chữ cái nhỏ hơn đứng trước. Các lá của @fig:permutations-tree xếp theo thứ tự này. Để liệt kê mọi hoán vị của $[n]$ theo thứ tự này, bắt đầu từ $12 \cdots n$ và đi từ mỗi hoán vị tới hoán vị kế tiếp theo quy tắc dưới đây.

::: algorithm alg:next-permutation (Hoán vị kế tiếp theo thứ tự từ điển)
Đầu vào: một hoán vị $a_1 a_2 \cdots a_n$.

1. Tìm $i$ lớn nhất sao cho $a_i < a_{i+1}$. Nếu không có chỉ số nào như thế, hoán vị là $n \cdots 21$, hoán vị cuối cùng: dừng.
2. Tìm $j$ lớn nhất sao cho $a_j > a_i$.
3. Đổi chỗ $a_i$ và $a_j$.
4. Đảo ngược thứ tự của $a_{i+1}, \dots, a_n$.
:::

::: lean alg:next-permutation
:::

Với 2431, bước 1 tìm được $i = 1$, vì $2 < 4$ và đuôi 431 giảm. Bước 2 tìm được $a_3 = 3$, phần tử cuối cùng lớn hơn 2. Phép đổi chỗ cho 3421, và việc đảo ngược đuôi cho 3124. Không có hoán vị nào nằm giữa 2431 và 3124 theo thứ tự từ điển: các hoán vị bắt đầu bằng 2 kết thúc ở 2431, hoán vị lớn nhất trong số đó, và 3124 là hoán vị nhỏ nhất bắt đầu bằng 3.

Lập luận của ví dụ này cho thấy quy tắc đúng với mọi hoán vị. Đuôi $a_{i+1} \cdots a_n$ giảm, nên nó là cách sắp xếp lớn nhất của các chữ cái của nó, và phần đầu $a_1 \cdots a_i$ buộc phải thay đổi. Thay đổi nhỏ nhất là đặt vào vị trí $i$ chữ cái lớn hơn kế tiếp lấy từ đuôi, rồi xếp phần còn lại theo thứ tự tăng dần, cách sắp xếp nhỏ nhất. Đổi chỗ $a_i$ với $a_j$ giữ cho đuôi vẫn giảm, nên đảo ngược nó sẽ làm nó tăng.

```go file=examples/D1/permutations/permutations.go region=next
n := len(a)
i := n - 2
for i >= 0 && a[i] >= a[i+1] { // find the last ascent a[i] < a[i+1]
    i--
}
if i < 0 {
    return false // a is decreasing: the last permutation
}
j := n - 1
for a[j] <= a[i] { // the rightmost entry larger than a[i]
    j--
}
a[i], a[j] = a[j], a[i]
for l, r := i+1, n-1; l < r; l, r = l+1, r-1 { // reverse the tail
    a[l], a[r] = a[r], a[l]
}
return true
```

Các phép thử của `examples/D1/permutations` kiểm tra rằng với mỗi $n \le 7$, danh sách có $n!$ phần tử, đôi một khác nhau và xếp theo thứ tự tăng. Cùng gói đó có phương pháp Heap [@heap1963], liệt kê các hoán vị sao cho mỗi hoán vị nhận được từ hoán vị trước nó bằng một phép đổi chỗ duy nhất hai phần tử. Gói này cũng liệt kê các tập con $k$ phần tử của $[n]$ theo thứ tự từ điển. [@knuth2011, Section 7.2.1.2] nghiên cứu các phương pháp này và nhiều phương pháp khác.

::: check chk:sel-arrangements
1. Một câu lạc bộ có 10 thành viên có bao nhiêu cách chọn một chủ tịch và một thư ký, biết rằng hai người này phải khác nhau?
2. Tính $6^{\underline{3}}$ và $7!/4!$. Mỗi số đếm cái gì?
3. Hoán vị nào đứng ngay sau 1432 theo thứ tự từ điển?
:::
