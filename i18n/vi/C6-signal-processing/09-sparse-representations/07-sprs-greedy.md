---
title: "Theo đuổi khớp trực giao"
source: content/C6-signal-processing/09-sparse-representations/07-sprs-greedy.md
source_hash: "afd6ce6c"
translator: agent
reviewed_by: ""
---

Một phương pháp tham lam dựng giá bằng cách thêm từng chỉ số một. Nó lấy cột khớp nhất với phần chưa được giải thích của $y$, rồi dùng tất cả các cột đã chọn một cách tốt nhất có thể.

::: definition def:sprs-pursuit (Theo đuổi khớp trực giao) {lean="none: orthogonal matching pursuit is an algorithm with a choice of a column and a least squares solve in each step, which the Lean files do not model"}
Cho $A$ là một từ điển và $y \in \mathbb{K}^m$. **Theo đuổi khớp trực giao** bắt đầu với $S_0 = \emptyset$, $x^{(0)} = 0$ và $r_0 = y$. Trong khi $r_{n-1} \ne 0$, bước $n$ làm như sau.

1. Chọn một chỉ số $j_n$ mà với nó $|\langle a_j, r_{n-1} \rangle|$ lớn nhất, và đặt $S_n = S_{n-1} \cup \{j_n\}$.
2. Cho $x^{(n)}$ là vectơ có giá trong $S_n$ mà với nó $\lVert y - A x^{(n)} \rVert$ nhỏ nhất.
3. Đặt $r_n = y - A x^{(n)}$. Đây là *phần dư*.
:::

Bước thứ hai là một bài toán bình phương tối thiểu, nên $A x^{(n)}$ là hình chiếu của $y$ lên bao tuyến tính của các cột đã chọn. Phần dư trực giao với các cột này: $\langle a_j, r_n \rangle = 0$ với $j \in S_n$ (@thm:hilb-decomposition). Điều này có ba hệ quả.

- Chừng nào $r_n \ne 0$, có một cột có tích vô hướng khác không với $r_n$, vì các cột sinh ra $\mathbb{K}^m$. Vậy mỗi bước chọn một chỉ số mới.
- Cột mới không nằm trong bao tuyến tính của các cột cũ, vì các cột cũ trực giao với $r_n$ còn nó thì không. Vậy các cột đã chọn độc lập tuyến tính, và bài toán bình phương tối thiểu có đúng một nghiệm.
- Sau nhiều nhất $m$ bước, phần dư là $0$.

::: example ex:sprs-pursuit-hand (Hai bước tính bằng tay)
Cho các cột là $a_1 = (1,0,0)$, $a_2 = (0,1,0)$, $a_3 = (0,0,1)$, $a_4 = \frac13(1,2,2)$, và cho $y = (3, 2, 2)$.

Bước 1. Các tích vô hướng của $r_0 = y$ với các cột là $3, 2, 2$ và $\frac13(3 + 4 + 4) = \frac{11}{3}$. Số cuối là lớn nhất, nên $S_1 = \{4\}$. Hình chiếu là $\frac{11}{3} a_4 = \frac{11}{9}(1, 2, 2)$, và $r_1 = \frac19(16, -4, -4)$.

Bước 2. Các tích vô hướng của $r_1$ là $\frac{16}{9}, -\frac49, -\frac49, 0$, nên $S_2 = \{1, 4\}$. Bài toán bình phương tối thiểu có nghiệm chính xác $y = 2a_1 + 3a_4$, nên $r_2 = 0$ và $x^{(2)} = (2, 0, 0, 3)$.

Hệ số của $a_4$ đã đổi từ $\frac{11}{3}$ thành $3$ trong bước thứ hai. Phương pháp cũ hơn gọi là *theo đuổi khớp* giữ hệ số đầu tiên và chỉ trừ đi $\langle a_j, r \rangle a_j$ ở mỗi bước.
:::

::: algorithm alg:sprs-pursuit (Theo đuổi khớp trực giao)
Chương trình mở rộng một cơ sở trực chuẩn `q` của bao tuyến tính của các cột đã chọn bằng một bước Gram-Schmidt cho mỗi cột mới. Các số `t` biểu diễn các cột đã chọn trong cơ sở này, và phép thế ngược cho các hệ số ở cuối.

