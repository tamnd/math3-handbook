---
title: "Giá trị bị thiếu bằng EM"
source: content/C5-data-analysis/08-mixture-models/07-gmm-missing.md
source_hash: "cd441595"
translator: agent
reviewed_by: ""
---

Trong một bảng có lỗ hổng, các phần tử bị thiếu chính là các biến ẩn. @sec:dmx-missing đã điền 6 giá trị mã lực bị thiếu của Auto MPG bằng trung bình và bằng một đường hồi quy. Mục này điền chúng bằng EM.

## Mô hình

Giả sử $(x_i, y_i)$, $i = 1, \dots, n$, là các cặp độc lập từ một phân phối chuẩn hai chiều với các trung bình $\mu_x, \mu_y$ và ma trận hiệp phương sai có các phần tử $\sigma_{xx}, \sigma_{xy}, \sigma_{yy}$. Mọi $x_i$ đều được quan sát. Giá trị $y_i$ được quan sát với $i$ thuộc một tập $O$ và bị thiếu với $i$ thuộc tập $\mathcal{M}$ gồm $m$ chỉ số còn lại, với $1 \le m < n$. Các giá trị thiếu ngẫu nhiên khi biết $x$, như trong @def:dmx-missing-mechanisms, và các tham số của cơ chế tách biệt với các tham số của phân phối chuẩn. Khi đó ta có thể cực đại hóa hàm hợp lý của các giá trị quan sát được như thể mẫu hình các lỗ hổng là cố định [@rubin1976].

[[bivariate-normal-distribution|Phân phối chuẩn hai chiều]] cho một đường thẳng của $y$ khi biết $x$. Với
$$ \beta = \frac{\sigma_{xy}}{\sigma_{xx}} , \qquad \tau^2 = \sigma_{yy} - \beta^2 \sigma_{xx} , $$ {#eq:gmm-cond}
phân phối có điều kiện của $y_i$ khi biết $x_i$ là phân phối chuẩn với trung bình $\mu_y + \beta (x_i - \mu_x)$ và phương sai $\tau^2$.

## Hai bước

Hàm log hợp lý của dữ liệu đầy đủ là tuyến tính theo năm tổng của $x_i$, $y_i$, $x_i^2$, $x_i y_i$ và $y_i^2$, nên bước E thay mỗi tổng bằng kỳ vọng có điều kiện của nó. Với $i \in \mathcal{M}$,
$$ E(y_i \mid x_i) = \hat y_i = \mu_y + \beta (x_i - \mu_x) , \qquad E(y_i^2 \mid x_i) = \hat y_i^2 + \tau^2 , $$
được tính với các tham số hiện tại. Với $i \in O$ đặt $\hat y_i = y_i$. Bước M là phép khớp hợp lý cực đại của một mẫu chuẩn với các tổng đã được bổ sung, với số chia $n$:
$$ \mu_y' = \frac1n \sum_i \hat y_i , \qquad \sigma_{xy}' = \frac1n \sum_i (x_i - \mu_x')(\hat y_i - \mu_y') , \qquad \sigma_{yy}' = \frac1n \sum_i (\hat y_i - \mu_y')^2 + \frac{m}{n} \tau^2 , $$
còn $\mu_x'$ và $\sigma_{xx}'$ là trung bình và phương sai của các $x_i$. Số hạng $\frac{m}{n}\tau^2$ là phần mà phép điền bằng hồi quy của @sec:dmx-missing bỏ sót: một giá trị điền là một phỏng đoán có độ phân tán $\tau^2$.

::: algorithm alg:gmm-em-missing (EM cho một cặp chuẩn với $y$ bị thiếu)
1. đầu vào: các cặp, với $y_i$ bị thiếu khi $i \in \mathcal{M}$, và một điểm khởi đầu, chẳng hạn trung bình và ma trận hiệp phương sai sau khi điền khuyết bằng trung bình
2. lặp lại cho đến khi $\ell$ thay đổi ít hơn một dung sai:
3. | bước E: với $i \in \mathcal{M}$, $\hat y_i \leftarrow \mu_y + \beta (x_i - \mu_x)$; với $i \in O$, $\hat y_i \leftarrow y_i$
4. | bước M: tính năm tổng với $\hat y_i$, cộng $m \tau^2$ vào tổng của các $\hat y_i^2$, và lấy các trung bình và ma trận hiệp phương sai với số chia $n$
5. trả về các tham số và các giá trị điền $\hat y_i$
:::

