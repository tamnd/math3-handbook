---
title: Tóm tắt
source: content/N5-complex-analysis/08-harmonic/summary.md
source_hash: "7c93f9a7"
translator: agent
reviewed_by: ""
---

- Phần thực của một hàm chỉnh hình là hàm điều hòa. Trên một miền đơn liên mỗi hàm điều hòa là phần thực của một hàm chỉnh hình, nên nó có một liên hợp điều hòa (@thm:harm-real-part, @thm:harm-conjugate-exists).
- Một hàm điều hòa bằng trung bình các giá trị của nó trên mỗi đường tròn trong miền của nó (@thm:harm-mean-value). Vậy nó không có cực đại hay cực tiểu bên trong trừ khi nó là hằng, và bài toán Dirichlet trên một miền bị chặn có nhiều nhất một nghiệm (@thm:harm-maximum, @cor:harm-uniqueness).
- Nhân Poisson $P_r(t) = \frac{1 - r^2}{1 - 2r \cos t + r^2}$ dương, có trung bình $1$ và tập trung tại $t = 0$ khi $r \to 1$ (@prop:harm-kernel-properties).
- Một hàm điều hòa trên một lân cận của đĩa đóng là tích phân Poisson của các giá trị biên của nó (@thm:harm-poisson-formula). Với mỗi $g$ liên tục, tích phân Poisson giải bài toán Dirichlet trong đĩa (@thm:harm-dirichlet-disc), và công thức Schwarz cho hàm chỉnh hình có phần thực $g$ (@prop:harm-schwarz-formula).
- @alg:harm-poisson tính tích phân Poisson bằng công thức hình thang, và @alg:harm-relax giải bài toán rời rạc bằng phương pháp giảm dư trên một lưới.
- Bất đẳng thức Harnack chặn một hàm điều hòa dương trên một đĩa bởi giá trị của nó tại tâm (@thm:harm-harnack). Nó cho định lý Liouville cho hàm điều hòa và nguyên lý Harnack cho các dãy tăng (@cor:harm-liouville, @thm:harm-harnack-principle).
- Một hàm liên tục có tính chất giá trị trung bình là hàm điều hòa (@thm:harm-mean-value-converse). Nhờ đó, một hàm điều hòa bằng $0$ trên một đoạn của trục thực, và một hàm chỉnh hình nhận giá trị thực ở đó, được thác triển qua đoạn đó bằng phép phản xạ (@thm:harm-schwarz-reflection).
- Các hàm điều hòa mô tả nhiệt ở trạng thái dừng, tĩnh điện học và dòng chảy lý tưởng. Một thế phức $\Phi$ cho vận tốc $\overline{\Phi'}$ (@def:harm-complex-potential), và bài toán Dirichlet trong nửa mặt phẳng có nhân Poisson $Q_y$ (@prop:harm-half-plane).
