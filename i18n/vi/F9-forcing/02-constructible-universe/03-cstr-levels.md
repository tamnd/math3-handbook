---
title: "Các tầng của L"
source: content/F9-forcing/02-constructible-universe/03-cstr-levels.md
source_hash: "8788afeb"
translator: agent
reviewed_by: ""
---

Phân cấp $V_\alpha$ lặp lại phép lấy tập lũy thừa. Thay vào đó, ta lặp lại phép lấy tập lũy thừa định nghĩa được. Các tầng đầu tiên là
$$ L_0 = \emptyset, \quad L_1 = \{0\}, \quad L_2 = \{0, 1\}, \quad L_3 = \{0, 1, \{1\}, 2\} , $$
và chúng hữu hạn và bắc cầu. Vậy theo @prop:cstr-def-finite, không mất gì cả: $L_4$ có $2^4 = 16$ phần tử, và $L_5$ có $2^{16} = 65536$. Cho đến đây, hai phân cấp bằng nhau.

::: definition def:cstr-l (Vũ trụ xây dựng được)
Ta định nghĩa bằng đệ quy trên các số thứ tự
$$ L_0 = \emptyset, \qquad L_{\alpha + 1} = \operatorname{Def}(L_\alpha), \qquad L_\lambda = \bigcup_{\alpha < \lambda} L_\alpha \ \text{ với số thứ tự giới hạn } \lambda . $$
**Vũ trụ xây dựng được** là lớp $\mathbf{L} = \bigcup_{\alpha \in \mathbf{Ord}} L_\alpha$. Một tập trong $\mathbf{L}$ được gọi là *xây dựng được theo nghĩa Gödel*.
:::

Hình học có một khái niệm khác về tập xây dựng được, cho các hợp của những tập đóng địa phương, và khái niệm đó không liên quan gì đến khái niệm này. Trong cuốn này, từ đó luôn có nghĩa là “thuộc $\mathbf{L}$”.

*Bậc xây dựng* (order of construction) của $x \in \mathbf{L}$ là $\alpha$ nhỏ nhất với $x \in L_{\alpha + 1}$. Số thứ tự $\beta$ nhỏ nhất với $x \in L_\beta$ luôn là một số thứ tự kế tiếp, vì các tầng giới hạn là các hợp.

@fig:cstr-two-cones so sánh hai phân cấp.

::: figure fig:cstr-two-cones {fig=f9-cstr-two-cones width=0.8}
Hình nón của $\mathbf{V}$ và hình nón của $\mathbf{L}$ trên cùng một trục các số thứ tự. Đến $\omega$, các tầng trùng nhau. Phía trên $\omega$, tầng $L_\alpha$ là một phần của $V_\alpha$. Cả hai chứa cùng các số thứ tự. Có thể xảy ra trường hợp hai hình nón bằng nhau.
:::

::: proposition prop:cstr-levels (Các tính chất của các tầng)
Lý thuyết ZF chứng minh, với mọi số thứ tự $\alpha$ và $\beta$:

1. tầng $L_\alpha$ bắc cầu, và $L_\beta \subseteq L_\alpha$ với $\beta \le \alpha$;
2. ta có $L_\alpha \cap \mathbf{Ord} = \alpha$, và $L_\alpha$ và $\alpha$ là các phần tử của $L_{\alpha + 1}$;
3. ta có $L_\alpha \subseteq V_\alpha$, và $L_n = V_n$ với mỗi $n \le \omega$;
4. ta có $|L_\alpha| = |\alpha|$ với mỗi $\alpha$ vô hạn.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo $\alpha$. Trường hợp $\alpha = 0$ rõ ràng. Nếu $L_\alpha$ bắc cầu thì $L_\alpha \subseteq \operatorname{Def}(L_\alpha) = L_{\alpha + 1}$, và $L_{\alpha + 1}$ bắc cầu, theo phần 4 của @prop:cstr-def-basic. Một tầng $L_\beta$ với $\beta \le \alpha$ là một tập con của $L_\alpha$, nên cũng là một tập con của $L_{\alpha + 1}$. Với $\lambda$ giới hạn, tập $L_\lambda$ là một hợp của các tập bắc cầu, nên nó bắc cầu, và mỗi tầng trước đó là một tập con của nó.

