---
title: "Tóm tắt"
source: content/N11-elliptic-equations/01-sobolev-spaces/summary.md
source_hash: "23bc3b2a"
translator: agent
reviewed_by: ""
---

- Một hàm khả tích địa phương $g$ là đạo hàm yếu $\partial^\alpha u$ nếu $\int_U u \, \partial^\alpha \varphi \, dx = (-1)^{|\alpha|} \int_U g \varphi \, dx$ với mọi hàm thử (@def:esb-weak-derivative). Đạo hàm này là duy nhất. Trên một tập liên thông, chỉ các hằng số có gradient bằng $0$ (@prop:esb-constant).
- $W^{k,p}(U)$ là đầy đủ. Nó khả li khi $p < \infty$ và phản xạ khi $1 < p < \infty$ (@thm:esb-complete).
- Hàm $|x|^{-a}$, $a \ne 0$, thuộc $W^{1,p}(B_1)$ khi và chỉ khi $(a + 1)p < n$ (@prop:esb-powers). Trong mặt phẳng, $\log \log \frac{e}{|x|}$ có năng lượng hữu hạn và không bị chặn (@ex:esb-loglog).
- Với $p < \infty$, các hàm trơn trù mật trong $W^{k,p}(U)$ với mọi tập mở $U$ (@thm:esb-meyers-serrin). Trên một miền Lipschitz, các hàm trơn tới tận biên là trù mật (@thm:esb-density-boundary).
- Nếu $u \in W^{1,p}(U)$ thì $u_+ \in W^{1,p}(U)$ với $\nabla u_+ = \mathbf{1}_{\{u > 0\}} \nabla u$, và $\nabla u = 0$ hầu khắp nơi trên mỗi tập mức (@lem:esb-truncation).
- Định lý divergence đúng trên các miền Lipschitz (@thm:esb-divergence).
- Một miền Lipschitz có một toán tử thác triển bị chặn từ $W^{1,p}(U)$ vào $W^{1,p}(\mathbb{R}^n)$ (@thm:esb-extension). Một miền có điểm lùi không nhất thiết có toán tử như vậy (@ex:esb-cusp).
- Trên một miền Lipschitz, các hàm trong $W^{1,p}(U)$ có giá trị biên trong $L^p(\partial U)$ (@thm:esb-trace), tích phân từng phần đúng với các giá trị này (@cor:esb-green), và $W_0^{1,p}(U)$ là hạt nhân của toán tử vết (@thm:esb-trace-kernel).
- Các vết của $H^1(\mathbb{R}^n_+)$ là các hàm trong $H^{1/2}(\mathbb{R}^{n-1})$ (@prop:esb-half-trace). Trên đường tròn, chúng là các hàm với $\sum_k k (a_k^2 + b_k^2) < \infty$ (@prop:esb-disc-energy).
- Không gian năng lượng $V(U)$ của N9 là $H_0^1(U)$ (@prop:esb-energy-space). Với $U$ bị chặn, nó chứa mỗi hàm trong $H^1(U)$ liên tục trên $\bar U$ và bằng $0$ trên $\partial U$ (@prop:esb-zero-boundary).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V \Subset U$ | bao đóng của $V$ compact và nằm trong $U$ | @sec:esb-weak |
| $W^{k,p}(U)$ | không gian Sobolev gồm các hàm trong $L^p(U)$ có đạo hàm yếu tới cấp $k$ trong $L^p(U)$ | @sec:esb-spaces |
| $H^k(U)$ | không gian Sobolev $W^{k,2}(U)$ của một tập mở $U$ | @sec:esb-spaces |
| $W_0^{k,p}(U)$ | bao đóng của các hàm thử trên $U$ trong không gian Sobolev $W^{k,p}(U)$ | @sec:esb-spaces |
| $H_0^k(U)$ | bao đóng của các hàm thử trên $U$ trong không gian Sobolev $H^k(U)$ | @sec:esb-spaces |
| $u_+$ | phần dương $\max(u, 0)$ của một hàm $u$ | @sec:esb-calculus |
| $u_-$ | phần âm $\max(-u, 0)$ của một hàm $u$ | @sec:esb-calculus |
| $T$ | toán tử vết, cho các giá trị biên của một hàm Sobolev | @sec:esb-traces |
