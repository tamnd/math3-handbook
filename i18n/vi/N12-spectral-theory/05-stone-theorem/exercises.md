---
title: "Bài tập"
source: content/N12-spectral-theory/05-stone-theorem/exercises.md
source_hash: "30ee477f"
translator: agent
reviewed_by: ""
---

::: exercise exr:ston-multiplication-generator {level=1}
Cho $g$ là một hàm thực đo được trên một không gian độ đo σ-hữu hạn $(X, \mu)$, và cho $U(t)$ là phép nhân với $e^{itg}$ trên $L^2(X, \mu)$. Chứng minh trực tiếp rằng $U$ là một nhóm unita liên tục mạnh, với toán tử sinh $M_g$ trên miền xác định tối đại $\{ u : g u \in L^2 \}$.
:::

::: exercise exr:ston-weyl-relations {level=1}
Cho $Q = M_x$ trên miền xác định tối đại của nó trong $L^2(\mathbb{R})$ và $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$. Tìm $e^{itQ}$ và $e^{isP}$, và chứng minh hệ thức Weyl $e^{isP} e^{itQ} = e^{ist} e^{itQ} e^{isP}$ với mọi $s$ và $t$ thực. Lấy đạo hàm hệ thức này tại $s = t = 0$, áp dụng cho $u \in \mathcal{S}(\mathbb{R})$, để khôi phục hệ thức giao hoán $(P Q - Q P) u = -i u$ của @eq:ubd-ccr.
:::

::: exercise exr:ston-oscillator-period {level=1}
Cho $\bar H$ là dao động tử của @prop:spub-oscillator, với các trị riêng $2\pi(2n + 1)$ và các hàm Hermite $e_n$, và cho $(\Pi u)(x) = u(-x)$. Chứng minh rằng $e_n(-x) = (-1)^n e_n(x)$, và suy ra rằng $e^{-i\bar H/4} = -i \Pi$ và $e^{-i\bar H/2} = -I$. Vậy nhóm $e^{-it\bar H}$ có chu kỳ $1$, và có chu kỳ $\frac12$ sai khác pha $-1$. $e^{-i\bar H/4} u$ là gì với $u(x) = e^{-\pi(x - a)^2}$?
:::

::: exercise exr:ston-dilation-unitary {level=1}
Cho $(U(\theta) f)(x) = e^{n\theta/2} f(e^\theta x)$ trên $L^2(\mathbb{R}^n)$. Chứng minh rằng $U(\theta)$ là unita, rằng $U(\theta + \varphi) = U(\theta) U(\varphi)$, và rằng $U(\theta)^{-1} = U(-\theta)$. Với $g(x) = e^{-\pi |x|^2}$, chứng minh rằng $\langle g, U(\theta) g \rangle / \lVert g \rVert^2 = (\cosh \theta)^{-n/2}$.
:::

::: exercise exr:ston-exp-multiplication {level=2}
Cho $\mathcal{H}$ khả li. Chứng minh lại @prop:ston-exp, từ @thm:spub-multiplication-form và @exr:ston-multiplication-generator: đưa về $A = M_g$ trên $L^2(X, \mu)$, và kiểm tra rằng mỗi phần trong ba phần bất biến dưới một phép đổi không gian unita.
:::

::: exercise exr:ston-spectral-mapping {level=2}
Chứng minh @prop:ston-spectral-mapping. Nếu $z$ nằm trong miền giá trị cốt yếu của $f$ theo $E$, hãy tìm các vectơ đơn vị $x$ với $\lVert (f(A) - z) x \rVert \le \varepsilon$; nếu không, hãy nghịch đảo $f(A) - z$. Với $f$ liên tục, dùng @prop:spub-spectrum-support. Tìm $\sigma(\chi_{\mathbb{Q}}(A))$ với $A = M_x$ trên $L^2(\mathbb{R})$.
:::

