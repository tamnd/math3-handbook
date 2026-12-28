---
title: "Lời giải"
source: content/F13-proof-theory/12-beyond-predicativity/solutions.md
source_hash: "f5105361"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:impd-opening

1. Câu trả lời là “có”. Ta có $85 = 3 \cdot 28 + 1$, và 28 có giai đoạn 4. Vì 85 lẻ, không có ai khác gọi cho nó. Vậy giai đoạn của nó là 5.
2. Tập này chứa 1. Nếu $n$ không phải là bội của 3 thì $2n$ cũng không, còn $3n + 1$ không bao giờ là bội của 3.
3. Vị trí 5 có giai đoạn 5, và *bắt đầu* có giai đoạn $\omega + 1$. Vậy *mới* có giai đoạn $\omega + 2$.
:::

::: answer chk:impd-inductive

1. Ta có $I^{< 3} = I^2 = \{ 1, 2, 4, 7, 8, 13 \}$. Các phần tử mới của $I^3$ là 14, 16, 22, 25, 26 và 40.
2. Mọi số nguyên dương đều thuộc phần này, vì một dãy các ước thực sự phải kết thúc. Giai đoạn của $x$ là số các thừa số nguyên tố của nó, trong đó một thừa số lặp lại được đếm mỗi lần nó xuất hiện. Vậy 12 có giai đoạn 3.
3. Tiên đề @eq:impd-id-least sai. Hãy lấy $x \ne 3 \wedge x \ne 5 \wedge x \ne 10$ làm $F(x)$. Tiền đề đúng, nhưng 3 thuộc tập ấy và $F(3)$ sai. Tiên đề @eq:impd-id-closed vẫn đúng.
:::

::: answer chk:impd-collapsing

1. Số này không thuộc $C(\Omega) = D_{\psi(\Omega)}$, vì $\psi(\Omega) = \varphi_2(0)$. Nó thuộc $C(\Omega + 1)$, vì $\Omega < \Omega + 1$ dựng được, và do đó $\psi(\Omega)$ cũng dựng được.
2. Lấy $\alpha = \Omega + 2$, theo phần 3 của @lem:impd-closed.
3. Giá trị này là $\varphi_3(1)$. Lấy $\sigma = \Omega^2$ và $\gamma = 2$.
:::

::: answer chk:impd-notation

1. Đó là biểu thức thứ nhất và biểu thức thứ ba. Biểu thức $\omega^{\psi(0)}$ bị quy tắc 2 loại trừ. Trong $\psi(\psi(\Omega) + 1)$, đối số $\Omega$ ở bên trong không nhỏ hơn $\psi(\Omega) + 1$.
2. Số thứ nhất lớn hơn. Hãy so sánh $\psi(\omega^{\Omega + 1})$ với số mũ $\psi(\Omega \cdot 2) + 1$. Các số hạng đầu tiên là hai giá trị của $\psi$, nên ta so sánh $\omega^{\Omega + 1}$ với $\Omega \cdot 2$. Số hạng đầu tiên của $\omega^{\Omega + 1}$ lớn hơn, vì $\Omega + 1 > \Omega$.
3. Trong bước 3. Với mỗi $\xi < \varepsilon_{\Omega + 1}$ phải có một phần tử của $C(\xi)$ ít nhất bằng $\xi$. Không có điều này thì $\xi'$ không nhất thiết tồn tại.
:::

::: answer chk:impd-upper

1. Quy tắc 3 chỉ được phép dùng ở các chiều cao ít nhất bằng $\Omega$. Chiều cao mới $\vartheta(\eta)$ đếm được.
2. Số 28 có giai đoạn 4. Bên trái cần $A(I^{< 4}, 28)$, nên công thức cắt mới là $I^{< 5}(28)$. Ở bên phải, năm tiền đề được giữ lại, đó là các tiền đề ứng với $\gamma = 0, 1, 2, 3, 4$.
3. Một công thức như vậy đến từ quy tắc 2, với một tiền đề cho mỗi $\gamma < \Omega$. Sau phép thu gọn, chiều cao của tiền đề thứ $\gamma$ vẫn có thể phụ thuộc vào $\gamma$. Nói chung, không có số thứ tự đếm được nào ở trên mọi chiều cao này.
:::

