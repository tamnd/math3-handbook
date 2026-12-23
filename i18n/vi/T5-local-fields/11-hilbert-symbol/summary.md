---
title: "Tóm tắt"
source: content/T5-local-fields/11-hilbert-symbol/summary.md
source_hash: "e6e87153"
translator: agent
reviewed_by: ""
---

- Một dạng không suy biến có nghiệm tách ra được dạng hyperbolic $H$, và bản thân nó là dạng phổ dụng (@prop:lqfm-isotropic). Ta có thể giản ước một phần chung (@thm:lqfm-cancellation), và mỗi dạng là $H^m \perp Q_0$ với một phần không đẳng hướng $Q_0$ duy nhất (@thm:lqfm-decomposition).
- Trên một trường hữu hạn có số phần tử lẻ, hạng và biệt thức quyết định lớp, và mỗi dạng hạng $3$ đều có nghiệm (@prop:lqfm-finite). Khi đặc số thặng dư lẻ, hai dạng khả nghịch xét trên trường thặng dư quyết định xem một dạng có nghiệm hay không (@cor:lqfm-two-parts).
- Ký hiệu Hilbert $(a, b)$ bằng $1$ nếu $z^2 = ax^2 + by^2$ có một nghiệm không tầm thường, tức là $b$ là một chuẩn từ $K(\sqrt a)$ (@prop:lqfm-norm). Trên một trường địa phương, ký hiệu này nhân tính theo từng biến và không suy biến (@thm:lqfm-symbol), với các công thức ngắn gọn cho $q$ lẻ và cho $\mathbb{Q}_2$ (@thm:lqfm-formulas).
- Bất biến Hasse là tích của các ký hiệu $(a_i, a_j)$ với $i < j$. Nó chỉ phụ thuộc vào lớp của dạng (@thm:lqfm-hasse-invariant).
- Hạng, $d$ và $\varepsilon$ quyết định xem một dạng có nghiệm hay không (@thm:lqfm-isotropy). Từ hạng $5$ trở lên, luôn có một nghiệm. Cũng chính ba bất biến này quyết định lớp (@thm:lqfm-classification).
- Trên một trường địa phương, có đúng một đại số quaternion $D$ là đại số chia, và chuẩn của nó là dạng không đẳng hướng duy nhất hạng $4$ (@thm:lqfm-quaternion).
- Giả sử mọi hệ số của một dạng chéo có định giá $0$ hoặc $1$. Khi đó một nghiệm modulo $p^3$, hoặc modulo $2^5$ khi $p = 2$, với một tọa độ khả nghịch cho một nghiệm trong $\mathbb{Q}_p$ (@prop:lqfm-lifting).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle a_1, \dots, a_n \rangle$ | dạng chéo $a_1x_1^2 + \dots + a_nx_n^2$ | @sec:lqfm-forms |
| $d(Q)$ | biệt thức, một lớp trong $K^\times/K^{\times 2}$ | @sec:lqfm-forms |
| $Q \perp Q'$ | tổng trực giao | @sec:lqfm-forms |
| $H$ | dạng hyperbolic $xy$; dạng $H^m$ là tổng trực giao của $m$ bản sao | @sec:lqfm-forms |
| $(a, b)$ | ký hiệu Hilbert của $a, b \in K^\times$ | @sec:lqfm-symbol |
| $(a, b)_v$ | ký hiệu Hilbert trong $\mathbb{Q}_v$, với một số nguyên tố $v$ hoặc $v = \infty$ | @sec:lqfm-symbol |
| $N_a$ | nhóm các chuẩn từ $K(\sqrt a)$ | @sec:lqfm-symbol |
| $e(u)$ | lớp của $\frac{u - 1}2$ modulo $2$, với $u \in \mathbb{Z}_2^\times$ | @sec:lqfm-formulas |
| $o(u)$ | lớp của $\frac{u^2 - 1}8$ modulo $2$, với $u \in \mathbb{Z}_2^\times$ | @sec:lqfm-formulas |
| $\varepsilon(Q)$ | bất biến Hasse | @sec:lqfm-hasse |
| $\mathsf A_{a, b}$ | đại số quaternion với $i^2 = a$ và $j^2 = b$ | @sec:lqfm-quaternion |

## Khi nào một dạng có nghiệm?

| Hạng | Có nghiệm khi và chỉ khi | Biểu diễn $a$ khi và chỉ khi | Số các lớp |
| --- | --- | --- | --- |
| hạng $1$ | không bao giờ | $a = d$ | $N$ |
| hạng $2$ | $d = -1$ | $(a, -d) = \varepsilon$ | $2N - 1$ |
| hạng $3$ | $\varepsilon = (-1, -d)$ | $a \neq -d$ hoặc $\varepsilon = (-1, -d)$ | $2N$ |
| hạng $4$ | $d \neq 1$ hoặc $\varepsilon = (-1, -1)$ | luôn luôn | $2N$ |
| hạng $5$ trở lên | luôn luôn | luôn luôn | $2N$ |

Ở đây $N$ là số các lớp bình phương của $K$. Số này bằng $4$ nếu đặc số thặng dư lẻ, và bằng $2^{d + 2}$ đối với một mở rộng bậc $d$ của $\mathbb{Q}_2$.
