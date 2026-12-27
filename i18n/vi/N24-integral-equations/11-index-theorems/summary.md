---
title: "Tóm tắt"
source: content/N24-integral-equations/11-index-theorems/summary.md
source_hash: "d6fb84a7"
translator: agent
reviewed_by: ""
---

- Một toán tử $A$ giữa các không gian Banach là một toán tử Fredholm khi và chỉ khi nó có một nghịch đảo modulo các toán tử compact (@thm:gkrn-atkinson). Với một không gian Hilbert, điều này nói rằng lớp $[A]$ khả nghịch trong đại số Calkin. Chỉ số chỉ phụ thuộc vào lớp này, và nó không đổi dọc theo một đường gồm các toán tử Fredholm (@cor:gkrn-calkin).
- Theo @eq:gkrn-essential, phổ cốt yếu của $A$ là tập mọi $\lambda$ mà $A - \lambda$ không phải là một toán tử Fredholm.
- Nếu $a$ hoặc $b$ liên tục, thì $T(a) T(b) - T(ab)$ compact (@prop:gkrn-semicommutator). Không có toán tử compact $K$ nào che giấu được ký hiệu: $\lVert (T(a) + K)(z^n q) \rVert_2 \to \lVert aq \rVert_2$ (@lem:gkrn-translates).
- Đại số Toeplitz gồm các toán tử $T(a) + K$ với $a \in C(\mathbb{T})$ và $K$ compact. Modulo các toán tử compact, nó là $C(\mathbb{T})$ (@thm:gkrn-toeplitz-algebra).
- Với $a \in C(\mathbb{T})$ và $K$ compact, toán tử $T(a) + K$ là một toán tử Fredholm khi và chỉ khi $a$ không có không điểm trên $\mathbb{T}$, và chỉ số của nó là $-\operatorname{wind} a$ (@thm:gkrn-gohberg-krein). Chứng minh nối $a = z^\kappa e^b$ với $z^\kappa$.
- Với $a \ne 0$, một trong hai hạt nhân của $T(a)$ và $T(a)^*$ bằng 0 (@lem:gkrn-coburn). Vậy chỉ số của một toán tử Toeplitz cho cả hai số chiều.
- Phổ của $T(a)$ với $a$ liên tục là đường cong $a(\mathbb{T})$ cùng với mọi điểm mà số vòng quấn của đường cong quanh điểm đó khác 0 (@thm:gkrn-spectrum). Các trị riêng của các ma trận $T_n(a)$ có thể bỏ sót phần lớn phổ (@ex:gkrn-ellipse).
- Nếu $I - BA$ và $I - AB$ là tích của hai toán tử Hilbert-Schmidt, thì $\operatorname{ind} A = \operatorname{tr}(I - BA) - \operatorname{tr}(I - AB)$ (@thm:gkrn-trace-formula). Với $a$ trơn, công thức này cho $-\frac{1}{2\pi i} \int \frac{a'}{a} \, dz$ (@cor:gkrn-trace-symbol).
- Trên một đường cong kín $\Gamma$, toán tử $aI + bS + K$ với $a$ và $b$ liên tục là một toán tử Fredholm trên $L^2(\Gamma)$ khi và chỉ khi $a^2 \ne b^2$ tại mọi điểm. Chỉ số là $+\operatorname{wind} \frac{a-b}{a+b}$ (@thm:gkrn-noether).
- Ánh xạ $\omega \mapsto \frac{\omega - i}{\omega + i}$ chuyển $W_\sigma$ trên $L^2(0, \infty)$ thành $T(a)$ trên $H^2$ (@prop:gkrn-cayley). Vậy $W_\sigma$ là một toán tử Fredholm khi và chỉ khi $\sigma$ không có không điểm, kể cả ở vô cực, và chỉ số là $-\operatorname{wind} \sigma$ (@thm:gkrn-half-line).
- Với một ký hiệu ma trận, điều kiện là $\det a \ne 0$, và chỉ số là $-\operatorname{wind} \det a$ (@thm:gkrn-matrix). Bổ đề Coburn sai với ma trận, và một toán tử có chỉ số 0 không nhất thiết khả nghịch (@ex:gkrn-matrix-null).
- Với một ký hiệu có bước nhảy, đường cong được khép kín bằng các đoạn thẳng. Toán tử là một toán tử Fredholm trên $H^2$ khi và chỉ khi đường cong kín này không chứa 0 (@thm:gkrn-jumps, @ex:gkrn-jump).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ind} A$ | chỉ số $\dim \ker A - \operatorname{codim} \operatorname{ran} A$ | @sec:gkrn-opening |
| $\operatorname{wind} a$ | số vòng quấn của đường cong của $a$ quanh 0 | @sec:gkrn-opening |
| $S$ | toán tử Cauchy kỳ dị; toán tử dịch phải là $T(z)$ | @sec:gkrn-opening |
| $\mathcal{K}$ | các toán tử compact trên một không gian Hilbert | @sec:gkrn-atkinson |
| $[A]$ | lớp của $A$ trong đại số Calkin $B(H) / \mathcal{K}$ | @sec:gkrn-atkinson |
| $\sigma_{\mathrm{ess}}(A)$ | phổ cốt yếu | @sec:gkrn-atkinson |
| $E_0$, $E_{jk}$ | phép chiếu lên các hằng số, và toán tử $z^k \mapsto z^j$ chuyển mọi lũy thừa khác thành 0 | @sec:gkrn-commute |
| $T(a)$, $H(a)$, $\tilde a$ | toán tử Toeplitz và toán tử Hankel, và $\tilde a(z) = a(z^{-1})$, như trong Chương 10 | @sec:gkrn-commute |
| $\mathcal{T}$ | đại số Toeplitz | @sec:gkrn-commute |
| $c$ | nghịch đảo $\frac1a$ của một ký hiệu, trong các Mục 4 đến 6 | @sec:gkrn-gohberg-krein |
| $P$, $Q$ | phép chiếu của $L^2(\mathbb{T})$ lên $H^2$, và $Q = I - P$ | @sec:gkrn-noether |
| $c$, $d$ | các hàm $a + b$ và $a - b$ của một phương trình tích phân kỳ dị, trong Mục 7 | @sec:gkrn-noether |
| $t(\omega)$ | ánh xạ $\frac{\omega - i}{\omega + i}$ từ đường thẳng vào đường tròn | @sec:gkrn-half-line |
| $W_\sigma$ | toán tử $u \mapsto P_{>} \mathcal{F}^{-1}(\sigma \mathcal{F} u)$ trên $L^2(0, \infty)$ | @sec:gkrn-half-line |
| $H^2_N$ | các cột gồm $N$ hàm thuộc $H^2$ | @sec:gkrn-systems |
| $a^{\#}$ | đường cong của $a$, được khép kín bằng một đoạn thẳng tại mỗi bước nhảy | @sec:gkrn-systems |
