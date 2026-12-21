---
title: "Đại số Banach và lý thuyết Gelfand"
source: content/N7-functional-analysis/11-banach-algebras/index.md
source_hash: "b27ecb4f"
translator: agent
reviewed_by: ""
---

Cho $f(t) = \sum_{n \in \mathbb{Z}} c_n e^{i n t}$ với $\sum_n |c_n| < \infty$, và giả sử $f(t) \ne 0$ với mọi $t$ thực. Khi đó $1/f$ liên tục và tuần hoàn với chu kỳ $2 \pi$. Chuỗi Fourier của nó có hội tụ tuyệt đối không? Với $f(t) = 2 + \cos t$, ta tính được câu trả lời. Các hệ số của $1/f$ giảm như $(2 - \sqrt3)^{|n|}$, và @fig:gelf-opening vẽ chúng theo thang lôgarit.

::: figure fig:gelf-opening {fig=n7-gelf-opening width=0.95}
Bên trái: hàm $2 + \cos t$ trên một chu kỳ. Hàm nằm giữa $1$ và $3$, nên không có không điểm. Bên phải: môđun của các hệ số Fourier của $1 / (2 + \cos t)$ theo thang lôgarit. Chúng nằm trên một đường thẳng, nên chúng giảm theo cấp số nhân.
:::

Với một $f$ tổng quát, không có công thức nào. Năm 1932, Wiener chứng minh rằng câu trả lời luôn là có, bằng một lập luận dài với các mảnh địa phương của $f$. Năm 1941, Gelfand đưa ra một chứng minh chỉ vài dòng. Các hàm có chuỗi Fourier hội tụ tuyệt đối tạo thành một đại số Banach. Các phiếm hàm nhân tính trên đại số này là các phép lấy giá trị tại các điểm $t$. Một phần tử không bị phiếm hàm nào như vậy biến thành $0$ thì có nghịch đảo.

Chương này xây dựng lý thuyết đó. Chương mở rộng phổ của Chương 8 từ các toán tử sang các phần tử của một đại số Banach, và biểu diễn mỗi đại số Banach giao hoán bằng các hàm liên tục trên một không gian compact. Với các đại số có một phép đối hợp và đẳng thức $\lVert a^* a \rVert = \lVert a \rVert^2$, biểu diễn này là chính xác. Điều này cho các hàm liên tục của một toán tử chuẩn tắc, cùng căn bậc hai và phân tích cực của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong các đại số Banach $B(X)$, $C(K)$, $\ell^1(\mathbb{Z})$ và đại số đĩa, và tìm nghịch đảo bằng chuỗi Neumann;
- tìm phổ và bán kính phổ của một phần tử của một đại số Banach;
- tìm các đặc trưng của một đại số Banach giao hoán, và nhận ra không gian đặc trưng của nó như một không gian compact;
- tính biến đổi Gelfand của $\ell^1(\mathbb{Z})$ và chứng minh bổ đề Wiener;
- chứng minh rằng một C*-đại số giao hoán có đơn vị là đại số của mọi hàm liên tục trên không gian đặc trưng của nó;
- lập các hàm liên tục của một toán tử chuẩn tắc, và tính căn bậc hai và phân tích cực.

## Kiến thức cần có

Từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann). Từ A2 bạn cần các ma trận dương cùng căn bậc hai của chúng (@thm:spec-square-root) và phân tích cực (@thm:spec-polar). Từ G1 bạn cần các không gian Hausdorff compact và các ánh xạ liên tục giữa chúng (@thm:tcpt-homeomorphism). Từ tập sách này bạn cần các không gian thương của không gian Banach (@thm:bsp-quotient-banach) và phổ của Chương 8 (@def:sptr-spectrum, @thm:sptr-nonempty, @thm:sptr-gelfand, @thm:sptr-self-adjoint). Bạn cũng cần tôpô yếu-sao, định lý Banach-Alaoglu và định lý Stone-Weierstrass của Chương 7 (@def:wtop-weak-star, @thm:wtop-alaoglu, @thm:wtop-de-branges).

Các vô hướng là số phức, như ở Chương 8. Một đại số Banach được ký hiệu là $A$, các phần tử của nó là $a, b, c$, và phần tử đơn vị của nó là $1$. Ta viết $z - a$ thay cho $z 1 - a$. Chữ $K$ chỉ một không gian Hausdorff compact, không phải toán tử của sợi dây. Dãy $e_n$ có thành phần $1$ tại vị trí $n$ và $0$ ở mọi vị trí khác, $\mathbb{T}$ là đường tròn đơn vị và $\mathbb{N} = \{0, 1, 2, \ldots\}$.
