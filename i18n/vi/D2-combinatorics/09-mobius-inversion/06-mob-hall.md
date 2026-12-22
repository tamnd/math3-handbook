---
title: Định lý Hall và vòng cổ
source: content/D2-combinatorics/09-mobius-inversion/06-mob-hall.md
source_hash: "32850f5d"
translator: agent
reviewed_by: ""
---

Hệ thức truy hồi tính $\mu(s, t)$ từ các giá trị nằm dưới $t$. P. Hall tìm ra một công thức nhìn đoạn $[s, t]$ như một tổng thể: $\mu(s, t)$ là một số đếm đan dấu các xích của nó. Nửa sau của mục quay lại các vòng cổ của Chương 7. Nghịch đảo Möbius trên các ước đếm các vòng cổ không tuần hoàn, các từ Lyndon và các đa thức bất khả quy trên $\mathbb{F}_p$.

## Xích và hàm Möbius

::: theorem thm:mob-hall (Định lý Hall) {lean="none: needs chains in the incidence algebra, long"}
Cho $s < t$ trong một tập sắp thứ tự hữu hạn địa phương, và gọi $c_i$ là số các xích $s = u_0 < u_1 < \dots < u_i = t$ có độ dài $i$. Khi đó
$$ \mu(s, t) = -c_1 + c_2 - c_3 + \dots = \sum_{i \ge 1} (-1)^i c_i . $$ {#eq:mob-hall}
:::

::: proof
Đặt $\eta = \zeta - \delta$. Theo @prop:mob-zeta-powers, $\eta^i(s, t) = c_i$. Gọi $\ell$ là độ dài của xích dài nhất từ $s$ đến $t$. Khi đó $\eta^i(u, v) = 0$ với $i > \ell$ và mọi $u \le v$ trong $[s, t]$. Đặt $\nu = \sum_{i=0}^{\ell} (-1)^i \eta^i$, trong đó $\eta^0 = \delta$. Tổng này rút gọn liên tiếp:
$$ \zeta \nu = (\delta + \eta) \sum_{i=0}^{\ell} (-1)^i \eta^i = \delta + (-1)^{\ell} \eta^{\ell + 1} , $$
và số hạng cuối bằng 0 trên mỗi cặp $u \le v$ trong $[s, t]$. Vậy $\zeta \nu$ trùng với $\delta$ trên $[s, t]$. Theo @eq:mob-inverse với $f = \zeta$, các phương trình này xác định lần lượt từng giá trị của nghịch đảo của $\zeta$ trên $[s, t]$. Vậy $\nu$ trùng với $\mu$ trên $[s, t]$, và tại $(s, t)$ đây chính là @eq:mob-hall.
:::

@fig:mob-hall-chains kiểm tra định lý trên tập sắp thứ tự của @fig:mob-recursion. Trong dàn Boole $B_k$, một xích độ dài $i$ từ $\varnothing$ đến $[k]$ thêm các phần tử của $[k]$ thành $i$ nhóm khác rỗng, theo thứ tự. Vậy $c_i = i! \, S(k, i)$, và định lý nói rằng $\sum_i (-1)^i i! \, S(k, i) = (-1)^k$. Các xích độ dài $i$ là các phân hoạch tập hợp có thứ tự của Chương 8 với $i$ khối.

::: figure fig:mob-hall-chains {fig=d2-mob-hall-chains width=1.0}
7 xích từ $\hat{0}$ đến $\hat{1}$ trong tập sắp thứ tự của @fig:mob-recursion, mỗi xích vẽ thành một đường tô màu. Xích độ dài 1 có dấu $-1$, 4 xích độ dài 2 có dấu $+1$ và 2 xích độ dài 3 có dấu $-1$. Tổng $-1 + 4 - 2 = 1$ bằng $\mu(\hat{0}, \hat{1})$.
:::

Định lý Hall có một ý nghĩa trong tôpô. Các xích của đoạn mở $\{u : s < u < t\}$ tạo thành một không gian dựng từ các đơn hình, và $\mu(s, t)$ là đặc trưng Euler rút gọn của nó. Một tập sau về tập sắp thứ tự và dàn dùng cách nhìn này. Ở đây ta dùng định lý để đếm, và để chặn: $\lvert \mu(s, t) \rvert$ không vượt quá số các xích từ $s$ đến $t$.

## Từ nguyên thủy và từ Lyndon

Cố định một bảng chữ cái gồm $k$ chữ $0 < 1 < \dots < k - 1$. Như ở Chương 7, một phép quay của một từ $w_1 w_2 \cdots w_n$ là một từ $w_{j+1} \cdots w_n w_1 \cdots w_j$, và một vòng cổ là một lớp các từ theo phép quay.

::: definition def:mob-lyndon (Từ nguyên thủy và từ Lyndon)
Một từ $w$ độ dài $n \ge 1$ là nguyên thủy nếu nó không phải là một lũy thừa $u^m = u u \cdots u$ của một từ ngắn hơn $u$ với $m \ge 2$. Một **vòng cổ nguyên thủy** là lớp của một từ nguyên thủy theo phép quay. Một **từ Lyndon** là một từ nguyên thủy nhỏ hơn theo thứ tự từ điển so với mọi phép quay khác của nó.
:::

::: lean def:mob-lyndon
:::

Các từ $0001$, $0011$ và $0111$ là các từ Lyndon. Từ $0101 = (01)^2$ không nguyên thủy, và $0010$ nguyên thủy nhưng không phải từ Lyndon, vì phép quay $0001$ của nó nhỏ hơn. @fig:mob-lyndon cho thấy các vòng cổ nhị phân độ dài 4.

::: figure fig:mob-lyndon {fig=d2-mob-lyndon width=1.0}
6 vòng cổ nhị phân độ dài 4, mỗi vòng cổ vẽ thành bốn hạt trên một đường tròn với các phép quay của nó liệt kê bên dưới. 3 vòng cổ nguyên thủy được tô màu, với các từ Lyndon $0001$, $0011$ và $0111$ của chúng ở trên cùng. Các vòng cổ $0000$, $1111$ và $0101$ là lũy thừa của các từ ngắn hơn, và chúng có ít hơn 4 phép quay.
:::

::: lemma lem:mob-primitive (Căn nguyên thủy) {lean="none: primitive roots of words, long"}
Mỗi từ $w$ độ dài $n \ge 1$ bằng $u^{n/d}$ với đúng một từ nguyên thủy $u$, có độ dài $d$ chia hết $n$. Một từ nguyên thủy độ dài $n$ có $n$ phép quay khác nhau, và tất cả chúng đều nguyên thủy.
:::

::: proof
Gọi $\rho$ là phép quay một từ đi một vị trí. Chứng minh của @thm:smb-cycle cho thấy các $j$ với $\rho^j w = w$ là các bội của số $d > 0$ nhỏ nhất như vậy, rằng $d \mid n$, và rằng $w$ là một khối $u$ gồm $d$ chữ lặp lại $n/d$ lần. Nếu $u = v^e$ với $e \ge 2$, thì $\rho^{d/e} w = w$, trái với cách chọn $d$. Vậy $u$ nguyên thủy. Nếu $w = (u')^{n/d'}$ với $u'$ nguyên thủy, thì $\rho^{d'} w = w$, nên $d \mid d'$, và $u' = u^{d'/d}$. Vì $u'$ nguyên thủy, $d' = d$ và $u' = u$.

Một từ $w$ có đúng $d$ phép quay khác nhau, nên một từ nguyên thủy có $n$ phép quay. Một phép quay của $u^m$ là $(u')^m$, với $u'$ là một phép quay của $u$, nên các phép quay của một từ nguyên thủy đều nguyên thủy.
:::

::: theorem thm:mob-lyndon-count (Đếm các từ Lyndon) {lean="none: rests on lem:mob-primitive and Lyndon factorization"}
Số các từ Lyndon độ dài $n$ trên $k$ chữ cái là
$$ M_k(n) = \frac{1}{n} \sum_{d \mid n} \mu(d) \, k^{n/d} . $$ {#eq:mob-lyndon}
Đó cũng là số các vòng cổ nguyên thủy độ dài $n$ trên $k$ chữ cái.
:::

::: proof
Gọi $P(n)$ là số các từ nguyên thủy độ dài $n$. Theo @lem:mob-primitive, mỗi từ trong $k^n$ từ bằng $u^{n/d}$ với đúng một từ nguyên thủy $u$ có độ dài $d \mid n$. Vậy $k^n = \sum_{d \mid n} P(d)$, và @eq:mob-classical cho $P(n) = \sum_{d \mid n} \mu(n/d) \, k^d$. Theo bổ đề, mỗi vòng cổ nguyên thủy chứa $n$ từ nguyên thủy, nên có $P(n)/n$ vòng cổ nguyên thủy. Mỗi vòng cổ có đúng một từ Lyndon, phần tử nhỏ nhất của nó, vì $n$ phép quay khác nhau. Phép đổi $d \mapsto n/d$ cho @eq:mob-lyndon.
:::

Với $k = 2$ và $n = 6$, $M_2(6) = (64 - 8 - 4 + 2)/6 = 9$. Một vòng cổ độ dài $n$ là lớp của $u^{n/d}$ với một vòng cổ nguyên thủy của $u$, có độ dài $d \mid n$. Vậy số tất cả các vòng cổ là $\sum_{d \mid n} M_k(d)$, mà với $k = 2$ và $n = 6$ bằng $2 + 1 + 2 + 9 = 14$, như @eq:smb-necklaces đã tìm ra bằng hàm phi Euler.

## Thuật toán Duval

Các từ Lyndon dựng nên mọi từ. Theo một định lý của K.-T. Chen, R. H. Fox và R. C. Lyndon, mỗi từ là một tích $w = \ell_1 \ell_2 \cdots \ell_m$ của các từ Lyndon với $\ell_1 \ge \ell_2 \ge \dots \ge \ell_m$ theo thứ tự từ điển, theo đúng một cách. Đây là [phân tích Lyndon]{.idx}, và ta dùng nó mà không chứng minh. J.-P. Duval đưa ra năm 1983 một thuật toán tìm phân tích này trong thời gian tuyến tính [@duval1983].

::: algorithm alg:mob-duval (Thuật toán Duval)
1. đầu vào: một từ $w_0 w_1 \cdots w_{n-1}$
2. $i \gets 0$
3. trong khi $i < n$:
4. | $j \gets i + 1$, $k \gets i$
5. | trong khi $j < n$ và $w_k \le w_j$:
6. | | nếu $w_k < w_j$ thì $k \gets i$, ngược lại $k \gets k + 1$
7. | | $j \gets j + 1$
8. | trong khi $i \le k$:
9. | | xuất nhân tử $w_i \cdots w_{i + j - k - 1}$, và $i \gets i + j - k$
10. trả về các nhân tử theo thứ tự xuất
:::

Trong vòng lặp ở các dòng 5 đến 7, phần $w_i \cdots w_{j-1}$ là một lũy thừa của một từ Lyndon độ dài $j - k$, theo sau bởi một tiền tố của từ đó. Dòng 8 xuất các bản sao của từ Lyndon, và phần còn lại được đọc lại. Mỗi chữ được so sánh một số lần bị chặn, nên thuật toán dùng $O(n)$ phép so sánh. Một từ là từ Lyndon khi và chỉ khi thuật toán trả về một nhân tử. `LyndonWords` trong `examples/D2/poset` liệt kê các từ Lyndon bằng phép thử này, và phần kiểm thử của nó kiểm tra @eq:mob-lyndon với $k \le 3$ và $n \le 10$:

```go file=examples/D2/poset/poset.go region=duval
i := 0
for i < n {
    j, k := i+1, i
    for j < n && w[k] <= w[j] {
        if w[k] < w[j] {
            k = i
        } else {
            k++
        }
        j++
    }
    for i <= k {
        out = append(out, w[i:i+j-k])
        i += j - k
    }
}
```

## Đa thức bất khả quy

Cùng số đếm đó xuất hiện trong đại số. Một đa thức trên $\mathbb{F}_p$ là monic nếu hệ số cao nhất của nó bằng 1, và bất khả quy nếu nó có bậc ít nhất 1 và không phải là tích của hai đa thức bậc nhỏ hơn. Ta lấy từ đại số sự kiện rằng mỗi đa thức monic là tích của các đa thức monic bất khả quy theo đúng một cách, không kể thứ tự các nhân tử.

::: corollary cor:mob-irreducible-count (Đa thức bất khả quy) {lean="none: the count of irreducible polynomials over `F_p` is not in Mathlib; long"}
Gọi $I_n$ là số các đa thức monic bất khả quy bậc $n$ trên $\mathbb{F}_p$. Khi đó
$$ p^n = \sum_{d \mid n} d \, I_d \quad \text{và} \quad I_n = \frac{1}{n} \sum_{d \mid n} \mu(d) \, p^{n/d} = M_p(n) . $$
Đặc biệt $I_n \ge 1$ với mọi $n \ge 1$.
:::

::: proof
Gọi $\mathcal{I}$ là lớp các đa thức monic bất khả quy, với bậc làm kích thước. Theo tính phân tích duy nhất, các đa thức monic là các đa tập gồm các phần tử của $\mathcal{I}$, và có $p^n$ đa thức bậc $n$. Theo @thm:smb-multiset,
$$ \frac{1}{1 - p x} = \exp \Bigl( \sum_{m \ge 1} \frac{I(x^m)}{m} \Bigr) . $$
Lấy lôgarit hai vế bằng @lem:smb-exp-log. Vế trái cho $\sum_n p^n x^n / n$, và hệ số của $x^n$ ở vế phải là $\sum_{d \mid n} I_d / (n/d)$. Nhân với $n$ để được $p^n = \sum_{d \mid n} d \, I_d$. Khi đó @eq:mob-classical cho $n I_n = \sum_{d \mid n} \mu(n/d) \, p^d$, chính là $n M_p(n)$.

Với $n \ge 2$, số hạng $d = n$ bằng $p^n$, và các số hạng còn lại có $d \le n/2$. Tổng các giá trị tuyệt đối của chúng không vượt quá $p + p^2 + \dots + p^{\lfloor n/2 \rfloor} < p^{\lfloor n/2 \rfloor + 1} \le p^n$. Vậy $n I_n > 0$. Với $n = 1$, $I_1 = p$.
:::

Với $p = 2$, các số đếm $I_1, \dots, I_6$ là $2, 1, 2, 3, 6, 9$, giống như các từ Lyndon nhị phân. Đa thức bất khả quy bậc 2 duy nhất trên $\mathbb{F}_2$ là $x^2 + x + 1$. Một tập sau về đại số dựng một trường có $p^n$ phần tử từ một đa thức bất khả quy bậc $n$, và hệ quả này cho thấy luôn có một đa thức như vậy với mỗi $n$.

::: check chk:mob-hall
1. Đếm các xích từ $\hat{0}$ đến $\hat{1}$ trong $\Pi_3$, và kiểm tra @eq:mob-hall.
2. Liệt kê các từ Lyndon nhị phân độ dài 5, và so sánh số lượng của chúng với @eq:mob-lyndon.
3. Tìm $I_4$ với $p = 3$.
:::
