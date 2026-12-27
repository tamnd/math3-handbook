---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/summary.md
source_hash: "67dde36e"
translator: agent
reviewed_by: ""
---

- Một không gian tuyến tính $V \subseteq C(K)$ có số chiều $n$ là một không gian Haar nếu mỗi $v \ne 0$ trong đó có nhiều nhất $n - 1$ không điểm. Không gian $V$ là một không gian Haar khi và chỉ khi mọi $f \in C(K)$ đều có đúng một xấp xỉ tốt nhất (@thm:chba-haar). Các đa thức, các đa thức lượng giác trên một đường tròn và các tổng của những hàm mũ là các ví dụ.
- Hàm $p$ là một xấp xỉ tốt nhất khi và chỉ khi không có $q \in V$ nào có dấu của $f - p$ tại mọi điểm mà $|f - p|$ lớn nhất (@thm:chba-kolmogorov). Để chứng minh điều này, chỉ cần nhiều nhất $n + 1$ điểm trong số đó và các số dương $\lambda_i$ (@prop:chba-certificate).
- Đối với một không gian Haar trên một đoạn hay một đường tròn, $p$ là tốt nhất khi và chỉ khi $f - p$ nhận các giá trị $\pm \lVert f - p \rVert$ với dấu xen kẽ tại $n + 1$ điểm (@thm:chba-alternation). Đối với $\mathcal{P}_n$, số điểm là $n + 2$. Các sai số bất kỳ có dấu xen kẽ đều cho một cận dưới của khoảng cách (@prop:chba-lower-bound).
- Ta có $\lVert f - q \rVert \ge \lVert f - p \rVert + \gamma \lVert p - q \rVert$ với một $\gamma > 0$ phụ thuộc $f$ (@thm:chba-strong). Vậy ánh xạ $P$ liên tục (@cor:chba-freud), nhưng không tuyến tính (@pit:chba-nonlinear).
- Phương pháp thay điểm giải bài toán trên $n + 1$ điểm rồi đưa vào điểm có sai số lớn nhất. Trong mỗi bước ta có $|h| \le \operatorname{dist}(f, V) \le M$. Phương pháp này hội tụ ít nhất như một cấp số nhân (@thm:chba-exchange).
- Nếu $|p| \le 1$ tại $n + 1$ điểm cực trị của $T_n$, thì $|p^{(k)}(x)| \le |T_n^{(k)}(x)|$ với $|x| \ge 1$ (@thm:chba-growth). Với $a > 1$, khoảng cách từ $\frac{1}{x - a}$ đến $\mathcal{P}_n$ là $\frac{(a - \sqrt{a^2 - 1})^n}{a^2 - 1}$ (@prop:chba-pole).
- Khoảng cách là giá trị lớn nhất của $\sum c_i f(x_i)$ trên các bộ trọng số triệt tiêu trên $V$, với $\sum |c_i| = 1$ (@thm:chba-duality).
- Đối với xấp xỉ trung bình, $p$ là tốt nhất nếu $\int q \operatorname{sgn}(f - p) \, dx = 0$ với mọi $q \in V$ (@thm:chba-mean). Đối với các đa thức, ta nội suy tại các không điểm của $U_{n+1}$, nếu sai số không đổi dấu ở nơi nào khác (@cor:chba-canonical).
- Một hàm hữu tỉ có kiểu $(n, n)$ xấp xỉ $|x|$ trên $[-1, 1]$ với sai số không vượt quá $3 e^{-\sqrt n}$ khi $n \ge 5$ (@thm:chba-newman). Sai số tốt nhất là khoảng $8 e^{-\pi \sqrt n}$, còn đối với các đa thức, sai số tốt nhất là khoảng $\frac{0.28}{n}$.
- Phép nội suy tại các điểm cực trị của $T_n$ chỉ kém đa thức tốt nhất một thừa số nhỏ (@eq:chba-near-best).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $K$, $C(K)$ | một không gian mêtric compact, và các hàm thực liên tục trên đó với chuẩn max | @sec:chba-haar |
| $V$, $n$ | một không gian tuyến tính các hàm, và số chiều của không gian ấy | @sec:chba-haar |
| $\operatorname{dist}(f, V)$ | khoảng cách từ $f$ đến $V$ | @sec:chba-haar |
| $\mathcal{P}_n$ | các đa thức thực bậc nhiều nhất là $n$ | @sec:chba-opening |
| $E_n(f)$ | khoảng cách từ $f$ đến $\mathcal{P}_n$ trên $[-1, 1]$ | @sec:chba-opening |
| $Pf$ | xấp xỉ tốt nhất của $f$ trong một không gian Haar | @sec:chba-strong |
| $c_i$ | các trọng số tại các điểm $x_i$ sao cho $\sum c_i v(x_i) = 0$ với mọi $v \in V$ | @sec:chba-alternation |
| $\gamma$ | số trong tính duy nhất mạnh | @sec:chba-strong |
| $h$, $\lvert h \rvert$ | sai số san bằng tại các điểm của phương pháp thay điểm, và mức của sai số này | @sec:chba-exchange |
| $M$ | sai số lớn nhất của xấp xỉ hiện tại | @sec:chba-exchange |
| $T_n$, $U_n$ | các đa thức Chebyshev loại một và loại hai | @sec:chba-growth |
| $\rho$ | số $a - \sqrt{a^2 - 1}$ ứng với một cực điểm tại $a > 1$ | @sec:chba-growth |
| $(m, n)$ | kiểu của một hàm hữu tỉ, với tử số viết trước | @sec:chba-rational |
| $\xi$ | số $e^{-1/\sqrt n}$, công bội của dãy điểm trong hàm Newman | @sec:chba-rational |
| $\Lambda$ | chuẩn của một ánh xạ nội suy | @sec:chba-computing |
