---
title: Bậc modulo 2 và định lý Brouwer
source: content/G4-manifolds/04-partitions-whitney/07-pou-degree-mod-2.md
source_hash: "3711d9d0"
translator: agent
reviewed_by: ""
---

Ánh xạ $z \mapsto z^3$ của đường tròn, viết trong ký hiệu số phức, phủ đường tròn ba lần. Mỗi điểm có ba nghịch ảnh, và mỗi giá trị chính quy của một ánh xạ ở gần đó có một số lẻ nghịch ảnh. Mục này chứng minh rằng tính chẵn lẻ của số nghịch ảnh là một bất biến của đồng luân trơn. Mục này dùng bất biến đó để chứng minh rằng ánh xạ đồng nhất của một mặt cầu không đồng luân với một ánh xạ hằng, và rằng mỗi ánh xạ liên tục từ một quả cầu đóng vào chính nó có một điểm bất động.

## Đa tạp compact một chiều

Lập luận về tính chẵn lẻ dựa trên một sự kiện về đường cong: một đường cong compact có một số chẵn đầu mút.

::: proposition prop:pou-one-manifolds (Đa tạp compact một chiều) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi đa tạp trơn $1$ chiều compact liên thông có biên đều vi phôi với đường tròn $S^1$ hoặc với đoạn $[0, 1]$. Vậy biên của mỗi đa tạp trơn $1$ chiều compact có biên có một số chẵn điểm.
:::

::: proof
Ta đưa ra một phác thảo gồm ba bước; [@milnor1965, Appendix] có đầy đủ chi tiết.

1. Đặt một tích trong lên mỗi đường thẳng tiếp xúc, phụ thuộc trơn vào điểm, bằng một phân hoạch đơn vị như trong @sec:pou-uses. Khi đó mỗi điểm có một tham số hóa theo độ dài cung, tức là một ánh xạ $\gamma$ từ một khoảng, với $\lVert \gamma' \rVert = 1$, là một vi phôi lên một tập mở.
2. Có thể so sánh hai tham số hóa theo độ dài cung có ảnh giao nhau. Trong các tham số, tập nơi chúng trùng nhau là một hoặc hai khoảng, và trên mỗi khoảng các tham số sai khác nhau một phép tịnh tiến hoặc một phép đối xứng. Nếu đó là một khoảng, hai tham số hóa ghép lại thành một tham số hóa trên một khoảng dài hơn. Nếu đó là hai khoảng, hợp của các ảnh là một đường tròn.
3. Lấy một tham số hóa theo độ dài cung không thể mở rộng thêm. Nếu không có đường tròn nào xuất hiện, độ dài của nó hữu hạn do tính compact, và mỗi đầu trong hai đầu của nó hội tụ về một điểm biên của đa tạp. Vậy đa tạp là một cung, có hai điểm biên.

Khẳng định thứ hai suy ra từ đây, vì một đa tạp compact có hữu hạn thành phần liên thông, và mỗi thành phần có $0$ hoặc $2$ điểm biên.
:::

## Đếm nghịch ảnh

Từ đây trở đi $M$ và $N$ là các đa tạp trơn có cùng số chiều $n$, với $M$ compact và không có biên, và $F \colon M \to N$ là một ánh xạ trơn.

::: lemma lem:pou-stack (Chồng đĩa hát) {lean="none: chứng minh cần định lý hàm ngược cho đa tạp, mà Mathlib không có"}
Cho $y$ là một giá trị chính quy của $F$. Khi đó $F^{-1}(y)$ hữu hạn, chẳng hạn $\{ p_1, \dots, p_k \}$, và $y$ có một lân cận mở $V$ sao cho $F^{-1}(V)$ là hợp rời của các tập mở $U_1, \dots, U_k$, mỗi tập được $F$ biến một cách vi phôi lên $V$. Nói riêng, mỗi điểm của $V$ là một giá trị chính quy có đúng $k$ nghịch ảnh.
:::

