---
title: "Tóm tắt"
source: content/N16-ergodic-theory/08-entropy/summary.md
source_hash: "aa9a2fc3"
translator: agent
reviewed_by: ""
---

- Thông tin của một ô $A$ là $-\log \mu(A)$, và $H(\xi)$ là trung bình của nó. Quy tắc dây chuyền là $H(\xi \vee \eta) = H(\xi) + H(\eta \mid \xi)$, và biết nhiều hơn thì entropy có điều kiện nhỏ hơn.
- Ta có $h_\mu(T, \xi) = \lim \frac1n H(\xi_0^{n-1}) = H(\xi \mid \xi_1^\infty)$, và $h_\mu(T)$ là cận trên đúng lấy trên các phân hoạch hữu hạn. Các hệ đẳng cấu có cùng entropy.
- Một phân hoạch sinh đạt được cận trên đúng này. Một phép dịch Bernoulli có entropy $H(p)$, và một phép dịch Markov có entropy $-\sum \pi_i P_{ij} \log P_{ij}$.
- Ta có $h_\mu(T^k) = k \, h_\mu(T)$, entropy của một tích là tổng các entropy, và mở rộng tự nhiên không thay đổi gì.
- Với một hệ ergodic, một từ ngẫu nhiên có độ dài $n$ có xác suất vào khoảng $e^{-nh}$, trừ một biến cố có xác suất nhỏ. Khoảng $e^{nh}$ từ mang gần như toàn bộ khối lượng.
- Với các ánh xạ giãn của khoảng có độ méo bị chặn, ta có $h_\mu(T) = \int \log \lvert T' \rvert \, d\mu$.
- Ta có $\frac1n \log R_n \to h$ hầu khắp nơi, nên một dãy cho thấy entropy. Các ước lượng từ các khối không còn đúng khi $n > \frac{\log N}{h}$.
- Ta có $h(T) = \sup_\mu h_\mu(T)$ với một ánh xạ liên tục của một không gian mêtric compact. Trên một dịch con kiểu hữu hạn bất khả quy, độ đo Parry là độ đo duy nhất đạt được cận trên đúng này.

| Hệ | Trộn | Trị riêng | Entropy |
| --- | --- | --- | --- |
| phép quay theo một số vô tỉ $\alpha$ | không | $e^{2\pi i n \alpha}$ | $0$ |
| ánh xạ nhân đôi | có | chỉ có $1$ | $\log 2$ |
| phép dịch Bernoulli của $p$ | có | chỉ có $1$ | $H(p)$ |
| ánh xạ con mèo | có | chỉ có $1$ | $\log \frac{3 + \sqrt 5}{2}$ |

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\xi$, $\eta$, $\zeta$ | các phân hoạch hữu hạn hoặc đếm được | @sec:kse-partitions |
| $\xi \vee \eta$ | phân hoạch mịn chung của hai phân hoạch | @sec:kse-partitions |
| $\sigma(\xi)$ | σ-đại số các hợp của các ô của $\xi$ | @sec:kse-partitions |
| $H(\xi)$, $H(p)$ | entropy của một phân hoạch, và của một vectơ xác suất | @sec:kse-partitions |
| $H(\xi \mid \mathcal{A})$, $H(\xi \mid \eta)$ | entropy có điều kiện | @sec:kse-partitions |
| $I(\xi \mid \mathcal{A})$ | hàm thông tin | @sec:kse-partitions |
| $\phi$ | $\phi(t) = -t \log t$, với $\phi(0) = 0$ | @sec:kse-partitions |
| $\xi_m^n$ | phân hoạch mịn chung của các $T^{-j}\xi$ với $m \le j \le n$; quá khứ của $\xi$ là $\xi_1^\infty$ | @sec:kse-entropy |
| $h_\mu(T, \xi)$, $h_\mu(T)$ | entropy đối với một phân hoạch, và entropy của hệ | @sec:kse-entropy |
| $R_n$ | thời gian quay lại của từ gồm $n$ ký hiệu đầu tiên | @sec:kse-returns |
| $\widehat{H}_n$ | entropy của các tần suất của các từ có độ dài $n$ | @sec:kse-returns |
| $h(T)$ | entropy tôpô | @sec:kse-variational |
