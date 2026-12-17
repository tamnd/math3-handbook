---
title: Mẫu chuẩn
source: content/P1-probability/13-simulation/05-sim-normal.md
source_hash: "76290f20"
translator: agent
reviewed_by: ""
---

Phân phối chuẩn là phân phối được dùng nhiều nhất trong mô phỏng. Định lý giới hạn trung tâm đặt nó vào các khoảng sai số, và các mô hình của nhiễu, của giá cả và của phép đo dùng nó trực tiếp. Hàm phân vị của nó không có công thức, và @sec:sim-rejection đã cho một bộ lấy mẫu với tỉ lệ chấp nhận 76 phần trăm. George Box và Mervin Muller tìm ra năm 1958 một phương pháp chính xác dùng hai số đều cho hai số chuẩn, hoàn toàn không có loại bỏ [@box1958]. Chương 7 đã gặp phương pháp này như một hệ quả của tọa độ cực (@ex:jd-polar-normal). Mục này phát biểu nó như một định lý của mô phỏng, đưa ra một phiên bản không có sin và không có côsin, và xây dựng các phân phối chuẩn khác từ nó.

## Phép biến đổi Box-Muller

::: theorem thm:box-muller (Phép biến đổi Box-Muller)
Cho $U_1$ và $U_2$ độc lập và có phân phối đều trên $(0, 1)$. Đặt
$$ R = \sqrt{-2 \ln U_1} , \qquad \Theta = 2\pi U_2 , \qquad Z_1 = R \cos\Theta , \qquad Z_2 = R \sin\Theta . $$
Khi đó $Z_1$ và $Z_2$ độc lập, và mỗi biến có phân phối chuẩn tắc.
:::

::: lean thm:box-muller
:::

Chứng minh được để lại cho @exr:sim-box-muller-full. Bài tập đó tính mật độ của $(Z_1, Z_2)$ bằng phép đổi biến của @thm:jd-change-of-variables, như trong @ex:jd-polar-normal.

::: algorithm alg:box-muller (Phép biến đổi Box-Muller)
Đầu vào: một nguồn số đều. Đầu ra: hai mẫu chuẩn tắc độc lập.

1. Lấy $U_1$ đều trên $(0, 1]$ và $U_2$ đều trên $[0, 1)$.
2. Đặt $R = \sqrt{-2 \ln U_1}$ và $\Theta = 2\pi U_2$.
3. Trả về $R \cos\Theta$ và $R \sin\Theta$.
:::

@fig:box-muller cho thấy ánh xạ làm gì. Một đường thẳng đứng $u_1 = c$ trong hình vuông đơn vị đi tới đường tròn bán kính $\sqrt{-2 \ln c}$, và một đường nằm ngang $u_2 = c$ đi tới tia có góc $2\pi c$. Các điểm có $u_1$ nhỏ, một dải mỏng ở cạnh trái của hình vuông, đi ra rất xa. Dải $u_1 < e^{-2} \approx 0.135$ đi tới phần bên ngoài đường tròn bán kính 2, và đây là xác suất $\mathbb{P}(Z_1^2 + Z_2^2 > 4) = e^{-2}$.

::: figure fig:box-muller {fig=p1-box-muller width=1}
Phép biến đổi Box-Muller. (a) 1000 điểm đều trong hình vuông đơn vị, với các đường thẳng đứng $u_1 = 0.05, 0.3, 0.8$ và các đường nằm ngang $u_2 = 0.125, 0.375, 0.625, 0.875$. (b) Ảnh của chúng, 1000 cặp số chuẩn tắc độc lập. Các đường thẳng đứng đi tới các đường tròn bán kính $2.45$, $1.55$ và $0.67$, và các đường nằm ngang đi tới các tia dọc theo các đường chéo.
:::

## Phương pháp tọa độ cực

Sin và côsin tốn thời gian, và George Marsaglia cùng Thomas Bray tìm ra một cách tránh chúng năm 1964 [@marsaglia1964]. Một điểm đều trong hình tròn đơn vị có góc đều, và bình phương khoảng cách từ nó đến tâm có phân phối đều. Vậy chính điểm đó cho côsin, sin và một số đều cho bán kính.

::: example ex:sim-polar-method (Một ví dụ mẫu: phương pháp tọa độ cực)
Lấy $V_1$ và $V_2$ đều trên $(-1, 1)$, độc lập, cho đến khi $S = V_1^2 + V_2^2$ thỏa mãn $0 < S < 1$. Đây là phép loại bỏ từ hình vuông vào hình tròn, với tỉ lệ chấp nhận $\frac\pi4$. Sau đó trả về $Z_i = V_i \sqrt{-2 \ln S / S}$ với $i = 1, 2$. Với điều kiện được chấp nhận, $S$ có phân phối đều trên $(0, 1)$, và góc của điểm $(V_1, V_2)$ có phân phối đều và độc lập với $S$ (@exr:sim-polar-method). Vậy $V_1 / \sqrt S$ và $V_2 / \sqrt S$ là côsin và sin của một góc đều, và $\sqrt{-2 \ln S}$ là $R$ của @thm:box-muller với $U_1 = S$.
:::

## Các phân phối chuẩn khác

Phân phối chuẩn tắc cho mọi phân phối chuẩn khác qua các ánh xạ affine (@thm:normal-affine): $\mu + \sigma Z$ có phân phối $\mathcal N(\mu, \sigma^2)$. Các cặp có một hệ số tương quan cho trước cũng được tạo theo cách tương tự.

::: example ex:sim-bivariate-normal (Một ví dụ mẫu: các cặp chuẩn tương quan)
Cho $Z_1$ và $Z_2$ độc lập và có phân phối chuẩn tắc, cho $-1 < \rho < 1$, và đặt $X = Z_1$ và $Y = \rho Z_1 + \sqrt{1 - \rho^2} \, Z_2$. Khi đó $\operatorname{Var}(Y) = \rho^2 + (1 - \rho^2) = 1$ theo @thm:variance-of-sum, và $\operatorname{Cov}(X, Y) = \rho$ theo @prop:jd-covariance-rules. Vậy $(X, Y)$ là cặp chuẩn hai chiều chuẩn tắc với hệ số tương quan $\rho$ của @def:bivariate-normal.
:::

::: pitfall pit:sim-sum-of-twelve (Mười hai số đều không phải là một số chuẩn)
Các chương trình cũ tạo một mẫu chuẩn dưới dạng $U_1 + \dots + U_{12} - 6$. Theo định lý giới hạn trung tâm, phân phối của nó gần với $\mathcal N(0, 1)$: kỳ vọng là 0 và phương sai là $12 \cdot \frac1{12} = 1$. Nhưng tổng nằm trong $[-6, 6]$, nên các đuôi bị sai. Xác suất thực $\mathbb{P}(|Z| > 6)$ vào khoảng $2 \cdot 10^{-9}$, còn tổng cho 0. Một mô phỏng các biến cố hiếm với bộ lấy mẫu này cho các câu trả lời sai. Phép biến đổi Box-Muller là chính xác và tốn ít chi phí hơn.
:::

::: check chk:sim-normal
1. Các số đều là $u_1 = e^{-2}$ và $u_2 = \frac14$. Tính cặp Box-Muller.
2. Làm thế nào để tạo một mẫu của $\mathcal N(5, 4)$ từ một mẫu chuẩn tắc $Z$?
3. Trong phương pháp tọa độ cực, tỉ lệ các cặp số đều bị loại bỏ là bao nhiêu?
:::
