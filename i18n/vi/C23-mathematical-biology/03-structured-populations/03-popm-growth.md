---
title: Tăng trưởng, cấu trúc và giá trị sinh sản
source: content/C23-mathematical-biology/03-structured-populations/03-popm-growth.md
source_hash: "c07b9eba"
translator: agent
reviewed_by: ""
---

Con bọ đã đổi của @eq:popm-beetle-two quên điểm xuất phát của nó, và tổng của nó tăng khoảng $1.165$ lần mỗi năm. Điểm xuất phát nào cho quần thể lớn nhất sau nhiều năm? Một điểm xuất phát gồm 100 con mới sinh và một điểm xuất phát gồm 100 con cái già cuối cùng cho cùng các tỉ phần, nhưng không cho cùng các tổng. Mục này tìm cả các tỉ phần lẫn các tổng.

## Định lý về sự tăng trưởng

Nhắc lại định lý Perron-Frobenius, @thm:man-perron-frobenius. Một ma trận bất khả quy $A \ge 0$ có [[perron-root|nghiệm Perron]] $\lambda = \rho(A) > 0$, một trị riêng có bội đại số 1 với một vectơ riêng $w > 0$. Nếu $A$ nguyên thủy, mọi trị riêng $\mu$ khác có $\lvert \mu \rvert < \lambda$. Ma trận chuyển vị $A^{\mathsf T}$ cũng bất khả quy, vì đồ thị của nó có cùng các mũi tên theo chiều ngược lại, và nó có cùng các trị riêng. Vậy cũng có một vectơ bên trái $v > 0$ với $v^{\mathsf T} A = \lambda v^{\mathsf T}$. Khi đó $v^{\mathsf T} w > 0$, và ta chuẩn hóa $v$ sao cho $v^{\mathsf T} w = 1$.