*Phần 2.* Ta chứng minh $L_\alpha \cap \mathbf{Ord} = \alpha$ bằng quy nạp. Điều này rõ ràng với $0$, và nó được giữ khi lấy hợp. Giả sử nó đúng với $\alpha$. Một số thứ tự $\gamma \in L_{\alpha + 1}$ là một tập con của $L_\alpha$. Các phần tử của nó là số thứ tự, nên $\gamma \subseteq \alpha$, và $\gamma \le \alpha$. Điều này cho $L_{\alpha + 1} \cap \mathbf{Ord} \subseteq \alpha + 1$. Với bao hàm còn lại, ta có $\alpha \subseteq L_\alpha \subseteq L_{\alpha + 1}$, và ta phải chỉ ra $\alpha \in L_{\alpha + 1}$. Công thức “$x$ là một số thứ tự” là $\Delta_0$ (@prop:absm-basic-notions), và $L_\alpha$ bắc cầu. Vậy
$$ \alpha = \{x \in L_\alpha : (L_\alpha, \in) \models x \text{ là một số thứ tự}\} \in \operatorname{Def}(L_\alpha) . $$
Ngoài ra $L_\alpha \in \operatorname{Def}(L_\alpha)$, theo phần 1 của @prop:cstr-def-basic.

*Phần 3.* Khẳng định đầu được chứng minh bằng quy nạp, với $\operatorname{Def}(L_\alpha) \subseteq \mathcal{P}(L_\alpha) \subseteq \mathcal{P}(V_\alpha)$. Với $n < \omega$, tập $V_n$ hữu hạn, và $L_{n+1} = \operatorname{Def}(V_n) = \mathcal{P}(V_n) = V_{n+1}$ theo @prop:cstr-def-finite. Lấy hợp, ta được $L_\omega = V_\omega$.

*Phần 4.* Theo phần 2, $\alpha \subseteq L_\alpha$, nên $|\alpha| \le |L_\alpha|$. Với chiều kia, ta không được nói rằng một hợp của $|\alpha|$ tập có lực lượng không quá $|\alpha|$ thì có lực lượng không quá $|\alpha|$, vì điều này dùng tiên đề chọn. Ta dựng lần lượt từng ánh xạ theo một quy trình cố định.

Đặt $\kappa = |\alpha|$. Cố định một song ánh $g$ từ $\kappa$ lên $\alpha$. Theo @thm:crd-hessenberg, cố định một song ánh từ $\kappa \times \kappa$ lên $\kappa$. Từ song ánh này, bằng đệ quy theo độ dài, ta được một ánh xạ từ $\kappa$ lên tập mọi dãy hữu hạn trong $\kappa$. Ta cũng cố định một ánh xạ từ $\omega$ lên tập các mã của công thức, theo @thm:zfc-ackermann. Số lựa chọn này là hữu hạn. Từ chúng ta được một ánh xạ $e$ từ $\kappa$ lên tập các cặp $(\varphi, s)$ gồm một mã và một phép gán $s$ có giá trị trong $\kappa$.

*Quy trình.* Cho $f$ là một ánh xạ từ $\kappa$ lên một tập $A$. Định nghĩa $f^+$ trên $\kappa$ như sau. Cho $e(\xi) = (\varphi, s)$. Nếu $f \circ s$ xác định trên mọi biến tự do của $\varphi$, có thể trừ $x_0$, thì đặt $f^+(\xi) = D(A, \varphi, f \circ s)$. Nếu không, đặt $f^+(\xi) = A$. Mỗi phép gán có giá trị trong $A$ có dạng $f \circ s$ với một $s$ nào đó, vì nó chỉ có hữu hạn giá trị. Vậy $f^+$ ánh xạ $\kappa$ lên $\operatorname{Def}(A)$.

