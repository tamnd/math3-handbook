---
title: "Tính một màng"
source: content/N11-elliptic-equations/11-quasilinear-equations/09-eql-computing.md
source_hash: "e2ca65b6"
translator: agent
reviewed_by: ""
---

## Hai phép lặp

Giả sử $U$ là một đa giác với một phép tam giác phân, và $V_g$ là tập các hàm liên tục, tuyến tính trên mỗi tam giác và có giá trị cho trước tại các đỉnh trên biên. Tập $V_0$ được định nghĩa tương tự với các giá trị $0$. Trên $V_g$, diện tích $\mathcal{A}(v)$ là một hàm của hữu hạn số thực, tức là của các giá trị tại các đỉnh trong. Hàm này lồi ngặt, vì $G$ lồi ngặt và một hàm trong $V_g$ được xác định bởi gradient của nó. Vậy nó có nhiều nhất một điểm cực tiểu $u_*$, và $u_*$ được đặc trưng bởi
$$ \int_U \frac{\nabla u_* \cdot \nabla \varphi}{\sqrt{1 + |\nabla u_*|^2}} \, dx = 0 \qquad \text{với mọi } \varphi \in V_0 . $$ {#eq:eql-discrete}

Ánh xạ $T$ của @eq:eql-frozen-problem gợi ý một phép lặp: đóng băng thừa số $\frac1W$, giải một bài toán tuyến tính, và lặp lại.

::: algorithm alg:eql-frozen (Đóng băng hệ số)
Đầu vào: một phép tam giác phân, các giá trị biên, một dung sai $\tau$. Đầu ra: một xấp xỉ của $u_*$.

1. Lấy $u_0 \in V_g$ là hàm điều hòa rời rạc, và $k = 0$.
2. Đặt $W_k = \sqrt{1 + |\nabla u_k|^2}$ trên mỗi tam giác.
3. Tìm $u_{k+1} \in V_g$ với $\int_U \frac{1}{W_k} \nabla u_{k+1} \cdot \nabla \varphi \, dx = 0$ với mọi $\varphi \in V_0$.
4. Dừng nếu $\max |u_{k+1} - u_k| < \tau$. Nếu không, tăng $k$ thêm $1$ và quay lại bước 2.
:::

::: proposition prop:eql-frozen (Diện tích giảm, và phép lặp hội tụ)
Với dãy do @alg:eql-frozen tạo ra khi bỏ bước 4
$$ \mathcal{A}(u_{k+1}) + \frac12 \int_U \frac{|\nabla (u_{k+1} - u_k)|^2}{W_k} \, dx \le \mathcal{A}(u_k) . $$ {#eq:eql-area-falls}
Điểm cực tiểu $u_*$ tồn tại, và $u_k \to u_*$ với mỗi hàm ban đầu $u_0 \in V_g$.
:::

::: proof
Hàm $s \mapsto \sqrt{1 + s}$ lõm, nên đồ thị của nó nằm phía dưới mỗi tiếp tuyến: $\sqrt{1 + |q|^2} \le W + \frac{|q|^2 - |p|^2}{2W}$ với $W = \sqrt{1 + |p|^2}$. Ta lấy $p = \nabla u_k$ và $q = \nabla u_{k+1}$ rồi lấy tích phân. Đặt $e = u_{k+1} - u_k \in V_0$. Từ $|q|^2 - |p|^2 = 2 q \cdot (q - p) - |q - p|^2$ và bước 3 với $\varphi = e$, ta được
$$ \mathcal{A}(u_{k+1}) - \mathcal{A}(u_k) \le \int_U \frac{|\nabla u_{k+1}|^2 - |\nabla u_k|^2}{2 W_k} \, dx = - \int_U \frac{|\nabla e|^2}{2 W_k} \, dx . $$

Vậy $\int_U |\nabla u_k| \, dx \le \mathcal{A}(u_0)$ với mọi $k$. Lưới là hữu hạn, nên có một số $M_0$ với $|\nabla u_k| \le M_0$ trên mọi tam giác, và dãy bị chặn trong $V_g$. Tổng của các tích phân trong @eq:eql-area-falls không vượt quá $\mathcal{A}(u_0)$, và $\frac{1}{W_k} \ge (1 + M_0^2)^{-1/2}$. Do đó $u_{k+1} - u_k \to 0$. Giả sử một dãy con hội tụ tới $u \in V_g$. Khi đó $u_{k+1}$ hội tụ tới $u$ dọc theo cùng dãy con đó. Lấy giới hạn trong bước 3, ta thấy $u$ thỏa mãn @eq:eql-discrete. Vậy $u = u_*$, và nói riêng điểm cực tiểu tồn tại. Mỗi dãy con lại có một dãy con với giới hạn này, và do đó $u_k \to u_*$.
:::

Phép lặp hội tụ nhanh đến đâu? Gần $u_*$, đặt $u_k = u_* + e$ và $u_{k+1} = u_* + e'$ với $e$ và $e'$ nhỏ. Các số hạng cấp một trong bước 3 là
$$ \int_U \frac{\nabla e' \cdot \nabla \varphi}{W} \, dx = \int_U \frac{(\nabla u_* \cdot \nabla e)(\nabla u_* \cdot \nabla \varphi)}{W^3} \, dx , \qquad W = \sqrt{1 + |\nabla u_*|^2} . $$
Vậy $e' = Be$, trong đó $B$ đối xứng và không âm đối với tích trong $\int \frac1W \nabla e \cdot \nabla \varphi \, dx$. Chuẩn của $B$ không vượt quá giá trị lớn nhất của $\frac{|\nabla u_*|^2}{W^2}$. Nếu $M$ là độ dốc lớn nhất của $u_*$, thì mỗi bước nhân sai số với một thừa số không vượt quá
$$ \frac{M^2}{1 + M^2} $$ {#eq:eql-frozen-rate}
xét theo chuẩn của tích trong nói trên. Với một màng gần phẳng, phép lặp hội tụ nhanh, còn với một màng dốc, nó hội tụ chậm.

::: algorithm alg:eql-newton (Phương pháp Newton cho diện tích)
Đầu vào và đầu ra như trong @alg:eql-frozen.

1. Lấy $u_0 \in V_g$ là hàm điều hòa rời rạc, và $k = 0$.
2. Tìm $d \in V_0$ với $\int_U D^2 G(\nabla u_k) \nabla d \cdot \nabla \varphi \, dx = \int_U \frac{1}{W_k} \nabla u_k \cdot \nabla \varphi \, dx$ với mọi $\varphi \in V_0$.
3. Đặt $s = 1$. Chừng nào còn $\mathcal{A}(u_k - s d) > \mathcal{A}(u_k)$, thay $s$ bằng $\frac s2$.
4. Đặt $u_{k+1} = u_k - sd$. Dừng nếu $\max |sd| < \tau$. Nếu không, tăng $k$ thêm $1$ và quay lại bước 2.
:::

Ma trận của bài toán tuyến tính xác định dương, vì $D^2 G$ xác định dương. Vậy bước 2 luôn có nghiệm, và $-d$ là một hướng mà theo đó diện tích giảm. Khi ở gần $u_*$, bước $s = 1$ được chấp nhận, và sau mỗi bước, sai số không vượt quá một hằng số nhân với bình phương của sai số trước đó.

Hai phương pháp chỉ khác nhau ở một chỗ, đó là ma trận. @alg:eql-frozen có $\frac1W I$, và @alg:eql-newton có
$$ D^2 G(p) = \frac{1}{W^3} \begin{pmatrix} 1 + p_2^2 & -p_1 p_2 \\ -p_1 p_2 & 1 + p_1^2 \end{pmatrix} . $$
Trong mã, cả hai viết hàm mới dưới dạng $u - d$.

```go file=examples/N11/quasilinear/quasilinear.go region=linearize
// A Method gives the matrix of the linear problem for the slope s. The three
// numbers are the entries 11, 12 and 22.
type Method func(s [2]float64) [3]float64

// Frozen keeps the factor 1/W of the last step.
func Frozen(s [2]float64) [3]float64 {
    w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
    return [3]float64{1 / w, 0, 1 / w}
}

// Newton is the second derivative of the area.
func Newton(s [2]float64) [3]float64 {
    w := math.Sqrt(1 + s[0]*s[0] + s[1]*s[1])
    c := w * w * w
    return [3]float64{(1 + s[1]*s[1]) / c, -s[0] * s[1] / c, (1 + s[0]*s[0]) / c}
}

// Step replaces u by u - d, where d solves the linear problem with the matrix
// of the method at u, and the right side is the derivative of the area. If the
// area does not fall, it halves d. It returns the largest change.
func (m Mesh) Step(u []float64, method Method) float64 {
    k := newMatrix(m)
    b := m.Derivative(u)
    for n, t := range m.T {
        area, g := m.element(t)
        a := method(slope(u, t, g))
        for i := range t {
            for j := range t {
                k.e[n][i][j] = area * (a[0]*g[i][0]*g[j][0] + a[2]*g[i][1]*g[j][1] +
                    a[1]*(g[i][0]*g[j][1]+g[i][1]*g[j][0]))
            }
        }
    }
    d := k.solve(b)
    old, v := m.Area(u), make([]float64, len(u))
    for part := 1.0; ; part /= 2 {
        most := 0.0
        for i := range u {
            v[i] = u[i] - part*d[i]
            most = max(most, math.Abs(part*d[i]))
        }
        if m.Area(v) <= old*(1+1e-13) || part < 1e-6 {
            copy(u, v)
            return most
        }
    }
}
```

Phương thức `Derivative` trả về vế phải của bước 2 trong @alg:eql-newton. Bài toán tuyến tính được giải bằng phương pháp gradient liên hợp.

## Mặt Scherk

::: example ex:eql-rates (Hai phép lặp cho một màng)
Ta lấy đĩa đơn vị, giá trị biên của @ex:eql-scherk, và $32$ bước dọc theo bán kính. Các thay đổi lớn nhất trong từng bước là:

| Bước | Newton | Đóng băng |
|--:|--:|--:|
| 1 | $3.2 \cdot 10^{-2}$ | $2.2 \cdot 10^{-2}$ |
| 2 | $1.8 \cdot 10^{-3}$ | $7.0 \cdot 10^{-3}$ |
| 3 | $1.9 \cdot 10^{-5}$ | $2.7 \cdot 10^{-3}$ |
| 4 | $4.9 \cdot 10^{-9}$ | $1.2 \cdot 10^{-3}$ |
| 5 | $4.5 \cdot 10^{-16}$ | $5.5 \cdot 10^{-4}$ |

Phương pháp Newton tăng gấp đôi số chữ số đúng trong mỗi bước. Phép lặp đóng băng hệ số cần $48$ bước để đạt tới $10^{-12}$. Ở cuối, thừa số là $0.650$. Theo @eq:eql-frozen-rate với $M = \tan 1$, nó không vượt quá $\sin^2 1 = 0.708$. Cả hai phương pháp dẫn tới cùng một hàm. Khoảng cách từ hàm này đến @eq:eql-scherk là $1.7 \cdot 10^{-4}$, và đó là sai số của lưới. @fig:eql-iteration cho thấy cùng phép so sánh này trên một lưới thô hơn, với các sai số thay cho các thay đổi.
:::

::: figure fig:eql-iteration {fig=n11-eql-iteration width=0.9}
Khoảng cách đến màng rời rạc sau $k$ bước, với giá trị biên của mặt Scherk trên một lưới của đĩa có $12$ bước dọc theo bán kính. Phương pháp Newton đạt tới độ chính xác của máy sau bốn bước. Phép lặp đóng băng hệ số đi theo một đường thẳng. Đường nét đứt có độ dốc mà @eq:eql-frozen-rate cho phép.
:::

## Máy tính đi tìm một màng không tồn tại

::: example ex:eql-no-film (Hai vòng, ở dưới và ở trên độ cao tới hạn)
Bây giờ $U$ là hình vành khăn $1 < |x| < 2$, với độ cao $h$ trên đường tròn trong. Ta dùng phương pháp Newton trên một lưới có $64$ bước dọc theo bán kính và $32$ bước quanh tâm. *Lực kéo* là lực thẳng đứng mà màng tính được tác dụng lên vòng trong, chia cho $2\pi$. Với một màng thật sự, đó là số $c$ trong @eq:eql-first-integral. *Độ sụt* là hiệu giữa các độ cao tại vòng trong và tại các đỉnh kế tiếp.

| $h$ | Số bước | Độ sụt | Lực kéo | $c$ |
|--:|--:|--:|--:|--:|
| $0.5$ | $4$ | $0.013$ | $0.636$ | $0.635$ |
| $1.0$ | $6$ | $0.045$ | $0.950$ | $0.950$ |
| $1.2$ | $7$ | $0.095$ | $0.993$ | $0.993$ |
| $1.3$ | $7$ | $0.152$ | $1.001$ | $1.000$ |
| $1.4$ | $8$ | $0.233$ | $1.004$ | không có |
| $1.6$ | $9$ | $0.422$ | $1.006$ | không có |

Độ cao tới hạn là $1.317$. Nhưng ở trên độ cao này chương trình không báo lỗi. Diện tích luôn có một điểm cực tiểu trên $V_g$, theo @prop:eql-frozen. Ta phải đọc kỹ các con số. Với $h = 1$, độ dốc trong các tam giác trong cùng là $2.41$, $2.68$ và $2.85$ khi có $16$, $32$ và $64$ bước dọc theo bán kính, và nó dần ổn định. Với $h = 1.6$, nó là $9.1$, $15.4$ và $27.0$. Nó tăng gần như tỉ lệ với số bước, nên độ sụt không trở nên nhỏ. Trên các lưới mịn hơn, ta dự đoán độ sụt tiến gần tới $h - \operatorname{arcosh} 2 = 0.283$, một cách chậm chạp. Khi đó hàm tính được trông giống màng tới hạn cùng với một mảnh màng xà phòng thẳng đứng tại vòng trong. Một mảnh thẳng đứng kéo với lực $1$, và cột lực kéo cho thấy điều đó: lực kéo vẫn ở gần $1$, dù $h$ lớn đến đâu.
:::

Đây là một quy tắc chung. Một bài toán rời rạc với số chiều hữu hạn có thể có nghiệm mặc dù phương trình không có nghiệm. Chỉ một dãy lưới, hoặc một ước lượng tiên nghiệm, mới cho ta biết. Với hình vành khăn, ước lượng đó là @prop:eql-annulus. Trên một miền lồi đều, theo @thm:eql-minimal-surface, các độ dốc của màng thật sự không vượt quá $K$, và các con số phải ổn định.

::: check chk:eql-computing
1. Giả sử giá trị biên là của một hàm afin. Hai thuật toán làm gì?
2. Độ dốc lớn nhất của một màng là $10$. Có thể cần bao nhiêu bước của @alg:eql-frozen để có thêm một chữ số thập phân?
3. Vì sao $\mathcal{A}(u_k)$ trong @alg:eql-frozen là một phép thử tốt cho một chương trình?
4. Với những $h$ nào thì độ sụt trong @ex:eql-no-film tiến tới $0$ trên các lưới mịn hơn?
:::
