---
title: Tích phân đường
source: content/N2-multivariable-calculus/12-line-integrals/02-li-integrals.md
source_hash: "18eb5d2b"
translator: agent
reviewed_by: ""
---

Một sợi dây mảnh uốn theo một đường cong có mật độ thay đổi từ điểm này sang điểm khác. Khối lượng của nó là một tích phân dọc theo đường cong theo độ dài. Một lực đẩy một hạt dọc theo một đường cong thì sinh công, và công là một tích phân dọc theo đường cong của thành phần của lực theo hướng chuyển động. Đây là hai tích phân đường của mục này: tích phân thứ nhất lấy tích phân một hàm, tích phân thứ hai lấy tích phân một trường vectơ.

## Đường cong trơn từng khúc

Biên của một hình vuông là một đường cong đóng có bốn góc, và tại một góc nó không có vận tốc. Ta muốn lấy tích phân dọc theo những đường cong như vậy, nên ta cho phép hữu hạn góc.

::: definition def:piecewise-smooth-curve (Đường cong trơn từng khúc)
Một đường cong $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là một **đường cong trơn từng khúc** nếu nó liên tục và có một phân hoạch $a = t_0 < t_1 < \dots < t_k = b$ sao cho $\boldsymbol{\gamma}$ thuộc lớp $C^1$ trên mỗi khoảng $[t_{i-1}, t_i]$, với các đạo hàm một phía tại hai đầu. Ta cũng nói $C^1$ từng khúc. Đường cong là một **đường cong đóng** nếu $\boldsymbol{\gamma}(a) = \boldsymbol{\gamma}(b)$.
:::

Một đường cong thuộc lớp $C^1$ là trơn từng khúc với $k = 1$. Một đường gấp khúc, gồm các đoạn thẳng nối tiếp nhau, là trơn từng khúc. Biên của hình vuông $[0, 1]^2$, đi ngược chiều kim đồng hồ từ $(0, 0)$, là đường cong đóng đi dọc theo bốn đoạn thẳng, chẳng hạn trên $[0, 4]$ với $\boldsymbol{\gamma}(t) = (t, 0)$ khi $0 \le t \le 1$, $\boldsymbol{\gamma}(t) = (1, t - 1)$ khi $1 \le t \le 2$, và cứ thế.

Hai phép toán tạo ra đường cong mới từ các đường cong cũ.

- Đường cong ngược của $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ là $-\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$, $(-\boldsymbol{\gamma})(t) = \boldsymbol{\gamma}(a + b - t)$. Nó có cùng vết, và nó chạy từ điểm cuối của $\boldsymbol{\gamma}$ về điểm đầu của nó.
- Nếu $\boldsymbol{\gamma}_1 \colon [a, b] \to \mathbb{R}^n$ kết thúc tại nơi $\boldsymbol{\gamma}_2 \colon [c, d] \to \mathbb{R}^n$ bắt đầu, thì đường cong nối $\boldsymbol{\gamma}_1 + \boldsymbol{\gamma}_2$ chạy trước dọc theo $\boldsymbol{\gamma}_1$, rồi dọc theo $\boldsymbol{\gamma}_2$. Trên $[a, b + d - c]$ nó là $\boldsymbol{\gamma}_1(t)$ khi $t \le b$ và $\boldsymbol{\gamma}_2(t - b + c)$ khi $t \ge b$.

Đường cong ngược và đường cong nối của các đường cong trơn từng khúc là trơn từng khúc.

## Tích phân đường của một hàm

Cắt sợi dây thành những mẩu ngắn. Một mẩu từ $\boldsymbol{\gamma}(t_{i-1})$ đến $\boldsymbol{\gamma}(t_i)$ có độ dài gần bằng $\lVert \boldsymbol{\gamma}'(t_i) \rVert (t_i - t_{i-1})$ và khối lượng gần bằng $f(\boldsymbol{\gamma}(t_i)) \lVert \boldsymbol{\gamma}'(t_i) \rVert (t_i - t_{i-1})$, trong đó $f$ là mật độ. Tổng của các khối lượng này là một tổng Riemann của tích phân trong định nghĩa tiếp theo.

