---
title: "Phương pháp biến đổi Fourier và nghiệm cơ bản"
source: content/N9-partial-differential-equations/11-fourier-fundamental/index.md
source_hash: "38b81411"
translator: agent
reviewed_by: ""
---

Để giải $u - u'' = f$ trên đường thẳng, ta lấy biến đổi rồi chia cho $1 + 4\pi^2\xi^2$. N8 đã làm điều này, và số chia không bao giờ bằng $0$. Với $-u'' = f$, số chia triệt tiêu tại $\xi = 0$, và với $-u'' - u = f$, nó triệt tiêu tại hai điểm $\xi = \pm\frac{1}{2\pi}$ (@fig:pfs-opening). Phương pháp dừng lại ở đây.

::: figure fig:pfs-opening {fig=n9-pfs-opening width=0.95}
(a) Các ký hiệu $4\pi^2\xi^2 + q$ của các toán tử $-\frac{d^2}{dx^2} + q$ với $q = 1$, $0$ và $-1$. (b) Nghịch đảo của chúng. Với $q = 1$, nghịch đảo bị chặn. Với $q = 0$, nó không khả tích gần $0$, và với $q = -1$, nó không khả tích gần $\pm\frac{1}{2\pi} = \pm 0.159$.
:::

Thế nhưng cả ba phương trình đều có nghiệm. Hơn thế nữa, với mỗi đa thức $P \ne 0$ và mỗi hàm trơn $f$ bằng $0$ bên ngoài một hình cầu, phương trình $P(\partial)u = f$ có nghiệm. Một phân bố $E$ với $P(\partial)E = \delta$ cho mọi nghiệm này qua $u = E * f$. Chương này tính $E$ cho nhiệt, cho sóng, cho trạng thái dừng và cho dao động có một tần số, rồi chứng minh rằng $E$ tồn tại với mọi $P \ne 0$.

Hình dạng của $E$ cho biết phương trình làm gì. Ở nơi $E$ không trơn, nghiệm có thể có bước nhảy. Còn ở nơi nó bằng $0$, ta không cảm nhận được nguồn.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các nghiệm cơ bản của phương trình truyền nhiệt và của phương trình sóng trong số chiều $1$, $2$ và $3$ bằng phép biến đổi. Với phương trình sóng, chứng minh rằng chỉ có một nghiệm cơ bản không có quá khứ;
- giải phương trình Helmholtz trong $\mathbb{R}^3$, và chọn ra sóng đi ra bằng một điều kiện ở vô cực;
- chứng minh rằng mỗi $P(\partial) \ne 0$ có một nghiệm cơ bản, bằng một công thức tường minh;
- quyết định từ một nghiệm cơ bản xem mọi nghiệm có trơn hay không;
- tính tốc độ của đỉnh sóng và của bó sóng từ hệ thức giữa tần số và số sóng, và giải các bài toán tuần hoàn bằng biến đổi Fourier nhanh.

## Kiến thức cần có

Từ N7 bạn cần các phân bố cùng đạo hàm và giá của chúng, các nghiệm cơ bản (@def:lcvx-fundamental) và tích chập $E * f$ (@prop:lcvx-solve). Từ N8 bạn cần các phân bố ôn hòa cùng biến đổi của chúng (@prop:tdis-rules, @thm:tdis-isomorphism), biến đổi của hàm Gauss (@thm:ftr-gaussian) và các thừa số của phương trình sóng (@eq:fpde-wave-factors). Từ các Chương 4, 5 và 6 bạn cần hàm $\Phi$ (@def:pgn-phi), nhân nhiệt (@prop:pht-kernel), và các công thức Kirchhoff và Poisson (@thm:pwv-kirchhoff, @thm:pwv-poisson).

Ta viết $\langle u, \varphi \rangle$ cho giá trị của phân bố $u$ tại hàm thử $\varphi \in C_c^\infty(\mathbb{R}^n)$. Giá trị này tuyến tính theo cả hai vị trí, kể cả với hàm phức. N8 viết $u(\varphi)$. Phép biến đổi là $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, không có thừa số đứng trước. Với các phương trình có thời gian, các điểm của $\mathbb{R}^n \times \mathbb{R}$ là $(x, t)$, và $\Delta$ chỉ tác động theo $x$.
