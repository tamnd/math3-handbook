---
title: Mẫu chuẩn
source: content/P1-probability/13-simulation/05-sim-normal.md
source_hash: "0ab9a5ec"
translator: agent
reviewed_by: ""
---

Phân phối chuẩn là phân phối được dùng nhiều nhất trong mô phỏng. Định lý giới hạn trung tâm đặt nó vào các khoảng sai số, và các mô hình của nhiễu, của giá cả và của phép đo dùng nó trực tiếp. Hàm phân vị của nó không có công thức, và @sec:sim-rejection đã cho một bộ lấy mẫu với tỉ lệ chấp nhận 76 phần trăm. George Box và Mervin Muller tìm ra năm 1958 một phương pháp chính xác dùng hai số đều cho hai số chuẩn, hoàn toàn không có loại bỏ [@box1958]. Chương 7 đã gặp phương pháp này như một hệ quả của tọa độ cực (@ex:jd-polar-normal). Mục này phát biểu nó như một định lý của mô phỏng, đưa ra một phiên bản không có sin và không có cosin, và xây dựng các phân phối chuẩn khác từ nó.

## Phép biến đổi Box-Muller

::: theorem thm:box-muller (Phép biến đổi Box-Muller)
Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $(0, 1)$. Đặt
$$ R = \sqrt{-2 \ln U_1} , \qquad \Theta = 2\pi U_2 , \qquad Z_1 = R \cos\Theta , \qquad Z_2 = R \sin\Theta . $$
Khi đó $Z_1$ và $Z_2$ độc lập, và mỗi biến có phân phối chuẩn tắc.
:::

::: proof
Trước hết là phân phối của $(R, \Theta)$. Với $r > 0$,
$$ \mathbb{P}(R > r) = \mathbb{P}\big( -2 \ln U_1 > r^2 \big) = \mathbb{P}\big( U_1 < e^{-r^2/2} \big) = e^{-r^2/2} , $$
nên $R$ có mật độ $r e^{-r^2/2}$ trên $(0, \infty)$, đạo hàm của $1 - e^{-r^2/2}$. Góc $\Theta$ có phân phối đều trên $(0, 2\pi)$, với mật độ $\frac1{2\pi}$. Là các hàm của $U_1$ và $U_2$ độc lập, $R$ và $\Theta$ độc lập (@prop:jd-functions-independent). Vậy $(R, \Theta)$ có mật độ đồng thời
$$ g(r, \theta) = \frac1{2\pi} \, r e^{-r^2/2} \quad \text{trên } E = (0, \infty) \times (0, 2\pi) $$
theo @thm:independence-product-density.

Ánh xạ $S(r, \theta) = (r \cos\theta, r \sin\theta)$ là một song ánh từ $E$ lên mặt phẳng bỏ đi nửa đường thẳng $\{(x, 0) : x \ge 0\}$, và $(Z_1, Z_2) = S(R, \Theta)$. Ánh xạ ngược $T$ của nó đưa một điểm về tọa độ cực của điểm đó. Áp dụng @thm:jd-change-of-variables cho $T$, tức là từ $(R, \Theta)$ sang $(Z_1, Z_2)$. Jacobian của ánh xạ ngược $(x, y) \mapsto (r, \theta)$ là $1/r$, nghịch đảo của Jacobian $r$ của $S$. Vậy $(Z_1, Z_2)$ có mật độ đồng thời
$$ g\big(T(x, y)\big) \cdot \frac1r = \frac1{2\pi} \, r e^{-r^2/2} \cdot \frac1r = \frac1{2\pi} e^{-(x^2 + y^2)/2} = \frac{e^{-x^2/2}}{\sqrt{2\pi}} \cdot \frac{e^{-y^2/2}}{\sqrt{2\pi}} , $$
với $r^2 = x^2 + y^2$. Nửa đường thẳng có xác suất 0. Mật độ là tích của hai mật độ chuẩn tắc, nên $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc theo @thm:independence-product-density.
:::

Chứng minh dùng phép đổi biến của N2, qua @thm:jd-change-of-variables. @exr:sim-box-muller-full yêu cầu toàn bộ phép tính theo chiều ngược lại, như trong @ex:jd-polar-normal.

::: algorithm alg:box-muller (Phép biến đổi Box-Muller)
Đầu vào: một nguồn số đều. Đầu ra: hai mẫu chuẩn tắc độc lập.

