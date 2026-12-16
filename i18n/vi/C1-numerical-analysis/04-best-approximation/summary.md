---
title: "Tóm tắt"
source: content/C1-numerical-analysis/04-best-approximation/summary.md
source_hash: "5ec2bc56"
translator: agent
reviewed_by: ""
---

- Xấp xỉ tốt nhất từ một không gian con hữu hạn chiều luôn tồn tại (@thm:bap-existence). Nó là duy nhất theo chuẩn 2 (@prop:bap-unique-2-norm) và không nhất thiết duy nhất theo chuẩn 1; theo chuẩn max, nó là duy nhất khi lấy từ $\mathcal{P}_n$.
- Bình phương tối thiểu với cơ sở đơn thức dẫn đến ma trận Hilbert, có số điều kiện tăng khoảng 30 lần cho mỗi hàng (@def:bap-hilbert, @fig:bap-hilbert). Một cơ sở trực giao làm cho hệ phương trình chuẩn trở thành đường chéo (@eq:bap-ls-orth).
- Các đa thức trực giao thỏa mãn một hệ thức truy hồi ba số hạng (@thm:bap-three-term), và các không điểm của chúng là thực, đơn và nằm trong khoảng (@prop:bap-zeros-real). Các đa thức Legendre là trường hợp $w = 1$.
- $T_n(\cos \theta) = \cos n\theta$ định nghĩa các đa thức Chebyshev (@def:bap-chebyshev-t). Chúng thỏa mãn $T_{n + 1} = 2x T_n - T_{n - 1}$, và $2^{1 - n} T_n$ có chuẩn max nhỏ nhất trong các đa thức monic bậc $n$ trên $[-1, 1]$ (@thm:bap-chebyshev-minimal).
- $p$ là xấp xỉ đều tốt nhất bậc $n$ khi và chỉ khi $f - p$ dao động đều tại $n + 2$ điểm (@thm:bap-equioscillation). Sự xen kẽ tại $n + 2$ điểm bất kỳ cho một cận dưới của $E_n(f)$ (@prop:bap-de-la-vallee-poussin), và thuật toán Remez dùng điều này để tính xấp xỉ tốt nhất.
- Các hệ số Chebyshev của $f$ giảm như $k^{-\nu - 1}$ khi $f^{(\nu)}$ có biến phân bị chặn (@prop:bap-bv-decay) và như $\rho^{-k}$ khi $f$ giải tích bên trong elip Bernstein $E_\rho$ (@thm:bap-analytic-decay).
- Đa thức nội suy Chebyshev sai khác xấp xỉ tốt nhất không quá một thừa số $2 + \frac{2}{\pi} \log(n + 1)$ (@prop:bap-near-best), nên trong thực tế ta nội suy tại các điểm Chebyshev và tính giá trị bằng thuật toán Clenshaw.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_n(f)$ | sai số của xấp xỉ đều tốt nhất của $f$ bằng các đa thức bậc không quá $n$ | @sec:bap-normed |
| $H_n$ | ma trận Hilbert cấp $n$, với các phần tử $1/(i + j + 1)$ | @sec:bap-least-squares |
| $P_k$ | đa thức Legendre bậc $k$ | @sec:bap-least-squares |
| $T_n$ | đa thức Chebyshev bậc $n$, với $T_n(\cos \theta) = \cos n\theta$ | @sec:bap-chebyshev |
| $a_k$ | các hệ số Chebyshev của $f$ | @sec:bap-series |
| $E_\rho$ | elip Bernstein, ảnh của đường tròn $\lvert z \rvert = \rho$ qua $x = \frac{1}{2}(z + z^{-1})$ | @sec:bap-series |