::: exercise exr:ston-fractional {level=2}
Chứng minh @prop:ston-fractional. Với $x \in D(A)$, chứng minh rằng $\lVert x - e^{-tA} x \rVert \le \min(\lVert x \rVert, t \lVert A x \rVert)$, và rằng tích phân trên $[a, b]$ là $h_{a, b}(A) x$ với một hàm bị chặn $h_{a, b}$; cho $a \to 0$ và $b \to \infty$ bằng phần 3 của @prop:ston-calculus-rules.
:::

::: exercise exr:ston-weak-continuity {level=2}
Cho $U$ thỏa mãn các điều kiện của @def:ston-unitary-group, chỉ khác là $t \mapsto \langle y, U(t) x \rangle$ chỉ được giả thiết liên tục với mọi $x$ và $y$. Chứng minh rằng $\lVert U(t) x - x \rVert^2 = 2 \lVert x \rVert^2 - 2 \operatorname{Re} \langle x, U(t) x \rangle$, và suy ra rằng $U$ liên tục mạnh. Lập luận đó có áp dụng được cho một họ các phép co không?
:::

::: exercise exr:ston-ac-decay {level=2}
Chứng minh @prop:ston-ac-decay. Với $y = x \in \mathcal{H}_{ac}$, viết $\mu_x = \rho \, d\lambda$ với $\rho \in L^1(\mathbb{R})$ theo @thm:radn-radon-nikodym, và biểu diễn biên độ quay về qua $\hat \rho$. Dùng đẳng thức phân cực cho $y$ tổng quát. Chứng minh rằng biên độ của hàm Gauss $2^{1/4} e^{-\pi x^2}$ với $-\frac{d^2}{dx^2}$ tắt dần như $|2\pi t|^{-1/2}$.
:::

::: exercise exr:ston-half-line {level=3}
Trên $L^2(0, \infty)$ cho $(S(t) u)(x) = u(x - t)$ với $x > t$ và $0$ với $x < t$, trong đó $t \ge 0$. Chứng minh rằng mỗi $S(t)$ là một phép đẳng cự và không phải là unita, rằng $S(s + t) = S(s) S(t)$, và rằng $t \mapsto S(t) u$ liên tục. Tìm $S(t)^*$. Cho $B = -i \frac{d}{dx}$ trên $\{ u \in H^1(0, \infty) : u(0) = 0 \}$. Chứng minh rằng $(S(t) u - u)/t \to -u'$ với $u \in D(B)$, rằng $B$ đóng và đối xứng với các chỉ số khuyết $(1, 0)$ (@def:sadj-deficiency-indices), rằng $B$ không có mở rộng tự liên hợp nào, và rằng không có nhóm unita $U$ nào trên $L^2(0, \infty)$ có $U(t) = S(t)$ với mọi $t \ge 0$.
:::

::: exercise exr:ston-rage-pp {level=3}
Chứng minh phần 2 của @thm:ston-rage. Chứng minh rằng $\mathcal{H}_{pp}$ là bao đóng của không gian sinh bởi các vectơ riêng của $A$, và viết $x \in \mathcal{H}_{pp}$ dưới dạng $\sum_k c_k \varphi_k$ với các vectơ riêng trực chuẩn $\varphi_k$ và các trị riêng $\lambda_k$. Chứng minh rằng quỹ đạo nằm trong tập các $\sum_k a_k \varphi_k$ với $|a_k| = |c_k|$, và rằng tập này compact. Suy ra rằng với $A = H$ trên $L^2(\mathbb{R}^n)$, $\sup_t \lVert \chi_{\{|x| > R\}} e^{-itH} x \rVert \to 0$ khi $R \to \infty$.
:::

