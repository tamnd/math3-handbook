---
title: "Biến đổi Fourier trên $\\mathbb{R}^n$"
source: content/N8-fourier-analysis/05-fourier-transform/index.md
source_hash: "cd573d4e"
translator: agent
reviewed_by: ""
---

Điều gì xảy ra với một chuỗi Fourier khi chu kỳ tăng không giới hạn? Cắt $e^{-|x|}$ trên $[-\frac{L}{2}, \frac{L}{2}]$ và khai triển nó thành một chuỗi có chu kỳ $L$. Hệ số thứ $n$, nhân với $L$, nằm ở tần số $\frac{n}{L}$. Khi $L$ tăng, các tần số dồn sát vào nhau, và @fig:ftr-opening cho thấy các hệ số đã nhân ổn định dần trên một đường cong, $\frac{2}{1 + 4\pi^2 \xi^2}$. Đường cong đó là biến đổi Fourier của $e^{-|x|}$.

::: figure fig:ftr-opening {fig=n8-ftr-opening width=0.95}
Các số $L c_n$ của chuỗi có chu kỳ $L$ của $e^{-|x|}$ trên $[-\frac{L}{2}, \frac{L}{2}]$, vẽ tại $\xi = \frac{n}{L}$, cùng đường cong $\frac{2}{1 + 4\pi^2 \xi^2}$. (a) $L = 4$: mười một điểm, với $L c_0 = 1.7293$. (b) $L = 16$: các điểm dày gấp bốn lần, với $L c_0 = 1.9993$, gần với giá trị $2$ của đường cong.
:::

Chuỗi trở thành một tích phân trên mọi tần số, và các hệ số trở thành một hàm trên $\mathbb{R}^n$. Chương này xây dựng lý thuyết cho các hàm khả tích, rồi cho không gian Schwartz, nơi phép biến đổi có một nghịch đảo cùng dạng. Hàm Gauss giữ vai trò mà nhân Fejér đã giữ trên đường tròn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biến đổi của hàm chỉ thị của một khoảng, của $e^{-|x|}$, của hàm Gauss và của mật độ Cauchy, và chuyển qua lại giữa các quy ước của N5, của tập này và của xác suất;
- chứng minh rằng biến đổi của một hàm khả tích bị chặn, liên tục đều và dần tới $0$ ở vô cực;
- dùng các quy tắc cho phép tịnh tiến, phép điều biến, phép co giãn, các ánh xạ tuyến tính, tích chập và đạo hàm, và đọc ra sự giảm của $\hat f$ từ độ trơn của $f$;
- chứng minh theo ba cách rằng $e^{-\pi |x|^2}$ là biến đổi của chính nó;
- chứng tỏ rằng biến đổi Fourier ánh xạ liên tục không gian Schwartz lên chính nó;
- chứng minh công thức nhân và công thức nghịch đảo Fourier, và suy ra rằng một hàm khả tích được xác định bởi biến đổi của nó;
- nghịch đảo biến đổi của hàm chỉ thị của một khoảng bằng tích phân Dirichlet, và phát biểu biến đổi của một hình cầu.

## Kiến thức cần có

Từ Chương 1 và 2, bạn cần các hệ số Fourier và sự giảm của chúng (@def:fser-fourier-coefficient, @prop:fser-decay), bổ đề Riemann-Lebesgue trên đường tròn (@thm:fser-riemann-lebesgue) và các nhân tốt (@def:fejr-good-kernel, @thm:fejr-good-kernel). Từ N6, bạn cần định lý Fubini (@thm:fub-fubini), tích chập trong $L^1(\mathbb{R}^n)$ (@def:fub-convolution), các lớp trù mật của $L^p$ (@thm:lsp-dense), phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative) và các phép đổi biến tuyến tính (@thm:cvar-linear). Từ N1, N2 và N6, bạn cần các tích phân Gauss (@thm:gaussian-integral, @prop:gaussian-integral-rn, @prop:cvar-gaussian). Từ N5, bạn cần định lý Cauchy và các tích phân Fourier của @sec:res-fourier.
