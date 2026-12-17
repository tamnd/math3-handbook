---
title: Dựng lại một đường cong bằng máy tính
source: content/G3-curves-and-surfaces/01-space-curves/07-scv-numeric.md
source_hash: "fe7198e1"
translator: agent
reviewed_by: ""
---

Với hầu hết các hàm $\kappa$ và $\tau$, các phương trình Frenet không có nghiệm dưới dạng đóng. Tuy vậy chứng minh của @thm:scv-fundamental có tính kiến thiết, và máy tính có thể làm theo nó: giải hệ tuyến tính để tìm hệ khung và đồng thời lấy tích phân vectơ tiếp tuyến. Mục này trình bày phương pháp và đo hai sai số của nó, sai số về vị trí và sự mất tính trực chuẩn.

## Phương pháp

Gộp điểm và hệ khung vào một trạng thái $\mathbf{x} = (\mathbf{P}, \mathbf{T}, \mathbf{N}, \mathbf{B}) \in \mathbb{R}^{12}$. Đường cong và hệ khung của nó là nghiệm của
$$ \mathbf{P}' = \mathbf{T} , \quad \mathbf{T}' = \kappa\mathbf{N} , \quad \mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B} , \quad \mathbf{B}' = -\tau\mathbf{N} , $$ {#eq:scv-state}
một hệ tuyến tính $\mathbf{x}' = A(s)\mathbf{x}$ mà @thm:scv-linear-ode áp dụng được. Ta giải nó bằng phương pháp Runge-Kutta cổ điển (@alg:foe-rk4 của cuốn N4), có sai số bậc $h^4$ với bước $h$. Một bước số không giữ hệ khung trực chuẩn một cách chính xác. Vì vậy sau mỗi bước ta sửa hệ khung bằng quá trình Gram-Schmidt (@alg:gram-schmidt) và đặt $\mathbf{B} = \mathbf{T} \times \mathbf{N}$.

::: algorithm alg:scv-rebuild (Dựng lại một đường cong từ độ cong và độ xoắn của nó)
Đầu vào: các hàm liên tục $\kappa > 0$ và $\tau$ trên $[0, L]$, một điểm $\mathbf{P}_0$, một hệ khung trực chuẩn thuận $\mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0$ và số bước $n$.

1. Đặt $h = L/n$ và $\mathbf{x}_0 = (\mathbf{P}_0, \mathbf{T}_0, \mathbf{N}_0, \mathbf{B}_0)$. Gọi $\mathbf{f}(s, \mathbf{x})$ là vế phải của @eq:scv-state.
2. Với $i = 0, 1, \dots, n - 1$, với $s = ih$, tính $\mathbf{k}_1 = \mathbf{f}(s, \mathbf{x}_i)$, $\mathbf{k}_2 = \mathbf{f}(s + h/2, \mathbf{x}_i + h\mathbf{k}_1/2)$, $\mathbf{k}_3 = \mathbf{f}(s + h/2, \mathbf{x}_i + h\mathbf{k}_2/2)$ và $\mathbf{k}_4 = \mathbf{f}(s + h, \mathbf{x}_i + h\mathbf{k}_3)$. Đặt $\mathbf{y} = \mathbf{x}_i + h(\mathbf{k}_1 + 2\mathbf{k}_2 + 2\mathbf{k}_3 + \mathbf{k}_4)/6$.
3. Sửa hệ khung của $\mathbf{y}$: thay $\mathbf{T}$ bởi $\mathbf{T}/\lVert\mathbf{T}\rVert$, rồi thay $\mathbf{N}$ bởi phần trực giao với $\mathbf{T}$ của nó, đã chuẩn hóa, rồi thay $\mathbf{B}$ bởi $\mathbf{T} \times \mathbf{N}$. Gọi kết quả là $\mathbf{x}_{i+1}$.
4. Trả về các điểm $\mathbf{P}$ của $\mathbf{x}_0, \dots, \mathbf{x}_n$.
:::

```go file=examples/G3/frenet/frenet.go region=rk4
// Rebuild solves the Frenet system with the curvature kappa and the torsion tau on [0, L] by n steps of the
// classical Runge-Kutta method, from the state x0 at s = 0. If repair is true, it repairs the frame after each
// step. It returns the n + 1 states at s = 0, h, ..., L.
func Rebuild(kappa, tau func(float64) float64, x0 State, L float64, n int, repair bool) []State {
    h := L / float64(n)
    out := make([]State, n+1)
    out[0] = x0
    x := x0
    for i := 0; i < n; i++ {
        s := float64(i) * h
        k1 := rate(x, kappa(s), tau(s))
        k2 := rate(x.step(k1, h/2), kappa(s+h/2), tau(s+h/2))
        k3 := rate(x.step(k2, h/2), kappa(s+h/2), tau(s+h/2))
        k4 := rate(x.step(k3, h), kappa(s+h), tau(s+h))
        x = State{
            P: x.P.Add(k1.P.Add(k2.P.Scale(2)).Add(k3.P.Scale(2)).Add(k4.P).Scale(h / 6)),
            T: x.T.Add(k1.T.Add(k2.T.Scale(2)).Add(k3.T.Scale(2)).Add(k4.T).Scale(h / 6)),
            N: x.N.Add(k1.N.Add(k2.N.Scale(2)).Add(k3.N.Scale(2)).Add(k4.N).Scale(h / 6)),
            B: x.B.Add(k1.B.Add(k2.B.Scale(2)).Add(k3.B.Scale(2)).Add(k4.B).Scale(h / 6)),
        }
        if repair {
            x = Repair(x)
        }
        out[i+1] = x
    }
    return out
}
```

