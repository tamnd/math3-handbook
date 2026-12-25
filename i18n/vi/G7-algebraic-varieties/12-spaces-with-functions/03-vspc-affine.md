---
title: "Đa tạp afin không cần phương trình"
source: content/G7-algebraic-varieties/12-spaces-with-functions/03-vspc-affine.md
source_hash: "b1ef0033"
translator: agent
reviewed_by: ""
---

Một tập con đóng của $\mathbb{A}^n$ và ảnh của nó dưới một phép đổi tọa độ là các tập khác nhau, nhưng chúng là cùng một không gian với các hàm. Từ nay về sau, một *đa tạp afin* là một không gian với các hàm đẳng cấu với một tập con đóng của một $\mathbb{A}^n$ nào đó với các hàm chính quy của nó. Vành của nó là $k[X] = \mathcal{O}_X(X)$. Bây giờ ta có thể bắt đầu từ vành.

::: theorem thm:vspc-affine (Các đa tạp afin và vành của chúng) {lean="none: Mathlib has no affine variety of a reduced affine algebra as a set of points with its coordinate ring, so this theorem has no statement there"}
Cho $A$ là một [[affine-algebra|đại số afin]] trên $k$ không có phần tử lũy linh nào khác $0$.

1. Có một đa tạp afin $X$ với một đẳng cấu $\alpha : A \to k[X]$ của các $k$-đại số.
2. Cho $\alpha' : A \to k[X']$ là một đẳng cấu khác thuộc loại này. Khi đó có đúng một đẳng cấu $\theta : X' \to X$ với $\theta^* \circ \alpha = \alpha'$.
3. Đa tạp $X$ được tìm lại từ vành $A = k[X]$ của nó. Ánh xạ $p \mapsto \mathfrak{m}_p = \{ f \in A : f(p) = 0 \}$ là một song ánh từ $X$ đến tập các iđêan tối đại của $A$. Các tập đóng ứng với các tập $\{ \mathfrak{m} : \mathfrak{m} \supseteq J \}$ với $J$ là các iđêan của $A$. Giá trị $f(p)$ là số duy nhất $c \in k$ với $f - c \in \mathfrak{m}_p$. Một hàm trên một tập mở $U$ là chính quy đúng khi gần mỗi điểm của $U$ nó là một thương $a/h$ với $a, h \in A$ và $h$ không có không điểm ở đó.
:::

::: proof
1. Chọn các phần tử sinh $a_1, \dots, a_n$ của $A$, và gọi $I$ là hạt nhân của đồng cấu $k[x_1, \dots, x_n] \to A$, $x_i \mapsto a_i$. Khi đó $k[x_1, \dots, x_n]/I \cong A$. Vì $A$ không có phần tử lũy linh nào khác $0$, iđêan $I$ là một iđêan căn. Đặt $X = V(I) \subseteq \mathbb{A}^n$. Theo Nullstellensatz, các đa thức triệt tiêu trên $X$ là các phần tử của $I$, nên $k[X] = k[x_1, \dots, x_n]/I \cong A$.
2. Ta có thể lấy $X$ và $X'$ là các tập con đóng của các không gian afin. Theo @prop:vspc-to-affine có đúng một cấu xạ $\theta : X' \to X$ với $\theta^* = \alpha' \circ \alpha^{-1}$, và đúng một cấu xạ $\eta : X \to X'$ với $\eta^* = \alpha \circ \alpha'^{-1}$. Khi đó $(\theta \circ \eta)^* = \eta^* \circ \theta^*$ là ánh xạ đồng nhất của $k[X]$. Theo tính duy nhất, $\theta \circ \eta$ là ánh xạ đồng nhất của $X$, và tương tự $\eta \circ \theta$ là ánh xạ đồng nhất của $X'$.
3. Song ánh này là phần 3 của @thm:avar-dictionary. Một tập đóng là $V(J)$ với một iđêan $J$ của $A$, và $p \in V(J)$ nghĩa là $J \subseteq \mathfrak{m}_p$. Hàm $f - f(p)$ triệt tiêu tại $p$. Nếu $f - c$ cũng triệt tiêu tại $p$ thì $c = f(p)$. Khẳng định cuối cùng là @thm:mrat-affine-regular trên các tập mở chính.
:::

Vậy ta có thể nói “đa tạp afin với vành $A$”. Các điểm của nó là các iđêan tối đại của $A$, và ta không chọn các phần tử sinh. Một đồng cấu $A \to B$ cho một cấu xạ từ đa tạp của $B$ đến đa tạp của $A$, và phép hợp thành được bảo toàn.

## Khi nào một tập mở là afin?

Một tập con mở của một đa tạp afin là một không gian với các hàm, và nó có thể lại là afin. Với $f \in k[X]$, tập $D(f)$ là afin với vành $k[X]_f$ (@prop:mrat-affine-basis). Có một phép thử cho mọi không gian.

::: proposition prop:vspc-affine-test (Một phép thử cho các không gian afin) {lean="none: the Lean files define spaces with functions, but Mathlib has no affine variety of an affine algebra with its morphism epsilon, so this test has no statement there"}
Cho $U$ là một không gian với các hàm sao cho $A = \mathcal{O}_U(U)$ là một đại số afin. Gọi $Y$ là đa tạp afin với vành $A$, và gọi $\varepsilon : U \to Y$ là cấu xạ ứng với ánh xạ đồng nhất $A \to \mathcal{O}_U(U)$ theo @prop:vspc-to-affine. Khi đó $U$ là afin khi và chỉ khi $\varepsilon$ là một đẳng cấu.
:::

::: proof
Một vành các hàm có giá trị trong một trường không có phần tử lũy linh nào khác $0$, nên $Y$ tồn tại. Nếu $\varepsilon$ là một đẳng cấu thì $U$ là afin. Nếu $U$ là afin thì $U$ và $Y$ là các đa tạp afin và $\varepsilon^*$ là một đẳng cấu giữa các vành của chúng. Vậy $\varepsilon$ là một đẳng cấu theo phần 2 của @thm:vspc-affine.
:::

Với mặt phẳng bỏ đi gốc tọa độ, $\mathcal{O}_U(U) = k[x, y]$ theo @prop:mrat-punctured. Vậy $Y = \mathbb{A}^2$, và $\varepsilon$ là phép nhúng, mà ảnh của nó thiếu gốc tọa độ. Với $\mathbb{P}^1$ vành đó là $k$, và $Y$ là một điểm. Một không gian có quá ít hàm thì không phải là afin, và ta phải mô tả nó trên các trang nhỏ hơn.

::: check chk:vspc-affine
1. Đa tạp afin với vành $k \times k$ là gì? Các iđêan tối đại của vành này là gì?
2. Đa tạp afin nào có vành $k[x, y]/(xy - 1)$, và nó đẳng cấu với tập con mở nào của $\mathbb{A}^1$?
3. Vì sao không có đa tạp afin nào với vành $k[x]/(x^2)$?
:::
