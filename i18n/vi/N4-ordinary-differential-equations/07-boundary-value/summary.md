---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/07-boundary-value/summary.md
source_hash: "abd9915b"
translator: agent
reviewed_by: ""
---

- Một bài toán biên hai điểm tìm một nghiệm của một phương trình cấp hai với một điều kiện tại mỗi đầu của $[a, b]$ (@def:bvp-problem), thường là các điều kiện tách loại Dirichlet, Neumann hoặc Robin (@def:bvp-separated). Khác với bài toán giá trị ban đầu, nó có thể có một nghiệm, không có nghiệm hoặc có nhiều nghiệm, tùy theo khoảng và dữ liệu (@ex:bvp-three-cases).
- Với một bài toán tuyến tính, đúng một trong hai trường hợp xảy ra (@thm:bvp-alternative). Hoặc bài toán thuần nhất chỉ có nghiệm không và mọi bài toán có đúng một nghiệm, hoặc nó có một nghiệm khác không $z$ và bài toán không có nghiệm hoặc có vô số nghiệm. Với $y'' + q y = g$ và các điều kiện Dirichlet, trong trường hợp thứ hai một nghiệm tồn tại đúng khi $\int g z = 0$ (@prop:bvp-solvability).
- Trong trường hợp thứ nhất, nghiệm là $y(t) = \int G(t, s) g(s) \, ds$ với hàm Green @eq:bvp-green-formula, được xây dựng từ một nghiệm $u$ thỏa mãn điều kiện tại $a$ và một nghiệm $v$ thỏa mãn điều kiện tại $b$ (@thm:bvp-green). $G(\cdot, s)$ là nghiệm của phương trình thuần nhất ở cả hai phía của $s$, và hệ số góc của nó nhảy một lượng $1$ tại $s$. Với $-y''$ trên $[0, 1]$, đó là cái lều $t(1 - s)$, $s(1 - t)$ (@ex:bvp-green-tent).
- Ở dạng tự liên hợp $(P y')' + Q y$, đồng nhất thức Lagrange @eq:bvp-lagrange làm cho toán tử đối xứng, và hàm Green đối xứng (@prop:bvp-green-symmetric). Ánh xạ $g \mapsto y$ là một toán tử tích phân đối xứng compact.
- Một hàm với $y'' + p y' \ge 0$ không có cực đại bên trong trừ khi nó là hằng số (@thm:bvp-maximum). Với $-y'' + q y = g$, $q \ge 0$ và các điều kiện Dirichlet, điều này cho phép so sánh nghiệm dưới và nghiệm trên, cho một hàm Green $G \ge 0$ và các nghiệm $y \ge 0$ khi $g \ge 0$ (@prop:bvp-green-sign), và cho chặn @eq:bvp-max-bound.
- Các trị riêng của $-y'' = \lambda y$ trên $[0, L]$ là $(n\pi/L)^2$ với $\sin(n\pi t/L)$ cho các điều kiện Dirichlet, cùng các số đó bắt đầu từ $n = 0$ với các hàm cosin cho các điều kiện Neumann, và $(2n\pi/L)^2$ với hai hàm riêng cho mỗi trị riêng cho các điều kiện tuần hoàn (@prop:bvp-dirichlet-eigen). Các hàm riêng trực giao, và khai triển theo chúng là chuỗi Fourier (@ex:bvp-sine-series).
- Một bài toán phi tuyến $y'' = f(t, y)$ là bài toán điểm bất động @eq:bvp-fixed-point với nhân $G_0$. Khi $f$ Lipschitz với $L (b - a)^2 < 8$, ánh xạ là một ánh xạ co và nghiệm là duy nhất (@thm:bvp-nonlinear). Trên các khoảng dài hơn, con lắc với hai đầu cố định có nhiều nghiệm (@ex:bvp-pendulum), và bài toán Bratu có hai nghiệm, một nghiệm hoặc không có nghiệm nào (@eq:bvp-bratu-solution).
- Phương pháp bắn tìm hệ số góc $m$ với $y(b; m) = \beta$ bằng phương pháp cát tuyến (@alg:bvp-shooting). Với phương trình tuyến tính, độ trượt là hàm afin theo $m$, và đạo hàm của nó đến từ phương trình biến phân (@prop:bvp-shooting). Phương pháp bắn thất bại khi bài toán giá trị ban đầu khuếch đại sai số (@pit:bvp-shooting-unstable).
- Sai phân hữu hạn cho một hệ ba đường chéo, giải được với $O(n)$ phép toán bằng thuật toán Thomas với các phần tử trụ ít nhất bằng $1$ (@alg:bvp-tridiagonal). Một nguyên lý cực đại rời rạc cho chặn sai số $h^2 (b - a)^2 M_4 / 96$ (@thm:bvp-finite-difference), và sai số giảm $4$ lần khi $h$ giảm một nửa (@fig:bvp-fd-error).
