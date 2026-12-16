---
title: Tóm tắt
source: content/N5-complex-analysis/03-cauchy-theorem/summary.md
source_hash: "e216ddf5"
translator: agent
reviewed_by: ""
---

- Một đường cong trong mặt phẳng là một ánh xạ trơn từng khúc $z(t)$, với độ dài $\int |z'(t)| \, dt$ (@eq:cint-length).
- Tích phân chu tuyến $\int_\gamma f(z) \, dz = \int f(z(t)) z'(t) \, dt$ (@def:cint-contour-integral) là một cặp tích phân đường của N2.
- Trên một đường tròn, $\oint (z - c)^n \, dz$ bằng $2\pi i$ với $n = -1$ và bằng $0$ với mọi số nguyên $n$ khác (@prop:cint-circle-powers).
- Ước lượng theo độ dài $|\int_\gamma f| \le M L(\gamma)$ (@thm:cint-estimate) cho phép đưa giới hạn đều và chuỗi vào dưới dấu tích phân (@prop:cint-uniform-limit), và các hệ số của một chuỗi lũy thừa là các tích phân trên đường tròn (@eq:cint-coefficients).
- Công thức hình thang trên một đường tròn (@alg:cint-trapezoid) có sai số giảm theo cấp số nhân khi số điểm tăng (@eq:cint-trapezoid-error).
- Một nguyên hàm cho $\int_\gamma f = F(\text{cuối}) - F(\text{đầu})$ (@thm:cint-primitive-integral). Một hàm liên tục trên một miền có nguyên hàm khi và chỉ khi các tích phân của nó dọc các đường cong đóng triệt tiêu (@thm:cint-primitive-exists).
- Định lý Goursat (@thm:cint-goursat): tích phân của một hàm chỉnh hình dọc biên của một tam giác bằng $0$. Được phép có một điểm mà tại đó $f$ chỉ liên tục.
- Định lý Cauchy trên một miền hình sao (@thm:cint-cauchy-disc): một hàm chỉnh hình có nguyên hàm, và tích phân của nó dọc mỗi đường cong đóng bằng $0$.
- Chỉ số $n(\gamma, a) = \frac{1}{2\pi i} \oint \frac{dz}{z - a}$ (@def:cint-index) là số vòng quấn của N2. Nó là một số nguyên, là hằng trên các thành phần của $\mathbb{C} \setminus \gamma^*$ và bằng $0$ trên thành phần không bị chặn (@thm:cint-index-integer).
- Các đường cong đóng đồng luân cho cùng tích phân của một hàm chỉnh hình (@thm:cint-homotopy).
- Trên một miền đơn liên (@def:cint-simply-connected) mọi hàm chỉnh hình đều có nguyên hàm (@thm:cint-simply-connected), và mọi hàm chỉnh hình không có không điểm đều có lôgarit và căn (@cor:cint-log-simply-connected). Các miền hình sao là đơn liên, còn hình vành khăn thì không.
- Dạng tổng quát (@thm:cint-general): tích phân của một hàm chỉnh hình dọc một chu trình bằng $0$ khi chu trình có chỉ số $0$ đối với mỗi điểm nằm ngoài miền. Trên một hình vành khăn, các tích phân dọc hai đường tròn quanh tâm bằng nhau (@eq:cint-annulus).
