---
title: "Một công thức cực tiểu mạnh"
source: content/F8-model-theory/11-morley-theorem/07-mcat-strongly-minimal.md
source_hash: "489ad335"
translator: agent
reviewed_by: ""
---

Trong một trường đóng đại số, toàn bộ trường là cực tiểu mạnh, và một cơ sở siêu việt quyết định trường ấy. Trong trường hợp tổng quát, ta phải đi tìm một tập cực tiểu mạnh. Mục này tìm một tập như vậy, định nghĩa được trên mô hình nguyên tố. Điểm chính là chuyển từ một tập cực tiểu trong một mô hình sang một tập cực tiểu mạnh, tức là vẫn cực tiểu trong mọi mở rộng sơ cấp.

## “Vô hạn” trở thành một công thức

Với mỗi $k$, phát biểu “$\varphi(x, y)$ có ít nhất $k$ nghiệm $x$” là một công thức theo $y$. Phát biểu “có vô hạn nghiệm” là một hội vô hạn của các công thức này, và nói chung nó không phải là một công thức (@exr:mcat-finite-classes). Khi không có cặp Vaught, nó là một công thức.

::: proposition prop:mcat-infinity (“Có vô hạn” là một tính chất bậc nhất)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn và không có cặp Vaught nào, và cho $\varphi(x, y)$ là một $\mathcal{L}$-công thức. Khi đó có một số $n \in \mathbb{N}$ có tính chất sau. Với mỗi mô hình $\mathfrak{M}$ của $T$ và mỗi bộ $a$ trong $M$, nếu $\varphi(\mathfrak{M}, a)$ có nhiều hơn $n$ phần tử thì tập này vô hạn.
:::

::: proof
Giả sử không có số $n$ nào như vậy. Khi đó với mỗi $n$, có một mô hình $\mathfrak{M}_n$ của $T$ và một bộ $a_n$ trong nó sao cho $\varphi(\mathfrak{M}_n, a_n)$ hữu hạn và có nhiều hơn $n$ phần tử. Ta xây dựng một cặp Vaught bằng định lý compact.

*Các ký hiệu mới.* Ta dùng một vị từ một ngôi $P$ và một bộ hằng $c$ cho $y$.

*Các câu.* Như trong bước 1 của chứng minh của @thm:mcat-two-cardinal, cho $\Sigma$ chứa $T$ và các câu diễn đạt những tính chất sau. Tập $P$ là miền của một cấu trúc con sơ cấp và chứa các thành phần của $c$. Có phần tử không thuộc $P$. Mỗi nghiệm của $\varphi(x, c)$ có các thành phần thuộc $P$. Với mỗi $k \in \mathbb{N}$, công thức $\varphi(x, c)$ có ít nhất $k$ nghiệm.

*Một phần hữu hạn.* Phần này chỉ nói đến ít nhất $k$ nghiệm với $k \leq n$, trong đó $n$ là một số nào đó. Mô hình $\mathfrak{M}_n$ vô hạn, vì $T$ không có mô hình hữu hạn. Vậy nó có một mở rộng sơ cấp $\mathfrak{N}_n$ có một phần tử mới. Tập $\varphi(\mathfrak{M}_n, a_n)$ hữu hạn, nên $\varphi(\mathfrak{N}_n, a_n)$ có cùng số phần tử và là cùng một tập ấy. Do đó $\mathfrak{N}_n$ với $P = M_n$ và $c = a_n$ thỏa mãn phần hữu hạn này.

*Kết luận.* Theo tính compact, $\Sigma$ có một mô hình. Mô hình này gồm hai mô hình $\mathfrak{M} \preccurlyeq \mathfrak{N}$ của $T$ với $M \neq N$ và một bộ $c$ trong $M$ sao cho $\varphi(\mathfrak{M}, c) = \varphi(\mathfrak{N}, c)$ là vô hạn. Đó là một cặp Vaught.
:::

Vậy với giả thiết của mệnh đề, “$\varphi(x, a)$ có vô hạn nghiệm” có nghĩa là “$\varphi(x, a)$ có ít nhất $n + 1$ nghiệm”, và đây là một $\mathcal{L}$-công thức về $a$, như nhau trong mọi mô hình của $T$.

::: proposition prop:mcat-minimal-formula (Một công thức cực tiểu mạnh trên mô hình nguyên tố)
Cho $T$ là một lý thuyết ω-ổn định trong một ngôn ngữ đếm được và không có cặp Vaught nào. Khi đó $T$ có một mô hình nguyên tố $\mathfrak{M}_0$, và có một công thức cực tiểu mạnh $\varphi(x, a)$ theo một biến $x$ với các tham số $a$ trong $M_0$.
:::

::: proof
Theo @thm:mcat-prime-over với $A = \emptyset$, có một mô hình nguyên tố $\mathfrak{M}_0$. Mô hình này vô hạn.