1. Lấy $U_1$ đều trên $(0, 1]$ và $U_2$ đều trên $[0, 1)$.
2. Đặt $R = \sqrt{-2 \ln U_1}$ và $\Theta = 2\pi U_2$.
3. Trả về $R \cos\Theta$ và $R \sin\Theta$.
:::

Bước 1 lấy $U_1$ trong $(0, 1]$, để logarit hữu hạn. Mã Go tạo nó dưới dạng $1 - U$ từ một `Float64` trong $[0, 1)$.

```go file=examples/P1/sampling/sampling.go region=box-muller
u1 := 1 - rng.Float64() // in (0, 1], so the logarithm is finite
u2 := rng.Float64()
r := math.Sqrt(-2 * math.Log(u1))
theta := 2 * math.Pi * u2
return r * math.Cos(theta), r * math.Sin(theta)
```

Phép thử của gói rút $10^5$ cặp. Hai tọa độ có phương sai mẫu $0.9979$ và $1.0031$, và hệ số tương quan mẫu của chúng là $0.0031$. Với $10^5$ cặp, một hệ số tương quan cỡ $1/\sqrt{10^5} \approx 0.003$ là điều mà sự ngẫu nhiên tạo ra cho các tọa độ độc lập, theo định lý giới hạn trung tâm. Các tọa độ thứ nhất vượt qua phép kiểm định của @sec:sim-testing so với $\Phi$.

@fig:box-muller cho thấy ánh xạ làm gì. Một đường thẳng đứng $u_1 = c$ trong hình vuông đơn vị đi tới đường tròn bán kính $\sqrt{-2 \ln c}$, và một đường nằm ngang $u_2 = c$ đi tới tia có góc $2\pi c$. Các điểm có $u_1$ nhỏ, một dải mỏng ở cạnh trái của hình vuông, đi ra rất xa. Dải $u_1 < e^{-2} \approx 0.135$ đi tới phần bên ngoài đường tròn bán kính 2, và đây là xác suất $\mathbb{P}(Z_1^2 + Z_2^2 > 4) = e^{-2}$.

::: figure fig:box-muller {fig=p1-box-muller width=1}
Phép biến đổi Box-Muller. (a) 1000 điểm đều trong hình vuông đơn vị, với các đường thẳng đứng $u_1 = 0.05, 0.3, 0.8$ và các đường nằm ngang $u_2 = 0.125, 0.375, 0.625, 0.875$. (b) Ảnh của chúng, 1000 cặp số chuẩn tắc độc lập. Các đường thẳng đứng đi tới các đường tròn bán kính $2.45$, $1.55$ và $0.67$, và các đường nằm ngang đi tới các tia dọc theo các đường chéo.
:::

## Phương pháp tọa độ cực

Sin và cosin tốn thời gian, và George Marsaglia cùng Thomas Bray tìm ra một cách tránh chúng năm 1964 [@marsaglia1964]. Một điểm đều trong hình tròn đơn vị có góc đều, và bình phương khoảng cách từ nó đến tâm có phân phối đều. Vậy chính điểm đó cho cosin, sin và một số đều cho bán kính.

::: example ex:sim-polar-method (Một ví dụ mẫu: phương pháp tọa độ cực)
Lấy $V_1$ và $V_2$ đều trên $(-1, 1)$, độc lập, cho đến khi $S = V_1^2 + V_2^2$ thỏa mãn $0 < S < 1$. Đây là phép loại bỏ từ hình vuông vào hình tròn, với tỉ lệ chấp nhận $\frac\pi4$. Sau đó trả về
$$ Z_1 = V_1 \sqrt{\frac{-2 \ln S}{S}} , \qquad Z_2 = V_2 \sqrt{\frac{-2 \ln S}{S}} . $$
Với điều kiện được chấp nhận, $(V_1, V_2)$ có phân phối đều trong hình tròn, $S$ có phân phối đều trên $(0, 1)$, và góc của điểm có phân phối đều và độc lập với $S$ (@exr:sim-polar-method). Vậy $V_1 / \sqrt S$ và $V_2 / \sqrt S$ là cosin và sin của một góc đều, và $\sqrt{-2 \ln S}$ là $R$ của @thm:box-muller với $U_1 = S$. Với điểm $(V_1, V_2) = (0.6, 0.0)$, thừa số là $\sqrt{-2 \ln 0.36 / 0.36} \approx 2.38$, và cặp là $(1.43, 0)$. Phương pháp dùng $\frac4\pi \approx 1.27$ cặp số đều, một logarit và một căn bậc hai cho hai số chuẩn.
:::

