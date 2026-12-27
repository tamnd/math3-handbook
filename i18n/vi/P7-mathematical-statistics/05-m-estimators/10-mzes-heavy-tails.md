---
title: "Ước lượng kỳ vọng khi đuôi nặng"
source: content/P7-mathematical-statistics/05-m-estimators/10-mzes-heavy-tails.md
source_hash: "1b232a94"
translator: agent
reviewed_by: ""
---

Đôi khi chính kỳ vọng $\mu$ của phân phối là điều ta muốn biết, chẳng hạn tổn thất trung bình của một công ty bảo hiểm. Giả sử ta chỉ biết rằng phương sai $\sigma^2$ hữu hạn. Theo bất đẳng thức Chebyshev, sai số của $\bar X$ nhiều nhất là $\sigma / \sqrt{n \delta}$ với xác suất ít nhất $1 - \delta$. Trong lớp phân phối này, không thể cải thiện cấp của cận đó (@exr:mzes-mean-tail). Với $\delta = 0.001$, thừa số $1/\sqrt \delta$ là $32$. Với dữ liệu chuẩn, thừa số này chỉ khoảng $3.3$.

## Trung vị của các trung bình

Cho $n = K b$. Chia dữ liệu thành $K$ khối có cỡ $b$ theo một cách không phụ thuộc vào các giá trị của chúng. **Trung vị của các trung bình** là trung vị của $K$ trung bình của các khối. Khi $K$ chẵn, đó là trung bình của hai giá trị ở giữa.

::: theorem thm:mzes-median-of-means (Sai số của trung vị của các trung bình) {lean="none: Mathlib có bất đẳng thức Hoeffding, nhưng không có ước lượng này"}
Cho $X_1, \ldots, X_n$ độc lập và có cùng một phân phối, với kỳ vọng $\mu$ và phương sai $\sigma^2 < \infty$, và cho $n$ là một bội của $K$. Với xác suất ít nhất $1 - e^{-K/8}$, trung vị của các trung bình $\hat\mu$ với $K$ khối thỏa mãn $\lvert \hat\mu - \mu \rvert \le 2 \sigma \sqrt{K/n}$.
:::

::: proof
Trung bình của mỗi khối có phương sai $\sigma^2 K / n$. Ta gọi một khối là xấu nếu trung bình của nó khác $\mu$ một lượng lớn hơn $2 \sigma \sqrt{K/n}$. Theo bất đẳng thức Chebyshev, xác suất để một khối là xấu nhiều nhất là $\frac14$. Nếu có ít hơn $\frac K2$ khối xấu thì hơn một nửa các trung bình của các khối nằm trong khoảng quanh $\mu$. Khi đó trung bình ở giữa cũng nằm trong khoảng này, hoặc cả hai trung bình ở giữa khi $K$ chẵn. Vậy muốn sai số lớn hơn $2 \sigma \sqrt{K/n}$ thì phải có ít nhất $\frac K2$ khối xấu. Số khối xấu là tổng của $K$ biến độc lập trong $[0, 1]$, với kỳ vọng nhiều nhất là $\frac K4$. Theo bất đẳng thức Hoeffding (@thm:hoeffding), xác suất để số này ít nhất là $\frac K4 + \frac K4$ nhiều nhất là $\exp(-2 K (\frac14)^2) = e^{-K/8}$.
:::

Với một $\delta$ cho trước, ta lấy $K$ gần $8 \ln \frac1\delta$. Khi đó cận xấp xỉ $5.7 \, \sigma \sqrt{\ln(1/\delta)/n}$, với căn bậc hai của một lôgarit như đối với dữ liệu chuẩn. Nhưng ta phải chọn $\delta$ trước khi tính ước lượng.

::: example ex:mzes-mom (Xác suất 0.999)
Cho $n = 1008$ và $K = 56$, mỗi khối có $18$ giá trị. Khi đó $e^{-7} < 0.001$, và sai số nhiều nhất là $2 \sigma \sqrt{56/1008} = 0.471 \sigma$ với xác suất ít nhất $0.999$. Với trung bình mẫu, bất đẳng thức Chebyshev cho $0.996 \sigma$ ở cùng xác suất. Với dữ liệu chuẩn, con số này là $0.104 \sigma$. @fig:mzes-median-of-means cho thấy một mô phỏng.
:::

