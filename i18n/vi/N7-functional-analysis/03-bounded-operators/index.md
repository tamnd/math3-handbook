---
title: Toán tử bị chặn và không gian đối ngẫu
source: content/N7-functional-analysis/03-bounded-operators/index.md
source_hash: "bf91bcfc"
translator: agent
reviewed_by: ""
---

Lấy $f(x) = x$ trên $[0, 1]$ và tác động lên nó ba toán tử tác động trên hàm của cuốn sách này. Toán tử Volterra cho $Vf = x^2/2$, toán tử nhân cho $Mf = x^2$, và toán tử của sợi dây cho $Kf = (x - x^3)/6$. @fig:bop-opening cho thấy bốn hàm này. Trong $L^2[0, 1]$ hàm $f$ có chuẩn $1/\sqrt3$, và ba ảnh có các chuẩn $1/(2\sqrt5)$, $1/\sqrt5$ và $\sqrt{2/945} \approx 0.0460$.

::: figure fig:bop-opening {fig=n7-bop-opening width=0.7}
Hàm $f(x) = x$ trên $[0, 1]$ và các ảnh $Vf = x^2/2$, $Mf = x^2$ và $Kf = (x - x^3)/6$ của nó. Mỗi toán tử làm $f$ nhỏ đi theo chuẩn của $L^2[0, 1]$, và $K$ làm nó nhỏ nhất.
:::

Vậy $V$ co giãn hàm $f$ này với hệ số $0.387$, $M$ với hệ số $0.775$ và $K$ với hệ số $0.0797$. Chuẩn toán tử là hệ số lớn nhất như vậy trên mọi $f \ne 0$. Chương này tìm chuẩn đó: nó bằng $2/\pi \approx 0.637$ với $V$, $1$ với $M$ và $1/\pi^2 \approx 0.101$ với $K$. Không hàm nào đạt chuẩn của $M$. Hàm $\cos(\pi x/2)$ đạt chuẩn của $V$, và $\sin(\pi x)$ đạt chuẩn của $K$.

Chương này có hai nửa. Nửa đầu nghiên cứu không gian $B(X, Y)$ các toán tử bị chặn, chuẩn của nó, và các toán tử có nghịch đảo bị chặn. Nửa sau nghiên cứu các phiếm hàm tuyến tính bị chặn, tức trường hợp $Y = \mathbb{R}$. Chúng tạo thành không gian đối ngẫu $X^*$, và ta tìm không gian này cho $\ell^p$, $c_0$ và $C[0, 1]$. Cuối chương ta so sánh hai không gian bằng các ánh xạ bảo toàn chuẩn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính chuẩn của một ma trận, một phép dịch và một toán tử nhân, và chặn chuẩn của một toán tử tích phân bằng phép thử Schur;
- chứng minh bất đẳng thức Hilbert, và tìm chuẩn $2/\pi$ của toán tử Volterra;
- nghịch đảo $I - \lambda V$ bằng chuỗi Neumann, và giải một phương trình tích phân Volterra;
- nhận diện đối ngẫu của $\ell^1$, $\ell^p$ và $c_0$, và tính chuẩn của một phiếm hàm trên $C[0, 1]$ từ độ đo của nó;
- xác định ảnh của một toán tử có đóng hay không, và chứng minh rằng một toán tử bị chặn dưới có ảnh đóng;
- dựng một đẳng cấu đẳng cự từ $\ell^2$ lên $L^2[0, 1]$.

## Kiến thức cần có

Từ N3 bạn cần ánh xạ tuyến tính bị chặn và chuẩn toán tử (@def:nsp-bounded-operator, @def:nsp-operator-norm, @thm:nsp-bounded-continuous), chuỗi Neumann (@prop:cmap-neumann) và định lý biểu diễn Riesz trên $C[a, b]$ (@thm:bv-riesz). Từ N6 bạn cần bất đẳng thức Hölder (@thm:lsp-holder), định lý Tonelli (@thm:fub-tonelli), đối ngẫu của $C_0(X)$ (@thm:rmk-dual) và định lý cơ bản của giải tích cho tích phân Lebesgue (@thm:ldiff-ftc). Từ A2 bạn cần không gian đối ngẫu (@def:dual-space) và toán tử unita (@def:cip-unitary). Từ Chương 1 bạn cần $\ell^p$ và $c_0$, và từ Chương 2 bạn cần cơ sở trực chuẩn của một không gian Hilbert.

Mọi không gian trong chương này đều có vô hướng thực, như trong Chương 1. $L^2[0, 1]$ là không gian $L^2$ của độ đo Lebesgue trên $[0, 1]$, và $\lVert f \rVert$ là chuẩn của nó khi không nêu chuẩn nào khác.
