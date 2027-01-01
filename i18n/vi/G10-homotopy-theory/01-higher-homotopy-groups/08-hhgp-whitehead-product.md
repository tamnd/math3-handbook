---
title: "Tích smash và tích Whitehead"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/08-hhgp-whitehead-product.md
source_hash: "6b4cb8a1"
translator: agent
reviewed_by: ""
---

Mặt xuyến $S^1 \times S^1$ là tổng nêm $S^1 \vee S^1$ với một ô $2$ chiều được dán dọc theo vòng $a b a^{-1} b^{-1}$. Tương tự, $S^k \times S^l$ là $S^k \vee S^l$ với một ô $(k + l)$ chiều được dán vào. Ánh xạ dán của nó, hợp với hai ánh xạ từ các mặt cầu, cho một tích của các lớp đồng luân, đó là tích Whitehead. Mục này định nghĩa tích đó và dùng bất biến Hopf để chỉ ra rằng $[\iota_n, \iota_n] \ne 0$ với $n$ chẵn.

## Tích smash

::: definition def:hhgp-smash (Tích smash) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $X$ và $Y$ là các không gian với các điểm $x_0$ và $y_0$, và cho $X \vee Y = X \times \{ y_0 \} \cup \{ x_0 \} \times Y$. **Tích smash** $X \wedge Y$ là không gian thương $(X \times Y) / (X \vee Y)$, với ảnh của $X \vee Y$ làm điểm gốc. Ta viết $x \wedge y$ cho ảnh của $(x, y)$.
:::

::: proposition prop:hhgp-smash-spheres (Tích smash của các mặt cầu) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $k, l \ge 1$. Có một phép đồng phôi $S^k \wedge S^l \to S^{k+l}$ với $\varphi_k(a) \wedge \varphi_l(b) \mapsto \varphi_{k+l}(a, b)$ với $a \in I^k$ và $b \in I^l$.
:::

::: proof
Ánh xạ $\varphi_k \times \varphi_l \colon I^k \times I^l \to S^k \times S^l$ liên tục và toàn ánh, từ một không gian compact vào một không gian Hausdorff. Vậy nó là một ánh xạ đóng (@thm:tcpt-homeomorphism) và là một ánh xạ thương (@prop:spq-closed-surjection). Hợp nó tiếp với ánh xạ thương lên $S^k \wedge S^l$. Ánh xạ hợp là một ánh xạ thương, và nó co đúng tập $\partial I^k \times I^l \cup I^k \times \partial I^l = \partial I^{k+l}$ về một điểm. Theo @lem:hhgp-cube-sphere, $\varphi_{k+l}$ là một ánh xạ thương làm điều tương tự. Vậy @thm:spq-quotient-universal, áp dụng theo cả hai chiều, cho phép đồng phôi.
:::

Với $k = 0$, cho $S^0 = \{ s_0, s_1 \}$. Khi đó $S^0 \wedge Y$ là $\{ s_1 \} \times Y$ với $(s_1, y_0)$ làm điểm gốc, một bản sao của $Y$. Với $X = S^1 = I / \partial I$, chứng minh trên chỉ ra theo cùng cách rằng $S^1 \wedge S^l \cong \Sigma S^l$. Vậy phép treo rút gọn của một mặt cầu là một tích smash với $S^1$.

## Tích Whitehead