::: theorem thm:popm-growth (Sự tăng trưởng của một quần thể có cấu trúc) {lean="none: chứng minh dùng định lý Perron-Frobenius của A2, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $A \ge 0$ là một ma trận bất khả quy cỡ $m \times m$ với nghiệm Perron $\lambda$, vectơ bên phải $w > 0$ và vectơ bên trái $v > 0$ với $v^{\mathsf T} w = 1$. Cho $n_0 \in \mathbb{R}^m$.

1. Nếu $A$ nguyên thủy, thì $\lambda^{-t} A^t \to w v^{\mathsf T}$ khi $t \to \infty$, nên $\lambda^{-t} A^t n_0 \to (v^{\mathsf T} n_0) \, w$. Với mỗi $q$ thỏa mãn $\max \{ \lvert \mu \rvert / \lambda : \mu \ne \lambda \text{ là một trị riêng} \} < q < 1$, có một $C$ với $\lVert \lambda^{-t} A^t - w v^{\mathsf T} \rVert \le C q^t$ với mọi $t \ge 1$ (một giá trị lớn nhất trên tập rỗng các trị riêng được coi là 0).
2. Trong mọi trường hợp, các trung bình hội tụ: $\frac1T \sum_{t=0}^{T-1} \lambda^{-t} A^t \to w v^{\mathsf T}$ khi $T \to \infty$.
3. Với mọi $t$, $v^{\mathsf T} A^t n_0 = \lambda^t \, v^{\mathsf T} n_0$.
:::

::: proof
Đặt $B = A / \lambda$, $P = w v^{\mathsf T}$ và $Q = B - P$. Vì $v^{\mathsf T} w = 1$, ta có $P^2 = w (v^{\mathsf T} w) v^{\mathsf T} = P$. Vì $B w = w$ và $v^{\mathsf T} B = v^{\mathsf T}$, ta có $BP = PB = P$. Vậy $QP = BP - P^2 = 0$ và $PQ = PB - P^2 = 0$. Bằng quy nạp, $B^t = P + Q^t$ với $t \ge 1$: bước quy nạp là
$$ (P + Q^t)(P + Q) = P^2 + PQ + Q^{t-1} (QP) + Q^{t+1} = P + Q^{t+1} . $$

Tiếp theo ta chỉ ra rằng $1$ không phải là một trị riêng của $Q$, và mọi trị riêng $\mu \ne 0$ của $Q$ là một trị riêng của $B$. Cho $Q x = \mu x$ với $x \ne 0$ và $\mu \ne 0$. Khi đó $P x = P Q x / \mu = 0$, nên $B x = P x + Q x = \mu x$. Nếu $\mu = 1$, thì $B x = x$. Trị riêng $1$ của $B$ có bội đại số 1, nên các vectơ riêng của nó là các bội của $w$, và $x = c w$ với $c \ne 0$. Khi đó $P x = c w \ne 0$, mâu thuẫn với $P x = 0$.

1\. Cho $A$ nguyên thủy. Các trị riêng của $B$ khác $1$ có môđun $\lvert \mu \rvert / \lambda < 1$. Theo đoạn vừa rồi, $\rho(Q) \le \max \{ \lvert \mu \rvert / \lambda : \mu \ne \lambda \}$, hoặc $\rho(Q) = 0$. Lấy $q$ như trong phát biểu. Theo công thức Gelfand @thm:man-gelfand, $\lVert Q^t \rVert^{1/t} \to \rho(Q) < q$, nên $\lVert Q^t \rVert \le q^t$ với mọi $t$ đủ lớn, và $\lVert Q^t \rVert \le C q^t$ với mọi $t \ge 1$ với một $C$ nào đó. Vậy $B^t - P = Q^t \to 0$.

2\. Vì $B^t w = w$ và mọi phần tử đều $\ge 0$, ta có $(B^t)_{ij} w_j \le (B^t w)_i = w_i$, nên $(B^t)_{ij} \le w_i / w_j$ với mọi $t$. Vậy các lũy thừa $B^t$ bị chặn, và các lũy thừa $Q^t = B^t - P$ với $t \ge 1$ cũng bị chặn. Vì $1$ không phải là một trị riêng của $Q$, ma trận $I - Q$ khả nghịch, và $\sum_{t=0}^{T-1} Q^t = (I - Q^T)(I - Q)^{-1}$. Mà $B^0 = I$ và $B^t = P + Q^t$ với $t \ge 1$, nên
$$ \frac1T \sum_{t=0}^{T-1} B^t = \frac{T-1}{T} P + \frac1T \sum_{t=0}^{T-1} Q^t = \frac{T-1}{T} P + \frac1T (I - Q^T)(I - Q)^{-1} \to P . $$

3\. $v^{\mathsf T} A^t = \lambda^t v^{\mathsf T}$, sau $t$ bước áp dụng $v^{\mathsf T} A = \lambda v^{\mathsf T}$.
:::

Vậy một quần thể nguyên thủy tăng như $\lambda^t$, với các tỉ phần cố định của $w$. Số $\ln \lambda$ là tốc độ tăng trưởng của nó qua mỗi bước, còn $\lambda$ là hệ số tăng trưởng của nó. Với một ma trận bất khả quy nhưng không nguyên thủy, lần đếm có thể dao động, như với con bọ, nhưng các trung bình của nó theo thời gian thì ổn định. Con bọ cho thấy phần 2 ở dạng đơn giản nhất: $L^3 = I$ cho đúng $\frac13 (I + L + L^2) = w v^{\mathsf T}$, với $w = (6, 3, 1)$ và $v = (1, 2, 6)/18$. Đây là @eq:popm-beetle-mean.

::: definition def:popm-stable-distribution (Phân bố ổn định) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $A$ là một ma trận dự phóng bất khả quy với nghiệm Perron $\lambda$. *Phân bố ổn định* của $A$ là vectơ Perron bên phải $w$ của nó, được chuẩn hóa sao cho $\sum_i w_i = 1$. Nếu các lớp là các tuổi, nó là **phân bố tuổi ổn định**.
:::

::: definition def:popm-reproductive-value (Giá trị sinh sản) {lean="none: một định nghĩa của mô hình, không có mệnh đề nào để kiểm tra"}
Cho $A$ là một ma trận dự phóng bất khả quy với nghiệm Perron $\lambda$. **Giá trị sinh sản** của lớp $i$ là phần tử $v_i$ của vectơ Perron bên trái $v$. Với một ma trận Leslie, ta chuẩn hóa nó sao cho $v_1 = 1$, là giá trị của một con mới sinh.
:::

Theo phần 3 của @thm:popm-growth, tổng giá trị sinh sản $v^{\mathsf T} n(t)$ tăng đúng $\lambda$ lần trong mỗi bước, từ mọi điểm xuất phát. Theo phần 1, điểm xuất phát $n_0$ quyết định cỡ của quần thể về lâu dài chỉ qua số $v^{\mathsf T} n_0$. Vậy giá trị sinh sản của một lớp là trọng số của nó đối với tương lai: $v_i / v_j$ con mới sinh của lớp $j$ dẫn tới cùng một quần thể về lâu dài như một cá thể của lớp $i$.

## Hai vectơ của một ma trận Leslie

::: corollary cor:popm-leslie-vectors (Các vectơ của một ma trận Leslie) {lean="none: chứng minh kiểm tra hai phương trình vectơ riêng bằng các tổng theo tuổi; Mathlib không có ma trận Leslie"}
Cho $L$ là ma trận Leslie @eq:popm-leslie với $s_1, \dots, s_{m-1} > 0$ và $\ell_i f_i > 0$ với một $i$ nào đó, và cho $\lambda$ là nghiệm của @eq:popm-euler-lotka. Đặt
$$ w_i = \ell_i \lambda^{-(i-1)} , \qquad v_i = \frac{\lambda^{i-1}}{\ell_i} \sum_{k=i}^m \ell_k f_k \lambda^{-k} , \qquad \bar T = \sum_{k=1}^m k \, \ell_k f_k \lambda^{-k} . $$ {#eq:popm-leslie-vectors}
Khi đó $L w = \lambda w$, $v^{\mathsf T} L = \lambda v^{\mathsf T}$, $v_1 = 1$ và $v^{\mathsf T} w = \bar T$. Nếu thêm $f_m > 0$, thì $v > 0$ và $w > 0$ là các vectơ Perron của $L$, và giới hạn của các trung bình trong @thm:popm-growth là $(v^{\mathsf T} n_0 / \bar T) \, w$. Nếu $L$ nguyên thủy, đây cũng là giới hạn của $\lambda^{-t} L^t n_0$.
:::

::: proof
Vectơ $w$ là vectơ riêng của @prop:popm-euler-lotka. Với $v$, trước hết ta để ý rằng $v_1 = \sum_k \ell_k f_k \lambda^{-k} = 1$ theo @eq:popm-euler-lotka. Cột $j < m$ của $L$ chứa $f_j$ ở hàng 1 và $s_j$ ở hàng $j + 1$, nên $(v^{\mathsf T} L)_j = v_1 f_j + v_{j+1} s_j$. Vì $\ell_{j+1} = \ell_j s_j$,
$$ v_{j+1} s_j = \frac{\lambda^j s_j}{\ell_{j+1}} \sum_{k > j} \ell_k f_k \lambda^{-k} = \frac{\lambda^j}{\ell_j} \sum_{k > j} \ell_k f_k \lambda^{-k} , $$
và $f_j = \frac{\lambda^j}{\ell_j} \ell_j f_j \lambda^{-j}$. Vậy $(v^{\mathsf T} L)_j = \frac{\lambda^j}{\ell_j} \sum_{k \ge j} \ell_k f_k \lambda^{-k} = \lambda v_j$. Cột $m$ chỉ chứa $f_m$, và $v_m = f_m / \lambda$, nên $(v^{\mathsf T} L)_m = f_m = \lambda v_m$. Tiếp theo,
$$ v^{\mathsf T} w = \sum_{i=1}^m \sum_{k=i}^m \ell_k f_k \lambda^{-k} = \sum_{k=1}^m \sum_{i=1}^k \ell_k f_k \lambda^{-k} = \bar T . $$
Nếu $f_m > 0$, thì $L$ bất khả quy theo @prop:popm-primitive, mọi $w_i > 0$, và mọi $v_i \ge \lambda^{i-1} f_m \lambda^{-m} \ell_m / \ell_i > 0$. Theo @thm:man-perron-frobenius, các vectơ riêng của $\lambda$ là các bội của $w$, và điều tương tự đúng với $v$ và $L^{\mathsf T}$. Khi được chuẩn hóa để $v^{\mathsf T} w = 1$, vectơ bên trái là $v / \bar T$.
:::

Công thức của $v_i$ dễ hiểu khi ta đọc nó như một tổng theo tương lai của một con cái của lớp $i$. Nó đạt tới lớp $k$ với xác suất $\ell_k / \ell_i$, và các con cái nó đẻ ra trong năm đó được tính là $f_k \lambda^{-(k-i+1)}$, tức là được chiết khấu bằng cách chia cho $\lambda$ một lần ứng với mỗi năm cho tới lần đếm của chúng. Số $\bar T$ là tuổi trung bình của các con mẹ tại các lần sinh trong quần thể ổn định. Thật vậy, trong quần thể ổn định, số sinh của năm $t$ từ các con mẹ của lớp $k$ tỉ lệ với $w_k f_k = \ell_k f_k \lambda^{-k} \cdot \lambda$, và các trọng số $\ell_k f_k \lambda^{-k}$ có tổng bằng 1.

::: example ex:popm-three-vectors (Các vectơ của ba lớp)
Với @ex:popm-three-classes, $\lambda = 3/2$, $\ell = (1, 1/2, 1/4)$ và $f = (0, 3, 4.5)$. Các số hạng $\ell_k f_k \lambda^{-k}$ là $0$, $2/3$ và $1/3$. Vậy
$$ w = \big( 1, \tfrac13, \tfrac19 \big) , \qquad v = \Big( 1, \ \frac{3/2}{1/2} \Big( \frac23 + \frac13 \Big), \ \frac{9/4}{1/4} \cdot \frac13 \Big) = (1, 3, 3) , \qquad \bar T = 2 \cdot \frac23 + 3 \cdot \frac13 = \frac73 . $$
Kiểm tra: $v^{\mathsf T} w = 1 + 1 + \frac13 = \frac73$. Phân bố tuổi ổn định là $(9, 3, 1)/13$. Một con cái của lớp thứ hai hoặc lớp thứ ba có giá trị bằng ba con mới sinh. Một điểm xuất phát gồm 100 con mới sinh cho $\lambda^{-t} n(t) \to \frac{100}{7/3} w = (42.9, 14.3, 4.8)$, và một điểm xuất phát gồm 100 con cái của lớp 2 cho gấp ba lần như vậy.

Với con bọ đã đổi, $\lambda = 1.16537$, và @eq:popm-leslie-vectors cho $w = (1, 0.4290, 0.1227)$, $v = (1, 2.3307, 5.1486)$ và $\bar T = 2.6318$. Các hàm `LeslieVectors` và `Perron` của phần ví dụ tính các vectơ này theo hai cách, bằng các công thức tường minh và bằng phương pháp lũy thừa, và phép thử `TestThreeClasses` so sánh chúng.
:::

```go file=examples/C23/structured/perron.go region=perron
// Perron returns the Perron root of an irreducible a >= 0, its right vector w with sum 1
// and its left vector v with v^T w = 1, by the power method for the primitive matrix I + a.
func Perron(a Mat) (lambda float64, w, v []float64) {
    n := len(a)
    b := Add(Identity(n), a, 1)
    w, v = normal(ones(n)), normal(ones(n))
    for range 100000 {
        w1, v1 := normal(MulVec(b, w)), normal(VecMul(v, b))
        d := math.Max(dist(w1, w), dist(v1, v))
        w, v = w1, v1
        if d < 1e-16 {
            break
        }
    }
    for _, x := range MulVec(a, w) {
        lambda += x
    }
    return lambda, w, scale(v, 1/dot(v, w))
}
```

Phương pháp lũy thừa trong `Perron` lặp $I + A$ chứ không lặp $A$. Ma trận $I + A$ nguyên thủy khi $A$ bất khả quy, theo @lem:man-irreducible-positive, và các vectơ Perron của nó là các vectơ Perron của $A$. Vậy phương pháp này cũng dùng được cho con bọ, nơi các lũy thừa của $L$ không hội tụ.

@fig:popm-convergence cho thấy các tỉ phần của con bọ đã đổi trên tam giác của mọi phân bố tuổi. Mọi đường đi đều dần tới $w$, và nó xoay quanh $w$ trên đường đi, vì hai trị riêng kia là số phức.

::: figure fig:popm-convergence {fig=c23-popm-convergence width=0.7}
Các phân bố tuổi của con bọ đã đổi @eq:popm-beetle-two trên tam giác của mọi phân bố của ba lớp. Một đường đi xuất phát tại đỉnh của lớp 3 và đi qua hai đỉnh kia tại $t = 1$ và $t = 2$. Các đường đi khác xuất phát tại tâm và tại trung điểm của cạnh đối diện với đỉnh của lớp 1. Mỗi đường đi theo $t = 0, 1, \dots, 30$. Mọi đường đi đều dần tới phân bố tuổi ổn định $w = (0.6444, 0.2765, 0.0791)$, là chấm đen.
:::

::: pitfall pit:popm-two-scalings (Hai cách chuẩn hóa vectơ bên trái)
Giới hạn $(v^{\mathsf T} n_0) w$ của @thm:popm-growth cần $v^{\mathsf T} w = 1$. Với cách chuẩn hóa $v_1 = 1$ của một ma trận Leslie và $w_1 = 1$, tích này là $\bar T$, không phải 1. Với @ex:popm-three-vectors, $v = (1, 3, 3)$ và $w = (1, 1/3, 1/9)$ cho $v^{\mathsf T} n_0 \, w = 100 w$ với 100 con mới sinh, sai đi một hệ số $\bar T = 7/3$. Giới hạn đúng là $(v^{\mathsf T} n_0 / v^{\mathsf T} w) \, w$ với mọi cách chuẩn hóa.
:::

::: check chk:popm-growth
1. Với ma trận Leslie có $f = (1, 2)$ và $s_1 = 1/2$, tìm $\lambda$, $w$, $v$ với $v_1 = 1$, và $\bar T$.
2. Trong chứng minh của @thm:popm-growth, ở đâu ta dùng tính chất $\lambda$ là một trị riêng đơn?
3. Một quần thể của con bọ đã đổi có 50 con cái trong mỗi lớp. Về lâu dài $\lambda^{-t} N(t)$ lớn bao nhiêu?
:::
