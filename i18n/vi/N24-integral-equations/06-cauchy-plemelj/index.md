---
title: "Tích phân Cauchy và các công thức Sokhotski-Plemelj"
source: content/N24-integral-equations/06-cauchy-plemelj/index.md
source_hash: "13fc6431"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm chỉnh hình trên một tập mở chứa một đường cong kín và miền trong của đường cong. Công thức Cauchy tính $f$ ở miền trong từ các giá trị trên đường cong. Điều gì xảy ra nếu ta đặt vào công thức một hàm $\varphi$ khác bất kỳ trên đường cong? Tích phân
$$ \Phi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau $$
vẫn cho một hàm chỉnh hình, một hàm ở miền trong và một hàm ở miền ngoài. Nhưng khi $z$ đi qua đường cong, $\Phi(z)$ có một bước nhảy.

::: figure fig:plem-approach {fig=n24-plem-approach width=0.72}
Tích phân Cauchy của $\varphi = \operatorname{Re} \tau$ trên một elip, xét trên một pháp tuyến của đường cong tại điểm $t$. Điểm trên pháp tuyến là $\gamma(1) + i\rho\gamma'(1)$ với $\gamma(s) = 2 \cos s + i \sin s$, nên $\rho = 0$ tại $t$. Khoảng cách đến $t$ là $|\rho| \, |\gamma'(1)|$ chứ không phải là $|\rho|$. Phần thực có bước nhảy $\varphi(t)$ tại đường cong, còn phần ảo thì liên tục. Trên chính đường cong, giá trị chính cho trung bình của hai giới hạn (vòng tròn nhỏ).
:::

Yulian Sokhotski tìm ra hai giới hạn này năm 1873, và Josip Plemelj chứng minh các công thức dưới những điều kiện tốt năm 1908. Hiệu của hai giới hạn là $\varphi$. Tổng của chúng là một tích phân kỳ dị trên đường cong, và tích phân này chỉ hội tụ theo nghĩa giá trị chính. Tích phân ấy xác định một toán tử $S$, và chương này nghiên cứu toán tử đó.

Trước hết, ta nói rõ hàm Hölder trên một đường cong là gì, và phải cắt tích phân kỳ dị theo cách nào. Sau đó ta chứng minh các công thức cho các giới hạn. Các công thức này trả lời một câu hỏi tự nhiên: những hàm nào trên đường cong là giá trị biên của một hàm chỉnh hình? Chúng cũng cho $S^2 = I$, và từ đó ta có một công thức để đổi thứ tự hai giá trị chính. Trên đường tròn, $S$ trở thành một nhân tử của chuỗi Fourier, và điều này dẫn tới các mật độ bình phương khả tích. Hai mục cuối xét đường thẳng, nơi $S$ là biến đổi Hilbert, và các cung, nơi các đầu mút cần được xử lý cẩn thận.

## Mục tiêu

Sau chương này bạn có thể:

- tính một giá trị chính trên một đường cong, và nói được điều gì thay đổi nếu phần bỏ ra không đối xứng;
- tìm các giới hạn của một tích phân Cauchy ở hai phía của một đường cong;
- nhận biết một hàm trên đường cong có phải là giá trị biên của một hàm chỉnh hình hay không, và tách một hàm Hölder bất kỳ thành hai hàm như vậy;
- đổi thứ tự hai giá trị chính với đúng số hạng thêm;
- chuyển qua lại giữa $S$ trên đường tròn, nhân chứa cotang và chuỗi Fourier;
- dùng các công thức với $\frac{1}{x \mp i0}$, và tìm phần ảo của một giá trị biên từ phần thực của nó;
- mô tả một tích phân Cauchy ở gần đầu mút của một cung;
- tính một tích phân Cauchy tại một điểm ở sát đường cong bằng một chương trình.

## Kiến thức cần có

Từ N5 bạn cần công thức Cauchy cho chu trình (@thm:cif-general-formula), định lý Morera (@thm:cif-morera), định lý Liouville (@thm:cif-liouville), tích phân có tham số chỉnh hình (@prop:cif-integral-holomorphic) và điểm kỳ dị bỏ được (@thm:laur-riemann-removable). Bạn cũng cần chỉ số của một đường cong (@def:cint-index, @thm:cint-index-integer) và giá trị chính trên một khoảng (@def:res-principal-value). Từ N2 bạn cần định lý đường cong Jordan (@thm:jordan-curve).

Từ N6 bạn cần định lý Fubini (@thm:fub-fubini) và định lý hội tụ bị trội (@thm:mct-dominated). Từ N7 bạn cần phép thử Schur (@prop:bop-schur). Từ N8 bạn cần chuỗi Fourier trong $L^2$ (@thm:ltwo-riesz-fischer) và biến đổi Hilbert (@def:plch-hilbert, @thm:plch-hilbert-unitary, @prop:plch-principal-value).

Chương này không dựa vào các Chương 1 đến 5. Các nhân kỳ dị yếu (@def:fdet-weak) chỉ xuất hiện để so sánh. Chương 5 có một dạng thực của các công thức bước nhảy, cho thế vị lớp kép (@thm:layr-double-jump), và @exr:plem-double-layer nối hai dạng này với nhau.

Các hàm nhận giá trị phức. Các định lý của N6 dành cho hàm thực được dùng cho phần thực và cho phần ảo.