Ta cố định một quy ước cho ánh xạ dán. Cho $m \ge 2$. Chứng minh của @lem:hhgp-cube-sphere cho một phép đồng phôi $\kappa_m \colon I^m \to D^m$, $\kappa_m(s) = (\| u \|_\infty / |u|) \, u$ với $u = 2 s - \mathbb{1}$, ánh xạ này gửi $\partial I^m$ lên $S^{m-1}$. Cho $R_m$ là phép quay của $\mathbb{R}^m$ đưa $e_1$ đến $\mathbb{1} / \sqrt{m}$ trong mặt phẳng của hai vectơ này và giữ cố định các vectơ trực giao với mặt phẳng này. Đặt
$$ \chi_m = \kappa_m^{-1} \circ R_m \colon S^{m-1} \to \partial I^m . $$ {#eq:hhgp-chi}
Nó là một phép đồng phôi với $\chi_m(s_0) = \mathbb{1}$, đỉnh $(1, \ldots, 1)$.

Cho $k, l \ge 1$, và cho $f \colon (I^k, \partial I^k) \to (X, x_0)$ và $g \colon (I^l, \partial I^l) \to (X, x_0)$. Định nghĩa $W_{f, g} \colon \partial I^{k+l} \to X$ bởi
$$ W_{f, g}(a, b) = \begin{cases} g(b) & \text{nếu } a \in \partial I^k , \\ f(a) & \text{nếu } b \in \partial I^l . \end{cases} $$
Nếu cả hai điều kiện cùng đúng thì cả hai dòng đều cho $x_0$. Vậy $W_{f, g}$ liên tục theo @thm:tmap-pasting, và $W_{f, g}(\mathbb{1}) = x_0$.

::: definition def:hhgp-whitehead-product (Tích Whitehead) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $\alpha = [f] \in \pi_k(X, x_0)$ và $\beta = [g] \in \pi_l(X, x_0)$ với $k, l \ge 1$. **Tích Whitehead** $[\alpha, \beta] \in \pi_{k+l-1}(X, x_0)$ là lớp của ánh xạ bảo toàn điểm gốc $W_{f, g} \circ \chi_{k+l} \colon S^{k+l-1} \to X$, đọc trong $\pi_{k+l-1}$ nhờ @lem:hhgp-cube-sphere.
:::

Các đồng luân của $f$ và $g$ cho một đồng luân của $W_{f, g}$ giữ $\mathbb{1}$ tại $x_0$. Vậy $[\alpha, \beta]$ chỉ phụ thuộc vào $\alpha$ và $\beta$.

Với $k = l = 1$, cho một điểm chạy một lần quanh $S^1$ từ $s_0$. Khi đó $\chi_2$ chạy quanh hình vuông từ đỉnh $(1, 1)$ đến $(0, 1)$, $(0, 0)$, $(1, 0)$ rồi trở lại. Trên bốn cạnh này, $W_{f, g}$ lần lượt là $\bar{f}$, $\bar{g}$, $f$ và $g$. Vậy $W_{f, g} \circ \chi_2$ là một phép tham số hóa lại của $\bar{f} \cdot \bar{g} \cdot f \cdot g$, và $[\alpha, \beta] = \alpha^{-1} \beta^{-1} \alpha \beta$ là một hoán tử.

Bây giờ ta so sánh định nghĩa với ánh xạ dán của ô cao nhất của $S^k \times S^l$. Cho $f' \colon S^k \to X$ và $g' \colon S^l \to X$ là các ánh xạ bảo toàn điểm gốc với $f = f' \circ \varphi_k$ và $g = g' \circ \varphi_l$. Ánh xạ $\Phi = (\varphi_k \times \varphi_l) \circ \kappa_{k+l}^{-1} \colon D^{k+l} \to S^k \times S^l$ là một ánh xạ đặc trưng của ô cao nhất của $S^k \times S^l$, và nó gửi $S^{k+l-1}$ vào $S^k \vee S^l$. Với $a \in \partial I^k$ ta có $(\varphi_k \times \varphi_l)(a, b) = (s_0, \varphi_l(b))$, nên $W_{f, g} = (f' \vee g') \circ (\varphi_k \times \varphi_l)$ trên $\partial I^{k+l}$. Do đó $[\alpha, \beta]$ là lớp của $(f' \vee g') \circ \Phi \circ R_{k+l}$: ánh xạ dán của ô cao nhất, theo quy ước của ta, hợp với $f' \vee g'$.

## Các không gian có một ô cao nhất

Bất biến Hopf cần đối đồng điều của các không gian tạo ra bằng cách dán các ô. Một bổ đề phục vụ mọi trường hợp của mục này. Cho $m \ge 2$, cho $A$ là một không gian, cho $r \ge 1$, và cho $\psi_1, \ldots, \psi_r \colon \partial I^m \to A$ là các ánh xạ. Cho $X$ là không gian thương của $A \sqcup I^m \sqcup \cdots \sqcup I^m$, với $r$ hình lập phương, đồng nhất mỗi điểm $s \in \partial I^m$ của hình lập phương thứ $j$ với $\psi_j(s)$. Viết $\Phi_j \colon I^m \to X$ cho ánh xạ của hình lập phương thứ $j$, $i \colon A \to X$ cho phép nhúng và $\pi \colon X \to X / A$ cho ánh xạ thương. Một tập đóng $F \subseteq A$ có nghịch ảnh đóng $F \sqcup \psi_1^{-1}(F) \sqcup \cdots \sqcup \psi_r^{-1}(F)$, nên $i$ là một phép đồng phôi lên một không gian con đóng. Không gian $X / A$ là tổng nêm của $r$ bản sao của $I^m / \partial I^m \cong S^m$. Cho $\varrho_j \colon X / A \to I^m / \partial I^m$ co các bản sao còn lại, và cho $z$ sinh ra $H^m(I^m / \partial I^m)$.

::: lemma lem:hhgp-top-cell (Dán các ô cao nhất) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Trong tình huống này, giả sử rằng $H_m(A) = H_{m-1}(A) = 0$.

1. Ánh xạ $\pi^* \colon H^m(X / A) \to H^m(X)$ là một đẳng cấu, và $\varrho_1^* z, \ldots, \varrho_r^* z$ là một cơ sở của $H^m(X / A) \cong \mathbb{Z}^r$.
2. Nếu $k \le m - 2$ và $H_{k-1}(A)$ tự do thì $i^* \colon H^k(X) \to H^k(A)$ là một đẳng cấu.
:::

::: proof
Trước hết, $(X, A)$ là một cặp tốt. Cho $c$ là tâm của $I^m$, cho $m(s) = 2 \| s - c \|_\infty$, và cho $\rho_t(s) = c + \min(1 + t, 1 / m(s)) (s - c)$, với $\rho_t(c) = c$. Khi đó $\rho_t$ giữ cố định $\partial I^m$, nó gửi lớp vỏ $\{ m(s) \ge \frac12 \}$ vào chính nó, và $\rho_1$ gửi lớp vỏ lên $\partial I^m$. Cho $G_t$ là ánh xạ đồng nhất trên $A$ và $G_t(\Phi_j(s)) = \Phi_j(\rho_t(s))$. Đây là một đồng luân của $X$ theo @cor:htpy-quotient-homotopy. Cho $V$ là hợp của $A$ và các ảnh của các lớp vỏ, một tập đóng. Đồng luân $G_t$ gửi $V$ vào $V$ và giữ cố định $A$, và $G_1(V) = A$. Vậy $A$ là một co rút biến dạng của $V$. Phần trong của $V$ chứa hợp của $A$ và các ảnh của $\{ m(s) > \frac12 \}$, tập này mở và chứa $A$.

Theo @prop:exc-good-pair-quotient, $\pi$ cảm sinh các đẳng cấu $H_k(X, A) \to \tilde{H}_k(X / A)$. Theo @eq:exc-wedge và @thm:exc-spheres, $\tilde{H}_k(X / A)$ là $\mathbb{Z}^r$ với $k = m$, với các ảnh của $r$ hạng tử làm cơ sở, và là $0$ với $k \ne m$. Bây giờ hãy đọc dãy khớp dài của cặp $(X, A)$.

1. Từ $H_m(A) = H_{m-1}(A) = 0$ ta được rằng $H_m(X) \to H_m(X, A)$ là một đẳng cấu và $H_{m-1}(X) = 0$. Vậy $\pi_* \colon H_m(X) \to \tilde{H}_m(X / A)$ là một đẳng cấu, và $H_{m-1}(X) = H_{m-1}(X / A) = 0$. Theo @thm:coh-uct và phần 1 của @prop:coh-ext-cyclic, phép lấy giá trị $H^m(Z) \to \operatorname{Hom}(H_m(Z), \mathbb{Z})$ là một đẳng cấu tự nhiên với $Z = X$ và $Z = X / A$. Vậy $\pi^*$ là một đẳng cấu. Lớp $\varrho_j^* z$ nhận giá trị $\pm 1$ trên phần tử sinh của hạng tử thứ $j$ và $0$ trên các hạng tử còn lại, vì $\varrho_j$ là hằng trên các bản sao còn lại. Vậy các lớp này tạo thành một cơ sở.
2. Với $k \le m - 2$, các nhóm $H_{k+1}(X, A)$, $H_k(X, A)$ và $H_{k-1}(X, A)$ bằng $0$. Vậy $i_*$ là một đẳng cấu trên $H_k$ và trên $H_{k-1}$, và $H_{k-1}(X)$ tự do. Các đẳng cấu tự nhiên $H^k(Z) \cong \operatorname{Hom}(H_k(Z), \mathbb{Z})$ với $Z = A, X$ bây giờ chỉ ra rằng $i^*$ là một đẳng cấu.
:::

## Bất biến Hopf có dấu

G5 định nghĩa bất biến Hopf sai khác một dấu (@def:cup-hopf-invariant). Một công thức tổng cần đến dấu, nên ta cố định nó. Cho $n \ge 2$, cho $W = I^{2n-1} / \partial I^{2n-1}$ với điểm gốc $*$, sao cho $W \cong S^{2n-1}$ theo @lem:hhgp-cube-sphere, và cho $F \colon W \to S^n$ là một ánh xạ bảo toàn điểm gốc. Nón ánh xạ rút gọn $C_F$ là không gian thương của $S^n \sqcup (I \times W)$ đồng nhất $(0, w)$ với $F(w)$ và co $\{ 1 \} \times W \cup I \times \{ * \}$ về $s_0$. Khi đó $C_F / S^n = \Sigma W$. Ta viết $[t, w]$ cho các điểm của nón, $i \colon S^n \to C_F$ cho phép nhúng và $\pi \colon C_F \to \Sigma W$ cho ánh xạ thương.

Ánh xạ $I \times I^{2n-1} \to I \times W$ là một ánh xạ thương theo @lem:htpy-quotient-product. Vậy $C_F$ là một không gian như trong @lem:hhgp-top-cell với $A = S^n$, $m = 2n$ và $r = 1$. Ánh xạ $\psi$ là $F$ trên mặt $t = 0$ và là $s_0$ trên phần còn lại của biên. Vì $n \ge 2$, các nhóm $H_{2n}(S^n)$, $H_{2n-1}(S^n)$ và $H_{n-1}(S^n)$ bằng $0$. Vậy $i^*$ là một đẳng cấu trên $H^n$, và $\pi^*$ là một đẳng cấu trên $H^{2n}$. Cố định một phần tử sinh $z$ của $H^{2n}(\Sigma W)$ một lần cho tất cả.

::: definition def:hhgp-hopf-invariant (Bất biến Hopf có dấu) {lean="none: định nghĩa dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $a \in H^n(C_F)$ có hạn chế là một phần tử sinh của $H^n(S^n)$, và cho $b = \pi^* z$. Số nguyên $H(F)$ với $a \smile a = H(F) \, b$ là bất biến Hopf của $F$. Với $f \colon (I^{2n-1}, \partial I^{2n-1}) \to (S^n, s_0)$ ta đặt $H(f) = H(\hat{f})$, trong đó $\hat{f} \colon W \to S^n$ là ánh xạ cảm sinh.
:::

Cách chọn còn lại của $a$ là $-a$, có cùng bình phương, nên $H(F)$ chỉ phụ thuộc vào $F$ và $z$.

$H$ này là bất biến Hopf của G5, sai khác một dấu. Cho $h = F \circ \bar{\varphi}_{2n-1}^{-1} \colon S^{2n-1} \to S^n$, và cho $C'_h = S^n \cup_h D^{2n}$ là không gian của G5. Viết các điểm của $D^{2n}$ dưới dạng $(1 - t) y$ với $y \in S^{2n-1}$. Quy tắc $(1 - t) y \mapsto [t, \bar{\varphi}_{2n-1}^{-1}(y)]$ và ánh xạ đồng nhất của $S^n$ cho một ánh xạ $Q \colon C'_h \to C_F$. Trên các không gian thương, $Q$ cảm sinh ánh xạ $p \colon S W \to \Sigma W$ của @prop:hhgp-reduced-unreduced, sau phép đồng phôi $D^{2n} / S^{2n-1} \cong S W$ cho bởi $u = 2t - 1$. Ở đây $W$ là một phức CW với các ô $*$ và $e^{2n-1}$, nên $p$ là một tương đương đồng luân. Theo @lem:hhgp-top-cell cho $C'_h$, với hình lập phương $\kappa_{2n}$, lớp $Q^* b$ sinh ra $H^{2n}(C'_h)$, và $Q^* a$ có hạn chế là một phần tử sinh của $H^n(S^n)$. Vậy $Q^*(a \smile a) = H(F) \, Q^* b$ chỉ ra rằng $H(F) = \pm H(h)$ theo nghĩa của G5. Đặc biệt, $H(F) \ne 0$ kéo theo $F$ không đồng luân không, theo @prop:cup-hopf-basic.

Với $n = 2$, đồng nhất $\mathbb{C}P^1$ với $S^2$ bằng một phép đồng phôi gửi $[1 : 0]$ thành $s_0$, sao cho ánh xạ Hopf $\eta$ của @eq:hhgp-hopf-map bảo toàn điểm gốc. Theo @thm:cup-hopf-map, $H(\eta) = \pm 1$, và ta chọn $z$ với $n = 2$ sao cho $H(\eta) = 1$. Một ánh xạ $S^{2n-1} \to S^n$ không bảo toàn điểm gốc cũng có một bất biến Hopf. Lớp tự do của nó chứa một ánh xạ bảo toàn điểm gốc, và vì $S^n$ đơn liên, @prop:hhgp-free-classes nói rằng lớp tự do này là một lớp bảo toàn điểm gốc. Theo tính bất biến trong @prop:hhgp-hopf-homomorphism dưới đây, mọi ánh xạ thuộc lớp đó có cùng $H$.

## Bất biến Hopf của một tích Whitehead

::: proposition prop:hhgp-whitehead-hopf (Bình phương Whitehead của ánh xạ đồng nhất) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 2$ chẵn. Khi đó $H([\iota_n, \iota_n]) = \pm 2$.
:::

Sách chỉ chứng minh $\pm 2$. Dấu phụ thuộc vào cách chọn $\chi_{2n}$ và $z$, và ta không tính nó.

::: proof
Cho $w = W_{\varphi_n, \varphi_n} \circ \chi_{2n}$ và cho $C'_w = S^n \cup_w D^{2n}$, với phép nhúng $i$ và ánh xạ thương $\pi_C$. Cho $P = S^n \times S^n$ với $A = S^n \vee S^n$, và cho $\nabla \colon S^n \vee S^n \to S^n$ là ánh xạ đồng nhất trên mỗi bản sao. Theo chứng minh của @prop:hhgp-smash-spheres, $P$ là không gian thương của $A \sqcup I^{2n}$ theo ánh xạ $\varphi_n \times \varphi_n$. Định nghĩa $\Psi \colon P \to C'_w$ là $i \circ \nabla$ trên $A$ và là $s \mapsto R_{2n}^{-1} \kappa_{2n}(s) \in D^{2n}$ trên hình lập phương. Với $s \in \partial I^{2n}$, điểm $y = R_{2n}^{-1} \kappa_{2n}(s)$ có $\chi_{2n}(y) = s$, nên nó được dán với $w(y) = \nabla((\varphi_n \times \varphi_n)(s))$. Hai quy tắc khớp nhau, và $\Psi$ liên tục theo @thm:spq-quotient-universal.

Cả $P$ và $C'_w$ đều là các không gian như trong @lem:hhgp-top-cell với $m = 2n$ và $r = 1$. Ở đây $H_k(S^n \vee S^n) = 0$ với $k = 2n, 2n - 1$ theo @eq:exc-wedge, vì $n \ge 2$. Ánh xạ $\Psi$ cảm sinh một phép đồng phôi $\bar{\Psi} \colon P / A \to C'_w / S^n$, vì cả hai đều là $I^{2n} / \partial I^{2n}$. Cho $b = \pi_C^* z'$ với một phần tử sinh $z'$. Khi đó $\Psi^* b = \pi_P^* \bar{\Psi}^* z'$ sinh ra $H^{2n}(P)$ theo phần 1 của bổ đề.

Cho $u$ sinh ra $H^n(S^n)$, cho $x = p_1^* u$ và $y = p_2^* u$ với các phép chiếu $p_1, p_2$, và cho $j_1, j_2 \colon S^n \to P$ là các phép nhúng thành $S^n \times \{ s_0 \}$ và $\{ s_0 \} \times S^n$. Theo @thm:cup-kunneth, $x$ và $y$ tạo thành một cơ sở của $H^n(P)$, lớp $x y = u \times u$ sinh ra $H^{2n}(P)$, và $x^2 = p_1^*(u^2) = 0$, $y^2 = 0$. Ánh xạ $(j_1^*, j_2^*)$ gửi $x$ thành $(u, 0)$ và $y$ thành $(0, u)$. Cho $a$ có hạn chế là $u$ trên $S^n$. Vì $\Psi j_1 = \Psi j_2 = i$, ta được $j_1^* \Psi^* a = j_2^* \Psi^* a = u$, nên $\Psi^* a = x + y$. Vì $n$ chẵn, $y x = (-1)^{n^2} x y = x y$ theo @thm:cup-commutative. Vậy
$$ \Psi^*(a \smile a) = (x + y)^2 = 2 x y . $$
Với $a \smile a = H b$ và $\Psi^* b = \pm x y$, điều này cho $H = \pm 2$ đối với bất biến của G5. Theo phép so sánh ở trên, $H(w) = \pm 2$.
:::

Sau Chương 2 và Chương 3: phân thớ Hopf cho $\pi_3(S^2) \cong \pi_3(S^3)$, và Mục 3.5 cho $\pi_3(S^3) \cong \mathbb{Z}$. Vì $H(\eta) = 1$, khi đó $H$ là một đẳng cấu, và mệnh đề cho $[\iota_2, \iota_2] = \pm 2 \eta$.

## Bất biến Hopf là một đồng cấu

Cho $F, F' \colon W \to S^n$ là các ánh xạ bảo toàn điểm gốc và $\Theta \colon C_F \to C_{F'}$ là một ánh xạ với $\Theta \circ i = i$. Khi đó $\Theta$ gửi $S^n$ vào $S^n$, nên nó cảm sinh $\bar{\Theta} \colon \Sigma W \to \Sigma W$ với $\bar{\Theta} \pi = \pi \Theta$.