```go file=examples/C5/mixture/missing.go region=gmm-em-missing
n := float64(len(x))
fill := make([]float64, len(x))
var sx, sy, sxx, sxy, syy float64
for i := range x {
    yi, extra := y[i], 0.0
    if math.IsNaN(yi) { // the E step: E(y | x) and E(y^2 | x) = E(y | x)^2 + tau^2
        yi, extra = d.Cond(x[i]), d.Tau2()
    }
    fill[i] = yi
    sx += x[i]
    sy += yi
    sxx += x[i] * x[i]
    sxy += x[i] * yi
    syy += yi*yi + extra
}
mx, my := sx/n, sy/n // the M step: the mean and covariance of the completed sums
next := Normal2{Mx: mx, My: my, Sxx: sxx/n - mx*mx, Sxy: sxy/n - mx*my, Syy: syy/n - my*my}
```

## Giới hạn của EM

Viết $d_i = x_i - \bar x$, trong đó $\bar x$ là trung bình của cả $n$ giá trị $x_i$. Gọi $\hat a + \hat b \, d$ là đường bình phương tối thiểu của $y$ theo $d$ chỉ khớp trên các chỉ số thuộc $O$, và gọi $\mathrm{RSS}_O$ là tổng bình phương các [[residual|phần dư]] của nó.

::: theorem thm:gmm-missing-normal (EM cho một cặp chuẩn có giá trị bị thiếu) {lean="none: định lý nói về các bước lặp của EM cho một cặp chuẩn, và Mathlib không có thuật toán EM, cũng không có các mômen có điều kiện của một phân phối chuẩn hai chiều, vốn xác định các bước của nó"}
Giả thiết rằng các $x_i$ với $i \in O$ không bằng nhau hết, và khởi động EM với $\tau^2 \ge 0$.

1. Sau bước đầu tiên, $\mu_x = \bar x$ và $\sigma_{xx} = \frac1n \sum_i d_i^2$, và chúng giữ nguyên.
2. Gọi $\theta_t = (\mu_y, \beta)$ sau bước $t \ge 1$ và $\theta^* = (\hat a, \hat b)$. Khi đó $\theta_{t+1} - \theta^* = J (\theta_t - \theta^*)$ với một ma trận $2 \times 2$ cố định $J$ có các trị riêng nằm trong $[0, 1)$. Vì vậy các giá trị điền $\hat y_i$ dần về $\hat a + \hat b \, d_i$, các giá trị điền của bình phương tối thiểu trên các trường hợp đầy đủ.
3. $\tau^2$ dần về $\tau_*^2 = \mathrm{RSS}_O / (n - m)$. Một khi $\theta_t = \theta^*$, thì $\tau^2_{t+1} - \tau_*^2 = \frac{m}{n} (\tau^2_t - \tau_*^2)$.
:::

::: proof
Phần 1 đúng vì mọi $x_i$ đều được quan sát, nên ở mỗi bước, bước M tính trung bình và phương sai của chúng từ dữ liệu.

Với phần 2, lấy $t \ge 1$, để $\mu_x = \bar x$ và $\hat y_i = \mu_y + \beta d_i$ với $i \in \mathcal{M}$. Vì $\sum_i d_i = 0$, bước M và @eq:gmm-cond cho
$$ \mu_y' = \frac1n \sum_i \hat y_i , \qquad \beta' = \frac{\sigma'_{xy}}{\sigma'_{xx}} = \frac{\sum_i d_i \hat y_i}{\sum_i d_i^2} . $$
Đặt $u_i = (1, d_i)^{\mathsf T}$, $A = \sum_{i} u_i u_i^{\mathsf T} = \operatorname{diag}(n, \sum_i d_i^2)$ và $C = \sum_{i \in \mathcal{M}} u_i u_i^{\mathsf T}$. Khi đó hai phương trình trở thành
$$ A \, \theta_{t+1} = \sum_i u_i \hat y_i = \sum_{i \in O} u_i y_i + C \, \theta_t . $$
Ma trận $B = A - C = \sum_{i \in O} u_i u_i^{\mathsf T}$ xác định dương, vì các $d_i$ với $i \in O$ không bằng nhau hết. Các phương trình chuẩn của bình phương tối thiểu trên $O$ cho $B \theta^* = \sum_{i \in O} u_i y_i$, nên $A \theta^* = \sum_{i \in O} u_i y_i + C \theta^*$. Trừ hai đẳng thức cho $A(\theta_{t+1} - \theta^*) = C(\theta_t - \theta^*)$, nên $J = A^{-1} C$. Ma trận này có cùng các trị riêng với $A^{-1/2} C A^{-1/2}$, là một ma trận đối xứng. Với một vectơ đơn vị $v$ và $w = A^{-1/2} v$,
$$ v^{\mathsf T} A^{-1/2} C A^{-1/2} v = \frac{w^{\mathsf T} C w}{w^{\mathsf T} A w} = \frac{w^{\mathsf T} C w}{w^{\mathsf T} C w + w^{\mathsf T} B w} \in [0, 1) , $$
nên các trị riêng nằm trong $[0, 1)$, và $J^t \to 0$.

