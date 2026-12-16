---
title: Tóm tắt
source: content/F3-set-theory/05-ordinal-arithmetic/summary.md
source_hash: "ebf9b594"
translator: agent
reviewed_by: ""
---

- Tổng, tích và lũy thừa của các số thứ tự đến từ đệ quy siêu hạn trên đối số bên phải, với một cận trên nhỏ nhất tại các giới hạn (@def:oar-addition, @def:oar-multiplication, @def:oar-exponentiation).
- Như các kiểu thứ tự, $\alpha + \beta$ là $\alpha$ theo sau bởi $\beta$ (@prop:oar-add-type), $\alpha \cdot \beta$ là $\beta$ bản sao của $\alpha$ xếp liên tiếp (@prop:oar-mul-type), và $\alpha^\beta$ là tập các hàm $\beta \to \alpha$ có giá hữu hạn (@prop:oar-finite-support).
- Phép cộng và phép nhân có tính kết hợp, tăng ngặt và liên tục theo đối số bên phải, và giản ước được bên trái. Chúng không giao hoán: $1 + \omega = \omega \ne \omega + 1$ và $2 \cdot \omega = \omega \ne \omega \cdot 2$. Phép nhân phân phối với phép cộng ở bên trái, không phải ở bên phải (@prop:oar-add-laws, @prop:oar-mul-laws). Các lũy thừa thỏa $\alpha^{\beta + \gamma} = \alpha^\beta \cdot \alpha^\gamma$ và $(\alpha^\beta)^\gamma = \alpha^{\beta \cdot \gamma}$ (@prop:oar-exp-laws), và $2^\omega = \omega$.
- Một số thứ tự có thể bị trừ ở bên trái, và chia có dư: $\alpha = \beta \cdot q + r$ với $r < \beta$, theo đúng một cách (@thm:oar-division).
- Mỗi số thứ tự $\alpha > 0$ là $\omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k$ với $\beta_1 > \dots > \beta_k$ và các số tự nhiên $c_i > 0$, theo đúng một cách (@thm:oar-cantor-normal-form). Điều tương tự đúng trong mỗi cơ số $b \ge 2$.
- Bạn so sánh các dạng chuẩn theo từng số hạng (@prop:oar-normal-compare, @alg:oar-compare). Trong một tổng, các số hạng nhỏ hơn ở bên trái bị hấp thụ (@lem:oar-absorb, @alg:oar-add). Một tích đến từ số hạng dẫn đầu của thừa số bên trái (@lem:oar-normal-arith, @alg:oar-mul).
- Số epsilon nhỏ nhất, $\varepsilon$ nhỏ nhất với $\omega^\varepsilon = \varepsilon$, là $\varepsilon_0 = \sup \{\omega, \omega^\omega, \omega^{\omega^\omega}, \dots\}$ (@def:oar-epsilon-number, @prop:oar-epsilon-zero). Các số thứ tự dưới $\varepsilon_0$ là các cây hữu hạn của các dạng chuẩn.
- Mỗi dãy Goodstein đều đạt tới $0$, vì các số thứ tự của các số hạng của nó, đọc trong biểu diễn di truyền, giảm dần dưới $\varepsilon_0$ (@thm:oar-goodstein). Số học Peano không chứng minh được điều này.
- Trong Mathlib, `Ordinal.one_add_omega0`, `Ordinal.mul_omega0`, `Ordinal.opow_add_one`, `Ordinal.opow_limit`, `Ordinal.div_add_mod` và `Ordinal.CNF` phát biểu các sự kiện của chương này. Định lý Goodstein không có trong Mathlib.
