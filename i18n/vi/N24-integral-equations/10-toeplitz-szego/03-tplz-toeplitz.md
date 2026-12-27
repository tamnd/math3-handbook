---
title: "Toán tử Toeplitz"
source: content/N24-integral-equations/10-toeplitz-szego/03-tplz-toeplitz.md
source_hash: "47cba580"
translator: agent
reviewed_by: ""
---

Các ma trận $T_n(a)$ với $n = 1, 2, 3, \dots$ là các góc trên bên trái của cùng một ma trận vô hạn $(a_{j-k})_{j, k \ge 0}$. Trên không gian Hardy, ma trận này có một cách mô tả ngắn gọn: nhân với $a$ rồi chiếu trở lại.

::: definition def:tplz-toeplitz (Toán tử Toeplitz)
Cho $a \in L^\infty(\mathbb{T})$. **Toán tử Toeplitz** $T(a)$ là toán tử
$$ T(a) : H^2 \to H^2 , \qquad T(a) f = P(af) . $$ {#eq:tplz-toeplitz}
Hàm $a$ là **ký hiệu của toán tử Toeplitz** $T(a)$.
:::

Phần tử của $T(a)$ ở hàng $j$ và cột $k$ là $\langle z^j, T(a) z^k \rangle = \langle z^j, a z^k \rangle = a_{j-k}$. Vậy $T_n(a)$ là góc gồm $n$ hàng đầu và $n$ cột đầu. Toán tử này bị chặn với $\lVert T(a) \rVert \le \lVert a \rVert_\infty$, và phụ thuộc tuyến tính vào $a$. Từ $\langle f, P(ag) \rangle = \langle \overline{a} f, g \rangle$ với $f, g \in H^2$, ta được
$$ T(a)^* = T(\overline{a}) . $$ {#eq:tplz-adjoint}
@fig:tplz-projection cho thấy hai bước của toán tử: phép nhân và phép chiếu.

::: figure fig:tplz-projection {fig=n24-tplz-projection width=0.85}
Toán tử $T(a)$ tác động trên các hệ số, với $f = 1 + 2z + 3z^2 + z^3$ và $a = z + z^{-2}$. Hàng thứ nhất là $f$, hàng thứ hai là $af$, và hàng thứ ba là $T(a)f = P(af)$. Phép chiếu bỏ đi các hệ số ở bên trái chỉ số 0.
:::

::: example ex:tplz-shifts (Hai toán tử dịch)
Toán tử $T(z)$ là phép nhân với $z$. Trên các hệ số, đó là toán tử dịch phải $S$ (@def:bop-shift), còn $T(z^{-1}) = S^*$ là toán tử dịch trái, bỏ đi $f_0$. Theo @prop:bop-shift-isometry, $S^* S = I$, nhưng $S S^*$ là phép chiếu lên tập các hàm có $f_0 = 0$. Viết theo ký hiệu,
$$ T(z^{-1}) \, T(z) = I = T(z^{-1} z) , \qquad T(z) \, T(z^{-1}) \ne I = T(z z^{-1}) . $$
Vậy tích của hai toán tử Toeplitz có thể là toán tử Toeplitz của tích hai ký hiệu, và cũng có thể không phải là toán tử đó. Thứ tự của các nhân tử là quan trọng.
:::

## Chuẩn và toán tử dịch

Trong ma trận của $T(a)$, nếu ta đi xuống một hàng và sang phải một cột, thì phần tử không thay đổi. Với toán tử, đây là phương trình $S^* A S = A$, vì $\langle z^j, S^* A S z^k \rangle = \langle z^{j+1}, A z^{k+1} \rangle$. Một định lý của Arlen Brown và Paul Halmos nói rằng phương trình này mô tả đúng các toán tử Toeplitz [@brownhalmos1964]. Bổ đề sau cho biết độ lớn của một hàm qua các tích của hàm đó với các đa thức. Một đa thức lượng giác là một tổng hữu hạn $\sum_k q_k z^k$ với $k \in \mathbb{Z}$.

::: lemma lem:tplz-multiplication (Độ lớn của hàm nhân) {lean="none: chứng minh cần các trung bình Fejér của một hàm, và thư viện không có các trung bình này"}
Cho $a \in L^2(\mathbb{T})$.

1. Nếu $\lVert aq \rVert_2 \le C \lVert q \rVert_2$ với mọi đa thức lượng giác $q$, thì $|a| \le C$ hầu khắp nơi.
2. Nếu $\lVert aq \rVert_2 \ge \delta \lVert q \rVert_2$ với mọi đa thức lượng giác $q$, thì $|a| \ge \delta$ hầu khắp nơi.
:::

::: proof
Cho $N \ge 0$ và $t \in \mathbb{R}$. Ta lấy một đa thức chỉ lớn ở gần điểm $e^{it}$:
$$ q(e^{i\theta}) = \frac{1}{\sqrt{N+1}} \sum_{k=0}^{N} e^{ik(\theta - t)} , \qquad |q(e^{i\theta})|^2 = \frac{1}{N+1} \, \frac{\sin^2 \big( (N+1)(\theta - t)/2 \big)}{\sin^2 \big( (\theta - t)/2 \big)} = F_N(\theta - t) . $$
Ở đây $F_N$ là nhân Fejér (@prop:fejr-fejer-formula). Nhân này chẵn và có trung bình 1. Vậy $\lVert q \rVert_2 = 1$ và $\lVert aq \rVert_2^2 = (F_N * |a|^2)(t)$. Dưới giả thiết của phần 1, số này không vượt quá $C^2$ với mỗi $t$ và mỗi $N$. Theo @thm:fejr-fejer, $F_N * |a|^2 \to |a|^2$ trong $L^1(\mathbb{T})$, nên có một dãy con hội tụ hầu khắp nơi (@prop:lsp-riesz-subsequence). Do đó $|a|^2 \le C^2$ hầu khắp nơi. Chứng minh của phần 2 cũng như vậy, với dấu $\ge$.
:::

::: theorem thm:tplz-brown-halmos (Brown và Halmos) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
1. Một toán tử bị chặn $A$ trên $H^2$ là một toán tử Toeplitz khi và chỉ khi $S^* A S = A$.
2. Với mỗi $a \in L^\infty(\mathbb{T})$, ta có $\lVert T(a) \rVert = \lVert a \rVert_\infty$.
:::

::: proof
Nếu $A = T(a)$, thì $\langle z^j, S^* A S z^k \rangle = a_{(j+1) - (k+1)} = a_{j-k}$, nên $S^* A S = A$.

Ngược lại, giả sử $S^* A S = A$. Ta tìm các số $a_l$ trong ma trận, chỉ ra rằng chúng là các hệ số của một hàm trong $L^2(\mathbb{T})$, rồi chặn hàm này bằng @lem:tplz-multiplication.

Giả thiết nói rằng $\langle z^{j+1}, A z^{k+1} \rangle = \langle z^j, A z^k \rangle$. Vậy phần tử ở hàng $j$ và cột $k$ chỉ phụ thuộc vào $l = j - k$. Ta gọi phần tử này là $a_l$. Cột đầu tiên và hàng đầu tiên của ma trận cho
$$ \sum_{l \ge 0} |a_l|^2 = \lVert A 1 \rVert_2^2 , \qquad \sum_{l \ge 0} |a_{-l}|^2 = \sum_{l \ge 0} |\langle 1, A z^l \rangle|^2 = \lVert A^* 1 \rVert_2^2 . $$
Vậy có một hàm $a \in L^2(\mathbb{T})$ với các hệ số $a_l$.

Cho $p$ và $q$ là các đa thức lượng giác. Nếu $m$ đủ lớn, thì $z^m p$ và $z^m q$ là các đa thức thuộc $H^2$. Vì $|z^m| = 1$ trên đường tròn,
$$ \langle q, ap \rangle = \langle z^m q, a z^m p \rangle = \langle z^m q, A z^m p \rangle . $$
Đẳng thức thứ hai đúng vì cả hai vế đều là tổng của $\overline{q_j} \, p_k \, a_{j-k}$ theo mọi $j$ và $k$. Vậy $|\langle q, ap \rangle| \le \lVert A \rVert \, \lVert q \rVert_2 \lVert p \rVert_2$. Tập các đa thức lượng giác trù mật trong $L^2(\mathbb{T})$, và $ap \in L^2(\mathbb{T})$. Vậy $\lVert ap \rVert_2 \le \lVert A \rVert \, \lVert p \rVert_2$ với mọi $p$, và @lem:tplz-multiplication cho $|a| \le \lVert A \rVert$ hầu khắp nơi.

Bây giờ $a \in L^\infty(\mathbb{T})$, và $T(a)$ có cùng ma trận với $A$. Vậy $A = T(a)$ và $\lVert a \rVert_\infty \le \lVert T(a) \rVert$. Với một hàm $a \in L^\infty(\mathbb{T})$ cho trước, ta bắt đầu từ $A = T(a)$. Hàm mà ta tìm được chính là $a$, vì hai hàm có cùng các hệ số. Vậy $\lVert a \rVert_\infty \le \lVert T(a) \rVert$, còn bất đẳng thức ngược lại đúng với mỗi $a$.
:::

Nói riêng, toán tử xác định ký hiệu của nó. Không có hàm nào ở ngoài $L^\infty(\mathbb{T})$ cho một toán tử Toeplitz bị chặn.

## Tích và toán tử Hankel

Ví dụ về các toán tử dịch đặt ra câu hỏi: $T(ab)$ và $T(a) T(b)$ khác nhau bao nhiêu? Phép chiếu $P$ ở giữa hai nhân tử bỏ đi các hệ số ở bên trái chỉ số 0. Ta đưa chúng trở lại bên phải bằng một phép phản xạ. Với $f \in L^2(\mathbb{T})$, đặt
$$ (Jf)(z) = z^{-1} f(z^{-1}) , \qquad J z^k = z^{-k-1} . $$
Khi đó $J$ bảo toàn chuẩn, $J^2 = I$, và $J$ đổi chỗ $H^2$ với phần bù trực giao của nó. Vậy $I - P = JPJ$.

::: definition def:tplz-hankel (Toán tử Hankel)
Cho $a \in L^\infty(\mathbb{T})$. **Toán tử Hankel** $H(a)$ là toán tử
$$ H(a) : H^2 \to H^2 , \qquad H(a) f = P(a \cdot Jf) . $$ {#eq:tplz-hankel}
Ma trận của toán tử này là $(a_{j+k+1})_{j, k \ge 0}$. Ta viết $\tilde a(z) = a(z^{-1})$.
:::

Phần tử của ma trận là $\langle z^j, a z^{-k-1} \rangle = a_{j+k+1}$, và phần tử này không đổi trên các đường $j + k = \text{hằng số}$. @fig:tplz-matrix cho thấy cả hai loại ma trận. Toán tử chỉ dùng các hệ số $a_1, a_2, a_3, \dots$, nên các hàm khác nhau có thể cho cùng một toán tử Hankel. Hàm $\tilde a$ có các hệ số $\tilde a_k = a_{-k}$. Vậy $H(\tilde a)$ chỉ dùng các hệ số của $a$ có chỉ số âm.

::: proposition prop:tplz-product (Tích của hai toán tử Toeplitz) {lean="none: thư viện không có toán tử Toeplitz và toán tử Hankel"}
Với $a, b \in L^\infty(\mathbb{T})$, ta có
$$ T(ab) = T(a) T(b) + H(a) H(\tilde b) . $$ {#eq:tplz-product}
Nếu $b \in H^\infty$ hoặc $\overline{a} \in H^\infty$, thì $T(ab) = T(a) T(b)$.
:::

::: proof
Cho $f \in H^2$. Ta tách $bf$ thành hai nửa, $bf = P(bf) + (I - P)(bf)$, và dùng $I - P = JPJ$:
$$ T(ab) f = P \big( a \, P(bf) \big) + P \big( a \, J P J (bf) \big) . $$
Số hạng thứ nhất là $T(a) T(b) f$. Trong số hạng thứ hai, ta có $J(bf)(z) = z^{-1} b(z^{-1}) f(z^{-1}) = \tilde b \cdot Jf$. Vậy $PJ(bf) = H(\tilde b) f$, và số hạng này là $P \big( a \, J H(\tilde b) f \big) = H(a) H(\tilde b) f$.

Nếu $b \in H^\infty$, thì $b_k = 0$ với $k < 0$, nên $H(\tilde b) = 0$. Nếu $\overline{a} \in H^\infty$, thì $a_k = 0$ với $k > 0$, nên $H(a) = 0$.
:::

Với $b \in H^\infty$, toán tử $T(b)$ là phép nhân với $b$, và ma trận của nó bằng 0 ở phía trên đường chéo. Nếu $\overline{c} \in H^\infty$, thì ma trận của $T(c)$ bằng 0 ở phía dưới đường chéo. Mệnh đề này cho một quy tắc với ba nhân tử: với mỗi $a \in L^\infty(\mathbb{T})$,
$$ T(cab) = T(c) \, T(a) \, T(b) \qquad \text{nếu } \overline{c} \in H^\infty \text{ và } b \in H^\infty . $$ {#eq:tplz-three-factors}
Nhân tử tam giác trên đứng ở bên trái. Ta cần thứ tự này trong @sec:tplz-strong-szego.

Với hai toán tử dịch, $a = z$ và $b = z^{-1}$ cho $H(z) H(z)$. Ma trận của $H(z)$ có đúng một số 1 ở góc trên bên trái và bằng 0 ở mọi vị trí khác. Vậy $T(z) T(z^{-1}) = I - H(z)^2$ là toán tử đồng nhất bỏ đi phần tử đầu tiên trên đường chéo, như ta đã thấy.

## Phổ

Khi nào $T(a)$ khả nghịch? Nếu $T(a)$ là phép nhân với $a$ trên $L^2(\mathbb{T})$, thì câu trả lời là: khi và chỉ khi $\frac1a$ bị chặn. Với $T(a)$, điều kiện này là cần nhưng không đủ, vì $T(z)$ không là toàn ánh. Trước hết, ta nói rõ một hàm đo được nhận những giá trị nào một cách cốt yếu. N12 nghiên cứu tập các giá trị này cho các độ đo tổng quát.

*Miền giá trị cốt yếu* của $a \in L^\infty(\mathbb{T})$ là tập mọi $\lambda \in \mathbb{C}$ sao cho $m \{ |a - \lambda| < \varepsilon \} > 0$ với mỗi $\varepsilon > 0$. Đây là một tập compact. Phần bù của tập này là hợp của một họ đếm được các đĩa, và với mỗi đĩa trong họ này, $a$ chỉ nhận giá trị thuộc đĩa đó trên một tập có độ đo 0. Vậy $a$ có giá trị thuộc miền giá trị cốt yếu hầu khắp nơi. Một số $\lambda$ không thuộc miền giá trị cốt yếu khi và chỉ khi có một $\varepsilon > 0$ sao cho $|a - \lambda| \ge \varepsilon$ hầu khắp nơi. Với một hàm liên tục $a$, miền giá trị cốt yếu là đường cong $a(\mathbb{T})$.

::: theorem thm:tplz-hartman-wintner (Các cận cho phổ) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
Cho $a \in L^\infty(\mathbb{T})$. Miền giá trị cốt yếu của $a$ là tập con của phổ của $T(a)$, và phổ này là tập con của bao lồi đóng của miền giá trị cốt yếu.
:::

::: proof
Với $\lambda \in \mathbb{C}$, ta có $T(a) - \lambda = T(a - \lambda)$.

*Miền giá trị cốt yếu là tập con của phổ.* Cho $\lambda$ không thuộc phổ, tức là $T(a - \lambda)$ khả nghịch. Đặt $\delta = \lVert T(a - \lambda)^{-1} \rVert^{-1}$. Khi đó $\lVert T(a - \lambda) f \rVert_2 \ge \delta \lVert f \rVert_2$ với mọi $f \in H^2$. Cho $q$ là một đa thức lượng giác, và chọn $m$ đủ lớn để $z^m q \in H^2$. Khi đó
$$ \lVert (a - \lambda) q \rVert_2 = \lVert (a - \lambda) z^m q \rVert_2 \ge \lVert T(a - \lambda) z^m q \rVert_2 \ge \delta \lVert q \rVert_2 . $$
Theo @lem:tplz-multiplication, $|a - \lambda| \ge \delta$ hầu khắp nơi. Vậy $\lambda$ không thuộc miền giá trị cốt yếu.

*Phổ là tập con của bao lồi.* Gọi $K$ là bao lồi đóng của miền giá trị cốt yếu, và cho $\lambda \notin K$. Tập $K$ compact, nên có một điểm $\mu$ của $K$ có khoảng cách nhỏ nhất $\delta = |\mu - \lambda| > 0$ đến $\lambda$. Với $\kappa \in K$ và $0 < t \le 1$, điểm $\mu + t(\kappa - \mu)$ thuộc $K$, nên
$$ \delta^2 \le |\mu - \lambda + t(\kappa - \mu)|^2 = \delta^2 + 2t \operatorname{Re} \big( \overline{(\mu - \lambda)} (\kappa - \mu) \big) + t^2 |\kappa - \mu|^2 . $$
Ta chia cho $t$ rồi cho $t \to 0$. Phần thực ở đây không âm. Với $c = \overline{(\mu - \lambda)} / \delta$, điều này có nghĩa là $\operatorname{Re} \big( c (\kappa - \lambda) \big) \ge \delta$ với mọi $\kappa \in K$. Vậy $K$ là tập con của một nửa mặt phẳng không chứa $\lambda$.

Đặt $g = c(a - \lambda)$. Khi đó $\operatorname{Re} g \ge \delta$ hầu khắp nơi. Cho $M$ là một cận với $|g| \le M$. Với $t = \delta / M^2$, ta có
$$ |1 - tg|^2 = 1 - 2t \operatorname{Re} g + t^2 |g|^2 \le 1 - 2t\delta + t^2 M^2 = 1 - \frac{\delta^2}{M^2} < 1 . $$
Vậy $\lVert I - T(tg) \rVert = \lVert T(1 - tg) \rVert \le \lVert 1 - tg \rVert_\infty < 1$. Theo chuỗi Neumann (@prop:cmap-neumann), $T(tg) = tc \, (T(a) - \lambda)$ khả nghịch, và $\lambda$ không thuộc phổ.
:::

Đường cong $a(\mathbb{T})$ trong @fig:tplz-hull là miền giá trị cốt yếu của một ký hiệu, và các đường nét đứt bổ sung cho đủ bao lồi của nó.

::: figure fig:tplz-hull {fig=n24-tplz-hull width=0.6}
Đường cong $a(\mathbb{T})$ với $a(z) = z + \frac14 z^4$. Phổ của $T(a)$ là miền mà đường cong bao quanh, cùng với chính đường cong. Phần nhạt là phần còn lại của bao lồi. Dấu chấm là điểm $-1$. Điểm này thuộc bao lồi nhưng không thuộc phổ (@exr:tplz-analytic-inverse).
:::

Phổ nằm giữa hai tập ấy, và có thể khác cả hai. Trong @fig:tplz-hull, ký hiệu là một đa thức. Với một ký hiệu như vậy, phổ là ảnh $a(\overline{\mathbb{D}})$ của đĩa đóng, theo @exr:tplz-analytic-inverse. Với toán tử dịch, kết quả này cho đĩa đóng, phù hợp với @prop:sptr-shift. Với một ký hiệu liên tục không có dạng đặc biệt này, ta cần số vòng mà đường cong quay quanh $\lambda$, và đây là một chủ đề của Chương 11. Với một ký hiệu thực, ta trả lời được câu hỏi ngay bây giờ.

::: corollary cor:tplz-real-symbol (Ký hiệu thực) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy"}
Cho $a \in L^\infty(\mathbb{T})$ là một hàm thực, và gọi $\alpha$ và $\beta$ là số nhỏ nhất và số lớn nhất trong miền giá trị cốt yếu của $a$. Khi đó phổ của $T(a)$ là cả đoạn $[\alpha, \beta]$.
:::

::: proof
Theo định lý, $\alpha$ và $\beta$ thuộc phổ, và phổ là tập con của $[\alpha, \beta]$. Cho $\alpha < \lambda < \beta$, và giả sử $T(a - \lambda)$ khả nghịch. Đặt $b = a - \lambda$, và gọi $f \in H^2$ là nghiệm của $T(b) f = 1$. Khi đó $bf = 1 + g$, trong đó $g$ chỉ có các hệ số với chỉ số âm. Cả hai hàm $\overline{f}$ và $1 + g$ đều là liên hợp phức của các hàm trong $H^2$. Theo @lem:tplz-products áp dụng cho các liên hợp phức, hàm $b |f|^2 = \overline{f} (1 + g)$ có hệ số 0 tại mỗi chỉ số $n > 0$. Hàm này thực, nên các hệ số với $n < 0$ của nó cũng bằng 0, và $b |f|^2$ là một hằng số $\gamma$.

Ta có $f \ne 0$, nên $f \ne 0$ hầu khắp nơi theo @thm:tplz-log-integrable. Vậy $b$ có cùng dấu với $\gamma$ hầu khắp nơi, hoặc $b = 0$ hầu khắp nơi nếu $\gamma = 0$. Nhưng $b < 0$ trên một tập có độ đo dương, vì $\alpha < \lambda$, và $b > 0$ trên một tập có độ đo dương, vì $\lambda < \beta$. Đây là một mâu thuẫn.
:::

Vậy một ký hiệu thực có khoảng trống trong miền giá trị cốt yếu vẫn cho một toán tử không có khoảng trống trong phổ. Nếu $a = 1$ trên một nửa đường tròn và $a = 0$ trên nửa còn lại, thì phép nhân với $a$ trên $L^2(\mathbb{T})$ là một phép chiếu có phổ $\{0, 1\}$. Còn phổ của $T(a)$ là $[0, 1]$.

::: pitfall pit:tplz-sections (Các góc của một tích)
Ngay cả khi $T(ab) = T(a) T(b)$, các góc cũng không nhất thiết thỏa mãn $T_n(ab) = T_n(a) T_n(b)$. Với $a = z^{-1}$ và $b = z$, vế trái là ma trận đơn vị. Trong $T_n(z^{-1}) T_n(z)$, phần tử cuối cùng trên đường chéo bằng 0, vì cột $n - 1$ của $T_n(z)$ bằng 0. Quy tắc cho các góc đúng nếu cả hai ma trận đều là tam giác dưới, hoặc cả hai đều là tam giác trên.
:::

::: check chk:tplz-toeplitz
1. Tính $T(z^{-1}) f$ và $T(z^{-2} + z) f$ với $f = 1 + 2z + 3z^2$.
2. Chỉ ra rằng $T(a)^* T(a) = T(|a|^2)$ với $a \in H^\infty$.
3. Những số nào thuộc phổ của $T(a)$ với $a(z) = z + z^{-1}$? Toán tử $T(a)$ có nghịch đảo bị chặn không?
:::
