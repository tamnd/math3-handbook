---
title: Một đầu vào
source: content/C24-control-theory/04-stabilization/02-stbz-ackermann.md
source_hash: "c3c5c51f"
translator: agent
reviewed_by: ""
---

Với cây chổi trên chiếc xe, các hệ số của $\det(sI - A - bK)$ là những biểu thức đơn giản theo các độ lợi, và ta đã giải ra từng độ lợi một. Cách này có dùng được cho mọi cặp điều khiển được với một đầu vào hay không, và có một công thức cho $K$ không cần khai triển một định thức hay không?

## Đặt các nghiệm

Cho $b \in \mathbb{R}^n$ là một cột, và cho $\chi_A(s) = \det(sI - A) = s^n + a_1 s^{n-1} + \dots + a_n$. Một hàng $K \in \mathbb{R}^{1 \times n}$ cho vòng kín $A + bK$. Việc chọn $K$ sao cho $\det(sI - A - bK)$ là một đa thức cho trước là **phép đặt cực điểm**: các nghiệm của đa thức này là các cực điểm của vòng kín. Ta viết $\mathcal{C}(A, b) = [b, Ab, \dots, A^{n-1} b]$ như trong @def:ctrb-gramian, và $e_n$ là vectơ đơn vị cuối cùng của $\mathbb{R}^n$.

::: theorem thm:stbz-ackermann (Công thức Ackermann) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $n \ge 1$, cho $(A, b)$ là một cặp điều khiển được với một đầu vào, và cho $p(s) = s^n + p_1 s^{n-1} + \dots + p_n$ là một đa thức monic thực bậc $n$. Khi đó có đúng một hàng $K \in \mathbb{R}^{1 \times n}$ với $\det(sI - A - bK) = p(s)$, cụ thể là
$$ K = -e_n^{\mathsf T} \, \mathcal{C}(A, b)^{-1} \, p(A) . $$ {#eq:stbz-ackermann}
:::

Đa thức $p$ có thể có nghiệm bội và các nghiệm phức theo từng cặp; chỉ các hệ số thực của nó tham gia vào công thức. Công thức này là **công thức Ackermann**. Với luật điều khiển $u = -Kx$ của nhiều sách, dấu trừ của @eq:stbz-ackermann biến mất.

::: proof
Sự tồn tại và tính duy nhất. Theo @thm:ctrb-companion có một ma trận khả nghịch $S$ với $S^{-1} A S = A_c$ và $S^{-1} b = e_n$, trong đó $A_c$ có các số $1$ ngay trên đường chéo, hàng cuối $(-a_n, \dots, -a_1)$, và các số 0 ở mọi chỗ khác. Với một hàng $K$, đặt $\tilde K = KS = (\tilde k_1, \dots, \tilde k_n)$. Khi đó
$$ S^{-1} (A + bK) S = A_c + e_n \tilde K . $$
Ma trận này có cùng dạng với $A_c$, với hàng cuối $(-a_n + \tilde k_1, \dots, -a_1 + \tilde k_n)$. Nó là chuyển vị của ma trận đồng hành $C(q)$ của A2 với $q(s) = s^n + (a_1 - \tilde k_n) s^{n-1} + \dots + (a_n - \tilde k_1)$, và theo @thm:rcf-cyclic-companion đa thức đặc trưng của $C(q)$ là $q$. Một ma trận và chuyển vị của nó có cùng đa thức đặc trưng, và hai ma trận đồng dạng cũng vậy. Vậy $\det(sI - A - bK) = q(s)$, và $q = p$ khi và chỉ khi $\tilde k_j = a_{n+1-j} - p_{n+1-j}$ với $j = 1, \dots, n$. Có đúng một $\tilde K$ thỏa điều này, nên có đúng một $K = \tilde K S^{-1}$ thỏa $\det(sI - A - bK) = p(s)$.

Công thức. Cho $K$ là hàng này và $F = A + bK$, và đặt $p_0 = 1$. Bằng quy nạp theo $k$,
$$ F^k = A^k + \sum_{j=0}^{k-1} A^{k-1-j} \, b K F^j \qquad (k \ge 0) , $$
vì $F^{k+1} = A F^k + bK F^k$. Theo @thm:minp-cayley-hamilton, $p(F) = \chi_F(F) = 0$. Vậy
$$ 0 = p(F) = \sum_{k=0}^{n} p_{n-k} F^k = p(A) + \sum_{i=0}^{n-1} A^i b \, R_i , $$
trong đó mỗi $R_i$ là một hàng gom các số hạng có $A^i b$ đứng trước. Lũy thừa $A^{n-1} b$ chỉ xuất hiện khi $k = n$ và $j = 0$, nên $R_{n-1} = p_0 K = K$. Ở dạng ma trận, $p(A) = -\mathcal{C}(A, b) R$, trong đó $R$ có các hàng $R_0, \dots, R_{n-1}$. Ma trận $\mathcal{C}(A, b)$ khả nghịch theo @thm:ctrb-kalman, nên $\mathcal{C}(A, b)^{-1} p(A) = -R$, và hàng cuối của nó là $-K$. Đây là @eq:stbz-ackermann.
:::

Với $n = 1$, cặp là $(a, b)$ với $b \ne 0$, và $p(s) = s + p_1$. Khi đó $\mathcal{C}(a, b) = b$ và @eq:stbz-ackermann cho $K = -(a + p_1) / b$, nên $a + bK = -p_1$, đúng như phải thế.

::: example ex:stbz-double-integrator (Bộ tích phân kép)
Cho $x_1' = x_2$, $x_2' = u$, tức là
$$ A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} , \qquad b = \begin{bmatrix} 0 \\ 1 \end{bmatrix} . $$
Với $K = (k_1, k_2)$, ma trận $A + bK$ có các hàng $(0, 1)$ và $(k_1, k_2)$, nên $\det(sI - A - bK) = s^2 - k_2 s - k_1$. Với nghiệm kép $-1$ ta cần $p(s) = s^2 + 2s + 1$. Tính bằng tay, $k_1 = -1$ và $k_2 = -2$. Theo công thức, $\mathcal{C}(A, b) = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ là nghịch đảo của chính nó, hàng cuối của nó là $(1, 0)$, và
$$ p(A) = A^2 + 2A + I = \begin{bmatrix} 1 & 2 \\ 0 & 1 \end{bmatrix} , \qquad K = -(1, 0) \, p(A) = (-1, -2) . $$
Vậy luật điều khiển là $u = -x_1 - 2 x_2$.
:::