::: definition def:line-integral-scalar (Tích phân đường theo độ dài cung)
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ trơn từng khúc với phân hoạch $t_0 < \dots < t_k$, và cho $f$ là một hàm liên tục trên một tập chứa vết của $\boldsymbol{\gamma}$. **Tích phân đường** của $f$ dọc theo $\boldsymbol{\gamma}$ theo độ dài cung là
$$ \int_{\boldsymbol{\gamma}} f \, ds = \sum_{i=1}^{k} \int_{t_{i-1}}^{t_i} f(\boldsymbol{\gamma}(t)) \, \lVert \boldsymbol{\gamma}'(t) \rVert \, dt . $$ {#eq:li-scalar}
:::

Mỗi hàm dưới dấu tích phân liên tục trên khoảng đóng của nó, nên mỗi tích phân tồn tại. Một phân hoạch mịn hơn, với thêm những điểm mà tại đó $\boldsymbol{\gamma}$ vốn đã trơn, cho cùng một tổng, vì tích phân trên một khoảng bằng tổng các tích phân trên các phần của nó. Với $f = 1$, tích phân đường là độ dài của $\boldsymbol{\gamma}$, theo @thm:arc-length-integral trên mỗi khúc. Ký hiệu $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ là phần tử độ dài cung.

Nếu $f \ge 0$, tích phân đường là diện tích của một bức rào. Nó đứng trên vết của $\boldsymbol{\gamma}$ trong mặt phẳng $(x, y)$ và vươn lên tới đồ thị của $f$ (@fig:li-fence). Một dải của bức rào có bề rộng $\Delta s$ và chiều cao $f$ có diện tích $f \, \Delta s$.

::: figure fig:li-fence {fig=n2-line-integral-fence width=0.6}
Tích phân đường của một hàm theo độ dài cung, xem như diện tích của một bức rào. Bức rào đứng trên một phần tư đường tròn $\boldsymbol{\gamma}$ bán kính 2 và vươn lên tới chiều cao $f(x, y) = 1 + \frac{xy}{4}$. Một dải mỏng bề rộng $\Delta s$ có diện tích xấp xỉ $f \, \Delta s$. Diện tích của cả bức rào là $\pi + 1$ (@ex:li-fence).
:::

::: example ex:li-fence (Diện tích của một bức rào)
Cho $\boldsymbol{\gamma}(t) = (2\cos t, 2\sin t)$ với $0 \le t \le \frac{\pi}{2}$, và $f(x, y) = 1 + \frac{xy}{4}$. Khi đó $\lVert \boldsymbol{\gamma}'(t) \rVert = \lVert (-2\sin t, 2\cos t) \rVert = 2$ và $f(\boldsymbol{\gamma}(t)) = 1 + \cos t \sin t$. Vậy
$$ \int_{\boldsymbol{\gamma}} f \, ds = \int_0^{\pi/2} (1 + \cos t \sin t) \cdot 2 \, dt = \pi + 2 \Big[ \tfrac12 \sin^2 t \Big]_0^{\pi/2} = \pi + 1 . $$
:::

::: example ex:li-semicircle-wire (Khối tâm của một sợi dây)
Một sợi dây có mật độ không đổi nằm dọc theo nửa trên của đường tròn đơn vị, $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$ với $0 \le t \le \pi$. Khối tâm của nó có tọa độ $\bar x = \frac{1}{L} \int_{\boldsymbol{\gamma}} x \, ds$ và $\bar y = \frac{1}{L} \int_{\boldsymbol{\gamma}} y \, ds$, trong đó $L = \pi$ là độ dài. Ở đây $\lVert \boldsymbol{\gamma}'(t) \rVert = 1$, nên $\int_{\boldsymbol{\gamma}} y \, ds = \int_0^\pi \sin t \, dt = 2$ và $\bar y = \frac{2}{\pi} \approx 0.64$. Theo tính đối xứng, $\bar x = 0$. Khối tâm của nửa hình tròn thấp hơn, ở độ cao $\frac{4}{3\pi} \approx 0.42$, vì nửa hình tròn có nhiều khối lượng hơn ở gần trục.
:::

## Tích phân đường của một trường vectơ

