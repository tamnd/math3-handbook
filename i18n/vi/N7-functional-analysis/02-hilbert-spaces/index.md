---
title: Không gian Hilbert và phép chiếu trực giao
source: content/N7-functional-analysis/02-hilbert-spaces/index.md
source_hash: "930bd35c"
translator: agent
reviewed_by: ""
---

Đa thức bậc không quá $2$ nào gần $f(x) = |x|$ nhất trên $[-1, 1]$? Câu trả lời phụ thuộc vào cách ta đo khoảng cách. Nếu khoảng cách là giá trị lớn nhất của $|f - p|$, thì đa thức bậc hai tốt nhất là $x^2 + \frac18$, với khoảng cách $\frac18$. Nếu khoảng cách là căn bậc hai của tích phân của bình phương, $\big( \int_{-1}^{1} |f - p|^2 \, dx \big)^{1/2}$, thì đa thức bậc hai tốt nhất là $\frac{3}{16} + \frac{15}{16} x^2$, với khoảng cách $1/\sqrt{96} \approx 0.102$. Câu trả lời thứ hai đến từ một hệ phương trình tuyến tính, vì khoảng cách thứ hai đến từ một tích trong. @fig:hilb-opening cho thấy cả hai câu trả lời.

::: figure fig:hilb-opening {fig=n7-hilb-opening width=0.95}
Trái: hàm $f(x) = |x|$ trên $[-1, 1]$ (màu đen) với đa thức bậc hai tốt nhất $q(x) = x^2 + \frac18$ theo chuẩn sup và đa thức bậc hai tốt nhất $p(x) = \frac{3}{16} + \frac{15}{16} x^2$ theo chuẩn của $L^2$. Phải: các sai số $f - q$ và $f - p$. Sai số $f - q$ luân phiên nhận các giá trị $\pm \frac18$ tại năm điểm.
:::

Chương này nghiên cứu các không gian đầy đủ có chuẩn đến từ một tích trong: các không gian Hilbert. Trong các không gian đó, mỗi điểm có một điểm gần nhất trong mỗi không gian con đóng, và mỗi phiếm hàm tuyến tính bị chặn là tích trong với một vectơ cố định. Mỗi vectơ là tổng của chuỗi của nó theo một cơ sở trực chuẩn. Các sự kiện này biến những câu hỏi về xấp xỉ và về phương trình vi phân thành đại số tuyến tính.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một chuẩn có đến từ một tích trong hay không, bằng đẳng thức hình bình hành;
- tách một vectơ theo một không gian con đóng và phần bù trực giao của nó, và tính một xấp xỉ tốt nhất bằng ma trận Gram;
- tìm vectơ của một phiếm hàm tuyến tính bị chặn, và chuẩn của phiếm hàm đó;
- khai triển một vectơ theo một hệ trực chuẩn đầy đủ, và dùng đẳng thức Parseval để tính tổng của chuỗi;
- giải một bài toán biên ở dạng yếu của nó bằng định lý Lax-Milgram và phương pháp Galerkin.

## Kiến thức cần có

Từ A1 và A2 bạn cần không gian tích trong (@def:inner-product-space, @def:cip-hermitian-inner-product), bất đẳng thức Cauchy-Schwarz (@thm:cip-cauchy-schwarz), quá trình Gram-Schmidt (@alg:gram-schmidt, @alg:cip-gram-schmidt), bất đẳng thức Bessel cho một danh sách hữu hạn (@prop:cip-bessel) và bổ đề Zorn (@thm:fld-zorn). Từ N6 bạn cần các không gian $L^p$ với định lý Riesz-Fischer (@thm:lsp-riesz-fischer), tính trù mật của các hàm bậc thang và của các hàm liên tục (@thm:lsp-dense), và định lý hình chiếu (@thm:lsp-projection). Từ N6 bạn cũng cần biểu diễn Riesz của một phiếm hàm trên $L^2$ (@prop:lsp-l2-functional) và các hàm liên tục tuyệt đối (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). Từ N3 bạn cần định lý Weierstrass và dạng lượng giác của nó (@thm:sw-weierstrass, @cor:sw-trigonometric), không gian mêtric khả li (@def:mtop-separable) và nguyên lý ánh xạ co (@thm:cmap-banach). Xem thêm N4 và C1 về các công thức của đa thức Legendre (@thm:frob-legendre-orthogonal, @eq:frob-legendre-norm, @eq:bap-legendre). Từ Chương 1 bạn cần $\ell^p$, $c_{00}$ và $C[0, 1]$ (@sec:bsp-examples).

Trong chương này trường vô hướng $\mathbb{K}$ là $\mathbb{R}$ hoặc $\mathbb{C}$. Một tích trong $\langle x, y \rangle$ tuyến tính theo $y$ và tuyến tính liên hợp theo $x$, như trong A2: $\langle c x, y \rangle = \overline{c} \langle x, y \rangle$. Không gian $H_0^1$ của @sec:hilb-examples và định lý Lax-Milgram của @sec:hilb-lax-milgram chỉ dùng vô hướng thực.
