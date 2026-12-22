---
title: Công thức mũ
source: content/D2-combinatorics/08-labelled-structures/03-lbl-exponential-formula.md
source_hash: "3d0c6768"
translator: agent
reviewed_by: ""
---

Nhiều đối tượng gán nhãn tách thành các mảnh không thể chia nhỏ hơn: một đồ thị thành các thành phần liên thông, một hoán vị thành các chu trình, một phân hoạch tập hợp thành các khối. Các mảnh nằm trên các tập nhãn không giao nhau, và chúng không có thứ tự. Vậy đối tượng là một tập các mảnh, và phép dựng tập hợp cho chuỗi của nó từ chuỗi của các mảnh. Đây là **công thức mũ**, và nó dùng được theo cả hai chiều.

## Đối tượng gồm các phần liên thông

::: theorem thm:lbl-exponential-formula (Công thức mũ) {lean="none: same, plus the decomposition into parts"}
Cho $\mathcal{G}$ và $\mathcal{C}$ là các lớp gán nhãn với $c_0 = 0$ và $\mathcal{G} \cong \operatorname{SET}(\mathcal{C})$, với các chuỗi $G(x)$ và $C(x)$.

1. $G(x) = \exp C(x)$.
2. Với $n \ge 1$,
$$ g_n = \sum_{k=1}^{n} \binom{n-1}{k-1} c_k \, g_{n-k} . $$ {#eq:lbl-exp-recurrence}
3. $C(x)$ là chuỗi duy nhất có số hạng tự do 0 mà hàm mũ của nó là $G(x)$.
4. Gọi $g_{n,k}$ là số đối tượng của $\mathcal{G}$ cỡ $n$ có $k$ phần. Khi đó
$$ \sum_{n, k \ge 0} g_{n,k} \, u^k \frac{x^n}{n!} = \exp \bigl( u \, C(x) \bigr) . $$ {#eq:lbl-exp-bivariate}
:::

::: proof
Phần 1 là @thm:lbl-set-cycle. Với phần 2, lấy đạo hàm của $G = \exp C$. Theo phần 2 của @lem:smb-exp-log, $G' = C' G$. Hệ số của $x^{n-1}/(n-1)!$ trong $G'$ là $g_n$, và trong $C' G$ nó là $\sum_{j} \binom{n-1}{j} c_{j+1} g_{n-1-j}$ theo @thm:lbl-product. Đặt $k = j + 1$.

Với phần 3, cho $D$ là một chuỗi với $d_0 = 0$ và $\exp D = G$. Chứng minh của phần 2 chỉ dùng hai điều này, nên @eq:lbl-exp-recurrence đúng với $d_k$ thay cho $c_k$. Số hạng với $k = n$ là $d_n g_0 = d_n$, nên hệ thức truy hồi cho $d_n$ từ $g_1, \dots, g_n$ và $d_1, \dots, d_{n-1}$. Quy nạp theo $n$, $d_n = c_n$ với mọi $n$.

Với phần 4, các đối tượng có $k$ phần tạo thành $\operatorname{SET}_k(\mathcal{C})$, với chuỗi $C(x)^k/k!$ theo @thm:lbl-set-cycle. Nhân với $u^k$ và lấy tổng theo $k$.
:::

Hệ thức truy hồi @eq:lbl-exp-recurrence cũng có một chứng minh trực tiếp. Trong một đối tượng cỡ $n$, xét phần chứa nhãn $n$. Nếu nó có $k$ nhãn, có $\binom{n-1}{k-1}$ cách chọn các nhãn còn lại của nó, $c_k$ cách chọn chính phần đó và $g_{n-k}$ cách chọn phần còn lại. Theo phần 3, ta có thể gọi $C(x)$ là lôgarit của $G(x)$ và viết $C = \log G$. Khi $G = 1/(1 - A)$, điều này khớp với @eq:smb-exp-log theo phần 3 của @lem:smb-exp-log.

Các phần thường được gọi là các phần liên thông của đối tượng. Định lý không dùng đến một nghĩa nào của “liên thông”. Nó chỉ cần rằng mỗi đối tượng của $\mathcal{G}$ là một tập các phần từ $\mathcal{C}$ theo đúng một cách.

## Đồ thị liên thông

Một **đồ thị gán nhãn liên thông** là một đồ thị liên thông trên tập đỉnh $[n]$ với một $n \ge 1$ nào đó, và ta viết $\mathcal{C}$ cho lớp của chúng. Một đồ thị trên $[n]$ là tập các [[connected-component|thành phần liên thông]] của nó, mỗi thành phần là một đồ thị liên thông trên tập đỉnh riêng của nó, và @fig:lbl-components cho thấy một cách tách. Mỗi thành phần, rút gọn về các nhãn $1, \dots, k$, là một đối tượng của $\mathcal{C}$.

::: figure fig:lbl-components {fig=d2-lbl-components width=0.9}
Một đồ thị trên các nhãn 1 đến 12 với bốn thành phần liên thông, mỗi thành phần một màu riêng. Các phần của nó nằm trên các tập nhãn $\{1, 5, 9, 12\}$, $\{2, 6, 7\}$, $\{3, 8, 10, 11\}$ và $\{4\}$, chia $[12]$.
:::

::: theorem thm:lbl-connected-graphs (Đồ thị gán nhãn liên thông) {lean="none: rests on the exponential formula"}
Gọi $c_n$ là số đồ thị gán nhãn liên thông trên $[n]$, với $c_0 = 0$. Khi đó
$$ \sum_{n \ge 1} c_n \frac{x^n}{n!} = \log \sum_{n \ge 0} 2^{\binom{n}{2}} \frac{x^n}{n!} , $$ {#eq:lbl-connected}
và $c_n = 2^{\binom{n}{2}} - \sum_{k=1}^{n-1} \binom{n-1}{k-1} c_k \, 2^{\binom{n-k}{2}}$ với $n \ge 1$.
:::

::: proof
Phép tách thành các thành phần là một song ánh từ các đồ thị trên $[n]$ đến các tập đồ thị liên thông trên các tập nhãn chia $[n]$. Vậy $\mathcal{G} \cong \operatorname{SET}(\mathcal{C})$, và các phần 2 và 3 của @thm:lbl-exponential-formula cho hai khẳng định, với $g_n = 2^{\binom{n}{2}}$.
:::

Hệ thức truy hồi cho $c_3 = 8 - (1 \cdot 1 \cdot 2 + 2 \cdot 1 \cdot 1) = 4$, ba đường đi và tam giác, và $c_4 = 64 - (8 + 6 + 12) = 38$, như trong @fig:lbl-opening. Thuật toán dưới đây chạy nó.

::: algorithm alg:lbl-connected-graphs (Đồ thị gán nhãn liên thông)
1. đầu vào: một số $N \ge 1$
2. với $n = 0, \dots, N$: $g_n \gets 2^{n(n-1)/2}$
3. với $n = 1, \dots, N$:
4. | $c_n \gets g_n$
5. | với $k = 1, \dots, n - 1$: $c_n \gets c_n - \binom{n-1}{k-1} c_k \, g_{n-k}$
6. trả về $c_1, \dots, c_N$
:::

Dòng 5 loại bỏ các đồ thị trong đó thành phần của đỉnh $n$ chỉ có $k < n$ đỉnh. Thuật toán dùng khoảng $N^2$ phép toán trên các số nguyên có đến $N^2/2$ bit. Trong `examples/D2/labelled`, vòng lặp có dạng:

```go file=examples/D2/labelled/labelled.go region=connected
for n := 1; n < size; n++ {
    c[n].Set(g[n])
    for k := 1; k < n; k++ {
        t.Mul(binom(n-1, k-1), c[k])
        c[n].Sub(c[n], t.Mul(t, g[n-k])) // remove the graphs where the part of n has k vertices
    }
}
```

Cùng gói đó tính lôgarit của chuỗi mọi đồ thị bằng hàm `Log` của `examples/D2/series`, và bài kiểm thử kiểm tra rằng hai cách khớp nhau đến $n = 29$. Các giá trị đầu tiên là
$$ 1, \ 1, \ 4, \ 38, \ 728, \ 26704, \ 1866256, \ 251548592 \qquad (n = 1, \dots, 8) . $$
@fig:lbl-connected-table so sánh chúng với mọi đồ thị. Hầu hết các đồ thị đều liên thông, và tỉ lệ các đồ thị còn lại giảm nhanh. Một đồ thị có một đỉnh cô lập thì không liên thông, và có nhiều nhất $n \, 2^{\binom{n-1}{2}}$ đồ thị như vậy. Tỉ lệ của chúng nhiều nhất là $n/2^{n-1}$, và với $n$ lớn đây là lý do chính khiến một đồ thị không liên thông.

::: figure fig:lbl-connected-table {fig=d2-lbl-connected-table width=0.85}
Số mọi đồ thị và số đồ thị liên thông trên $[n]$ với $n \le 8$, trên thang lũy thừa của 10, dưới dạng hai dãy điểm có màu. Hai đường cong tiến lại gần nhau: với $n = 8$, các đồ thị liên thông chiếm 93.7 phần trăm mọi đồ thị.
:::

## Lại hoán vị và phân hoạch

Các chu trình của một hoán vị là các phần liên thông của nó, và @fig:lbl-permutation-cycles vẽ chúng. Ở đây $\mathcal{C} = \mathcal{K}$, các hoán vị vòng, và công thức mũ là đẳng thức $\exp \log \frac{1}{1 - x} = \frac{1}{1 - x}$ của @sec:lbl-constructions. Hệ thức truy hồi @eq:lbl-exp-recurrence trở thành $n! = \sum_k \binom{n-1}{k-1} (k - 1)! \, (n - k)!$: chu trình của $n$ có $k$ phần tử theo $\binom{n-1}{k-1} (k - 1)!$ cách, và mỗi số hạng của tổng là $(n - 1)!$.

::: figure fig:lbl-permutation-cycles {fig=d2-lbl-permutation-cycles width=0.9}
Hoán vị $4 7 1 3 9 6 2 5 8$ của $[9]$ theo ký hiệu một dòng, và các chu trình của nó $(1 4 3)$, $(2 7)$, $(5 9 8)$ và $(6)$. Mỗi chu trình được vẽ thành một vòng mũi tên với màu riêng. Các chu trình là các phần liên thông của hoán vị.
:::

Các khối của một phân hoạch tập hợp là các phần liên thông của nó, với $\mathcal{C} = \mathcal{U}_{\ge 1}$, và công thức là @eq:lbl-bell-egf. Hệ thức truy hồi @eq:lbl-exp-recurrence với $c_k = 1$ là $B_n = \sum_k \binom{n-1}{k-1} B_{n-k}$, hệ thức truy hồi của các số Bell trong D1. Mục tiếp theo đếm các hoán vị và phân hoạch có các phần với kích thước bị hạn chế.

::: check chk:lbl-exponential
1. Dùng hệ thức truy hồi của @thm:lbl-connected-graphs để tính $c_5$ từ $c_1, \dots, c_4$.
2. Một rừng trên $[n]$ là một tập các cây. Dùng hệ thức truy hồi @eq:lbl-exp-recurrence với $c_k = k^{k-2}$ từ công thức Cayley để đếm các rừng trên $[3]$ và $[4]$.
3. Dùng @eq:lbl-exp-bivariate để viết chuỗi của các đồ thị trên $[n]$ có đúng hai thành phần.
:::
