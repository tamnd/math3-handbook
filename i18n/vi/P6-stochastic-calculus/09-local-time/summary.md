---
title: Tóm tắt
source: content/P6-stochastic-calculus/09-local-time/summary.md
source_hash: "12953984"
translator: agent
reviewed_by: ""
---

- Thời gian mà $B$ ở trong $(-\varepsilon, \varepsilon)$, chia cho $2\varepsilon$, ước lượng thời gian địa phương tại $0$ (@eq:ltim-band). Trên một quỹ đạo với hạt giống $2110$, các ước lượng là $1.0691$, $0.7680$ và $0.7591$ với $\varepsilon = 0.1$, $0.03$, $0.01$, so với $0.7582$ từ công thức Tanaka (@ex:ltim-one-path).
- Với một semimartingale liên tục, $\lvert X_t - a \rvert = \lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s + L^a_t$, trong đó $L^a$ liên tục, tăng và chỉ tăng trên $\{X = a\}$ (@thm:ltim-tanaka, @def:ltim-local-time). Với $B$ xuất phát từ $0$, $\mathbb{E} L^0_1 = \sqrt{2/\pi} = 0.7979$ (@eq:ltim-mean).
- Có thể chọn các thời gian địa phương đo được theo mức (@lem:ltim-measurable). Với $f$ là hiệu của hai hàm lồi, $f(X_t) = f(X_0) + \int_0^t f'_-(X_s) \, dX_s + \frac12 \int L^a_t \, \mu(da)$ (@thm:ltim-ito-tanaka).
- Theo công thức thời gian lưu trú $\int_0^t g(X_s) \, d\langle X \rangle_s = \int g(a) L^a_t \, da$, hàm $a \mapsto L^a_t$ là mật độ của thời gian ở tại các mức (@thm:ltim-occupation).
- Với chuyển động Brown, $(a, t) \mapsto L^a_t$ có một phiên bản liên tục, liên tục Hölder theo $a$ với mọi bậc nhỏ hơn $\frac12$, và các ước lượng bằng dải hội tụ tại mọi mức và mọi thời điểm (@thm:ltim-trotter).
- Bổ đề phản xạ Skorokhod cho cặp duy nhất $z = y + l \ge 0$ với $l(t) = \max(0, \sup_{s \le t} (-y(s)))$ (@lem:ltim-skorokhod). Nhờ đó, $(\lvert B \rvert, L^0)$ có cùng phân phối với $(S - B, S)$, và $\mathbb{P}(L^0_1 > 1) = 0.3173$ (@thm:ltim-levy, @ex:ltim-levy-probability).
- Với một nghiệm của phương trình Tanaka, $B = \lvert X \rvert - L^0(X)$ là một hàm của $\lvert X \rvert$, và không nghiệm nào thích nghi với bộ lọc đầy đủ hóa của $B$ (@thm:ltim-no-strong).
- Tại thời điểm chạm $T_1$, $a \mapsto L^{1-a}_{T_1}$ là một quá trình Bessel bình phương có số chiều $2$, và $L^a_{T_1}$ có phân phối mũ với trung bình $2(1 - a)$ (@thm:ltim-ray-knight). Mô phỏng bằng bước ngẫu nhiên với hạt giống $96$ cho trung bình $0.9945$ tại $a = 0.5$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L^a_t$ | thời gian địa phương của $X$ tại mức $a$ cho đến thời điểm $t$ | @sec:ltim-tanaka |
| $L^{\varepsilon}_t$ | thời gian ở trong $(-\varepsilon, \varepsilon)$ cho đến $t$, chia cho $2\varepsilon$ | @sec:ltim-opening |
| $\operatorname{sgn}(x)$ | dấu của $x$, với $\operatorname{sgn}(0) = -1$ | @sec:ltim-tanaka |
| $f'_-$ | đạo hàm trái của $f$ | @sec:ltim-ito-tanaka |
| $\mu$ | đạo hàm bậc hai $f''$ của một hàm lồi $f$, là một độ đo trên $\mathbb{R}$ | @sec:ltim-ito-tanaka |
| $p_t(a)$ | mật độ $(2\pi t)^{-1/2} e^{-a^2/(2t)}$ của $B_t$ | @sec:ltim-tanaka |
| $S_t$ | cực đại tích lũy $\max_{s \le t} B_s$ | @sec:ltim-levy |
| $T_1$ | thời điểm $B$ đạt tới $1$ lần đầu | @sec:ltim-ray-knight |