::: lemma lem:hhgp-cone-map (Ánh xạ giữa các nón ánh xạ) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Trong tình huống này, nếu $\bar{\Theta}^* z = d z$ thì $H(F) = d \, H(F')$.
:::

::: proof
Cho $a'$ và $b' = \pi^* z$ là các lớp của $C_{F'}$. Khi đó $i^* \Theta^* a' = i^* a'$ sinh ra $H^n(S^n)$, nên $\Theta^* a' = \pm a$, vì $i^*$ là một đẳng cấu. Ngoài ra $\Theta^* b' = \Theta^* \pi^* z = \pi^* \bar{\Theta}^* z = d b$. Vậy $a \smile a = \Theta^*(a' \smile a') = H(F') \, \Theta^* b' = d \, H(F') \, b$.
:::

::: proposition prop:hhgp-hopf-homomorphism (Bất biến Hopf là một đồng cấu) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 2$. Khi đó $H(f)$ chỉ phụ thuộc vào lớp của $f$ trong $\pi_{2n-1}(S^n, s_0)$, và $H \colon \pi_{2n-1}(S^n, s_0) \to \mathbb{Z}$ là một đồng cấu.
:::

::: proof
*Tính bất biến.* Cho $K \colon W \times I \to S^n$ là một đồng luân bảo toàn điểm gốc từ $F$ đến $F'$. Định nghĩa $\Theta \colon C_F \to C_{F'}$ là ánh xạ đồng nhất trên $S^n$, là $[t, w] \mapsto K(w, 2t)$ với $t \le \frac12$, và là $[t, w] \mapsto [2t - 1, w]$ với $t \ge \frac12$. Tại $t = 0$, quy tắc thứ nhất cho $F(w)$; tại $t = \frac12$, cả hai quy tắc cho $F'(w) = [0, w]$; và tập bị co đi đến $s_0$. Vậy $\Theta$ được định nghĩa tốt và liên tục. Nó cảm sinh $\bar{\Theta}(t \wedge w) = \max(2t - 1, 0) \wedge w$, ánh xạ này đồng luân với ánh xạ đồng nhất qua $t \wedge w \mapsto \max(\frac{t - \lambda / 2}{1 - \lambda / 2}, 0) \wedge w$. Vậy $\bar{\Theta}^* z = z$, và $H(F) = H(F')$ theo @lem:hhgp-cone-map.

