---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/11-canonical-paths-matchings/summary.md
source_hash: "42139291"
translator: agent
reviewed_by: ""
---

- Dạng Dirichlet $\mathcal{E}(f) = \frac12 \sum_{x, y} Q(x, y) (f(x) - f(y))^2$ đo sự thay đổi của $f$ dọc theo một bước ở trạng thái dừng. Với một xích khả nghịch, khe phổ là tỉ số nhỏ nhất $\mathcal{E}(f) / \operatorname{Var}_\pi(f)$ trên các hàm $f$ không phải là hằng (@def:canp-dirichlet-form, @prop:canp-variational). Với một xích lười, $t_{\mathrm{mix}}(\varepsilon) \le \lceil \gamma^{-1} \ln(1/(\varepsilon \pi_{\min})) \rceil$ (@eq:canp-lazy-mixing).
- Một hệ đường chính tắc cho một đường $\Gamma_{xy}$ gồm các bước chuyển với mỗi cặp có thứ tự của các trạng thái. Nếu không bước chuyển $t$ nào mang nhiều hơn $\rho \, Q(t)$ của trọng số $\pi(x) \pi(y)$ của các cặp, và không đường nào dài hơn $\ell$, thì $1/\gamma \le \rho \ell$ (@def:canp-canonical-path, @def:canp-congestion, @thm:canp-canonical-paths). Trên hình lập phương lười $\{0, 1\}^d$, các lộ trình sửa các bit từ trái sang phải cho $\rho = \ell = d$, nên $1/\gamma \le d^2$, so với giá trị thật $d$ (@ex:canp-cube).
- Mô hình monome-đime cho một cặp ghép $M$ trọng số $\lambda^{|M|}/Z(\lambda)$. Xích Jerrum-Sinclair là một xích Metropolis lười cho mô hình này, với các nước đi xuống, các nước đi lên và các nước đi trượt. Nó khả nghịch, và các luồng của nó là $\min\{\pi(M), \pi(M')\}/(2m)$ (@def:canp-monomer-dimer, @def:canp-js-chain, @prop:canp-js-reversible).
- Đường từ $I$ đến $F$ tháo các thành phần của $I \oplus F$ theo thứ tự của các đỉnh nhỏ nhất của chúng. Với một bước chuyển $t$ cố định, cách mã hóa $\eta_t(I, F)$ là một cặp ghép xác định cặp đó, và nó trả cho trọng số của cặp đó sai khác một thừa số $\bar\lambda^2$ (@lem:canp-encoding). Vậy $\rho \le 2 m \bar\lambda^2$, $\ell \le n$ và $\gamma \ge 1/(2 n m \bar\lambda^2)$ (@thm:canp-monomer-dimer).
- Các hoạt độ $0, 1/m, \dots, \lambda^*$, với thừa số $1 + 2/n$ giữa hai hoạt độ kề nhau, giữ cho mỗi tỉ số $Z(\lambda_{i-1})/Z(\lambda_i)$ ít nhất là $1/e$, trong nhiều nhất $2 + \frac{n + 2}{2} \ln(m \lambda^*)$ bước (@prop:canp-activity-steps). Cùng với bộ ước lượng tích của Chương 10 và xích, điều này cho một sơ đồ xấp xỉ Monte Carlo cho $Z(\lambda^*)$, và do đó cho số các cặp ghép (@thm:canp-count-matchings).
- Xích Broder đi trên các cặp ghép hoàn hảo và gần hoàn hảo, với phân phối đều. Nó cho các cặp ghép hoàn hảo trọng số $1/(1 + q)$, và khe phổ của nó ít nhất là $1/(8 m n (1 + q)^2)$ (@def:canp-broder-chain, @thm:canp-broder). Các số $m_k$ là lõm lôgarit (@lem:canp-log-concave). Vậy tại hoạt độ $2 \hat q$ với $\hat q \ge q$, các cặp ghép hoàn hảo mang nhiều hơn một nửa trọng số, và có thể đếm $m_n$ trong thời gian đa thức theo $n$, $m$ và $\hat q$ (@cor:canp-perfect-count).
- Trong một đồ thị hai phía dày, mỗi đỉnh có ít nhất $n/2$ láng giềng. Khi đó $q \le n^2$, và vĩnh thức của một ma trận $0/1$ dày có một sơ đồ xấp xỉ (@prop:canp-dense-ratio, @cor:canp-dense-permanent).
- Đồ thị $H_k$, một chuỗi gồm $k$ hình lục giác, có một cặp ghép hoàn hảo và $2^k$ cặp ghép gần hoàn hảo với các lỗ $u$ và $v$. Vậy $q \ge 2^{(n-1)/3}$. Các cặp ghép hoàn hảo nhận trọng số nhiều nhất là $1/(1 + 2^k)$ dưới xích Broder, và nhiều nhất là $\frac12$ dưới mô hình monome-đime trừ khi $\lambda > 2^k$ (@prop:canp-exponential-ratio).
- Xích Jerrum-Sinclair trộn trong khoảng $\Delta^2 m$ bước, và các cơ sở của mọi matroid có một sơ đồ xấp xỉ. Tính đến ngày 2026-12-31, các bản thảo năm 2026 về các cơ sở chung của hai matroid và về xích hoán đổi chưa được phản biện (@sec:canp-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{E}(f)$ | dạng Dirichlet của một xích tại hàm $f$, bằng một nửa trung bình của bình phương sự thay đổi của $f$ trong một bước ở trạng thái dừng | @sec:canp-dirichlet |
| $\operatorname{Var}_\pi(f)$ | phương sai $\pi(f^2) - \pi(f)^2$ của một hàm $f$ dưới phân phối $\pi$ | @sec:canp-dirichlet |
| $Q(x, y)$, $Q(t)$ | luồng $\pi(x) P(x, y)$ của một xích từ $x$ tới $y$ ở trạng thái dừng, và luồng của một bước chuyển $t$ | @sec:canp-dirichlet |
| $\lambda_i$ | trị riêng lớn thứ $i$ của một ma trận chuyển, và trong @sec:canp-count là hoạt độ thứ $i$ của một dãy từ $0$ đến $\lambda^*$ | @sec:canp-dirichlet |
| $\Gamma_{xy}$ | đường chính tắc từ trạng thái $x$ đến trạng thái $y$ | @sec:canp-paths |
| $\ell$ | độ dài lớn nhất của một đường của một hệ đường chính tắc | @sec:canp-paths |
| $\rho$ | độ tắc nghẽn của một hệ đường chính tắc | @sec:canp-paths |
| $\mathcal{M}(G)$ | tập các cặp ghép của đồ thị $G$, kể cả cặp ghép rỗng | @sec:canp-monomer-dimer |
| $\pi_\lambda$ | phân phối của mô hình monome-đime với hoạt độ $\lambda$ trên các cặp ghép của một đồ thị | @sec:canp-monomer-dimer |
| $Z(\lambda)$ | hàm phân hoạch $\sum_k m_k \lambda^k$ của mô hình monome-đime | @sec:canp-monomer-dimer |
| $m_k$ | số các cặp ghép có $k$ cạnh của một đồ thị | @sec:canp-monomer-dimer |
| $\bar\lambda$ | số lớn hơn trong hai số $1$ và hoạt độ $\lambda$, $\max\{1, \lambda\}$ | @sec:canp-monomer-dimer |
| $\eta_t(I, F)$ | cách mã hóa cặp $(I, F)$ các cặp ghép tại bước chuyển $t$, cũng là một cặp ghép | @sec:canp-monomer-dimer |
| $\tau$ | số $1$ nếu bước chuyển là một nước đi trượt trên một chu trình đối với cặp đó, và $0$ trong trường hợp khác | @sec:canp-monomer-dimer |
| $r$ | số bước của dãy các hoạt độ | @sec:canp-count |
| $\mathcal{M}_k$ | tập các cặp ghép có $k$ cạnh của một đồ thị | @sec:canp-broder |
| $\mathcal{M}(u, v)$ | tập các cặp ghép gần hoàn hảo với các lỗ $u$ và $v$ | @sec:canp-broder |
| $q$ | tỉ số $m_{n-1}/m_n$ của số các cặp ghép gần hoàn hảo và số các cặp ghép hoàn hảo | @sec:canp-broder |
| $\Omega$ | tập $\mathcal{M}_n \cup \mathcal{M}_{n-1}$ các trạng thái của xích Broder | @sec:canp-broder |
| $H_k$ | đồ thị với một đỉnh $u$, một chuỗi gồm $k$ hình lục giác và một đỉnh $v$ | @sec:canp-fails |
