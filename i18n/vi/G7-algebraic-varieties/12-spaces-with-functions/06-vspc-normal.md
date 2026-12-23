---
title: "Phép chuẩn hóa"
source: content/G7-algebraic-varieties/12-spaces-with-functions/06-vspc-normal.md
source_hash: "847dc543"
translator: agent
reviewed_by: ""
---

## Đa tạp chuẩn tắc

Đường cong có điểm lùi $y^2 = x^3$ có hàm $t = y/x$, không chính quy tại gốc tọa độ. Nhưng $t^2 = x$, nên $t$ thỏa mãn một phương trình với hệ số cao nhất $1$ trên vành của đường cong. Các đa tạp mà trên đó mọi hàm hữu tỉ loại này đều chính quy được gọi là chuẩn tắc.

::: definition def:vspc-normal (Đa tạp chuẩn tắc) {lean="none: Mathlib has no local rings of a variety as a space with functions, so normal varieties have no statement there"}
Một đa tạp bất khả quy $X$ là một **đa tạp chuẩn tắc** nếu với mỗi $p \in X$ vành địa phương $\mathcal{O}_{X,p}$ là [[integrally-closed-domain|đóng nguyên]] trong trường các thương $k(X)$ của nó.
:::

Theo @prop:intx-normal-local, một đa tạp afin bất khả quy $X$ là chuẩn tắc khi và chỉ khi $k[X]$ đóng nguyên trong $k(X)$. Vậy $\mathbb{A}^n$ và $\mathbb{P}^n$ là chuẩn tắc, vì các vành đa thức là các miền phân tích duy nhất (@prop:intx-ufd-normal).

::: example ex:vspc-cone-normal (Mặt nón là chuẩn tắc)
Ánh xạ $k[x, y, z] \to k[s, t]$ với $x \mapsto s^2$, $y \mapsto st$, $z \mapsto t^2$ có ảnh $A = k[s^2, st, t^2]$ với số chiều $2$, vì $k[s, t]$ hữu hạn trên $A$. Vậy hạt nhân của nó là một iđêan nguyên tố có độ cao $1$. Hạt nhân này chứa đa thức bất khả quy $xz - y^2$, nên nó được sinh bởi đa thức đó. Do đó mặt nón $X = V(xz - y^2)$ có vành $A$, và các phần tử của vành này là các tổng của các dạng bậc chẵn theo $s$ và $t$. Cho $f = a/b$ với $a, b \in A$ là nguyên trên $A$. Khi đó $f$ nguyên trên $k[s, t]$, nên $f \in k[s, t]$. Viết $f = f_0 + f_1$ với phần $f_0$ có bậc chẵn và phần $f_1$ có bậc lẻ. Từ $a = bf_0 + bf_1$ ta được $bf_1 = 0$, nên $f_1 = 0$ và $f \in A$. Vậy mặt nón là chuẩn tắc trong mọi đặc số, mặc dù nó kỳ dị tại đỉnh.
:::

## Bao đóng nguyên là hữu hạn

Cho $A$ là một miền afin với trường các thương $K$. Để là một vành các hàm, bao đóng nguyên của $A$ trong $K$ phải hữu hạn sinh. A7 chứng minh điều này cho các mở rộng tách được (@thm:intx-finite-closure), và bổ đề tiếp theo cung cấp tính tách được.

::: lemma lem:vspc-separable (Một chuẩn hóa Noether tách được) {lean="none: Mathlib has Noether normalization, but not one with a separable extension of fields of fractions"}
Cho $A = k[a_1, \dots, a_n]$ là một miền afin với trường các thương $K$. Có các phần tử độc lập đại số $y_1, \dots, y_d \in A$ sao cho $A$ là một đại số hữu hạn trên $k[y_1, \dots, y_d]$ và $K$ là một mở rộng hữu hạn tách được của $k(y_1, \dots, y_d)$.
:::

