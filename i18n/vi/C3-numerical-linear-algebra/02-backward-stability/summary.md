---
title: Tóm tắt
source: content/C3-numerical-linear-algebra/02-backward-stability/summary.md
source_hash: "b596903d"
translator: agent
reviewed_by: ""
---

- Hai công thức cho phương sai trùng nhau trong số học chính xác lại khác nhau rất nhiều trong dấu phẩy động. Phép cập nhật Welford là ổn định, và số điều kiện $\kappa$ của dữ liệu cho biết bài toán khó đến mức nào (@prop:bks-welford, @alg:bks-variance, @eq:bks-variance-kappa).
- Mọi phép toán tuân theo $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta)$ với $\lvert \delta \rvert \le u$ khi không có tràn trên hay tràn dưới, trong độ chính xác kép, đơn, nửa và bfloat16, và FMA chỉ làm tròn một lần (@eq:bks-model, @alg:bks-half, @eq:bks-fma). Tích của các thừa số như vậy là $1 + \theta_n$ với $\lvert \theta_n \rvert \le \gamma_n$ (@eq:bks-gamma, @lem:bks-gamma-rules).
- Một tích trong theo mọi thứ tự có sai số không quá $\gamma_n \lvert x \rvert^{\mathsf T} \lvert y \rvert$, và theo cặp thì $\gamma_{\lceil \log_2 n \rceil + 1}$ (@prop:bks-dot-order). Một tích ma trận thỏa $\lvert C - \hat{C} \rvert \le \gamma_n \lvert A \rvert \, \lvert B \rvert$ (@thm:bks-matmul). Phương pháp Strassen chỉ có một cận theo chuẩn, cận này tăng theo độ sâu của phép đệ quy (@prop:bks-strassen).
- Ổn định thuận và ổn định hỗn hợp thuận ngược yếu hơn ổn định ngược (@def:bks-mixed-stable). Một sai số ngược $\varepsilon$ cho sai số thuận $\kappa \varepsilon$ tới bậc nhất (@thm:bks-forward-from-backward). Tích ngoài là ổn định hỗn hợp nhưng không ổn định ngược (@prop:bks-outer-product).
- Sai số ngược theo chuẩn của một nghiệm xấp xỉ là $\lVert r \rVert / (\lVert E \rVert \, \lVert y \rVert + \lVert f \rVert)$ (@def:bks-normwise-backward-error, @thm:bks-rigal-gaches). Sai số ngược theo thành phần là $\max_i \lvert r_i \rvert / (E \lvert y \rvert + f)_i$ (@def:bks-componentwise-backward-error, @thm:bks-oettli-prager). Cả hai tốn một phần dư (@alg:bks-backward-error).
- Phép thế có sai số ngược theo thành phần $\gamma_n$, nên sai số thuận tương đối của nó không quá $\gamma_n \operatorname{cond}(T, x)/(1 - \gamma_n \operatorname{cond}(T))$ khi $\gamma_n \operatorname{cond}(T) < 1$, và $\operatorname{cond}(T, x)$ có thể nhỏ khi $\kappa(T)$ rất lớn (@eq:bks-triangular-backward, @prop:bks-triangular-componentwise).
- Một cận sai số chạy cùng phép tính được tính cùng với kết quả (@def:bks-running-bound, @prop:bks-running-dot). Với các sai số làm tròn ngẫu nhiên, hằng số $n$ trở thành khoảng $\sqrt n$ (@prop:bks-probabilistic). Trong độ chính xác thấp, các tổng bị đình trệ với phép làm tròn đến số gần nhất, và làm tròn ngẫu nhiên loại bỏ độ lệch đó (@fig:bks-stochastic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta_n$ | mọi số với $\lvert \theta_n \rvert \le \gamma_n$ là một tích của $n$ thừa số $(1 + \delta_i)^{\pm 1}$ trừ đi 1 | @sec:bks-model |
| $\eta(y)$ | sai số ngược theo chuẩn $\eta_{A, b}(y)$ của một nghiệm xấp xỉ $y$ của $Ax = b$, và $\eta_{E, f}(y)$ với các dung sai $E$ và $f$ | @sec:bks-backward-error |
| $\omega(y)$ | sai số ngược theo thành phần $\omega_{\lvert A \rvert, \lvert b \rvert}(y)$ của một nghiệm xấp xỉ $y$, và $\omega_{E, f}(y)$ với các dung sai $E$ và $f$ | @sec:bks-backward-error |