Phép thử của chương trình dùng một đường cong mà ta biết đáp số. Với $\kappa = 1/2$ và $\tau = 1/2$, @cor:scv-helix-unique cho một đường đinh ốc bán kính $1$ và bước xoắn $2\pi$. Chương trình dựng lại nó trên $s \in [0, 20]$ với $200$ bước và với $400$ bước. Sai số ở điểm cuối giảm đi một thừa số trong khoảng từ $14$ đến $18$, gần với $2^4 = 16$, đúng như bậc $h^4$ dự báo.

## Độ trôi của hệ khung

Nếu bỏ bước 3, hệ khung dần dần thôi trực chuẩn. Đặt $D(s) = \max_{i,j} \lvert (FF^{\mathsf T} - I)_{ij} \rvert$ để đo [độ trôi]{.idx} của hệ khung. Với $\kappa$ và $\tau$ hằng, ta có thể dự đoán nó. Ma trận $K$ của @eq:scv-frenet-matrix có các giá trị riêng $0$ và $\pm i\omega$ với $\omega = \sqrt{\kappa^2 + \tau^2}$. Một bước Runge-Kutta nhân một vectơ riêng ứng với giá trị riêng $i\omega$ với
$$ R(iy) = 1 + iy - \frac{y^2}{2} - \frac{iy^3}{6} + \frac{y^4}{24} , \qquad \lvert R(iy) \rvert^2 = 1 - \frac{y^6}{72} + \frac{y^8}{576} , $$ {#eq:scv-rk4-damping}
với $y = h\omega$. Vậy mỗi bước làm hệ khung co lại theo một thừa số khoảng $1 - (h\omega)^6/144$, và sau $L/h$ bước thì độ trôi vào khoảng $L h^5 \omega^6/72$. Độ trôi tăng tỉ lệ với độ dài, và giảm $h$ đi một nửa thì độ trôi chia cho khoảng $32$.

@fig:scv-rebuild kiểm tra điều này trên đường cong với $\kappa = 2 + \cos s$ và $\tau = \sin s$. Ở đây $\omega$ nằm giữa $1$ và $3$. Trên $s \in [0, 200]$, độ trôi ở điểm cuối là $0.98$ với $h = 0.4$, $0.14$ với $h = 0.2$, $4.7 \times 10^{-3}$ với $h = 0.1$, và $1.5 \times 10^{-4}$ với $h = 0.05$. Hai tỉ số cuối vào khoảng $30$, đúng như dự đoán. Khi có bước sửa, độ trôi giữ ở mức sai số làm tròn, khoảng $2 \times 10^{-16}$.

::: figure fig:scv-rebuild {fig=g3-scv-rebuild width=1.0}
Bên trái: đường cong với $\kappa = 2 + \cos s$ và $\tau = \sin s$ với $0 \le s \le 8\pi$, dựng lại với $4000$ bước và có bước sửa. Các chấm đánh dấu $s = 2\pi k$. Bên phải: độ trôi của hệ khung khi không có bước sửa, với các bước $h = 0.4$, $0.2$ và $0.1$, trên thang logarit.
:::

Các hàm $\kappa$ và $\tau$ của hình vẽ có chu kỳ $2\pi$. Theo @cor:scv-periodic, mảnh của đường cong trên mỗi chu kỳ là ảnh của mảnh trước nó qua một phép dời hình thuận $M$. Đường cong không khép lại: sau một chu kỳ nó ở tại $(1.41, 0.90, 0.91)$, không phải tại gốc tọa độ. Các điểm được đánh dấu là quỹ đạo $\mathbf{0}, M(\mathbf{0}), M^2(\mathbf{0}), \dots$ của một phép chuyển động xoắn, nên chúng nằm trên một đường đinh ốc tròn.

Một hệ khung đã được sửa vẫn trực chuẩn, nhưng sai số về vị trí vẫn tăng như $h^4$. Bước sửa loại bỏ một loại sai số. Nó không làm phương pháp chính xác hơn. Có những phương pháp khác giữ hệ khung trực chuẩn ngay từ cách xây dựng. Chẳng hạn, chúng tiến hệ khung từng bước bằng các ma trận quay $\exp(hK)$ (@def:matrix-exponential), là các ma trận trực giao có định thức $1$ vì $K$ phản đối xứng (@exr:scv-exp-skew).

::: check chk:scv-numeric
1. Vì sao bước sửa ở bước 3 tính $\mathbf{B}$ bằng $\mathbf{T} \times \mathbf{N}$ thay vì chuẩn hóa $\mathbf{B}$ đã tính được?
2. Theo @eq:scv-rk4-damping, sau $10^6$ bước với cỡ bước $h = 0.01$, với $\kappa = 1$ và $\tau = 0$, độ trôi vào khoảng bao nhiêu?
:::