::: proof
Tại mỗi $p \in F^{-1}(y)$ vi phân $dF_p$ là toàn ánh, nên nó là một đẳng cấu giữa hai không gian có số chiều $n$. Theo định lý hàm ngược (@thm:tgt-inverse-function), $F$ biến một lân cận mở của $p$ một cách vi phôi lên một lân cận mở của $y$. Nói riêng, $p$ là điểm duy nhất của $F^{-1}(y)$ ở gần $p$. Vậy $F^{-1}(y)$ là một tập con đóng của không gian compact $M$ có mọi điểm đều cô lập, nên nó hữu hạn. Lấy các lân cận $U'_i$ như vậy của các $p_i$, đôi một rời nhau, được biến lên các $V_i$. Tập $F(M \setminus \bigcup_i U'_i)$ compact và không chứa $y$. Cho $V$ là giao của các $V_i$ với phần bù của tập compact này, và $U_i = U'_i \cap F^{-1}(V)$.
:::

Vậy số $\# F^{-1}(y)$ là hằng địa phương trên tập các giá trị chính quy. Nó có thể thay đổi tại một giá trị tới hạn. Với hàm độ cao $(x, y) \mapsto y$ của đường tròn $S^1$, số nghịch ảnh bằng $2$ giữa các giá trị tới hạn $\pm 1$ và bằng $0$ bên ngoài chúng. Vậy nó nhảy một lượng $2$ tại mỗi giá trị tới hạn. Tính chẵn lẻ không đổi, và bổ đề tiếp theo cho thấy vì sao.

::: lemma lem:pou-homotopy-count (Tính bất biến đồng luân của tính chẵn lẻ) {lean="none: chứng minh cần phân loại các đa tạp compact một chiều, mà thư viện này chưa phát biểu"}
Cho $F, G \colon M \to N$ đồng luân trơn với nhau, và cho $y$ là một giá trị chính quy của cả hai. Khi đó $\# F^{-1}(y) \equiv \# G^{-1}(y) \pmod 2$.
:::

::: proof
Lấy một đồng luân trơn $H \colon M \times \mathbb{R} \to N$ từ $F$ đến $G$, bằng $F$ khi $t \le 1/3$ và bằng $G$ khi $t \ge 2/3$, như trong @sec:pou-transversality. Theo @lem:pou-stack, $y$ có một lân cận $V$ gồm các giá trị chính quy của $F$ và $G$, trên đó cả hai số đếm đều không đổi. Theo @thm:pou-sard, $V$ chứa một giá trị chính quy $z$ của $H$. Vậy ta có thể thay $y$ bằng $z$, và giả sử thêm rằng $y$ cũng là một giá trị chính quy của $H$.

Khi đó $H^{-1}(y)$ là một đa tạp con nhúng của $M \times \mathbb{R}$ có số chiều $1$ (@thm:sie-regular-level-set), và là một tập con đóng. Với $t < 1/3$ nó là tập $F^{-1}(y) \times (-\infty, 1/3)$, một hợp hữu hạn các đường thẳng đứng, và với $t > 2/3$ nó là $G^{-1}(y) \times (2/3, \infty)$. Vậy phần $W = H^{-1}(y) \cap \big( M \times [0, 1] \big)$ là một đa tạp compact $1$ chiều có biên, và biên của nó là
$$ \partial W = \big( F^{-1}(y) \times \{ 0 \} \big) \cup \big( G^{-1}(y) \times \{ 1 \} \big) . $$
Theo @prop:pou-one-manifolds, tập này có một số chẵn điểm.
:::

Chứng minh ghép các nghịch ảnh thành từng cặp: mỗi cung của $W$ nối hai nghịch ảnh, hoặc hai ở đáy, hoặc hai ở đỉnh, hoặc mỗi đầu một. Các cung quay ngược lại là nơi số đếm thay đổi một lượng $2$.