::: figure fig:mzes-median-of-means {fig=p7-mzes-median-of-means width=0.8}
Xác suất để sai số lớn hơn $t \sigma$, tính từ $200000$ mẫu mô phỏng với $n = 1008$. Các giá trị là $\pm U^{-0.4}$ với dấu ngẫu nhiên và $U$ đều trên $(0, 1)$. Phương sai của chúng là $5$, và phân phối của chúng có đuôi nặng. Đường nét liền ứng với trung bình, và đường nét đứt ứng với trung vị của $56$ trung bình của các khối. Dấu chấm là cận của @ex:mzes-mom.
:::

## Hằng số tốt hơn và nhiều chiều

Các kết quả của phần này được phát biểu theo nguồn của chúng, không có chứng minh. **Ước lượng Catoni** là một không điểm của $\sum_i \psi(\alpha (x_i - \theta))$ với một hàm $\psi$ không giảm thỏa mãn $-\ln(1 - u + \frac{u^2}{2}) \le \psi(u) \le \ln(1 + u + \frac{u^2}{2})$. Với phương sai $\sigma^2$ đã biết, một $\alpha$ thích hợp phụ thuộc vào $\delta$, và $n > 2 \ln \frac2\delta$, sai số của ước lượng này nhiều nhất là $\sigma \sqrt{2 \ln(2/\delta) / (n - 2 \ln(2/\delta))}$ với xác suất ít nhất $1 - \delta$ [@catoni2012]. Với $n = 1008$ và $\delta = 0.001$, cận này là $0.124 \sigma$. Jasper Lee và Paul Valiant có một ước lượng cho $\delta$ và $n$ cho trước mà không cần biết phương sai. Sai số của nó nhiều nhất là $(1 + o(1)) \, \sigma \sqrt{2 \ln(1/\delta)/n}$ với xác suất ít nhất $1 - \delta$, trong đó $o(1) \to 0$ khi $\delta \to 0$ và $\ln(1/\delta)/n \to 0$. Hằng số $\sqrt 2$ không thể nhỏ hơn [@leevaliant2022]. Với mỗi hằng số $L$ thay cho $\sqrt 2$, có một số $\delta_L > 0$ không phụ thuộc vào $n$ và có tính chất sau. Không có một ước lượng chung nào có cận sai số $L \sigma \sqrt{(1 + \ln(1/\delta))/n}$ cho mọi $\delta$ giữa $\delta_L$ và $1$ và mọi phân phối có phương sai hữu hạn [@devroye2016].

Trong trường hợp nhiều chiều, cho dữ liệu nằm trong $\mathbb{R}^d$ với ma trận hiệp phương sai $\Sigma$, và gọi $\lambda$ là trị riêng lớn nhất của ma trận này. Gábor Lugosi và Shahar Mendelson mô tả một ước lượng dựa trên các trung bình của các khối, với $\delta$ cho trước. Sai số của ước lượng này nhiều nhất là một hằng số nhân với $\sqrt{\operatorname{tr} \Sigma / n} + \sqrt{\lambda \ln(2/\delta) / n}$, với xác suất ít nhất $1 - \delta$ [@lugosimendelson2019]. Đây là cấp của sai số của trung bình đối với dữ liệu chuẩn. Nếu một tỉ lệ $\varepsilon$ của dữ liệu là sai thì trong trường hợp xấu nhất, vectơ các trung vị có sai số tăng theo $\sqrt d$. Hai nhóm nghiên cứu đã tìm ra các thuật toán nhanh với sai số nhỏ hơn nhiều. Một thuật toán xét dữ liệu chuẩn với $\mu$ và $\Sigma$ chưa biết, và tìm một phân phối chuẩn trong thời gian đa thức. Với $n$ lớn, khoảng cách $d_{TV}$ từ phân phối này đến phân phối thật có cấp $\varepsilon \, (\ln \frac1\varepsilon)^{3/2}$, không có thừa số $d$ [@diakonikolas2019]. Thuật toán kia chỉ cần các mômen cấp bốn bị chặn, và có sai số với một thừa số $\sqrt{\ln d}$ [@lairaovempala2016].

::: check chk:mzes-heavy-tails
1. Tính trung vị của các trung bình với $K = 3$ cho dữ liệu $1, 3, 10, 20, 5, 7$ theo thứ tự này.
2. Với $n = 1008$ và $\delta = 0.01$, bạn sẽ chọn $K$ nào, và cận của sai số là bao nhiêu?
3. Vì sao các khối không được phụ thuộc vào các giá trị? Hãy nghĩ đến các khối của dữ liệu đã sắp xếp.
:::