```go file=examples/C6/sparse/pursuit.go region=pursuit
// Pursuit runs orthogonal matching pursuit on y with the unit columns a,
// for at most k steps, and stops when the residual or its largest product with
// a column has size at most tol.
func Pursuit(a [][]complex128, y []complex128, k int, tol float64) []complex128 {
    r := append([]complex128(nil), y...)
    var set []int           // the chosen columns
    var q, t [][]complex128 // a[set[l]] is the sum of t[l][i] q[i]
    var c []complex128      // c[i] is the product of q[i] and y
    for len(set) < k && Norm(r) > tol {
        best, size := 0, -1.0
        for j := range a {
            if p := cmplx.Abs(Dot(a[j], r)); p > size {
                best, size = j, p
            }
        }
        if size <= tol {
            break // the residual is orthogonal to all columns
        }
        u, row := append([]complex128(nil), a[best]...), []complex128(nil)
        for _, qi := range q {
            p := Dot(qi, u)
            sub(u, p, qi)
            row = append(row, p)
        }
        d := complex(Norm(u), 0)
        for i := range u {
            u[i] /= d
        }
        p := Dot(u, r)
        sub(r, p, u)
        set, q, t, c = append(set, best), append(q, u), append(t, append(row, d)), append(c, p)
    }
    x := make([]complex128, len(a))
    for l := len(set) - 1; l >= 0; l-- { // back substitution
        x[set[l]] = c[l] / t[l][l]
        for i := range l {
            c[i] -= x[set[l]] * t[l][i]
        }
    }
    return x
}
```
:::

Một bước tốn khoảng $2mN$ phép toán cho các tích vô hướng với các cột và $4mn$ cho bước Gram-Schmidt. Vậy $k$ bước tốn khoảng $2kmN$ phép toán khi $k$ nhỏ so với $N$. Chương trình dừng ở một dung sai nhỏ thay vì ở $0$, vì có các sai số làm tròn và có nhiễu trong $y$.

## Khi nào lựa chọn tham lam là đúng

::: theorem thm:sprs-pursuit (Khôi phục chính xác bằng theo đuổi khớp trực giao) {lean="none: the exact recovery by orthogonal matching pursuit needs the algorithm of def:sprs-pursuit, which the Lean files do not model"}
Cho $A$ là một từ điển có độ kết hợp $\mu > 0$. Cho $y = Ax$ với $k = \lVert x \rVert_0 \ge 1$ và
$$ k < \frac12 \Big( 1 + \frac1\mu \Big) . $$ {#eq:sprs-pursuit-condition}
Khi đó theo đuổi khớp trực giao chọn một chỉ số của $\operatorname{supp} x$ trong mỗi bước, và nó dừng sau đúng $k$ bước với $x^{(k)} = x$.
:::

::: proof
Cho $S = \operatorname{supp} x$. Giả sử $S_{n-1} \subseteq S$ và $r_{n-1} \ne 0$. Điều này đúng với $n = 1$. Khi đó $r_{n-1} = Ax - Ax^{(n-1)} = Ac$ với một vectơ $c \ne 0$ có giá trong $S$. Cho $i \in S$ là một chỉ số có $|c_i|$ lớn nhất. Với $i$ này,
$$ |\langle a_i, r_{n-1} \rangle| \ge |c_i| - \sum_{j \in S, \, j \ne i} |c_j| |\langle a_i, a_j \rangle| \ge |c_i| \big( 1 - (k-1)\mu \big) . $$
Với $l \notin S$ ta được $|\langle a_l, r_{n-1} \rangle| \le \sum_{j \in S} |c_j| |\langle a_l, a_j \rangle| \le |c_i| k\mu$. Điều kiện @eq:sprs-pursuit-condition nói rằng $(2k - 1)\mu < 1$, tức là $k\mu < 1 - (k-1)\mu$. Vậy tích vô hướng lớn nhất thuộc về một chỉ số của $S$, và $S_n \subseteq S$.

Các chỉ số được chọn khác nhau, nên phương pháp thực hiện nhiều nhất $k$ bước. Nó không thể dừng sớm hơn. Nếu $r_n = 0$ với $n < k$, thì $x^{(n)}$ là một biểu diễn của $y$ có ít hơn $k$ thành phần khác không, và điều này mâu thuẫn với @thm:sprs-uniqueness. Vậy $S_k = S$. Khi đó chính $x$ có giá trong $S_k$ và phần dư $0$, và vì bài toán bình phương tối thiểu có đúng một nghiệm, $x^{(k)} = x$.
:::

Với các xung và các sóng sin trong $\mathbb{C}^{64}$ ta có $\mu = \frac18$, và điều kiện là $k < 4.5$. Chúng tôi đã chạy chương trình trên $1000$ vectơ ngẫu nhiên có nhiều nhất $4$ thành phần khác không, và nó tìm được tất cả. Với các xung và các côsin, điều kiện là $k < 3.33$. Phương pháp này cũng tìm được phần lớn các vectơ ngẫu nhiên có $10$ thành phần khác không (@fig:sprs-recovery). Nhưng định lý nói về vectơ xấu nhất, và @exr:sprs-greedy-fails cho một từ điển nhỏ mà trong đó một vectơ có hai thành phần khác không đánh lừa phương pháp.

::: check chk:sprs-greedy
1. Các cột của $A$ là một cơ sở trực chuẩn. Theo đuổi khớp trực giao tìm ra những thành phần nào trước?
2. Phần dư sau $n$ bước là gì nếu $n$ cột được chọn đầu tiên sinh ra $\mathbb{K}^m$?
3. @thm:sprs-pursuit cho phép bao nhiêu thành phần khác không với $\mu = 0.05$?
:::
