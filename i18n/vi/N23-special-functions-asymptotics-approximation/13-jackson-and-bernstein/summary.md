---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/summary.md
source_hash: "5e5ffd44"
translator: agent
reviewed_by: ""
---

- Các đa thức Bernstein thỏa mãn $\lVert B_n f - f \rVert \le \frac32 \omega(f, n^{-1/2})$ (@thm:jkbn-popoviciu). Đối với $f$ trơn, sai số xấp xỉ bằng $\frac{x(1-x)}{2n} f''(x)$ (@thm:jkbn-voronovskaya).
- Môđun bậc hai $\omega_2(f, \delta)$ nhiều nhất là $2 \omega(f, \delta)$. Lớp Zygmund được cho bởi $\omega_2(f, h) \le Ch$. Lớp này chứa các hàm Lipschitz, và cả những hàm không có đạo hàm tại điểm nào (@ex:jkbn-lacunary).
- Favard: ta có $E_n^*(f) \le \frac{\pi}{2(n+1)} \lVert f' \rVert$, và dấu bằng xảy ra đối với một sóng tam giác. Ta cũng có $E_n^*(f) \le \frac{\pi}{2(n+1)} E_n^*(f')$ (@thm:jkbn-favard).
- Jackson: ta có $E_n^*(f) \le 2 \omega(f, \frac{\pi}{2(n+1)})$, và cùng cận đó đúng cho $E_n(f)$ trên $[-1, 1]$ (@thm:jkbn-jackson, @cor:jkbn-jackson-interval). Với $r$ đạo hàm, tốc độ là $n^{-r}$ (@thm:jkbn-smooth, @thm:jkbn-smooth-interval).
- M. Riesz: đạo hàm $T'(t)$ là một tổng của $2n$ giá trị của $T$ với các trọng số có tổng các giá trị tuyệt đối bằng $n$ (@thm:jkbn-riesz). Vậy $\lVert T' \rVert \le n \lVert T \rVert$ (@thm:jkbn-bernstein).
- Trên $[-1, 1]$, ta có $|p'(x)| \le \frac{n}{\sqrt{1 - x^2}} \lVert p \rVert$ ở bên trong, và $\lVert p' \rVert \le n^2 \lVert p \rVert$ cho đến tận hai đầu (@cor:jkbn-bernstein-interval, @thm:jkbn-markov).
- Với $0 < \alpha < 1$, ta có $E_n^*(f) = O(n^{-\alpha})$ khi và chỉ khi $f$ liên tục Hölder với số mũ $\alpha$. Với $\alpha = 1$, điều kiện là $f$ thuộc lớp Zygmund (@thm:jkbn-inverse). Các đạo hàm làm số mũ dời đi một lượng bằng số đạo hàm (@cor:jkbn-inverse-smooth).
- Trên một đoạn, tốc độ ứng với $f(\cos \theta)$ (@ex:jkbn-square-root).
- Sai số $E_n(f)$ giảm như $\rho^{-n}$ khi và chỉ khi $f$ chỉnh hình bên trong elip ứng với $\rho$, sai khác một thay đổi nhỏ tùy ý của $\rho$ (@thm:jkbn-analytic, @thm:jkbn-analytic-converse).
- Các trung bình Fejér có sai số $o(\frac1n)$ chỉ đối với các hằng số (@prop:jkbn-saturation). Các sai số tốt nhất có thể giảm chậm tùy ý (@thm:jkbn-lethargy).
- Ta có $\frac{1}{4\pi(n+1)} \le E_n(|x|) \le \frac{\pi}{2(n+1)}$ (@prop:jkbn-absolute). Các tích $n E_n(|x|)$ tiến tới hằng số Bernstein $\beta = 0.28017$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B_n f$, $b_{n,k}$ | đa thức Bernstein của $f$, và các trọng số của đa thức này | @sec:jkbn-opening |
| $\omega(f, \delta)$ | môđun liên tục | @sec:jkbn-opening |
| $\omega_2(f, \delta)$ | môđun liên tục bậc hai | @sec:jkbn-moduli |
| $f_h$ | trung bình Steklov của $f$ trên độ dài $h$; trung bình của trung bình này là $f_{hh}$ | @sec:jkbn-moduli |
| $\mathcal{T}_n$ | các đa thức lượng giác thực bậc nhiều nhất là $n$ | @sec:jkbn-jackson |
| $E_n^*(f)$, $E_n(f)$ | khoảng cách từ $f$ đến $\mathcal{T}_n$ trên đường tròn, và đến $\mathcal{P}_n$ trên $[-1, 1]$ | @sec:jkbn-jackson |
| $B$, $\tau$ | nhân $\frac{\pi - t}{2}$ trên $(0, 2\pi)$, và xấp xỉ của nhân này trong $\mathcal{T}_n$ | @sec:jkbn-jackson |
| $K_r$ | các hằng số tốt nhất của Favard, Akhiezer và Krein | @sec:jkbn-smooth |
| $t_k$, $w_k$ | các điểm và các trọng số trong công thức M. Riesz | @sec:jkbn-inequalities |
| $S_k$, $P_k$ | các xấp xỉ tốt nhất bậc $2^k$, và các hiệu của chúng | @sec:jkbn-inverse |
| $D_\rho$ | phần trong của elip có các tiêu điểm $\pm 1$ và các nửa trục $\frac12(\rho \pm \frac1\rho)$ | @sec:jkbn-analytic |
| $\sigma_n f$, $F_n$ | trung bình Fejér và nhân Fejér | @sec:jkbn-saturation |
| $\beta$ | hằng số Bernstein, giới hạn của $n E_n(\lvert x \rvert)$ | @sec:jkbn-absolute-value |
