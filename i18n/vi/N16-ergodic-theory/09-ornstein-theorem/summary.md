---
title: "Tóm tắt"
source: content/N16-ergodic-theory/09-ornstein-theorem/summary.md
source_hash: "fdccecd3"
translator: agent
reviewed_by: ""
---

- Một đẳng cấu là một ánh xạ nhân tử có ánh xạ ngược đo được, sai khác các tập có độ đo không. Trên các không gian chuẩn, một ánh xạ giữa các đại số độ đo cho một ánh xạ giữa các điểm.
- Mã Meshalkin chuyển bit của mỗi ngoặc mở tới ngoặc bạn của nó. Nó là một đẳng cấu từ phép dịch của $(\frac14, \frac14, \frac14, \frac14)$ tới phép dịch của $(\frac12, \frac18, \frac18, \frac18, \frac18)$.
- Một dấu ngoặc không có ngoặc bạn trong phạm vi $n$ vị trí với xác suất $u_n$, vào khoảng $\sqrt{2/(\pi n)}$. Mỗi mã có cửa sổ $n$ khác mã Meshalkin với xác suất ít nhất là $\frac14 u_n$.
- Khoảng cách $\bar d$ là tỉ lệ nhỏ nhất của các vị trí khác nhau, lấy trên các phép nối. Với các ký hiệu độc lập, nó là khoảng cách biến phân toàn phần của các phân phối. Entropy liên tục đối với nó.
- Các phép nối của hai phép dịch tạo thành một không gian compact. Trên không gian đó, entropy là một hàm nửa liên tục trên.
- Sinai: một hệ ergodic khả nghịch có một phân hoạch hữu hạn với entropy ít nhất là $H(p)$ thì có phép dịch của $p$ làm nhân tử. Ornstein: phép dịch của $p$ và phép dịch của $q$ đẳng cấu khi và chỉ khi $H(p) = H(q)$. Cả hai suy ra từ một bổ đề được phát biểu không chứng minh và định lý Baire.
- Các phép dịch Bernoulli là các K-tự đẳng cấu, và các K-tự đẳng cấu là trộn. Các chiều ngược lại đều sai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\widehat{\mathcal{B}}$ | đại số độ đo: các tập, sai khác các tập có độ đo không | @sec:orn-isomorphism |
| $u_n$ | xác suất để một dấu ngoặc không có ngoặc bạn trong phạm vi $n$ vị trí | @sec:orn-meshalkin |
| $\bar d(\mu, \nu)$ | khoảng cách d-bar của hai độ đo bất biến | @sec:orn-codes |
| $d_n$ | tỉ lệ trung bình nhỏ nhất của các vị trí khác nhau, lấy trên các phép ghép cặp của hai khối có độ dài $n$ | @sec:orn-computing |
| $J(\mu, \nu)$ | tập các phép nối của hai độ đo | @sec:orn-joinings |
| $J_e(\mu, \nu)$ | tập các phép nối ergodic của hai độ đo | @sec:orn-joinings |
| $\lambda_\varphi$ | phép nối nằm trên đồ thị của $\varphi$ | @sec:orn-joinings |
| $\mathcal{K}$ | σ-đại số trong định nghĩa của K-tự đẳng cấu | @sec:orn-k |
| $\mathcal{P}(T)$ | đại số Pinsker | @sec:orn-k |
