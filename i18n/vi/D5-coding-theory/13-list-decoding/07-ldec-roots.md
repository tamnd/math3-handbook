---
title: "Tìm các nhân tử"
source: content/D5-coding-theory/13-list-decoding/07-ldec-roots.md
source_hash: "479d026e"
translator: agent
reviewed_by: ""
---

Bước 4 của thuật toán cần mọi $f$ bậc nhỏ hơn $k$ mà $y - f(x)$ là ước của $Q(x, y)$. Theo @thm:pring-division, điều này có nghĩa là $Q(x, f(x)) = 0$. Roth và Ruckenstein tìm lần lượt từng hệ số của $f$, bắt đầu từ hệ số tự do.

Cho $f = c_0 + c_1 x + \dots + c_{k-1}x^{k-1}$ và $Q(x, f(x)) = 0$. Thay $x = 0$. Khi đó $Q(0, c_0) = 0$, nên $c_0$ là một nghiệm của đa thức một biến $Q(0, y)$. Điều này chỉ có ích khi $Q(0, y) \ne 0$. Vậy trước hết ta chia $Q$ cho lũy thừa cao nhất của $x$ là ước của nó. Sau đó ta viết $f = c_0 + x f_1$ và tìm $f_1$ theo cùng cách đó, trong đa thức $Q(x, xy + c_0)$.

::: algorithm alg:ldec-roth-ruckenstein (Roth và Ruckenstein)
1. đầu vào: một đa thức $Q \ne 0$ trong $\mathbb{F}_q[x, y]$ và $k \ge 1$; chạy $\operatorname{visit}(Q; \;)$ khi chưa có hệ số nào
2. $\operatorname{visit}(P; c_0, \dots, c_{s-1})$:
3. nếu $s = k$: đưa ra $c_0 + \dots + c_{k-1}x^{k-1}$ nếu $P(x, 0) = 0$; trở về
4. chia $P$ cho lũy thừa cao nhất của $x$ là ước của nó
5. với mỗi $\gamma \in \mathbb{F}_q$ mà $P(0, \gamma) = 0$: chạy $\operatorname{visit}(P(x, xy + \gamma); c_0, \dots, c_{s-1}, \gamma)$
:::

```go file=examples/D5/listdecode/listdecode.go region=roots
var visit func(p Poly2, g gf.Poly)
visit = func(p Poly2, g gf.Poly) {
    nodes[len(g)]++
    if len(g) == k {
        if p[0].Deg() < 0 { // p(x, 0) = 0
            list = append(list, g)
        }
        return
    }
    p = divideX(p)
    for _, c := range f.Roots(atZero(p)) {
        visit(substitute(f, p, c), append(slices.Clone(g), c))
    }
}
visit(q, nil)
```

Ở đây `divideX` là bước 4, `atZero` trả về $P(0, y)$, `substitute` trả về $P(x, xy + \gamma)$, và `nodes` đếm số lần gọi.

::: theorem thm:ldec-roth-ruckenstein (Roth và Ruckenstein) {lean="none: needs an invariant of the recursion over the coefficients of the roots and a count of its calls; the proof is long"}
Cho $Q \in \mathbb{F}_q[x, y]$ với $Q \ne 0$, và cho $k \ge 1$. @alg:ldec-roth-ruckenstein trả về đúng các đa thức $f$ với $\deg f < k$ mà $y - f(x)$ là ước của $Q$, mỗi đa thức một lần. Với mỗi $s$ mà $1 \le s \le k$, có nhiều nhất $\deg_y Q$ lần gọi với $s$ hệ số.
:::

