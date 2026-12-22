---
title: Tóm tắt
source: content/P4-stochastic-processes/04-mixing-first-look/summary.md
source_hash: "6e872f27"
translator: agent
reviewed_by: ""
---

- Khoảng cách $d(t)$ là khoảng cách biến phân toàn phần lớn nhất đến $\pi$ theo các điểm xuất phát. Khoảng cách $\bar d(t)$ giữa hai điểm xuất phát là dưới nhân tính, nên một mức dưới $\frac12$ kiểm soát mọi mức thấp hơn (@prop:mixt-submultiplicative, @eq:mixt-levels).
- Phiên bản lười của một xích đứng yên với xác suất ít nhất $\frac12$. Nó không tuần hoàn, và nếu khả nghịch thì nó không có trị riêng âm (@def:mixt-lazy, @lem:mixt-eigenvalues-range).
- Nếu hai bản sao của xích trùng nhau kể từ thời điểm $T_{x, y}$ trở đi thì $d(t) \le \max \mathbb{P}(T_{x, y} > t)$ (@thm:mixt-coupling-bound). Bước đi lười trên chu trình cần cỡ $n^2$ bước, còn bước đi lười trên siêu lập phương cần nhiều nhất $n \log n + O(n)$ bước (@prop:mixt-cycle, @prop:mixt-hypercube).
- Tại một thời điểm đạt phân phối dừng mạnh, trạng thái có phân phối dừng và độc lập với thời điểm đó. Đuôi của thời điểm này chặn khoảng cách tách, và cùng với nó chặn $d(t)$ (@thm:mixt-sst-bound).
- Phép xáo từ trên xuống ngẫu nhiên cần khoảng $n \log n$ bước (@prop:mixt-top-to-random). Một lần xáo kiểu riffle và phép xáo ngược của nó trộn với cùng tốc độ. Theo cận của bài toán ngày sinh, 13 lần xáo kiểu riffle là đủ cho 52 lá bài (@lem:mixt-inverse, @prop:mixt-riffle-sst).
- Công thức của Bayer và Diaconis cho khoảng cách chính xác: 8 lần xáo kiểu riffle đưa nó xuống dưới $\frac14$ (@prop:mixt-bayer-diaconis).
- Với một xích khả nghịch không tuần hoàn, $t_{\mathrm{mix}}(\varepsilon)$ nằm giữa $t_{\mathrm{rel}} - 1$ và $t_{\mathrm{rel}}$, sai khác các thừa số $\log \frac{1}{2 \varepsilon}$ và $\log \frac{1}{\varepsilon \pi_{\min}}$ (@thm:mixt-spectral-bounds).
- Một tập mà xích hiếm khi rời khỏi làm cho xích chậm, và với một xích khả nghịch, $\frac12 \Phi_*^2 \le \gamma \le 2 \Phi_*$ (@prop:mixt-bottleneck, @thm:mixt-cheeger). Một xích Metropolis có hai mốt tách biệt là một ví dụ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(t)$ | khoảng cách lớn nhất từ phân phối của $X_t$ đến $\pi$ | @sec:mixt-distance |
| $\bar d(t)$ | khoảng cách lớn nhất giữa các phân phối từ hai điểm xuất phát | @sec:mixt-distance |
| $t_{\mathrm{mix}}(\varepsilon)$ | thời gian trộn ở mức $\varepsilon$ | @sec:mixt-distance |
| $T_{x, y}$ | thời điểm mà từ đó trở đi hai bản sao trùng nhau | @sec:mixt-coupling |
| $\tau$ | một thời điểm đạt phân phối dừng mạnh | @sec:mixt-sst |
| $s(t)$ | khoảng cách tách | @sec:mixt-sst |
| $a(n, r)$ | số thứ tự của $n$ lá bài có $r$ dãy đi lên | @sec:mixt-riffle |
| $\langle f, g \rangle_\pi$ | tích trong của các hàm với trọng số $\pi$ | @sec:mixt-spectral |
| $\lambda_j$ | các trị riêng của $P$ theo thứ tự giảm dần | @sec:mixt-spectral |
| $\gamma, \gamma_*$ | khe phổ và khe phổ tuyệt đối | @sec:mixt-spectral |
| $t_{\mathrm{rel}}$ | thời gian hồi phục $1/\gamma_*$ | @sec:mixt-spectral |
| $\pi_{\min}$ | giá trị nhỏ nhất của $\pi$ | @sec:mixt-spectral |
| $Q(A, B)$ | luồng dừng từ $A$ đến $B$ | @sec:mixt-conductance |
| $\Phi(A)$ | độ dẫn của một tập trạng thái | @sec:mixt-conductance |
| $\Phi_*$ | độ dẫn của xích | @sec:mixt-conductance |
| $\mathcal{E}(f)$ | một nửa trung bình bình phương độ thay đổi của $f$ sau một bước dừng | @sec:mixt-conductance |
