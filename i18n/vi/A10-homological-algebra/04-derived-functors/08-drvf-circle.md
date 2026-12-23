---
title: "Khoảng và đường tròn"
source: content/A10-homological-algebra/04-derived-functors/08-drvf-circle.md
source_hash: "aba0dbbf"
translator: agent
reviewed_by: ""
---

## Một khoảng không có đối đồng điều bậc cao

Bây giờ ta tính đối đồng điều của hai không gian có vô hạn điểm. Ý tưởng đã cũ: cắt không gian thành các mảnh mà trên đó lớp bằng $0$, rồi dán các mảnh.

::: theorem thm:drvf-interval (Đối đồng điều của một khoảng) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $J \subseteq \mathbb{R}$ là một khoảng khác rỗng, mở, đóng hoặc nửa mở, bị chặn hoặc không, và cho $A$ là một nhóm abel. Khi đó $H^0(J, A) = A$ và $H^i(J, A) = 0$ với mọi $i > 0$.
:::

::: proof
Một khoảng là liên thông, nên các hàm hằng địa phương trên nó là hằng, và $H^0(J, A) = A$. Cho $i > 0$.

*Các khoảng compact.* Cho $J = [s, t]$. Nếu $s = t$, dùng @ex:drvf-one-point. Cho $s < t$ và $\alpha \in H^i(J, A)$. Theo @prop:drvf-locally-zero, $J$ có một phủ gồm các tập mở mà trên đó $\alpha$ là $0$. Cho $\varepsilon$ là một [[lebesgue-number|số Lebesgue]] của phủ này, và chọn $s = t_0 < t_1 < \cdots < t_n = t$ với các bước ngắn hơn $\varepsilon$. Vậy $\alpha$ là $0$ trên mỗi $K_k = [t_{k-1}, t_k]$. Cho $L_k = [t_0, t_k]$. Ta chỉ ra bằng quy nạp rằng $\alpha|_{L_k} = 0$. Với $k = 1$, điều này đúng, vì $L_1 = K_1$. Các tập đóng $L_k$ và $K_{k+1}$ phủ $L_{k+1}$ và gặp nhau tại điểm $t_k$. Vậy theo @prop:drvf-mayer-vietoris-closed, dãy
$$ H^{i-1}(L_k, A) \oplus H^{i-1}(K_{k+1}, A) \to H^{i-1}(\{t_k\}, A) \to H^i(L_{k+1}, A) \to H^i(L_k, A) \oplus H^i(K_{k+1}, A) $$
là khớp. Ánh xạ thứ nhất là toàn ánh: với $i = 1$, nó là $A \oplus A \to A$, $(x, y) \mapsto x - y$, và với $i > 1$, đích của nó là $0$. Vậy ánh xạ cuối cùng là đơn ánh. Nó gửi $\alpha|_{L_{k+1}}$ đến $(\alpha|_{L_k}, \alpha|_{K_{k+1}}) = (0, 0)$. Vậy $\alpha|_{L_{k+1}} = 0$. @fig:drvf-interval cho thấy bước này.

