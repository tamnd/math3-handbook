---
title: "Tóm tắt"
source: content/C8-classical-mechanics/10-liouville-arnold/summary.md
source_hash: "692b14f0"
translator: agent
reviewed_by: ""
---

- Một hệ có $n$ bậc tự do là một hệ khả tích Liouville nếu nó có $n$ tích phân đầu giao hoán Poisson độc lập bên ngoài một tập có độ đo không (@def:larn-involution, @def:larn-integrable).
- Trên một thành phần chính quy của một tập mức, $n$ trường Hamilton của các tích phân đầu giao hoán và sinh ra các không gian tiếp xúc (@prop:larn-commuting).
- Nếu thành phần này compact, các dòng cho một tác động bắc cầu của $\mathbb{R}^n$ với một nhóm con ổn định rời rạc $\Gamma$ (@prop:larn-action, @lem:larn-open-orbit, @lem:larn-stabilizer-discrete).
- Mỗi nhóm con rời rạc của $\mathbb{R}^n$ có một cơ sở (@prop:larn-discrete-subgroups). Vậy thành phần này là một xuyến, và chuyển động là $\varphi(t) = \varphi(0) + t\nu$ (@thm:larn-tori, @thm:larn-liouville-arnold).
- Nếu $\nu$ không cộng hưởng, mọi quỹ đạo đều trù mật, và các trung bình theo thời gian là các trung bình trên xuyến (@prop:larn-weyl). Nếu $\nu$ cộng hưởng, không quỹ đạo nào trù mật.
- Dạng $\omega$ bằng không trên các xuyến (@prop:larn-lagrangian). Vậy các tác dụng $I_j = \frac1{2\pi}\oint_{\gamma_j}p\,dq$ xác định tốt (@prop:larn-action-well-defined). Chúng là các tọa độ cắt ngang các xuyến (@lem:larn-actions-independent).
- Gần một thành phần chính quy compact có các tọa độ chính tắc $(\varphi, I)$ với $H = E(I)$ (@thm:larn-action-angle). Chúng không tồn tại tại các điểm cân bằng và các đường phân lưu.
- Với $n = 1$ chu kỳ là $T = 2\pi\,dI/dE$ (@cor:larn-period). Tác dụng của con lắc trên đường phân lưu của nó là $8/\pi$ (@prop:larn-pendulum).
- Một trường xuyên tâm có các tác dụng $I_\theta = M$ và $I_r$ (@prop:larn-central-frequencies). Với $-k/r$ các tần số bằng nhau, và mọi quỹ đạo bị chặn có $M \ne 0$ đều khép kín (@prop:larn-kepler-degenerate).
- Trong một hệ không suy biến các xuyến cộng hưởng trù mật, nhưng chúng có độ đo không (@prop:larn-resonant-dense).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F$, $f$ | các tích phân đầu $(F_1, \dots, F_n)$, và các giá trị của chúng | @sec:larn-level-sets |
| $M_f$, $\mathcal{T}$ | một tập mức chung, và một thành phần chính quy của nó | @sec:larn-level-sets |
| $g^\tau$, $\Theta$ | tác động của $\tau \in \mathbb{R}^n$, và ánh xạ quỹ đạo | @sec:larn-action |
| $\Gamma$, $v_j$ | nhóm con ổn định của một điểm, và một cơ sở của nó | @sec:larn-lattices |
| $T^n$, $\varphi$ | xuyến $(\mathbb{R}/2\pi\mathbb{Z})^n$, và các biến góc | @sec:larn-lattices |
| $\mathrm{GL}_n(\mathbb{Z})$ | các ma trận nguyên có nghịch đảo nguyên | @sec:larn-lattices |
| $\nu$, $\nu(I)$ | vectơ tần số, và ánh xạ tần số | @sec:larn-theorem |
| $\gamma_j$, $I_j$ | một đường cong kín cơ bản trên một xuyến, và tác dụng của nó | @sec:larn-actions |
| $E(I)$ | năng lượng như một hàm của các tác dụng | @sec:larn-angles |
| $\kappa$, $K(\kappa)$ | môđun, và tích phân eliptic đầy đủ | @sec:larn-examples |
| $T_r$, $\Delta\theta$ | chu kỳ của khoảng cách đến tâm, và độ tăng của góc trong chu kỳ đó | @sec:larn-examples |