::: answer chk:impd-lower

1. Đó là $n = 2$. Ta có $\varphi_3(0) = \psi(\Omega^2)$, và $\Omega_1 = \Omega \cdot \omega < \Omega^2 < \Omega^{\omega} = \Omega_2$. Cả ba số đều thuộc tập $C$ của chính mình, nên $\psi$ giữ nguyên thứ tự của chúng.
2. Ở chỗ chứng minh lấy một phần tử $\psi(d)$ của $K(b)$. Khi đó $d < b$ cho ta $\psi(d) < \psi(b)$, nên dùng được giả thiết quy nạp theo kích thước.
3. Tập $K(\Omega)$ rỗng, nên $\Omega \in M$. Tập $W$ chỉ có những ký hiệu số thứ tự dưới $\Omega$.
:::

::: answer chk:impd-pi11

1. Từ $I \subseteq Z$ và $A(I, x)$, ta đã đi đến $A(Z, x)$. Đây là chỗ toán tử phải đơn điệu.
2. Câu trả lời là “có” trong cả hai trường hợp. Trong trường hợp thứ nhất, hãy đưa gốc vào gốc. Cây chỉ gồm một nút mang nhãn 1 nhúng được vào đường đi 1, 0, 1, lại là gốc vào gốc. Đối với đường đi 0, 0, 1, trước hết hãy dùng trường hợp 2 của định nghĩa, với $0 \le 0$. Sau đó đường đi 0, 1 nhúng được vào chính nó.
3. Các chứng minh cho từng $N$ riêng lẻ là những chứng minh khác nhau, và chúng ngày càng dài. Từ bên ngoài, ta thấy rằng với mỗi $N$ có một chứng minh. Còn lý thuyết thì sẽ cần một chứng minh hữu hạn cho mọi $N$. Điều tương tự xảy ra với $\mathrm{TI}$ đến các số thứ tự dưới $\varepsilon_0$ trong $\mathsf{PA}$.
:::

::: answer chk:impd-table

1. Đó là các hàng có số thứ tự $\psi(\varepsilon_{\Omega + 1})$, $\psi_0(\Omega_\omega)$ và $\psi_0(\varepsilon_{\Omega_\omega + 1})$.
2. Chỉ hàng có $\varepsilon_0$.
3. Câu này đúng và không có $X$. Vậy nó có một phép suy dẫn vô hạn với chiều cao hữu hạn (@thm:gent-omega-complete), và thêm một phép cắt trên câu ấy không làm thay đổi cận $\varepsilon_0$ cho các chiều cao.
:::

::: answer chk:impd-computing

1. Đó là $1 = \omega^0$, $\psi(0)$ và $\Omega$.
2. Một số hạng là một giá trị của $\psi$ và số hạng kia là một lũy thừa. Vậy hãy so sánh $\psi(\Omega)$ với số mũ $\psi(1) + 1$. Các số hạng đầu tiên là $\psi(\Omega)$ và $\psi(1)$, và $\Omega > 1$. Vậy $\psi(\Omega)$ lớn hơn số mũ, và lớn hơn lũy thừa ấy.
3. Câu trả lời “bằng nhau” cần hai tổng có cùng số các số hạng và cần câu trả lời “bằng nhau” cho mỗi cặp số hạng. Với hai số hạng cùng loại, nó cần các đối số bằng nhau. Với $\omega^a$ và $e$, nó sẽ cần $a = e$, và khi đó $\omega^a$ không phải là một số hạng. Bằng quy nạp theo kích thước, hai biểu thức trùng nhau.
:::

## Bài tập

::: solution exr:impd-three-five
Ta có $\Phi(X) = \{ 0 \} \cup \{ n + 3 : n \in X \} \cup \{ n + 5 : n \in X \}$. Các số 8, 9 và 10 thuộc $I$, nên mọi số lớn hơn cũng vậy. Những số không thuộc $I$ là 1, 2, 4 và 7. Giai đoạn của một số là số ít nhất các số hạng 3 và 5 có tổng bằng số ấy. Với $15 = 5 + 5 + 5$, đó là 3.
:::

