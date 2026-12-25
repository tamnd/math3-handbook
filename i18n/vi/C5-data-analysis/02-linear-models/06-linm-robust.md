---
title: "Hồi quy vững"
source: content/C5-data-analysis/02-linear-models/06-linm-robust.md
source_hash: "e3fc6516"
translator: agent
reviewed_by: ""
---

Bình phương tối thiểu cho mỗi xe một lực kéo tỉ lệ với phần dư của nó, nên một lỗi đánh máy biến 18 dặm trên một galông thành 180 sẽ đẩy đường thẳng đi rất xa.

## Sự sụp đổ

::: definition def:linm-breakdown-point (Điểm sụp đổ)
Cho $T$ ánh xạ một tập dữ liệu $Z$ gồm $n$ điểm thành một vectơ $T(Z)$ trong $\mathbb{R}^p$. Với $1 \le m \le n$, cho $Z_m$ là một tập dữ liệu bất kỳ nhận được từ $Z$ bằng cách thay $m$ điểm của nó bằng các điểm tùy ý. **Điểm sụp đổ** của $T$ tại $Z$ là
$$ \varepsilon^*(T, Z) = \min \Bigl\{ \frac{m}{n} : \sup_{Z_m} \lVert T(Z_m) - T(Z) \rVert = \infty \Bigr\} . $$
Nếu $T(Z_m)$ không xác định với một $Z_m$ nào đó, cận trên đúng được lấy là $\infty$.
:::

::: lean def:linm-breakdown-point
:::

Với một hồi quy, một điểm là một cặp $(x_i, y_i)$.

::: theorem thm:linm-breakdown (Điểm sụp đổ của bình phương tối thiểu và của trung vị) {lean="none: thư viện này có điểm sụp đổ của bình phương tối thiểu, nhưng chưa có điểm sụp đổ của trung vị"}
1. Cho $X$ có hạng $p$ và có một cột toàn số một. Ước lượng bình phương tối thiểu có $\varepsilon^* = 1/n$ tại mọi tập dữ liệu. Nếu $y_i$ được thay bằng $y_i + t$, thì $\hat\beta$ thay đổi một lượng $t\,(X^{\mathsf T} X)^{-1} x_i$.
2. Trung vị mẫu của $n$ số có $\varepsilon^* = \lceil n/2 \rceil / n$ tại mọi tập dữ liệu.
:::

::: proof
1. Ước lượng $\hat\beta = (X^{\mathsf T} X)^{-1} X^{\mathsf T} y$ tuyến tính theo $y$, và $y + t e_i$ cộng thêm $t x_i$ vào $X^{\mathsf T} y$. Hàng $x_i$ có phần tử 1 của hệ số chặn, nên thay đổi $t (X^{\mathsf T} X)^{-1} x_i$ là $t$ nhân một vectơ khác không cố định. Một điểm bị thay là đủ.
2. @exr:linm-breakdown-median yêu cầu chứng minh, một phép đếm các điểm ở mỗi phía của trung vị.
:::

Với các xe, một lỗi đánh máy 162 trong mức tiết kiệm nhiên liệu của xe đầu tiên, một chiếc Chevrolet Chevelle Malibu, làm hệ số góc của @eq:linm-line thay đổi 0.30. Ta muốn một mô hình khớp gần với trung vị hơn mà vẫn giữ được phần lớn hiệu quả của trung bình.

## Hàm tổn thất Huber

Năm 1964, P. J. Huber đề xuất một hàm tổn thất bậc hai với các phần dư nhỏ và tuyến tính với các phần dư lớn [@huber1964].

