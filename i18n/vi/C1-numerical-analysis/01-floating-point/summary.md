---
title: "Tóm tắt"
source: content/C1-numerical-analysis/01-floating-point/summary.md
source_hash: "298b2a92"
translator: agent
reviewed_by: ""
---

- Một hệ dấu phẩy động $F(\beta, p, e_{\min}, e_{\max})$ chứa các số chuẩn và các số dưới chuẩn (@def:flp-system). Độ chính xác kép IEEE có $\beta = 2$ và $p = 53$ (@ex:flp-ieee). Khoảng cách $\operatorname{ulp}(x)$ khoảng $\varepsilon_{\mathrm{mach}} \lvert x \rvert$, và $u = \frac{1}{2} \beta^{1 - p}$ (@def:flp-ulp, @def:flp-unit-roundoff).
- Trong miền chuẩn, $\operatorname{fl}(x) = x(1 + \delta)$ với $\lvert \delta \rvert \le u$ (@thm:flp-rounding), và mô hình chuẩn đòi hỏi điều tương tự ở mỗi phép toán (@def:flp-standard-model). Hiệu của hai số chênh nhau không quá một thừa số 2 là chính xác (@lem:flp-sterbenz).
- Phép cộng đệ quy, theo cặp và có bù có các sai số $\gamma_{n - 1}$, $\gamma_{\lceil \log_2 n \rceil}$ và $2u + O(nu^2)$ nhân với $\sum \lvert x_i \rvert$ (@thm:flp-recursive-sum, @prop:flp-pairwise, @thm:flp-kahan).
- Phép trừ phóng đại các sai số tương đối trước đó lên $(\lvert x \rvert + \lvert y \rvert)/\lvert x - y \rvert$ lần (@eq:flp-cancel); một công thức viết lại thường tránh được điều này (@prop:flp-quadratic-stable).
- Số điều kiện tương đối $\kappa_f(x) = \lvert x f'(x)/f(x) \rvert$ đo bài toán (@prop:flp-kappa-derivative), sai số ngược đo phương pháp (@def:flp-forward-backward), và sai số thuận xấp xỉ tích của chúng (@thm:flp-forward-backward).
- Lược đồ Horner ổn định ngược với $\gamma_{2n}$ (@thm:flp-horner-backward), và một cận sai số chạy cùng phép tính đi kèm giá trị (@alg:flp-horner-running).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{fl}(x)$ | số dấu phẩy động gần số thực $x$ nhất | @sec:flp-rounding |
| $u$ | đơn vị làm tròn, $\frac{1}{2} \beta^{1 - p}$; $2^{-53}$ trong độ chính xác kép | @sec:flp-numbers |
| $\operatorname{ulp}(x)$ | đơn vị ở vị trí cuối của $x$, khoảng cách cạnh $x$ | @sec:flp-numbers |
| $\gamma_{n}$ | hằng số $nu/(1 - nu)$ chặn tích của $n$ thừa số làm tròn | @sec:flp-rounding |
| $\kappa_{f}(x)$ | số điều kiện tương đối của $f$ tại $x$ | @sec:flp-conditioning |
