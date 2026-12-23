---
title: "Định lý phổ"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/03-spub-theorem.md
source_hash: "ec621020"
translator: agent
reviewed_by: ""
---

Phép chứng minh chuyển một độ đo giá trị phép chiếu từ một không gian sang một không gian khác. Cho $X$ và $Y$ là $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{R}^n$, $E$ là một độ đo giá trị phép chiếu trên $X$ và $\varphi \colon X \to Y$ là một ánh xạ Borel. Ảnh của $E$ qua $\varphi$ là $(\varphi_* E)(\Omega) = E(\varphi^{-1}(\Omega))$ với $\Omega \subseteq Y$ Borel.

::: lemma lem:spub-image (Đổi biến)
$\varphi_* E$ là một độ đo giá trị phép chiếu trên $Y$, các độ đo phổ của nó là các ảnh $\varphi_* \mu_x$ của các độ đo phổ của $E$, và $\int f \, d(\varphi_* E) = \int (f \circ \varphi) \, dE$ với mọi hàm Borel $f$ trên $Y$, với cùng miền xác định ở hai vế. Nếu $\psi \colon Y \to Z$ là Borel, thì $\psi_* (\varphi_* E) = (\psi \circ \varphi)_* E$.
:::

::: proof
Nghịch ảnh bảo toàn phần bù và hợp rời, nên $\varphi_* E$ thỏa @def:spbd-pvm, và $\langle x, E(\varphi^{-1}(\Omega)) x \rangle = \mu_x(\varphi^{-1}(\Omega))$. Với $f = \chi_\Omega$, công thức là định nghĩa, với $f$ đơn giản nó suy ra từ tính tuyến tính, và với $f$ bị chặn từ các giới hạn đều và @eq:spbd-pvm-norm. Với $f$ tổng quát, $\int |f|^2 \, d(\varphi_* \mu_x) = \int |f \circ \varphi|^2 \, d\mu_x$, nên các miền xác định của @prop:spub-integral trùng nhau, và các hàm cắt cụt $f \chi_{\{ |f| \le n \}}$ hợp với $\varphi$ cho các hàm cắt cụt của $f \circ \varphi$. Khẳng định cuối đúng vì $(\psi \circ \varphi)^{-1}(\Omega) = \varphi^{-1}(\psi^{-1}(\Omega))$.
:::

