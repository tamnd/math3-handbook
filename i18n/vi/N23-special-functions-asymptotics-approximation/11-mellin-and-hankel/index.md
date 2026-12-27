---
title: "Biến đổi Mellin và biến đổi Hankel"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/index.md
source_hash: "b8f3b72b"
translator: agent
reviewed_by: ""
---

Gọi $d(n)$ là số ước của $n$, chẳng hạn $d(6) = 4$. Tổng $\sum_{n \ge 1} d(n) e^{-nx}$ hội tụ với mỗi $x > 0$. Với $x = 0.1$ ta cần vài trăm số hạng, và tổng là $29.0473131$. Bây giờ hãy lấy ba số không cần đến tổng nào: $\frac{\gamma - \ln x}{x}$, $\frac14$ và $-\frac{x}{144}$, trong đó $\gamma = 0.5772\ldots$ là hằng số Euler. Với $x = 0.1$, tổng của ba số này cũng là $29.0473131$. @fig:melh-divisors cho thấy tổng và ba xấp xỉ.

::: figure fig:melh-divisors {fig=n23-melh-divisors width=1}
(a) Tổng $\sum d(n) e^{-nx}$ với $0.4 \le x \le 4$ (nét liền) và các xấp xỉ của tổng ấy với một số hạng $\frac{\gamma - \ln x}{x}$ (chấm chấm), hai số hạng (nét đứt) và ba số hạng (nét chấm gạch). (b) Sai số tuyệt đối của ba xấp xỉ với $0.01 \le x \le 4$, cả hai trục có thang lôgarit. Số ghi ở mỗi đường là số các số hạng. Các hệ số góc ở phía trái là $0$, $1$ và $3$.
:::

Ở đây một hàm, được định nghĩa bằng một tổng, có một khai triển ở gần 0 với một lôgarit và với những hằng số lạ. Ba số hạng ấy là các thặng dư của cùng một hàm, $\Gamma(s) \zeta(s)^2 x^{-s}$, tại các điểm $1$, $0$ và $-1$. Phép biến đổi tạo ra hàm này là chủ đề của chương. Biến đổi Mellin chuyển dáng điệu của một hàm ở gần 0 và ở gần $\infty$ thành các cực điểm, và chuyển một tổng theo các phép co giãn $g(nx)$ thành một tích với một chuỗi Dirichlet. Trong nửa đầu của chương, ta đi từ khai triển đến cực điểm và quay trở lại.

Nửa thứ hai nói về một phép biến đổi có hàm Bessel $J_\nu$ thay cho sóng $e^{-2\pi i x\xi}$. Đó là biến đổi Fourier cho các hàm chỉ phụ thuộc khoảng cách đến một điểm. Phép biến đổi này là nghịch đảo của chính nó, và cho ta điện thế của một đĩa tích điện.

## Mục tiêu

Sau chương này bạn có thể:

- tìm dải mà trong đó một biến đổi Mellin hội tụ, và tính các biến đổi bằng các quy tắc;
- nghịch đảo phép biến đổi bằng một tích phân trên một đường thẳng đứng, và dùng công thức Parseval;
- đọc ra các cực điểm của một biến đổi từ các khai triển của hàm tại 0 và tại $\infty$, và đi ngược lại;
- tìm dáng điệu của một tổng $\sum_k \lambda_k g(\mu_k x)$ với $x$ nhỏ và với $x$ lớn, kể cả khi có các số hạng tuần hoàn;
- phát biểu định lý bậc thầy Ramanujan cùng với điều kiện của định lý, và dùng định lý này để tính các tích phân;
- làm việc với biến đổi Hankel trên $L^2((0, \infty), x \, dx)$ và nói được vì sao phép biến đổi này là unita;
- tìm điện thế của một đĩa tích điện;
- tính cả hai phép biến đổi trên một lưới theo $\ln x$, và nói được khi nào kết quả sai.

## Kiến thức cần có

Từ N4 bạn cần chuỗi của $J_\nu$ (@def:frob-bessel), các hệ thức truy hồi của hàm này (@prop:frob-bessel-recurrence) và phương trình @eq:frob-bessel-normal cho $\sqrt x \, J_\nu(x)$. Từ N5 bạn cần [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity) và định lý thặng dư (@thm:res-residue-theorem). Từ chương của N5 về [[gamma-function|hàm gamma]] và [[riemann-zeta-function|hàm zeta Riemann]] bạn cần các thặng dư của $\Gamma$ (@prop:gz-gamma-residues), công thức phản xạ (@thm:gz-reflection) và các giá trị $\zeta(-n)$ (@prop:gz-zeta-bernoulli). Từ N6 bạn cần các định lý về giới hạn dưới dấu tích phân (@thm:mct-dominated), các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini) và các lớp hàm trù mật trong $L^p$ (@thm:lsp-dense). Từ N7 bạn cần công thức Parseval cho một cơ sở trực chuẩn (@thm:hilb-parseval). Từ N8 bạn cần phép nghịch đảo của biến đổi Fourier (@thm:ftr-inversion), định lý Plancherel (@thm:plch-plancherel) và tích phân của $\frac{\sin u}{u}$ (@prop:ftr-dirichlet-integral).

Từ cuốn này bạn cần bổ đề về các tích phân chỉnh hình (@lem:gmfn-parameter), công thức Euler-Maclaurin cho $\zeta$ (@thm:eums-zeta), công thức Stirling (@thm:eums-stirling) và độ lớn của $\Gamma$ trên các đường thẳng đứng (@cor:eums-vertical). Bạn cũng cần sai số của quy tắc hình thang (@thm:eums-trapezoid-line). Cho biến đổi Hankel, bạn cần định lý về tính đầy đủ (@thm:opol-complete), các đa thức Laguerre (@def:opol-classical), tích phân Poisson (@thm:bsfn-poisson-integral), biến đổi Fourier của các hàm xuyên tâm (@thm:bsfn-radial-fourier) và biến đổi của $J_0$ trong @ex:lopc-bessel. Không chứng minh nào trong phần bài học dùng Chương 3 đến 7.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$, và $x^s = e^{s \ln x}$ với $s \in \mathbb{C}$. Ta viết $s = \sigma + it$ với $\sigma$ và $t$ thực. Biến đổi Fourier là $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, như trong N8. Một tích phân trên đường thẳng $\operatorname{Re} s = c$ được lấy theo hướng đi lên. Các tích phân là tích phân Lebesgue, và đều hội tụ tuyệt đối. Nếu muốn nói đến giới hạn của các tích phân trên $[0, R]$, ta nói “tích phân suy rộng”.