*Tổng.* Cho $f$ và $g$ đại diện cho hai lớp, với $F = \hat{f}$ và $G = \hat{g}$. Theo chứng minh của @prop:hhgp-spheres, $\widehat{f + g} = (F \vee G) \circ p$ với ánh xạ bóp $p \colon W \to W \vee W$, và $r_j \circ p$ đồng luân bảo toàn điểm gốc với ánh xạ đồng nhất với $j = 1, 2$. Cho $Y$ là $S^n$ với hai nón rút gọn trên $W$ được dán vào bởi $F$ và bởi $G$. Nó là một không gian như trong @lem:hhgp-top-cell với $r = 2$, và $Y / S^n = \Sigma W \vee \Sigma W$. Cho $b_j = \pi_Y^* \varrho_j^* z$, một cơ sở của $H^{2n}(Y)$, và cho $a_Y$ có hạn chế là một phần tử sinh $u$ của $H^n(S^n)$. Viết $a_Y \smile a_Y = x b_1 + y b_2$.

Cho $k_F \colon C_F \to Y$ là phép nhúng của nón thứ nhất. Khi đó $\pi_Y k_F = \iota_1 \pi$ với phép nhúng $\iota_1$ của bản sao thứ nhất của $\Sigma W$. Vậy $k_F^* b_1 = \pi^* (\varrho_1 \iota_1)^* z = b$ và $k_F^* b_2 = 0$, vì $\varrho_2 \iota_1$ là hằng. Ngoài ra $k_F^* a_Y$ có hạn chế là $u$. Vậy áp dụng $k_F^*$ vào bình phương cho $x = H(F)$, và tương tự $y = H(G)$.