*Phép đệ quy.* Ta định nghĩa các ánh xạ $f_\beta$ từ $\kappa$ lên $L_\beta$ với $1 \le \beta \le \alpha$. Đặt $f_1(\xi) = 0$ với mỗi $\xi$, và đặt $f_{\beta + 1} = (f_\beta)^+$. Với $\lambda$ giới hạn và một cặp $(\xi, \eta)$ ứng với số $\zeta < \kappa$, đặt $f_\lambda(\zeta) = f_{g(\xi)}(\eta)$ nếu $1 \le g(\xi) < \lambda$, và $f_\lambda(\zeta) = 0$ nếu không. Vì $g$ là một ánh xạ lên $\alpha$, mỗi $\beta < \lambda$ là một giá trị $g(\xi)$, nên $f_\lambda$ là một ánh xạ lên $L_\lambda$. Không bước nào thực hiện một phép chọn, nên đây là một phép đệ quy như trong @thm:tfr-recursion. Vậy $f_\alpha$ ánh xạ $\kappa$ lên $L_\alpha$. Nếu ta cho $x \in L_\alpha$ ứng với $\xi$ nhỏ nhất có $f_\alpha(\xi) = x$ thì ta được một đơn ánh vào $\kappa$. Vậy $|L_\alpha| \le \kappa$.
:::

@fig:cstr-sizes so sánh lực lượng của $V_\alpha$ và $L_\alpha$.

::: figure fig:cstr-sizes {fig=f9-cstr-sizes width=0.95}
Lực lượng của các tầng gần $\omega$. Hàng trên là $V_\alpha$, và hàng dưới là $L_\alpha$. Chúng bằng nhau cho đến $\omega$. Sau đó mỗi $L_\alpha$ với $\alpha$ đếm được là đếm được, còn $V_{\omega + 1}$ đã có $2^{\aleph_0}$ phần tử. Số $\beth_{\omega_1}$ (@def:crd-beth) thu được từ $\aleph_0$ bằng $\omega_1$ bước lấy tập lũy thừa. Tầng $L_\alpha$ đầu tiên không đếm được là $L_{\omega_1}$.
:::

Phần 4 cho nhiều hơn một con số. Nếu $x \in \mathbf{L}$ thì $x \subseteq L_\alpha$ với một $\alpha$ vô hạn nào đó, và một song ánh từ một số thứ tự lên $L_\alpha$ cho một thứ tự tốt của $x$. Vậy trong ZF, mỗi tập xây dựng được có thể được sắp thứ tự tốt. Ta dùng điều này trong Mục 2.5.

::: example ex:cstr-stages (Một tập xuất hiện khi nào?)
Số thứ tự $\omega + 3$ thuộc $L_{\omega + 4}$ và không thuộc $L_{\omega + 3}$, theo phần 2.

Tập $E$ các số chẵn là một tập con của $L_\omega$, và nó vô hạn, nên nó không thuộc $L_\omega$. Tập này thuộc $L_{\omega + 1}$. Để thấy điều đó ta cần một công thức trên $V_\omega$, và “có một số tự nhiên $m$ với $x = m + m$” là một công thức như vậy, nếu $V_\omega$ có thể nói về phép cộng. Điều đó làm được: $x = m + m$ khi và chỉ khi có một hàm $f$ có tập xác định $m + 1$, với $f(0) = m$, $f(i + 1) = f(i) + 1$ khi $i < m$, và $f(m) = x$. Hàm $f$ này là một tập hữu hạn các cặp số, nên nó thuộc $V_\omega$.

Tập $\{\omega, 5\}$ là một tập con hữu hạn của $L_{\omega + 1}$, nên nó thuộc $L_{\omega + 2}$. Nó không phải là một tập con của $L_\omega$, nên nó không thuộc $L_{\omega + 1}$.
:::

## Những tập số nào xuất hiện trước?

Cho $\mathfrak{N} = (\omega, 0, S, +, \cdot, <)$ là mô hình chuẩn của số học (@def:pa-standard-model). Một tập con của $\omega$ được gọi là *tập số học* nếu nó định nghĩa được trong $\mathfrak{N}$. Tập các số chẵn và tập các số nguyên tố là các tập số học. Mỗi tập số mà một chương trình quyết định cũng vậy, theo định lý biểu diễn (@prop:inc-representability).