::: proof
Quy nạp theo $n$. Nếu $a_1, \dots, a_n$ độc lập đại số thì hãy lấy chính chúng. Điều này bao gồm trường hợp $n = 0$. Nếu không, cho $G \in k[T_1, \dots, T_n]$ là một đa thức khác không có bậc toàn phần nhỏ nhất với $G(a_1, \dots, a_n) = 0$. Chứng minh của @lem:vdim-separating cho thấy một đạo hàm riêng nào đó của $G$ khác không. Sau khi đánh số lại, đó là $\partial_nG = \partial G/\partial T_n$. Nó có bậc nhỏ hơn $G$, nên $(\partial_nG)(a_1, \dots, a_n) \ne 0$.

Với $c = (c_1, \dots, c_{n - 1}) \in k^{n - 1}$, đặt $a_i' = a_i - c_ia_n$ với $i < n$, và đặt $A' = k[a_1', \dots, a_{n - 1}']$. Khi đó $A = A'[a_n]$, và $a_n$ là một không điểm của đa thức
$$ g(T) = G(a_1' + c_1T, \dots, a_{n - 1}' + c_{n - 1}T, T) \in A'[T] . $$ {#eq:vspc-noether}
Gọi $e$ là bậc của $G$ và $G_e$ là phần có bậc $e$ của nó. Hệ số của $T^e$ trong $g$ là $G_e(c_1, \dots, c_{n - 1}, 1) \in k$. Đạo hàm của $g$ tại $a_n$ là $\sum_{i < n} c_i \, (\partial_iG)(a_1, \dots, a_n) + (\partial_nG)(a_1, \dots, a_n)$. Xem như một đa thức theo $c$, nó có hạng tử tự do khác $0$. Vậy cả hai biểu thức là các đa thức khác không theo $c$ với hệ số trong $K$. Vì $k$ vô hạn, có $c \in k^{n - 1}$ mà tại đó cả hai khác không.

Với $c$ này, phần tử $a_n$ nguyên trên $A'$, và nó là một không điểm đơn của $g$. Vậy $A$ hữu hạn trên $A'$, và $K$ hữu hạn và tách được trên trường các thương của $A'$. Theo quy nạp, bổ đề đúng cho $A'$, và các $y_j$ cho $A'$ cũng dùng được cho $A$. Các đại số hữu hạn có thể được hợp thành (@prop:intx-tower), và các mở rộng tách được cũng vậy (A5, @cor:sepn-separable-tower).
:::

::: proposition prop:vspc-finite (Bao đóng nguyên của một miền afin) {lean="none: Mathlib has the finiteness of integral closures for separable extensions of Dedekind domains, but not for affine domains over a field in general"}
Cho $A$ là một miền afin trên $k$ với trường các thương $K$. Bao đóng nguyên $\overline{A}$ của $A$ trong $K$ là một $A$-môđun hữu hạn sinh. Vậy $\overline{A}$ là một miền afin.
:::

::: proof
Chọn $P = k[y_1, \dots, y_d]$ như trong @lem:vspc-separable. Vành $P$ là Noether và đóng nguyên, và $K$ hữu hạn và tách được trên trường các thương của nó. Theo @thm:intx-finite-closure bao đóng nguyên của $P$ trong $K$ là một $P$-môđun hữu hạn sinh. Nó chứa $A$ và nguyên trên $A$, và nó chứa mọi phần tử của $K$ nguyên trên $A$. Vậy nó là $\overline{A}$. Một tập hữu hạn các phần tử sinh trên $P$ cũng sinh ra $\overline{A}$ trên $A$, và cùng với các phần tử sinh của $A$ nó sinh ra $k$-đại số $\overline{A}$.
:::

## Phép chuẩn hóa

Một cấu xạ $\nu : X' \to X$ giữa các đa tạp là *hữu hạn* như trong Chương 4 nếu điều sau đúng. Mỗi điểm của $X$ có một lân cận mở afin $V$ mà $\nu^{-1}(V)$ là afin và vành của nó là một đại số hữu hạn trên $k[V]$. Một cấu xạ là *trội* nếu ảnh của nó là trù mật.