::: solution exr:impd-positive

1. Công thức $\forall y \, ( \neg \, y < x \vee P(y) )$ là dương, nên toán tử của nó đơn điệu.
2. Công thức $\neg P(x) \vee x = 0$ không dương. Tập rỗng được đưa đến tập mọi số, còn $\{ 1 \}$ được đưa đến một tập không có 1. Vậy toán tử này không đơn điệu.
3. Công thức này đã ở dạng chuẩn phủ định, và nó không dương. Phần trong ngoặc luôn sai, nên mỗi tập được đưa đến $\{ 1 \}$. Toán tử này đơn điệu.
:::

::: solution exr:impd-small-values
Ta có $\psi(\varepsilon_0) = \varepsilon_{\varepsilon_0}$ theo hàng đầu tiên của @thm:impd-psi-values. Ta có $\psi(\Omega \cdot 3) = \varphi_2(2)$, với $\sigma = \Omega \cdot 2$ và $\gamma = 1$ trong @lem:impd-step. Ta có $\psi(\Omega^2) = \varphi_3(0)$, và số này bằng $\varepsilon_{\varphi_3(0)}$ và cũng bằng $\varphi_2(\varphi_3(0))$. Số epsilon kế tiếp là $\psi(\Omega^2 + 1) = \varepsilon_{\varphi_3(0) + 1}$. Giá trị kế tiếp của $\varphi_2$ là $\psi(\Omega^2 + \Omega) = \varphi_2(\varphi_3(0) + 1)$.
:::

::: solution exr:impd-first-theory
Thứ tự là $\omega^{\omega^2}$, $\varphi_2(0)$, $\psi(\Omega^{\omega}) = \varphi_{\omega}(0)$, $\psi(\Omega^{\Omega} \cdot 2) = \Gamma_1$, $\psi(\varepsilon_{\Omega + 1})$. Các hàng cần tìm lần lượt là hàng của $\varepsilon_0$, hàng của $\Gamma_0$ cho hai số tiếp theo, hàng của $\psi(\varepsilon_{\Omega + 1})$ cho $\Gamma_1$, và hàng của $\psi_0(\Omega_{\omega})$ cho số cuối cùng.
:::

::: solution exr:impd-intersection
Tập $S$ đóng, nên có một tập đóng. Cho $X$ là một tập đóng. Từ $I \subseteq X$, ta được $\Phi(I) \subseteq \Phi(X) \subseteq X$. Điều này đúng với mỗi tập đóng $X$, nên $\Phi(I) \subseteq I$. Khi đó $\Phi(\Phi(I)) \subseteq \Phi(I)$, nên $\Phi(I)$ đóng, và $I \subseteq \Phi(I)$.
:::

::: solution exr:impd-no-fixed-point
Gọi $\Phi(X)$ là tập mọi số không thuộc $X$, với công thức $\neg P(x)$. Không tập nào bằng phần bù của chính nó. Tập $I^{< 0}$ rỗng, và $I^0$ là tập mọi số. Vậy $I^{< \alpha}$ là tập mọi số với mỗi $\alpha \ge 1$, và $I^{\alpha}$ rỗng với những $\alpha$ này. Hợp không lớn thêm nữa, nhưng nó chỉ đóng chứ không phải là một điểm bất động.
:::

::: solution exr:impd-countable
Gọi $\alpha$ là số thứ tự nhỏ nhất với $I^{\alpha} = I^{< \alpha}$. Với mỗi $\beta < \alpha$, tập $I^{\beta} \setminus I^{< \beta}$ khác rỗng. Gọi $n_{\beta}$ là số nhỏ nhất của tập này. Số $n_{\beta}$ có giai đoạn $\beta$, nên các $\beta$ khác nhau có các $n_{\beta}$ khác nhau. Vậy có một đơn ánh từ $\alpha$ vào tập các số tự nhiên.
:::

::: solution exr:impd-accessible
Gọi $I$ là phần đạt tới được. Vì $\Phi(I) = I$, $x \in I$ đúng khi và chỉ khi mọi $y \sqsubset x$ đều thuộc $I$.

