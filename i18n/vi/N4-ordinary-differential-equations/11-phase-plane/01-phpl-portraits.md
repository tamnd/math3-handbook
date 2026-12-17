---
title: "Chân dung pha"
source: content/N4-ordinary-differential-equations/11-phase-plane/01-phpl-portraits.md
source_hash: "bafbbcdc"
translator: agent
reviewed_by: ""
---

Trong chương này $W$ là một tập mở trong $\mathbb{R}^2$ và $\mathbf{f} = (f, g) \colon W \to \mathbb{R}^2$ thuộc lớp $C^1$. Ta nghiên cứu hệ ôtônôm
$$ x' = f(x, y) , \qquad y' = g(x, y) . $$ {#eq:phpl-system}
Qua mỗi điểm của $W$ có đúng một quỹ đạo (@def:exu-orbit), và hai quỹ đạo thì hoặc trùng nhau hoặc rời nhau (@prop:exu-orbits-disjoint). Chân dung pha của hệ là bức tranh của $W$ được cắt thành các quỹ đạo của nó. Mục này cho thấy cách phác họa nó bằng tay và cách một chương trình vẽ nó.

## Ba loại quỹ đạo

Cho $\mathbf{x}$ là một nghiệm cực đại của @eq:phpl-system. Nếu $\mathbf{x}$ là hằng, quỹ đạo của nó là một điểm cân bằng, tức là một điểm $\mathbf{p}$ có $\mathbf{f}(\mathbf{p}) = \mathbf{0}$. Nếu $\mathbf{x}(t_1) = \mathbf{x}(t_2)$ với một cặp $t_1 < t_2$ nào đó và $\mathbf{x}$ không là hằng, thì theo @exr:exu-periodic nghiệm này tuần hoàn và quỹ đạo của nó là một đường cong đóng. Trong trường hợp còn lại $\mathbf{x}$ là đơn ánh, và quỹ đạo của nó là một đường cong không bao giờ trở lại một điểm mà nó đã đi qua. Vậy có ba loại quỹ đạo: các điểm, các đường cong đóng và các đường cong đơn ánh. Một quỹ đạo đóng không thể co lại thành một điểm hay tự cắt, vì trường không triệt tiêu trên nó.

Trong mặt phẳng, một quỹ đạo đóng là một ràng buộc mạnh. Nó là một đường cong đóng đơn, nên theo định lý đường cong Jordan (@thm:jordan-curve) nó cắt mặt phẳng thành một phần trong và một phần ngoài. Một quỹ đạo xuất phát ở phần trong thì ở lại phần trong, vì nó không thể cắt quỹ đạo đóng. Đây là lý do khiến các hệ phẳng đơn giản hơn nhiều so với các hệ trong $\mathbb{R}^3$, và nó đứng sau phần lớn các kết quả của chương này và chương sau.

## Vẽ tay một chân dung pha

Một bản phác họa chân dung pha theo năm bước.

1. Tìm các điểm cân bằng, tức là các nghiệm của $f(x, y) = 0$ và $g(x, y) = 0$.
2. Tìm loại của mỗi điểm cân bằng $\mathbf{p}$ từ ma trận Jacobi $D\mathbf{f}(\mathbf{p})$ theo @thm:lsys-classification. Gần một điểm yên ngựa, một điểm nút hay một điểm tiêu, chân dung pha trông giống chân dung pha của hệ tuyến tính $\mathbf{u}' = D\mathbf{f}(\mathbf{p}) \mathbf{u}$, như Chương 9 chứng minh. Một tâm của hệ tuyến tính có thể biến thành một đường xoắn ốc, nên với nó loại tuyến tính không quyết định được gì.
3. Vẽ các đường đẳng khuynh không, tức là các đường cong $f = 0$, nơi trường thẳng đứng, và $g = 0$, nơi trường nằm ngang. @sec:phpl-nullclines xét chúng.
4. Trong mỗi miền giữa các đường đẳng khuynh không, tìm dấu của $f$ và $g$, và đánh dấu hướng của trường.
5. Tìm các quỹ đạo đặc biệt: các đường thẳng bất biến, các quỹ đạo đóng từ một tích phân đầu, và các quỹ đạo đi vào hoặc rời khỏi mỗi điểm yên ngựa.

Các quỹ đạo của bước cuối có một cái tên. Một quỹ đạo dần tới một điểm yên ngựa khi $t \to \infty$ hoặc khi $t \to -\infty$, và không phải chính điểm yên ngựa đó, được gọi là một **đường phân lưu**. Một điểm yên ngựa có bốn đường như vậy, hai đường đi vào dọc theo vectơ riêng của trị riêng âm và hai đường rời đi dọc theo vectơ riêng của trị riêng dương. Chương 9 chứng minh điều này bằng định lý đa tạp ổn định. Các đường phân lưu ngăn cách những quỹ đạo có hành vi khác nhau, như các đường cong màu nhấn của @fig:phpl-opening ngăn cách những lần đung đưa với những vòng quay.

::: example ex:phpl-duffing (Một giếng kép có cản)
Xét phương trình Duffing $x'' + \frac14 x' = x - x^3$, chuyển động của một hòn bi trong một thung lũng có hai giếng và có ma sát. Dưới dạng một hệ, nó là
$$ x' = y , \qquad y' = x - x^3 - \tfrac14 y . $$ {#eq:phpl-duffing}
Bước 1: $y = 0$ và $x - x^3 = 0$ cho các điểm cân bằng $(0, 0)$ và $(\pm 1, 0)$. Bước 2: ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & -\frac14 \end{pmatrix}$. Tại $(0, 0)$ định thức của nó là $-1$, nên gốc tọa độ là một điểm yên ngựa, với các trị riêng $0.883$ và $-1.133$. Tại $(\pm 1, 0)$ vết là $-\frac14$ và định thức là $2$, nên cả hai đều là điểm tiêu ổn định, với các trị riêng $-0.125 \pm 1.409 i$. Bước 3: đường đẳng khuynh không của $x'$ là trục $y = 0$, và của $y'$ là đường bậc ba $y = 4(x - x^3)$. Bước 4: phía trên trục $x$ tăng và phía dưới trục $x$ giảm; phía trên đường bậc ba $y$ giảm và phía dưới nó $y$ tăng. Bước 5: năng lượng $E = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$ thỏa $\frac{d}{dt} E = -\frac14 y^2 \le 0$, nên nó giảm dọc theo mỗi quỹ đạo. Hai đường phân lưu đi vào điểm yên ngựa chia mặt phẳng thành các quỹ đạo kết thúc tại $(1, 0)$ và các quỹ đạo kết thúc tại $(-1, 0)$.
:::

Ma sát làm mọi quỹ đạo mất năng lượng, và các đường phân lưu đi vào điểm yên ngựa cuộn ra giữa hai họ quỹ đạo. Một bản phác họa bằng tay chỉ có thể cho thấy điều này một cách đại khái. @fig:phpl-duffing cho thấy chân dung pha do chương trình dưới đây vẽ.

## Một chân dung pha do chương trình vẽ

Một chương trình vẽ chân dung pha bằng cách đi theo các quỹ đạo từ nhiều điểm ban đầu. Nó phải dừng mỗi quỹ đạo ở một thời điểm nào đó. Một quỹ đạo rời khỏi cửa sổ thì không còn quan trọng, và một quỹ đạo tiến gần một điểm cân bằng thì đi ngày càng chậm và sẽ tốn nhiều bước một cách vô ích.

::: algorithm alg:phpl-portrait (Một chân dung pha từ một lưới)
1. đầu vào: trường $\mathbf{f}$, một cửa sổ $[x_0, x_1] \times [y_0, y_1]$, các kích thước lưới $n_x$, $n_y$, một bước $h > 0$, một số bước $N$ và một tốc độ $\varepsilon > 0$
2. với mỗi tâm $\mathbf{p}$ của một ô thuộc lưới $n_x$ nhân $n_y$ của cửa sổ:
3. $\quad$ đi theo nghiệm từ $\mathbf{p}$ với $N$ bước của @alg:foe-rk4 có cỡ $-h$, và dừng trước một bước tại một điểm có $\lVert \mathbf{f} \rVert < \varepsilon$ và sau một bước rời khỏi cửa sổ
4. $\quad$ làm như vậy với bước $h$
5. $\quad$ nối hai đoạn, đoạn lùi được đảo ngược, thành một đường gấp khúc
6. trả về các đường gấp khúc
:::

Gói Go `phase` của tập này có phương pháp này dưới tên `Portrait`. Bước 3 là hàm `Orbit`, với những dòng sau.

```go file=examples/N4/phase/phase.go region=orbit
pts := [][2]float64{p}
y := []float64{p[0], p[1]}
for k := 0; k < n; k++ {
    v := f(0, y)
    if math.Hypot(v[0], v[1]) < eps {
        break // near an equilibrium
    }
    y = rk.RK4(f, 0, y, h)
    if !b.Contains(y) {
        break // left the frame
    }
    pts = append(pts, [2]float64{y[0], y[1]})
}
return pts
```

Phép thử tốc độ không chứng minh rằng quỹ đạo dần tới một điểm cân bằng. Nó chỉ nói rằng quỹ đạo đi chậm, và chương trình để kết luận lại cho người đọc bức tranh.

::: figure fig:phpl-duffing {fig=n4-phpl-duffing width=1.0}
Chân dung pha của hệ Duffing có cản @eq:phpl-duffing trên $[-2, 2] \times [-1.6, 1.6]$. Các quỹ đạo từ một lưới (màu xám) xoáy vào các điểm tiêu $(\pm 1, 0)$ (chấm). Hai đường phân lưu đi vào điểm yên ngựa $(0, 0)$ (màu nhấn) cuộn giữa các quỹ đạo kết thúc tại $(1, 0)$ và các quỹ đạo kết thúc tại $(-1, 0)$. Hai đường rời khỏi điểm yên ngựa (nét đứt) kết thúc tại các điểm tiêu.
:::

::: pitfall pit:phpl-grid-misses (Một lưới bỏ sót các đường phân lưu)
Các quỹ đạo từ một lưới hầu như không bao giờ xuất phát trên một đường phân lưu, vì một đường phân lưu là một đường cong và các điểm lưới trượt khỏi nó. Khi đó bức tranh cho thấy hai họ quỹ đạo với một khe hở giữa chúng, và người đọc phải đoán đường biên. Hãy tính riêng các đường phân lưu: xuất phát tại $\mathbf{p} \pm \delta \mathbf{v}$ với một điểm yên ngựa $\mathbf{p}$, một số $\delta$ nhỏ và một vectơ riêng $\mathbf{v}$ của $D\mathbf{f}(\mathbf{p})$. Đi theo quỹ đạo tiến tới với vectơ riêng của trị riêng dương và lùi lại với trị riêng âm.
:::

::: check chk:phpl-portraits
1. Tìm các điểm cân bằng của $x' = y$, $y' = -x + x^2$ và loại của chúng.
2. Một quỹ đạo của một hệ phẳng có thể là một hình số tám đi qua hai lần một điểm có $\mathbf{f} \ne \mathbf{0}$ không?
3. Trong @ex:phpl-duffing, tại điểm $(\frac12, 1)$ trường hướng theo chiều nào?
:::