::: proposition prop:cstr-arithmetical (Các số thực mới đầu tiên)
1. Một tập $X \subseteq \omega$ thuộc $L_{\omega + 1}$ khi và chỉ khi nó là tập số học.
2. Cho $\mathrm{Tr} \subseteq \omega$ là tập các số Gödel của các câu đúng của số học. Khi đó $\mathrm{Tr} \in L_{\omega + 2}$ và $\mathrm{Tr} \notin L_{\omega + 1}$.
:::

Chứng minh của phần 2 là chứng minh khó nhất của mục này. Ở lần đọc đầu bạn có thể bỏ qua nó. Phần còn lại của chương chỉ dùng phát biểu.

::: proof
*Phần 1, từ số học đến tập hợp.* Tập $\omega$ định nghĩa được trên $V_\omega$, vì các số thứ tự trong $V_\omega$ là các số tự nhiên. Tổng định nghĩa được bằng các hàm hữu hạn của @ex:cstr-stages. Với tích, lấy $f(0) = 0$ và $f(i + 1) = f(i) + m$. Vậy trong một công thức nói về $\mathfrak{N}$, ta có thể thay mỗi phát biểu $k = m + n$, $k = m \cdot n$, $k = S(m)$ và $m < n$ bằng một công thức nói về $(V_\omega, \in)$, và giới hạn mỗi lượng từ vào $\omega$. Công thức mới định nghĩa cùng một tập số trên $V_\omega$.

*Phần 1, từ tập hợp đến số học.* Ta dùng song ánh Ackermann $d$ từ $\omega$ lên $V_\omega$ (@thm:zfc-ackermann). Ở đây $d(m) \in d(n)$ khi và chỉ khi bit $m$ của $n$ là 1. Một chương trình quyết định điều này, nên quan hệ đó định nghĩa được trong $\mathfrak{N}$ bằng một công thức $\varepsilon(m, n)$. Trong một công thức $\varphi$ nói về $V_\omega$, ta thay $u \in v$ bằng $\varepsilon(u, v)$. Tại $n$, công thức mới $\varphi^*$ có trong $\mathfrak{N}$ giá trị chân lý mà $\varphi$ có trong $V_\omega$ tại $d(n)$. Một tham số $p = d(k)$ trở thành số $k$, và số này định nghĩa được. Bây giờ cho $\varphi$ định nghĩa một tập $X \subseteq \omega$ trên $V_\omega$. Số $n$, xem như một tập, có mã $c(n)$, với $c(0) = 0$ và $c(n + 1) = c(n) + 2^{c(n)}$. Một chương trình tính $c$, nên đồ thị của nó định nghĩa được trong $\mathfrak{N}$. Khi đó $n \in X$ khi và chỉ khi $\varphi^*$ đúng tại $c(n)$, và đây là một công thức nói về $\mathfrak{N}$.

Cách này cũng dùng được cho một tập $Y \subseteq V_\omega$: tập $Y$ thuộc $L_{\omega + 1}$ khi và chỉ khi tập các mã của các phần tử của nó là tập số học. Để làm điều này, ta cần hàm cho mỗi $x \in V_\omega$ ứng với mã của nó. Hàm này định nghĩa được trên $V_\omega$, vì mã của $x$ được tìm bằng một hàm hữu hạn trên $\{x\} \cup \operatorname{TC}(x)$.

*Phần 2.* Theo định lý Tarski (@thm:inc-tarski), $\mathrm{Tr}$ không phải là tập số học, nên nó không thuộc $L_{\omega + 1}$ theo phần 1.

Ta chỉ ra rằng nó nằm cao hơn một tầng. Cho $S_n$ là tập các cặp $(g, a)$ với $\mathfrak{N} \models \psi[a]$. Ở đây $g$ là số Gödel của một công thức $\psi$ có không quá $n$ phép nối và lượng từ, và $a$ là một phép gán các số cho các biến tự do của nó. Mỗi $S_n$ là một tập con của $V_\omega$.