1. Nếu $x \notin I$ thì có một $x_1 \sqsubset x$ không thuộc $I$, có một $x_2 \sqsubset x_1$ không thuộc $I$, và cứ thế tiếp tục. Dãy này dùng tiên đề chọn, ở dạng yếu của nó dành cho các dãy. Để có chiều kia, gọi $X$ là tập mọi $x$ không có dãy nào như vậy. Nếu mọi $y \sqsubset x$ đều thuộc $X$ thì $x$ thuộc $X$, vì một dãy từ $x$ cho ta một dãy từ $x_1$. Vậy $X$ đóng, và $I \subseteq X$.
2. Nếu $x \in I$ và $y \sqsubset x$ thì $y \in I$. Một tập con khác rỗng của $I$ mà không có phần tử nhỏ nhất sẽ cho ta một dãy giảm vô hạn, trái với phần 1. Vậy $I$ được sắp thứ tự tốt. Giai đoạn của $x$ là số thứ tự nhỏ nhất lớn hơn giai đoạn của mọi $y \sqsubset x$. Bằng quy nạp, đó là kiểu thứ tự của tập mọi $y \sqsubset x$.
:::

::: solution exr:impd-epsilon-values
Gọi $\beta$ là số thứ tự nhỏ nhất với $\psi(\beta) \ge \eta$. Khi đó $\beta \le \alpha$. Nếu $\beta = 0$ thì $\psi(\beta) = \varepsilon_0 \le \eta$. Nếu $\beta$ là một số giới hạn thì $\psi(\beta)$ là cận trên nhỏ nhất của những giá trị dưới $\eta$. Nếu $\beta = \beta_0 + 1$ thì $\psi(\beta_0) < \eta$, và $\psi(\beta)$ là số epsilon kế tiếp sau $\psi(\beta_0)$. Trong mọi trường hợp, $\psi(\beta) \le \eta$. Vậy các giá trị của $\psi$ là các số epsilon cho đến số thứ tự Bachmann-Howard, và số này là giá trị lớn nhất.
:::

::: solution exr:impd-psi-omega-plus
Theo phần 1 của @lem:impd-closed, $\Omega + \alpha$ thuộc $C(\Omega + \alpha)$ khi và chỉ khi $\alpha < \psi(\Omega + \alpha)$. Ta dùng quy nạp theo $\alpha$. Với $\alpha = 0$, cả hai vế là $\kappa$. Tại các số giới hạn, cả hai vế đều liên tục.

Giả sử khẳng định đúng với $\alpha < \varphi_2(1)$. Theo phần 3 của bổ đề, ta phải chỉ ra $\alpha < \varepsilon_{\kappa + \alpha}$. Nếu điều này sai thì $\alpha \le \kappa + \alpha \le \varepsilon_{\kappa + \alpha} \le \alpha$. Vậy $\alpha = \kappa + \alpha = \varepsilon_{\alpha}$, và $\alpha$ là một giá trị của $\varphi_2$. Giá trị này không phải là $\kappa$, vì $\kappa + \kappa > \kappa$. Vậy $\alpha \ge \varphi_2(1)$, mâu thuẫn.
:::

::: solution exr:impd-without-condition
Nếu $\xi < \alpha$ thì $C'(\xi) \subseteq C'(\alpha)$ và $\psi'(\xi) \in C'(\alpha)$. Vậy $\psi'(\xi) \le \psi'(\alpha)$, và hai số này không bằng nhau. Do đó $\psi'$ tăng ngặt, và $\alpha \le \psi'(\alpha)$ với mọi $\alpha$, như trong @ex:tfr-increasing. Vậy $\psi'(\Omega) \ge \Omega$. Vì $\Omega \in C'(\Omega)$, giá trị này lớn hơn $\Omega$.

Lập luận không còn đúng là “$C(\alpha)$ đếm được”. Bây giờ một cách dựng được dùng $\psi'(\xi)$ với mỗi $\xi < \Omega$, kể cả khi $\xi$ không có cách dựng nào. Vậy số các cách dựng là không đếm được.
:::

