---
title: "Tóm tắt"
source: content/C13-monte-carlo-methods/06-general-state-chains/summary.md
source_hash: "274685d1"
translator: agent
reviewed_by: ""
---

- Một xích trên một không gian tổng quát được cho bởi một hạch Markov $P$. Một phân phối $\pi$ với $\pi P = \pi$ là bất biến, và một phân phối khả nghịch là bất biến (@prop:gssc-reversible-invariant). Xích AR(1) có phân phối bất biến $\mathcal{N}(0, 1)$ (@prop:gssc-ar1-invariant), nhưng nó không bao giờ quay lại một điểm.
- Một tập nhỏ $C$ thỏa mãn một điều kiện chặn dưới $P^m(x, \cdot) \ge \varepsilon \nu$ với $x \in C$ (@def:gssc-small-set). Các tập compact là tập nhỏ đối với AR(1) (@prop:gssc-ar1-small), và tập nhỏ tồn tại với mọi xích φ-tối giản trên một không gian sinh đếm được (@thm:gssc-small-sets-exist).
- Phép tách Nummelin thêm một đồng xu tại mỗi lần thăm $C$. Xích tách có nguyên tử $\alpha = C \times \{1\}$, tọa độ thứ nhất của nó là xích ban đầu, và sau mỗi lần thăm $\alpha$, nó bắt đầu lại từ $\check{\nu}$ (@thm:gssc-nummelin-split).
- Các thời điểm tái sinh cắt quỹ đạo thành các chu kỳ, i.i.d. kể từ sau chu kỳ đầu tiên (@prop:gssc-cycles-iid).
- Dưới (H1) đến (H3), số lần thăm trung bình trong một chu kỳ cho xác suất bất biến duy nhất, và xích là hồi quy Harris (@thm:gssc-invariant-from-cycles). Độ dài chu kỳ trung bình là $1/(\varepsilon \pi(C))$.
- Định lý ergodic cho xích Harris: các trung bình dọc quỹ đạo hội tụ tới $\pi(f)$ với mọi $f \in L^1(\pi)$ và mọi điểm xuất phát (@thm:gssc-ergodic-theorem). Một hàm độ trôi cho (H2) và (H3) (@lem:gssc-return-time, @prop:gssc-ar1-drift).
- Điều kiện Doeblin, một điều kiện chặn dưới trên toàn bộ không gian, cho $d_{TV}(\mu P^n, \pi) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$ bằng ghép cặp (@thm:gssc-doeblin). AR(1) không thỏa mãn điều kiện này.
- Chính các phân phối hội tụ với các xích Harris không tuần hoàn (@thm:gssc-orey, không chứng minh). Một xích tuần hoàn có các trung bình hội tụ nhưng các phân phối không hội tụ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau_A^+$ | thời điểm quay lại $\inf\{n \ge 1 : X_n \in A\}$ của một tập $A$ | @sec:gssc-kernels |
| $R$ | hạch phần dư $(P(x, \cdot) - \varepsilon \nu)/(1 - \varepsilon)$ trên một tập nhỏ | @sec:gssc-splitting |
| $\check{P}$ | hạch tách trên $E \times \{0, 1\}$ | @sec:gssc-splitting |
| $\check{X}_n$ | xích tách $(X_n, Y_n)$ | @sec:gssc-splitting |
| $\alpha$ | nguyên tử $C \times \{1\}$ của xích tách | @sec:gssc-splitting |
| $L_k$ | độ dài của chu kỳ thứ $k$ | @sec:gssc-regeneration |
| $d_{TV}(\mu, \mu')$ | khoảng cách biến phân toàn phần $\sup_B \lvert \mu(B) - \mu'(B) \rvert$ | @sec:gssc-doeblin |
