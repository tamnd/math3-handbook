---
title: Ước lượng sai số và điều khiển cỡ bước
source: content/C1-numerical-analysis/10-one-step-methods/05-osm-step-control.md
source_hash: "90c7b8e4"
translator: agent
reviewed_by: ""
---

Một bước cố định là một lựa chọn kém khi nghiệm thay đổi tốc độ. Một vệ tinh ở gần một hành tinh chuyển động nhanh và rẽ gấp, còn ở xa thì trôi chậm. Một bước đủ nhỏ cho phần nhanh sẽ lãng phí công sức ở phần chậm. Một chương trình tốt chọn bước trong khi chạy, sao cho mỗi bước tạo ra một sai số gần với một dung sai do người dùng cho. Để làm điều này, nó cần một ước lượng rẻ cho sai số địa phương.

## Hai cách ước lượng

Cách thứ nhất lặp lại một bước. Từ $(t_n, y_n)$, thực hiện một bước cỡ $h$, với kết quả $y_h$, và hai bước cỡ $h/2$, với kết quả $w$. Nếu sai số địa phương của một phương pháp bậc $p$ là $C h^{p + 1}$ với $C$ trơn, thì
$$ y(t_n + h) - w \approx \frac{w - y_h}{2^{p} - 1} . $$ {#eq:osm-half-steps}
@exr:osm-half-steps chứng minh điều này. Ước lượng này đáng tin cậy, nhưng nó tốn thêm một lần tính bước đi.

Cách thứ hai dùng hai phương pháp Runge-Kutta có chung các nấc. Một **cặp nhúng** là một cặp phương pháp Runge-Kutta hiện có cùng $c$ và $A$, với hai vectơ trọng số $b$ và $\hat b$, có các bậc $p$ và $q = p - 1$. Hai kết quả
$$ y_{n + 1} = y_n + h \sum_i b_i k_i , \qquad \hat y_{n + 1} = y_n + h \sum_i \hat b_i k_i $$
dùng chung các hệ số góc, và hiệu của chúng $h \sum_i (b_i - \hat b_i) k_i$ không tốn thêm lần tính $f$ nào.

::: theorem thm:osm-embedded-estimate (Ước lượng sai số của một cặp nhúng)
Cho $y_{n + 1}$ và $\hat y_{n + 1}$ đến từ các phương pháp có bậc $p$ và $q < p$, cả hai xuất phát từ $y_n = y(t_n)$, và cho $\hat\tau_{n + 1} = y(t_{n + 1}) - \hat y_{n + 1}$ là sai số địa phương của phương pháp bậc $q$. Khi đó
$$ y_{n + 1} - \hat y_{n + 1} = \hat\tau_{n + 1} + O(h^{p + 1}) . $$
:::

::: proof
Hiệu bằng $(y(t_{n + 1}) - \hat y_{n + 1}) - (y(t_{n + 1}) - y_{n + 1}) = \hat\tau_{n + 1} - \tau_{n + 1}$, và $\tau_{n + 1} = O(h^{p + 1})$ theo bậc của phương pháp thứ nhất.
:::

Vậy hiệu này ước lượng sai số của kết quả bậc thấp hơn, vốn có cỡ $h^{q + 1}$. Dù vậy, các chương trình tiếp tục với kết quả bậc cao hơn $y_{n + 1}$, có sai số còn nhỏ hơn nữa. Cách làm này được gọi là [ngoại suy địa phương]{.idx}. Khi đó ước lượng là bi quan với $h$ nhỏ, tức là nghiêng về phía an toàn.

## Cặp Dormand-Prince

Cặp của J. R. Dormand và P. J. Prince [@dormand1980] có 7 nấc, bậc $p = 5$ cho $b$ và bậc $q = 4$ cho $\hat b$:
$$ \begin{array}{c|ccccccc} 0 & & & & & & & \\ \frac{1}{5} & \frac{1}{5} & & & & & & \\ \frac{3}{10} & \frac{3}{40} & \frac{9}{40} & & & & & \\ \frac{4}{5} & \frac{44}{45} & -\frac{56}{15} & \frac{32}{9} & & & & \\ \frac{8}{9} & \frac{19372}{6561} & -\frac{25360}{2187} & \frac{64448}{6561} & -\frac{212}{729} & & & \\ 1 & \frac{9017}{3168} & -\frac{355}{33} & \frac{46732}{5247} & \frac{49}{176} & -\frac{5103}{18656} & & \\ 1 & \frac{35}{384} & 0 & \frac{500}{1113} & \frac{125}{192} & -\frac{2187}{6784} & \frac{11}{84} & \\ \hline b & \frac{35}{384} & 0 & \frac{500}{1113} & \frac{125}{192} & -\frac{2187}{6784} & \frac{11}{84} & 0 \\ \hat b & \frac{5179}{57600} & 0 & \frac{7571}{16695} & \frac{393}{640} & -\frac{92097}{339200} & \frac{187}{2100} & \frac{1}{40} \end{array} $$ {#eq:osm-dopri}
Hàng cuối của $A$ bằng $b$, nên giá trị nấc cuối chính là $y_{n + 1}$, và $k_7 = f(t_{n + 1}, y_{n + 1})$ là hệ số góc đầu tiên của bước tiếp theo. Mẹo này, gọi là [nấc đầu trùng nấc cuối]{.idx}, làm chi phí còn 6 lần tính mỗi bước được chấp nhận, ít nhất có thể cho bậc 5 theo @prop:osm-butcher-barrier. Dormand và Prince chọn các hệ số tự do sao cho các hằng số sai số của phương pháp bậc 5 nhỏ, vì đây là kết quả mà chương trình giữ lại.

## Chọn bước

Cho $\mathrm{tol}$ là dung sai. Chương trình chia mỗi thành phần của ước lượng cho thang $\mathrm{sc}_i = \mathrm{tol} \, (1 + \max(\lvert y_{n, i} \rvert, \lvert y_{n + 1, i} \rvert))$, nên $\mathrm{tol}$ đóng vai trò một dung sai tuyệt đối cho các thành phần nhỏ và một dung sai tương đối cho các thành phần lớn. Nó đo kết quả theo chuẩn căn trung bình bình phương:
$$ \mathrm{err} = \Big( \frac{1}{n} \sum_{i = 1}^{n} \Big( \frac{y_{n + 1, i} - \hat y_{n + 1, i}}{\mathrm{sc}_i} \Big)^{2} \Big)^{1/2} . $$
Nếu $\mathrm{err} \le 1$, bước được chấp nhận; nếu không, nó bị loại và được làm lại với một bước nhỏ hơn. Trong cả hai trường hợp, cỡ bước tiếp theo đến từ mô hình $\mathrm{err} \approx C h^{q + 1}$. Bước $h_{\mathrm{new}}$ với $C h_{\mathrm{new}}^{q + 1} = 1$ là $h \, \mathrm{err}^{-1/(q + 1)}$, và chương trình dùng
$$ h_{\mathrm{new}} = h \cdot \min\big( 5, \; \max\big( 0.2, \; 0.9 \cdot \mathrm{err}^{-1/(q + 1)} \big) \big) . $$ {#eq:osm-step-formula}
Thừa số $0.9$ nhắm hơi thấp hơn dung sai một chút, để bước tiếp theo không bị loại vì một thay đổi nhỏ của $C$. Các cận $0.2$ và $5$ giữ cho bước không thay đổi quá nhanh, vì mô hình chỉ đúng với những thay đổi nhỏ của $h$. Sau một bước bị loại, bước không tăng. Đây là **điều khiển cỡ bước**. Sau đây là phần lõi của chương trình Go, với $q + 1 = 5$:

```go file=examples/C1/ode/ode.go region=dopri
err := 0.0
for m := 0; m < n; m++ {
    e := 0.0 // the difference of the values of order 5 and order 4
    for j := 0; j < 7; j++ {
        e += h * (dpB5[j] - dpB4[j]) * k[j][m]
    }
    sc := tol * (1 + math.Max(math.Abs(y[m]), math.Abs(z[m])))
    err += (e / sc) * (e / sc)
}
err = math.Sqrt(err / float64(n)) // the estimate divided by the tolerance
hnew := h * math.Min(facmax, math.Max(facmin, fac*math.Pow(1/err, 0.2)))
if err <= 1 { // accept the step
    t, y = t+h, z
    r.T, r.Y = append(r.T, t), append(r.Y, z)
    k[0] = k[6] // the first slope of the next step costs nothing
} else {
    r.Rejected++
    hnew = math.Min(hnew, h) // do not grow after a rejection
}
h = hnew
```

## Quỹ đạo Arenstorf

Một con tàu vũ trụ có khối lượng không đáng kể chuyển động trong mặt phẳng của Trái Đất và Mặt Trăng. Trong hệ tọa độ quay cùng hai thiên thể, với Trái Đất tại $(-\mu, 0)$ và Mặt Trăng tại $(\nu, 0)$, $\nu = 1 - \mu$, vị trí của nó thỏa
$$ \begin{aligned} y_1'' &= y_1 + 2 y_2' - \nu \frac{y_1 + \mu}{D_1} - \mu \frac{y_1 - \nu}{D_2} , & D_1 &= ((y_1 + \mu)^{2} + y_2^{2})^{3/2} , \\ y_2'' &= y_2 - 2 y_1' - \nu \frac{y_2}{D_1} - \mu \frac{y_2}{D_2} , & D_2 &= ((y_1 - \nu)^{2} + y_2^{2})^{3/2} , \end{aligned} $$ {#eq:osm-arenstorf}
với $\mu = 0.012277471$. R. Arenstorf đã tìm ra các quỹ đạo tuần hoàn của bài toán này. Với $y(0) = (0.994, 0)$ và $y'(0) = (0, -2.00158510637908)$, quỹ đạo khép kín sau chu kỳ $T = 17.0652165601580$ [@hairer1993, Section II.0]. Dưới dạng một hệ cấp một, nó nằm trong $\mathbb{R}^{4}$.

@fig:osm-arenstorf cho thấy quỹ đạo và các bước của cặp Dormand-Prince với $\mathrm{tol} = 10^{-6}$. Chương trình cần 134 bước được chấp nhận và 40 bước bị loại, tổng cộng 1,045 lần tính $f$. Các bước dồn lại gần Mặt Trăng, nơi con tàu rẽ gấp. Trong 134 bước, có 35 bước bắt đầu trong khoảng cách 0.1 tính từ Mặt Trăng, nhưng chúng chỉ phủ 1.7 phần trăm chu kỳ.

::: figure fig:osm-arenstorf {fig=c1-osm-arenstorf width=0.9}
Quỹ đạo Arenstorf trong một chu kỳ, trong hệ tọa độ quay cùng Trái Đất (chấm bên trái) và Mặt Trăng (chấm bên phải). Đường cong được tính bằng cặp Dormand-Prince với $\mathrm{tol} = 10^{-12}$. Các điểm là 135 điểm mà cặp này chấp nhận với $\mathrm{tol} = 10^{-6}$: dày đặc gần Mặt Trăng, thưa thớt trên các vòng lớn.
:::

@fig:osm-step-sizes cho thấy các cỡ bước theo $t$. Với $\mathrm{tol} = 10^{-6}$, bước nằm giữa $0.09$ và $0.3$ trên các vòng lớn, và giảm xuống ở mỗi lần đi qua gần Trái Đất. Gần Mặt Trăng, ở đầu và cuối chu kỳ, nó giảm đến khoảng $10^{-3}$. Bước lớn nhất gấp hơn 200 lần bước nhỏ nhất. Các bước bị loại xuất hiện ở nơi bước phải giảm nhanh: tại các chỗ giảm, và gần Mặt Trăng ở cuối chu kỳ. Với $\mathrm{tol} = 10^{-10}$, đường cong có cùng hình dạng, dịch xuống khoảng 6 lần, và không có bước nào bị loại. Thừa số 6 gần với $10^{4/5} = 6.3$, như mô hình $\mathrm{err} \approx C h^{5}$ dự đoán.

::: figure fig:osm-step-sizes {fig=c1-osm-step-sizes width=0.8}
Các cỡ bước do cặp Dormand-Prince chọn trên quỹ đạo Arenstorf, theo $t$, trên thang lôgarit, với $\mathrm{tol} = 10^{-6}$ (màu đen) và $\mathrm{tol} = 10^{-10}$ (màu nhấn). Các chấm rỗng đánh dấu các bước bị loại của lần chạy thứ nhất. Các bước nhỏ ở cả hai đầu chu kỳ, gần Mặt Trăng, và giảm xuống tại các lần đi qua gần Trái Đất.
:::

Việc điều khiển này có lợi. @fig:osm-work so sánh khối lượng tính toán và sai số sau một chu kỳ của bài toán Kepler với tâm sai $0.8$, khi hành tinh đi qua gần mặt trời. Phương pháp Euler vẫn có sai số $0.15$ với một triệu lần tính. RK4 với bước cố định cần 16,384 lần tính để có sai số $1.5 \cdot 10^{-6}$. Cặp Dormand-Prince đạt $3 \cdot 10^{-6}$ với 883 lần tính, ít hơn khoảng 18 lần cho một sai số tương tự, và đạt $1.5 \cdot 10^{-9}$ với 3,511 lần tính.

::: figure fig:osm-work {fig=c1-osm-work width=0.8}
Sai số sau một chu kỳ của bài toán Kepler với tâm sai $0.8$, theo số lần tính $f$, trên các thang lôgarit. Phương pháp Euler và RK4 dùng bước cố định, còn cặp Dormand-Prince dùng $\mathrm{tol} = 10^{-3}, \dots, 10^{-12}$. Cặp thích nghi cần ít lần tính hơn nhiều cho cùng một sai số.
:::

::: pitfall pit:osm-tolerance
Dung sai điều khiển sai số địa phương của mỗi bước, chứ không điều khiển sai số toàn cục. Các sai số địa phương được mang đi và có thể tăng, như trong @thm:osm-convergence. Trên bộ dao động $y_1' = y_2$, $y_2' = -y_1$ với $0 \le t \le 20$, các phép thử của chương trình Go tìm thấy các sai số toàn cục lên đến 11 lần $\mathrm{tol}$. Để kiểm tra một kết quả, hãy giải lại với một dung sai nhỏ hơn 10 hoặc 100 lần và so sánh.
:::

::: check chk:osm-step-control
1. Hai nửa bước RK4 cho $w$, và một bước đầy đủ cho $y_h$, với $w - y_h = 3 \cdot 10^{-8}$. Ước lượng sai số của $w$.
2. Một bước của cặp Dormand-Prince cho $\mathrm{err} = 32$. Bước đó có được chấp nhận không, và cỡ bước tiếp theo là bao nhiêu?
3. Vì sao cặp Dormand-Prince tốn 6 chứ không phải 7 lần tính mỗi bước được chấp nhận?
:::