Một lực không đổi $\mathbf{F}$ dời một hạt dọc theo đoạn thẳng từ $\mathbf{p}$ đến $\mathbf{q}$ sinh công $\mathbf{F} \cdot (\mathbf{q} - \mathbf{p})$. Chỉ thành phần của lực dọc theo chuyển động được tính. Nếu lực thay đổi và đường đi cong, ta cắt đường cong tại các thời điểm $t_0 < t_1 < \dots < t_m$. Trên một khúc ngắn, lực gần như không đổi, và độ dời là $\boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \approx \boldsymbol{\gamma}'(t_i)(t_i - t_{i-1})$. Vậy công gần bằng
$$ \sum_{i=1}^m \mathbf{F}(\boldsymbol{\gamma}(t_i)) \cdot \big( \boldsymbol{\gamma}(t_i) - \boldsymbol{\gamma}(t_{i-1}) \big) \approx \sum_{i=1}^m \mathbf{F}(\boldsymbol{\gamma}(t_i)) \cdot \boldsymbol{\gamma}'(t_i) \, (t_i - t_{i-1}) , $$
một tổng Riemann của tích phân của $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.

::: definition def:line-integral-vector (Tích phân đường của một trường vectơ)
Cho $\boldsymbol{\gamma} \colon [a, b] \to \mathbb{R}^n$ trơn từng khúc với phân hoạch $t_0 < \dots < t_k$, và cho $\mathbf{F}$ là một trường vectơ liên tục trên một tập mở $U$ chứa vết của $\boldsymbol{\gamma}$. Tích phân đường của $\mathbf{F}$ dọc theo $\boldsymbol{\gamma}$ là
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \sum_{i=1}^{k} \int_{t_{i-1}}^{t_i} \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt . $$ {#eq:li-vector}
Nếu $\mathbf{F}$ là một lực, tích phân đường là công của $\mathbf{F}$ dọc theo $\boldsymbol{\gamma}$.
:::

Ta viết $\int_a^b \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ cho tổng này khi không có gì nhầm lẫn. Trong mặt phẳng, với $\mathbf{F} = (P, Q)$ và $\boldsymbol{\gamma} = (x, y)$, hàm dưới dấu tích phân là $P x' + Q y'$, và ta viết
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} P \, dx + Q \, dy = \int_a^b \big( P(\boldsymbol{\gamma}(t)) \, x'(t) + Q(\boldsymbol{\gamma}(t)) \, y'(t) \big) \, dt . $$ {#eq:li-plane}
Các ký hiệu $dx$ và $dy$ thay cho $x'(t) \, dt$ và $y'(t) \, dt$. Trong không gian, ta viết $\int_{\boldsymbol{\gamma}} P \, dx + Q \, dy + R \, dz$ theo cùng cách.

Hai tích phân đường có liên hệ với nhau. Nếu $\boldsymbol{\gamma}$ chính quy, tiếp tuyến đơn vị của nó là $\mathbf{T} = \boldsymbol{\gamma}' / \lVert \boldsymbol{\gamma}' \rVert$, và $\mathbf{F}(\boldsymbol{\gamma}) \cdot \boldsymbol{\gamma}' = (\mathbf{F} \cdot \mathbf{T}) \lVert \boldsymbol{\gamma}' \rVert$. Vậy
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot \mathbf{T} \, ds , $$ {#eq:li-tangential}
tức là tích phân đường theo độ dài cung của thành phần tiếp tuyến của $\mathbf{F}$.

Phương pháp tính một tích phân đường của một trường vectơ có bốn bước.

1. Viết đường cong dưới dạng $\boldsymbol{\gamma}(t)$, $a \le t \le b$, theo từng khúc nếu nó có góc.
2. Tính vận tốc $\boldsymbol{\gamma}'(t)$.
3. Thay $\boldsymbol{\gamma}(t)$ vào $\mathbf{F}$ và lập tích vô hướng $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$.
4. Lấy tích phân hàm này của $t$ từ $a$ đến $b$, rồi cộng các khúc lại.

Nếu bước 4 không có nguyên hàm dạng đóng, máy tính có thể làm nó bằng công thức Simpson (@def:simpson-rule). Hàm Go dưới đây nhận trường, đường cong và vận tốc của nó, rồi áp dụng công thức cho hàm dưới dấu tích phân của bước 3.

```go file=examples/N2/lineint/lineint.go region=simpson
g := func(t float64) float64 {
    F, v := f(gamma(t)), dgamma(t)
    return F.X*v.X + F.Y*v.Y
}
h := (b - a) / float64(n)
s := g(a) + g(b)
for k := 1; k < n; k++ {
    w := 2.0
    if k%2 == 1 {
        w = 4
    }
    s += w * g(a+float64(k)*h)
}
return s * h / 3
```

::: example ex:li-opening (Công trong hình mở đầu)
Trong @fig:li-work-along-curve, $\mathbf{F}(x, y) = (y + 0.4, \, 0.6)$ và $\boldsymbol{\gamma}(t) = (t, \sin t)$ với $0 \le t \le 2\pi$. Khi đó $\boldsymbol{\gamma}'(t) = (1, \cos t)$ và $\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) = \sin t + 0.4 + 0.6 \cos t$. Tích phân của $\sin t$ và $\cos t$ trên một chu kỳ đầy đủ bằng 0, nên
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} (\sin t + 0.4 + 0.6\cos t) \, dt = 0.8\pi \approx 2.51 . $$
Hàm dưới dấu tích phân âm giữa hai không điểm của nó gần $t = 2.95$ và $t = 5.39$, phần nét đứt của đường cong.
:::

::: example ex:li-circle (Quanh đường tròn đơn vị)
Cho $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$ với $0 \le t \le 2\pi$, nên $\boldsymbol{\gamma}'(t) = (-\sin t, \cos t)$. Với trường quay $(-y, x)$, hàm dưới dấu tích phân là $\sin^2 t + \cos^2 t = 1$, và
$$ \int_{\boldsymbol{\gamma}} -y \, dx + x \, dy = 2\pi . $$
Với trường bán kính $(x, y)$, hàm dưới dấu tích phân là $-\cos t \sin t + \sin t \cos t = 0$, và tích phân đường bằng 0. Trường quay luôn đẩy dọc theo đường tròn, còn trường bán kính trực giao với nó.
:::

::: example ex:li-two-paths (Hai đường đi có cùng hai đầu)
Cho $\mathbf{F}(x, y) = (y^2, x)$. Dọc theo đoạn thẳng $\boldsymbol{\gamma}_1(t) = (t, t)$ từ $(0, 0)$ đến $(1, 1)$,
$$ \int_{\boldsymbol{\gamma}_1} y^2 \, dx + x \, dy = \int_0^1 (t^2 + t) \, dt = \frac13 + \frac12 = \frac56 . $$
Dọc theo parabol $\boldsymbol{\gamma}_2(t) = (t, t^2)$ giữa cùng hai điểm đó, $dx = dt$ và $dy = 2t \, dt$, nên
$$ \int_{\boldsymbol{\gamma}_2} y^2 \, dx + x \, dy = \int_0^1 (t^4 + 2t^2) \, dt = \frac15 + \frac23 = \frac{13}{15} . $$
Hai giá trị khác nhau. Nói chung, một tích phân đường phụ thuộc vào đường đi, chứ không chỉ vào hai đầu của nó. @sec:li-conservative tìm các trường mà tích phân đường của chúng chỉ phụ thuộc vào hai đầu.
:::

Các quy tắc sau suy ra từ các quy tắc của tích phân một biến.

::: proposition prop:li-rules (Các quy tắc của tích phân đường)
Cho $\mathbf{F}$ và $\mathbf{G}$ là các trường vectơ liên tục trên một tập mở $U$, cho $c \in \mathbb{R}$, và cho $\boldsymbol{\gamma}$, $\boldsymbol{\gamma}_1$ và $\boldsymbol{\gamma}_2$ là các đường cong trơn từng khúc trong $U$.

1. $\int_{\boldsymbol{\gamma}} (\mathbf{F} + c\mathbf{G}) \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} + c \int_{\boldsymbol{\gamma}} \mathbf{G} \cdot d\mathbf{r}$.
2. Nếu $\boldsymbol{\gamma}_1$ kết thúc tại nơi $\boldsymbol{\gamma}_2$ bắt đầu, thì $\int_{\boldsymbol{\gamma}_1 + \boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r} = \int_{\boldsymbol{\gamma}_1} \mathbf{F} \cdot d\mathbf{r} + \int_{\boldsymbol{\gamma}_2} \mathbf{F} \cdot d\mathbf{r}$.
3. Nếu $\lVert \mathbf{F} \rVert \le M$ trên vết của $\boldsymbol{\gamma}$ và $L$ là độ dài của $\boldsymbol{\gamma}$, thì $\big| \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} \big| \le M L$.
:::

