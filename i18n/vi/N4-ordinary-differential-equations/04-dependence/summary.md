---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/04-dependence/summary.md
source_hash: "cadc4b1b"
translator: agent
reviewed_by: ""
---

- Bất đẳng thức Grönwall biến $u \le \alpha + \int \beta u$ thành một chặn không còn $u$ ở vế phải (@thm:dep-gronwall). Với một tốc độ hằng $L$ và một sai số hằng $\varepsilon$ nó cho $u \le C e^{L(t - t_0)} + (\varepsilon/L)(e^{L(t - t_0)} - 1)$ (@cor:dep-gronwall-affine).
- Hai nghiệm của các trường gần nhau thì ở gần nhau trên các khoảng compact, với chặn @eq:dep-continuous (@thm:dep-continuous). Dòng liên tục trên miền xác định mở của nó, và các tham số trở thành các biến phụ có đạo hàm bằng không (@lem:dep-near, @prop:dep-flow-continuous, @prop:dep-parameters).
- Đạo hàm của một nghiệm theo giá trị ban đầu của nó là nghiệm của phương trình biến phân $X' = D\mathbf{f}(t, \mathbf{x}(t)) X$, $X(t_0) = I$ (@def:dep-variational). Với một trường thuộc lớp $C^1$ dòng thuộc lớp $C^1$ và đạo hàm của nó là $X$ này (@thm:dep-differentiable). Điều tương tự đúng với $C^k$ và với tham số (@cor:dep-ck, @cor:dep-parameter-derivative).
- Một nghiệm của $X' = A(t) X$ có $\det X(t) = \det X(t_0) \exp\big(\int \operatorname{tr} A\big)$ (@lem:dep-det). Với một dòng đây là công thức Liouville $\det D\varphi_t = \exp\big(\int_0^t \operatorname{div} \mathbf{f}\big)$ (@thm:dep-liouville), nên một dòng bảo toàn thể tích khi độ phân kỳ bằng $0$ và làm co thể tích khi độ phân kỳ âm (@prop:dep-volume).
- Một phương pháp một bước $\mathbf{y}_{k+1} = \mathbf{y}_k + h\boldsymbol{\Phi}(t_k, \mathbf{y}_k, h)$ có cấp $p$ khi sai số địa phương của nó không quá $Ch^{p+1}$ (@def:dep-increment, @def:dep-order). Phương pháp Runge-Kutta cổ điển có cấp $4$ (@prop:dep-rk4-order). Với một hàm số gia Lipschitz, bất đẳng thức Grönwall rời rạc cho chặn sai số toàn cục $(Ch^p/\Lambda)(e^{\Lambda(t - t_0)} - 1)$ (@prop:dep-discrete-gronwall, @thm:dep-global-error).
- Một cặp nhúng ước lượng sai số địa phương của mỗi bước với chi phí gần như bằng không, và một bộ giải thích nghi chấp nhận hoặc loại bước và chọn bước tiếp theo từ ước lượng (@def:dep-adaptive, @alg:dep-adaptive). Với một phương trình cứng, bước bị giới hạn bởi tính ổn định, chứ không phải bởi độ chính xác (@eq:dep-stiff).
- Hệ Lorenz có các nghiệm bị chặn và làm co thể tích (@prop:dep-lorenz-bounded), nhưng trung bình khoảng cách giữa hai nghiệm gần nhau tăng như $e^{0.88t}$ cho tới khi nó lớn bằng các nghiệm (@fig:dep-error-growth). Đây là sự phụ thuộc nhạy cảm vào điều kiện ban đầu (@def:dep-sensitive).
