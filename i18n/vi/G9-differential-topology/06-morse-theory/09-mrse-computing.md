---
title: "Tính toán"
source: content/G9-differential-topology/06-morse-theory/09-mrse-computing.md
source_hash: "951a95ca"
translator: agent
reviewed_by: ""
---

Máy tính có thể dùng chương này theo hai cách. Với một hàm cho bằng công thức, nó có thể tìm mọi điểm tới hạn cùng với chỉ số của chúng. Với một hàm chỉ được biết tại các đỉnh của một lưới thì không có đạo hàm, nhưng có một gradient gồm các mũi tên, và có một phức gồm các ô tới hạn.

## Mọi điểm tới hạn của một hàm trên mặt xuyến

Cho $f$ là một đa thức lượng giác trên $\mathbb{R}^2/(2\pi\mathbb{Z})^2$, tức là một tổng các số hạng $a \cos(jx + ky + \varphi)$. Đạo hàm cấp hai và cấp ba của một số hạng có chuẩn lần lượt không vượt quá $|a|(j^2 + k^2)$ và $|a|(j^2 + k^2)^{3/2}$. Gọi $B$ và $L$ là tổng các cận này lấy theo mọi số hạng. Vậy $\nabla f$ có hằng số Lipschitz $B$, và ma trận Hesse $H$ có hằng số Lipschitz $L$ theo chuẩn toán tử. Ta viết $s(m)$ cho giá trị tuyệt đối nhỏ nhất của một giá trị riêng của $H(m)$.

::: algorithm alg:mrse-critical-points (Các điểm tới hạn của một đa thức lượng giác)
Đầu vào: $f$ và một độ sâu lớn nhất. Bắt đầu với hình vuông $[0, 2\pi]^2$.

1. Cho $m$ là tâm của hình vuông và $R$ là khoảng cách từ $m$ đến một góc. Nếu $|\nabla f(m)| > BR$, bỏ hình vuông này.
2. Nếu $s(m) > 6LR$, đặt $T(x) = x - H(m)^{-1}\nabla f(x)$. Nếu $|T(m) - m| > \frac32 R$, bỏ hình vuông này. Nếu không, lặp $T$ từ $m$, thêm giới hạn $p$ vào danh sách trừ khi nó đã có ở đó, và lưu chỉ số của $H(m)$.
3. Trong mọi trường hợp khác, cắt hình vuông thành bốn và xử lý từng hình. Nếu đã hết độ sâu, dừng lại và báo lỗi.

Đầu ra: các điểm tới hạn cùng với chỉ số của chúng. Kiểm tra: $c_0 - c_1 + c_2 = 0$.
:::

*Tại sao thuật toán đúng.* Nếu hình vuông chứa một điểm tới hạn $q$ thì $|\nabla f(m)| \leq B|m - q| \leq BR$, nên bước 1 không bỏ điểm tới hạn nào. Trong bước 2, cho $x$ nằm trong đĩa bán kính $3R$ quanh $m$. Ở đó $\lVert H(x) - H(m) \rVert \leq 3LR < \frac12 s(m)$. Vậy đạo hàm của $T$, tức là $I - H(m)^{-1}H(x)$, có chuẩn nhỏ hơn $\frac12$. Các điểm bất động của $T$ là các điểm tới hạn của $f$. Nếu hình vuông chứa một điểm như thế, gọi là $q$, thì
$$ |T(m) - m| \leq |T(m) - T(q)| + |q - m| \leq \tfrac12 R + R . $$
Vậy phép thử thứ hai không bỏ điểm tới hạn nào. Nếu $|T(m) - m| \leq \frac32 R$ thì $T$ biến đĩa này vào chính nó, vì $|T(x) - m| \leq \frac12 \cdot 3R + \frac32 R$. Vậy theo nguyên lý ánh xạ co, có đúng một điểm tới hạn $p$ trong đĩa, và sau mỗi bước sai số giảm ít nhất một nửa. Ma trận Hesse không có giá trị riêng $0$ trong đĩa, nên chỉ số của nó tại $p$ và tại $m$ bằng nhau.