Để so sánh hai giá trị chính quy của cùng một ánh xạ, ta dời giá trị này sang giá trị kia bằng một vi phôi.

::: lemma lem:pou-homogeneity (Tính thuần nhất) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $N$ là một đa tạp trơn liên thông và $y, z \in N$. Khi đó có một vi phôi $\phi \colon N \to N$ đồng luân trơn với ánh xạ đồng nhất, với $\phi(y) = z$.
:::

::: proof
Ta nói $y$ và $z$ có quan hệ với nhau khi có một $\phi$ như vậy. Đây là một quan hệ tương đương, nhờ phép hợp và phép lấy nghịch đảo các vi phôi. Ta chứng minh rằng mỗi lớp tương đương là mở; khi đó mỗi lớp cũng đóng, vì nó là phần bù của các lớp khác, và chỉ có một lớp vì $N$ liên thông.

Cho $y \in N$, và lấy một bản đồ có tâm tại $y$ mà ảnh chứa quả cầu $B_3$. Cho $\beta = b_{1,2}$ là hàm bướu của @eq:pou-bump-rn, và $L$ là một cận trên của $\lVert \nabla \beta \rVert$. Với $\lVert \mathbf{v} \rVert < \min(1, 1/L)$ và $s \in [0, 1]$, đặt $\phi_s(\mathbf{x}) = \mathbf{x} + s \beta(\mathbf{x}) \mathbf{v}$. Khi đó $\phi_s$ là ánh xạ đồng nhất bên ngoài $B_2$, và $\phi_1(\mathbf{0}) = \mathbf{v}$.

