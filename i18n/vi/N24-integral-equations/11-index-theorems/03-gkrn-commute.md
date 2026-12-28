---
title: "Hai ký hiệu"
source: content/N24-integral-equations/11-index-theorems/03-gkrn-commute.md
source_hash: "3742b30b"
translator: agent
reviewed_by: ""
---

Theo @prop:tplz-product, nói chung các toán tử $T(ab)$ và $T(a) T(b)$ khác nhau. Mục này chỉ ra rằng hiệu của chúng không ảnh hưởng đến chỉ số nếu một trong hai ký hiệu liên tục. Vậy các toán tử Toeplitz có ký hiệu liên tục, modulo các toán tử compact, cũng đơn giản như các hàm liên tục trên đường tròn.

## Sai số là compact

Ta nhắc lại rằng $T(a) f = P(af)$ và $H(a) f = P(a \cdot Jf)$ với $f \in H^2$, trong đó $P$ là phép chiếu từ $L^2(\mathbb{T})$ lên $H^2$ và $(Jf)(z) = z^{-1} f(z^{-1})$. Toán tử $J$ biến $z^k$ thành $z^{-1-k}$. Vậy $J^2 = I$ và $I - P = JPJ$. Đặt $S = 2P - I$. Toán tử này là $+1$ trên $H^2$ và là $-1$ trên các lũy thừa âm của $z$. Theo @eq:plem-circle, đó là toán tử Cauchy kỳ dị của đường tròn đơn vị.

::: proposition prop:gkrn-semicommutator (Tích modulo các toán tử compact) {lean="none: thư viện không có toán tử Toeplitz và toán tử Hankel"}
Cho $a, b \in L^\infty(\mathbb{T})$.

1. Nếu $a$ hoặc $b$ liên tục, thì $T(a) T(b) - T(ab)$ và $T(a) T(b) - T(b) T(a)$ là các toán tử compact trên $H^2$.
2. Nếu $a$ liên tục, thì $aP - Pa$ và $aS - Sa$ là các toán tử compact trên $L^2(\mathbb{T})$.
:::

::: proof
1. Hiệu thứ nhất là $-H(a) H(\tilde b)$. Hiệu này compact theo @cor:tplz-product-error. Điều kiện đối xứng theo $a$ và $b$, nên $T(b) T(a) - T(ab)$ cũng compact. Ta trừ hai hiệu cho nhau.