::: proof
*Bất biến.* Trong mỗi lần gọi với $s$ hệ số, có một số $a \ge 0$ sao cho
$$ x^a P(x, y) = Q(x, \, c_0 + c_1 x + \dots + c_{s-1}x^{s-1} + x^s y) . $$ {#eq:ldec-invariant}
Với $s = 0$, điều này đúng với $a = 0$. Bước 4 thay đổi $P$ một lũy thừa của $x$, và lũy thừa này được dồn vào $a$. Sau đó, thay $y$ bởi $xy + \gamma$ ở cả hai vế, ta được đẳng thức cho lần gọi tiếp theo. Ngoài ra $P \ne 0$, vì phép thay $y$ bởi $g(x) + x^s y$ nhân hệ số cao nhất theo $y$ với một lũy thừa của $x$.

*Chỉ có các câu trả lời đúng.* Với $s = k$, thay $y = 0$ vào @eq:ldec-invariant. Vậy $P(x, 0) = 0$ khi và chỉ khi $Q(x, g(x)) = 0$ với $g = c_0 + \dots + c_{k-1}x^{k-1}$. Điều này có nghĩa là $y - g$ là ước của $Q$. Các lần gọi khác nhau với $k$ hệ số có các đa thức $g$ khác nhau.

*Mọi câu trả lời.* Cho $Q(x, f(x)) = 0$ với $f = c_0 + \dots + c_{k-1}x^{k-1}$. Ta chứng minh bằng quy nạp theo $s$ rằng lần gọi với $c_0, \dots, c_{s-1}$ được thực hiện. Điều này đúng với $s = 0$. Giả sử nó được thực hiện với một $s < k$. Thay $y = f_s(x) = c_s + c_{s+1}x + \dots + c_{k-1}x^{k-1-s}$ vào @eq:ldec-invariant. Vế phải là $Q(x, f(x)) = 0$, nên $P(x, f_s(x)) = 0$, và điều này vẫn đúng sau bước 4. Tại $x = 0$, ta được $P(0, c_s) = 0$. Vậy bước 5 thử $\gamma = c_s$.

*Số lần gọi.* Cho $P$ là đa thức sau bước 4, và cho $\gamma$ là một nghiệm bội $m$ của $P(0, y)$. Viết $P(x, y + \gamma) = \sum_j p_j(x) y^j$. Khi đó $p_j(0) = 0$ với $j < m$, và $p_m(0) \ne 0$. Lần gọi tiếp theo nhận $P(x, xy + \gamma) = \sum_j x^j p_j(x) y^j$. Số hạng với $j = m$ cho thấy chỉ có thể chia ra nhiều nhất $x^m$. Các số hạng với $j > m$ chia hết cho $x^{m+1}$. Vậy sau bước 4 của lần gọi tiếp theo, đa thức tại $x = 0$ có bậc theo $y$ không quá $m$.

Với $s < k$ cố định, cho $\sigma_s$ là tổng các bậc của $P(0, y)$ sau bước 4, lấy trên mọi lần gọi với $s$ hệ số. Tổng các bội của các nghiệm của một đa thức không vượt quá bậc của nó. Vậy có nhiều nhất $\sigma_s$ lần gọi với $s + 1$ hệ số, và $\sigma_{s+1} \le \sigma_s$ nếu $s + 1 < k$. Vì $\sigma_0 \le \deg_y Q$, ta có khẳng định.
:::

Trong @fig:ldec-roots, ta xem một ví dụ.

::: figure fig:ldec-roots {fig=d5-ldec-roots width=0.85}
Phép tìm kiếm với $k = 3$ trên $\mathbb{F}_7$ trong $Q = (y - 1 - 2x - 3x^2)(y - 1 - 2x)(y - 4 - x^2)(y - 5 - x^3)(y^2 - x)$. Mỗi nút ghi hệ số được thêm vào. Ba lá cho các nhân tử.
:::

::: example ex:ldec-roots (Cây tìm kiếm)
Trong @fig:ldec-roots, đa thức $Q(0, y) = (y - 1)^2(y - 4)(y - 5)y^2$ có các nghiệm 1, 4, 5 và 0. Với $\gamma = 0$, nhân tử $y^2 - x$ trở thành $x^2 y^2 - x$, và thành $x y^2 - 1$ sau khi chia cho $x$. Vậy đa thức tiếp theo không có nghiệm tại $x = 0$, và nhánh này kết thúc. Nhánh 5 đi theo $5 + x^3$, mà bậc của nó quá lớn, nên phép thử cuối loại bỏ nó. Danh sách gồm $1 + 2x$, $1 + 2x + 3x^2$ và $4 + x^2$.
:::

## Chi phí

::: proposition prop:ldec-cost (Chi phí của thuật toán Guruswami-Sudan) {lean="none: the count of the operations of the algorithm; the module has no model of its cost"}
Cho $2 \le k \le n \le q$, cho $r \ge 1$, cho $D$ là số lấy từ @alg:ldec-parameters và $\ell = \lfloor D/(k - 1) \rfloor$. Thuật toán cần $O(n^3 r^6)$ phép toán trong $\mathbb{F}_q$ cho phép nội suy, $O(k\ell^2(\ell D + q))$ cho việc tìm các nhân tử và $O(\ell n k)$ cho phép thử cuối. Ở đây $D < rn$, nên với $r \le n(k - 1)$, tổng không quá một đa thức theo $n$ và $q$.
:::

::: proof
*Nội suy.* Có $N = nr(r + 1)/2$ phương trình. Phép khử chỉ cần $N + 1$ ẩn, vì một hệ thuần nhất có nhiều ẩn hơn số phương trình thì có một nghiệm khác 0. Nó tốn $O(N^3) = O(n^3 r^6)$ phép toán.

*Các nhân tử.* Trong @eq:ldec-invariant, đơn thức $x^i y^j$ của $Q$ cho các số hạng với $y^v$, $v \le j$, có bậc theo $x$ không quá $i + (k - 1)(j - v) + sv \le D + v$, vì $s \le k$. Vậy $P$ có bậc không quá $\ell$ theo $y$ và không quá $D + \ell \le 2D$ theo $x$. Phép thay $y \to xy + \gamma$ cộng $O(\ell^2)$ bội của các đa thức theo $x$, và tốn $O(\ell^2 D)$. Để tìm các nghiệm của $P(0, y)$, ta thử cả $q$ phần tử, và việc này tốn $O(q\ell)$. Theo @thm:ldec-roth-ruckenstein, có nhiều nhất $1 + k\ell$ lần gọi.

*Phép thử.* Có nhiều nhất $\ell$ đa thức được tính giá trị tại $n$ điểm, mỗi lần tốn $O(k)$ phép toán. Với $r \le n(k - 1)$, các số $D < rn$ và $\ell \le D$ không quá một đa thức theo $n$.
:::

Với các mã có $n = q$ hoặc $n = q - 1$, đây là một đa thức theo $n$. Phép nội suy tốn nhiều nhất. Các phương pháp nhanh hơn dùng cấu trúc của hệ phương trình [@rothruckenstein2000]. Cũng có những thuật toán phân tích mọi đa thức hai biến thành nhân tử, nhưng ta chỉ cần các nhân tử $y - f(x)$.

::: check chk:ldec-roots
1. Chạy @alg:ldec-roth-ruckenstein với $k = 2$ trên $Q = y^2 - x^2$ trên $\mathbb{F}_5$. Có bao nhiêu lần gọi với mỗi $s$?
2. Chạy nó với $k = 1$ trên $Q = xy - x$. Điều gì xảy ra nếu bỏ bước 4?
3. Với $\operatorname{RS}_{32}[32, 4]$ và $r = 3$, ta có $D = 32$. Có thể có nhiều nhất bao nhiêu lần gọi với $s = 2$?
:::