*Tại sao thuật toán kết thúc.* Cho $f$ là một hàm Morse khác hằng số. Khi đó $\nabla f$ và $s$ không có không điểm chung. Vậy số lớn hơn trong hai số $|\nabla f|/B$ và $s/(6L)$ có một giá trị nhỏ nhất dương trên mặt xuyến, và các hình vuông với $R$ nhỏ hơn giá trị này không bị cắt nữa. Hàm $\cos x$ có các đường tròn gồm toàn điểm tới hạn, và với hàm này chương trình dừng lại và báo lỗi.

```go file=examples/G9/morse/trig.go region=critical
// CriticalPoints returns all critical points of f on the torus. It fails if
// a square of the given depth passes neither test.
func (f TrigPoly) CriticalPoints(depth int) ([]Critical, error) {
    b2, l3 := f.bounds()
    var list []Critical
    var search func(x, y, h float64, depth int) error
    search = func(x, y, h float64, depth int) error {
        r := h * math.Sqrt2
        g1, g2, a, b, c := f.jet(x, y)
        if math.Hypot(g1, g2) > b2*r {
            return nil // no critical point in the square
        }
        if smin(a, b, c) > 6*l3*r {
            det := a*c - b*b
            step := func(u, v float64) (float64, float64) {
                g1, g2, _, _, _ := f.jet(u, v)
                return u - (c*g1-b*g2)/det, v - (a*g2-b*g1)/det
            }
            u, v := step(x, y)
            if math.Hypot(u-x, v-y) > 1.5*r {
                return nil
            }
            for i := 0; i < 50; i++ {
                u, v = step(u, v)
            }
            list = add(list, Critical{u, v, f.Value(u, v), index(a, b, c)})
            return nil
        }
        if depth == 0 {
            return ErrDegenerate
        }
        for _, s := range [4][2]float64{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}} {
            if err := search(x+s[0]*h/2, y+s[1]*h/2, h/2, depth-1); err != nil {
                return err
            }
        }
        return nil
    }
    err := search(math.Pi, math.Pi, math.Pi, depth)
    return list, err
}
```

Với $\cos x + \cos y$, chương trình tìm được các số $1, 2, 1$. Với chiếc vòng của @ex:mrse-torus, trong đó $R = 1$ và $r = 0.4$, nó tìm được bốn giá trị của bảng với $\sin\alpha = 0.15$, $0.7$ và $1$, với sai số nhỏ hơn $10^{-12}$. Phép tính dùng các số đã làm tròn, nên nó không phải là một chứng minh. Phép kiểm tra bằng $\chi$ sẽ phát hiện nếu mất đúng một điểm.

## Một gradient gồm các mũi tên

Bây giờ cho $K$ là một phức tế bào hữu hạn, chẳng hạn một mặt ghép từ các hình vuông, với các nhóm xích tế bào $C_k$ và các cơ sở của chúng gồm các ô $k$ chiều. Với một ô $k$ chiều $\sigma$ và một ô $(k-1)$ chiều $\tau$, gọi $[\sigma : \tau]$ là hệ số của $\tau$ trong $\partial\sigma$.

::: definition def:mrse-discrete (Gradient rời rạc) {lean="none: Mathlib không có lý thuyết Morse rời rạc"}
Một **gradient rời rạc** trên $K$ là một tập các cặp $(\tau, \sigma)$ gồm hai ô với $\dim\sigma = \dim\tau + 1$ và $[\sigma : \tau] = \pm 1$. Mỗi ô nằm trong nhiều nhất một cặp, và không có lộ trình đóng nào. Một *lộ trình* là một dãy các cặp khác nhau $(\tau_1, \sigma_1), (\tau_2, \sigma_2), \dots, (\tau_l, \sigma_l)$ của tập này, trong đó $[\sigma_i : \tau_{i+1}] \neq 0$ với mọi $i$, và lộ trình là *đóng* nếu $l \geq 2$ và $[\sigma_l : \tau_1] \neq 0$. Một ô không nằm trong cặp nào được gọi là *tới hạn*.
:::