2. Ta tách $aP - Pa$ thành hai phần:
$$ aP - Pa = (I - P) a P - P a (I - P) . $$ {#eq:gkrn-two-corners}
Vì $I - P = JPJ$, ta có $P a (I - P) = (P a J P) \, J$. Toán tử $PaJP$ là $H(a)$ trên $H^2$ và là 0 trên phần bù, nên nó compact (@prop:tplz-hankel-compact). Do đó $P a (I - P)$ compact. Phần kia, $(I - P) a P$, là toán tử liên hợp của $P \overline{a} (I - P)$, và $\overline{a}$ liên tục. Vậy phần này compact theo @thm:fred-schauder. Cuối cùng, $aS - Sa = 2(aP - Pa)$.
:::

Phần 2 là khẳng định của @lem:siec-commutator cho đường tròn. Ở đó chứng minh dùng một nhân, trên một đường cong tổng quát. Ở đây lý do nằm trong ma trận. Hai phần trong @eq:gkrn-two-corners là hai góc của ma trận vô hạn về cả hai phía $(a_{j-k})$, tại đó một chỉ số âm và chỉ số kia không âm. Với một đa thức lượng giác, các góc này chỉ có hữu hạn phần tử khác 0. @fig:gkrn-corner cho thấy điều tương tự với ma trận của $T(ab) - T(a)T(b)$.

::: figure fig:gkrn-corner {fig=n24-gkrn-corner width=0.85}
Mười sáu hàng đầu và mười sáu cột đầu của $T(ab) - T(a) T(b)$ trên thang lôgarit. Bên trái: $a = b = \frac{1}{1.4 - \cos\theta}$, một ký hiệu giải tích. Bên phải: $a = b = 1$ trên nửa trên của đường tròn và $-1$ trên nửa dưới, như trong @ex:gkrn-two-jumps. Ở bên trái, các phần tử giảm theo một thừa số cố định từ hàng này sang hàng tiếp theo. Ở bên phải, chúng giảm chậm. Các ô trắng là các phần tử nhỏ hơn $10^{-4}$ ở hình bên trái, và là các phần tử bằng 0 ở hình bên phải.
:::

::: example ex:gkrn-two-jumps (Hai ký hiệu có bước nhảy)
Cho $a = 1$ trên nửa trên của đường tròn và $a = -1$ trên nửa dưới. Khi đó $a_k = \frac{2}{\pi i k}$ với $k$ lẻ, và $a_k = 0$ với $k$ chẵn. Ta có $a^2 = 1$ và $\tilde a = -a$. Vậy
$$ I - T(a)^2 = H(a) H(\tilde a) = -H(a)^2 = \frac{4}{\pi^2} R^2 , $$ {#eq:gkrn-two-jumps}
trong đó ma trận $R$ có phần tử $\frac{1}{j+k+1}$ nếu $j + k$ chẵn, và phần tử 0 trong trường hợp còn lại. Lấy các vectơ đơn vị $f_n = n^{-1/2} (1 + z + \dots + z^{n-1})$ của @ex:tplz-hilbert, hội tụ yếu tới 0. Ít nhất một nửa các cặp $(j, k)$ với $0 \le j, k < n$ có tổng chẵn. Vậy $\langle f_n, R f_n \rangle \ge \frac1n \cdot \frac{n^2}{2} \cdot \frac{1}{2n} = \frac14$. Vì $R$ tự liên hợp, $\langle f_n, R^2 f_n \rangle = \lVert R f_n \rVert^2 \ge \frac{1}{16}$. Với một toán tử compact, giới hạn sẽ là 0 (@prop:fred-weak-to-norm). Vậy $I - T(a)^2$ không compact. Trong mệnh đề trên, ta không thể bỏ điều kiện một trong hai ký hiệu liên tục.
:::

## Điều mà một toán tử compact không che giấu được

Một toán tử compact là nhỏ trên các hàm hội tụ yếu tới 0. Bổ đề sau dùng điều này để đọc ra ký hiệu từ $T(a) + K$.

::: lemma lem:gkrn-translates (Các hàm thử được dịch chuyển) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
Cho $a \in L^\infty(\mathbb{T})$, cho $K$ là một toán tử compact trên $H^2$, và cho $q$ là một đa thức lượng giác. Khi đó $z^n q \in H^2$ với $n$ đủ lớn, các hàm $z^n q$ hội tụ yếu tới 0, và
$$ \lim_{n \to \infty} \lVert (T(a) + K) (z^n q) \rVert_2 = \lVert aq \rVert_2 . $$ {#eq:gkrn-translates}
Nói riêng, $\lVert T(a) + K \rVert \ge \lVert a \rVert_\infty$.
:::

::: proof
Với $g \in L^2(\mathbb{T})$, số $\langle g, z^n q \rangle = \sum_k \overline{g_{n+k}} \, q_k$ là một tổng hữu hạn chứa các hệ số của $g$ có chỉ số lớn, nên nó tiến tới 0. Đây chính là sự hội tụ yếu, và $\lVert K(z^n q) \rVert_2 \to 0$ theo @prop:fred-weak-to-norm.

Đặt $g = aq \in L^2(\mathbb{T})$. Khi đó $T(a)(z^n q) = P(z^n g) = z^n g - (I - P)(z^n g)$. Số hạng cuối có chuẩn
$$ \lVert (I - P)(z^n g) \rVert_2^2 = \sum_{k < -n} |g_k|^2 \longrightarrow 0 , $$ {#eq:gkrn-tail}
và $\lVert z^n g \rVert_2 = \lVert g \rVert_2$. Vậy @eq:gkrn-translates được chứng minh. Mọi hàm $z^n q$ đều có chuẩn $\lVert q \rVert_2$. Do đó $\lVert aq \rVert_2 \le \lVert T(a) + K \rVert \, \lVert q \rVert_2$ với mỗi $q$, và phần 1 của @lem:tplz-multiplication cho cận của $\lVert a \rVert_\infty$.
:::

Với $K = 0$, cận này là định lý của Brown và Halmos (@thm:tplz-brown-halmos). Bổ đề nói nhiều hơn: không có toán tử compact nào làm cho chuẩn nhỏ đi được. Một toán tử Toeplitz khác 0 không bao giờ compact.

## Đại số Toeplitz

::: definition def:gkrn-toeplitz-algebra (Đại số Toeplitz) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
**Đại số Toeplitz** $\mathcal{T}$ là đại số con đóng nhỏ nhất của $B(H^2)$ chứa các toán tử $T(a)$ với mọi $a \in C(\mathbb{T})$.
:::

::: theorem thm:gkrn-toeplitz-algebra (Đại số Toeplitz) {lean="none: dựa trên prop:gkrn-semicommutator"}
Gọi $\mathcal{K}$ là tập các toán tử compact trên $H^2$.

1. Ta có $\mathcal{T} = \{ T(a) + K : a \in C(\mathbb{T}), \, K \in \mathcal{K} \}$, và toán tử $T(a) + K$ xác định $a$ và $K$.
2. Đại số $\mathcal{T}$ cũng là đại số con đóng nhỏ nhất của $B(H^2)$ chứa $T(z)$ và $T(z^{-1})$.
3. Ánh xạ $T(a) + K \mapsto a$ bảo toàn tổng, tích và liên hợp. Hạt nhân của nó là $\mathcal{K}$, và nó cho một đẳng cấu đẳng cự
$$ \mathcal{T} / \mathcal{K} \; \cong \; C(\mathbb{T}) . $$ {#eq:gkrn-toeplitz-quotient}
:::

::: proof
*Kế hoạch.* Gọi $\mathcal{T}'$ là tập ở vế phải trong phần 1. Bước 1 và Bước 2 chỉ ra rằng đó là một đại số đóng. Bước 3 chỉ ra rằng nó là tập con của mỗi đại số đóng $\mathcal{A}$ có $T(z), T(z^{-1}) \in \mathcal{A}$. Bước 4 tính chuẩn thương.

*Bước 1. Một đại số.* Nếu $T(a) + K = T(b) + L$, thì $T(a - b) + (K - L) = 0$, và @lem:gkrn-translates cho $a = b$. Vậy $K = L$. Theo @prop:gkrn-semicommutator,
$$ (T(a) + K)(T(b) + L) = T(ab) + \text{một toán tử compact} , \qquad (T(a) + K)^* = T(\overline{a}) + K^* . $$
Vậy $\mathcal{T}'$ là một đại số chứa các toán tử liên hợp của các phần tử của nó, và ánh xạ $T(a) + K \mapsto a$ bảo toàn các phép toán.

*Bước 2. Đại số này đóng.* Cho $A_n = T(a_n) + K_n$ hội tụ tới $A$ theo chuẩn. Theo @lem:gkrn-translates, $\lVert a_n - a_m \rVert_\infty \le \lVert A_n - A_m \rVert$. Vậy $a_n$ hội tụ đều tới một hàm liên tục $a$, và $T(a_n) \to T(a)$. Khi đó $K_n = A_n - T(a_n)$ cũng hội tụ, và giới hạn là compact (@prop:fred-ideal). Vậy $A \in \mathcal{T}'$.

*Bước 3. Đại số này là nhỏ nhất.* Cho $\mathcal{A}$ là một đại số con đóng chứa $T(z)$ và $T(z^{-1})$. Nó chứa $I = T(z^{-1}) T(z)$ và $E_0 = I - T(z) T(z^{-1})$, phép chiếu lên không gian các hằng số. Với $j, k \ge 0$, toán tử
$$ E_{jk} = T(z)^j \, E_0 \, T(z^{-1})^k $$ {#eq:gkrn-matrix-units}
biến $z^k$ thành $z^j$, và biến mọi lũy thừa khác thành 0. Vậy $\mathcal{A}$ chứa mỗi toán tử mà ma trận của nó chỉ có hữu hạn phần tử khác 0. Cho $K$ là một toán tử compact, và gọi $P_n$ là phép chiếu lên không gian sinh bởi $1, z, \dots, z^{n-1}$. Ảnh của hình cầu đơn vị qua $K$ là tập con của một tập compact, và $P_n f \to f$ đều trên các tập compact. Vậy $\lVert P_n K - K \rVert \to 0$. Áp dụng điều này cho $K^*$, ta được $\lVert K P_n - K \rVert \to 0$, và do đó $\lVert P_n K P_n - K \rVert \to 0$. Vậy $K \in \mathcal{A}$. Với một đa thức lượng giác $p$, toán tử $T(p) = \sum_k p_k T(z^k)$ thuộc $\mathcal{A}$, vì $T(z^{k}) = T(z)^k$ và $T(z^{-k}) = T(z^{-1})^k$ với $k \ge 0$. Mỗi $a \in C(\mathbb{T})$ là giới hạn đều của các $p$ như vậy (@thm:fejr-fejer), nên $T(a) \in \mathcal{A}$. Do đó $\mathcal{T}' \subseteq \mathcal{A}$. Lấy $\mathcal{A} = \mathcal{T}$, rồi lấy $\mathcal{A}$ là đại số của phần 2, ta được cả hai phần, vì chính $\mathcal{T}'$ là một đại số đóng chứa mọi $T(a)$.

*Bước 4. Chuẩn.* Hạt nhân của ánh xạ gồm các toán tử $T(0) + K$. Chuẩn của lớp của $T(a)$ trong thương là $\inf_K \lVert T(a) + K \rVert$. Số này ít nhất là $\lVert a \rVert_\infty$ theo @lem:gkrn-translates, và không vượt quá $\lVert T(a) \rVert \le \lVert a \rVert_\infty$.
:::

Vậy một toán tử duy nhất, toán tử dịch, cùng với toán tử liên hợp của nó tạo ra toàn bộ $\mathcal{T}$. Modulo các toán tử compact, toán tử dịch là hàm $z$, và mỗi phần tử là một hàm liên tục của nó. Bây giờ ta có thể đọc các câu hỏi về $\mathcal{T}$ như các câu hỏi về hàm số. Chẳng hạn, một hàm $a$ không có không điểm có nghịch đảo $\frac1a$ trong $C(\mathbb{T})$, nên $T(a)$ có nghịch đảo $T(\frac1a)$ modulo các toán tử compact. Mục tiếp theo bắt đầu từ nhận xét này.

::: pitfall pit:gkrn-no-homomorphism (Một lớp khả nghịch không chứa toán tử khả nghịch nào)
Lớp của $T(a)$ trong $\mathcal{T}/\mathcal{K}$ là hàm $a$. Nếu $a$ không có không điểm, thì lớp này khả nghịch, với $a = z$ cũng như với $a = 1$. Nhưng $T(z)$ không khả nghịch. Chỉ số chỉ phụ thuộc vào lớp, và nó là trở ngại cho việc có một toán tử khả nghịch trong lớp đó: nếu $\operatorname{ind} T(a) \ne 0$, thì không có toán tử $T(a) + K$ nào khả nghịch. Biết rằng một lớp khả nghịch thì ta vẫn chưa biết chỉ số của nó. Để biết chỉ số, ta cần số vòng quấn của $a$, trong @sec:gkrn-gohberg-krein.
:::

::: check chk:gkrn-commute
1. Tính $T(z) T(z^{-1}) - T(z^{-1}) T(z)$. Toán tử này có compact không?
2. Hàm liên tục nào ứng với toán tử $T(z)^2 T(z^{-1}) + 3 E_{00}$ của $\mathcal{T}$?
3. Cho $a$ là một hàm thực và liên tục. Toán tử $T(a)^2 - T(a^2)$, với tư cách là một toán tử tự liên hợp, là dương, âm, hay không dương cũng không âm?
:::
