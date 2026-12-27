---
title: "Tóm tắt"
source: content/N24-integral-equations/01-volterra-equations/summary.md
source_hash: "15fb34c6"
translator: agent
reviewed_by: ""
---

- Một phương trình Volterra loại hai là $u = g + Ku$ với $(Ku)(t) = \int_0^t k(t, s) u(s) \, ds$ (@def:volt-equation). Một bài toán giá trị ban đầu tuyến tính cấp hai là một phương trình như vậy (@prop:volt-from-ode).
- Với một nhân liên tục có $|k| \le M$, các nhân lặp thỏa mãn $|k_n(t, s)| \le M^n (t - s)^{n-1} / (n-1)!$. Tổng $r$ của chúng là nhân giải, và $u = g + Rg$ là nghiệm duy nhất trong $C[0, T]$ và trong $L^1(0, T)$ (@thm:volt-resolvent).
- Tính duy nhất có thể không còn trong lớp các hàm không khả tích (@pit:volt-not-integrable).
- Với một nhân $m(t, s)(t - s)^{\beta - 1}$ trong đó $0 < \beta < 1$, các kết luận ấy vẫn đúng, và $k_n$ liên tục nếu $n\beta \ge 1$ (@thm:volt-weak-resolvent). Với $m = \lambda/\Gamma(\beta)$ và $g = 1$, nghiệm là $E_\beta(\lambda t^\beta)$ (@prop:volt-mittag-leffler).
- Nếu $k \ge 0$ và $v \le g + Kv$, thì $v \le g + Rg$ (@thm:volt-comparison). Từ đó suy ra hai bất đẳng thức kiểu Grönwall (@cor:volt-gronwall) và một cận cho sự thay đổi của $u$ khi $g$ và $k$ thay đổi (@cor:volt-stability).
- Nếu $k$ và $\partial_1 k$ liên tục và $k(t, t) \ne 0$, thì $Ku = f$ có nghiệm trong $L^1(0, T)$ khi và chỉ khi $f$ liên tục tuyệt đối với $f(0) = 0$. Nghiệm là duy nhất, và cũng là nghiệm của một phương trình loại hai (@thm:volt-first-kind).
- Mỗi $a \in L^1_{\mathrm{loc}}$ có một nhân giải $r = a + a * r$ trong $L^1_{\mathrm{loc}}$. Nếu $e^{-ct} a(t)$ khả tích với một $c$ nào đó, thì $\hat r = \hat a / (1 - \hat a)$ khi $\operatorname{Re} z$ lớn (@prop:volt-convolution-resolvent).
- Với $a \in L^1(0, \infty)$, nhân giải thuộc $L^1(0, \infty)$ khi và chỉ khi $1 - \hat a$ không có không điểm nào trong nửa mặt phẳng đóng $\operatorname{Re} z \ge 0$ (@thm:volt-paley-wiener). Chứng minh dùng tất cả các đặc trưng của đại số $\mathbb{C}\delta \oplus L^1(0, \infty)$ (@lem:volt-characters). Khi đó dữ kiện bị chặn cho nghiệm bị chặn (@cor:volt-bounded).
- Với một tuổi thọ có mật độ $f$ và kỳ vọng $\mu < \infty$, mật độ đổi mới là $h = p + \int_0^t p$ với $p \in L^1$ và $\int_0^\infty p = \frac1\mu$. Vậy $\int_t^{t + \ell} h \to \frac\ell\mu$. Nếu $f$ bị chặn và tiến tới 0, thì $h(t) \to \frac1\mu$ (@thm:volt-renewal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Delta$ | tam giác gồm mọi $(t, s)$ với $0 \le s \le t \le T$ | @sec:volt-memory |
| $K$ | toán tử với nhân Volterra $k$, $(Ku)(t) = \int_0^t k(t, s) u(s) \, ds$ | @sec:volt-memory |
| $a \circ b$ | hợp thành của các nhân, $\int_s^t a(t, x) b(x, s) \, dx$ | @sec:volt-resolvent |
| $k_n$ | các nhân lặp, $k_1 = k$ và $k_{n+1} = k \circ k_n$ | @sec:volt-resolvent |
| $r$, $R$ | nhân giải $\sum k_n$, và toán tử của nó | @sec:volt-resolvent |
| $E_\beta(z)$ | hàm Mittag-Leffler, $\sum z^n / \Gamma(n\beta + 1)$ | @sec:volt-weak |
| $\partial_1 k$ | đạo hàm của $k(t, s)$ theo $t$ | @sec:volt-first-kind |
| $L^1_{\mathrm{loc}}$ | các hàm trên $(0, \infty)$ khả tích trên $(0, T)$ với mỗi $T$ | @sec:volt-convolution |
| $a * b$ | tích chập trên nửa đường thẳng, $\int_0^t a(t - s) b(s) \, ds$ | @sec:volt-convolution |
| $\hat a(z)$ | biến đổi Laplace, $\int_0^\infty e^{-zt} a(t) \, dt$ | @sec:volt-convolution |
| $\delta$ | phần tử đơn vị của đại số $\mathbb{C}\delta \oplus L^1(0, \infty)$ | @sec:volt-paley-wiener |
| $f$, $\mu$ | mật độ của một tuổi thọ và kỳ vọng của tuổi thọ đó | @sec:volt-renewal |
| $G(t)$ | xác suất $\int_t^\infty f(s) \, ds$ để tuổi thọ dài hơn $t$ | @sec:volt-renewal |
| $h$ | mật độ đổi mới, tức là nhân giải của $f$ | @sec:volt-renewal |
