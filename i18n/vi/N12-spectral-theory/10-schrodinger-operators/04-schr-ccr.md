---
title: "Các hệ thức giao hoán chính tắc"
source: content/N12-spectral-theory/10-schrodinger-operators/04-schr-ccr.md
source_hash: "952de9a3"
translator: agent
reviewed_by: ""
---

Cho $Q$ là phép nhân với $x$ trên miền xác định tối đại của nó trong $L^2(\mathbb{R})$, và $P = -i \frac{d}{dx}$ trên $H^1(\mathbb{R})$, tức là nhân tử $2\pi\xi$. Cả hai đều tự liên hợp, và trên $\mathcal{S}(\mathbb{R})$
$$ (QP - PQ) f = -i x f' + i (x f)' = i f , \qquad a = \frac{Q + iP}{\sqrt 2} , \qquad H = P^2 + Q^2 . $$
Trong cơ học lượng tử, $Q$ là vị trí và $P$ là động lượng của một hạt trên đường thẳng. Hệ thức $[Q, P] = i$ không có nghiệm bị chặn, theo định lý Wielandt (@thm:ubd-wielandt), và với các toán tử không bị chặn thì nó bỏ qua các miền xác định. Dạng mũ của nó tránh được cả hai vấn đề. Các nhóm là $(e^{itQ} f)(x) = e^{itx} f(x)$ và $(e^{isP} f)(x) = f(x + s)$, vì $P$ là nhân tử $2\pi\xi$ và $e^{2\pi i s\xi}$ là nhân tử của phép tịnh tiến theo $s$. Vậy
$$ (e^{isP} e^{itQ} f)(x) = e^{it(x + s)} f(x + s) = e^{ist} (e^{itQ} e^{isP} f)(x) . $$

::: definition def:schr-ccr (Các hệ thức giao hoán chính tắc)
Các toán tử tự liên hợp $P$ và $Q$ trên một không gian Hilbert $\mathcal{H}$ thỏa mãn **các hệ thức giao hoán chính tắc** ở dạng Weyl nếu
$$ e^{isP} e^{itQ} = e^{ist} e^{itQ} e^{isP} \qquad \text{với mọi } s, t \in \mathbb{R} . $$ {#eq:schr-weyl}
Cặp này là bất khả quy nếu không có không gian con đóng nào khác $0$ và $\mathcal{H}$ bất biến dưới mọi $e^{isP}$ và $e^{itQ}$.
:::

Lấy đạo hàm @eq:schr-weyl theo $s$ và $t$ tại $0$, ở nơi việc này có nghĩa, ta được lại $[Q, P] = i$. Cặp ở trên là bất khả quy, và sai khác một tương đương unita thì nó là cặp duy nhất.

*Định lý Stone-von Neumann.* Cho $P, Q$ là một cặp bất khả quy trên một không gian Hilbert tách được $\mathcal{H}$, thỏa mãn @eq:schr-weyl. Khi đó có một toán tử unita $U : \mathcal{H} \to L^2(\mathbb{R})$ với $U e^{isP} U^{-1} f = f(\cdot + s)$ và $U e^{itQ} U^{-1} f = e^{itx} f$. Một cặp không bất khả quy là một tổng trực giao các bản sao của cặp này.

Von Neumann chứng minh định lý này năm 1931 [@vonneumann1931]; [@hall2013, Chapter 14] có một chứng minh. Nó giải thích vì sao các ma trận của Heisenberg [@heisenberg1925] và các sóng của Schrödinger cho cùng các đáp số. Trong cơ sở $\varphi_n$, @chk:schr-ladder cho $Q$ các phần tử $\sqrt{n/2}$ và $\sqrt{(n+1)/2}$ ở cạnh đường chéo, và $H$ có dạng đường chéo với các phần tử $2n + 1$, đúng như Heisenberg đã tìm ra.

Dao động tử trong $\mathbb{R}^n$ là $H = -\Delta + |x|^2 = \sum_j \big( -\partial_j^2 + x_j^2 \big)$ trên $\mathcal{S}(\mathbb{R}^n)$, một tổng của $n$ bản sao của dao động tử trên đường thẳng. Với một đa chỉ số $k = (k_1, \ldots, k_n)$ có $|k| = k_1 + \cdots + k_n$, đặt $\varphi_k(x) = \varphi_{k_1}(x_1) \cdots \varphi_{k_n}(x_n)$. Khi đó $H \varphi_k = (2|k| + n) \varphi_k$.

::: proposition prop:schr-oscillator-n (Dao động tử trong $n$ chiều)
Bao đóng $\bar H$ của $-\Delta + |x|^2$ trên $\mathcal{S}(\mathbb{R}^n)$ là tự liên hợp, và các $\varphi_k$ lập thành một cơ sở trực chuẩn gồm các vectơ riêng. Phổ của nó là $\{ 2N + n : N \ge 0 \}$, và trị riêng $2N + n$ có bội
$$ \# \{ k : |k| = N \} = \binom{N + n - 1}{n - 1} . $$ {#eq:schr-oscillator-multiplicity}
:::

Chứng minh là @exr:schr-oscillator-n, làm như trong phép chứng minh @prop:spub-oscillator.

::: example ex:schr-degeneracy-three (Sự suy biến trong $\mathbb{R}^3$)
Với $n = 3$, bội của $2N + 3$ là $\binom{N + 2}{2} = \frac{(N + 1)(N + 2)}{2}$: các mức $3, 5, 7, 9$ có các bội $1, 3, 6, 10$ (@fig:schr-degeneracy). Ta có $\varphi_0(x_1)\varphi_0(x_2)\varphi_0(x_3) = \pi^{-3/4} e^{-|x|^2/2}$. Theo @ex:schr-first-hermite, mức $5$ được sinh bởi $x_j e^{-|x|^2/2}$ với $j = 1, 2, 3$, và mức $7$ bởi $(2x_j^2 - 1) e^{-|x|^2/2}$ và $x_i x_j e^{-|x|^2/2}$ với $i < j$. Các phép quay giao hoán với $H$ và bảo toàn mỗi không gian riêng. Dưới tác động của chúng, mức $7$ tách theo $6 = 5 + 1$: các đa thức điều hòa bậc $2$, gồm $x_i x_j$, $x_1^2 - x_2^2$ và $x_1^2 + x_2^2 - 2x_3^2$, cùng với $|x|^2 - \frac32$, mỗi đa thức nhân với $e^{-|x|^2/2}$. @sec:schr-radial giải thích các số $5$ và $1$.
:::

::: figure fig:schr-degeneracy {fig=n12-schr-degeneracy width=0.95}
(a) Các mức $2N + 3$ của dao động tử trong $\mathbb{R}^3$ với $N = 0, \ldots, 3$, mỗi mức có một chấm cho mỗi đa chỉ số $k$ với $|k| = N$: $1, 3, 6, 10$ chấm. (b) Cả $10$ đa chỉ số có $|k| = 3$ được vẽ thành các điểm $(k_1, k_2)$ của một tam giác, ghi nhãn bằng $k_3 = 3 - k_1 - k_2$.
:::

::: check chk:schr-ccr
1. Kiểm tra @eq:schr-weyl cho $P = -i \frac{d}{dx}$ và $Q = x$ trên $f = \varphi_0$ tại $x = 0$.
2. Từ @eq:schr-oscillator-multiplicity, tìm bội của trị riêng $2N + 1$ của dao động tử trong $\mathbb{R}^1$.
:::