Ta vẽ một cặp bằng một mũi tên từ $\tau$ vào $\sigma$, như trong @fig:mrse-discrete. Một lộ trình đi theo các mũi tên, và nó đi xuống.

::: figure fig:mrse-discrete {fig=g9-mrse-discrete width=0.95}
(a) Một lưới $6 \times 6$ hình vuông trên mặt xuyến với một gradient rời rạc. Các cạnh đối diện được dán với nhau. Các ô tới hạn là một đỉnh, hai cạnh và một hình vuông. (b) Từ hình vuông tới hạn, có hai lộ trình dẫn đến mỗi cạnh tới hạn. Dấu của chúng ngược nhau, nên biên bằng $0$.
:::

Với một ô tới hạn $k$ chiều $\sigma$ và một ô tới hạn $(k-1)$ chiều $\tau$, xét mọi lộ trình có $[\sigma : \tau_1] \neq 0$ và $[\sigma_l : \tau] \neq 0$, và xét cả lộ trình rỗng nếu $[\sigma : \tau] \neq 0$. Gọi $n(\sigma, \tau) \in \mathbb{Z}$ là tổng các trọng số
$$ [\sigma : \tau_1] \cdot \prod_{i=1}^{l} \bigl( -[\sigma_i : \tau_i] \, [\sigma_i : \tau_{i+1}] \bigr) , \qquad \tau_{l+1} = \tau , $$ {#eq:mrse-path-weight}
của chúng, trong đó lộ trình rỗng có trọng số $[\sigma : \tau]$.

::: theorem thm:mrse-discrete (Phức gồm các ô tới hạn) {lean="none: Mathlib không có lý thuyết Morse rời rạc"}
Gọi $M_k$ là nhóm abel tự do trên tập các ô tới hạn $k$ chiều. Các ánh xạ $\sigma \mapsto \sum_\tau n(\sigma, \tau)\, \tau$ làm cho $M$ trở thành một phức xích, và $H_k(M) \cong H_k(K; \mathbb{Z})$ với mọi $k$.
:::

::: proof
Gọi $L_k$ là nhóm sinh bởi các ô $k$ chiều là ô dưới của một cặp, và $U_k$ là nhóm sinh bởi các ô $k$ chiều là ô trên của một cặp. Vậy $C_k = M_k \oplus U_k \oplus L_k$. Gọi $A \colon U_{k+1} \to L_k$ là hợp của $\partial$ và phép chiếu lên $L_k$, và gọi $P \colon L_k \to U_{k+1}$ là ánh xạ cho bởi $P(\tau) = [\sigma : \tau]\, \sigma$ với mỗi cặp $(\tau, \sigma)$. Khi đó
$$ AP(\tau) = \tau - N(\tau) , \qquad N(\tau) = -\sum_{\tau' \neq \tau} [\sigma : \tau] \, [\sigma : \tau'] \, \tau' , $$
trong đó $\tau'$ chạy qua các ô dưới. Mỗi số hạng của $N^i(\tau)$ ứng với một lộ trình gồm $i + 1$ cặp. Không có lộ trình đóng, nên các cặp của một lộ trình đều khác nhau, và $N^i = 0$ khi $i$ đủ lớn. Do đó $AP$ khả nghịch. Ánh xạ $P$ cũng khả nghịch, và $A^{-1} = P \sum_i N^i$.

Đặt $E_k = U_k + \partial U_{k+1} \subseteq C_k$. Đây là một phức con của $C$. Ta khẳng định rằng $C_k = M_k \oplus E_k$ và $E$ có đồng điều bằng $0$. Cho $x \in C_k$, và trừ đi $\partial A^{-1}(l)$, trong đó $l$ là phần của $x$ trong $L_k$. Phần còn lại nằm trong $M_k \oplus U_k$. Vậy $C_k = M_k + E_k$. Nếu $u + \partial u' \in M_k$ với $u \in U_k$ và $u' \in U_{k+1}$ thì phần của nó trong $L_k$ là $A(u') = 0$. Vậy $u' = 0$, và $u \in M_k \cap U_k$ bằng $0$. Để tính đồng điều, cho $u + \partial u' \in E_k$ là một chu trình. Khi đó $\partial u = 0$, nên $A(u) = 0$ và $u = 0$. Chu trình $\partial u'$ là một biên trong $E$.

Theo dãy khớp dài, $C \to C/E$ cảm sinh các đẳng cấu của đồng điều. Các ô tới hạn là một cơ sở của $C/E$. Với một ô tới hạn $\sigma$, gọi $l$ là phần của $\partial\sigma$ trong $L$. Theo modulo $E$, $\partial\sigma$ là phần trong $M$ của $\partial\sigma - \partial P\sum_i N^i(l)$. Khi ta viết biểu thức này ra, mỗi số hạng ứng với một lộ trình, và hệ số của nó là @eq:mrse-path-weight.
:::

Vậy số các ô tới hạn thỏa mãn các bất đẳng thức của @thm:mrse-inequalities, với cùng chứng minh. Với một phức CW chính quy, Forman chứng minh nhiều hơn: $K$ tương đương đồng luân với một phức CW có một ô $k$ chiều cho mỗi ô tới hạn $k$ chiều [@forman1998]. Ta không chứng minh điều này.

## Một gradient rời rạc từ các độ cao

Cho $K$ là một mặt đóng ghép từ các hình vuông. Bốn góc của mỗi hình vuông khác nhau, và hai đỉnh được nối bởi nhiều nhất một cạnh. Cho $h$ là một hàm trên các đỉnh với các giá trị khác nhau. Mỗi cạnh và mỗi hình vuông thuộc về đỉnh cao nhất của nó. Với mỗi đỉnh $v$, ta xử lý các cạnh và các hình vuông thuộc về $v$.

::: algorithm alg:mrse-discrete-gradient (Các cặp từ các giá trị tại đỉnh)
Đầu vào: một mặt $K$ ghép từ các hình vuông như trên, và các số khác nhau $h(v)$ cho các đỉnh của nó. Với mỗi đỉnh $v$, làm các bước sau.

1. Nếu không có cạnh nào thuộc về $v$ thì $v$ là ô tới hạn. Nếu có, ghép $v$ với cạnh nối đến đỉnh kề thấp nhất, và gọi cạnh này là *đã xong*.
2. Chừng nào còn một hình vuông của $v$ chưa được ghép và có đúng một cạnh thuộc về $v$ mà chưa xong: ghép hình vuông với cạnh này, và gọi cạnh này là đã xong.
3. Nếu còn một cạnh của $v$ chưa xong, lấy cạnh có đầu kia thấp nhất. Cạnh này là ô tới hạn. Gọi nó là đã xong và quay lại bước 2.

Đầu ra: các cặp. Các hình vuông không được ghép là các ô tới hạn.
:::

*Tại sao không có lộ trình đóng.* Ô $\tau_{i+1}$ nằm trong $\sigma_i$, và $\sigma_i$ và $\tau_i$ thuộc về cùng một đỉnh. Vậy đỉnh cao nhất không thể đi lên dọc theo một lộ trình. Trong một lộ trình đóng, mọi ô sẽ thuộc về cùng một đỉnh $v$. Lộ trình không thể dùng cặp gồm $v$ và cạnh của nó, vì đầu kia của cạnh này thấp hơn. Khi một hình vuông của $v$ được ghép với $\tau$, cạnh kia của nó tại $v$ đã xong từ trước. Vậy dọc theo một lộ trình, mỗi cạnh đã xong trước cạnh đứng ngay trước nó, và lộ trình không thể đóng.

Các cạnh đi xuống từ $v$ chia thành các nhóm: hai cạnh kề nhau thuộc cùng một nhóm nếu hình vuông của chúng thuộc về $v$. Nếu mọi cạnh và mọi hình vuông quanh $v$ đều thuộc về $v$ thì có một hình vuông tới hạn, là dạng rời rạc của một điểm cực đại. Nếu có $g \geq 1$ nhóm và không phải mọi hình vuông đều thuộc về $v$ thì có $g - 1$ cạnh tới hạn. Một điểm yên ngựa thông thường có $g = 2$, và yên ngựa khỉ có $g = 3$. Số các ô tới hạn cho $\chi(K)$, như với một hàm Morse.

Hàm tiếp theo tính $\partial\sigma$ trong phức gồm các ô tới hạn. Đây là chứng minh của @thm:mrse-discrete viết thành chương trình: chừng nào còn có một ô dưới $\tau$, hàm trừ đi một bội của biên của ô được ghép với $\tau$.

```go file=examples/G9/morse/discrete.go region=boundary
// Boundary returns the boundary of the critical cell s in the complex of the
// critical cells: the signed numbers of paths to each critical cell.
func (k *Complex) Boundary(pair []int, s int) map[int]int {
    chain := map[int]int{} // the coefficients that wait
    var queue []int
    push := func(cell, times int) {
        for _, f := range k.Bd[cell] {
            chain[f.Cell] += times * f.Sign
            queue = append(queue, f.Cell)
        }
    }
    push(s, 1)
    for len(queue) > 0 {
        t := queue[0]
        queue = queue[1:]
        c, up := chain[t], pair[t]
        if c == 0 || up < 0 {
            continue
        }
        if k.Dim[up] < k.Dim[t] {
            delete(chain, t) // t is the upper cell of a pair
            continue
        }
        for _, f := range k.Bd[up] {
            if f.Cell == t {
                push(up, -c*f.Sign) // now the coefficient of t is 0
                break
            }
        }
    }
    for t, c := range chain {
        if c == 0 {
            delete(chain, t)
        }
    }
    return chain
}
```

Các phép thử lấy các độ cao ngẫu nhiên trên một mặt xuyến gồm $20 \times 20$ hình vuông, trên một chai Klein và trên mặt ngoài của một chiếc hộp. Có nhiều ô tới hạn: trong ví dụ đầu có $73$ đỉnh, $118$ cạnh và $45$ hình vuông. Đồng điều tính từ phức của chúng có các số Betti $1, 2, 1$ với mặt xuyến và $1, 0, 1$ với chiếc hộp, đúng như phải có. Với chai Klein, các số này là $1, 2, 1$ trên $\mathbb{Z}/2$ và $1, 1, 0$ trên $\mathbb{Z}/3$. Với độ cao trơn $\cos x + 1.1\cos y$, dịch đi một ít, trên $40 \times 40$ hình vuông, chỉ có bốn ô là tới hạn.

::: check chk:mrse-computing
1. Trong bước 2 của @alg:mrse-critical-points, ta có thể thay phép thử $s(m) > 6LR$ bằng $s(m) > 0$. Khi đó điều gì có thể sai?
2. Một đường tròn gồm $n$ đỉnh và $n$ cạnh. Hãy mô tả một gradient rời rạc với một đỉnh tới hạn và một cạnh tới hạn. Tại sao không thể có một gradient rời rạc không có ô tới hạn nào?
3. Hai đỉnh của một lưới có cùng độ cao. Làm thế nào để vẫn dùng được @alg:mrse-discrete-gradient?
:::
