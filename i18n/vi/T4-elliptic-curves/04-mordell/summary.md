---
title: Tóm tắt
source: content/T4-elliptic-curves/04-mordell/summary.md
source_hash: "202e2311"
translator: agent
reviewed_by: ""
---

- Định lý Mordell: $E(\mathbb{Q}) \cong \mathbb{Z}^r \times E(\mathbb{Q})_{\mathrm{tors}}$ (@thm:mord-mordell, @def:mord-rank).
- Chỉ có hữu hạn số hữu tỉ có độ cao bị chặn, và độ cao ngây thơ của một điểm là $h(x)$ (@prop:mord-finite-height, @def:mord-naive-height).
- Ba tính chất của độ cao và một nhóm $\Gamma/2\Gamma$ hữu hạn làm cho $\Gamma$ hữu hạn sinh (@thm:mord-descent). Độ cao ngây thơ có các tính chất đó, nhờ kết thức của $\Phi$ và $\Psi$ (@thm:mord-height-lemmas).
- Trên $y^2 = x^3 + ax^2 + bx$, đẳng giống bậc 2 hợp với đẳng giống đối ngẫu của nó cho phép nhân với 2 (@prop:mord-two-isogeny). Ánh xạ $\alpha$ nhận giá trị trong các ước của $b$, và $2^r = |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|/4$ (@prop:mord-alpha-image, @thm:mord-weak, @prop:mord-index-formula).
- Trường hợp tổng quát chuyển sang trường phân rã (@lem:mord-kernel), và định lý Weil phủ các trường số (@thm:mord-weil).
- Độ cao chính tắc $\lim h(2^nP)/4^n$ là một dạng toàn phương triệt tiêu đúng trên phần xoắn, bằng $0.0511114$ tại $(0, 0)$ trên $y^2 + y = x^3 - x$ (@prop:mord-canonical-quadratic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r$ | hạng của nhóm $E(\mathbb{Q})$ của một đường cong eliptic trên $\mathbb{Q}$ | @sec:mord-statement |
| $H(x)$ | độ cao $\max(\lvert p \rvert, \lvert q \rvert)$ của một số hữu tỉ $p/q$ ở dạng tối giản | @sec:mord-heights |
| $h(x)$ | độ cao lôgarit $\log H(x)$ của một số hữu tỉ, và độ cao ngây thơ $h(x(P))$ của một điểm | @sec:mord-heights |
| $T$ | điểm $(0, 0)$ cấp 2 trên $y^2 = x^3 + ax^2 + bx$ | @sec:mord-weak |
| $\bar{E}$ | đường cong $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ đi cặp với $y^2 = x^3 + ax^2 + bx$ qua đẳng giống bậc 2 | @sec:mord-weak |
| $\phi$ | đẳng giống bậc 2 từ $y^2 = x^3 + ax^2 + bx$ tới $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ | @sec:mord-weak |
| $\psi$ | đẳng giống bậc 2 theo chiều ngược lại, từ $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ về $y^2 = x^3 + ax^2 + bx$ | @sec:mord-weak |
| $\alpha(P)$ | ánh xạ từ $E(\mathbb{Q})$ tới $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ gửi một điểm tới lớp của tọa độ $x$ của nó | @sec:mord-weak |
| $\hat{h}(P)$ | độ cao chính tắc của một điểm $P$, giới hạn của $h(2^n P)/4^n$ | @sec:mord-canonical |
