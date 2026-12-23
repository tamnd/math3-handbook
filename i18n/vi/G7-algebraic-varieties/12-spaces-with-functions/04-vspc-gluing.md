---
title: "Phép dán"
source: content/G7-algebraic-varieties/12-spaces-with-functions/04-vspc-gluing.md
source_hash: "66f9e9e1"
translator: agent
reviewed_by: ""
---

## Tiền đa tạp

::: definition def:vspc-prevariety (Tiền đa tạp) {lean="none: the Lean files define spaces with functions, but Mathlib has no affine open subsets of them as affine varieties, so prevarieties have no statement there"}
Một **tiền đa tạp** là một không gian với các hàm và là hợp của hữu hạn tập con mở afin.
:::

Một tập con mở được gọi là afin nếu nó là một đa tạp afin với các hàm của cả không gian. Mọi đa tạp tựa xạ ảnh là một tiền đa tạp: nó có một phủ hữu hạn bởi các tập mở afin.

::: lemma lem:vspc-prevariety (Các tính chất đầu tiên) {lean="none: Mathlib has no prevarieties as spaces with functions, so these first properties have no statement there"}
Cho $X$ là một tiền đa tạp.

1. Các tập mở afin là một cơ sở của tôpô của $X$, và các điểm là đóng.
2. Các tập con mở và các tập con đóng của $X$ là các tiền đa tạp.
3. Mọi xích giảm ngặt các tập con đóng của $X$ là hữu hạn. Vậy $X$ có hữu hạn thành phần bất khả quy.
:::

::: proof
Cho $X = X_1 \cup \dots \cup X_r$ với các tập mở afin $X_i$.

1. Một tập mở $W$ là hợp của các tập $W \cap X_i$, và mỗi tập này là một hợp các tập mở chính của $X_i$, vốn là afin. Tập $\{ p \} \cap X_i$ là đóng trong $X_i$ với mỗi $i$, nên $\{ p \}$ là đóng.
2. Một tập con mở của $X_i$ là hợp của hữu hạn tập mở chính của $X_i$. Điều này chứng minh khẳng định cho các tập mở. Một tập con đóng $Z$ là hợp của các tập con đóng $Z \cap X_i$ của các $X_i$, và các tập này là afin và mở trong $Z$.
3. Một xích giảm trong $X$ cho một xích giảm trong mỗi $X_i$, và mỗi xích này trở thành không đổi (@thm:avar-dictionary và định lý cơ sở của Hilbert). Các thành phần được tìm như trong Chương 1.
:::

Vậy *số chiều* của một tiền đa tạp, các tập *trù mật* và các tiền đa tạp *bất khả quy* được định nghĩa như với các đa tạp tựa xạ ảnh. Cho $X$ bất khả quy và $U \subseteq X$ mở, afin và khác rỗng. Trường hàm $k(X)$ là trường $k(U)$. Nó không phụ thuộc vào $U$, vì hai tập mở khác rỗng luôn cắt nhau. Vành địa phương $\mathcal{O}_{X,p}$ và các điểm trơn được định nghĩa bằng một lân cận mở afin của $p$.

## Định lý dán

Dữ liệu cho một phép dán gồm hữu hạn đa tạp afin $X_1, \dots, X_r$, các tập con mở $U_{ij} \subseteq X_i$ với $U_{ii} = X_i$, và các đẳng cấu $\varphi_{ij} : U_{ij} \to U_{ji}$. Ánh xạ $\varphi_{ij}$ cho biết điểm nào của trang $j$ trùng với một điểm cho trước của trang $i$. Với mọi $i, j, l$ ta đòi hỏi

