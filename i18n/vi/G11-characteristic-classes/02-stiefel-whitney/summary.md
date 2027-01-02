---
title: "Tóm tắt"
source: content/G11-characteristic-classes/02-stiefel-whitney/summary.md
source_hash: "dc894940"
translator: agent
reviewed_by: ""
---

- Cho thớ của một phân thớ có đối đồng điều tự do với một cơ sở hữu hạn, và cho các lớp trên không gian toàn phần thu hẹp thành một cơ sở trên mỗi thớ. Khi đó $H^*(E)$ là một môđun tự do trên $H^*(B)$ với các lớp này là một cơ sở (@thm:swhc-leray-hirsch). Điều tương tự đúng cho các cặp (@prop:swhc-relative), và định lý cho công thức Künneth cho các tích (@cor:swhc-kunneth).
- Một phân thớ $E$ hạng $k$ cho phân thớ $P(E)$ của các đường thẳng trong các thớ của nó, với phân thớ đường $\ell_E$ và lớp $x_E = w_1(\ell_E)$ (@prop:swhc-projective-bundle). Các lũy thừa $1, x_E, \dots, x_E^{k-1}$ tạo thành một cơ sở trên $H^*(B)$, và $x_E^k$ là một tổ hợp của chúng với các hệ số là các lớp Stiefel-Whitney (@def:swhc-classes, @prop:swhc-relation).
- Các lớp có tính tự nhiên, chúng bằng $0$ ở trên hạng, chúng thỏa mãn công thức Whitney $w(E \oplus F) = w(E) \, w(F)$, và phân thớ đường tự nhiên trên $\mathbb{R}P^\infty$ có $w = 1 + a$ (@thm:swhc-axioms). Bốn tính chất này xác định các lớp (@prop:swhc-unique). Một phân thớ có $m$ lát cắt độc lập có $w_i = 0$ với $i > k - m$ (@cor:swhc-sections).
- Trên phân thớ cờ $\operatorname{Fl}(E)$, mỗi phân thớ trở thành một tổng các phân thớ đường, và phép kéo lùi đối đồng điều là đơn ánh (@thm:swhc-splitting). Vậy một đồng nhất thức giữa các lớp của các tổng phân thớ đường đúng cho mọi phân thớ. Điều này cho các lớp của $E \otimes L$ với một phân thớ đường $L$ (@prop:swhc-tensor).
- Phân thớ tiếp xúc của $\mathbb{R}P^n$ có $w = (1 + a)^{n+1}$ (@prop:swhc-projective). Vậy $\mathbb{R}P^n$ khả song chỉ khi $n + 1$ là một lũy thừa của $2$ (@prop:swhc-parallelizable), và số chiều của một đại số chia thực là một lũy thừa của $2$ (@prop:swhc-division). Một phép dìm vào $\mathbb{R}^{n+k}$ buộc $\bar w_i = 0$ với $i > k$ (@prop:swhc-dual-classes), và $\mathbb{R}P^{2^r}$ không dìm được vào $\mathbb{R}^{2^{r+1}-2}$ (@prop:swhc-immersion).
- Đối đồng điều của $\operatorname{Gr}_k$ với hệ số trong $\mathbb{Z}/2$ là vành đa thức theo $w_1, \dots, w_k$, và nó được ánh xạ lên các đa thức đối xứng theo $k$ lớp bậc $1$ (@thm:swhc-grassmannian). Vậy mỗi lớp đặc trưng với hệ số trong $\mathbb{Z}/2$ bằng đúng một đa thức theo các lớp Stiefel-Whitney (@cor:swhc-all-classes).
- Lớp $w_1$ phân loại các phân thớ đường (@prop:swhc-line-bundles), và một phân thớ định hướng được khi và chỉ khi $w_1 = 0$ (@prop:swhc-orientable). Một phân thớ có định hướng hạng ít nhất $3$ trên một phức CW có $w_2 = 0$ khi và chỉ khi nó tầm thường trên khung $2$ chiều (@thm:swhc-w2).
- Các số Stiefel-Whitney của một đa tạp đóng là các giá trị của các đơn thức theo các lớp của nó trên lớp cơ bản (@def:swhc-numbers). Chúng bằng $0$ với một biên, nên chúng là các đồng cấu trên $\mathfrak{N}_n$ (@prop:swhc-boundary). Chúng chứng tỏ rằng $\mathfrak{N}_4$ có ít nhất bốn phần tử (@prop:swhc-n4).
- Một chương trình ngắn tính các lớp của $\mathbb{R}P^n$ và các cận cho phép dìm, và các hệ thức trong đối đồng điều của $\operatorname{Gr}_2(\mathbb{R}^N)$ (@eq:swhc-dual-recursion).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(E)$ | không gian các đường thẳng trong các thớ của một phân thớ $E$ | @sec:swhc-classes |
| $\ell_E$ | phân thớ đường tự nhiên trên $P(E)$ | @sec:swhc-classes |
| $x_E$ | lớp $w_1(\ell_E)$ bậc $1$ của $P(E)$ | @sec:swhc-classes |
| $w_i(E)$ | lớp Stiefel-Whitney thứ $i$ của một phân thớ $E$ | @sec:swhc-classes |
| $w(E)$ | lớp Stiefel-Whitney toàn phần $1 + w_1(E) + w_2(E) + \cdots$ | @sec:swhc-classes |
| $\operatorname{Fl}(E)$ | phân thớ các cờ gồm các đường thẳng trực giao trong các thớ của $E$ | @sec:swhc-splitting |
| $\bar w(M)$ | lớp đối ngẫu $w(TM)^{-1}$ của một đa tạp $M$ | @sec:swhc-projective |
| $\mu_L$ | đồng cấu $\pi_1(X, x_0) \to \mathbb{Z}/2$ ghi lại nơi một phân thớ đường $L$ bị lật | @sec:swhc-low |
| $w_r[M]$ | số Stiefel-Whitney của một đa tạp đóng $M$ ứng với một phân hoạch $r$ | @sec:swhc-numbers |