Với phần 3, viết $r_i = \hat y_i - \mu_y' - \beta' d_i$ với mọi $i$. Bước M và @eq:gmm-cond cho $\tau^{2\prime} = \sigma_{yy}' - \beta'^2 \sigma_{xx}' = \frac1n \sum_i r_i^2 + \frac{m}{n} \tau^2$, tức là trung bình bình phương phần dư của dữ liệu đã bổ sung cộng với số hạng đến từ bước E. Một khi $\theta_t = \theta^*$, thì cũng có $\theta_{t+1} = \theta^*$, các phần dư bằng 0 với $i \in \mathcal{M}$, và $\sum_i r_i^2 = \mathrm{RSS}_O$. Vì vậy $\tau^{2\prime} = \mathrm{RSS}_O / n + \frac{m}{n} \tau^2$, có điểm bất động là $\tau_*^2$, và hiệu co lại theo hệ số $\frac{m}{n}$. Trong trường hợp tổng quát $\sum_i r_i^2 \to \mathrm{RSS}_O$ khi $\theta_t \to \theta^*$, và cùng hệ thức truy hồi với số hạng đầu hội tụ cho ra giới hạn.
:::

@exr:gmm-missing-factor chứng tỏ rằng giới hạn này là ước lượng hợp lý cực đại.

## Auto MPG

Lấy $x$ là khối lượng và $y$ là mã lực của 398 chiếc xe, với $m = 6$ lỗ hổng. Khởi đầu từ phép điền khuyết bằng trung bình của @prop:dmx-mean-imputation, tại đó $\ell = -4964.4461$. EM đạt $\ell = -4964.3451$ sau 5 bước, với hệ số góc $\beta = 0.039177$ và $\tau^2 = 373.25$, bằng đúng $\hat b$ và $\mathrm{RSS}_O / 392$ cho 392 xe đầy đủ. Sáu giá trị điền chính là các giá trị của đường hồi quy trong @sec:dmx-missing.

| ước lượng mã lực | trung bình | phương sai | tương quan với khối lượng |
| --- | --- | --- | --- |
| 392 xe đầy đủ | 104.47 | 1481.57 | 0.8645 |
| điền khuyết bằng trung bình | 104.47 | 1459.18 | 0.8606 |
| EM | 104.19 | 1474.89 | 0.8639 |

Các phương sai dùng số chia $n - 1$, như trong @sec:dmx-missing. Trung bình của EM thấp hơn, vì các xe có lỗ hổng đều nhẹ (@fig:gmm-missing).

::: figure fig:gmm-missing {fig=c5-gmm-missing width=0.85}
Mã lực theo khối lượng của 392 xe đầy đủ của Auto MPG, cùng đường bình phương tối thiểu $-12.18 + 0.03918 \cdot \mathrm{weight}$. Sáu xe không có mã lực được vẽ hai lần: rỗng tại giá trị điền bằng trung bình 104.47, và đặc tại giá trị điền của EM trên đường thẳng. Các thanh vươn tới một độ lệch chuẩn có điều kiện $\tau = 19.32$ ở trên và ở dưới mỗi giá trị điền của EM.
:::

Ma trận $J$ của định lý cho tốc độ hội tụ. Phần tử góc trên bên trái của nó là $\frac{m}{n} = 0.0151$, tỷ lệ giá trị bị thiếu của $y$. Trị riêng lớn nhất của nó là 0.0209. Tỷ số giữa các sai số liên tiếp của $\beta$ dần về giá trị này. Nếu một nửa số giá trị của $y$ bị thiếu, sai số của $\tau^2$ sẽ chỉ co lại theo hệ số $\frac12$ ở mỗi bước.

::: check chk:gmm-missing
1. Vì sao EM cho mô hình này không bao giờ thay đổi $\mu_x$ và $\sigma_{xx}$ sau bước đầu tiên?
2. Với Auto MPG, EM cộng thêm gì vào tổng bình phương các giá trị điền, và vì sao?
3. Một tập dữ liệu có 40 phần trăm giá trị của $y$ bị thiếu. Gần giới hạn, sai số của $\tau^2$ co lại khoảng bao nhiêu ở mỗi bước?
:::

## Liên kết: EM và entropy tương đối {#sec:gmm-link-p3 link=P3}

Các chứng minh của @sec:gmm-em dùng các tổng trên một tập hữu hạn các giá trị ẩn. Với entropy tương đối của P3, đẳng thức $\ell(\theta) - F(q, \theta) = D(q \,\|\, f(\cdot \mid x; \theta))$ đúng với mọi biến ẩn, rời rạc, liên tục hay hỗn hợp, và chứng minh rằng hàm hợp lý không giảm vẫn như cũ.