*Một công thức cực tiểu.* Công thức $x = x$ là một $\mathcal{L}(M_0)$-công thức có vô hạn nghiệm trong $\mathfrak{M}_0$. Trong tất cả các $\mathcal{L}(M_0)$-công thức theo $x$ có vô hạn nghiệm trong $\mathfrak{M}_0$, ta chọn $\varphi(x, a)$ có hạng nhỏ nhất $\alpha$, và trong các công thức có hạng $\alpha$, ta chọn một công thức có bậc nhỏ nhất. Cho $\psi(x)$ là một $\mathcal{L}(M_0)$-công thức, và giả sử rằng $\varphi \wedge \psi$ và $\varphi \wedge \neg \psi$ đều có vô hạn nghiệm trong $\mathfrak{M}_0$. Theo cách chọn $\varphi$, cả hai có hạng $\alpha$, và bậc của mỗi công thức ít nhất bằng bậc của $\varphi$. Nhưng tổng của hai bậc này không vượt quá bậc của $\varphi$. Đây là một mâu thuẫn. Vậy $\varphi(\mathfrak{M}_0, a)$ là cực tiểu trong $\mathfrak{M}_0$.

*Công thức này là cực tiểu mạnh.* Giả sử trong một $\mathfrak{N} \succcurlyeq \mathfrak{M}_0$ nào đó, có một $\mathcal{L}$-công thức $\psi(x, z)$ và một bộ $b$ trong $N$ sao cho $\varphi(x, a) \wedge \psi(x, b)$ và $\varphi(x, a) \wedge \neg \psi(x, b)$ đều có vô hạn nghiệm trong $\mathfrak{N}$. Theo @prop:mcat-infinity, áp dụng cho hai công thức $\varphi(x, y) \wedge \psi(x, z)$ và $\varphi(x, y) \wedge \neg \psi(x, z)$, có một số $n$ chung sao cho có nhiều hơn $n$ nghiệm nghĩa là có vô hạn nghiệm, trong mọi mô hình của $T$. Mô hình $\mathfrak{N}$ thỏa mãn
$$ \exists z \; \bigl( \text{cả hai công thức } \varphi(x, a) \wedge \psi(x, z) \text{ và } \varphi(x, a) \wedge \neg \psi(x, z) \text{ đều có nhiều hơn } n \text{ nghiệm } x \bigr) . $$
Đây là một $\mathcal{L}(M_0)$-câu, nên nó đúng trong $\mathfrak{M}_0$, với một $b_0$ nào đó trong $M_0$ thay cho $z$. Khi đó cả hai công thức có vô hạn nghiệm trong $\mathfrak{M}_0$. Điều này mâu thuẫn với việc $\varphi(x, a)$ là cực tiểu trong $\mathfrak{M}_0$.
:::

Cả hai giả thiết đều được dùng. Hạng cho ta tập cực tiểu, còn cận $n$ đưa một phép tách từ $\mathfrak{N}$ xuống $\mathfrak{M}_0$. Trong @ex:morr-minimal-not-strongly, một tập cực tiểu của một mô hình không phải là cực tiểu mạnh.

## Hai mô hình lớn hơn đường thẳng của chúng

::: example ex:mcat-group-four (Một nhóm trên các phần tử cấp hai của nó)
Cho $G = (\mathbb{Z}/4)^{(\omega)}$ và $T = \operatorname{Th}(G)$ trong ngôn ngữ của các nhóm. Phần thứ nhất của lập luận trong @ex:morr-components chỉ dùng việc $4x = 0$ với mọi $x$ và $2x = 0$ chỉ với $x \in 2N$. Vậy mỗi mô hình $\mathfrak{N}$ của $T$ có một cơ sở khi xem như một môđun trên $\mathbb{Z}/4$. Cơ sở này vô hạn và có cùng cỡ với $N$. Do đó $T$ là $\kappa$-phạm trù với mỗi $\kappa$ vô hạn.

*Tập cực tiểu mạnh.* Theo cùng ví dụ ấy, $G_2 = \{x : 2x = 0\}$ là cực tiểu mạnh và định nghĩa được trên $\emptyset$, còn cả nhóm có hạng $2$. Vậy $\mathfrak{N}$ lớn hơn nhiều so với tập cực tiểu mạnh $N_2 = 2N$ của nó.

*Từ $N_2$ trở lại $N$.* Cho $x \in N \setminus N_2$ và $b = 2x \in N_2$. Công thức $2x = b$ cô lập kiểu của $x$ trên $N_2$. Để thấy điều này, giả sử ta cũng có $2x' = b$, do đó $x' = x + g$ với $g \in 2N$. Phần tử $x$ thuộc một cơ sở của $N$. Nếu thay nó bằng $x'$, ta lại được một cơ sở. Ánh xạ tuyến tính đưa $x$ tới $x'$ và giữ cố định các phần tử khác của cơ sở là một tự đẳng cấu, và nó giữ cố định mỗi phần tử của $2N$. Vậy $x$ và $x'$ có cùng kiểu trên $N_2$. Với một cơ sở $B$ của không gian vectơ $N_2$ trên $\mathbb{F}_2$, ta chọn một $x_b$ với $2x_b = b$ cho mỗi $b \in B$. Các phần tử này là một cơ sở của $N$, vì phép nhân đôi cho một đẳng cấu $N / 2N \cong 2N = N_2$. Vậy số chiều của $N_2$ quyết định $N$. @fig:mcat-strongly-minimal cho thấy điều này với hai phần tử của cơ sở.
:::