*Mỗi $S_n$ thuộc $L_{\omega + 1}$.* Ta dùng quy nạp theo $n$. Với $n = 0$, các công thức là các đẳng thức và bất đẳng thức giữa các hạng thức, và một chương trình tìm được giá trị chân lý của chúng. Vậy $S_0$ định nghĩa được trên $V_\omega$. Nếu một công thức định nghĩa $S_n$ trên $V_\omega$ thì ta được một công thức cho $S_{n+1}$. Chẳng hạn, với một công thức có số Gödel $g$ và có dạng $\exists v_i\, \psi$, ta có $(g, a) \in S_{n+1}$ nếu có một số $b$ cho $(g', a') \in S_n$. Ở đây $g'$ là số Gödel của $\psi$, và $a'$ là $a$ với giá trị $b$ tại $v_i$, thu hẹp về các biến tự do của $\psi$. Các trường hợp khác tương tự. Công thức cho $S_{n+1}$ dài hơn công thức cho $S_n$, nên cách này không cho một công thức duy nhất trên $V_\omega$ cho mọi $n$.

*Một công thức trên $L_{\omega + 1}$.* Các quy tắc chân lý nói rằng các cặp cho một công thức phụ thuộc như thế nào vào các cặp cho các phần của nó. Ta nói rằng một tập $S \subseteq V_\omega$ *tuân theo các quy tắc đến* $n$ nếu các quy tắc này đúng với mỗi công thức có không quá $n$ phép nối và lượng từ, và $S$ chỉ chứa các cặp cho những công thức như vậy. Bằng quy nạp theo số ký hiệu, $S_n$ là tập duy nhất tuân theo các quy tắc đến $n$. Mọi lượng từ trong điều kiện này chạy trên $V_\omega$. Các quan hệ giữa các số Gödel mà điều kiện nhắc đến, và tập $S_0$, được các chương trình quyết định, nên chúng là các phần tử của $L_{\omega + 1}$. Ta lấy chúng và $V_\omega$ làm tham số. Khi đó
$$ t \in \mathrm{Tr} \iff \text{có } n \in \omega \text{ và } S \text{ sao cho } S \text{ tuân theo các quy tắc đến } n \text{ và } (t, \emptyset) \in S . $$
Trên $L_{\omega + 1}$, biến $S$ nhận được mỗi $S_n$ làm giá trị, như ta đã chứng minh. Vậy công thức này định nghĩa $\mathrm{Tr}$ trên $L_{\omega + 1}$, và $\mathrm{Tr} \in L_{\omega + 2}$.
:::

@fig:cstr-arithmetic cho thấy các tập số này xuất hiện ở đâu.

::: figure fig:cstr-arithmetic {fig=f9-cstr-arithmetic width=0.95}
Các tập số tự nhiên trong các tầng đầu tiên. Các tập hữu hạn thuộc $L_\omega$, các tập số học thuộc $L_{\omega + 1}$, và tập $\mathrm{Tr}$ các câu đúng xuất hiện trong $L_{\omega + 2}$. Sau đó các tập mới tiếp tục xuất hiện.
:::

Ở bước $\omega + 1$, các lượng từ của một công thức chạy trên các đối tượng hữu hạn. Ở bước $\omega + 2$, chúng còn chạy trên các tập gồm các đối tượng hữu hạn, và một trong các tập này có thể chứa mọi thông tin về chân lý cho đến một độ dài cho trước. Đây là điều mà mỗi tầng mới thêm vào: nó có thể nhìn tầng trước như một đối tượng đã hoàn thành.

::: check chk:cstr-levels
1. Tập $\{\omega + 1\}$ xuất hiện ở tầng nào, và tập $(\omega, \omega) = \{\{\omega\}\}$ xuất hiện ở tầng nào?
2. Vì sao $L_{\omega + 1}$ đếm được, và vì sao nó có một phần tử là một tập vô hạn các số nguyên tố?
3. Tập $L_{\omega + 1} = \operatorname{Def}(V_\omega)$ có đóng với hợp tùy ý các phần tử của nó không?
4. Chứng minh phần 4 của @prop:cstr-levels cố định hữu hạn đối tượng ở đâu, và vì sao điều này không phải là một lần dùng tiên đề chọn?
:::
