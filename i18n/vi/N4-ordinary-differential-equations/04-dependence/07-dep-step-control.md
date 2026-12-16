---
title: Chọn bước
source: content/N4-ordinary-differential-equations/04-dependence/07-dep-step-control.md
source_hash: "7519ab81"
translator: agent
reviewed_by: ""
---

@thm:dep-global-error nói sai số giảm như thế nào theo bước, nhưng các hằng số $C$ và $\Lambda$ của nó không biết được trong thực hành, và chặn thường quá lớn. Một chương trình cần một cách khác để chọn bước. Nó ước lượng sai số địa phương của mỗi bước từ các giá trị đã tính, và nó lấy bước nhỏ ở nơi nghiệm thay đổi nhanh và bước dài ở nơi nghiệm thay đổi chậm. Mục này xây dựng một bộ giải như vậy từ một cặp phương pháp Runge-Kutta.

## Hai bước so với một bước

Ý tưởng đầu tiên so sánh hai cách tính cùng một bước. Cho một phương pháp cấp $p$ có sai số địa phương $\boldsymbol{\tau} \approx \mathbf{C} h^{p+1}$, trong đó $\mathbf{C}$ phụ thuộc vào điểm nhưng thay đổi ít trong một bước. Một bước cỡ $2h$ từ $\mathbf{y}_k$ cho một giá trị $\mathbf{u}$ với sai số khoảng $\mathbf{C} (2h)^{p+1}$. Hai bước cỡ $h$ cho một giá trị $\mathbf{w}$ với sai số khoảng $2\mathbf{C} h^{p+1}$, tổng của hai sai số địa phương. Hiệu là
$$ \mathbf{u} - \mathbf{w} \approx \mathbf{C} h^{p+1} \big( 2^{p+1} - 2 \big) , \qquad \text{nên} \qquad \text{sai số của } \mathbf{w} \approx \frac{\mathbf{u} - \mathbf{w}}{2^p - 1} . $$
Hai cách tính cho một ước lượng của sai số với cái giá là thêm một bước. Ước lượng này không phải là một chặn. Nó dựa trên giả thiết rằng số hạng $\mathbf{C} h^{p+1}$ trội hơn, điều này đúng với $h$ nhỏ và một nghiệm trơn.

## Cặp nhúng

Một ước lượng rẻ hơn dùng hai phương pháp chung các hệ số góc. Cho các hệ số góc $\mathbf{s}_1, \dots, \mathbf{s}_s$ như trong @sec:dep-one-step, và cho hai hàng trọng số $b_i$ và $\hat b_i$ cho hai phương pháp
$$ \mathbf{z} = \mathbf{y}_k + h \sum_i b_i \mathbf{s}_i \quad (\text{cấp } p + 1) , \qquad \hat{\mathbf{z}} = \mathbf{y}_k + h \sum_i \hat b_i \mathbf{s}_i \quad (\text{cấp } p) . $$
Sai số địa phương của $\hat{\mathbf{z}}$ cỡ $h^{p+1}$, và của $\mathbf{z}$ cỡ $h^{p+2}$. Vậy $\mathbf{z} - \hat{\mathbf{z}}$ ước lượng sai số địa phương của $\hat{\mathbf{z}}$, và ước lượng này không tốn thêm lần tính $\mathbf{f}$ nào. Một cặp phương pháp như vậy được gọi là một cặp nhúng.

Dormand và Prince tìm ra một cặp cấp $5$ và $4$ với bảy hệ số góc [@dormand1980]. Hệ số góc cuối cùng của nó là $\mathbf{f}$ tại điểm mới, nên nó là hệ số góc đầu tiên của bước tiếp theo, và một bước tốn sáu lần tính. Bộ giải dưới đây tiếp tục với giá trị $\mathbf{z}$ cấp $5$, mặc dù ước lượng thuộc về phương pháp cấp $4$. Trong thực hành cách này hoạt động tốt, và khi đó ước lượng là thận trọng.

## Bộ giải