$$ \varphi_{ii} = \mathrm{id} , \qquad \varphi_{ji} = \varphi_{ij}^{-1} , $$ {#eq:vspc-inverse}
$$ \varphi_{ij}(U_{ij} \cap U_{il}) = U_{ji} \cap U_{jl} \quad \text{và} \quad \varphi_{il} = \varphi_{jl} \circ \varphi_{ij} \ \text{ trên } U_{ij} \cap U_{il} . $$ {#eq:vspc-triple}

Điều kiện @eq:vspc-triple nói rằng đường đi từ trang $i$ đến trang $l$ qua trang $j$ cho cùng một điểm như đường đi trực tiếp. **Phép dán các đa tạp** theo dữ liệu này là tiền đa tạp của định lý tiếp theo.

::: theorem thm:vspc-gluing (Phép dán) {lean="none: Mathlib has gluing of schemes, but not of prevarieties as spaces with functions with the data of the book"}
Cho trước dữ liệu dán sao cho @eq:vspc-inverse và @eq:vspc-triple đúng.

1. Có một tiền đa tạp $X$ và các ánh xạ $\psi_i : X_i \to X$ với các tính chất sau. Mỗi $\psi_i$ là một đẳng cấu lên một tập con mở của $X$, và các tập $\psi_i(X_i)$ phủ $X$. Hơn nữa $\psi_i(U_{ij}) = \psi_i(X_i) \cap \psi_j(X_j)$, và $\psi_i = \psi_j \circ \varphi_{ij}$ trên $U_{ij}$.
2. Cho $Y$ là một không gian với các hàm, và cho $\beta_i : X_i \to Y$ là các cấu xạ với $\beta_i = \beta_j \circ \varphi_{ij}$ trên $U_{ij}$ với mọi $i, j$. Khi đó có đúng một cấu xạ $\beta : X \to Y$ với $\beta \circ \psi_i = \beta_i$ với mọi $i$.
3. Nếu $X'$ và các ánh xạ $\psi_i'$ cũng có các tính chất của phần 1 thì có đúng một đẳng cấu $\theta : X \to X'$ với $\theta \circ \psi_i = \psi_i'$ với mọi $i$.
:::

::: proof
1. *Tập hợp.* Trên hợp rời của các $X_i$, cho $p \in X_i$ và $q \in X_j$ tương đương nếu $p \in U_{ij}$ và $q = \varphi_{ij}(p)$. Theo @eq:vspc-inverse quan hệ này là phản xạ và đối xứng. Cho $p \sim q$ và $q \sim q'$ với $q' \in X_l$. Khi đó $q \in U_{ji} \cap U_{jl} = \varphi_{ij}(U_{ij} \cap U_{il})$, và vì $\varphi_{ij}$ là đơn ánh, $p \in U_{il}$. Theo @eq:vspc-triple $\varphi_{il}(p) = \varphi_{jl}(q) = q'$, nên $p \sim q'$. Gọi $X$ là tập các lớp và $\psi_i : X_i \to X$ là ánh xạ gửi mỗi điểm đến lớp của nó. Ánh xạ này là đơn ánh vì $\varphi_{ii} = \mathrm{id}$. Hai công thức cho $\psi_i$ đúng theo định nghĩa của quan hệ.

   *Cấu trúc.* Gọi $W \subseteq X$ là mở nếu $\psi_i^{-1}(W)$ là mở trong $X_i$ với mọi $i$. Gọi $f : W \to k$ là chính quy nếu $f \circ \psi_i$ chính quy trên $\psi_i^{-1}(W)$ với mọi $i$. Các điều kiện của một tôpô và ba điều kiện của @def:vspc-space đúng cho $X$, vì chúng đúng cho mỗi $X_i$. Các ánh xạ $\psi_i$ là các cấu xạ.

   *Các mảnh.* Cho $V \subseteq X_i$ là mở. Khi đó $\psi_j^{-1}(\psi_i(V)) = \varphi_{ij}(V \cap U_{ij})$ là mở trong $U_{ji}$, nên cũng mở trong $X_j$. Do đó $\psi_i(V)$ là mở trong $X$. Cho $f$ là một hàm trên $\psi_i(V)$ sao cho $f \circ \psi_i$ chính quy trên $V$. Trên $\varphi_{ij}(V \cap U_{ij})$ ta có $f \circ \psi_j = (f \circ \psi_i) \circ \varphi_{ji}$, và hàm này là chính quy. Vậy $f$ chính quy trên $\psi_i(V)$. Điều này chứng tỏ $\psi_i$ là một đẳng cấu từ $X_i$ đến tập con mở $\psi_i(X_i)$. Nói riêng, $X$ là một tiền đa tạp.
2. Ánh xạ duy nhất có thể có là $\beta(\psi_i(p)) = \beta_i(p)$. Nó được xác định tốt, vì các điểm tương đương có cùng ảnh. Trên tập mở $\psi_i(X_i)$ nó là cấu xạ $\beta_i \circ \psi_i^{-1}$. Vậy $\beta$ là một cấu xạ.
3. Vì $\psi_i' = \psi_j' \circ \varphi_{ij}$ trên $U_{ij}$, phần 2 cho một cấu xạ duy nhất $\theta : X \to X'$ với $\theta \circ \psi_i = \psi_i'$. Chứng minh của phần 2 cũng dùng được cho $X'$, và nó cho một cấu xạ $\theta' : X' \to X$. Các hợp thành cố định các ảnh của mọi $\psi_i$ và $\psi_i'$, nên chúng là các ánh xạ đồng nhất.
:::

Chứng minh chỉ dùng việc mỗi $X_i$ là một tiền đa tạp, nên các tiền đa tạp có thể được dán theo cùng cách đó.

::: example ex:vspc-atlas (Mặt phẳng từ ba trang)
Mặt phẳng xạ ảnh có ba mảnh afin với $x_i \ne 0$, mỗi mảnh là một bản sao của $\mathbb{A}^2$. Gọi $(u, v) = (x_1/x_0, x_2/x_0)$ là các tọa độ trên trang thứ nhất và $(u', v') = (x_0/x_1, x_2/x_1)$ là các tọa độ trên trang thứ hai. Phần giao là $u \ne 0$ trên trang thứ nhất và $u' \ne 0$ trên trang thứ hai, và
$$ \varphi_{01}(u, v) = \Bigl( \frac{1}{u}, \frac{v}{u} \Bigr) . $$ {#eq:vspc-atlas}
Trên trang thứ ba ta dùng $(u'', v'') = (x_0/x_2, x_1/x_2)$. Khi đó $\varphi_{12}(u', v') = (u'/v', 1/v')$ và $\varphi_{02}(u, v) = (1/v, u/v)$. Điều kiện @eq:vspc-triple là một phép tính: $\varphi_{12}(1/u, v/u) = (1/v, u/v)$. Các điểm thiếu trên trang thứ nhất tạo thành đường thẳng $x_0 = 0$. Trên trang thứ hai đường thẳng này là $u' = 0$ (@fig:vspc-atlas).
:::

::: figure fig:vspc-atlas {fig=g7-vspc-atlas width=0.95}
Ba trang của $\mathbb{P}^2$, vẽ với các điểm thực. Mỗi trang thiếu một đường thẳng của mặt phẳng, và nó cho thấy một phần của hai đường thẳng kia làm các trục của nó. Điểm được đánh dấu nằm trên cả ba trang.
:::

## Tích

Một tích của các đa tạp afin là một đa tạp afin, và các tập đóng của nó nhiều hơn các tích của các tập đóng. Với các tiền đa tạp ta dán các tích của các mảnh afin.

::: proposition prop:vspc-products (Tích của các tiền đa tạp) {lean="none: Mathlib has products of schemes, but not of prevarieties as spaces with functions with the universal property of the book"}
Cho $X$ và $Y$ là các tiền đa tạp. Có đúng một cấu trúc tiền đa tạp trên tập $X \times Y$ các cặp với tính chất sau. Các phép chiếu lên $X$ và $Y$ là các cấu xạ, và với mọi cấu xạ $\alpha : T \to X$ và $\beta : T \to Y$ của một không gian với các hàm $T$, ánh xạ $(\alpha, \beta) : T \to X \times Y$ là một cấu xạ. Nếu $U \subseteq X$ và $V \subseteq Y$ là các tập mở afin thì $U \times V$ là một tập con mở afin với vành $k[U] \otimes_k k[V]$. Nếu $X$ và $Y$ bất khả quy thì $X \times Y$ bất khả quy.
:::

::: proof
*Tính duy nhất.* Nếu hai cấu trúc có tính chất đó thì ánh xạ đồng nhất là một cấu xạ theo cả hai hướng, vì các thành phần của nó là các phép chiếu.

*Trường hợp afin.* Cho $X \subseteq \mathbb{A}^n$ và $Y \subseteq \mathbb{A}^m$ là đóng. Lấy đa tạp afin $X \times Y \subseteq \mathbb{A}^{n + m}$ của @def:avar-product. Theo phần 1 của @prop:vspc-to-affine, một ánh xạ vào $X$, vào $Y$ hoặc vào $X \times Y$ là một cấu xạ khi và chỉ khi các tọa độ của nó là các hàm chính quy. Vậy tính chất đó đúng. Vành là tích tensor theo @prop:avar-product-ring.

Trường hợp tổng quát là @exr:vspc-products. Các tích $X_i \times Y_j$ của các mảnh afin được dán lại, và tính chất trên cho thấy chúng trùng nhau trên các phần giao.
:::

Với $X$ và $Y$ tựa xạ ảnh, đây là tích của Chương 3. Tích $P$ đó là tựa xạ ảnh, các phép chiếu của nó là các cấu xạ, và mỗi $U \times V$ với $U$ và $V$ mở afin cũng là tựa xạ ảnh. Theo tính chất trên, ánh xạ đồng nhất $P \to X \times Y$ là một cấu xạ. Theo phần 3 của @prop:mrat-product, ánh xạ đồng nhất $U \times V \to P$ là một cấu xạ với mọi $U$ và $V$, nên ánh xạ đồng nhất $X \times Y \to P$ cũng là một cấu xạ.

## Các phép dán tốt

Trên đường thẳng có hai gốc, hai phép nhúng của $\mathbb{A}^1$ trùng nhau bên ngoài $t = 0$, nhưng không trùng nhau tại $0$. Vậy hai cấu xạ có thể trùng nhau trên một tập trù mật mà vẫn khác nhau. Định nghĩa tiếp theo loại trừ điều này.

::: definition def:vspc-variety (Đa tạp) {lean="none: Mathlib has no products of prevarieties as spaces with functions, which separated prevarieties need"}
Một tiền đa tạp $X$ là một **tiền đa tạp tách** nếu đường chéo $\Delta_X = \{ (p, p) : p \in X \}$ là một tập con đóng của $X \times X$. Một **đa tạp đại số trừu tượng**, hay nói ngắn gọn là một đa tạp, là một tiền đa tạp tách.
:::

::: proposition prop:vspc-separated (Tính tách cho ta điều gì) {lean="none: Mathlib has no products of prevarieties and no separated prevarieties, so these statements have no statement there"}
1. Cho $X$ là một đa tạp, $T$ là một không gian với các hàm, và $\alpha, \beta : T \to X$ là các cấu xạ. Tập các điểm mà tại đó $\alpha = \beta$ là đóng trong $T$. Nếu $T$ là một tiền đa tạp thì đồ thị của $\alpha$ là đóng trong $T \times X$.
2. Cho $X$ là phép dán của $X_1, \dots, X_r$. Khi đó $X$ là tách khi và chỉ khi với mọi $i, j$ tập
$$ \Gamma_{ij} = \{ (p, \varphi_{ij}(p)) : p \in U_{ij} \} $$ {#eq:vspc-graph}
là đóng trong $X_i \times X_j$.
3. Các đa tạp tựa xạ ảnh là các đa tạp. Các tập con mở, các tập con đóng và các tích của các đa tạp là các đa tạp.
:::

::: proof
1. Tập các điểm mà tại đó $\alpha = \beta$ là nghịch ảnh của $\Delta_X$ dưới cấu xạ $(\alpha, \beta) : T \to X \times X$. Đồ thị là tập các điểm của $T \times X$ mà tại đó các cấu xạ $(p, x) \mapsto \alpha(p)$ và $(p, x) \mapsto x$ trùng nhau.
2. Các tích $X_i \times X_j$ là một phủ mở của $X \times X$. Một cặp $(p, q) \in X_i \times X_j$ nằm trên đường chéo đúng khi $q = \varphi_{ij}(p)$. Vậy $\Gamma_{ij}$ là phần của $\Delta_X$ trong $X_i \times X_j$.
3. Với $X$ tựa xạ ảnh, đây là phần 1 của @prop:mrat-graph. Cho $Z$ là một tập con mở hoặc đóng của một đa tạp $X$. Phép nhúng $Z \times Z \to X \times X$ là một cấu xạ, và $\Delta_Z$ là nghịch ảnh của $\Delta_X$. Trong $X \times Y$, đường chéo là tập các điểm mà tại đó hai cấu xạ $(X \times Y)^2 \to X$ trùng nhau và hai cấu xạ $(X \times Y)^2 \to Y$ cũng trùng nhau.
:::

::: example ex:vspc-diagonal (Phép thử cho hai phép dán)
Với phép dán theo $s = 1/t$, tập $\Gamma_{12}$ là hypebol $ts = 1$, một tập con đóng của $\mathbb{A}^2$. Vậy $\mathbb{P}^1$ là tách, như ta đã biết. Với phép dán theo $s = t$, tập $\Gamma_{12}$ là đường thẳng $s = t$ bỏ đi gốc tọa độ. Nó không đóng trong $\mathbb{A}^2$, vì bao đóng của nó chứa $(0, 0)$. Điểm này là cặp $(o_1, o_2)$ (@fig:vspc-diagonal). Vậy đường thẳng có hai gốc là một tiền đa tạp chứ không phải là một đa tạp. Theo phần 3 nó không phải là tựa xạ ảnh.
:::

::: figure fig:vspc-diagonal {fig=g7-vspc-diagonal width=0.95}
Phần của đường chéo trong mảnh $X_1 \times X_2$, với các điểm thực. Ở bên trái, với $s = 1/t$, nó là đóng. Ở bên phải, với $s = t$, nó thiếu điểm $(0, 0)$ của bao đóng của nó.
:::

Nếu $T$ bất khả quy và $\alpha = \beta$ trên một tập mở khác rỗng thì $\alpha = \beta$ ở mọi nơi khi đích là tách. Ta sẽ dùng điều này trong mục tiếp theo. Trong một đa tạp, giao của hai tập mở afin là afin (@exr:vspc-affine-intersection). Mặt phẳng có hai gốc cho thấy điều này có thể sai trong một tiền đa tạp (@exr:vspc-plane-two-origins).

::: check chk:vspc-gluing
1. Viết $\varphi_{20}$ trong @ex:vspc-atlas, và kiểm tra rằng nó là ánh xạ ngược của $\varphi_{02}$.
2. Dán hai bản sao của $\mathbb{A}^1$ dọc theo tập rỗng. Kết quả có tách không? Nó có afin không?
3. Trong chứng minh của @thm:vspc-gluing, ta cần đến tính mở của các tập $U_{ij}$ ở bước nào?
:::
