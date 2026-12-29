---
title: Tóm tắt
source: content/P6-stochastic-calculus/12-feynman-kac/summary.md
source_hash: "ffb9261e"
translator: agent
reviewed_by: ""
---

- Thời gian $A_1$ mà một quỹ đạo Brown ở phía trên $0$ trong $[0, 1]$ có luật arcsin $\mathbb{P}(A_1 \le a) = \frac2\pi \arcsin \sqrt a$, nên $\mathbb{P}(A_1 \le 0.1) = 0.2048$ (@eq:fkac-arcsine). Với hạt giống $121$, $10000$ quỹ đạo cho $0.2083$ (@ex:fkac-arcsine-fraction).
- Một khuếch tán Itô có toán tử sinh $\mathcal{L} f = b \cdot \nabla f + \frac12 \operatorname{tr}(a \nabla^2 f)$, và công thức Dynkin đúng với nó, kể cả khi hàm phụ thuộc vào thời gian (@def:fkac-generator, @thm:fkac-dynkin).
- Ta có $\partial_t P_t f = P_t \mathcal{L} f$ với $f \in C^2_c$, và một nghiệm bị chặn của $\partial_t u = \mathcal{L} u$ với $u(0) = f$ là $u(t, x) = \mathbb{E}_x f(X_t)$ (@prop:fkac-backward-derivative, @thm:fkac-backward).
- Một nghiệm có độ tăng đa thức của $\partial_t u = \mathcal{L} u - V u$, $u(0) = f$, là $u(t, x) = \mathbb{E}_x[e^{-\int_0^t V(X_s) \, ds} f(X_t)]$ (@thm:fkac-feynman-kac). Với $X = B$ và $V, f \in C^2_b$, trung bình này là nghiệm của phương trình (@thm:fkac-existence), và một số hạng nguồn thêm vào một tích phân (@cor:fkac-source). Với $V(x) = x^2$, ta có $\mathbb{E} \, e^{-\int_0^1 B_s^2 \, ds} = (\cosh \sqrt 2)^{-1/2} = 0.6776$ (@eq:fkac-quadratic).
- Phép biến đổi của Kac $\int_0^\infty e^{-\alpha t} \, \mathbb{E} \, e^{-\lambda A_t} \, dt = 1/\sqrt{\alpha(\alpha + \lambda)}$ cho luật arcsin một lần thứ hai (@prop:fkac-kac-transform, @thm:fkac-arcsine).
- Với một quá trình khuếch tán eliptic đều trong một miền bị chặn, thời điểm thoát có trung bình hữu hạn, và một nghiệm của $\mathcal{L} u = -g$, $u = f$ trên $\partial D$, là $u(x) = \mathbb{E}_x[f(X_\tau) + \int_0^\tau g(X_s) \, ds]$ (@prop:fkac-exit-finite, @thm:fkac-dirichlet). Với hình cầu, ta có $\mathbb{E}_x \tau = (R^2 - \lvert x \rvert^2)/d$ (@prop:fkac-ball-exit), và trên $(-1, 1)$, ta có $\mathbb{E}_0 e^{-\tau} = 0.4591$ (@ex:fkac-exit-laplace).
- Nửa nhóm của một khuếch tán Itô là một nửa nhóm Feller có toán tử sinh là $\mathcal{L}$ trên $C^2_c$ (@prop:fkac-feller, @prop:fkac-generator-agrees). Một mật độ chuyển tiếp trơn là nghiệm của phương trình tiến $\partial_t p = \mathcal{L}^* p$ (@thm:fkac-forward). Với $dX = -X \, dt + dB$ xuất phát từ $1$, phân phối tại $t = 1$ là phân phối chuẩn với trung bình $0.3679$ và phương sai $0.4323$ (@ex:fkac-ou-density).
- Phân phối Gibbs $e^{-U}/Z$ là bất biến đối với phương trình Langevin $dX = -\nabla U(X) \, dt + \sqrt 2 \, dB$ nếu $U \in C^3$ có các đạo hàm cấp hai và cấp ba bị chặn (@prop:fkac-gibbs). Với $U = x^2/2$, ta có $P_t \mathrm{He}_n = e^{-nt} \mathrm{He}_n$ (@eq:fkac-hermite).
- Một quá trình khuếch tán chạy ngược thời gian lại là một quá trình khuếch tán. Với $a$ hằng, độ trôi của nó tại thời điểm $s$ là $-b + a \nabla \log p_{T - s}$, trong đó hàm điểm $\nabla \log p_{T - s}$ là gradient theo $x$ của lôgarit mật độ tại thời điểm $T - s$ (@thm:fkac-time-reversal).
- Với $V$ liên tục và bị chặn, $(e^{t\Delta/(2n)} e^{-tV/n})^n f$ là một trung bình trên các giá trị của $B$ tại các thời điểm $kt/n$, và nó dần tới công thức Feynman-Kac (@prop:fkac-product).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_t$ | thời gian $\int_0^t \mathbf{1}\{B_s > 0\} \, ds$ ở phía trên $0$ cho đến $t$ | @sec:fkac-opening |
| $\mathbb{E}_x$, $\mathbb{P}_x$ | trung bình và phân phối của quá trình khuếch tán xuất phát từ $x$ | @sec:fkac-generator |
| $a$ | ma trận khuếch tán $\sigma \sigma^T$ | @sec:fkac-generator |
| $\mathcal{L}$ | toán tử sinh $b \cdot \nabla + \frac12 \operatorname{tr}(a \nabla^2)$ | @sec:fkac-generator |
| $P_t$ | nửa nhóm $P_t f(x) = \mathbb{E}_x f(X_t)$ | @sec:fkac-backward |
| $V$ | thế của trọng số $Z_s$ | @sec:fkac-feynman-kac |
| $Z_s$ | trọng số $\exp(-\int_0^s V(X_r) \, dr)$ | @sec:fkac-feynman-kac |
| $\tau_D$ | thời điểm thoát khỏi $D$ | @sec:fkac-dirichlet |
| $C_0$ | các hàm liên tục trên $\mathbb{R}^d$ dần tới $0$ ở vô cực | @sec:fkac-semigroups |
| $A$, $D(A)$ | toán tử sinh của một nửa nhóm Feller và miền xác định của nó | @sec:fkac-semigroups |
| $p(t, x, y)$ | mật độ chuyển tiếp | @sec:fkac-semigroups |
| $\mathcal{L}^*$ | toán tử liên hợp $-\nabla \cdot (b \, \cdot) + \frac12 \sum_{i, j} \partial_{ij}(a_{ij} \, \cdot)$ | @sec:fkac-semigroups |
| $U$, $\pi$ | thế của một khuếch tán Langevin và phân phối Gibbs $e^{-U}/Z$ của nó | @sec:fkac-invariant |
| $\mathrm{He}_n$ | đa thức Hermite bậc $n$ | @sec:fkac-invariant |