Các thư viện dùng những phương pháp còn nhanh hơn. Hàm `NormFloat64` của Go dùng phương pháp ziggurat của Marsaglia và Wai Wan Tsang (2000) [@marsaglia2000], một phương pháp loại bỏ với một hàm bao gồm nhiều hình chữ nhật mỏng. Phần lớn các mẫu của nó chỉ cần một số nguyên ngẫu nhiên, một phép nhân và một phép so sánh. Các hàm của chương này đơn giản hơn và chậm hơn, và mục đích của chúng là cho thấy vì sao các phương pháp là đúng.

## Các phân phối chuẩn khác

Phân phối chuẩn tắc cho mọi phân phối chuẩn khác qua các ánh xạ affine (@thm:normal-affine): $\mu + \sigma Z$ có phân phối $\mathcal N(\mu, \sigma^2)$. Các cặp có một hệ số tương quan cho trước cũng được tạo theo cách tương tự.

::: example ex:sim-bivariate-normal (Một ví dụ mẫu: các cặp chuẩn tương quan)
Cho $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc, và cho $-1 < \rho < 1$. Đặt
$$ X = Z_1 , \qquad Y = \rho Z_1 + \sqrt{1 - \rho^2} \, Z_2 . $$
Khi đó $\operatorname{Var}(Y) = \rho^2 + (1 - \rho^2) = 1$ theo @thm:variance-of-sum, và $\operatorname{Cov}(X, Y) = \rho$ theo @prop:jd-covariance-rules. Vậy $(X, Y)$ là cặp chuẩn hai chiều chuẩn tắc với hệ số tương quan $\rho$ của @def:bivariate-normal. Với $\rho = 0.8$ và cặp Box-Muller $(Z_1, Z_2) = (1.0, -0.5)$, cặp thu được là $(1.0, \ 0.8 - 0.6 \cdot 0.5) = (1.0, 0.5)$.
:::

Trong $n$ chiều, một vectơ $Z$ gồm các mẫu chuẩn tắc độc lập và một ma trận $L$ cho vectơ $LZ$ với các hiệp phương sai $(L L^{\top})_{ij}$. A1 tìm một ma trận $L$ như vậy cho một ma trận hiệp phương sai cho trước bằng phân tích Cholesky. Ví dụ trên là trường hợp $n = 2$.

Các phân phối khi bình phương, Student và Cauchy cũng được tạo từ các mẫu chuẩn. Tổng của $k$ bình phương của các mẫu chuẩn tắc độc lập có phân phối $\chi^2(k)$ (@def:cl-chi-squared), và tỉ số $Z_1 / Z_2$ của hai mẫu chuẩn tắc độc lập có phân phối Cauchy chuẩn tắc.

::: pitfall pit:sim-sum-of-twelve (Mười hai số đều không phải là một số chuẩn)
Các chương trình cũ tạo một mẫu chuẩn dưới dạng $U_1 + \dots + U_{12} - 6$. Theo định lý giới hạn trung tâm, phân phối của nó gần với $\mathcal N(0, 1)$: kỳ vọng là 0 và phương sai là $12 \cdot \frac1{12} = 1$. Nhưng tổng nằm trong $[-6, 6]$, nên các đuôi bị sai. Xác suất thực $\mathbb{P}(|Z| > 6)$ vào khoảng $2 \cdot 10^{-9}$, còn tổng cho 0. Gần $|z| = 4$, tổng cho $\mathbb{P}(|X| > 4) \approx 1.7 \cdot 10^{-5}$, thay vì giá trị thực $6.3 \cdot 10^{-5}$. Một mô phỏng các biến cố hiếm với bộ lấy mẫu này cho các câu trả lời sai. Phép biến đổi Box-Muller là chính xác và tốn ít chi phí hơn.
:::

::: check chk:sim-normal
1. Các số đều là $u_1 = e^{-2}$ và $u_2 = \frac14$. Tính cặp Box-Muller.
2. Làm thế nào để tạo một mẫu của $\mathcal N(5, 4)$ từ một mẫu chuẩn tắc $Z$?
3. Trong phương pháp tọa độ cực, tỉ lệ các cặp số đều bị loại bỏ là bao nhiêu?
:::
