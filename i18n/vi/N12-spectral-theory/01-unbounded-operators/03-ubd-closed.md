---
title: "Toán tử đóng và chuẩn đồ thị"
source: content/N12-spectral-theory/01-unbounded-operators/03-ubd-closed.md
source_hash: "30495fa2"
translator: agent
reviewed_by: ""
---

Một toán tử không bị chặn không liên tục, nên một dãy $x_n \to x$ trong miền xác định của nó không nhất thiết cho một dãy $A x_n$ hội tụ. Điều tốt nhất ta có thể đòi hỏi là giới hạn đúng khi nó tồn tại. Đây là toán tử đóng của N7 (@def:omap-closed-operator): $A$ đóng nếu $\Gamma(A)$ đóng trong $\mathcal{H} \oplus \mathcal{H}$. Nói theo dãy, $A$ đóng khi
$$ x_n \in D(A) , \quad x_n \to x , \quad A x_n \to y \qquad \Longrightarrow \qquad x \in D(A) \text{ và } A x = y . $$ {#eq:ubd-closed-sequences}
Một toán tử bị chặn trên toàn bộ $\mathcal{H}$ là đóng. Theo định lý đồ thị đóng (@thm:omap-closed-graph), một toán tử đóng với $D(A) = \mathcal{H}$ là bị chặn.

## Chuẩn đồ thị

::: definition def:ubd-graph-norm (Chuẩn đồ thị)
Cho $A$ là một toán tử trong $\mathcal{H}$. **Chuẩn đồ thị** của $A$ là chuẩn trên $D(A)$ cho bởi
$$ \lVert x \rVert_A^2 = \lVert x \rVert^2 + \lVert A x \rVert^2 , $$ {#eq:ubd-graph-norm}
với tích trong $\langle x, y \rangle_A = \langle x, y \rangle + \langle A x, A y \rangle$.
:::

Ánh xạ $x \mapsto (x, A x)$ là một phép đẳng cự tuyến tính từ $(D(A), \lVert \cdot \rVert_A)$ lên $\Gamma(A)$, với chuẩn của $\mathcal{H} \oplus \mathcal{H}$. Với chuẩn đồ thị, $A$ là một ánh xạ bị chặn từ $D(A)$ vào $\mathcal{H}$, có chuẩn không quá $1$.

::: proposition prop:ubd-closed-graph-norm (Đóng nghĩa là đầy đủ theo chuẩn đồ thị)
Một toán tử $A$ đóng khi và chỉ khi $D(A)$ đầy đủ theo chuẩn đồ thị. Khi đó $(D(A), \langle \cdot, \cdot \rangle_A)$ là một không gian Hilbert.
:::

::: proof
Phép đẳng cự $x \mapsto (x, A x)$ từ $(D(A), \lVert \cdot \rVert_A)$ lên $\Gamma(A)$ cho thấy $D(A)$ đầy đủ khi và chỉ khi $\Gamma(A)$ đầy đủ, tức là đóng trong không gian đầy đủ $\mathcal{H} \oplus \mathcal{H}$. Chuẩn đồ thị đến từ $\langle \cdot, \cdot \rangle_A$.
:::

@fig:ubd-graph vẽ đồ thị của một toán tử đường chéo theo từng tọa độ một.

::: figure fig:ubd-graph {fig=n12-ubd-graph width=0.7}
Đồ thị của $A e_k = k e_k$ trên $\ell^2$ trong mặt phẳng của các tọa độ thứ $k$ của $x$ và $A x$: đường thẳng $y = k x$, với $k = 1, 2, 4, 8$. Các đường thẳng quay dần về trục đứng $\{0\} \oplus \mathcal{H}$, nên $A$ không bị chặn, nhưng mỗi đường chỉ gặp trục này tại $0$.
:::

## Toán tử đóng

::: example ex:ubd-multiplication-closed
Mọi toán tử nhân $M_g$ đều đóng. Cho $f_n \in D(M_g)$ với $f_n \to f$ và $g f_n \to h$ trong $L^2$. Theo @thm:lsp-riesz-fischer, một dãy con $f_{n_k}$ hội tụ tới $f$ hầu khắp nơi, và theo cùng định lý, một dãy con tiếp theo có $g f_{n_k} \to h$ hầu khắp nơi. Dọc theo dãy này $g f_{n_k} \to g f$ tại hầu khắp mọi điểm, nên $h = g f$ hầu khắp nơi. Vậy $g f \in L^2$, $f \in D(M_g)$ và $M_g f = h$.
:::

Với đạo hàm, ta cần một cận của các giá trị của $u$ theo chuẩn đồ thị. Với $u \in H^1(0, 1)$ và $x, t \in [0, 1]$, @eq:ubd-ftc cho $u(x) = u(t) + \int_t^x u'$. Lấy tích phân theo $t \in [0, 1]$ và dùng $\lVert w \rVert_1 \le \lVert w \rVert_2$ trên $(0, 1)$:
$$ \max_{0 \le x \le 1} |u(x)| \le \int_0^1 |u| + \int_0^1 |u'| \le \lVert u \rVert_2 + \lVert u' \rVert_2 \le \sqrt 2 \, \lVert u \rVert_{A_{max}} . $$ {#eq:ubd-sup-bound}

::: example ex:ubd-derivative-closed
Các toán tử $A_{max}$, $A_0$ và $A_{per}$ của @eq:ubd-four-domains là đóng. Cho $u_n \in H^1(0, 1)$, $u_n \to u$ và $u_n' \to v$ trong $L^2(0, 1)$. Khi đó $(u_n)$ là dãy Cauchy theo chuẩn đồ thị, và theo @eq:ubd-sup-bound nó hội tụ đều trên $[0, 1]$ tới một hàm liên tục $\tilde u$. Vì $u_n \to u$ trong $L^2$, $\tilde u = u$ hầu khắp nơi. Với mỗi $x$, $\big| \int_0^x (u_n' - v) \big| \le \lVert u_n' - v \rVert_2 \to 0$, nên giới hạn của $u_n(x) = u_n(0) + \int_0^x u_n'$ là
$$ \tilde u(x) = \tilde u(0) + \int_0^x v(t) \, dt . $$
Vậy $u \in H^1(0, 1)$ với $u' = v$, và $A_{max}$ đóng. Các giá trị tại điểm hội tụ, nên $u_n(0) = 0$ với mọi $n$ cho $u(0) = 0$, và $u_n(0) = u_n(1)$ cho $u(0) = u(1)$. Vậy $A_0$ và $A_{per}$ cũng đóng.
:::

N7 đã chứng minh điều tương tự cho đạo hàm trên $C^1[0, 1]$ trong $C[0, 1]$ với chuẩn max (@prop:omap-derivative-closed). Không gian là quan trọng: đạo hàm trên $C^1[0, 1]$ không đóng trong $L^2(0, 1)$ (@exr:ubd-c1-not-closed).

::: example ex:ubd-cc-not-closed
Toán tử $A_c$ không đóng. Đặt $u(x) = x(1 - x)$, hàm này nằm trong $D(A_0) \cap D(A_{per})$ nhưng không nằm trong $C_c^\infty(0, 1)$. Chọn một hàm trơn $\chi \colon \mathbb{R} \to [0, 1]$ với $\chi = 0$ trên $(-\infty, 1]$ và $\chi = 1$ trên $[2, \infty)$, và đặt $\chi_n(x) = \chi(n x) \chi(n (1 - x))$ và $u_n = \chi_n u \in C_c^\infty(0, 1)$. Khi đó $u_n \to u$ trong $L^2$, và
$$ u_n' - u' = (\chi_n - 1) u' + \chi_n' u . $$
Số hạng thứ nhất dần tới $0$ theo hội tụ bị trội. Số hạng thứ hai triệt tiêu bên ngoài $[\frac1n, \frac2n] \cup [1 - \frac2n, 1 - \frac1n]$, ở đó $|\chi_n'| \le n \max |\chi'|$ và $|u| \le \frac2n$. Vậy $\lVert \chi_n' u \rVert_2^2 \le \frac2n \cdot (2 \max |\chi'|)^2 \to 0$. Do đó $A_c u_n \to u'$, trong khi $u \notin D(A_c)$.
:::

Theo @exr:ubd-closure-cc, bao đóng của $\Gamma(A_c)$ là đồ thị của đạo hàm trên mọi $u \in H^1(0, 1)$ với $u(0) = u(1) = 0$.

::: pitfall
“Đóng” nói về đồ thị, không phải về miền xác định, và một toán tử đóng không nhất thiết bị chặn: $M_x$ trên $L^2(\mathbb{R})$ đóng và không bị chặn.
:::

::: check chk:ubd-closed
1. Cho $A$ đóng. Vì sao $\ker A$ là một không gian con đóng? $\operatorname{ran} A$ có luôn đóng không?
2. Tính chuẩn đồ thị của $u(x) = e^{x}$ đối với $A_{max}$.
:::
