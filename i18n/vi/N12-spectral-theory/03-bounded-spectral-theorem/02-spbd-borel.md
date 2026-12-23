---
title: "Phép tính hàm Borel"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/02-spbd-borel.md
source_hash: "26dd78e8"
translator: agent
reviewed_by: ""
---

Trong mục này, $A \in B(\mathcal{H})$ tự liên hợp và $K = \sigma(A)$, một tập con compact khác rỗng của $\mathbb{R}$ (@thm:sptr-self-adjoint). Theo @thm:gelf-functional-calculus, mỗi $f \in C(K)$ cho một toán tử $f(A)$, và $f \mapsto f(A)$ tuyến tính và nhân tính, với $\overline{f}(A) = f(A)^*$, $1(A) = I$, $\lambda(A) = A$ và $\lVert f(A) \rVert = \max_K |f|$. Vì các đa thức trù mật trong $C(K)$ (@thm:sw-stone-weierstrass), $f(A)$ là giới hạn theo chuẩn của $p_n(A)$ với mọi dãy đa thức $p_n \to f$ đều trên $K$.

## Độ đo phổ của một vectơ

Cho $f \in C(K)$ là hàm thực với $f \ge 0$, và cho $g = \sqrt f \in C(K)$. Khi đó $f(A) = g(A)^2 = g(A)^* g(A)$, nên
$$ \langle x, f(A) x \rangle = \lVert g(A) x \rVert^2 \ge 0 . $$
Vậy $f \mapsto \langle x, f(A) x \rangle$ là một phiếm hàm tuyến tính dương trên $C(K)$, và @thm:rmk-riesz biến nó thành một độ đo.