::: theorem thm:vspc-normalization (Phép chuẩn hóa) {lean="none: Mathlib has no normal varieties as spaces with functions and no finite morphisms of them, so the normalization has no statement there"}
Cho $X$ là một đa tạp bất khả quy. Có một đa tạp chuẩn tắc $\tilde{X}$ và một cấu xạ hữu hạn $\nu : \tilde{X} \to X$, là một đẳng cấu trên một tập con mở khác rỗng của $X$, với tính chất sau. Với mỗi cấu xạ trội $\varphi : Z \to X$ từ một đa tạp chuẩn tắc $Z$ có đúng một cấu xạ $\psi : Z \to \tilde{X}$ với $\varphi = \nu \circ \psi$. Cặp $(\tilde{X}, \nu)$ là duy nhất, sai khác đúng một đẳng cấu trên $X$.
:::

Đa tạp $\tilde{X}$ cùng với ánh xạ $\nu$ là **phép chuẩn hóa của một đa tạp** $X$.

::: proof
Tính duy nhất suy ra từ tính chất đó. Nếu $\nu'$ cũng có tính chất đó thì $\nu' = \nu \circ \psi$ và $\nu = \nu' \circ \psi'$, và $\psi \circ \psi'$ và $\psi' \circ \psi$ là các ánh xạ đồng nhất, do cụm từ “đúng một”.

*Trường hợp $X$ afin.* Đặt $A = k[X]$, và gọi $\tilde{X}$ là đa tạp afin với vành $\overline{A}$ của @prop:vspc-finite. Phép nhúng $A \subseteq \overline{A}$ cho một cấu xạ hữu hạn $\nu$, và $\tilde{X}$ là chuẩn tắc. Môđun $\overline{A}$ có hữu hạn phần tử sinh, và chúng là các thương của các phần tử của $A$. Với một mẫu chung $h$ ta được $\overline{A}_h = A_h$, nên $\nu$ là một đẳng cấu trên $D(h)$.

Cho $\varphi : Z \to X$ là trội với $Z$ chuẩn tắc. Khi đó $\varphi^* : A \to \mathcal{O}_Z(Z)$ là đơn ánh, và nó mở rộng thành $\varphi^* : k(X) \to k(Z)$. Cho $b \in \overline{A}$. Với mỗi $z \in Z$ phần tử $\varphi^*(b)$ nguyên trên $\mathcal{O}_{Z,z}$, nên nó nằm trong vành này. Do đó $\varphi^*(b)$ chính quy tại mọi điểm, và $\varphi^*(b) \in \mathcal{O}_Z(Z)$. Vậy $\varphi^*$ cho một đồng cấu $\overline{A} \to \mathcal{O}_Z(Z)$, và theo @prop:vspc-to-affine nó ứng với một cấu xạ $\psi : Z \to \tilde{X}$. Ta có $\nu \circ \psi = \varphi$, vì cả hai vế cho cùng một đồng cấu trên $A$. Nếu $\psi'$ là một cấu xạ khác có tính chất này và $b = a/h$ với $a, h \in A$ thì $\psi'^*(b) \, \varphi^*(h) = \varphi^*(a)$ trong $k(Z)$ với $\varphi^*(h) \ne 0$. Vậy $\psi'^*(b) = \varphi^*(b)$, và $\psi' = \psi$.

*Thu hẹp.* Giả sử $\nu : \tilde{X} \to X$ có tính chất đó, và cho $V \subseteq X$ là mở và khác rỗng. Khi đó $\nu^{-1}(V) \to V$ cũng có tính chất đó. Thật vậy, một cấu xạ trội $Z \to V$ cũng là một cấu xạ trội vào $X$, và ảnh của $\psi$ nằm trong $\nu^{-1}(V)$.