Bộ giải giữ một dung sai $\mathrm{tol}$, chẳng hạn $10^{-6}$, và chấp nhận một bước khi ước lượng không quá $\mathrm{tol}$. Ta đo ước lượng ở dạng hỗn hợp,
$$ \mathrm{est} = \max_i \frac{|z_i - \hat z_i|}{1 + |y_i|} , $$ {#eq:dep-est}
đây là một sai số tuyệt đối với các tọa độ nhỏ và một sai số tương đối với các tọa độ lớn. Nếu một bước được chấp nhận, bộ giải đi tiếp. Nếu không, nó thử lại từ cùng điểm đó với một bước nhỏ hơn. Trong cả hai trường hợp nó chọn bước tiếp theo từ ước lượng. Vì $\mathrm{est} \approx c h^5$ nên bước $h (\mathrm{tol}/\mathrm{est})^{1/5}$ sẽ cho $\mathrm{est} = \mathrm{tol}$. Một hệ số an toàn $0.9$ và các giới hạn cho sự thay đổi giữ cho các bước không dao động.

::: definition def:dep-adaptive (Bước thích nghi)
Một bộ giải dùng **bước thích nghi** khi nó chọn cỡ của mỗi bước từ một ước lượng của sai số của bước đó, sao cho ước lượng luôn dưới một dung sai cho trước.
:::

::: algorithm alg:dep-adaptive (Một bộ giải với bước thích nghi)
1. đầu vào: trường $\mathbf{f}$, khoảng $[t_0, T]$, giá trị $\mathbf{y}_0$, dung sai $\mathrm{tol}$ và một bước đầu tiên $h$
2. đặt $t = t_0$ và $\mathbf{y} = \mathbf{y}_0$
3. trong khi $t < T$:
4. $\quad$ nếu $t + h \ge T$, đặt $h = T - t$
5. $\quad$ tính $\mathbf{z}$, $\hat{\mathbf{z}}$ bằng cặp phương pháp và $\mathrm{est}$ bằng @eq:dep-est
6. $\quad$ nếu $\mathrm{est} \le \mathrm{tol}$, đặt $t = t + h$ và $\mathbf{y} = \mathbf{z}$, và ghi lại $(t, \mathbf{y})$
7. $\quad$ đặt $h = h \cdot \min\big(5, \max\big(0.2, \, 0.9 (\mathrm{tol}/\mathrm{est})^{1/5}\big)\big)$
8. trả về các điểm đã ghi lại
:::

Bước của cặp phương pháp là hàm `DP54` của gói `rk`, trong `examples/N4/rk/adaptive.go`. Nó tính bảy hệ số góc từ các hệ số của Dormand và Prince, hai tổng có trọng số và ước lượng, và để cho rõ ràng nó không dùng lại hệ số góc cuối cùng. Bộ giải `Adaptive` là vòng lặp của @alg:dep-adaptive. Nó cũng đếm các bước bị loại, và nó kết thúc đúng tại $T$.

```go file=examples/N4/rk/adaptive.go region=adaptive
t, y, h := t0, append([]float64(nil), y0...), h0
ts, ys := []float64{t}, [][]float64{y}
rejected := 0
for t < t1 {
    last := t+h >= t1
    if last {
        h = t1 - t
    }
    z, est := DP54(f, t, y, h)
    if est <= tol {
        t, y = t+h, z
        if last {
            t = t1
        }
        ts, ys = append(ts, t), append(ys, y)
    } else {
        rejected++
    }
    fac := 0.9 * math.Pow(est/tol, -0.2)
    h *= math.Min(5, math.Max(0.2, fac))
}
return ts, ys, rejected
```

Bộ giải kiểm soát các sai số địa phương, không phải sai số toàn cục. Người dùng nó yêu cầu một dung sai và hy vọng rằng sai số toàn cục có cỡ tương tự. Với lò xo $x' = v$, $v' = -x$ qua năm vòng, từ $(1, 0)$ tới thời điểm $10\pi$ với bước đầu tiên $0.1$, chương trình cho các số sau.

| dung sai | số bước | bị loại | sai số tại $10\pi$ |
| --- | --- | --- | --- |
| $10^{-3}$ | 33 | 0 | $1.2 \cdot 10^{-2}$ |
| $10^{-4}$ | 52 | 9 | $9.7 \cdot 10^{-4}$ |
| $10^{-6}$ | 124 | 0 | $1.0 \cdot 10^{-5}$ |
| $10^{-8}$ | 309 | 0 | $1.0 \cdot 10^{-7}$ |
| $10^{-10}$ | 775 | 1 | $1.0 \cdot 10^{-9}$ |

Sai số toàn cục bằng khoảng $10$ lần dung sai ở mỗi hàng, nên ở đây dung sai kiểm soát nó tốt. Số bước tăng như $\mathrm{tol}^{-1/5}$: từ $10^{-6}$ tới $10^{-8}$ nó tăng theo hệ số $309/124 \approx 2.5$, và $100^{1/5} \approx 2.5$. Một nghiệm làm các sai số tăng lên, như trong @sec:dep-sensitive, phá vỡ mối liên hệ giữa dung sai và sai số toàn cục.

## Các bước đi đâu

Trên lò xo nghiệm trơn như nhau ở mọi nơi, và các bước gần như bằng nhau. Bộ giải đáng với chi phí của nó trên các nghiệm có phần nhanh và phần chậm. @fig:dep-adaptive cho thấy một vật trong trường của một mặt trời ở gốc tọa độ, với các phương trình
$$ \mathbf{x}'' = -\frac{\mathbf{x}}{\lVert \mathbf{x} \rVert^3} $$
trong mặt phẳng. Với điểm xuất phát $(-1.8, 0)$ và vận tốc $(0, -\tfrac13)$ quỹ đạo là một elip tâm sai $0.8$ với chu kỳ $2\pi$. Xa mặt trời vật chuyển động chậm, và gần mặt trời, ở khoảng cách $0.2$, nó quay nhanh. Với dung sai $10^{-6}$ bộ giải dùng $46$ bước trong một chu kỳ. Các bước trải từ $0.49$ ở xa mặt trời tới $0.015$ tại thời điểm $\pi$, gần mặt trời. Tất cả $16$ bước bị loại đều xảy ra trên đường đi vào, giữa các thời điểm $1.5$ và $3.1$, nơi mỗi bước phải ngắn hơn bước trước. Sau một chu kỳ sai số dưới $10^{-4}$. Các bước bằng nhau đủ ngắn cho khúc quay gần mặt trời sẽ cần $2\pi/0.015 \approx 420$ bước.

::: figure fig:dep-adaptive {fig=n4-dep-adaptive width=0.85}
Một bộ giải thích nghi trên một quỹ đạo có một khúc quay gắt. Quỹ đạo của $\mathbf{x}'' = -\mathbf{x}/\lVert \mathbf{x} \rVert^3$ từ $(-1.8, 0)$ với vận tốc $(0, -\tfrac13)$, một elip tâm sai $0.8$, được giải với dung sai $10^{-6}$. Các chấm là các điểm được chấp nhận, chúng dồn lại gần mặt trời ở gốc tọa độ. Cỡ bước theo thời gian, trên thang lôgarit, giảm từ khoảng $0.5$ xuống $0.015$ tại thời điểm $\pi$ rồi tăng trở lại.
:::

## Khi các bước vẫn nhỏ

Bước nhỏ không phải lúc nào cũng có nghĩa là nghiệm thay đổi nhanh. Xét
$$ y' = -50 \big( y - \cos t \big) , \qquad y(0) = 0 , $$ {#eq:dep-stiff}
trên $[0, 1]$. Mỗi nghiệm tiến tới đường cong chậm $y \approx \cos t$ trong một thời gian khoảng $0.1$, và sau đó nó bám theo đường cong này, vốn thay đổi chậm. Với dung sai $10^{-6}$ bộ giải bắt đầu với các bước khoảng $0.004$ cho giai đoạn tiến tới nhanh và sau đó dùng các bước tới $0.025$. Nó cần $53$ bước.

Với dung sai $10^{-3}$ các bước trên $[0.5, 1]$ lẽ ra phải dài, vì ở đó nghiệm gần $\cos t$. Nhưng bộ giải dùng các bước trung bình khoảng $0.057$ ở đó, và không bao giờ dài hơn $0.071$. Lý do là phần tuyến tính $-50y$. Với $y' = \lambda y$ một bước của phương pháp cấp $5$ nhân $y$ với một đa thức $R(h\lambda)$. Với $h\lambda < 0$ thực, $|R(h\lambda)| \le 1$ chỉ chừng nào $h\lambda \ge -3.3$. Một bước dài hơn làm các sai số tăng từ bước này sang bước kế tiếp, khi đó ước lượng tăng, và bộ giải cắt ngắn bước. Vậy bước ở gần $3.3/50 \approx 0.066$, bất kể dung sai. Một phương trình loại này, nơi tính ổn định chứ không phải độ chính xác giới hạn bước, được gọi là phương trình cứng. C1 xử lý các phương trình như vậy và các phương pháp ẩn giải chúng.

::: check chk:dep-step-control
1. Một bước cỡ $2h$ và hai bước cỡ $h$ của phương pháp Heun khác nhau $3 \cdot 10^{-6}$. Hãy ước lượng sai số của hai bước.
2. Một bước của bộ giải có ước lượng $\mathrm{est} = 32\, \mathrm{tol}$. Nó có được chấp nhận không, và bộ giải thử bước nào tiếp theo?
3. Tại sao bộ giải của mục này dùng các bước ngắn trên $[0.5, 1]$ cho @eq:dep-stiff?
:::
