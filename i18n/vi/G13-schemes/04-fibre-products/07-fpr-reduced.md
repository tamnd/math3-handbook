---
title: "Cấu trúc rút gọn và ảnh"
source: content/G13-schemes/04-fibre-products/07-fpr-reduced.md
source_hash: "2113444e"
translator: agent
reviewed_by: ""
---

## Các lược đồ con đóng từ các iđêan

Để định nghĩa một lược đồ con đóng của một lược đồ $X$, ta cho một iđêan với mỗi tập mở afin. Các iđêan phải trùng nhau trên các tập nhỏ hơn.

::: lemma lem:fpr-ideals (Các lược đồ con đóng từ các iđêan) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ. Với mỗi tập mở afin $U$, cho $I_U$ là một iđêan của $\mathcal{O}_X(U)$ sao cho $I_{U_f} = I_U\,\mathcal{O}_X(U)_f$ với mỗi $f \in \mathcal{O}_X(U)$.

1. Có đúng một lược đồ con đóng $i : Z \to X$ sao cho $i^{-1}(U) = \operatorname{Spec}\mathcal{O}_X(U)/I_U$ với mỗi tập mở afin $U$.
2. Một cấu xạ $g : T \to X$ phân tích qua $Z$ khi và chỉ khi $g^\flat(I_U) = 0$ trong $\Gamma(g^{-1}(U), \mathcal{O}_T)$ với mọi tập $U$ của một phủ mở afin nào đó.
:::

::: proof
1. Đặt $Z_U = \operatorname{Spec}\mathcal{O}_X(U)/I_U$, một lược đồ con đóng của $U$. Cho $U$ và $V$ là các tập mở afin. Theo phần 3 của @prop:schm-basis, tập $U \cap V$ được phủ bởi các tập mở $W$ là tập mở cơ bản của cả $U$ và $V$. Theo điều kiện trên các iđêan, nghịch ảnh của $W$ trong $Z_U$ là $Z_W$, và nghịch ảnh của $W$ trong $Z_V$ cũng vậy. Điều này cho một đẳng cấu trên $W$ giữa hai nghịch ảnh. Một đẳng cấu trên $W$ là duy nhất, vì một cấu xạ phân tích qua một phép nhúng đóng theo nhiều nhất một cách (@cor:fpr-closed-pieces). Vậy các đẳng cấu này trùng nhau trên các phần giao, và chúng dán lại thành một đẳng cấu trên $U \cap V$ giữa các nghịch ảnh của $U \cap V$ trong $Z_U$ và trong $Z_V$. Điều kiện đối chu trình đúng nhờ cùng tính duy nhất ấy. Theo @thm:schm-glue, các $Z_U$ dán lại thành một lược đồ $Z$ với một cấu xạ $i$ đến $X$. Như trong @eq:fpr-preimage, $i^{-1}(U) = Z_U$. Vậy $i$ là một phép nhúng đóng trên mỗi $U$, và do đó là một phép nhúng đóng.

   Nếu $Z'$ là một lược đồ con đóng khác như vậy thì trên mỗi $U$ có đúng một đẳng cấu đến $Z$ trên $U$, và các đẳng cấu này dán lại với nhau.
2. Nếu $g = i \circ h$ thì $g^\flat(I_U) = h^\flat(i^\flat(I_U)) = 0$. Ngược lại, cho $g^\flat(I_U) = 0$ với các tập của phủ. Theo phần 3 của @prop:aff-closed có một $h_U : g^{-1}(U) \to Z_U$ duy nhất với $i \circ h_U = g$. Các $h_U$ trùng nhau trên các phần giao nhờ tính duy nhất, và chúng dán lại với nhau.
:::

Theo @cor:fpr-closed-pieces, mỗi lược đồ con đóng đến từ một họ các iđêan như vậy. Chương 8 gói họ này vào một bó iđêan. Không phải mỗi bó iđêan đều cho một lược đồ con đóng (@exr:fpr-dvr-ideal).

## Cấu trúc rút gọn

