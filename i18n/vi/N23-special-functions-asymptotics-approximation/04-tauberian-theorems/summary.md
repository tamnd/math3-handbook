---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/summary.md
source_hash: "4e9ed373"
translator: agent
reviewed_by: ""
---

- Đối với một chuỗi lũy thừa $f(x) = \sum a_n x^n$, hiệu của $s_N$ và $f(1 - \frac1N)$ có giá trị tuyệt đối không vượt quá $\frac1N \sum_{n \le N} n |a_n| + \sup_{n > N} n |a_n|$. Nếu $n a_n \to 0$ và $f(x) \to s$ thì $\sum a_n = s$ (@thm:taub-tauber-first). Nếu $f(x) \to s$ thì $\sum a_n = s$ khi và chỉ khi $\frac1n \sum_{k \le n} k a_k \to 0$ (@thm:taub-tauber-second).
- Nếu $d_n \ge 0$ và $(1 - x) \sum d_n x^n \to A$ thì $\frac1N \sum_{n \le N} d_n \to A$ (@thm:taub-karamata). Chứng minh kẹp một hàm có một bước nhảy giữa hai đa thức.
- Nếu các $a_n$ thực, $n a_n \ge -C$ và $f(x) \to s$ khi $x \to 1-$ thì $\sum a_n = s$ (@thm:taub-hardy-littlewood). Với các số hạng phức, điều kiện là $n |a_n| \le C$ (@cor:taub-littlewood).
- Nếu $\hat g$ bằng 0 ở ngoài $[-A, A]$ và $\hat k$ không có không điểm nào trên $[-A, A]$ thì $g = k * u$ với $u \in L^1(\mathbb{R})$ (@lem:taub-division).
- Giả sử $\hat k$ không có không điểm và $h$ bị chặn. Nếu $k * h \to c \, \hat k(0)$ tại vô cực thì $g * h \to c \, \hat g(0)$ với mỗi $g \in L^1(\mathbb{R})$ (@thm:taub-wiener). Khẳng định tương tự đúng cho một họ nhân mà các biến đổi không có không điểm chung (@cor:taub-wiener-family). Các tổ hợp tuyến tính của các tịnh tiến của $k$ trù mật trong $L^1(\mathbb{R})$ khi và chỉ khi $\hat k$ không có không điểm (@thm:taub-closure).
- Nếu hơn nữa $h$ giảm chậm thì $h(x) \to c$ (@thm:taub-pitt).
- Nhân của các trung bình Abel có biến đổi $\Gamma(1 + 2\pi i \xi)$, và biến đổi này không có không điểm (@prop:taub-abel-kernel). Vì vậy định lý Pitt lại cho định lý Littlewood.
- Trung bình của $\psi(x)/x$ với nhân $K$ có một giới hạn, nhờ độ lớn của $\ln \lfloor x \rfloor !$ (@lem:taub-ingham). Biến đổi của $K$ chứa thừa số $\zeta(1 + 2\pi i \xi)$, và biến đổi này không có không điểm (@lem:taub-kernel-transform). Từ đó ta có $\psi(x) \sim x$ và $\pi(x) \sim \frac{x}{\ln x}$ (@thm:taub-prime-number).
- Nếu $a_n \ge 0$ và $\sum a_n n^{-s} - \frac{c}{s - 1}$ liên tục đến tận đường thẳng $\operatorname{Re} s = 1$ thì $\frac1x \sum_{n \le x} a_n \to c$ (@cor:taub-ikehara-dirichlet). Đây là một dạng của định lý Wiener-Ikehara (@thm:taub-wiener-ikehara).
- Các định lý này cho giới hạn và không cho tốc độ. Từ $\psi(x) \sim x$ suy ra $\sum_{n \le x} \mu(n) = o(x)$ (@prop:taub-mobius).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s_n$, $s(t)$ | tổng riêng của $\sum a_n$ đến chỉ số $n$, hoặc theo mọi $n \le t$ | @sec:taub-opening |
| $k * h$ | tích chập $\int_{\mathbb{R}} k(x - u) h(u) \, du$, một trung bình của $h$ | @sec:taub-opening |
| $w_n$ | tổng $\sum_{k=1}^{n} k a_k$ | @sec:taub-tauber |
| $F_\lambda$ | nhân Fejér trên đường thẳng, có biến đổi là một tam giác | @sec:taub-division |
| $V_r$, $V_{r, \xi_0}$ | nhân $2F_{2r} - F_r$ có biến đổi là một hình thang, và nhân có hình thang dời đến $\xi_0$ | @sec:taub-division |
| $\Lambda(n)$ | $\ln p$ với một lũy thừa $n = p^j$, $j \ge 1$, của một số nguyên tố $p$, và 0 trong các trường hợp khác | @sec:taub-prime |
| $\psi(x)$ | tổng của $\Lambda(n)$ theo $n \le x$ | @sec:taub-prime |
| $\pi(x)$ | số các số nguyên tố không vượt quá $x$ | @sec:taub-prime |
| $T(x)$ | $\ln \lfloor x \rfloor !$ | @sec:taub-prime |
| $K$ | nhân $2k(v) - k(v - 1) - k(v - \sqrt2)$ với $k(v) = e^{-v} \lfloor e^v \rfloor$ khi $v \ge 0$ | @sec:taub-prime |
| $\mu(n)$, $M(x)$ | hàm Möbius và tổng của hàm này theo $n \le x$ | @sec:taub-remainder |