::: exercise exr:ston-oscillator-core {level=3}
Cho $H_n = -\Delta + 4\pi^2 |x|^2$ trên $\mathcal{S}(\mathbb{R}^n)$. Công nhận rằng các tích $\Phi_k(x) = e_{k_1}(x_1) \cdots e_{k_n}(x_n)$ của các hàm Hermite của @prop:spub-oscillator lập thành một cơ sở trực chuẩn của $L^2(\mathbb{R}^n)$, và cho $\bar H_n$ là toán tử tự liên hợp có dạng đường chéo trong cơ sở $\Phi_k$, trên miền xác định tối đại của nó, với $\bar H_n \Phi_k = 2\pi (2|k| + n) \Phi_k$. Dùng @thm:ston-core để chứng minh rằng $\mathcal{S}(\mathbb{R}^n)$ là một lõi của $\bar H_n$, toán tử này mở rộng $H_n$. Sau đó dùng phép co giãn $U(\theta)$ với $e^{2\theta} = 1/2\pi$ và @prop:ston-dilation để chứng minh rằng $\mathcal{S}(\mathbb{R}^n)$ là một lõi của bao đóng của $-\Delta + |x|^2$, với các trị riêng $2|k| + n$.
:::

::: exercise exr:ston-euler-rate {level=3}
Chứng minh rằng số $\delta_n$ của @eq:ston-euler thỏa mãn $\delta_n \le 1/n$, sao cho $\lVert (1 + \frac tn A)^{-n} - e^{-tA} \rVert \le \frac1n$ với mọi $A \ge 0$ và $t \ge 0$. Chia tại $s = \sqrt n$: với $s \le \sqrt n$ dùng $0 \le s - n \log(1 + \frac sn) \le \frac{s^2}{2n}$, và với $s \ge \sqrt n$ chứng minh rằng $(1 + \frac{1}{\sqrt n})^{-n} \le e^{1/2 - \sqrt n} \le \frac1n$. Chứng minh rằng $n \delta_n \to 2 e^{-2}$.
:::

::: exercise exr:ston-strang-order {level=3}
Cho $A$ và $B$ bị chặn và tự liên hợp, $S(\tau) = e^{i\tau A/2} e^{i\tau B} e^{i\tau A/2}$ và $V(\tau) = e^{i\tau(A + B)}$. Chứng minh rằng $S(\tau) - V(\tau) = O(\tau^3)$, bằng cách khai triển tới các số hạng bậc $\tau^2$ và chặn phần còn lại bằng các đuôi của chuỗi lũy thừa. Suy ra rằng $\lVert S(t/n)^n - V(t) \rVert \le C |t|^3 / n^2$ với $|t| \le 1$, trong đó $C$ phụ thuộc vào $\lVert A \rVert + \lVert B \rVert$. Giải thích vì sao $S(\tau) S(-\tau) = I$ làm cho $\log S(\tau)$ là một hàm lẻ của $\tau$ khi $\tau$ nhỏ, nên không có số hạng bậc $\tau^4$ nào xuất hiện trong đó.
:::

::: exercise exr:ston-stone-announcement {level=4 source=stone1932b}
Bài tập này chứng minh định lý trong bài báo của Stone [@stone1932b] qua các hàm xác định dương. Một hàm $\varphi$ trên $\mathbb{R}$ là xác định dương nếu $\sum_{j, k} \overline{c_j} c_k \varphi(t_k - t_j) \ge 0$ với mọi họ hữu hạn $t_j$, $c_j$. Công nhận định lý Bochner: một hàm $\varphi$ liên tục và xác định dương là $\int e^{it\lambda} \, d\mu(\lambda)$ với một độ đo dương hữu hạn $\mu$ duy nhất.

1. Cho $U$ là một nhóm unita liên tục mạnh. Chứng minh rằng $\varphi_x(t) = \langle x, U(t) x \rangle$ liên tục và xác định dương, và từ đó có các độ đo $\mu_x$ với $\mu_x(\mathbb{R}) = \lVert x \rVert^2$.
2. Dùng đẳng thức phân cực để có các độ đo phức $\mu_{y, x}$ với $\langle y, U(t) x \rangle = \int e^{it\lambda} \, d\mu_{y, x}$, và định nghĩa $E(\Omega)$ bởi $\langle y, E(\Omega) x \rangle = \mu_{y, x}(\Omega)$. Chứng minh rằng $E(\Omega)$ bị chặn và tự liên hợp.
3. Từ luật nhóm và tính duy nhất của độ đo trong định lý Bochner, chứng minh rằng $\mu_{y, U(s) x} = e^{is\lambda} \mu_{y, x}$, rồi rằng $E(\Omega) U(s) = U(s) E(\Omega)$ và $E(\Omega) E(\Omega') = E(\Omega \cap \Omega')$. Vậy $E$ là một độ đo giá trị phép chiếu.
4. Cho $A = \int \lambda \, dE(\lambda)$. Chứng minh rằng $U(t) = e^{itA}$.