Mỗi $\phi_s$ là đơn ánh: nếu $\phi_s(\mathbf{x}) = \phi_s(\mathbf{x}')$ thì $\lVert \mathbf{x} - \mathbf{x}' \rVert = s \lvert \beta(\mathbf{x}) - \beta(\mathbf{x}') \rvert \lVert \mathbf{v} \rVert \le L \lVert \mathbf{v} \rVert \lVert \mathbf{x} - \mathbf{x}' \rVert$, và điều này buộc $\mathbf{x} = \mathbf{x}'$. Định thức Jacobi của nó là $1 + s \nabla\beta(\mathbf{x}) \cdot \mathbf{v} > 0$, nên nó là một vi phôi địa phương. Nó biến $B_2$ vào $B_2$, vì $\beta(\mathbf{x}) \le L(2 - \lVert \mathbf{x} \rVert)$, và ảnh của $B_2$ vừa mở vừa đóng trong tập liên thông $B_2$. Vậy $\phi_s$ là một vi phôi của $\mathbb{R}^n$. Chuyển sang $N$ qua bản đồ và mở rộng bằng ánh xạ đồng nhất, $\phi_1$ trở thành một vi phôi của $N$ dời $y$ tới điểm có tọa độ $\mathbf{v}$. Ánh xạ $(p, t) \mapsto \phi_{h(t)}(p)$, với hàm bậc thang $h$ của @eq:pou-step, là một đồng luân trơn từ ánh xạ đồng nhất đến $\phi_1$. Vậy mọi điểm gần $y$ đều có quan hệ với $y$.
:::

## Bậc modulo 2

::: theorem thm:pou-mod2-degree (Bậc modulo 2 được xác định tốt) {lean="none: chứng minh cần định lý Sard cho đa tạp, mà Mathlib không có"}
Cho $M$ là một đa tạp trơn $n$ chiều compact không có biên, $N$ là một đa tạp trơn $n$ chiều liên thông, và $F \colon M \to N$ là một ánh xạ trơn. Khi đó tính chẵn lẻ của $\# F^{-1}(y)$ là như nhau với mọi giá trị chính quy $y$ của $F$. Nếu $G$ đồng luân trơn với $F$ thì $G$ cho cùng tính chẵn lẻ đó.
:::

::: proof
Cho $y$ và $z$ là các giá trị chính quy của $F$. Lấy $\phi$ như trong @lem:pou-homogeneity với $\phi(y) = z$. Nếu $K$ là một đồng luân trơn từ ánh xạ đồng nhất của $N$ đến $\phi$ thì $(p, t) \mapsto K\big( F(p), t \big)$ là một đồng luân trơn từ $F$ đến $\phi \circ F$. Nghịch ảnh của $z$ qua $\phi \circ F$ là $F^{-1}(y)$, và $z$ là một giá trị chính quy của $\phi \circ F$, vì $\phi$ là một vi phôi. Theo @lem:pou-homotopy-count áp dụng cho $F$ và $\phi \circ F$ tại giá trị $z$,
$$ \# F^{-1}(z) \equiv \# (\phi \circ F)^{-1}(z) = \# F^{-1}(y) \pmod 2 . $$
Với khẳng định thứ hai, lấy một giá trị $y$ chính quy với cả $F$ lẫn $G$; giá trị này tồn tại theo @thm:pou-sard, vì hợp của hai tập có độ đo không cũng có độ đo không. Khi đó ta áp dụng được @lem:pou-homotopy-count.
:::

::: definition def:pou-mod2-degree (Bậc modulo 2) {lean="none: thư viện này chưa có bậc modulo 2"}
Trong tình huống của @thm:pou-mod2-degree, **bậc modulo 2** của $F$ là số $\deg_2 F \in \{ 0, 1 \}$ thỏa $\deg_2 F \equiv \# F^{-1}(y) \pmod 2$ với mọi giá trị chính quy $y$ của $F$.
:::

Một vài ví dụ, với $n \ge 1$:

1. Ánh xạ đồng nhất của $M$, với $M$ compact và liên thông, có $\deg_2 = 1$: mỗi điểm là một giá trị chính quy có một nghịch ảnh.
2. Một ánh xạ hằng $F = c$ có $\deg_2 F = 0$: mỗi điểm $y \ne c$ là một giá trị chính quy không có nghịch ảnh nào.
3. Ánh xạ $z \mapsto z^k$ của $S^1$ có $\deg_2 = k \bmod 2$: mỗi điểm có $\lvert k \rvert$ nghịch ảnh, tất cả đều chính quy khi $k \ne 0$.
4. Ánh xạ thương $S^2 \to \mathbb{R}P^2$ có $\deg_2 = 0$: mỗi điểm có hai nghịch ảnh.

Theo các ví dụ 1 và 2, ánh xạ đồng nhất của một đa tạp compact liên thông có số chiều dương không đồng luân trơn với một ánh xạ hằng.

Với một ánh xạ $F \colon S^1 \to S^1$, phép đếm có thể được làm tinh hơn. Tại một điểm chính quy $p$, vi phân $dF_p$ hoặc giữ nguyên hoặc đảo ngược chiều của đường tròn; ta đếm $+1$ hoặc $-1$ tương ứng. Số đếm có dấu của $F^{-1}(y)$ không phụ thuộc vào giá trị chính quy $y$, và nó là bậc nguyên, tức là số lần $F$ quấn đường tròn quanh chính nó. Chương 10 định nghĩa bậc này cho các ánh xạ giữa các đa tạp định hướng có số chiều bất kỳ. @fig:pou-degree cho thấy một ánh xạ bậc $1$ có các nếp gấp.

::: figure fig:pou-degree {fig=g4-pou-degree width=1.0}
Một ánh xạ $F \colon S^1 \to S^1$ bậc $1$ gấp ngược lại hai lần, vẽ dưới dạng góc $F(\theta) = \theta + 1.6 \sin 2\theta$ trên $\theta \in [0, 2\pi]$. Các giá trị của $F$ nằm trong $[0, 2\pi]$. (a) Đồ thị cùng các đường nằm ngang ứng với hai giá trị chính quy $y_1 = 3$ và $y_2 = 1.5$. Các nghịch ảnh được đánh dấu, tô đặc nơi $F$ tăng và để rỗng nơi nó giảm. (b) Cùng các nghịch ảnh đó trên đường tròn nguồn, với dấu của $F'$: $y_1$ có $1$ nghịch ảnh và $y_2$ có $3$, cả hai đều lẻ, và cả hai số đếm có dấu đều bằng $1$.
:::

::: algorithm alg:pou-degree (Bậc của một ánh xạ của đường tròn)
Đầu vào: một ánh xạ trơn $F$ của $S^1$ cho theo góc, một giá trị $y$, và một số $m$ điểm mẫu.

1. Với $i = 0, \dots, m$ đặt $\theta_i = 2\pi i/m$ và $d_i = F(\theta_i) - y$, rút gọn về khoảng $(-\pi, \pi]$.
2. Với mỗi $i < m$ mà $d_i$ và $d_{i+1}$ trái dấu và $\lvert d_{i+1} - d_i \rvert < \pi$, đếm một nghịch ảnh trong $[\theta_i, \theta_{i+1}]$, với dấu $+1$ nếu $d_{i+1} > d_i$ và $-1$ trong trường hợp ngược lại.
3. Báo cáo số nghịch ảnh và tổng các dấu.

Đầu ra: số $\# F^{-1}(y)$, tính chẵn lẻ $\deg_2 F$ của nó, và bậc nguyên.
:::

Điều kiện $\lvert d_{i+1} - d_i \rvert < \pi$ bỏ qua bước nhảy của hiệu đã rút gọn từ $\pi$ sang $-\pi$, vốn không phải là một nghịch ảnh. Với $m$ đủ lớn, mỗi nghịch ảnh của một giá trị chính quy được đếm đúng một lần. Gói `examples/G4/whitney` chạy thuật toán trên ánh xạ của @fig:pou-degree, tại nhiều giá trị $y$, và phép thử của gói kiểm tra rằng các số đếm đều lẻ và các số đếm có dấu đều bằng $1$.

```go file=examples/G4/whitney/degree.go region=degree
// Reduce returns the angle x reduced to the interval (-pi, pi].
func Reduce(x float64) float64 {
    x = math.Mod(x+math.Pi, 2*math.Pi)
    if x <= 0 {
        x += 2 * math.Pi
    }
    return x - math.Pi
}

// Count counts the preimages of the value y under a map f of the circle, given on angles, from m samples. A
// preimage is a sign change of d(t) = f(t) - y reduced to (-pi, pi], with no jump across pi. It returns the number
// of preimages and the sum of their signs, +1 where f increases and -1 where it decreases.
func Count(f func(float64) float64, y float64, m int) (count, signed int) {
    prev := Reduce(f(0) - y)
    for i := 1; i <= m; i++ {
        t := 2 * math.Pi * float64(i) / float64(m)
        d := Reduce(f(t) - y)
        if math.Abs(d-prev) < math.Pi && ((prev < 0 && d >= 0) || (prev >= 0 && d < 0)) {
            count++
            if d > prev {
                signed++
            } else {
                signed--
            }
        }
        prev = d
    }
    return count, signed
}

// Folded is the map of the circle with the lift F(t) = t + 1.6 sin 2t, of degree 1 with two folds.
func Folded(t float64) float64 { return t + 1.6*math.Sin(2*t) }

// Power returns the map z -> z^k of the circle, on angles t -> kt.
func Power(k int) func(float64) float64 {
    return func(t float64) float64 { return float64(k) * t }
}
```

## Phép co rút và định lý Brouwer

Cho $\bar{B}^n$ là quả cầu đơn vị đóng của $\mathbb{R}^n$, một đa tạp trơn có biên $S^{n-1}$ (@ex:smf-closed-ball). Một ánh xạ trên $\bar{B}^n$ là trơn khi gần mỗi điểm nó mở rộng được thành một ánh xạ trơn, như trong Chương 1.

::: proposition prop:pou-no-retraction (Không có phép co rút từ quả cầu) {lean="none: chứng minh cần định lý rằng bậc modulo 2 được xác định tốt, mà thư viện này chưa phát biểu"}
Không có ánh xạ trơn $r \colon \bar{B}^n \to S^{n-1}$ nào thỏa $r(\mathbf{x}) = \mathbf{x}$ với mọi $\mathbf{x} \in S^{n-1}$.
:::

Một ánh xạ từ một không gian lên một tập con, giữ cố định mỗi điểm của tập con đó, là một **phép co rút**. Mệnh đề nói rằng mặt cầu không phải là một co rút trơn của quả cầu.

::: proof
Với $n = 1$, quả cầu $[-1, 1]$ liên thông còn $S^0 = \{ \pm 1 \}$ thì không, nên thậm chí không có ánh xạ liên tục nào từ quả cầu lên $S^0$. Cho $n \ge 2$, và giả sử $r$ tồn tại. Đặt
$$ H(\mathbf{x}, t) = r\big( h(t) \mathbf{x} \big) , \qquad \mathbf{x} \in S^{n-1}, \ t \in \mathbb{R} , $$
với hàm bậc thang $h$ của @eq:pou-step. Ánh xạ này trơn, vì $h(t)\mathbf{x}$ nằm trong quả cầu và $r$ trơn ở đó. Ta có $H(\mathbf{x}, 0) = r(\mathbf{0})$ là hằng, và $H(\mathbf{x}, 1) = r(\mathbf{x}) = \mathbf{x}$. Vậy ánh xạ đồng nhất của $S^{n-1}$ đồng luân trơn với một ánh xạ hằng. Nhưng $\deg_2$ của ánh xạ đồng nhất bằng $1$ và $\deg_2$ của một ánh xạ hằng bằng $0$, theo @thm:pou-mod2-degree, vì $S^{n-1}$ compact, liên thông và có số chiều $n - 1 \ge 1$.
:::

::: theorem thm:pou-brouwer (Định lý điểm bất động Brouwer) {lean="none: Mathlib không có định lý điểm bất động Brouwer"}
Mỗi ánh xạ liên tục $f \colon \bar{B}^n \to \bar{B}^n$ có một điểm bất động.
:::

Đây là **định lý điểm bất động Brouwer** [@brouwer1911]. Chứng minh biến một ánh xạ không có điểm bất động thành một phép co rút, như trong @fig:pou-retraction.

::: figure fig:pou-retraction {fig=g4-pou-retraction width=0.6}
Phép co rút trong chứng minh của @thm:pou-brouwer. Nếu $g(\mathbf{x}) \ne \mathbf{x}$ với mọi $\mathbf{x}$, tia từ $g(\mathbf{x})$ qua $\mathbf{x}$ cắt đường tròn tại một điểm $r(\mathbf{x})$. Hình vẽ ba điểm $\mathbf{x}$ cùng các tia của chúng; một điểm $\mathbf{x}$ trên đường tròn là ảnh $r(\mathbf{x})$ của chính nó.
:::

::: proof
Trước hết cho $g \colon \bar{B}^n \to \bar{B}^n$ trơn, và giả sử $g(\mathbf{x}) \ne \mathbf{x}$ với mọi $\mathbf{x}$. Đặt $\mathbf{u} = \mathbf{x} - g(\mathbf{x})$, và đặt $r(\mathbf{x}) = \mathbf{x} + t \mathbf{u}$, trong đó $t \ge 0$ là nghiệm của $\lVert \mathbf{x} + t\mathbf{u} \rVert^2 = 1$:
$$ t(\mathbf{x}) = \frac{-\mathbf{x} \cdot \mathbf{u} + \sqrt{(\mathbf{x} \cdot \mathbf{u})^2 + \lVert \mathbf{u} \rVert^2 \big( 1 - \lVert \mathbf{x} \rVert^2 \big)}}{\lVert \mathbf{u} \rVert^2} . $$
Biểu thức dưới dấu căn dương trên $\bar{B}^n$. Nó chỉ có thể triệt tiêu tại nơi $\lVert \mathbf{x} \rVert = 1$ và $\mathbf{x} \cdot \mathbf{u} = 0$, tức là $\mathbf{x} \cdot g(\mathbf{x}) = 1$; cùng với $\lVert g(\mathbf{x}) \rVert \le 1$, điều này buộc $g(\mathbf{x}) = \mathbf{x}$. Vậy theo công thức, $r$ trơn trên một lân cận của $\bar{B}^n$. Với $\lVert \mathbf{x} \rVert = 1$ ta có $\mathbf{x} \cdot \mathbf{u} = 1 - \mathbf{x} \cdot g(\mathbf{x}) \ge 0$, nên $t(\mathbf{x}) = 0$ và $r(\mathbf{x}) = \mathbf{x}$. Điều này mâu thuẫn với @prop:pou-no-retraction. Vậy mỗi $g$ trơn đều có một điểm bất động.

Bây giờ cho $f$ liên tục và không có điểm bất động. Hàm $\lVert f(\mathbf{x}) - \mathbf{x} \rVert$ liên tục và dương trên tập compact $\bar{B}^n$, nên nó không nhỏ hơn một số $\varepsilon \in (0, 1)$ nào đó. Theo định lý Stone-Weierstrass (@thm:sw-stone-weierstrass), có một ánh xạ $P$ với các thành phần là đa thức và $\lVert P - f \rVert < \varepsilon/3$ trên $\bar{B}^n$. Khi đó $g = P/(1 + \varepsilon/3)$ trơn, biến $\bar{B}^n$ vào $\bar{B}^n$, và thỏa $\lVert g - f \rVert < 2\varepsilon/3$. Do đó $\lVert g(\mathbf{x}) - \mathbf{x} \rVert > \varepsilon/3$ với mọi $\mathbf{x}$, trái với phần đầu.
:::

Cùng lập luận đó, kết hợp với định lý xấp xỉ Whitney (@prop:pou-approximation), cho dạng liên tục của @prop:pou-no-retraction, và dạng liên tục của các ví dụ 1 và 2.

::: corollary cor:pou-sphere-identity (Ánh xạ đồng nhất của một mặt cầu) {lean="none: chứng minh cần định lý rằng bậc modulo 2 được xác định tốt, mà thư viện này chưa phát biểu"}
Với $n \ge 1$, ánh xạ đồng nhất của $S^n$ không đồng luân với một ánh xạ hằng.
:::

::: proof
Theo @prop:pou-approximation, phần 2, một đồng luân giữa hai ánh xạ trơn này sẽ cho một đồng luân trơn. Khi đó chúng sẽ có cùng bậc modulo $2$, nhưng ánh xạ đồng nhất có $\deg_2 = 1$ còn một ánh xạ hằng có $\deg_2 = 0$.
:::

::: check chk:pou-degree-mod-2
1. Tính $\deg_2$ của ánh xạ xuyên tâm đối $\mathbf{x} \mapsto -\mathbf{x}$ của $S^n$.
2. Tìm mọi nghịch ảnh của giá trị $\pi$ qua ánh xạ $\theta \mapsto 2\theta$ của $S^1$, và kiểm tra rằng số nghịch ảnh là chẵn.
3. Ánh xạ $f(\mathbf{x}) = -\mathbf{x}$ của $\bar{B}^2$ có điểm bất động không? Còn phép quay $\bar{B}^2$ một góc $\alpha$ thì sao?
:::