*Dán.* Cho $X$ là hợp của các tập mở afin khác rỗng $X_1, \dots, X_r$ với các phép chuẩn hóa $\nu_i : \tilde{X}_i \to X_i$. Đặt $U_{ij} = \nu_i^{-1}(X_i \cap X_j)$. Cả $U_{ij}$ và $U_{ji}$ đều có tính chất đó trên $X_i \cap X_j$. Vậy có đúng một đẳng cấu $\varphi_{ij} : U_{ij} \to U_{ji}$ trên $X_i \cap X_j$. Các điều kiện @eq:vspc-inverse và @eq:vspc-triple đúng, vì ở cả hai vế ta có các đẳng cấu trên cùng một tập mở, và chỉ có một đẳng cấu như thế. Theo @thm:vspc-gluing ta được một tiền đa tạp $\tilde{X}$ và một cấu xạ $\nu : \tilde{X} \to X$ với $\nu^{-1}(X_i) = \tilde{X}_i$. Nó là hữu hạn, và nó là một đẳng cấu trên một tập mở khác rỗng. Tiền đa tạp $\tilde{X}$ là bất khả quy, vì các $\tilde{X}_i$ bất khả quy và cắt nhau, và các vành địa phương của nó là đóng nguyên.

*Tính tách.* Tập $E = \{ (z, z') : \nu(z) = \nu(z') \}$ là đóng trong $\tilde{X} \times \tilde{X}$, vì $X$ là tách. Nó được phủ bởi các tập mở $\tilde{X}_i \times \tilde{X}_i$, và trong mỗi tập này đường chéo là đóng, vì $\tilde{X}_i$ là afin. Vậy đường chéo của $\tilde{X}$ là đóng trong $E$, và $\tilde{X}$ là một đa tạp.

*Tính chất.* Cho $\varphi : Z \to X$ là trội với $Z$ chuẩn tắc. Trên mỗi $X_i$ có đúng một phép nâng $\varphi^{-1}(X_i) \to \tilde{X}_i$. Trên các phần giao, các phép nâng trùng nhau theo tính duy nhất, nên chúng là các mảnh của một cấu xạ $\psi$.
:::

::: example ex:vspc-normalize (Điểm lùi, điểm nút và chiếc ô)
1. Đường cong có điểm lùi $y^2 = x^3$ có vành $A = k[t^2, t^3]$ (@ex:avar-cusp). Trường của nó là $k(t)$, và $t$ nguyên trên $A$. Vì $k[t]$ là đóng nguyên, $\overline{A} = k[t]$, và $\nu(t) = (t^2, t^3)$. Ánh xạ này là song ánh, nhưng nó không phải là một đẳng cấu.
2. Cho $\operatorname{char} k \ne 2$. Đường cong có điểm nút $y^2 = x^2(x + 1)$ có vành gồm các đa thức $g \in k[t]$ với $g(1) = g(-1)$ (@prop:avar-node-ring). Ở đây $t = y/x$ lại là nguyên, vì $t^2 = x + 1$. Phép chuẩn hóa là $\nu(t) = (t^2 - 1, t^3 - t)$, và có hai điểm nằm trên điểm kép (@fig:vspc-normalize).
3. *Chiếc ô Whitney* là mặt $X = V(x^2 - y^2z)$. Ánh xạ $\nu(u, v) = (uv, u, v^2)$ gửi $\mathbb{A}^2$ vào $X$. Đa thức $x^2 - y^2z$ có bậc $1$ theo $z$ và các hệ số của nó không có nhân tử chung, nên nó bất khả quy. Hạt nhân của $\nu^* : k[x, y, z] \to k[u, v]$ là một iđêan nguyên tố chứa đa thức đó. Ảnh $k[uv, u, v^2]$ có số chiều $2$, vì $k[u, v]$ hữu hạn trên nó. Vậy hạt nhân có độ cao $1$, và nó được sinh bởi $x^2 - y^2z$. Phân thức $x/y$ được gửi đến $v$, và $v^2 = z$. Vậy $k[u, v]$ là bao đóng nguyên của $k[X]$, và $\nu$ là phép chuẩn hóa, trong mọi đặc số. Điểm $(0, 0, c)$ có các nghịch ảnh $(0, v)$ với $v^2 = c$. Với $c \ne 0$ có hai điểm như thế nếu $\operatorname{char} k \ne 2$ và một điểm nếu $\operatorname{char} k = 2$ (@fig:vspc-umbrella).
:::

