---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/06-finite-perimeter/summary.md
source_hash: "25576b73"
translator: agent
reviewed_by: ""
---

- Biến phân $|Du|(U)$ là một cận trên đúng trên các trường vectơ (@def:fper-bv). Nó là biến phân toàn phần của một độ đo vectơ $Du$ (@prop:fper-derivative). Chu vi của $E$ là biến phân của $1_E$ (@def:fper-perimeter), và với một biên Lipschitz, nó là diện tích (@prop:fper-lipschitz).
- Chu vi là nửa liên tục dưới (@prop:fper-semicontinuous). Một giới hạn có thể mất chu vi, như các tập điểm ảnh, nhưng nó không thể được thêm chút nào.
- Các hàm trơn xấp xỉ một hàm BV với sự hội tụ của các biến phân (@thm:fper-approximation). Các tập nằm trong một hình cầu và có các chu vi bị chặn thì có một dãy con hội tụ (@thm:fper-compactness).
- Biến phân của $u$ là tích phân của các chu vi của các tập trên mức của nó (@thm:fper-coarea). Vậy các tập trơn xấp xỉ mỗi tập có độ đo và chu vi hữu hạn (@cor:fper-smooth-sets).
- Với $n \ge 2$, phần nhỏ hơn của một hình cầu có độ đo không quá $(C(n) P(E; B))^{n/(n-1)}$ (@thm:fper-relative).
- Tại một điểm của biên rút gọn, cả hai phía có mật độ dương (@lem:fper-density), và các ảnh phóng to tiến đến một nửa không gian. Biên rút gọn là khả trường, và $|D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E$ (@thm:fper-degiorgi).
- Biên rút gọn, tập các điểm mật độ $\frac12$ và biên cốt yếu là như nhau, sai khác một tập có độ đo không đối với $\mathcal{H}^{n-1}$ (@thm:fper-federer). Điều này cho công thức Gauss-Green (@cor:fper-gauss-green).
- Các chu vi của hợp và giao có tổng không quá $P(E) + P(F)$ (@prop:fper-union).
- Với dữ liệu cố định bên ngoài một tập mở bị chặn, có một tập có chu vi nhỏ nhất (@thm:fper-plateau). Trên một lưới, đó là một lát cắt cực tiểu (@alg:fper-min-cut).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Du$ | đạo hàm của một hàm $u$ có biến phân bị chặn, một độ đo vectơ | @sec:fper-definition |
| $\lvert Du \rvert(V)$ | biến phân của $u$ trong tập mở $V$ | @sec:fper-definition |
| $P(E; U)$ | chu vi của một tập $E$ trong tập mở $U$, và $P(E)$ với $U = \mathbb{R}^n$ | @sec:fper-definition |
| $\nu_E$ | pháp tuyến ngoài của một tập $E$ | @sec:fper-reduced |
| $\partial^*E$ | biên rút gọn của một tập $E$ | @sec:fper-reduced |
| $E^{(t)}$ | tập các điểm mật độ $t$ của một tập $E$ | @sec:fper-gauss-green |
| $\partial^eE$ | biên cốt yếu của một tập $E$ | @sec:fper-gauss-green |
