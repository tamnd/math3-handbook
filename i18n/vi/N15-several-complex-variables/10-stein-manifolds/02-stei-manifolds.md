---
title: "Các đa tạp phức"
source: content/N15-several-complex-variables/10-stein-manifolds/02-stei-manifolds.md
source_hash: "37d39027"
translator: agent
reviewed_by: ""
---

Đường cong $\{zw = 1\}$ có tọa độ $z$, còn đường thẳng $\mathbb{P}^1$ cần hai tọa độ là $z$ và $1/z$. Một đa tạp phức là một không gian có những tọa độ như vậy. Các tọa độ của hai bản đồ phải có cùng các hàm chỉnh hình.

::: definition def:stei-complex-manifold (Đa tạp phức) {lean="none: thư viện có các đa tạp phức dưới dạng đa tạp trơn trên trường số phức, không có tên riêng"}
Cho $n \ge 0$. Một **đa tạp phức** có số chiều $n$ là một không gian Hausdorff $X$ có cơ sở đếm được, cùng với một họ các phép đồng phôi $\varphi_i : U_i \to \varphi_i(U_i)$, gọi là các *bản đồ* của đa tạp. Ở đây các tập mở $U_i$ phủ $X$, các tập $\varphi_i(U_i)$ mở trong $\mathbb{C}^n$, và các *phép chuyển bản đồ*
$$ \varphi_i \circ \varphi_j^{-1} : \varphi_j(U_i \cap U_j) \to \varphi_i(U_i \cap U_j) $$ {#eq:stei-change}
là song chỉnh hình.
:::

Một hàm $f$ trên một tập mở $U \subseteq X$ là *chỉnh hình* nếu mỗi hàm $f \circ \varphi_i^{-1}$ chỉnh hình. Theo @eq:stei-change, chỉ cần kiểm tra điều kiện này trong một bản đồ quanh mỗi điểm. Một *ánh xạ chỉnh hình* $F : X \to Y$ giữa các đa tạp phức là một ánh xạ liên tục và chỉnh hình trong các bản đồ. Một ánh xạ chỉnh hình là *song chỉnh hình* nếu nó là song ánh và có ánh xạ ngược chỉnh hình. Mỗi ánh xạ song chỉnh hình từ một tập mở của $X$ lên một tập mở của $\mathbb{C}^n$ có thể được thêm vào các bản đồ, và ta cũng gọi nó là một bản đồ. Một *đa tạp con đóng* $Y \subseteq X$ có số chiều $k$ là một tập con đóng mà phần nằm trong mỗi bản đồ là một đa tạp con phức có số chiều $k$ theo nghĩa của @def:hsev-submanifold. Đây là một đa tạp phức với các bản đồ mà $z_1, \dots, z_k$ cho ta trong @eq:hsev-flat.

Mọi phát biểu về mầm, tập giải tích và bó mạch lạc trong các Chương 7 đến 9 đều có tính địa phương hoặc đã được chứng minh trong các bản đồ, nên chúng đúng trên $X$. Theo nghĩa của @def:ochr-space, $X$ cùng với bó $\mathcal{O}_X$ là một không gian phức. Mọi thành phần của $X$ có cùng số chiều $n$, và số thành phần nhiều nhất là đếm được. Khi bỏ cấu trúc phức, $X$ là một [[smooth-manifold|đa tạp trơn]] có số chiều $2n$.

::: example ex:stei-manifolds (Bốn đa tạp)
1. *Đa tạp con.* Cho $f \in \mathcal{O}(\Omega)$ trên một tập mở $\Omega \subseteq \mathbb{C}^n$, với vi phân khác $0$ tại mỗi không điểm. Theo @prop:hsev-equations, tập $\{f = 0\}$ là một đa tạp con đóng có số chiều $n - 1$. Đường cong $\{zw = 1\}$ là một ví dụ. Hàm $z$ biến đường cong này một cách song chỉnh hình lên $\mathbb{C} \setminus \{0\}$.
2. *Không gian xạ ảnh.* Không gian $\mathbb{P}^n$ là tập các đường thẳng đi qua $0$ trong $\mathbb{C}^{n + 1}$. Đường thẳng đi qua $z = (z_0, \dots, z_n)$ là điểm $[z_0 : \dots : z_n]$. Trên $U_i = \{z_i \ne 0\}$, $n$ thương $z_j/z_i$ với $j \ne i$ là một bản đồ lên $\mathbb{C}^n$. Các phép chuyển bản đồ được cho bởi $z_j/z_i = (z_j/z_k)/(z_i/z_k)$. Mặt cầu đơn vị của $\mathbb{C}^{n + 1}$ được ánh xạ lên $\mathbb{P}^n$, nên $\mathbb{P}^n$ compact. Hai điểm khác nhau cùng thuộc một tập $\{\ell \ne 0\}$ với một dạng tuyến tính $\ell$. Tập này lại là một bản sao của $\mathbb{C}^n$, nên $\mathbb{P}^n$ là không gian Hausdorff. Không gian này có cơ sở đếm được, vì $n + 1$ bản sao của $\mathbb{C}^n$ phủ nó.
3. *Xuyến phức.* Cho $\Lambda \subseteq \mathbb{C}^n$ là nhóm các tổ hợp nguyên của $2n$ vectơ tạo thành một cơ sở của $\mathbb{C}^n$ trên $\mathbb{R}$. Thương $\mathbb{C}^n/\Lambda$ compact, vì một hình hộp đóng được ánh xạ lên thương này. Khi lấy $2n$ vectơ đó làm cơ sở thực, thương là $(\mathbb{R}/\mathbb{Z})^{2n}$, nên là không gian Hausdorff có cơ sở đếm được. Các ánh xạ ngược địa phương của phép chiếu là các bản đồ, và các phép chuyển giữa chúng là các phép tịnh tiến.
4. *Đa đĩa và hình cầu.* Mỗi tập mở trong $\mathbb{C}^n$ là một đa tạp phức với một bản đồ. Theo @thm:hsev-poincare, hình cầu đơn vị và đa đĩa đơn vị trong $\mathbb{C}^2$ không song chỉnh hình với nhau.
:::

::: proposition prop:stei-constant (Các hàm trên đa tạp compact) {lean="none: thư viện có mệnh đề này dưới tên MDifferentiable.exists_eq_const_of_compactSpace"}
Cho $X$ là một đa tạp phức compact và liên thông. Khi đó mỗi hàm chỉnh hình trên $X$ đều là hằng.
:::

::: proof
Cho $f$ là một hàm chỉnh hình trên $X$. Hàm liên tục $|f|$ có giá trị lớn nhất $M$ trên $X$, chẳng hạn tại $a$. Đặt $E = \{x \in X : f(x) = f(a)\}$. Tập này đóng và khác rỗng. Cho $x \in E$, và lấy một bản đồ quanh $x$ biến một lân cận của $x$ lên một hình cầu. Trên lân cận đó, $|f|$ đạt giá trị lớn nhất $M$ tại $x$. Theo nguyên lý cực đại (@thm:hsev-maximum), $f$ là hằng trên lân cận này, nên $E$ mở. Vì $X$ liên thông, ta có $E = X$.
:::

Vậy một đa tạp con đóng và compact của $\mathbb{C}^N$ là một tập hữu hạn, vì các tọa độ của $\mathbb{C}^N$ là hằng trên mỗi thành phần của nó.

## Các dạng

Trên $X$ có các dạng vi phân trơn của G4. Một dạng có *kiểu* $(p, q)$ nếu nó có kiểu này trong mỗi bản đồ. Theo phần 3 của @prop:hsev-dbar, phép kéo lùi bởi một ánh xạ chỉnh hình giữ nguyên kiểu và giao hoán với $\bar\partial$. Các phép chuyển bản đồ là những ánh xạ như vậy. Vậy kiểu của dạng và dạng $\bar\partial\omega$ không phụ thuộc vào bản đồ, và $\bar\partial\bar\partial = 0$ đúng trên $X$. Ta viết $\mathcal{E}^{p, q}$ cho bó các dạng trơn kiểu $(p, q)$ và $\Omega^p \subseteq \mathcal{E}^{p, 0}$ cho bó các dạng *chỉnh hình*, tức là các dạng với $\bar\partial\omega = 0$. Trong một bản đồ, đây là các dạng $\sum_{|I| = p} f_I \, dz_I$ với $f_I$ chỉnh hình. Vậy $\Omega^p$ đẳng cấu địa phương với một lũy thừa của $\mathcal{O}$, và là một bó mạch lạc.

Một *dạng Kähler* trên $X$ là một dạng thực đóng $\omega$ bậc 2 mà trong mỗi bản đồ là
$$ \omega = \frac{i}{2}\sum_{j, k} h_{jk} \, dz_j \wedge d\bar z_k $$ {#eq:stei-kahler}
với một ma trận Hermite xác định dương $(h_{jk})$ tại mỗi điểm. Trên $\mathbb{C}^n$, lấy $h_{jk} = 1$ khi $j = k$ và $0$ trong các trường hợp khác. Dạng này không đổi qua các phép tịnh tiến, nên mỗi xuyến phức $\mathbb{C}^n/\Lambda$ có một dạng Kähler. Cho $C \subseteq X$ là một đa tạp con compact khác rỗng có số chiều 1, với hướng của $dx \wedge dy$, trong đó $z = x + iy$ trong mỗi bản đồ. Trong một bản đồ của $C$, dạng $\omega$ là $h \, dx \wedge dy$ với $h > 0$, nên
$$ \int_C \omega > 0 . $$ {#eq:stei-area}

::: example ex:stei-hopf (Mặt Hopf)
Cho $X$ là thương của $\mathbb{C}^2 \setminus \{0\}$, trong đó $x$ và $2^kx$ với $k \in \mathbb{Z}$ là cùng một điểm. Đây là *mặt Hopf*, không gian trong @fig:stei-hopf. Ánh xạ
$$ \mathbb{C}^2 \setminus \{0\} \to S^3 \times \mathbb{R} , \qquad x \mapsto \bigl(x/|x|, \, \log_2|x|\bigr) $$ {#eq:stei-hopf}
là một vi phôi đưa phép $x \mapsto 2x$ về phép $(u, t) \mapsto (u, t + 1)$. Vậy $X$ vi phôi với $S^3 \times \mathbb{R}/\mathbb{Z}$, tức là với $S^3 \times S^1$. Nói riêng, $X$ là không gian Hausdorff, compact và liên thông, có cơ sở đếm được. Với $x \ne 0$, gọi $B$ là hình cầu quanh $x$ có bán kính $|x|/4$. Chuẩn của các điểm trong $B$ nằm giữa $\frac{3}{4}|x|$ và $\frac{5}{4}|x|$, nên $B$ và $2^kB$ rời nhau với $k \ne 0$. Do đó phép chiếu là đơn ánh trên $B$, và các ánh xạ ngược của nó trên những hình cầu như vậy là các bản đồ. Các phép chuyển bản đồ, xét địa phương, là các ánh xạ $x \mapsto 2^kx$.

*Các hàm.* Theo @prop:stei-constant, mọi hàm trong $\mathcal{O}(X)$ đều là hằng.

*Không có dạng Kähler.* Cho $E \subseteq X$ là ảnh của $\{(z, 0) : z \ne 0\}$. Đây là một đa tạp con compact có số chiều 1, và là một xuyến phức. Cho $D$ là nửa mặt cầu đóng
$$ D = \{(z, x) \in \mathbb{C} \times \mathbb{R} : |z|^2 + x^2 = 1, \ x \ge 0\} \subseteq \mathbb{C}^2 , $$
và cho $F : \mathbb{R}/\mathbb{Z} \times D \to X$ đưa $(t, u)$ đến lớp của $2^tu$. Đây là một ánh xạ trơn từ một đa tạp compact có hướng, có số chiều 3 và có biên. Trên biên $x = 0$, ánh xạ này là một vi phôi lên $E$. Cho $\omega$ là một 2-dạng đóng trên $X$. Định lý Stokes (@thm:stk-stokes) cho ta
$$ \pm\int_E \omega = \int_{\mathbb{R}/\mathbb{Z} \times \partial D} F^\ast\omega = \int_{\mathbb{R}/\mathbb{Z} \times D} F^\ast d\omega = 0 . $$
Theo @eq:stei-area, $\omega$ không phải là dạng Kähler.
:::

Xuyến phức và mặt Hopf có cùng lý thuyết địa phương, và cả hai đều compact. Một dạng đóng phân biệt chúng. Đối với các bài toán của @sec:stei-opening, cả hai đều không tốt, vì chúng có quá ít hàm. Mục tiếp theo mô tả các đa tạp có đủ nhiều hàm.

::: check chk:stei-manifolds
1. Nêu phép chuyển bản đồ giữa $U_0$ và $U_1$ đối với $\mathbb{P}^2$.
2. Cho $X$ compact và liên thông, có số chiều $n \ge 2$, và cho $f_1, f_2 \in \mathcal{O}(X \setminus \{a\})$. Chỉ ra rằng $f_1$ và $f_2$ là hằng.
3. Bước nào trong chứng minh rằng mặt Hopf không có dạng Kähler không còn đúng với xuyến phức $\mathbb{C}^2/\Lambda$?
:::