Với cây chổi trên chiếc xe, @eq:stbz-ackermann cho hai hàng độ lợi của @ex:stbz-cart-gains, và chương trình của chương này kiểm tra điều này bằng số hữu tỉ. Cách chọn thứ ba có các nghiệm phức theo một cặp: $(s^2 + 4s + 8)^2$ có các nghiệm $-2 \pm 2i$, mỗi nghiệm là nghiệm kép, và @eq:stbz-cart-poly cho $k_1 = k_2 = 64 / 9.81 = 6.524$, $k_3 = 48.334$ và $k_4 = 14.524$. @fig:stbz-poles so sánh ba cách chọn.

::: figure fig:stbz-poles {fig=c24-stbz-poles width=0.95}
Cây chổi trên chiếc xe từ $\theta(0) = 0.1$ rad, với chiếc xe đứng yên tại $z = 0$. (a) Các nghiệm của vòng kín: chấm đen cho $-1, -1, -2, -2$, vòng tròn cho $-2 \pm 2i$ và chấm màu nhấn cho $-3$; một số nhỏ cho biết bội của nghiệm. Vòng hở có các nghiệm $0$, $0$ và $\pm 3.132$, không được vẽ. (b) Điều khiển $u(t)$ của ba luật điều khiển, ghi theo các nghiệm của chúng. Các nghiệm nhanh hơn cần một cú đẩy lớn hơn lúc đầu.
:::

```go file=examples/C24/stabilize/stabilize.go region=ackermann
// Ackermann returns K = -e_n^T C(A, b)^{-1} p(A) of eq:stbz-ackermann,
// where p holds p_1, ..., p_n. The value ok is false when b has more than
// one column, p has the wrong length, or the pair is not controllable.
func Ackermann(a, b linsys.Rat, p []*big.Rat) (k linsys.Rat, ok bool) {
    n := len(a)
    c := linsys.CtrbRat(a, b)
    if len(b[0]) != 1 || len(p) != n || linsys.RankRat(c) < n {
        return nil, false
    }
    last := linsys.Block(linsys.InverseRat(c), n-1, n, 0, n)
    k = linsys.MulRat(last, PolyAt(p, a))
    for _, x := range k[0] {
        x.Neg(x)
    }
    return k, true
}
```

## Khi công thức thất bại

Không có tính điều khiển được, $\mathcal{C}(A, b)$ không có nghịch đảo, và một số nghiệm hoàn toàn không dời đi được. Cho
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad b = \begin{bmatrix} 1 \\ 0 \end{bmatrix} . $$
Với mọi hàng $K = (k_1, k_2)$, ma trận $A + bK$ có hàng thứ hai $(0, -1)$, và $\det(sI - A - bK) = (s - 1 - k_1)(s + 1)$. Nghiệm $-1$ ở yên chỗ cũ, nên $p(s) = (s + 2)^2$ nằm ngoài tầm với. Tọa độ thứ hai tuân theo $x_2' = -x_2$ với mọi điều khiển, và tự nó giảm như $e^{-t}$. Tính duy nhất cũng không còn với hai đầu vào: với $x_1' = u_1$, $x_2' = u_2$, cả $K = \operatorname{diag}(-1, -2)$ lẫn độ lợi của @ex:stbz-heymann đều cho đa thức $(s + 1)(s + 2)$.

::: check chk:stbz-ackermann
1. Với bộ tích phân kép, tìm các độ lợi cho các nghiệm $-1 \pm i$, bằng tay và bằng @eq:stbz-ackermann.
2. Cho $n = 1$, $a = 3$ và $b = 2$. $K$ nào cho nghiệm $-5$?
3. Vì sao @eq:stbz-ackermann không cần điều kiện nào về các nghiệm của $p$?
:::