::: figure fig:mcat-strongly-minimal {fig=f8-mcat-strongly-minimal width=0.95}
Mười sáu phần tử của $(\mathbb{Z}/4)^2$ trên nhóm con gồm các phần tử $b$ với $2b = 0$. Cặp $(r, s)$ được viết là $rs$. Phía trên mỗi $b$ là bốn nghiệm của $2x = b$. Các nghiệm ở trên $00$ chính là nhóm con. Trong nhóm của @ex:mcat-group-four, nhóm con và mỗi cột đều vô hạn, và hình vẽ bỏ qua mọi phần tử khác.
:::

::: example ex:mcat-projective-plane (Đường thẳng quyết định mặt phẳng)
Cho $K$ là một trường đóng đại số. Gọi $\mathfrak{P}$ là mặt phẳng xạ ảnh trên $K$ xem như một cấu trúc. Các phần tử của nó là các điểm và các đường thẳng. Các quan hệ là “là một điểm”, “là một đường thẳng” và “điểm $p$ nằm trên đường thẳng $h$”. Cố định một đường thẳng $\ell$ và gọi $D$ là tập các điểm của nó.

*Tập $D$ là cực tiểu mạnh.* Một điểm hay một đường thẳng được cho bởi một bộ ba trong $K^3$, sai khác một nhân tử. Ta làm cho tọa độ khác không đầu tiên bằng $1$, và thêm một tọa độ thứ tư, bằng $0$ với các điểm và bằng $1$ với các đường thẳng. Như vậy tập các điểm và tập các đường thẳng trở thành các tập con định nghĩa được của $K^4$, và quan hệ liên thuộc là một quan hệ định nghĩa được. Các điểm của $\ell$ trở thành $K$ và một điểm nữa. Vậy mỗi tập định nghĩa được trong $\mathfrak{P}$ cũng định nghĩa được trong $K$, và một tập con định nghĩa được của $D$ hữu hạn hoặc có phần bù hữu hạn. Bây giờ cố định một công thức $\psi(x, y)$. Theo phần 3 của @prop:morr-sm-tests, áp dụng cho trường $K$, có một $k$ sao cho với mỗi $b$, có nhiều nhất $k$ điểm của $D$ thỏa mãn $\psi(x, b)$ hoặc có nhiều nhất $k$ điểm thỏa mãn $\neg \psi(x, b)$. Đây là một câu với tham số $\ell$ đúng trong $\mathfrak{P}$. Vậy nó đúng trong mỗi mở rộng sơ cấp, và $D$ là cực tiểu mạnh theo cùng tiêu chuẩn ấy.

*Mỗi điểm đến từ $D$.* Cho $q_1 \neq q_2$ là hai điểm không nằm trên $\ell$. Cho $p$ là một điểm không nằm trên đường thẳng $q_1 q_2$. Các đường thẳng $q_1 p$ và $q_2 p$ cắt $\ell$ tại các điểm $u_1$ và $u_2$. Khi đó $p$ là điểm chung duy nhất của hai đường thẳng $q_1 u_1$ và $q_2 u_2$. Vậy $p$ định nghĩa được trên $\{q_1, q_2, \ell, u_1, u_2\}$. Với các điểm trên $q_1 q_2$, ta dùng một điểm $q_3$ ở ngoài đường thẳng này và ở ngoài $\ell$ thay cho $q_1$ hoặc $q_2$; bản thân điểm $q_3$ là một trong các điểm $p$ ở trên. Một đường thẳng định nghĩa được từ hai điểm của nó. Vậy toàn bộ $\mathfrak{P}$ là tập con của $\operatorname{dcl}(D \cup \{\ell, q_1, q_2\})$. Mặt phẳng có nhiều hơn một chiều, nhưng ba tham số và các điểm của một đường thẳng định nghĩa toàn bộ mặt phẳng.
:::

Trong cả hai ví dụ, mô hình lớn hơn tập cực tiểu mạnh của nó, và mỗi phần tử của mô hình được gắn với tập ấy bằng một công thức. Mục tiếp theo chứng minh rằng điều này đúng trong trường hợp tổng quát.

::: check chk:mcat-strongly-minimal

1. Cho $T$ là lý thuyết các không gian vectơ vô hạn trên $\mathbb{Q}$ và cho $\varphi(x, y)$ là $x = y \vee x = 2y$. Tìm số $n$ nhỏ nhất trong @prop:mcat-infinity.
2. Chứng minh của @prop:mcat-minimal-formula dùng ở chỗ nào việc $T$ là ω-ổn định, và ở chỗ nào việc không có cặp Vaught?
3. Trong @fig:mcat-strongly-minimal, những phần tử $x$ nào thỏa mãn $2x = 20$?
:::