Bây giờ cho $A$ tự liên hợp. Theo @prop:sadj-cayley, phép biến đổi Cayley $V = (A - i)(A + i)^{-1}$ của nó là unita, $1 - V$ là đơn ánh với ảnh $D(A)$, và
$$ A (1 - V) y = i (1 + V) y \qquad \text{với mọi } y \in \mathcal{H} . $$ {#eq:spub-cayley-inverse}
Ánh xạ $\varphi(t) = (t - i)/(t + i)$ đưa $\mathbb{R}$ một đối một lên đường tròn đơn vị $\mathbb{T}$ bỏ đi điểm $1$, với nghịch đảo $\psi(w) = i (1 + w)/(1 - w)$. Khi định lý đã được chứng minh, @prop:spub-spectrum-support cho thấy $\varphi$ đưa $\sigma(A)$ lên $\sigma(V) \setminus \{ 1 \}$ (@fig:spub-cayley). Cho $\tilde \psi \colon \mathbb{C} \to \mathbb{R}$ là $\psi$ trên $\mathbb{T} \setminus \{ 1 \}$ và $0$ ở các chỗ khác. Nó là hàm Borel, và $\tilde \psi \circ \varphi$ là ánh xạ đồng nhất của $\mathbb{R}$.

::: figure fig:spub-cayley {fig=n12-spub-cayley width=0.95}
Ánh xạ Cayley $\varphi(t) = (t - i)/(t + i)$. (a) Đường thẳng thực, với phổ $[0, \infty)$ của $-\frac{d^2}{dx^2}$ in đậm và các điểm $-1$, $0$, $1$, $3$. (b) Đường tròn đơn vị. $\varphi$ đưa $[0, \infty)$ lên nửa đường tròn dưới từ $-1$ đến $1$, và đưa $-1$, $0$, $1$ tới $i$, $-1$, $-i$. Điểm $1$, ảnh của $\pm \infty$, được vẽ bằng một chấm rỗng: nó không bao giờ là một trị riêng của phép biến đổi Cayley.
:::

::: theorem thm:spub-spectral (Định lý phổ cho toán tử tự liên hợp)
Cho $A$ là một toán tử tự liên hợp trong $\mathcal{H}$. Có đúng một độ đo giá trị phép chiếu $E$ trên $\mathbb{R}$ với
$$ A = \int \lambda \, dE(\lambda) , $$ {#eq:spub-spectral}
theo nghĩa của @prop:spub-integral. Nói riêng, $D(A) = \{ x : \int \lambda^2 \, d\mu_x(\lambda) < \infty \}$ và $\lVert A x \rVert^2 = \int \lambda^2 \, d\mu_x$ với $x \in D(A)$.
:::

::: proof
*Đường tròn.* Theo @thm:spbd-normal, $V = \int w \, dF(w)$ với một độ đo giá trị phép chiếu $F$ trên $\mathbb{C}$ có giá $\sigma(V) \subseteq \mathbb{T}$, vì $V$ unita. Cho $y = F(\{1\}) x$. Khi đó $V y = \int w \chi_{\{1\}}(w) \, dF(w) \, x = F(\{1\}) x = y$, nên $(1 - V) y = 0$ và $y = 0$. Do đó $F(\{1\}) = 0$, và $F$ tập trung trên $\mathbb{T} \setminus \{ 1 \}$.

*Đường thẳng.* Cho $E = \tilde \psi_* F$, một độ đo giá trị phép chiếu trên $\mathbb{R}$ theo @lem:spub-image, và cho $T = \int \lambda \, dE(\lambda) = \int \tilde \psi \, dF$. Vì $\tilde \psi$ thực, $T$ tự liên hợp theo @prop:spub-integral. Ta chứng minh rằng $A \subset T$. Cho $x \in D(A)$, nên $x = (1 - V) y = \int (1 - w) \, dF(w) \, y$ với một $y$ nào đó. Với $w \in \mathbb{T} \setminus \{1\}$, $\tilde \psi(w) (1 - w) = i (1 + w)$. Vậy theo phần 3 của @prop:spub-integral, với hàm bị chặn $1 - w$, $T x = \int \tilde \psi(w) (1 - w) \, dF(w) \, y = \int i (1 + w) \, dF(w) \, y = i (1 + V) y = A x$, nhờ $F(\{1\}) = 0$ và @eq:spub-cayley-inverse. Do đó $A \subset T$. Lấy toán tử liên hợp, $T = T^* \subset A^* = A$, nên $A = T$.

*Tính duy nhất.* Cho $E'$ là một độ đo giá trị phép chiếu trên $\mathbb{R}$ với $A = \int \lambda \, dE'$. Theo phần 3 của @prop:spub-integral, $(A + i) \int (\lambda + i)^{-1} \, dE' = \int 1 \, dE' = I$. Vì $A + i$ là đơn ánh, $(A + i)^{-1} = \int (\lambda + i)^{-1} \, dE'$, và lại theo phần 3, $V = (A - i)(A + i)^{-1} = \int \varphi \, dE' = \int w \, d(\varphi_* E')(w)$. Vậy $\varphi_* E'$ là một độ đo giá trị phép chiếu trên $\mathbb{C}$ có giá trong $\mathbb{T}$ và có tích phân $V$, và $\varphi_* E' = F$ theo tính duy nhất trong @thm:spbd-normal. Theo @lem:spub-image, $E' = (\tilde \psi \circ \varphi)_* E' = \tilde \psi_* F = E$.
:::

@thm:spub-spectral là **định lý phổ cho toán tử tự liên hợp không bị chặn**. Ta gọi $E = E_A$ là độ đo giá trị phép chiếu của $A$, hay phân tích đơn vị của nó, và gọi các $\mu_x$ là các độ đo phổ của $A$. Khi $A$ bị chặn, tính duy nhất cho thấy $E$ là độ đo của @thm:spbd-spectral.

Phép chứng minh cho thêm hai sự kiện. Thứ nhất, $1$ không bao giờ là một trị riêng của $V$, nhưng nó nằm trong $\sigma(V) = \operatorname{supp} F$ đúng khi $A$ không bị chặn (@exr:spub-bounded-support). Thứ hai, cho $B$ là một toán tử bị chặn giao hoán với $(A + i)^{-1}$ và $(A - i)^{-1}$. Khi đó $B$ giao hoán với $V$ và $V^* = V^{-1}$, nên theo lập luận ở phần 4 của @thm:spbd-borel-calculus, $B$ giao hoán với mọi $\int g \, dF$, $g$ Borel bị chặn, và do đó với mọi $E(\Omega)$.

::: example ex:spub-diagonal (Toán tử đường chéo)
Cho $(\lambda_n)$ thực và cho $A$ là phép nhân với $\lambda_n$ trên $\ell^2$, với $D(A) = \{ x : \sum \lambda_n^2 |x_n|^2 < \infty \}$. Khi đó $E(\Omega) x = \sum_{\lambda_n \in \Omega} x_n \delta_n$, vì đây là một độ đo giá trị phép chiếu mà tích phân của $\lambda$ theo nó có miền xác định và các giá trị của $A$. Độ đo phổ của $x$ là $\sum_n |x_n|^2 \delta_{\lambda_n}$, và $x \in D(A)$ có nghĩa là mômen bậc hai của nó hữu hạn.
:::

::: pitfall
@thm:spub-spectral cần tính tự liên hợp, không chỉ tính đối xứng. Một toán tử đối xứng đóng mà không tự liên hợp, như bao đóng của $A_c$ trong @ex:sadj-momentum-theta, có một phép biến đổi Cayley là phép đẳng cự nhưng không unita. Nó không bằng $\int \lambda \, dE$ với bất kỳ độ đo giá trị phép chiếu nào, vì các tích phân như vậy là tự liên hợp (@prop:spub-integral).
:::

::: check chk:spub-theorem
1. Tính $\varphi(\sqrt 3)$ và $\psi(e^{i\theta})$ với $0 < \theta < 2\pi$, và kiểm tra rằng $\psi$ thực trên $\mathbb{T} \setminus \{ 1 \}$.
2. Cho $A$ tự liên hợp với $A^2 = I$ trên $D(A) = \mathcal{H}$. Tìm $F$ và $E$ khi $\ker(A - 1)$ và $\ker(A + 1)$ đều khác không.
:::