So sánh với chứng minh của @thm:ston-stone: mỗi con đường dùng tính liên tục của $U$ ở đâu?
:::

::: exercise exr:ston-ruelle {level=4 source=ruelle1969}
Cho $H$ tự liên hợp trong $L^2(\mathbb{R}^n)$, cho $\chi_R$ là hàm chỉ thị của $\{ |x| \le R \}$, và giả sử $\chi_R (H + i)^{-1}$ compact với mọi $R$. Ruelle đặc trưng hai không gian con phổ bằng chuyển động của các trạng thái của chúng [@ruelle1969]. Chứng minh rằng
$$ \begin{gathered} \mathcal{H}_c = \Big\{ x : \lim_{T \to \infty} \frac1T \int_0^T \lVert \chi_R e^{-itH} x \rVert^2 \, dt = 0 \text{ với mọi } R \Big\} , \\ \mathcal{H}_{pp} = \Big\{ x : \lim_{R \to \infty} \sup_{t} \lVert (1 - \chi_R) e^{-itH} x \rVert = 0 \Big\} . \end{gathered} $$
Với $\subset$, lập luận như trong @ex:ston-sech-well và dùng @exr:ston-rage-pp. Với $\supset$, viết $x = x_{pp} + x_c$ và chứng minh rằng điều kiện trên $x$ chuyển sang $x_{pp}$ hoặc sang $x_c$.
:::

::: exercise exr:ston-harmonic-split {level=2 compute=true}
Với hàm `Evolve` của `examples/N12/stone`, giải $i u_t = -u_{xx} + 4\pi^2 x^2 u$ với $u(0, x) = e^{-\pi(x - 1)^2}$ trên một hộp có độ dài $L = 8$ với $N = 256$ điểm. Theo @exr:ston-oscillator-period, nghiệm đúng tại $t = \frac14$ là $-i e^{-\pi(x + 1)^2}$. Tính các sai số tương đối của các bước Lie và Strang tại $t = \frac14$ với $n = 50, 100, 200, 400, 800$ bước, và tại $t = \frac18$ so với bước Strang dùng $25600$ bước với $n = 50, 100, 200, 400$. Tìm các bậc, và dùng @eq:ston-lie-strang để giải thích vì sao bước Lie có bậc $2$ tại $t = \frac14$ và bậc $1$ tại $t = \frac18$.
:::

::: exercise exr:ston-exp-unitary {level=2 lean=true}
Với một toán tử tự liên hợp bị chặn `a : H →L[ℂ] H` trên một không gian Hilbert phức, chứng minh trong Lean với Mathlib rằng `NormedSpace.exp (Complex.I • a)` là unita, bằng `selfAdjoint.expUnitary`. Sau đó chứng minh luật nhóm $U(s + t) = U(s) U(t)$ với $U(t)$ là `selfAdjoint.expUnitary (t • ⟨a, ha⟩)`, bằng `Commute.expUnitary_add`.
:::

## Cùng trao đổi

- Giải thích vì sao toán tử sinh được định nghĩa với thừa số $i$, và điều gì hỏng với $e^{tA}$ khi $A$ không bị chặn trên.
- Hai định nghĩa của @exr:ston-ruelle có khớp với điều mà một nhà vật lý hiểu về trạng thái liên kết và trạng thái tán xạ không?
- Dự án: với `Evolve`, bắn bó sóng của @fig:ston-split-step vào rào thế với các động lượng trung bình từ $1$ đến $4$, và vẽ khối lượng truyền qua theo năng lượng.