::: proof
Phần 1 là tính tuyến tính của tích phân trên mỗi khúc. Với phần 2, đường cong nối trên $[a, b + d - c]$ là $\boldsymbol{\gamma}_1$ trên $[a, b]$ và $t \mapsto \boldsymbol{\gamma}_2(t - b + c)$ trên $[b, b + d - c]$. Tích phân trên khoảng thứ hai là tích phân của $\boldsymbol{\gamma}_2$ trên $[c, d]$ sau phép tịnh tiến $u = t - b + c$, có $du = dt$. Với phần 3, bất đẳng thức Cauchy-Schwarz cho $|\mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)| \le M \lVert \boldsymbol{\gamma}'(t) \rVert$. Lấy tích phân trên mỗi khúc rồi cộng lại. Tổng các tích phân của $\lVert \boldsymbol{\gamma}' \rVert$ là $L$ theo @thm:arc-length-integral.
:::

::: lean prop:li-rules
:::

## Đường cong cho bởi các điểm

Một vết GPS hoặc đầu ra của một chương trình vẽ cho một đường cong dưới dạng một danh sách điểm $\mathbf{p}_0, \mathbf{p}_1, \dots, \mathbf{p}_m$, không có công thức. Khi đó ta thay đường cong bằng đường gấp khúc đi qua các điểm và dùng trường tại trung điểm của mỗi dây cung:
$$ \int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} \approx \sum_{k=0}^{m-1} \mathbf{F}\Big( \frac{\mathbf{p}_k + \mathbf{p}_{k+1}}{2} \Big) \cdot (\mathbf{p}_{k+1} - \mathbf{p}_k) . $$ {#eq:li-polyline}
Đây là công thức trung điểm trên mỗi dây cung. Trong Go:

```go file=examples/N2/lineint/lineint.go region=polyline
s := 0.0
for k := 0; k+1 < len(p); k++ {
    d := Vec{p[k+1].X - p[k].X, p[k+1].Y - p[k].Y}
    m := Vec{(p[k].X + p[k+1].X) / 2, (p[k].Y + p[k+1].Y) / 2}
    F := f(m)
    s += F.X*d.X + F.Y*d.Y
}
return s
```

Với trường quay và $m$ điểm cách đều trên đường tròn đơn vị, công thức cho đúng $m \sin(2\pi/m)$, vì mỗi dây cung trực giao với bán kính đi qua trung điểm của nó. Với $m = 10, 100, 1000$, sai số xấp xỉ $-0.41$, $-0.0041$ và $-0.000041$. Số điểm gấp mười lần cho sai số nhỏ hơn một trăm lần, như với công thức trung điểm trong một biến. @exr:li-compute dùng cùng hàm này cho số vòng quấn.

::: pitfall pit:li-ds-or-dr
Hai tích phân đường có phần tử khác nhau. Trong $\int_{\boldsymbol{\gamma}} f \, ds$, phần tử là $ds = \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$, có chuẩn và không có hướng. Trong $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$, phần tử là vectơ $d\mathbf{r} = \boldsymbol{\gamma}'(t) \, dt$, không có chuẩn. Một lỗi thường gặp là đưa $\lVert \boldsymbol{\gamma}' \rVert$ vào tích phân thứ hai, hoặc bỏ nó ra khỏi tích phân thứ nhất.
:::

::: check chk:li-integrals
1. Tính $\int_{\boldsymbol{\gamma}} x \, ds$ dọc theo đoạn thẳng từ $(0, 0)$ đến $(3, 4)$.
2. Tính $\int_{\boldsymbol{\gamma}} y \, dx - x \, dy$ quanh đường tròn đơn vị, đi ngược chiều kim đồng hồ một vòng.
3. Tính công của $\mathbf{F}(x, y, z) = (x, y, z)$ dọc theo đường xoắn ốc $(\cos t, \sin t, t)$ với $0 \le t \le 2\pi$.
:::