::: solution exr:impd-psi-multiples
Theo @eq:impd-base-omega với $\delta = 1$, số $\sigma = \Omega \cdot (1 + \alpha)$ thuộc $C(\sigma)$ khi và chỉ khi $1 + \alpha < \psi(\sigma)$. Ta dùng quy nạp theo $\alpha$. Với $\alpha = 0$, khẳng định là $\psi(\Omega) = \varphi_2(0)$, và tại các số giới hạn, cả hai vế đều liên tục. Giả sử nó đúng với $\alpha < \varphi_3(0)$. Các số thứ tự có $\varphi_2(\alpha) = \alpha$ là các giá trị của $\varphi_3$, nên $\alpha < \varphi_2(\alpha)$, và cũng có $1 + \alpha < \varphi_2(\alpha) = \psi(\sigma)$. Theo @lem:impd-step với $\gamma = 1$, $\psi(\sigma + \Omega)$ là giá trị kế tiếp của $\varphi_2$, tức là $\varphi_2(\alpha + 1)$.

Tại $\alpha = \varphi_3(0)$, giá trị là $\varphi_3(0)$, và đây cũng là $\psi(\Omega^2)$. Vậy $\psi(\Omega \cdot (1 + \alpha)) = \varphi_3(0)$ với mọi $\alpha$ lớn hơn nhưng vẫn dưới $\Omega$.
:::

::: solution exr:impd-sums-alone
Cho $\zeta = \omega^c$ với $c \ge 1$ và $\zeta \le \Omega$. Tập nhỏ nhất chứa $\Omega$ và mọi số thứ tự dưới $\zeta$ và đóng dưới các tổng bây giờ là
$$ D_{\zeta} = \{ \Omega \cdot n + x : n < \omega, \; x < \zeta \} . $$
Như trong @lem:impd-closed, ta thấy rằng $\chi(\alpha)$ là số $\zeta$ nhỏ nhất thuộc loại này sao cho $\chi(\nu) < \zeta$ với mọi $\nu < \alpha$ thuộc $D_{\zeta}$. Chứng minh vẫn như cũ, với “lũy thừa của $\omega$” thay cho “số epsilon”. Nếu $\alpha < \chi(\alpha)$ hoặc $\alpha = \Omega$ thì $\chi(\alpha + 1)$ là lũy thừa kế tiếp của $\omega$. Tại các số giới hạn, $\chi$ liên tục.

Vậy $\chi(0) = \omega$. Với $\alpha < \varepsilon_0$, ta có $\alpha < \omega^{1 + \alpha}$, và phép quy nạp cho ta $\chi(\alpha) = \omega^{1 + \alpha}$ và $\chi(\varepsilon_0) = \varepsilon_0$. Với $\varepsilon_0 \le \alpha \le \Omega$, mọi $\nu < \alpha$ thuộc $D_{\varepsilon_0}$ đều nhỏ hơn $\varepsilon_0$, nên $\chi(\alpha) = \varepsilon_0$. Lũy thừa kế tiếp của $\omega$ là $\chi(\Omega + 1) = \omega^{\varepsilon_0 + 1} = \varepsilon_0 \cdot \omega$.
:::

::: solution exr:impd-open-game
Một vị trí cũng cho biết đến lượt ai đi. Gọi $\Phi(X)$ là tập gồm các vị trí của $G$, các vị trí mà Anna có một nước đi vào $X$, và các vị trí mà Ben đi và mọi nước đi của anh ta đều dẫn vào $X$. Toán tử này đơn điệu. Gọi $I$ là tập mà nó định nghĩa.

*Từ $p \in I$, Anna thắng.* Nếu $p \notin G$ có giai đoạn $\alpha$ thì Anna có thể đi đến một vị trí có giai đoạn nhỏ hơn, hoặc mọi nước đi của Ben đều dẫn đến một vị trí như vậy. Cô luôn đi theo cách này. Các giai đoạn giảm, nên ván chơi đạt tới $G$.

*Từ $p \notin I$, Ben thắng.* Vì $p \notin \Phi(I)$, vị trí này không thuộc $G$, không nước đi nào của Anna dẫn vào $I$, và Ben có một nước đi không dẫn vào $I$. Anh ta chọn nước đi ấy. Vậy ván chơi luôn ở ngoài $I$, và nó không bao giờ đạt tới $G$.
:::

