---
title: "Tính các tập thuần nhất"
source: content/F9-forcing/10-measurable-cardinals/09-msbl-computing.md
source_hash: "fabd1879"
translator: agent
reviewed_by: ""
---

Không có bản số đo được nào trong một máy tính. Nhưng chứng minh của @thm:msbl-rowbottom là một danh sách các bước, và ta có thể làm theo các bước đó trên một tập hữu hạn nếu ta thay siêu lọc bằng phép đếm. Các chương trình nằm trong `examples/F9/measurable`.

## Đếm thay cho siêu lọc

Cho $F$ là một phép tô màu các cặp của một tập hữu hạn các số. Với một điểm $a$, siêu lọc đã chọn một tập lớn $H_a$ các điểm lớn hơn $a$ mà các cặp của $a$ với chúng có cùng một màu. Trong một tập hữu hạn, ta lấy màu xuất hiện nhiều nhất, và chỉ đi tiếp với các điểm có màu này. Cuối cùng ta lại lấy màu xuất hiện nhiều nhất, lần này là trong các điểm $a$. Đối với các bộ ba, mỗi điểm $a$ cho một phép tô màu các cặp, và thuật toán gọi chính nó.

::: algorithm alg:msbl-homogeneous (Tìm một tập thuần nhất)
Đầu vào: một phép tô màu $F$ các tập con $k$ phần tử của một tập hữu hạn $S$ các số, với $r$ màu. Đầu ra: một tập thuần nhất $H \subseteq S$.

1. Nếu $k = 1$, trả về các điểm có màu xuất hiện nhiều nhất.
2. Nếu $k > 1$, bắt đầu với $R = S$, và lặp lại các bước sau cho đến khi $R$ rỗng:
   1. gọi $a$ là phần tử nhỏ nhất của $R$, và đặt $F_a(x) = F(\{a\} \cup x)$;
   2. dùng chính thuật toán này cho $F_a$ và các điểm của $R$ lớn hơn $a$, và gọi $H_a$ là kết quả;
   3. nếu $H_a$ có ít nhất $k - 1$ điểm, ghi cho $a$ màu của $F_a$ trên $H_a$, và nếu không, gọi $a$ là *tự do*;
   4. thay $R$ bằng $H_a$.
3. Trả về các điểm $a$ có màu xuất hiện nhiều nhất, cùng với mọi điểm tự do.
:::

```go file=examples/F9/measurable/homogeneous.go region=steps
var taken, colors []int
for rest := points; len(rest) > 0; {
    a := rest[0]
    slice := func(x []int) int { return f(append([]int{a}, x...)) }
    rest = Homogeneous(k-1, r, rest[1:], slice) // the set H_a
    c := free
    if len(rest) >= k-1 {
        c = slice(rest[:k-1])
    }
    taken, colors = append(taken, a), append(colors, c)
}
return largestClass(r, taken, colors)
```

::: example ex:msbl-primes (Các tổng và các số nguyên tố)
Lấy các số từ $0$ đến $9$. Tô cặp $\{a, b\}$ màu *đỏ* nếu $a + b$ là số nguyên tố, và màu *xanh* nếu không. Với $a = 0$, các số $2, 3, 5, 7$ cho màu đỏ và các số $1, 4, 6, 8, 9$ cho màu xanh. Vậy $H_0 = \{1, 4, 6, 8, 9\}$. Với $a = 1$, các số $4$ và $6$ cho màu đỏ, còn $8$ và $9$ cho màu xanh. Trong trường hợp bằng nhau, ta chọn màu xanh, và $H_1 = \{8, 9\}$. Với $a = 8$, chỉ còn lại $9$, và $8 + 9 = 17$ là màu đỏ. Điểm cuối cùng $9$ là tự do. Vậy danh sách là $0$ (xanh), $1$ (xanh), $8$ (đỏ), $9$ (tự do), và kết quả là $\{0, 1, 9\}$. Có một tập xanh lớn hơn: các số lẻ $\{1, 3, 5, 7, 9\}$.
:::

::: proposition prop:msbl-finite-bound (Thuật toán bảo đảm điều gì)
Cho $S$ có $m \ge 1$ điểm, và cho $r \ge 1$ là số màu. Đầu ra $H$ của @alg:msbl-homogeneous là thuần nhất.

1. Đối với các cặp, cho $t(m)$ được xác định bởi $t(0) = 0$ và $t(m) = 1 + t(\lceil (m - 1) / r \rceil)$. Khi đó $H$ có ít nhất $h(m) = 1 + \lceil (t(m) - 1) / r \rceil$ điểm. Với $r = 2$, ta có $t(m) = 1 + \lfloor \log_2 m \rfloor$.
2. Đối với các bộ ba và $m \ge 2$, cho $u(0) = 0$, $u(1) = 1$ và $u(m) = 1 + u(h(m - 1))$. Khi đó $H$ có ít nhất $2 + \lceil (u(m) - 2) / r \rceil$ điểm.
:::