::: proposition prop:fpr-reduced (Cấu trúc rút gọn trên một tập đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $Z$ là một tập con đóng của một lược đồ $X$. Có đúng một lược đồ con đóng rút gọn của $X$ có tập nền là $Z$. Trên một tập mở afin $U$, iđêan của nó là
$$ I_U = \{ a \in \mathcal{O}_X(U) : a(x) = 0 \text{ với mọi } x \in Z \cap U \} . $$ {#eq:fpr-vanishing}
Cho $T$ là một lược đồ rút gọn và $g : T \to X$ là một cấu xạ với $g(T) \subseteq Z$. Khi đó $g$ phân tích qua lược đồ con đóng này theo đúng một cách.
:::

::: proof
*Các iđêan trùng nhau.* Cho $f \in \mathcal{O}_X(U)$. Một phân thức $a/f^n$ trong $\mathcal{O}_X(U)_f$ triệt tiêu tại mọi điểm của $Z \cap U_f$ khi và chỉ khi $af$ triệt tiêu tại mọi điểm của $Z \cap U$. Điều này có nghĩa là $af \in I_U$. Vậy $I_{U_f} = I_U\,\mathcal{O}_X(U)_f$, và @lem:fpr-ideals cho một lược đồ con đóng.

*Tập hợp và các hàm.* Cho $U = \operatorname{Spec} A$. Theo @thm:prsp-correspondence, $I_U$ là iđêan căn của tập đóng $Z \cap U$. Vậy $V(I_U) = Z \cap U$, và $A/I_U$ là một vành rút gọn.

*Tính duy nhất.* Cho $Z'$ là một lược đồ con đóng rút gọn có cùng tập nền. Trên $U$ nó là $\operatorname{Spec} A/J$ với một iđêan căn $J$ có $V(J) = Z \cap U$. Một iđêan căn được xác định bởi tập đóng của nó, nên $J = I_U$.

*Các cấu xạ từ các lược đồ rút gọn.* Cho $a \in I_U$. Hàm $g^\flat(a)$ trên $g^{-1}(U)$ có giá trị $0$ tại mỗi điểm $t$, vì $a(g(t)) = 0$ (@prop:lrs-vanish). Trên một tập mở afin của $g^{-1}(U)$, hàm này nằm trong mọi iđêan nguyên tố, nên nó là lũy linh. Lược đồ $T$ là rút gọn, nên $g^\flat(a) = 0$. Bây giờ dùng phần 2 của @lem:fpr-ideals. Cách phân tích là duy nhất theo @cor:fpr-closed-pieces.
:::

Ta gọi lược đồ con đóng này là **cấu trúc rút gọn cảm sinh** trên $Z$. Với $Z = X$ ta viết $X_{\mathrm{red}}$. Đây là lược đồ con đóng với các iđêan gồm các hàm lũy linh trên các tập mở afin, và mỗi cấu xạ $T \to X$ từ một lược đồ rút gọn phân tích qua $X_{\mathrm{red}}$. Vậy một cấu xạ $u : X \to Y$ cho một cấu xạ $X_{\mathrm{red}} \to Y_{\mathrm{red}}$.

::: pitfall pit:fpr-reduced (Chỗ nào cần tính rút gọn)
1. *Lược đồ $T$.* Cho $X = \operatorname{Spec} k[\varepsilon]$. Cấu xạ đồng nhất của $X$ có ảnh nằm trong tập nền của $X_{\mathrm{red}} = \operatorname{Spec} k$, nhưng nó không phân tích qua $X_{\mathrm{red}}$. Nếu có thì hàm $\varepsilon$ sẽ đi đến $0$.
2. *Phép giao.* Conic và tiếp tuyến của nó trong @ex:fpr-conic-lines là rút gọn, nhưng giao của chúng thì không. Phép toán “lấy cấu trúc rút gọn” làm mất bội $2$.
:::

Bây giờ ta có thể so sánh hai thứ tự trong định nghĩa của một phép nhúng. Cho $i : Z \to U$ là một phép nhúng đóng với $Z$ rút gọn, và cho $U$ là mở trong $X$. Trang bị cho bao đóng $\overline{Z}$ của $i(Z)$ trong $X$ cấu trúc rút gọn. Khi đó $\overline{Z} \cap U$ là một lược đồ con đóng rút gọn của $U$ với tập nền $i(Z)$. Vậy nó là $Z$, và $Z \to X$ là hợp thành của phép nhúng mở $Z \to \overline{Z}$ rồi một phép nhúng đóng.

## Ảnh của một cấu xạ

Ảnh của một cấu xạ là một tập hợp. Ta tìm một lược đồ con đóng chứa ảnh và nhỏ nhất có thể. Ta gọi một cấu xạ $g : T \to X$ là *tựa compact* nếu $g^{-1}(U)$ là tựa compact với mỗi tập mở afin $U$ của $X$. Chương 5 nghiên cứu các cấu xạ này. Nếu $T$ và $X$ là afin thì $g^{-1}(U) = T \times_X U$ là afin theo @lem:fpr-affine, nên $g$ là tựa compact.

::: proposition prop:fpr-image (Ảnh theo nghĩa lược đồ) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $g : T \to X$ là một cấu xạ tựa compact. Các iđêan $I_U = \ker\big(\mathcal{O}_X(U) \to \Gamma(g^{-1}(U), \mathcal{O}_T)\big)$ xác định một lược đồ con đóng $Z$ của $X$.

1. Cấu xạ $g$ phân tích qua $Z$. Nếu $g$ phân tích qua một lược đồ con đóng $Z'$ thì $Z \to X$ phân tích qua $Z'$.
2. Tập nền của $Z$ là bao đóng của $g(T)$.
3. Nếu $T$ là rút gọn thì $Z$ là cấu trúc rút gọn trên bao đóng này.
:::

::: proof
*Các iđêan trùng nhau.* Cho $U$ là afin, $f \in \mathcal{O}_X(U)$ và $T' = g^{-1}(U)$. Hàm $f$ cho một hàm $f'$ trên $T'$, và $g^{-1}(U_f) = T'_{f'}$. Cho $a/f^n$ nằm trong hạt nhân ứng với $U_f$. Khi đó phép kéo lùi $a'$ của $a$ bằng $0$ trên $T'_{f'}$. Lược đồ $T'$ là tựa compact, nên $f'^m a' = 0$ trên $T'$ với một $m$ nào đó, theo phần 1 của @lem:schm-qcqs. Vậy $f^ma \in I_U$ và $a/f^n \in I_U\,\mathcal{O}_X(U)_f$. Bao hàm kia là rõ từ định nghĩa của $I_U$. Vậy @lem:fpr-ideals áp dụng được.

1. Câu thứ nhất là phần 2 của @lem:fpr-ideals. Cho $g$ phân tích qua $Z'$, với các iđêan $I'_U$. Khi đó $I'_U$ đi đến $0$ trong $\Gamma(g^{-1}(U), \mathcal{O}_T)$, nên $I'_U \subseteq I_U$. Theo cùng bổ đề đó, $Z \to X$ phân tích qua $Z'$.
2. Tập nền của $Z$ là đóng và chứa $g(T)$. Cho $x \in X$ là một điểm nằm ngoài bao đóng của $g(T)$. Lấy một tập mở afin $U$ chứa $x$ mà không cắt $g(T)$. Khi đó $g^{-1}(U) = \varnothing$, và vành của nó là $0$. Vậy $I_U = \mathcal{O}_X(U)$, và $x \notin Z$.
3. Nếu $T$ là rút gọn thì vành $\Gamma(g^{-1}(U), \mathcal{O}_T)$ là rút gọn. Vậy $\mathcal{O}_X(U)/I_U$, một vành con của nó, là rút gọn. Dùng tính duy nhất trong @prop:fpr-reduced.
:::

Lược đồ con đóng $Z$ là **ảnh theo nghĩa lược đồ** của $g$. Với $T = \operatorname{Spec} B$ và $X = \operatorname{Spec} A$ nó là $\operatorname{Spec}$ của ảnh của $A \to B$.

::: example ex:fpr-images (Hai ảnh)
Cho $k$ là một trường.

1. Cấu xạ $\mathbb{A}^1_k \to \mathbb{A}^2_k$, $t \mapsto (t^2, t^3)$, ứng với $k[x, y] \to k[t]$. Hạt nhân là $(y^2 - x^3)$. Thật vậy, modulo đa thức này mỗi phần tử là $a(x) + b(x)y$, và nó đi đến $a(t^2) + b(t^2)t^3$ với các lũy thừa chẵn và lẻ của $t$. Vậy ảnh theo nghĩa lược đồ là đường cong bậc ba có điểm lùi. Cấu xạ từ đường thẳng đến nó là song ánh, nhưng không phải là một đẳng cấu. Bên ngoài gốc tọa độ, $t = y/x$ cho ánh xạ ngược, và trên gốc tọa độ, $k[t]/(t^2, t^3)$ có một iđêan nguyên tố.
2. *Một giới hạn của hai điểm.* Cho $T$ là lược đồ con đóng $x(x - t) = 0$ của $\operatorname{Spec} k[t, t^{-1}, x]$. Nó gồm các điểm $0$ và $t$ trên một đường thẳng, với $t \ne 0$. Ảnh của nó trong $\operatorname{Spec} k[t, x]$ là $\operatorname{Spec} k[t, x]/(x^2 - tx)$, vì $t$ không phải là một ước của không trong vành này. Thớ trên $t = 0$ là $\operatorname{Spec} k[x]/(x^2)$. Hai điểm gặp nhau trở thành một điểm với bội $2$.
:::

Nếu $g$ không phải là tựa compact thì phần 2 có thể sai. Trong @exr:fpr-thickenings ảnh của $g$ là một điểm đóng của đường thẳng, nhưng cả đường thẳng là lược đồ con đóng duy nhất mà $g$ phân tích qua.

::: check chk:fpr-reduced
1. Cho $X = \operatorname{Spec}\mathbb{Z}/72$. Tìm $X_{\mathrm{red}}$ và mọi lược đồ con đóng của $X$.
2. Ảnh theo nghĩa lược đồ của một phép nhúng mở $D(f) \to \operatorname{Spec} A$ là gì, khi $A$ là một miền nguyên và $f \ne 0$? Còn khi $f$ là lũy linh?
3. Với một lược đồ $X$ trên một trường $k$ và một trường $K$ trên $k$, có phải $(X_K)_{\mathrm{red}} = (X_{\mathrm{red}})_K$ không?
:::