::: solution exr:impd-consistency
Các mã của @def:onot-code là các ký hiệu số thứ tự không có $\Omega$ và $\psi$, và chúng có cùng thứ tự. Trong thứ tự của các ký hiệu số thứ tự, đó là những ký hiệu số thứ tự ở dưới $\psi(0)$. Vậy @thm:impd-lower với $t = \psi(0)$ cho ta $\mathrm{TI}(\varepsilon_0, F)$ trong $\mathsf{ID}_1$ với mỗi công thức $F$ trong ngôn ngữ của nó.

Lý thuyết $\mathsf{ID}_1$ chứa $\mathsf{PA}$, nên nó định nghĩa được các ký hiệu hàm của $\mathsf{PRA}$ và chứng minh được các phương trình của chúng. Theo @lem:onot-ti-descent, nó chứng minh nguyên lý giảm cho hàm $d$ của @thm:gent-consistency, và theo định lý này, nó chứng minh $\mathrm{Con}_{\mathsf{PA}}$.

Điều phải được hình thức hóa là chứng minh trong $\mathsf{PRA}$ rằng $d$ giảm chừng nào còn có một chứng minh của $0 = 1$. Việc này đã được làm trong Chương 4 với tên của các phép suy dẫn vô hạn, và các tên ấy là những biểu thức hữu hạn. Phép dịch các mã thành ký hiệu số thứ tự cũng là đệ quy nguyên thủy. Không cần một phép suy dẫn vô hạn nào và không cần một số thứ tự không đếm được nào.
:::

::: solution exr:impd-gammas