::: definition def:linm-huber (Hàm tổn thất Huber)
Cho $c > 0$. **Hàm tổn thất Huber** với ngưỡng cắt $c$ là
$$ \rho_c(r) = \begin{cases} \frac12 r^2 , & \lvert r \rvert \le c , \\ c \lvert r \rvert - \frac12 c^2 , & \lvert r \rvert > c . \end{cases} $$ {#eq:linm-huber}
Đạo hàm của nó là $\psi_c(r) = \max(-c, \min(c, r))$.
:::

::: lean def:linm-huber
:::

@fig:linm-huber so sánh nó với hàm tổn thất bình phương và hàm tổn thất tuyệt đối.

::: figure fig:linm-huber {fig=c5-linm-huber width=0.85}
Ba hàm tổn thất của một phần dư $r$: hàm tổn thất bình phương $r^2/2$, hàm tổn thất tuyệt đối $\lvert r \rvert$ (nét đứt), và hàm tổn thất Huber $\rho_1$ với $c = 1$. Hàm tổn thất Huber đi theo parabol giữa các đường nét đứt tại $\pm 1$ và bên ngoài chúng là một đường thẳng song song với hàm tổn thất tuyệt đối, thấp hơn nó nửa đơn vị.
:::

::: proposition prop:linm-huber-convex (Hàm tổn thất Huber là lồi)
Hàm $\rho_c$ là [[convex-function|lồi]] và khả vi liên tục, với đạo hàm $\psi_c$, không giảm và bị chặn bởi $c$. Với mọi $X$ và $y$, hàm $F(\beta) = \sum_i \rho_c(y_i - x_i^{\mathsf T} \beta)$ là lồi, và $\beta$ cực tiểu hóa $F$ khi và chỉ khi
$$ \sum_{i=1}^{n} \psi_c(y_i - x_i^{\mathsf T} \beta)\, x_i = 0 . $$ {#eq:linm-huber-equations}
:::

::: lean prop:linm-huber-convex
:::

@exr:linm-huber-convex yêu cầu chứng minh.

::: definition def:linm-m-estimator (Ước lượng M)
Cho $\rho : \mathbb{R} \to [0, \infty)$ là hàm chẵn, với $\rho(0) = 0$, và không giảm trên $[0, \infty)$, và cho $s > 0$ là một thang đo. Một **ước lượng M** của $\beta$ là một điểm cực tiểu của $\sum_i \rho\bigl( (y_i - x_i^{\mathsf T} \beta)/s \bigr)$.
:::

::: lean def:linm-m-estimator
:::

Hàm tổn thất $r^2/2$ cho bình phương tối thiểu, $\lvert r \rvert$ cho độ lệch tuyệt đối nhỏ nhất, và $\rho_k$ cho ước lượng Huber. Chữ M là viết tắt của kiểu hợp lý cực đại (maximum likelihood type), vì $\rho = -\log f$ cho ước lượng hợp lý cực đại với một mật độ sai số $f$.

Bản thân thang đo $s$ không được bị các điểm ngoại lai kéo, nên ta lấy $s = 1.4826 \cdot \operatorname{MAD}$ của các phần dư bình phương tối thiểu (@def:desc-mad). Vì $\rho_k(r/s) = \rho_{ks}(r)/s^2$, ta làm việc với $\rho_c$ và $c = ks$, với giá trị thông dụng $k = 1.345$. Với sai số có phân phối chuẩn và một tham số vị trí, [[asymptotic-relative-efficiency|hiệu quả tương đối tiệm cận]] của ước lượng Huber so với trung bình là
$$ \frac{(2\Phi(k) - 1)^2}{2\Phi(k) - 1 - 2k\varphi(k) + 2k^2 (1 - \Phi(k))} , $$
bằng $(E\, \psi_k'(Z))^2 / E\, \psi_k(Z)^2$ với $Z$ có phân phối chuẩn tắc. Với $k = 1.345$ nó bằng 0.950.

## Bình phương tối thiểu có trọng số lặp

Viết $w(r) = \psi_c(r)/r = \min(1, c/\lvert r \rvert)$, với $w(0) = 1$. Khi đó @eq:linm-huber-equations trở thành $\sum_i w(r_i)\, r_i\, x_i = 0$, các phương trình chuẩn của [[weighted-least-squares|bình phương tối thiểu có trọng số]] với các trọng số phụ thuộc vào $\beta$.

::: definition def:linm-irls (Bình phương tối thiểu có trọng số lặp)
Cho $\rho$ là một hàm tổn thất với đạo hàm $\psi$, và cho $w(r) = \psi(r)/r$, thác triển tới $r = 0$ theo tính liên tục, là dương. Bắt đầu từ $\beta^0$, chẳng hạn mô hình khớp bình phương tối thiểu. **Bình phương tối thiểu có trọng số lặp**, hay IRLS, lặp lại với $t = 0, 1, \ldots$: tính các phần dư $r_i^t = y_i - x_i^{\mathsf T} \beta^t$ và các trọng số $w_i = w(r_i^t)$, và cho $\beta^{t+1}$ cực tiểu hóa $\sum_i w_i (y_i - x_i^{\mathsf T} \beta)^2$.
:::

::: lean def:linm-irls
:::

Một điểm bất động thỏa mãn $\sum_i \psi(r_i)\, x_i = 0$, nên với hàm tổn thất Huber nó cực tiểu hóa $F$ theo @prop:linm-huber-convex.

::: theorem thm:linm-irls-descent (IRLS làm giảm hàm mục tiêu Huber)
Cho $X$ có hạng $p$, cho $F(\beta) = \sum_i \rho_c(y_i - x_i^{\mathsf T} \beta)$, và cho $\beta^{t+1}$ là một bước IRLS từ $\beta^t$ với $w(r) = \min(1, c/\lvert r \rvert)$. Khi đó $F(\beta^{t+1}) \le F(\beta^t)$, với dấu bằng chỉ khi $\beta^{t+1} = \beta^t$.
:::

::: proof
Cho $g(u) = \rho_c(\sqrt{u})$ với $u \ge 0$. Đạo hàm của nó là $1/2$ trên $[0, c^2]$ và $c/(2\sqrt{u})$ trên $(c^2, \infty)$, liên tục và không tăng, nên $g$ lõm và nằm dưới các tiếp tuyến của nó: $g(u) \le g(u_0) + g'(u_0)(u - u_0)$. Với $u = r^2$, $u_0 = r_0^2$ và $g'(r_0^2) = \frac12 w(r_0)$, điều này trở thành
$$ \rho_c(r) \le \rho_c(r_0) + \tfrac12 w(r_0) (r^2 - r_0^2) \qquad \text{for all } r , $$ {#eq:linm-majorizer}
với dấu bằng tại $r = r_0$.

Đặt $r_0 = r_i^t$ và $r = y_i - x_i^{\mathsf T} \beta$, và cộng theo $i$. Tổng các vế phải là một hàm $G(\beta)$ với $F \le G$ ở mọi nơi và $F(\beta^t) = G(\beta^t)$. Sai khác một hằng số, $G(\beta)$ là $\frac12 \sum_i w_i (y_i - x_i^{\mathsf T} \beta)^2$, nên $\beta^{t+1}$ cực tiểu hóa $G$. Khi đó
$$ F(\beta^{t+1}) \le G(\beta^{t+1}) \le G(\beta^t) = F(\beta^t) . $$
Mọi $w_i > 0$ và $X$ có hạng $p$, nên $G$ lồi ngặt và $\beta^{t+1}$ là điểm cực tiểu duy nhất của nó. Nếu $F(\beta^{t+1}) = F(\beta^t)$, thì $G(\beta^t) = G(\beta^{t+1})$, nên $\beta^t$ cũng cực tiểu hóa $G$, và $\beta^t = \beta^{t+1}$.
:::

::: lean thm:linm-irls-descent
:::

Hàm $G$ là một hàm trội bậc hai của $F$, và @exr:linm-irls-general mở rộng chứng minh cho mọi hàm tổn thất có $g$ lõm.

::: algorithm alg:linm-irls (Hồi quy Huber bằng IRLS)
**Đầu vào:** $X$ có hạng $p$, $y$, ngưỡng cắt $k$ (mặc định 1.345), một dung sai và một số bước tối đa.

1. Khớp $\beta$ bằng bình phương tối thiểu (@alg:linm-qr-fit), và cho $s$ là $1.4826$ nhân MAD của các phần dư của nó. Đặt $c = ks$.
2. Tính $r_i = y_i - x_i^{\mathsf T} \beta$ và $w_i = \min(1, c/\lvert r_i \rvert)$.
3. Nhân hàng $i$ của $X$ và $y_i$ với $\sqrt{w_i}$, và khớp $\beta$ bằng @alg:linm-qr-fit trên dữ liệu đã nhân.
4. Nếu $F(\beta)$ giảm ít hơn dung sai nhân giá trị của nó, dừng. Nếu không, quay lại bước 2.

**Đầu ra:** $\beta$, các trọng số và các giá trị của $F$. Mỗi bước tốn một phân tích QR.
:::

```go file=examples/C5/linmodel/linmodel.go region=irls-step
f := X.MulVec(beta)
Xw, yw := mat.New(n, p), make([]float64, n)
for i := 0; i < n; i++ {
    w := 1.0
    if r := math.Abs(y[i] - f[i]); r > c {
        w = c / r // the weight psi(r)/r of the quadratic majorizer
    }
    sw := math.Sqrt(w)
    for j := 0; j < p; j++ {
        Xw.Set(i, j, sw*X.At(i, j))
    }
    yw[i] = sw * y[i]
}
beta = FitQR(Xw, yw).Beta
```

## Hai ví dụ

Dữ liệu thứ nhất, trong @fig:linm-robust, được mô phỏng bằng một bộ sinh đồng dư tuyến tính với hạt giống cố định 2026. Chúng gồm 35 điểm gần đường thẳng $y = 2 + 0.5x$, với $x$ phân phối đều trên $[0, 10]$ và sai số có phân phối chuẩn với độ lệch chuẩn 0.5, và năm điểm ngoại lai gần $y = 0$ tại $x = 7.5, 8, 8.5, 9, 9.5$.

::: figure fig:linm-robust {fig=c5-linm-robust width=0.85}
Dữ liệu mô phỏng: 35 điểm gần đường thẳng $y = 2 + 0.5x$ (xám) và năm điểm ngoại lai gần $y = 0$ (rỗng). Đường bình phương tối thiểu $2.43 + 0.283\, x$ (nét đứt) bị kéo xuống về phía các điểm ngoại lai và nằm dưới phần lớn các điểm xám ở bên phải. Đường Huber $1.90 + 0.470\, x$ (màu nhấn) đi theo các điểm xám.
:::

Các phần dư bình phương tối thiểu cho $s = 1.051$ và $c = 1.413$. IRLS đạt tới đường Huber sau 7 bước, và hàm mục tiêu giảm từ 51.622 xuống 43.303, 42.985 và 42.983 trong ba bước đầu. Năm điểm ngoại lai kết thúc với trọng số giữa 0.21 và 0.25, và cả 35 điểm tốt giữ trọng số 1.

Với mức tiết kiệm nhiên liệu theo khối lượng của các xe, $c = 4.908$, và IRLS cho $45.016 - 7.354\, x$ sau 9 bước, so với $46.217 - 7.647\, x$ của bình phương tối thiểu. Thay đổi là nhỏ, như các khoảng cách Cook đã dự đoán. Trong 88 xe có trọng số IRLS $w_i$ dưới 1, có 12 xe có trọng số dưới 0.5, thấp nhất là Mazda GLC với 0.287 và VW Dasher diesel với 0.316.

## Bình phương tối thiểu cắt tỉa

Ước lượng Huber không chặn lực kéo của một hàng $x_i$ nằm xa các hàng khác, nên trong hồi quy điểm sụp đổ của nó vẫn là $1/n$. Bình phương tối thiểu cắt tỉa [@rousseeuw1984] cực tiểu hóa tổng của $h$ bình phương phần dư nhỏ nhất, với $h$ gần $n/2$, và chống chịu được một nửa dữ liệu. Hàm mục tiêu của nó không lồi.

::: check chk:linm-robust
1. Tính $\rho_2(1)$, $\rho_2(5)$ và $\psi_2(5)$.
2. Tại sao thang đo $s$ phải lấy từ MAD mà không lấy từ độ lệch chuẩn của các phần dư bình phương tối thiểu?
3. Trong IRLS cho hàm tổn thất Huber, những điểm nào nhận trọng số 1?
:::
