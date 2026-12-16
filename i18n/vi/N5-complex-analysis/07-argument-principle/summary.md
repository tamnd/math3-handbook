---
title: Tóm tắt
source: content/N5-complex-analysis/07-argument-principle/summary.md
source_hash: "73ae60a9"
translator: agent
reviewed_by: ""
---

- Đạo hàm lôgarit $f'/f$ biến tích thành tổng (@def:argp-log-derivative, @eq:argp-log-rules). Tại một không điểm cấp $m$ nó có thặng dư $m$, và tại một cực điểm cấp $m$ có thặng dư $-m$ (@prop:argp-log-derivative-residues).
- Nguyên lý acgumen: nếu $\gamma$ chạy một lần quanh $D$, và $f$ phân hình không có không điểm hay cực điểm trên $\gamma^*$, thì $\frac{1}{2\pi i} \oint_\gamma f'/f \, dz$ là số không điểm trừ số cực điểm trong $D$. Nó là chỉ số của $f \circ \gamma$ đối với $0$ (@thm:argp-argument-principle, @eq:argp-winding).
- Định lý Rouché: nếu $|f - g| < |f|$ trên đường cong, thì $f$ và $g$ có cùng số không điểm bên trong (@thm:argp-rouche). Nó đếm các không điểm trong các đĩa và các hình vành khăn, và chứng tỏ rằng các nghiệm phụ thuộc liên tục vào các hệ số (@cor:argp-roots-continuous).
- Gần một không điểm cấp $m$ của $f - f(a)$, $f = f(a) + \varphi^m$ với $\varphi'(a) \ne 0$ (@thm:argp-local-form). Một hàm chỉnh hình khác hằng trên một miền là một ánh xạ mở (@thm:argp-open-mapping). Một hàm đơn diệp có $f' \ne 0$ và có hàm ngược chỉnh hình (@def:argp-univalent, @prop:argp-univalent-derivative, @thm:argp-inverse).
- Định lý Hurwitz: nếu $f_n \to f \not\equiv 0$ đều địa phương, các không điểm của $f_n$ tiến tới các không điểm của $f$ (@thm:argp-hurwitz). Giới hạn của các hàm đơn diệp là đơn diệp hoặc là hằng (@cor:argp-univalent-limits).
- Các tích phân của $z^p f'/f$ là các tổng lũy thừa của các không điểm, và các đẳng thức Newton cho đa thức có các không điểm này (@thm:argp-power-sums, @eq:argp-newton, @alg:argp-power-sums). Các độ biến thiên nhỏ của acgumen cộng lại thành số không điểm trong một đa giác (@alg:argp-count).
- Một đa thức thực là ổn định khi các không điểm của nó nằm trong nửa mặt phẳng trái. Độ biến thiên của acgumen của $p(iy)$ là $\pi (L - R)$ (@prop:argp-imaginary-axis). Tiêu chuẩn Routh và Hurwitz và tiêu chuẩn Nyquist quyết định tính ổn định (@thm:argp-routh-hurwitz, @thm:argp-nyquist).
