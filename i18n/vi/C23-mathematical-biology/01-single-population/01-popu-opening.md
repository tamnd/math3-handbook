---
title: Số liệu điều tra và một đường cong
source: content/C23-mathematical-biology/01-single-population/01-popu-opening.md
source_hash: "ef3471e5"
translator: agent
reviewed_by: ""
---

Hoa Kỳ đếm dân số của mình mười năm một lần. Bảng dưới đây cho ba trong các số liệu mà Raymond Pearl và Lowell Reed dùng năm 1920, và bốn số liệu về sau. Cả bảy số đều lấy từ Cục Điều tra Dân số Hoa Kỳ [@census2002, page A-1], và Pearl và Reed cũng in đúng ba số đầu tiên ấy [@pearlreed1920, page 277]. Ba con số có thể cho bạn biết sự tăng trưởng sẽ dừng ở đâu không?

| Năm | 1790 | 1850 | 1910 | 1920 | 1950 | 1960 | 1970 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số dân, triệu | 3.929 | 23.192 | 91.972 | 105.711 | 151.326 | 179.323 | 203.302 |


Từ 1790 đến 1850 dân số tăng 5.9 lần trong sáu mươi năm, còn từ 1850 đến 1910 nó tăng 4.0 lần. Sự tăng trưởng chậm lại. Pearl và Reed dùng [[logistic-equation|phương trình logistic]]
$$ x' = r x \Big( 1 - \frac{x}{K} \Big) , \qquad r > 0 , \ K > 0 , $$ {#eq:popu-logistic}
trong đó tốc độ tăng trưởng trên mỗi cá thể giảm theo một đường thẳng từ $r$ tại $x = 0$ xuống $0$ tại $x = K$. Các nghiệm của nó với $0 < x(0) < K$ là
$$ x(t) = \frac{K}{1 + c e^{-rt}} , \qquad c = \frac{K}{x(0)} - 1 > 0 . $$ {#eq:popu-logistic-solution}
Đường cong có ba hằng số $K$, $r$ và $c$, nên ba số liệu có thể xác định nó. Mẹo là nhìn vào $1/x$, bằng $1/K + (c/K) e^{-rt}$: một hàm mũ tiến tới một hằng số.

::: proposition prop:popu-three-points (Một đường cong logistic qua ba số liệu) {lean="none: đây là một bài tập đại số, không có nội dung cho thư viện; chứng minh là ba dòng tính toán"}
Cho $0 < p_0 < p_1 < p_2$ là các số liệu tại các thời điểm $0$, $h$ và $2h$. Đặt $u_i = 1/p_i$, $d_1 = u_0 - u_1$ và $d_2 = u_1 - u_2$. Một đường cong @eq:popu-logistic-solution với $r > 0$, $K > 0$ và $c > 0$ đi qua ba số liệu khi và chỉ khi
$$ d_2 < d_1 \qquad \text{và} \qquad d_2^2 < (d_1 - d_2) u_2 . $$
Khi đó đường cong là duy nhất, $e^{-rh} = d_2/d_1$, và
$$ K = \frac{2 p_0 p_1 p_2 - p_1^2 (p_0 + p_2)}{p_0 p_2 - p_1^2} . $$ {#eq:popu-three-points}
:::

::: proof
Đường cong đi qua các số liệu khi và chỉ khi $u_i = s + b \rho^i$ với $i = 0, 1, 2$, trong đó $s = 1/K > 0$, $b = c/K > 0$ và $\rho = e^{-rh} \in (0, 1)$. Khi đó $d_1 = b(1 - \rho)$ và $d_2 = b \rho (1 - \rho)$, nên $\rho = d_2/d_1$, và $d_2 < d_1$. Ngoài ra $s = u_2 - b \rho^2 = u_2 - d_2^2/(d_1 - d_2)$, và $s > 0$ là điều kiện thứ hai.

Ngược lại, nếu cả hai điều kiện đúng, hãy đặt $\rho = d_2/d_1$, $b = d_1/(1 - \rho)$ và $s = u_2 - b\rho^2 > 0$. Các số này cho lại $u_0$, $u_1$ và $u_2$, và chỉ chúng mới làm được như vậy. Để có công thức, ta thấy $u_1 - s$ là trung bình nhân của $u_0 - s$ và $u_2 - s$:
$$ (u_1 - s)^2 = (u_0 - s)(u_2 - s) , \qquad \text{nên} \qquad s = \frac{u_0 u_2 - u_1^2}{u_0 + u_2 - 2 u_1} . $$
Nhân tử số và mẫu số với $p_0 p_1^2 p_2$, rồi lấy nghịch đảo.
:::

::: example ex:popu-census (Dự báo của năm 1920)
Với $h = 60$ năm và các số liệu của 1790, 1850 và 1910, @eq:popu-three-points cho $K = 197.27$ triệu, và $e^{-60r} = 0.1525$ cho $r = 0.0313$ mỗi năm. Pearl và Reed tìm thấy cùng giới hạn đó, "197,274,000 roughly" (khoảng 197 274 000) [@pearlreed1920, page 285]. Đường cong dốc nhất tại $x = K/2$ (@sec:popu-growth-laws), và nó đi qua điểm này vào thời điểm 1914.3. Bảng sau so sánh đường cong với các số liệu về sau [@census2002, page A-1].

| Năm | 1920 | 1950 | 1960 | 1970 | 1990 |
| --- | --- | --- | --- | --- | --- |
| Điều tra dân số, triệu | 105.71 | 151.33 | 179.32 | 203.30 | 248.72 |
| Đường cong, triệu | 107.39 | 148.68 | 159.23 | 167.94 | 180.44 |

Đường cong đúng khá tốt trong bốn mươi năm. Sau đó số liệu của 1960 cao hơn nó 20 triệu, và số liệu của 1970 vượt cả chính $K$. Hàm `ThreePoint` trong phần ví dụ tính các số này.

```go file=examples/C23/growth/growth.go region=threepoint
// ThreePoint fits the logistic curve x(t) = K/(1 + c e^{-rt}) through the
// counts p0, p1, p2 at the times 0, h, 2h. It returns K and r.
func ThreePoint(p0, p1, p2, h float64) (k, r float64) {
    k = (2*p0*p1*p2 - p1*p1*(p0+p2)) / (p0*p2 - p1*p1)
    r = -math.Log((k/p1-1)/(k/p0-1)) / h
    return k, r
}
```
:::

::: pitfall pit:popu-census-digits (Một giới hạn từ ba con số rất mong manh)
Với các số liệu đầy đủ 3 929 214, 23 191 876 và 91 972 266, công thức cho $K = 197.30$ triệu. Một bảng khác của Cục Điều tra Dân số cho 92 228 496 người vào năm 1910 [@census2011, Table 1], và với số này $K = 198.95$. Một thay đổi 0.3 phần trăm trong một số liệu làm $K$ thay đổi 0.8 phần trăm. Tệ hơn nữa, hai điều kiện của @prop:popu-three-points có thể không thỏa mãn. Các số liệu 10, 20 và 40 tăng theo một hệ số cố định, nên $d_2^2 = (d_1 - d_2) u_2$, và không có đường cong logistic nào đi qua chúng.
:::

Đường cong logistic chỉ biết cỡ của quần thể. Nó không tính đến tuổi, không có nhập cư, và không có thay đổi nào trong điều kiện sống: $r$ và $K$ cố định. Một số liệu vượt xa $K$ cho biết một điều cố định như vậy đã thay đổi, nhưng đường cong không nói được đó là điều gì. Phần còn lại của chương vẫn dùng một con số cho cỡ quần thể. Nó hỏi điều gì xảy ra khi tốc độ tăng trưởng trên mỗi cá thể phụ thuộc vào nhiều thứ hơn là cỡ.

::: check chk:popu-opening
1. Chứng tỏ rằng đường cong @eq:popu-logistic-solution là nghiệm của @eq:popu-logistic.
2. Hãy tìm đường cong logistic qua các số liệu 10, 20 và 30 tại các thời điểm 0, 1 và 2.
3. Một quần thể có 100 cá thể tại $t = 0$, và đường cong logistic qua ba số liệu cho $K = 400$ và $r = \ln 3$. Khi nào quần thể đạt 300?
:::
