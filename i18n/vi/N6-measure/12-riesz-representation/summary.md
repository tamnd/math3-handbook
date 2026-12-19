---
title: "Tóm tắt"
source: content/N6-measure/12-riesz-representation/summary.md
source_hash: "9a8fe7dd"
translator: agent
reviewed_by: ""
---

- $X$ là một không gian Hausdorff compact địa phương. Một độ đo Radon trên $X$ là một độ đo Borel hữu hạn trên các tập compact, chính quy ngoài trên mọi tập Borel và chính quy trong trên các tập mở (@def:rmk-radon).
- $C_c(X)$ là không gian các hàm liên tục có giá compact (@def:rmk-cc). Giữa một tập compact $K$ và một tập mở $U \supseteq K$ có một hàm $K \prec f \prec U$, và các phủ mở hữu hạn của $K$ có các phân hoạch đơn vị (@thm:rmk-urysohn-lch, @prop:rmk-partition-unity).
- Một phiếm hàm tuyến tính dương trên $C_c(X)$ nhận các giá trị không âm trên các hàm không âm (@def:rmk-positive-functional). Trên tập các hàm có giá nằm trong một tập compact cố định, nó bị chặn (@eq:rmk-bound).
- Mọi phiếm hàm tuyến tính dương là phép lấy tích phân theo đúng một độ đo Radon, với $\mu(U) = \sup \{\Lambda f : f \prec U\}$ và $\mu(K) = \inf \{\Lambda f : K \prec f\}$ (@thm:rmk-riesz, @eq:rmk-formulas). @alg:rmk-measure tìm độ đo của một khoảng từ các công thức này.
- Nếu mọi tập mở là $\sigma$-compact, như trong $\mathbb{R}^n$, thì mọi độ đo Borel hữu hạn trên các tập compact là một độ đo Radon và chính quy trong trên mọi tập Borel (@thm:rmk-regular). Với một độ đo Radon, $C_c(X)$ trù mật trong $L^p(\mu)$ với $1 \le p < \infty$ (@thm:rmk-cc-dense), và một hàm Borel trở thành liên tục sau khi thay đổi trên một tập có độ đo nhỏ (@prop:rmk-lusin).
- Các phiếm hàm tuyến tính bị chặn trên $C_0(X)$ là các tích phân theo các độ đo Radon có dấu, và $\lVert \Lambda \rVert = |\nu|(X)$ (@thm:rmk-dual). Các độ đo hữu hạn hội tụ yếu khi các tích phân của mọi hàm liên tục bị chặn hội tụ (@def:rmk-weak-convergence), như các tổng Riemann (@prop:rmk-riemann-sums).
- Một độ đo Haar trên một nhóm compact địa phương là một độ đo Radon bất biến qua phép tịnh tiến trái. Nó tồn tại và duy nhất sai khác một hằng số nhân (@thm:rmk-haar). Các ví dụ là $m_n$, độ dài cung trên $\mathbb{T}$, $dx/x$ trên $(0, \infty)$ và $|\det X|^{-n} \, dX$ trên $\mathrm{GL}_n(\mathbb{R})$ (@prop:rmk-haar-examples).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C_c(X)$ | không gian các hàm liên tục có giá compact trên $X$ | @sec:rmk-cc |
| $K \prec f$, $f \prec U$ | $f \in C_c(X)$, $0 \le f \le 1$, và $f = 1$ trên $K$, hoặc $\operatorname{supp} f \subseteq U$ | @sec:rmk-cc |
| $\Lambda$ | một phiếm hàm tuyến tính dương trên $C_c(X)$, hoặc một phiếm hàm tuyến tính bị chặn trên $C_0(X)$ | @sec:rmk-functionals |
| $\lVert f \rVert_X$ | chuẩn đều của $f$ trên $X$ | @sec:rmk-functionals |
| $C_0(X)$ | không gian các hàm liên tục trên $X$ triệt tiêu tại vô cùng | @sec:rmk-dual |
| $\mathbb{T}$ | nhóm đường tròn của các số phức có môđun 1 | @sec:rmk-haar |
| $\mathrm{GL}_n(\mathbb{R})$ | các ma trận thực khả nghịch cỡ $n$ nhân $n$, nhóm tuyến tính tổng quát | @sec:rmk-haar |
