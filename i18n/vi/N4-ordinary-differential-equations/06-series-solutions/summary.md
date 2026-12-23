---
title: Tóm tắt
source: content/N4-ordinary-differential-equations/06-series-solutions/summary.md
source_hash: "f8f782c5"
translator: agent
reviewed_by: ""
---

- Tại một điểm thường của $y'' + p y' + q y = 0$, các hệ số giải tích (@def:frob-ordinary-point). Các nghiệm chuỗi lũy thừa có hệ số từ hệ thức truy hồi @eq:frob-recurrence, và một chuỗi trội cho thấy chúng hội tụ ít nhất ở nơi các chuỗi của $p$ và $q$ hội tụ (@thm:frob-analytic). Bán kính có thể nhỏ hơn khoảng tồn tại (@ex:frob-radius).
- Phương trình Legendre $(1 - t^2) y'' - 2t y' + \lambda y = 0$ có một nghiệm đa thức khi và chỉ khi $\lambda = n(n + 1)$. Các đa thức Legendre $P_n$ với $P_n(1) = 1$ (@def:frob-legendre-poly) thỏa công thức Rodrigues (@prop:frob-rodrigues) và trực giao trên $[-1, 1]$ (@thm:frob-legendre-orthogonal), với $\int P_n^2 = \frac{2}{2n + 1}$.
- Phương trình Hermite $y'' - 2t y' + 2\mu y = 0$ có các nghiệm đa thức $H_n$ khi $\mu = n$, chúng cho các trạng thái của dao động tử điều hòa với các năng lượng $2n + 1$ (@eq:frob-oscillator). Phương trình Airy $y'' = t y$ có các nghiệm dao động khi $t < 0$ và tăng hoặc giảm khi $t > 0$, và $\mathrm{Ai}$ là nghiệm giảm (@eq:frob-ai-bi, @fig:frob-airy).
- Tại một điểm kỳ dị chính quy, $t p$ và $t^2 q$ giải tích (@def:frob-regular-singular), và phương trình gần với một phương trình Euler-Cauchy. Các số mũ là các nghiệm của phương trình chỉ số $r(r - 1) + p_0 r + q_0 = 0$ (@def:frob-indicial). Tại một điểm kỳ dị không chính quy, một chuỗi hình thức có thể phân kỳ ở mọi nơi trừ tại $0$ (@ex:frob-singular-kinds).
- Định lý Frobenius cho một nghiệm $t^{r_1} h_1(t)$ ứng với số mũ lớn hơn. Nó cho một nghiệm thứ hai $t^{r_2} h_2(t)$ khi $r_1 - r_2$ không phải số nguyên, với các chuỗi hội tụ xa đúng như các chuỗi của $p$ và $q$ (@thm:frob-frobenius). Khi các số mũ sai khác một số nguyên $N$, nghiệm thứ hai có thể chứa $y_1 \ln t$, và chắc chắn chứa khi $N = 0$ (@prop:frob-log-case, @ex:frob-log-needed).
- Phương trình Bessel $x^2 y'' + x y' + (x^2 - \nu^2) y = 0$ có các nghiệm $J_\nu$ của @eq:frob-bessel-series (@thm:frob-bessel-series), với $J_{-n} = (-1)^n J_n$ với các cấp nguyên. $J_{1/2}$ và $J_{-1/2}$ bằng $\sqrt{2/(\pi x)}$ nhân với $\sin x$ và $\cos x$ (@prop:frob-bessel-half), và các hệ thức truy hồi @eq:frob-bessel-derivative và @eq:frob-bessel-three-term nối các cấp kề nhau (@prop:frob-bessel-recurrence). Với cấp nguyên, nghiệm thứ hai $Y_n$ chứa một lôgarit (@eq:frob-y0).
- Hệ thức truy hồi cho $J_n$ không ổn định khi đi lên với $n > x$ (@pit:frob-forward-recurrence). Khi chạy xuống từ một cấp lớn và chuẩn hóa bằng $J_0 + 2J_2 + 2J_4 + \cdots = 1$, nó cho $J_n(x)$ với độ chính xác đầy đủ (@alg:frob-bessel).
- $J_\nu$ có vô hạn không điểm dương, khoảng cách giữa chúng dần tới $\pi$, và các không điểm của $J_\nu$ và $J_{\nu + 1}$ đan xen nhau (@ex:frob-interlace). Khi $x$ lớn, $J_\nu(x)$ gần với $\sqrt{2/(\pi x)} \cos(x - \frac{\nu\pi}{2} - \frac{\pi}{4})$ (@eq:frob-bessel-asymptotic). Các tần số của một mặt trống tròn tỉ lệ với các không điểm $j_{n,k}$, và tỉ số giữa chúng không phải số nguyên.
