---
title: "Cấu xạ"
source: content/G7-algebraic-varieties/03-morphisms-rational-maps/03-mrat-morphisms.md
source_hash: "d7e9f64a"
translator: agent
reviewed_by: ""
---

Một ánh xạ đa thức giữa các đa tạp afin kéo lùi các hàm đa thức thành các hàm đa thức. Với các đa tạp tựa xạ ảnh ta lấy tính chất này làm định nghĩa. Các hàm trên các tập mở thay cho vành tọa độ, vì một đa tạp xạ ảnh có thể có quá ít hàm trên toàn bộ nó.

::: definition def:mrat-morphism (Cấu xạ giữa các đa tạp)
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh. Một **cấu xạ giữa các đa tạp** $\varphi : X \to Y$ là một ánh xạ liên tục có tính chất sau: với mọi tập mở $V \subseteq Y$ và mọi $f \in \mathcal{O}_Y(V)$, hàm $\varphi^*f = f \circ \varphi$ trên $\varphi^{-1}(V)$ là chính quy. Một cấu xạ có ánh xạ ngược cũng là một cấu xạ được gọi là một *đẳng cấu*.
:::

::: lean def:mrat-morphism
:::

Ánh xạ đồng nhất và các hợp của các cấu xạ là các cấu xạ. Phép nhúng một đa tạp con là một cấu xạ. Một ánh xạ đến một đa tạp con $Y \subseteq \mathbb{P}^m$ là một cấu xạ đến $Y$ khi và chỉ khi nó là một cấu xạ đến $\mathbb{P}^m$. Lý do là một hàm chính quy trên một tập con mở của $Y$ gần mỗi điểm là hạn chế của một thương của các dạng. Là một cấu xạ là một tính chất địa phương: nếu $X$ có một phủ mở sao cho hạn chế của $\varphi$ trên mỗi tập của phủ là một cấu xạ thì $\varphi$ là một cấu xạ.

## Ánh xạ đến các đa tạp afin

Nếu đích là một tập con đóng của $\mathbb{A}^m$ thì chỉ cần kiểm tra các tọa độ.

::: proposition prop:mrat-to-affine (Ánh xạ đến một đa tạp afin) {lean="none: the Lean files define morphisms of quasi-projective varieties, but Mathlib has no regular functions on them that would give the bijection with homomorphisms of rings"}
Cho $X$ là một đa tạp tựa xạ ảnh, cho $Y \subseteq \mathbb{A}^m$ là đóng, và cho $\varphi : X \to Y$ là một ánh xạ với các tọa độ $\varphi_1, \dots, \varphi_m : X \to k$.

1. $\varphi$ là một cấu xạ khi và chỉ khi mọi $\varphi_i$ là các hàm chính quy trên $X$.
2. $\varphi \mapsto \varphi^*$ là một song ánh từ các cấu xạ $X \to Y$ đến các đồng cấu $k$-đại số $k[Y] \to \mathcal{O}_X(X)$.
:::

Chứng minh là @exr:mrat-to-affine. Với $X$ afin ta có $\mathcal{O}_X(X) = k[X]$. Vậy theo phần 1 các cấu xạ giữa các đa tạp afin là các ánh xạ đa thức của @def:avar-polynomial-map, và phần 2 là @thm:avar-pullback.

Tính chất “đóng trong một $\mathbb{A}^n$ nào đó” phụ thuộc vào phép nhúng. Từ nay ta gọi một đa tạp tựa xạ ảnh là *afin* nếu nó đẳng cấu với một tập con đóng của một $\mathbb{A}^n$ nào đó. Với $X$ như vậy ta viết $k[X] = \mathcal{O}_X(X)$.

::: proposition prop:mrat-affine-basis (Tập mở afin) {lean="none: Mathlib has no affine open subsets of quasi-projective varieties, so the basis of the topology has no statement there"}
1. Cho $X$ là afin và $f \in k[X]$. Khi đó tập mở $D(f)$ là afin.
2. Trong mọi đa tạp tựa xạ ảnh các tập mở afin lập thành một cơ sở của tôpô.
:::