::: definition def:spbd-spectral-measure (Độ đo phổ)
Cho $x \in \mathcal{H}$. **Độ đo phổ** của $x$ đối với $A$ là độ đo Radon $\mu_x$ trên $K$ với
$$ \langle x, f(A) x \rangle = \int_K f \, d\mu_x \qquad \text{với mọi } f \in C(K) . $$ {#eq:spbd-spectral-measure}
:::

Với $f = 1$, $\mu_x(K) = \lVert x \rVert^2$. Ta mở rộng $\mu_x$ bằng $0$ tới các tập Borel của $\mathbb{R}$ khi điều đó tiện. Với $\mathbb{R}$, $\mathbb{C}$ và các tập con compact của chúng, mọi tập mở đều $\sigma$-compact, nên mọi độ đo Borel hữu hạn ở đó là một độ đo Radon (@thm:rmk-regular). Cùng với tính duy nhất trong @thm:rmk-riesz, điều này cho nguyên lý mà ta dùng xuyên suốt: hai độ đo Borel dương hữu hạn trên $K$ có cùng tích phân của mọi hàm liên tục thì bằng nhau. Một tổ hợp phức của các độ đo dương hữu hạn cũng được xác định bởi các tích phân này: tách các hệ số thành phần thực và phần ảo, rồi chuyển các số hạng âm sang vế kia.

::: example ex:spbd-matrix-measure
Nếu $A x = \lambda x$, thì $p(A) x = p(\lambda) x$ với các đa thức, và theo giới hạn ở trên, $f(A) x = f(\lambda) x$ với $f \in C(K)$. Vậy $\mu_x = \lVert x \rVert^2 \delta_\lambda$. Với một ma trận tự liên hợp $A = \sum_j \lambda_j P_j$, có các trị riêng phân biệt $\lambda_j$ và các phép chiếu $P_j$ lên các không gian riêng, suy ra $\mu_x = \sum_j \lVert P_j x \rVert^2 \delta_{\lambda_j}$. Với ma trận cỡ $4 \times 4$ có $2$ trên đường chéo và $-1$ ở bên cạnh nó, các trị riêng là $2 - 2 \cos \frac{k\pi}{5}$ với các vectơ riêng đơn vị $\sqrt{2/5} \, (\sin \frac{jk\pi}{5})_{j}$, nên $\mu_{e_1}$ có bốn nguyên tử với khối lượng $\frac25 \sin^2 \frac{k\pi}{5}$ (@fig:spbd-riesz).
:::

::: figure fig:spbd-riesz {fig=n12-spbd-riesz width=0.8}
Độ đo phổ của $e_1$ đối với ma trận cỡ $4 \times 4$ có $2$ trên đường chéo và $-1$ ở bên cạnh nó. Các nguyên tử nằm tại $2 - 2 \cos \frac{k\pi}{5} \approx 0.38, 1.38, 2.62, 3.62$, với các khối lượng $0.138, 0.362, 0.362, 0.138$.
:::

Với $x, y \in \mathcal{H}$ cho
$$ \mu_{x, y} = \frac14 \sum_{k=0}^{3} i^{-k} \mu_{x + i^k y} . $$
Khai triển $\langle x + i^k y, f(A)(x + i^k y) \rangle$ cho thấy $\int f \, d\mu_{x, y} = \langle x, f(A) y \rangle$ với $f \in C(K)$, và $\mu_{x, x} = \mu_x$. Theo nguyên lý ở trên, $\mu_{x, y}$ tuyến tính theo $y$, $\mu_{y, x} = \overline{\mu_{x, y}}$ và $\mu_{cx} = |c|^2 \mu_x$: trong mỗi trường hợp, hai vế có cùng tích phân của các hàm liên tục. Chẳng hạn $\int f \, d\mu_{y, x} = \langle y, f(A) x \rangle = \overline{\langle x, f(A) y \rangle}$ với $f$ thực.

## Các hàm Borel bị chặn

Cho $B_b(K)$ là tập các hàm Borel bị chặn trên $K$, với $\lVert f \rVert_\infty = \sup_K |f|$.

::: theorem thm:spbd-borel-calculus (Phép tính hàm Borel)
Với mỗi $f \in B_b(K)$ có đúng một $f(A) \in B(\mathcal{H})$ với
$$ \langle x, f(A) y \rangle = \int_K f \, d\mu_{x, y} \qquad \text{với mọi } x, y \in \mathcal{H} . $$ {#eq:spbd-borel}
Với $f$ liên tục, nó là toán tử của @thm:gelf-functional-calculus, và:

1. $f \mapsto f(A)$ tuyến tính và nhân tính, $\overline{f}(A) = f(A)^*$, và $\lVert f(A) \rVert \le \lVert f \rVert_\infty$;
2. $\lVert f(A) x \rVert^2 = \int_K |f|^2 \, d\mu_x$ với mọi $x$;
3. nếu $f_n \to f$ theo từng điểm trên $K$ và $\sup_n \lVert f_n \rVert_\infty < \infty$, thì $f_n(A) x \to f(A) x$ với mọi $x$;
4. nếu $B \in B(\mathcal{H})$ giao hoán với $A$, thì $B$ giao hoán với $f(A)$.
:::

::: proof
*Cận.* Cố định một tập Borel $\Omega \subseteq K$. Dạng $(x, y) \mapsto \mu_{x, y}(\Omega)$ tuyến tính theo $y$, tuyến tính liên hợp theo $x$, và $\mu_{x, x}(\Omega) = \mu_x(\Omega) \ge 0$. Vậy bất đẳng thức Cauchy-Schwarz đúng cho nó: $|\mu_{x, y}(\Omega)|^2 \le \mu_x(\Omega) \mu_y(\Omega)$. Với một hàm đơn giản $s = \sum_j c_j \chi_{\Omega_j}$ có các $\Omega_j$ rời nhau, điều này và bất đẳng thức Cauchy-Schwarz cho tổng cho
$$ \Big| \int s \, d\mu_{x, y} \Big| \le \lVert s \rVert_\infty \sum_j \mu_x(\Omega_j)^{1/2} \mu_y(\Omega_j)^{1/2} \le \lVert s \rVert_\infty \lVert x \rVert \lVert y \rVert . $$
Mỗi $f \in B_b(K)$ là một giới hạn đều của các hàm đơn giản $s$ với $\lVert s \rVert_\infty \le \lVert f \rVert_\infty$, và các tích phân hội tụ, nên $|\int f \, d\mu_{x, y}| \le \lVert f \rVert_\infty \lVert x \rVert \lVert y \rVert$.

*Sự tồn tại.* Cố định $y$. Ánh xạ $x \mapsto \overline{\int f \, d\mu_{x, y}}$ tuyến tính và bị chặn, nên theo @thm:hilb-riesz-frechet nó là $x \mapsto \langle w, x \rangle$ với đúng một $w$, và $\lVert w \rVert \le \lVert f \rVert_\infty \lVert y \rVert$. Đặt $f(A) y = w$. Khi đó @eq:spbd-borel đúng, nó xác định $f(A)$, và $f(A)$ tuyến tính theo $y$ và theo $f$, với $\lVert f(A) \rVert \le \lVert f \rVert_\infty$. Với $f$ liên tục, toán tử của @thm:gelf-functional-calculus thỏa mãn @eq:spbd-borel, nên hai toán tử trùng nhau. Toán tử liên hợp: $\langle x, \overline{f}(A) y \rangle = \int \overline{f} \, d\mu_{x, y} = \overline{\int f \, d\mu_{y, x}} = \overline{\langle y, f(A) x \rangle} = \langle f(A) x, y \rangle$.

*Các tích.* Cho $g$ liên tục. Với $h \in C(K)$,
$$ \int h \, d\mu_{x, g(A) y} = \langle x, h(A) g(A) y \rangle = \langle x, (h g)(A) y \rangle = \int h g \, d\mu_{x, y} , $$
nên $\mu_{x, g(A) y} = g \mu_{x, y}$, độ đo có mật độ $g$. Lấy tích phân một hàm Borel $f$ cho $\langle x, f(A) g(A) y \rangle = \langle x, (fg)(A) y \rangle$. Vậy $(f g)(A) = f(A) g(A)$ khi $g$ liên tục. Khi đó với $h \in C(K)$,
$$ \int h \, d\mu_{f(A)^* x, y} = \langle x, f(A) h(A) y \rangle = \int f h \, d\mu_{x, y} , $$
nên $\mu_{f(A)^* x, y} = f \mu_{x, y}$. Với $g$ Borel, điều này cho $\langle x, f(A) g(A) y \rangle = \langle f(A)^* x, g(A) y \rangle = \int g f \, d\mu_{x, y} = \langle x, (fg)(A) y \rangle$.

*Phần 2 và 3.* $\lVert f(A) x \rVert^2 = \langle x, f(A)^* f(A) x \rangle = \langle x, |f|^2(A) x \rangle = \int |f|^2 \, d\mu_x$. Dưới giả thiết của phần 3, $|f_n - f|^2$ bị chặn và dần tới $0$ theo từng điểm, và $\mu_x$ hữu hạn, nên $\lVert f_n(A) x - f(A) x \rVert^2 = \int |f_n - f|^2 \, d\mu_x \to 0$ theo @thm:mct-dominated.

*Phần 4.* $B$ giao hoán với mọi $p(A)$, do đó với mọi $h(A)$, $h \in C(K)$. Vậy $\int h \, d\mu_{x, B y} = \langle B^* x, h(A) y \rangle = \int h \, d\mu_{B^* x, y}$, và $\mu_{x, B y} = \mu_{B^* x, y}$. Lấy tích phân $f$ cho $\langle x, f(A) B y \rangle = \langle x, B f(A) y \rangle$.
:::

Ánh xạ $f \mapsto f(A)$ trên $B_b(K)$ là **phép tính hàm Borel** của $A$. Phép chứng minh chỉ dùng phép tính liên tục: một ánh xạ tuyến tính và nhân tính $f \mapsto f(A)$ từ $C(K)$ vào $B(\mathcal{H})$ với $\overline{f}(A) = f(A)^*$, $1(A) = I$ và $\lVert f(A) \rVert \le \lVert f \rVert_\infty$. Với bất kỳ tập compact $K \subseteq \mathbb{C}$ và bất kỳ ánh xạ nào như vậy, cùng lập luận đó cho các độ đo $\mu_{x, y}$ trên $K$ và một mở rộng tới $B_b(K)$ với các phần 1 đến 3. @sec:spbd-normal dùng điều này cho các toán tử chuẩn tắc.

::: pitfall
Cận $\lVert f(A) \rVert \le \lVert f \rVert_\infty$ có thể ngặt với $f$ Borel, trong khi nó là một đẳng thức với $f$ liên tục. Với $M_x$ trên $L^2[0, 1]$, không độ đo phổ $\mu_u$ nào có nguyên tử (@ex:spbd-position), nên $f = \chi_{\{1/2\}}$ có $\lVert f(M_x) u \rVert^2 = \mu_u(\{\frac12\}) = 0$ với mọi $u$ và $f(M_x) = 0$, mặc dù $\lVert f \rVert_\infty = 1$.
:::

::: check chk:spbd-borel
1. Cho $A x = 3 x$ với $\lVert x \rVert = 2$. Tìm $\mu_x$ và $f(A) x$ với $f \in B_b(K)$.
2. Cho $f = g$ bên ngoài một tập Borel $N$ với $\mu_x(N) = 0$ với mọi $x$. Chứng minh rằng $f(A) = g(A)$.
:::
