---
title: "Các tích phân kỳ dị Calderón-Zygmund"
source: content/N13-harmonic-analysis/04-singular-integrals/index.md
source_hash: "f84c9ad7"
translator: agent
reviewed_by: ""
---

Lấy $u(x) = e^{-|x|^2}$ trong mặt phẳng. Laplacian của nó là $\Delta u = (4|x|^2 - 4) \, u$, và một trong các đạo hàm cấp hai khác của nó là $\partial_1 \partial_2 u = 4 x_1 x_2 \, u$. Trong @fig:hcz-opening ta vẽ ba hàm này. Tỉ số các chuẩn $L^2$ của $\partial_1 \partial_2 u$ và $\Delta u$ là $\frac{1}{\sqrt 8} = 0.354$. Các giá trị tuyệt đối lớn nhất là $\frac2e = 0.736$ và $4$. Vậy đạo hàm hỗn hợp nhỏ hơn Laplacian trong cả hai chuẩn.

::: figure fig:hcz-opening {fig=n13-hcz-opening width=0.95}
Hàm $u = e^{-|x|^2}$ trên hình vuông $|x_1|, |x_2| \le 2.5$, Laplacian của nó, và đạo hàm $\partial_1 \partial_2 u$ của nó. Màu xanh là dương và màu đỏ là âm. Mỗi hình có thang màu riêng: các giá trị tuyệt đối lớn nhất là $1$, $4$ và $0.736$.
:::

Laplacian là tổng của $n$ đạo hàm cấp hai thuần túy, và trong tổng này các số hạng lớn có thể triệt tiêu lẫn nhau. Giả sử ta chỉ biết độ lớn của $\Delta u$ trong $L^p$. Có hay không một hằng số $C$ với
$$ \lVert \partial_i \partial_j u \rVert_p \le C \, \lVert \Delta u \rVert_p $$ {#eq:hcz-question}
với mọi $u$, hay $\partial_i \partial_j u$ có thể lớn hơn $\Delta u$ nhiều? Với $p = 2$ biến đổi Fourier cho hằng số $1$. Với $p = 1$ và $p = \infty$ không có hằng số nào như vậy nếu $n \ge 2$. Định lý của chương này nói rằng có một hằng số như vậy với mỗi $p$ mà $1 < p < \infty$. Nó đúng cho mọi toán tử có nhân với độ lớn $|x|^{-n}$, trơn đến một mức nào đó, và có đủ sự triệt tiêu. Đây là cột mốc của cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- cắt một hàm khả tích ở một độ cao thành một phần bị chặn và các phần có tích phân $0$ trên những hình lập phương rời nhau;
- chứng minh rằng một toán tử có một cận trên $L^2$ và một nhân trơn thì có một cận yếu trên $L^1$ và các cận trên $L^p$ với $1 < p < \infty$;
- quyết định bằng ba điều kiện về một nhân xem các tích phân bị cắt của nó có bị chặn trên $L^p$ không, và có hội tụ không;
- tính ký hiệu của một nhân thuần nhất, và chặn một nhân lẻ bằng biến đổi Hilbert trên các đường thẳng;
- dùng các phép biến đổi Riesz để chặn mọi đạo hàm cấp hai bằng Laplacian;
- kiểm soát mọi tích phân bị cắt cùng một lúc, và chứng minh sự hội tụ hầu khắp nơi;
- dùng định lý cho các hàm có giá trị trong một không gian Hilbert;
- tính phép cắt của một bảng số, và tính các tích phân kỳ dị trên một xuyến.

## Kiến thức cần có

Từ Chương 1 bạn cần các hình lập phương dừng của @sec:hmx-dyadic, không gian $L^p$ yếu (@def:hmx-weak-lp) và bất đẳng thức Kolmogorov (@prop:hmx-kolmogorov). Từ Chương 2 bạn cần định lý Marcinkiewicz (@thm:hip-marcinkiewicz) và mệnh đề đảo của bất đẳng thức Hölder (@lem:hip-converse). Từ N6 bạn cần tọa độ cực (@thm:cvar-polar), bất đẳng thức Young (@prop:lsp-young-convolution) và hàm cực đại (@thm:ldiff-maximal-inequality). Từ N8 bạn cần định lý Plancherel (@thm:plch-plancherel), các nhân tử trên $L^2$ (@def:fpde-multiplier) và biến đổi Hilbert trên $L^2$ (@thm:plch-hilbert-unitary). Chương 3 nghiên cứu biến đổi Hilbert trên $L^p$. Nó là hình mẫu cho chương này, nhưng không chứng minh nào ở đây phụ thuộc vào nó.

Các hàm có giá trị phức, và một hàm trong $L^p$ được đại diện bởi một hàm Borel. Nếu một nhân là thực, thì toán tử của nó đưa các hàm thực vào các hàm thực, và mọi cận đều đúng cho chúng. Ta viết $f_\rho$ cho hàm $f(\rho x)$. Mặt cầu $S^{n-1}$ có độ đo mặt $\sigma$, với $\sigma(S^{n-1}) = n \omega_n$. Với $n = 1$ nó là $\{1, -1\}$, và $\sigma$ đếm các điểm của nó. Ta viết $C_n$ cho một hằng số chỉ phụ thuộc vào $n$. Hằng số này có thể thay đổi từ dòng này sang dòng khác.
