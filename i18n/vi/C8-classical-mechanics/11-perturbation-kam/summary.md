---
title: "Tóm tắt"
source: content/C8-classical-mechanics/11-perturbation-kam/summary.md
source_hash: "00e4d4b8"
translator: agent
reviewed_by: ""
---

- Gần một hệ khả tích các góc là nhanh và các tác dụng là chậm: $\varphi' = \nu(I) + O(\varepsilon)$ và $I' = O(\varepsilon)$ (@eq:kam-equations). Các chuỗi lũy thừa theo $\varepsilon$ với các tần số cố định có các số hạng trường kỳ tăng theo $t$.
- Phép trung bình hóa thay một dao động nhanh bằng trung bình của nó. Với một góc nhanh sai số nhiều nhất là $C\varepsilon$ cho đến thời điểm $T/\varepsilon$ (@thm:kam-averaging). Với nhiều góc đây chỉ là một nguyên lý, và nó thất bại tại các cộng hưởng (@def:kam-averaging-principle, @ex:kam-averaging-fails).
- Một con lắc có trụ rung nhanh chuyển động trong thế lấy trung bình $V$. Vị trí thẳng đứng là một cực tiểu của $V$ khi và chỉ khi $d^2\Omega^2 > 2g\ell$ (@prop:kam-kapitza).
- Nếu một tham số thay đổi chậm, thì tác dụng là một bất biến đoạn nhiệt (@def:kam-adiabatic-invariant, @prop:kam-adiabatic). Năng lượng thì không.
- Để loại bỏ $\varepsilon H_1$ ta giải phương trình đồng điều, với các mẫu số nhỏ $\langle z, \nu\rangle$ (@prop:kam-homological).
- Luôn có các mẫu số nhỏ (@prop:kam-dirichlet), nhưng với hầu hết mọi $\nu$ điều kiện Diophantus kiểm soát chúng (@def:kam-diophantine, @prop:kam-diophantine-measure).
- Một chuỗi Lindstedt sửa tần số ở mỗi bậc (@def:kam-lindstedt-series, @alg:kam-lindstedt). Dao động tử Duffing có $\nu \approx 1 + \frac38\varepsilon A^2$ (@prop:kam-lindstedt-duffing).
- Nếu $H_0$ không suy biến, thì với $\varepsilon$ nhỏ các xuyến có tần số Diophantus tồn tại, và phần còn lại có độ đo nhỏ (@def:kam-nondegenerate, @thm:kam-kam). Bài toán Kepler suy biến cần nhiều hơn.
- Rôto bị kích là một ánh xạ giữ nguyên diện tích (@def:kam-kicked-rotor, @prop:kam-section-area). Các đường tròn bất biến của nó là các bức tường, và chúng tồn tại với $K$ nhỏ (@thm:kam-twist).
- Gần một cộng hưởng hệ là một con lắc với độ rộng $4\sqrt{\varepsilon\lvert c/a\rvert}$ (@prop:kam-resonance-pendulum). Khi các lớp này chồng lấn, có thể có hỗn loạn trên quy mô lớn.
- Với $n = 2$ các xuyến chia đôi mặt năng lượng. Với $n \ge 3$ thì không, và khuếch tán Arnold có thể xảy ra.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H_0$, $H_1$ | phần khả tích của một hàm Hamilton, và nhiễu | @sec:kam-opening |
| $\varepsilon$ | tham số nhỏ | @sec:kam-opening |
| $\bar f$, $\bar g$ | trung bình của một hàm theo thời gian, và trên xuyến | @sec:kam-averaging |
| $V$ | thế lấy trung bình của con lắc bị rung | @sec:kam-averaging |
| $S$, $h_z$ | nghiệm của phương trình đồng điều, và một hệ số Fourier | @sec:kam-small-divisors |
| $\lvert z\rvert$ | $\lvert z_j\rvert$ lớn nhất của một vectơ nguyên | @sec:kam-small-divisors |
| $\gamma$, $\tau$ | các hằng số của điều kiện Diophantus | @sec:kam-small-divisors |
| $\nu_*$, $I_*$ | vectơ tần số của một xuyến, và tác dụng của nó | @sec:kam-theorem |
| $K$ | độ mạnh của cú kích của rôto | @sec:kam-standard-map |
| $\psi$, $J$ | góc chậm tại một cộng hưởng, và động lượng của nó | @sec:kam-resonances |