::: proof
1. Cho $X \subseteq \mathbb{A}^n$ là đóng. Theo @prop:avar-principal, $p \mapsto (p, 1/f(p))$ là một song ánh từ $D(f)$ đến tập đóng $X_f \subseteq \mathbb{A}^{n + 1}$ của @eq:avar-xf. Các tọa độ của nó là chính quy trên $D(f)$, nên nó là một cấu xạ theo @prop:mrat-to-affine. Ánh xạ ngược quên đi tọa độ cuối cùng, nên nó là một cấu xạ.
2. Cho $X$ là mở trong đa tạp xạ ảnh $Z$. Các tập $X \cap U_i$ phủ $X$, và $X \cap U_i$ là mở trong đa tạp afin $Z \cap U_i$. Vậy các tập con mở của nó là các hợp của các tập mở chính của $Z \cap U_i$, và các tập này là afin theo phần 1.
:::

## Ánh xạ cho bởi các dạng

::: proposition prop:mrat-forms (Cấu xạ đến không gian xạ ảnh) {lean="none: Mathlib has no morphisms of quasi-projective varieties given by forms, so the local description of a morphism to P^m has no statement there"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp tựa xạ ảnh.

1. Cho $F_0, \dots, F_m$ là các dạng cùng bậc không có không điểm chung trong $X$. Khi đó $p \mapsto [F_0(p) : \dots : F_m(p)]$ là một cấu xạ $X \to \mathbb{P}^m$.
2. Cho $\varphi : X \to \mathbb{P}^m$ là một cấu xạ. Khi đó mỗi điểm của $X$ có một lân cận mở trong $X$ mà trên đó $\varphi$ được cho bởi các dạng như trong phần 1.
:::

::: proof
1. Một nhân tử $\lambda$ trong các tọa độ của $p$ cho nhân tử $\lambda^d$ trong mọi $F_i(p)$, nên ánh xạ được định nghĩa tốt. Các tập mở $X_i = X \setminus V(F_i)$ phủ $X$. Ánh xạ chuyển $X_i$ vào mảnh $U_i \cong \mathbb{A}^m$ của $\mathbb{P}^m$, với các tọa độ $F_j/F_i$. Các tọa độ này là chính quy trên $X_i$, nên ánh xạ là một cấu xạ trên mỗi $X_i$.
2. Cho $\varphi(p) \in U_i$. Các tọa độ của $\varphi$ trong $U_i$ là các hàm chính quy trên $\varphi^{-1}(U_i)$. Vậy gần $p$ chúng là các thương $G_j/H_j$ của các dạng với $\deg G_j = \deg H_j$, với $j \ne i$. Cho $H$ là tích của mọi $H_j$. Khi đó gần $p$ các dạng $F_i = H$ và $F_j = HG_j/H_j$ có cùng bậc và cho $\varphi$.
:::

::: example ex:mrat-circle (Đường tròn là một đường thẳng xạ ảnh)
Cho $\operatorname{char} k \ne 2$, và cho $C \subseteq \mathbb{P}^2$ là đường conic $x^2 + y^2 = z^2$. Các dạng $s^2 - t^2$, $2st$, $s^2 + t^2$ không có không điểm chung, nên chúng cho một cấu xạ $\psi : \mathbb{P}^1 \to C$. Theo chiều kia
$$ \varphi : C \to \mathbb{P}^1 , \qquad \varphi([x : y : z]) = [x + z : y] = [y : z - x] . $$
Hai biểu thức bằng nhau trên $C$ ở nơi cả hai có nghĩa, vì $(x + z)(z - x) = y^2$. Nếu $x + z = y = z - x = 0$ thì $x = y = z = 0$. Vậy một trong hai biểu thức luôn xác định, và $\varphi$ là một cấu xạ. Các hợp là ánh xạ đồng nhất. Trước hết $\varphi(\psi([s : t])) = [2s^2 : 2st] = [s : t]$ nếu $s \ne 0$. Theo chiều kia $y^2 = (x + z)(z - x)$ cho $\psi([x + z : y]) = [2x(x + z) : 2y(x + z) : 2z(x + z)] = [x : y : z]$ nếu $x + z \ne 0$. Các điểm còn lại $[0 : 1]$ và $[-1 : 0 : 1]$ được chuyển thành nhau. Vậy $C$ đẳng cấu với $\mathbb{P}^1$.
:::

@prop:pvar-conic-line cho một song ánh từ $\mathbb{P}^1$ đến đường conic $xz = y^2$. Nó là một đẳng cấu trong mọi đặc số (@exr:mrat-conic).

::: pitfall pit:mrat-bijective (Một cấu xạ song ánh không nhất thiết là một đẳng cấu)
Ánh xạ $t \mapsto (t^2, t^3)$ từ $\mathbb{A}^1$ đến đường bậc ba có điểm lùi là một cấu xạ song ánh. Nó là một đồng phôi, vì trong cả hai đường cong các tập đóng khác toàn bộ đường cong là các tập hữu hạn (@prop:avar-plane-closed). Nhưng ánh xạ ngược của nó không là một cấu xạ (@ex:avar-cusp). Để chứng minh một đẳng cấu, hãy viết ra ánh xạ ngược và kiểm tra rằng nó chính quy tại mọi điểm.
:::

## Mặt phẳng bỏ đi gốc tọa độ

Phần bù của một điểm trong $\mathbb{A}^1$ là afin. Trong mặt phẳng điều này sai.

::: proposition prop:mrat-punctured (Mặt phẳng bỏ đi một điểm) {lean="none: the regular functions on the punctured plane need Hartogs-type extension over the ring k[x, y], which Mathlib does not have for varieties"}
Cho $U = \mathbb{A}^2 \setminus \{ (0, 0) \}$. Mọi hàm chính quy trên $U$ là hạn chế của một đa thức trong $k[x, y]$. Đa tạp $U$ không là afin.
:::

::: proof
Tập $U$ là hợp của $D(x)$ và $D(y)$ (@fig:mrat-punctured). Cho $f \in \mathcal{O}_U(U)$. Theo @thm:mrat-affine-regular ta có $f = g/x^m$ trên $D(x)$ và $f = h/y^n$ trên $D(y)$, với các đa thức $g$ và $h$. Trên $D(xy)$ cả hai đều đúng, nên ở đó $y^ng = x^mh$. Tập này trù mật trong $\mathbb{A}^2$, nên $y^ng = x^mh$ trong $k[x, y]$. Theo tính phân tích duy nhất $x^m$ là ước của $g$. Do đó $f$ bằng đa thức $g/x^m$ trên $D(x)$, và khi đó trên $U$ theo @lem:mrat-continuous.

Cho $j : U \to \mathbb{A}^2$ là phép nhúng. Ta đã chứng tỏ rằng $j^* : k[x, y] \to \mathcal{O}_U(U)$ là một đẳng cấu. Nếu $U$ là afin thì $j$ sẽ là một cấu xạ giữa các đa tạp afin có kéo lùi là một đẳng cấu. Khi đó $j$ sẽ là một đẳng cấu (@thm:avar-pullback). Nhưng $j$ không là toàn ánh.
:::

::: figure fig:mrat-punctured {fig=g7-mrat-punctured width=0.95}
Mặt phẳng bỏ đi trục đứng của nó, mặt phẳng bỏ đi trục ngang của nó, và hợp của chúng $U$. Hai tập đầu là afin. Trên $D(x)$ một mẫu $x^m$ được phép, trên $D(y)$ một mẫu $y^n$, và trên hợp thì không mẫu nào được phép.
:::

Vậy một hàm chính quy xung quanh một điểm của mặt phẳng thì cũng chính quy tại điểm đó. Trong giải tích phức điều tương tự đúng với các hàm chỉnh hình hai biến.

::: check chk:mrat-morphisms
1. $[x : y] \mapsto [x^2 : xy]$ như đã viết có là một cấu xạ trên $\mathbb{P}^1$ không? Ánh xạ mà nó cho với $x \ne 0$ có là hạn chế của một cấu xạ trên $\mathbb{P}^1$ không?
2. Chứng tỏ rằng $[x : y : z] \mapsto [y : x]$ là một cấu xạ từ $\mathbb{P}^2 \setminus \{ [0 : 0 : 1] \}$ đến $\mathbb{P}^1$.
3. Cấu xạ nào $\mathbb{A}^1 \setminus \{ 0 \} \to \mathbb{A}^2$ có hypebol $xy = 1$ làm ảnh? Vì sao nó là một đẳng cấu lên ảnh?
:::
