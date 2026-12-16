---
title: Tích phân dọc đường cong và định lý Cauchy
source: content/N5-complex-analysis/03-cauchy-theorem/index.md
source_hash: "835bd3ea"
translator: agent
reviewed_by: ""
---

Một hàm biến phức có thể được lấy tích phân dọc một đường cong trong mặt phẳng. Tích phân của $1/z$ dọc một đường tròn quanh $0$ bằng $2\pi i$, và tích phân của $z^2$ dọc cùng đường tròn đó bằng $0$. Định lý Cauchy giải thích sự khác biệt này. Tích phân của một hàm chỉnh hình dọc một đường cong đóng bằng $0$ khi đường cong có thể co về một điểm bên trong miền mà hàm chỉnh hình, và $1/z$ không xác định tại $0$. @fig:cint-opening vẽ một đường cong đóng và ba điểm. Tích phân của $1/(z - a)$ dọc đường cong, chia cho $2\pi i$, đếm số lần đường cong đi quanh $a$, có dấu theo chiều đi.

::: figure fig:cint-opening {fig=n5-cint-opening width=0.55}
Hình số tám $\gamma(t) = \frac32 \sin t + \frac{i}{2} \sin 2t$, $0 \le t \le 2\pi$, và ba điểm. Nó đi một lần quanh $a_1 = -0.75$ ngược chiều kim đồng hồ, một lần quanh $a_2 = 0.75$ theo chiều kim đồng hồ, và không đi quanh $a_3 = 1 + i$. Các số $\frac{1}{2\pi i} \oint_\gamma \frac{dz}{z - a_k}$ là $1$, $-1$ và $0$, các chỉ số của đường cong đối với ba điểm.
:::

Chương xây dựng lý thuyết theo thứ tự của các chứng minh. Trước hết là các đường cong và tích phân dọc chúng, tức là một cặp tích phân đường của N2, Chương 12. Một hàm có nguyên hàm thì có tích phân bằng $0$ dọc mọi đường cong đóng. Định lý Goursat chứng tỏ rằng một hàm chỉnh hình có tích phân bằng $0$ dọc biên của mọi tam giác. Từ tam giác ta chuyển sang đĩa và miền hình sao, nơi mọi hàm chỉnh hình đều có nguyên hàm. Đây là định lý Cauchy ở dạng đầu tiên.

Sau đó hai khái niệm đo cách một đường cong nằm trong một miền. Chỉ số của một đường cong đóng đối với một điểm là số vòng quấn của N2, Chương 12, viết dưới dạng một tích phân chu tuyến. Một phép đồng luân biến dạng một đường cong đóng thành một đường cong đóng khác bên trong miền. Các đường cong đồng luân cho các tích phân bằng nhau, và trên một miền đơn liên mọi hàm chỉnh hình đều có nguyên hàm và, nếu không có không điểm, có lôgarit. Mục cuối phát biểu dạng tổng quát của định lý Cauchy cho tổng các đường cong đóng, mà Chương 4 chứng minh.

Chương đi kèm hai chương trình. Một chương trình tính tích phân trên các đường tròn bằng công thức hình thang, và chương trình kia tính chỉ số của một đa giác đối với một điểm.

## Mục tiêu

Sau chương này bạn có thể:

- tính tích phân chu tuyến từ định nghĩa hoặc từ một nguyên hàm, và chặn chúng bằng ước lượng theo độ dài;
- chứng minh định lý Goursat cho tam giác bằng cách chia nhỏ, và định lý Cauchy cho đĩa và miền hình sao;
- tính chỉ số của một đường cong đóng đối với một điểm, và dùng đồng luân để dịch chuyển đường lấy tích phân;
- tìm nguyên hàm, lôgarit và căn bậc hai của các hàm chỉnh hình trên miền đơn liên;
- tính tích phân chu tuyến trên các đường tròn bằng công thức hình thang, và ước lượng sai số của nó.

## Kiến thức cần có

Từ N2 bạn cần đường cong trơn từng khúc và tích phân đường (@def:piecewise-smooth-curve, @def:line-integral-vector, @thm:line-integral-reparametrization), định lý gradient và tập hình sao (@thm:gradient-theorem, @def:star-shaped), số vòng quấn (@def:winding-number, @thm:winding-integer) và định lý Green (@thm:green-general). Từ N3 bạn cần định lý giao Cantor (@thm:cmpl-cantor-intersection), tập compact và liên tục đều (@thm:mcont-extreme-value, @thm:mcont-heine-cantor), bổ đề số Lebesgue (@thm:cpt-lebesgue-number) và các thành phần của một tập mở (@thm:mcon-components). Từ Chương 1 bạn cần [[complex-derivative|đạo hàm phức]], [[holomorphic-function|hàm chỉnh hình]] và [[cauchy-riemann-equations|phương trình Cauchy-Riemann]] (@def:hol-holomorphic, @thm:hol-cauchy-riemann). Từ Chương 2 bạn cần chuỗi lũy thừa và hàm mũ phức (@thm:cps-holomorphic, @thm:cps-exp-periodic), và lôgarit (@def:cps-branch-log).