::: figure fig:vspc-normalize {fig=g7-vspc-normalize width=0.9}
Phép chuẩn hóa của đường cong có điểm nút tách hai nhánh tại điểm kép. Phép chuẩn hóa của đường cong có điểm lùi là song ánh. Trong cả hai trường hợp, đường thẳng ở trên có tọa độ $t$.
:::

::: figure fig:vspc-umbrella {fig=g7-vspc-umbrella width=0.95}
Chiếc ô Whitney $x^2 = y^2z$ với các điểm thực và mặt phẳng nằm trên nó. Hai điểm được đánh dấu $(0, v)$ và $(0, -v)$ đi đến cùng một điểm của đường thẳng kép. Phần nét đứt của đường thẳng này, với $z < 0$, cũng thuộc $X$, và các điểm của nó đến từ các giá trị ảo của $v$.
:::

Một đa tạp chuẩn tắc có thể có các điểm kỳ dị, nhưng không quá nhiều.

::: proposition prop:vspc-codimension-two (Các điểm kỳ dị của một đa tạp chuẩn tắc) {lean="none: Mathlib has Serre's criterion only in parts, and no singular locus of a normal variety with its dimension"}
Cho $X$ là một đa tạp chuẩn tắc có số chiều $n$. Khi đó $\dim \operatorname{Sing} X \le n - 2$ hoặc $\operatorname{Sing} X = \emptyset$. Nói riêng, một đường cong chuẩn tắc là trơn.
:::

::: proof
Khẳng định có thể được thử trên một phủ mở afin, nên cho $X$ là afin với vành $A$. Giả sử $\dim \operatorname{Sing} X \ge n - 1$. Theo @thm:tspc-smooth-dense tập $\operatorname{Sing} X$ là đóng và khác $X$. Vậy nó có một thành phần bất khả quy $Z$ có số chiều $n - 1$, và $n \ge 1$. Gọi $\mathfrak{p} \subseteq A$ là iđêan nguyên tố của $Z$. Độ cao của nó là $1$ theo @prop:nlst-catenary. Vành $A_{\mathfrak{p}}$ là một miền địa phương Noether đóng nguyên có số chiều $1$. Theo @thm:dede-dvr iđêan tối đại của nó được sinh bởi một phần tử $t$, và ta có thể lấy $t \in \mathfrak{p}$. Cho $g_1, \dots, g_m$ sinh ra $\mathfrak{p}$. Có $h \in A \setminus \mathfrak{p}$ với $hg_i \in tA$ với mọi $i$. Vậy $t$ sinh ra iđêan của $Z$ trong vành $A_h$.

Theo @thm:tspc-smooth-dense có một điểm trơn $z$ của $Z$ trong tập con mở khác rỗng $Z \cap D(h)$. Vành địa phương của $Z$ tại $z$ là $\mathcal{O}_{X,z}/(t)$. Theo @thm:tspc-cotangent iđêan tối đại của nó được sinh bởi $n - 1$ phần tử modulo bình phương của nó, và theo bổ đề Nakayama (A6, @thm:jrad-nakayama) các phần tử này sinh ra nó. Cùng với $t$ ta được $n$ phần tử sinh của iđêan tối đại của $\mathcal{O}_{X,z}$. Vậy $\dim T_zX \le n$, và $z$ là một điểm trơn của $X$. Điều này mâu thuẫn với $z \in \operatorname{Sing} X$.
:::

Chiếc ô kỳ dị dọc theo đường thẳng $x = y = 0$, nên mệnh đề lại cho thấy nó không chuẩn tắc.

::: check chk:vspc-normal
1. Đường cong $xy = 0$ có phải là một đa tạp chuẩn tắc không? Đường cong $y = x^2$ thì sao?
2. Tìm phép chuẩn hóa của $y^2 = x^5$.
3. Cho $\nu : \tilde{C} \to C$ là phép chuẩn hóa của một đường cong xạ ảnh bất khả quy. Vì sao $\tilde{C}$ là trơn? Nó cũng là đầy đủ. Khi đó @prop:vspc-curves nói gì?
:::
