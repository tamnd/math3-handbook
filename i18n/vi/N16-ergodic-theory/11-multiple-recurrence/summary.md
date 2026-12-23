---
title: "Tóm tắt"
source: content/N16-ergodic-theory/11-multiple-recurrence/summary.md
source_hash: "33a2a961"
translator: agent
reviewed_by: ""
---

- Với $E \subseteq \mathbb{Z}$ có một hệ và một tập $A$ với $\mu(A) = d^*(E)$. Các lần quay lại của $A$ tại các thời điểm $n_1, \dots, n_k$ cho các phần tử của $E$ với các khoảng cách này.
- Các trung bình cho ba số hạng chỉ phụ thuộc vào các hình chiếu lên nhân tử Kronecker. Điều này chứng minh định lý Roth.
- Sự hồi quy bội đi lên dọc theo các xích, các mở rộng trộn yếu và các mở rộng compact của các nhân tử. Bước cuối dùng định lý van der Waerden trên các thớ.
- Một mở rộng không trộn yếu chứa một mở rộng compact. Vậy một σ-đại số SZ tối đại là toàn bộ $\mathcal{B}$, và định lý Furstenberg đúng với mỗi hệ.
- Một tập số nguyên với $d^*(E) > 0$ chứa các cấp số cộng với mọi độ dài. Với mỗi $k$ các số $r_k(N)/N$ dần tới $0$.
- Nhờ các tập Behrend ta có $r_3(N) \ge N e^{-4\sqrt{\log N}}$.

| Mở rộng của $\mathcal{Y}$ | Định nghĩa | Vì sao sự hồi quy đi lên |
| --- | --- | --- |
| hợp của một xích | do các phần tử của xích sinh ra | một phần tử thấy phần lớn của $A$ trên một số thớ |
| trộn yếu | $T \times T$ ergodic đối với $\mu \times_{\mathcal{Y}} \mu$ | có thể thay $f$ bằng $\mathbb{E}[f \mid \mathcal{Y}]$ |
| compact | một lưới hữu hạn cho quỹ đạo trên hầu mọi thớ | tô màu các thời điểm theo lưới |

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_k(N)$ | số phần tử lớn nhất của một tập con của $\{1, \dots, N\}$ không có cấp số cộng $k$ số hạng | @sec:fmr-opening |
| $\overline{d}(E)$, $d^*(E)$ | mật độ trên, mật độ Banach trên | @sec:fmr-opening |
| $\mathcal{K}$ | nhân tử Kronecker | @sec:fmr-roth |
| $\mathcal{Y}$ | σ-đại số bất biến nằm trong $\mathcal{B}$ | @sec:fmr-chains |
| $\mathcal{Z}$ | σ-đại số bất biến chứa $\mathcal{Y}$ | @sec:fmr-dichotomy |
| $\mathfrak{S}$ | tập tất cả các σ-đại số SZ | @sec:fmr-dichotomy |
| $\lambda = \mu \times_{\mathcal{Y}} \mu$ | phép nối độc lập tương đối | @sec:fmr-weak-mixing-extensions |
| $\lVert \cdot \rVert_x$ | chuẩn của $L^2(\mu_x)$ | @sec:fmr-compact-extensions |
| $W(r, k)$ | số van der Waerden | @sec:fmr-compact-extensions |
