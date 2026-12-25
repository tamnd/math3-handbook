---
title: "Khử độ nhòe"
source: content/C6-signal-processing/08-image-processing/05-imgp-deblurring.md
source_hash: "ef9d2c1e"
translator: agent
reviewed_by: ""
---

Một máy ảnh di chuyển trong khi màn trập đang mở, và mỗi điểm để lại dấu trên nhiều điểm ảnh của một hàng. Nếu biết chuyển động này, ta có tính được bức ảnh nét không?

Để phần đại số được chính xác, trong mục này ta cho các chỉ số quay vòng. Vậy $i$ được lấy theo modulo $M$ và $j$ theo modulo $N$. Cho $\omega_n$ là số $e^{-2\pi \mathrm{i}/n}$. DFT của một ảnh là
$$ \hat f[k, l] = \sum_{i=0}^{M-1} \sum_{j=0}^{N-1} f[i, j] \, \omega_M^{ki} \, \omega_N^{lj} . $$ {#eq:imgp-dft}

::: definition def:imgp-blur (Mô hình của một ảnh nhòe)
Một ảnh nhòe có nhiễu là
$$ g = h * f + w , \qquad (h * f)[i, j] = \sum_{k=0}^{M-1} \sum_{l=0}^{N-1} h[k, l] \, f[i - k, \, j - l] , $$ {#eq:imgp-blur}
trong đó $f$ là ảnh nét, $h$ là một mặt nạ thực đã biết, gọi là *độ nhòe*, và $w$ là nhiễu. Các chỉ số quay vòng.
:::

::: lean def:imgp-blur
:::

Áp dụng cho cả hai chỉ số, định lý tích chập (@thm:tgi-convolution) biến đẳng thức này thành $\hat g = \hat h \hat f + \hat w$, một phương trình cho mỗi tần số. **Giải chập** là bài toán tìm $f$ từ $g$ và $h$. Ý tưởng đầu tiên là chia cho $\hat h$. Kết quả là $\hat f + \hat w / \hat h$. Với nhiễu trắng có độ lệch chuẩn $\sigma$, kỳ vọng của bình phương sai số là
$$ \sigma^2 \cdot \frac{1}{MN} \sum_{k, l} \frac{1}{|\hat h[k, l]|^2} $$ {#eq:imgp-plain-error}
trên mỗi điểm ảnh, nếu không có $\hat h[k, l]$ nào bằng $0$.

Chẳng hạn, cho $h$ là trung bình của $7$ điểm ảnh trên một hàng, với một bức ảnh có $64$ cột. Giá trị $|\hat h|$ nhỏ nhất là $0.0164$, và căn bậc hai của trung bình trong @eq:imgp-plain-error là $19.5$. Vậy nhiễu $0.01$, mà không ai nhìn thấy, trở thành nhiễu $0.195$.

## Bộ lọc Wiener

Như trong @sec:fltr-wiener, ta mô tả ảnh và nhiễu qua tính chất trung bình của chúng. Cho $f$ và $w$ là các ảnh ngẫu nhiên có kỳ vọng $0$, với các phần tử có mômen cấp hai hữu hạn. Giả sử hiệp phương sai của $f$ chỉ phụ thuộc vào hiệu của các điểm ảnh,
$$ \mathbb{E} \, f[i, j] \, f[i + k, \, j + l] = r_f[k, l] \qquad \text{với mọi } i, j , $$ {#eq:imgp-stationary}
và $w$ cũng vậy, với $r_w$. Cũng giả sử mọi phần tử của $f$ không tương quan với mọi phần tử của $w$. Các biến đổi $S_f = \hat r_f$ và $S_w = \hat r_w$ là các *phổ công suất*. Chúng là số thực và ít nhất bằng $0$, vì $\mathbb{E} |\hat f[k, l]|^2 = MN \, S_f[k, l]$. Với nhiễu trắng, $S_w = \sigma^2$.

::: proposition prop:imgp-wiener-deconvolution (Giải chập bằng bộ lọc Wiener) {lean="none: the least mean error among linear maps needs the two-dimensional discrete Fourier transform of random images with the power spectra of the model, which Mathlib does not combine"}
Trong mô hình này, cho $S_w[k, l] > 0$ với mọi $k, l$. Trong mọi ánh xạ tuyến tính $B \colon \mathbb{R}^{M \times N} \to \mathbb{R}^{M \times N}$, sai số trung bình $\mathbb{E} \lVert Bg - f \rVert^2$ nhỏ nhất với đúng một ánh xạ, là tích chập với mặt nạ $v$ có
$$ \hat v = \frac{\overline{\hat h} \, S_f}{|\hat h|^2 S_f + S_w} . $$ {#eq:imgp-wiener}
Sai số trung bình nhỏ nhất trên mỗi điểm ảnh là $\displaystyle \frac{1}{MN} \sum_{k, l} \frac{S_f S_w}{|\hat h|^2 S_f + S_w}$.
:::

Ý tưởng chính là ý tưởng của [[orthogonal-projection|phép chiếu trực giao]]. $Bg$ tốt nhất làm cho sai số không tương quan với mọi phần tử của $g$. Điều kiện này lại là một tích chập, và DFT giải nó theo từng tần số. Bạn thực hiện việc này trong @exr:imgp-wiener. Với $h = \delta$, tức là không nhòe, $\hat v = \frac{S_f}{S_f + S_w}$ là bộ lọc của @sec:fltr-wiener.

Ở nơi $|\hat h|^2 S_f$ lớn hơn $S_w$ nhiều, bộ lọc gần như chia cho $\hat h$. Ở nơi nó nhỏ hơn nhiều, thừa số $\hat h \hat v$ tác động lên ảnh gần bằng $0$.

Giả sử ta không biết gì về các phổ và đặt tỉ số $S_w / S_f$ bằng một hằng số $\lambda^2 > 0$. Khi đó
$$ \hat v = \frac{\overline{\hat h}}{|\hat h|^2 + \lambda^2} . $$ {#eq:imgp-tikhonov}
Đây là [[tikhonov-regularization|phương pháp Tikhonov]] (@def:svdc-tikhonov) cho ma trận $A$ của ánh xạ $f \mapsto h * f$. DFT chéo hóa $A$ với các số $\hat h[k, l]$, nên các giá trị kỳ dị của nó là $|\hat h[k, l]|$. Thừa số $\hat h \hat v = \frac{|\hat h|^2}{|\hat h|^2 + \lambda^2}$ là thừa số trong @thm:svdc-filter.

@fig:imgp-deblurring so sánh bộ lọc Wiener với phép chia đơn thuần.

::: figure fig:imgp-deblurring {fig=c6-imgp-deblurring width=0.95}
Từ trái sang phải: một bức ảnh thử có $64 \times 64$ điểm ảnh, bức ảnh bị nhòe trên $7$ điểm ảnh ở mỗi hàng và có nhiễu $0.01$, phép chia cho $\hat h$, và bộ lọc Wiener.
:::

Các giá trị của bức ảnh thử nằm giữa $0$ và $1$. Sai số là căn của trung bình các bình phương trên mọi điểm ảnh. Nó là $0.120$ với bức ảnh nhòe và $0.196$ sau phép chia, gần với dự đoán. Vậy phép chia làm cho bức ảnh xấu đi.

Với bộ lọc Wiener, ta trừ đi trung bình và lấy một mô hình cho hiệp phương sai. Đó là $v_0 \, 0.95^{|k| + |l|}$, lấy tổng trên mọi bản sao của $(k, l)$ modulo $64$, với $v_0$ là phương sai của bức ảnh. Sai số giảm xuống $0.070$. Phương pháp Tikhonov với giá trị tốt nhất trong bảy giá trị $\lambda^2$ từ $10^{-4}$ đến $10^{-1}$ cho $0.072$. Nhưng một bộ lọc tuyến tính loại bỏ nhiễu thì cũng loại bỏ các tần số cao. Vì vậy một cạnh sắc nét bị mờ đi hoặc có các gợn sóng ở bên cạnh. Mục tiếp theo rời khỏi các bộ lọc tuyến tính.

::: check chk:imgp-deblurring
1. Cho $\hat h[k, l] = 0$ với một tần số. Ở đó $\hat v[k, l]$ trong @eq:imgp-wiener là gì, và vì sao điều này hợp lý?
2. Điều gì xảy ra với $\hat v$ nếu nhiễu tiến đến $0$ và không có $\hat h[k, l]$ nào bằng $0$?
3. Trong ví dụ, nhiễu tăng từ $0.01$ lên $0.02$. Sai số của phép chia đơn thuần thay đổi thế nào?
:::