Cho $\Theta \colon C_{(F \vee G) \circ p} \to Y$ là ánh xạ đồng nhất trên $S^n$ và $[t, w] \mapsto [t, w']$ trong nón thứ $j$ khi $p(w) = w'$ nằm trong bản sao thứ $j$. Nó cảm sinh $\bar{\Theta}(t \wedge w) = t \wedge p(w)$, nên $\varrho_j \bar{\Theta}$ là $t \wedge w \mapsto t \wedge r_j p(w)$, ánh xạ này đồng luân với ánh xạ đồng nhất. Vậy $\Theta^* b_j = b$ với $j = 1, 2$, và $\Theta^* a_Y$ có hạn chế là $u$. Áp dụng $\Theta^*$ vào bình phương cho $H(f + g) \, b = (x + y) \, b$. Vậy $H(f + g) = H(f) + H(g)$.
:::

Chứng minh đi theo ý của [@hatcher2002, Proposition 4B.1], với các nón rút gọn thay cho các ô.

::: corollary cor:hhgp-z-summand (Một hạng tử trực tiếp Z) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 2$ chẵn. Khi đó $\pi_{2n-1}(S^n)$ có một hạng tử trực tiếp đẳng cấu với $\mathbb{Z}$.
:::

::: proof
Ảnh của $H$ là một nhóm con $d \mathbb{Z}$ của $\mathbb{Z}$, và nó chứa $\pm 2$ theo @prop:hhgp-whitehead-hopf. Vậy $d = 1$ hoặc $d = 2$, và $H / d$ là một đồng cấu lên $\mathbb{Z}$. Chọn $\gamma$ với $H(\gamma) = d$. Khi đó mỗi $\alpha$ bằng $(\alpha - k \gamma) + k \gamma$ với $k = H(\alpha) / d$, và $\pi_{2n-1}(S^n) = \ker H \oplus \mathbb{Z} \gamma$ với $\mathbb{Z} \gamma \cong \mathbb{Z}$.
:::

Đây là [@hatcher2002, Corollary 4B.2].

## Ánh xạ hợp

::: lemma lem:hhgp-hopf-composite (Hợp với một ánh xạ bậc d) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 2$, cho $F \colon W \to S^n$ là một ánh xạ bảo toàn điểm gốc, và cho $G \colon W \to W$ là một ánh xạ bảo toàn điểm gốc có bậc $d$. Khi đó $H(F \circ G) = d \, H(F)$.
:::

::: proof
Ánh xạ đồng nhất của $S^n$ và $[t, w] \mapsto [t, G(w)]$ cho một ánh xạ $\Theta \colon C_{F \circ G} \to C_F$. Nó được định nghĩa tốt, vì $[0, w] \sim F(G(w))$ đi đến $[0, G(w)] \sim F(G(w))$, và $G(*) = *$. Nó cảm sinh $\bar{\Theta} = \Sigma G$. Cho $S G[w, u] = [G(w), u]$ trên $S W$. Khi đó $p \circ S G = \Sigma G \circ p$ với tương đương đồng luân $p$ của @prop:hhgp-reduced-unreduced, và $S G$ có bậc $d$ theo phần 5 của @thm:cell-degree-properties. Theo @thm:coh-uct, nó nhân $H^{2n}(S W)$ với $d$. Vậy $p^* (\Sigma G)^* z = d \, p^* z$, và $(\Sigma G)^* z = d z$, vì $p^*$ là một đẳng cấu. Bây giờ áp dụng @lem:hhgp-cone-map.
:::

Vì mọi lớp $b$ trong sách này đều đến từ một phần tử sinh $z$ duy nhất, bổ đề cho một đẳng thức. Với các cách chọn $b$ độc lập cho hai nón, như trong G5, nó cho $H(F \circ G) = \pm d \, H(F)$. Bổ đề là [@hatcher2002, Section 4.B, Exercise 1].

::: example ex:hhgp-hopf-ab (Các ánh xạ [z^a : w^b])
Cho $a, b \ge 1$ và $g_{a,b}(z, w) = [z^a : w^b]$ trên $S^3 \subseteq \mathbb{C}^2$. Khi đó $g_{a,b} = \eta \circ k_{a,b}$ với $k_{a,b}(z, w) = (z^a, w^b) / |(z^a, w^b)|$, và $k_{a,b}(s_0) = s_0$. Ta chỉ ra $\deg k_{a,b} = a b$, để $H(g_{a,b}) = a b \, H(\eta) = a b$ theo @lem:hhgp-hopf-composite.

Một quy tắc cho các đồng luân. Cho $P_0, P_1 \colon S^m \to \mathbb{R}^{m+1} \setminus 0$ là các ánh xạ, và chia các tọa độ thành các khối. Giả sử rằng tại mỗi điểm, mỗi khối của $P_1$ là một bội dương của cùng khối đó của $P_0$, hoặc cả hai khối bằng $0$. Khi đó $(1 - \lambda) P_0 + \lambda P_1$ không bao giờ bằng $0$, nên $P_0 / |P_0|$ và $P_1 / |P_1|$ đồng luân.

Cho $e_a(z) = z^a$ trên $S^1$, có bậc $a$ theo ví dụ sau @lem:cell-local-sum. Trên $S^2 \subseteq \mathbb{C} \times \mathbb{R}$, phép treo của G5 là $S e_a(z, x) = (|z|^{1-a} z^a, x)$, với giá trị $(0, x)$ tại $z = 0$. Quy tắc với các khối $z$ và $x$ chỉ ra rằng $m_a(z, x) = (z^a, x) / |(z^a, x)|$ đồng luân với $S e_a$, nên $\deg m_a = a$ theo phần 5 của @thm:cell-degree-properties. Trên $S^3 \subseteq \mathbb{C} \times \mathbb{R} \times \mathbb{R}$, với $w = x + i y$, phép treo $S m_a$ có các khối là các bội dương của $z^a$, $x$ và $y$. Quy tắc chỉ ra $k_{a,1} \simeq S m_a$, nên $\deg k_{a,1} = a$. Với $\tau(z, w) = (w, z)$ ta có $k_{1,b} = \tau k_{b,1} \tau$, nên $\deg k_{1,b} = (\deg \tau)^2 \, b = b$. Cuối cùng, $k_{a,1} \circ k_{1,b}$ có các khối $z$ và $w$ bằng các bội dương của $z^a$ và $w^b$. Vậy $k_{a,b} \simeq k_{a,1} \circ k_{1,b}$, và $\deg k_{a,b} = a b$.
:::

::: check chk:hhgp-whitehead-product
1. Chỉ ra rằng $S^1 \wedge S^1$ là một mặt cầu, và mô tả ảnh của $S^1 \vee S^1$.
2. Dùng @prop:hhgp-hopf-homomorphism và @ex:hhgp-hopf-ab để tìm $H(g_{2,3} + \eta)$.
3. Vì sao chứng minh của @prop:hhgp-whitehead-hopf cần $n$ chẵn? @prop:cup-hopf-basic nói gì với $n$ lẻ?
:::
