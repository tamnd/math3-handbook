---
title: "Chỉ số Fredholm: các định lý Noether và Gohberg-Krein"
source: content/N24-integral-equations/11-index-theorems/index.md
source_hash: "ad6c44b2"
translator: agent
reviewed_by: ""
---

Hãy quấn một sợi dây chun quanh một chiếc đinh trên tường. Bạn có thể kéo giãn và uốn cong nó, nhưng chừng nào dây chun không vượt qua chiếc đinh thì nó vẫn quấn quanh đinh với cùng một số vòng. Bây giờ hãy xét một phương trình tuyến tính $Au = g$ có vô hạn ẩn. Nghiệm của phương trình có thể chứa các hằng số tự do, và vế phải có thể phải thỏa mãn một số điều kiện. Chương này chỉ ra rằng với ba họ phương trình tích phân, số hằng số trừ đi số điều kiện, nếu không kể dấu, là số vòng mà một đường cong quay quanh điểm 0.

Ta đã gặp những phép đếm như vậy ba lần. Trong Chương 8, số nghiệm của một bài toán Riemann-Hilbert và của một phương trình tích phân kỳ dị là số vòng quấn của hệ số. Trong Chương 9, với phương trình Wiener-Hopf trên nửa đường thẳng, hạt nhân có vectơ khác 0 hoặc vế phải phải thỏa mãn các điều kiện, và số vectơ độc lập hay số điều kiện lại là một số vòng quấn. Trong Chương 10, toán tử dịch phải là đơn ánh nhưng không là toàn ánh, và ký hiệu $z$ của nó quay một vòng quanh 0. Mỗi lần như thế, một phép phân tích ký hiệu thành nhân tử đã giải phương trình, và phép đếm chỉ là một kết quả phụ.

Ở đây ta đi theo hướng ngược lại. Ta không giải các phương trình. Ta chỉ ra rằng kết quả đếm không thay đổi khi ký hiệu bị biến dạng hoặc khi ta cộng thêm một toán tử compact. Sau đó ta biến dạng ký hiệu thành một lũy thừa của $z$, và với lũy thừa này ta đã biết kết quả đếm. Cách làm này chỉ cần ký hiệu liên tục. Cái giá phải trả là ta được con số mà không được các nghiệm.

Chương này bắt đầu với đường cong trong @fig:gkrn-regions và một bảng do một chương trình tạo ra. Sau đó ta kết hợp hai điều. Một toán tử có chỉ số khi và chỉ khi nó khả nghịch modulo các toán tử compact, và các toán tử Toeplitz nhân với nhau như các ký hiệu của chúng, modulo các toán tử compact. Kết quả là định lý của Gohberg và Krein. Định lý này cho phổ, và cho một công thức viết chỉ số dưới dạng một vết. Định lý Noether cho các phương trình kỳ dị và định lý cho nửa đường thẳng được suy ra từ định lý ấy. Cuối chương, các ký hiệu trở thành ma trận, hoặc có bước nhảy.

::: figure fig:gkrn-regions {fig=n24-gkrn-regions width=0.62}
Đường cong mà $a(z) = z^2 + \frac12 z$ vạch ra khi $z$ đi một vòng quanh đường tròn đơn vị. Các số lớn 2, 1 và 0 cho biết đường cong quay bao nhiêu vòng quanh các điểm của mỗi miền. Năm dấu chấm là các giá trị của $\lambda$ trong @ex:gkrn-opening.
:::

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một toán tử có phải là toán tử Fredholm hay không, bằng một nghịch đảo modulo các toán tử compact;
- tìm chỉ số của một toán tử Toeplitz từ hình vẽ đường cong của ký hiệu;
- mô tả phổ của một toán tử Toeplitz có ký hiệu liên tục, và nói được vì sao các trị riêng của các góc hữu hạn của nó có thể bỏ sót phần lớn phổ ấy;
- tính một chỉ số dưới dạng hiệu của hai vết;
- tìm chỉ số của $aI + bS$ trên một đường cong kín, với dấu đúng;
- chuyển một toán tử Wiener-Hopf thành một toán tử Toeplitz, và tìm chỉ số của nó khi ký hiệu chỉ liên tục;
- tìm chỉ số ứng với một ký hiệu ma trận từ định thức của ký hiệu đó, và đưa ra một ví dụ có chỉ số 0 mà không khả nghịch;
- khép kín đường cong của một ký hiệu có bước nhảy.

## Kiến thức cần có

Từ N7 bạn cần các toán tử Fredholm và chỉ số của chúng (@def:fred-operator, @def:fred-index, @prop:fred-index-product, @prop:fred-open, @thm:fred-index-stable), các toán tử compact (@prop:fred-ideal, @prop:fred-weak-to-norm, @thm:fred-riesz, @prop:fred-solvability, @thm:fred-schauder), các toán tử Hilbert-Schmidt (@def:cst-hilbert-schmidt, @thm:cst-hilbert-schmidt-kernel), phổ (@def:sptr-spectrum) và định lý về nghịch đảo bị chặn (@thm:omap-bounded-inverse).

Từ tập này bạn cần các Mục 2 đến 4 của Chương 10: không gian Hardy, các toán tử Toeplitz và Hankel (@sec:tplz-hardy, @sec:tplz-toeplitz, @sec:tplz-hankel). Số vòng quấn của một hàm liên tục có trong @sec:rhpr-index. @sec:gkrn-trace dùng vết của một tích hai toán tử Hilbert-Schmidt (@prop:fdet-trace). @sec:gkrn-noether dùng toán tử $S$ trên $L^2(\Gamma)$ (@sec:plem-circle, @prop:siec-regularity), và @sec:gkrn-half-line dùng toán tử Wiener-Hopf (@sec:whop-symbol). Bạn có thể đọc các Mục 1 đến 6 của chương này sau Chương 10 và @sec:rhpr-index.

Từ N8 bạn cần định lý Fejér (@thm:fejr-fejer), đẳng thức Parseval (@prop:ltwo-polarized), tính duy nhất của các hệ số Fourier (@thm:fser-uniqueness) và định lý Plancherel (@thm:plch-plancherel). Từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann).

Các quy ước là những quy ước của Chương 10. Đường tròn có độ đo 1, các tích trong tuyến tính theo biến thứ hai, và hàng và cột được đánh số từ 0. Chỉ số là số chiều của hạt nhân trừ đi đối chiều của ảnh. Chữ $S$ chỉ toán tử Cauchy kỳ dị, còn toán tử dịch phải là $T(z)$.