::: proof
*Thuần nhất.* Cho $a_1 < a_2 < \dots < a_t$ là các điểm mà bước 2 lấy ra. Với $i < l$, điểm $a_l$ thuộc $H_{a_i}$, vì các tập $R$ chỉ nhỏ dần. Cho $x$ là một tập con của $H$ có $k$ phần tử và có phần tử nhỏ nhất $a$. Cả $k - 1$ phần tử còn lại đều thuộc $H_a$. Vậy $a$ không tự do, và $F(x) = F_a(x \setminus \{a\})$ là màu của $a$. Với mỗi $x$ như vậy, đây là màu xuất hiện nhiều nhất.

*Các cặp.* Nếu $R$ có $m$ điểm, thì màu xuất hiện nhiều nhất của $F_a$ xuất hiện ít nhất $\lceil (m - 1) / r \rceil$ lần. Hàm $t$ không giảm, nên theo quy nạp, vòng lặp lấy ra ít nhất $t(m)$ điểm. Điểm cuối cùng là tự do, và ít nhất $\lceil (t(m) - 1) / r \rceil$ điểm khác có màu xuất hiện nhiều nhất. Với $r = 2$, ta có $\lceil (m - 1) / 2 \rceil = \lfloor m / 2 \rfloor$. Vậy $t(m)$ là số lần ta có thể chia đôi $m$ cho đến khi được $0$.

*Các bộ ba.* Theo phần 1, tập $H_a$ có ít nhất $h(m - 1)$ điểm nếu $m \ge 2$. Vậy vòng lặp lấy ra ít nhất $u(m)$ điểm. Với một tập khác rỗng, thuật toán trả về một tập khác rỗng. Vậy $H_a$ rỗng với điểm cuối cùng $a$, và có một phần tử với điểm ngay trước điểm cuối. Cả hai điểm này đều tự do. Phần còn lại giống như đối với các cặp.
:::

Trong chương trình, hàm `Bound` tính các số này, và các phép kiểm tra so sánh chúng với mọi phép tô màu của ít điểm và với nhiều phép tô màu ngẫu nhiên.

## Ta tìm thấy gì

Bảng cho kết quả đối với các phép tô màu ngẫu nhiên có hai màu. Với mỗi $n$, chúng tôi lấy 20 phép tô màu các cặp và 20 phép tô màu các bộ ba của $n$ điểm, từ một bộ sinh số ngẫu nhiên với các giá trị khởi đầu cố định.

| $n$ | cặp: chứng minh được | cặp: tìm được | trung bình | bộ ba: chứng minh được | bộ ba: tìm được | trung bình |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 3 | 3 đến 5 | 3.80 | 3 | 3 đến 4 | 3.70 |
| 100 | 4 | 5 đến 8 | 5.95 | 3 | 3 đến 5 | 4.35 |
| 1000 | 6 | 6 đến 10 | 8.15 | 3 | 4 đến 5 | 4.15 |
| 10000 | 8 | 8 đến 12 | 9.85 | 3 | 4 đến 5 | 4.30 |

Đối với các cặp, cỡ của tập tăng như lôgarit của $n$. Đối với các bộ ba, cỡ này gần như đứng yên. Ba điểm luôn thuần nhất đối với các bộ ba, nên cận được chứng minh không nói gì trong bảng này. Số $m$ đầu tiên có cận được chứng minh bằng $4$ là $m = 2^{15} + 1 = 32769$. Để có cận $5$, ta cần $1 + 2^{2^{65536} - 1}$ điểm.

Đây là điều mà một tập hữu hạn không thể cho thấy. Trong một tập hữu hạn, mỗi bước làm mất phần lớn các điểm. Sau bước ứng với một điểm $a$, chỉ còn lại một phần có cỡ $1 / r$, và đối với các bộ ba thì chỉ còn một lôgarit. Trong một bản số đo được, các bước không làm mất gì. Ta thực hiện $\kappa$ bước, và sau tất cả các bước đó, giao chéo vẫn là một tập có độ đo $1$. Trên một tập hữu hạn, mỗi siêu lọc đều là siêu lọc chính (@prop:club-finite-principal), và nó chỉ thấy một điểm.

Phép tô màu của @ex:msbl-sierpinski cho thấy $\omega_1$ cũng ở về phía hữu hạn. Ở đó, mỗi điểm $\alpha$ vẫn có một tập không đếm được $H_\alpha$ có cùng một màu. Nhưng theo @thm:club-ulam, không siêu lọc đầy đủ đếm được nào kết hợp được các lựa chọn này. Bảng không chứng minh điều gì về các tập vô hạn. Nó cho thấy chữ “$\kappa$-đầy đủ” chứa đựng nhiều đến mức nào.

::: check chk:msbl-computing
1. Dùng @alg:msbl-homogeneous cho các cặp của $\{1, \dots, 8\}$, trong đó $\{a, b\}$ là đỏ nếu $b - a$ lẻ và là xanh nếu $b - a$ chẵn. Trong trường hợp bằng nhau, chọn màu xanh. Kết quả có phải là tập thuần nhất lớn nhất có thể không?
2. Tính $t(m)$ và $h(m)$ với $m = 100$ và ba màu.
3. Mỗi phép tô màu các cặp của sáu điểm bằng hai màu có một tập thuần nhất với ba điểm. Với $m = 6$, @prop:msbl-finite-bound chứng minh được điều gì?
:::