*Mọi khoảng khác.* Viết $J$ thành hợp của các khoảng $U_0 \subseteq U_1 \subseteq \cdots$ mở trong $J$, sao cho $U_n$ nằm trong một khoảng compact $K_n \subseteq U_{n+1}$. Với $J = [0, 1)$, lấy $U_n = [0, 1 - \tfrac{1}{n+2})$ và bao đóng $K_n$ của nó. Cho $\underline{A} \to \mathcal{G}$ là một giải thức nhão trên $J$. Các ánh xạ $\mathcal{G}^m(U_{n+1}) \to \mathcal{G}^m(U_n)$ là toàn ánh, và $\mathcal{G}^m(J) = \lim \mathcal{G}^m(U_n)$ theo điều kiện bó. Vậy @thm:drvf-milnor và @thm:drvf-flasque cho dãy khớp
$$ 0 \to R^1\lim H^{i-1}(U_n, A) \to H^i(J, A) \to \lim H^i(U_n, A) \to 0 . $$ {#eq:drvf-exhaustion}
Với $m \geq 1$, ánh xạ $H^m(U_{n+1}, A) \to H^m(U_n, A)$ phân tích qua $H^m(K_n, A) = 0$. Vậy mọi ánh xạ của tháp $H^m(U_n, A)$ là $0$, và $\lim$ cùng $R^1\lim$ của nó là $0$ (@prop:drvf-mittag-leffler). Tháp $H^0(U_n, A)$ là $A$ với các đồng nhất, nên $R^1\lim$ của nó là $0$. Vậy cả hai đầu của @eq:drvf-exhaustion là $0$ với mỗi $i \geq 1$.
:::

::: figure fig:drvf-interval {fig=a10-drvf-interval width=0.95}
Một lớp trên một khoảng compact. Nó là $0$ trên mỗi khoảng đóng ngắn $K_k$. Khoảng $L_k$, mà trên đó ta biết lớp là $0$, mỗi lần lớn thêm một mảnh. Hai mảnh gặp nhau tại một điểm, và một hằng tại điểm đó mở rộng lên $L_k$. Vậy không gì ngăn được phép dán.
:::

Nói chung, giới hạn của các nhóm $H^i(U_n, A)$ chỉ là một nửa câu trả lời, và tháp thấp hơn một bậc cho nửa kia.

## Đường tròn

::: proposition prop:drvf-circle (Đối đồng điều của đường tròn) {lean="none: phát biểu dùng đối đồng điều bó của một không gian tôpô như các hàm tử dẫn xuất của các nhát cắt toàn cục, mà Mathlib không có"}
Cho $A$ là một nhóm abel. Khi đó $H^0(S^1, A) \cong A$, $H^1(S^1, A) \cong A$, và $H^i(S^1, A) = 0$ với $i \geq 2$.
:::

::: proof
Đường tròn là hợp của hai cung đóng $Z_1$ và $Z_2$ gặp nhau tại hai điểm $p$ và $q$, như trong @fig:drvf-circle. Mỗi cung đồng phôi với $[0, 1]$, nên $H^i(Z_k, A) = 0$ với $i > 0$ theo @thm:drvf-interval. Không gian $\{p, q\}$ là rời rạc, nên $H^0(\{p, q\}, A) = A \oplus A$ và các nhóm bậc cao là $0$. Theo @prop:drvf-mayer-vietoris-closed, dãy
$$ 0 \to H^0(S^1, A) \to A \oplus A \xrightarrow{(x, y) \mapsto (x - y,\, x - y)} A \oplus A \xrightarrow{\ \delta\ } H^1(S^1, A) \to 0 $$
là khớp, và $H^i(S^1, A) = 0$ với $i \geq 2$. Hạt nhân của ánh xạ ở giữa là đường chéo, một bản sao của $A$. Ảnh của nó cũng là đường chéo, và $(u, v) \mapsto v - u$ cảm sinh một đẳng cấu từ đối hạt nhân đến $A$.
:::

::: figure fig:drvf-circle {fig=a10-drvf-circle width=0.95}
Hai cung đóng có hai điểm chung. Một hằng $x$ trên $Z_1$ và một hằng $y$ trên $Z_2$ có cùng hiệu $x - y$ tại $p$ và tại $q$. Vậy một cặp $(u, v)$ các giá trị tại $p$ và $q$ với $u \neq v$ không là hiệu của các hằng, và $v - u$ là lớp của nó trong $H^1(S^1, A)$.
:::

Đây là cùng một phép tính như trong @ex:drvf-finite-circle: các cung là các điểm $c$ và $d$, và các điểm chung là $a$ và $b$. Nó cũng giải thích lôgarit. Thu hẹp của $\delta(z)$ trên đường tròn đơn vị là cản trở đối với một lôgarit liên tục của $z$ trên $S^1$. Phép thu hẹp đưa dãy mũ của mặt phẳng bỏ đi $0$ đến dãy mũ của $S^1$, và nó là đồng nhất trên các hằng $2\pi i\mathbb{Z}$. Vậy lớp thu hẹp là $\delta$ của hàm $z$ trên $S^1$. Lập luận của @sec:drvf-sheaf chỉ dùng các điểm của $S^1$, nên lớp này khác $0$. Trên mỗi cung $Z_k$, nhóm chứa cản trở là $0$, nên $z$ có một lôgarit liên tục ở đó. Hai lôgarit khác nhau tại $p$ và tại $q$ bởi hai bội của $2\pi i$, và hai bội này không thể bằng nhau.

Một khoảng là co rút được, và ta có thể chứng minh nhiều hơn: các ánh xạ đồng luân với nhau cảm sinh cùng các ánh xạ trên $H^i(-, A)$. Với các không gian tốt, $H^i(X, A)$ là đối đồng điều kỳ dị của tôpô đại số. Ta không dùng các sự kiện này. Chương 10 trở lại với các phủ có nhiều tập, và với đối đồng điều của bó của một ánh xạ liên tục.

::: check chk:drvf-circle
1. Chứng minh của @thm:drvf-interval dùng tính compact của $[s, t]$ ở đâu?
2. Viết $S^1$ thành hợp của hai cung mở, và tìm $H^1(S^1, A)$ bằng @thm:drvf-mayer-vietoris.
3. Cho $X$ là hợp của ba đoạn có một đầu mút chung. Tính $H^i(X, A)$.
:::
