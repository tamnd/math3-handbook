---
title: Tóm tắt
source: content/P4-stochastic-processes/01-kolmogorov-extension/summary.md
source_hash: "fa9a4c5c"
translator: agent
reviewed_by: ""
---

- Một quá trình ngẫu nhiên là một họ các phần tử ngẫu nhiên đánh chỉ số bởi một tập $T$. Do đó nó là một phần tử ngẫu nhiên của $E^T$ với σ-đại số tích (@def:kext-process). Các trụ đo được tạo thành một đại số sinh ra σ-đại số này (@def:kext-cylinder-sigma, @prop:kext-cylinder-product).
- Các phân phối hữu hạn chiều xác định phân phối của một quá trình (@def:kext-fdd, @prop:kext-fdd-determine). Chúng tạo thành một họ xạ ảnh (@def:kext-projective-family). Các phân phối Gauss với hiệp phương sai nửa xác định dương và các phân phối của xích Markov là những ví dụ (@prop:kext-gaussian-consistent, @ex:kext-markov-family).
- Trên một không gian Ba Lan, mỗi họ xạ ảnh là họ các ảnh của đúng một xác suất trên $S^T$ (@thm:kext-extension). Chứng minh biến $\mu_0$ thành một tiền độ đo nhờ các tập compact từ bổ đề Ulam (@lem:kext-ulam, @lem:kext-compact-class).
- Quá trình chính tắc hiện thực hóa họ đó trên $S^T$ (@def:kext-canonical-process). Điều này cho các họ độc lập, các quá trình Gauss và các xích Markov (@cor:kext-existence), và quá trình chính tắc là một mô hình của mỗi quá trình có cùng các phân phối (@prop:kext-unique).
- Mỗi biến cố của σ-đại số tích chỉ phụ thuộc vào đếm được tọa độ (@thm:kext-countable-coordinates). Vậy với $T = [0, 1]$, các quỹ đạo liên tục và các quỹ đạo bị chặn không tạo thành biến cố (@prop:kext-continuous-not-measurable, @exr:kext-not-measurable-sets).
- Một phân phối ban đầu và các hạch dùng toàn bộ quá khứ xác định một phân phối trên các dãy, với các hạch là các phân phối có điều kiện (@thm:kext-ionescu-tulcea). Bình Pólya là một ví dụ.
- Theo định lý de Finetti, một dãy hoán đổi được là một hỗn hợp của các dãy độc lập có cùng một phân phối (@prop:kext-de-finetti).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $T$ | tập chỉ số của một quá trình | @sec:kext-processes |
| $(E, \mathcal{E})$ | không gian trạng thái của một quá trình | @sec:kext-processes |
| $E^T$ | tập mọi hàm từ $T$ vào $E$ | @sec:kext-processes |
| $\pi_t$, $\pi_J$ | tọa độ tại $t$, và phép thu hẹp lên $J \subseteq T$ | @sec:kext-processes |
| $\pi_{JI}$ | phép thu hẹp từ $E^J$ xuống $E^I$ với $I \subseteq J$ | @sec:kext-processes |
| $\mathcal{E}^{\otimes T}$ | σ-đại số tích trên $E^T$ | @sec:kext-processes |
| $\mu_X$ | phân phối của một quá trình trên $E^T$ | @sec:kext-processes |
| $\mu_J$ | phân phối hữu hạn chiều trên $E^J$, hoặc một phần tử của một họ xạ ảnh | @sec:kext-processes |
| $\nu_{t_1 \ldots t_k}$ | một phân phối trên $E^k$ ứng với danh sách $t_1, \ldots, t_k$ gồm các thời điểm phân biệt | @sec:kext-projective |
| $K$, $K_J$ | một hàm hiệp phương sai, với $K_J$ là ma trận của nó trên $J$ | @sec:kext-projective |
| $S$ | một không gian trạng thái Ba Lan | @sec:kext-extension |
| $\mathcal{A}$, $\mu_0$ | đại số các trụ đo được và hàm trên nó | @sec:kext-extension |
| $X_t$ | quá trình chính tắc, $X_t(\omega) = \omega(t)$ | @sec:kext-canonical |
| $T_0$ | một tập đếm được các tọa độ mà một biến cố phụ thuộc vào | @sec:kext-countable |
| $P_n$ | hạch của bước $n$, từ $E^{n+1}$ đến $E$ | @sec:kext-ionescu |
| $\lambda_n$ | phân phối của $n + 1$ số hạng đầu tiên của một dãy | @sec:kext-ionescu |
| $\mathcal{E}_X$ | σ-đại số hoán đổi được của một dãy | @sec:kext-uses |
| $\Lambda_\omega$ | phân phối ngẫu nhiên của định lý de Finetti | @sec:kext-uses |