1. Theo @exr:pdic-gamma-normal, $\eta \mapsto \varphi_{\eta}(0)$ là hàm chuẩn tắc. Các điểm bất động của nó không có cận trên, và một giới hạn của các điểm bất động là một điểm bất động. Vậy danh sách của chúng cũng là một hàm chuẩn tắc. Do đó $\alpha \le \Gamma_{\alpha}$ với mọi $\alpha$, và hai số này khác nhau với $\alpha < \kappa$.
2. Cho $\beta = \omega^{b_1} + \dots + \omega^{b_k}$ ở dạng chuẩn. Ta có $\Omega^{\Omega} = \omega^{\Omega^2}$ và $\Omega^2 = \omega^{\Omega \cdot 2}$. Vậy $\Omega^{\Omega} \cdot \beta$ là tổng của các lũy thừa $\omega^{\Omega^2 + b_i}$. Tập $D_{\zeta}$ chứa $\Omega^2$. Theo phần 1 của @lem:impd-closed, tổng này thuộc $D_{\zeta}$ khi và chỉ khi mọi $b_i$ đều nhỏ hơn $\zeta$, tức là khi và chỉ khi $\beta < \zeta$.
3. Ta dùng quy nạp theo $\alpha$. Với $\alpha = 0$, đây là @thm:impd-psi-values, và tại các số giới hạn, cả hai vế đều liên tục. Giả sử khẳng định đúng với $\alpha < \kappa$, và đặt $\sigma = \Omega^{\Omega} \cdot (1 + \alpha)$. Theo phần 1, $1 + \alpha < \Gamma_{\alpha} = \psi(\sigma)$, nên $\sigma \in C(\sigma)$ theo phần 2. Bổ đề nói rằng $\psi(\sigma + \Omega^{\Omega})$ là phần tử kế tiếp của $E_{\Omega}$ sau $\Gamma_{\alpha}$. Đó là $\Gamma_{\alpha + 1}$. Với $\alpha = \kappa$, ta được $\psi(\Omega^{\Omega} \cdot \kappa) = \kappa$.
4. Viết $\nu = \Omega^{\Omega} \cdot \beta + \rho$ với $\beta < \Omega$ và $\rho < \Omega^{\Omega}$. Nếu $\beta = 0$ thì $\psi(\nu) \le \Gamma_0 < \kappa$. Nếu $\beta$ khác 0 thì phần đầu của tổng thuộc $D_{\kappa}$, nên $\beta < \kappa$. Do đó $\psi(\nu) \le \psi(\Omega^{\Omega} \cdot (1 + \beta + 1)) = \Gamma_{\beta + 1} < \kappa$. Vậy $\kappa$ thỏa mãn @eq:impd-psi-least cho $\Omega^{\Omega + 1}$, và $\psi(\Omega^{\Omega + 1}) \le \kappa$. Theo phần 3, giá trị này ít nhất bằng $\kappa$.
5. Đó là điểm bất động kế tiếp $\kappa'$ của $\alpha \mapsto \Gamma_{\alpha}$. Đặt $\sigma = \Omega^{\Omega + 1}$. Như trong phần 3, $\psi(\sigma + \Omega^{\Omega} \cdot \alpha) = \Gamma_{\kappa + \alpha}$ với mọi $\alpha \le \kappa'$. Trong bước quy nạp, ta cần $\alpha < \Gamma_{\kappa + \alpha}$ với $\alpha < \kappa'$. Nếu điều này sai thì $\alpha = \kappa + \alpha = \Gamma_{\alpha}$. Vậy $\alpha$ là một điểm bất động, và nó không phải là $\kappa$, vì $\kappa + \kappa > \kappa$. Với $\alpha = \kappa'$, giá trị là $\Gamma_{\kappa'} = \kappa'$. Cận trên có được như trong phần 4, với $\nu = \sigma + \Omega^{\Omega} \cdot \beta + \rho$.
:::

::: solution exr:impd-list
Có 13 ký hiệu số thứ tự như vậy:
$$ \begin{gathered} \Omega + 2, \; \Omega + \omega, \; \Omega + \psi(0) + 1, \; \Omega + \psi(0) \cdot 2, \; \Omega + \psi(1), \; \Omega + \psi(\psi(0)), \; \Omega + \psi(\Omega), \\ \Omega \cdot 2 + 1, \; \Omega \cdot 2 + \psi(0), \; \Omega \cdot 3, \; \omega^{\Omega + 1}, \; \omega^{\Omega + \psi(0)}, \; \omega^{\Omega \cdot 2} . \end{gathered} $$
Gọi $M_n$ là ký hiệu số thứ tự lớn nhất có kích thước $n$. Chương trình tìm thấy $M_1 = \Omega$, $M_2 = \Omega \cdot 2$ và sau đó $M_{n + 1} = \omega^{M_n}$. Ký hiệu số thứ tự lớn nhất dưới $\Omega$ là $\psi(0)$ đối với kích thước 1 và là $\psi(M_n)$ đối với kích thước $n + 1$.

Lý do như sau. Cho $n \ge 2$. Một số hạng có kích thước $n + 1$ có một đối số có kích thước $n$, nên nó không lớn hơn $\omega^{M_n}$. Một tổng của nhiều số hạng chỉ có những số hạng có kích thước nhỏ hơn. Chúng không lớn hơn $M_n < \omega^{M_n}$, nên tổng nhỏ hơn lũy thừa này của $\omega$. Ở dưới $\Omega$, lập luận vẫn như vậy: $\psi(M_n)$ là một số epsilon, và nó lớn hơn $\psi(M_{n - 1})$. Nó là một ký hiệu số thứ tự, vì $K(M_n) = \emptyset$.

Ta có $\Gamma_0 = \psi(\Omega^{\Omega})$, và $\Omega^{\Omega} = \omega^{\Omega^2} = \omega^{\omega^{\Omega \cdot 2}} = M_4$. Vậy $\Gamma_0$ có kích thước 5, và nó là ký hiệu số thứ tự đếm được lớn nhất có kích thước này.
:::

::: solution exr:impd-lean-least
Tập $I$ là tập con của mỗi tập đóng. Phần còn lại là @exr:impd-intersection.

```lean
import Mathlib

example (Φ : Set ℕ → Set ℕ) (hΦ : Monotone Φ) :
    let I : Set ℕ := {n | ∀ X, Φ X ⊆ X → n ∈ X}
    Φ I = I ∧ ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F := by
  intro I
  have least : ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F :=
    fun F hF n hn => hn F hF
  have closed : Φ I ⊆ I :=
    fun n hn X hX => hX (hΦ (least X hX) hn)
  exact ⟨closed.antisymm (least _ (hΦ closed)), least⟩
```
:::
