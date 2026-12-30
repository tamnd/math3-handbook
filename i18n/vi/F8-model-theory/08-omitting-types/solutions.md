---
title: "Lời giải"
source: content/F8-model-theory/08-omitting-types/solutions.md
source_hash: "bbd09a7e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:omty-opening
1. Đặt $\varphi(x)$ là $x = \bar{3}$. Công thức này có đúng một nghiệm trong mỗi mô hình của $T$. Câu $\bar{2} < \bar{3}$ đúng trong $\mathfrak{N}$, nên câu này thuộc $T$, và $T \models \forall x \, (x = \bar{3} \to \bar{2} < x)$.
2. Một phần hữu hạn $\{x \neq \bar{n} : n \in F\}$ có một nghiệm trong $\mathfrak{N}$, đó là một số nằm ngoài tập hữu hạn $F$. Theo nhận xét sau @def:omty-isolated, tập đã cho là một kiểu bộ phận của $T$. Mỗi $n \in \mathbb{N}$ không thỏa mãn công thức $x \neq \bar{n}$, nên $\mathfrak{N}$ bỏ qua tập này.
3. Cho $\psi(x_1, \dots, x_k)$ là một công thức bất kỳ và cho $n_1, \dots, n_k \in \mathbb{N}$. Khi đó $\mathfrak{N} \models \psi(n_1, \dots, n_k)$ khi và chỉ khi câu $\psi(\bar{n}_1, \dots, \bar{n}_k)$ thuộc $T = \operatorname{Th}(\mathfrak{N})$. Vì $\mathfrak{M} \models T$ và $T$ đầy đủ, điều kiện này đúng khi và chỉ khi $\mathfrak{M} \models \psi(\bar{n}_1^{\mathfrak{M}}, \dots, \bar{n}_k^{\mathfrak{M}})$. Vậy ánh xạ bảo toàn mọi công thức, không chỉ các công thức nguyên tử.
:::

::: answer chk:omty-isolated
1. Theo @thm:dfn-dlo-qe, vị trí của một phần tử xác định kiểu của phần tử ấy trên $\{0\}$: $x < 0$, $x = 0$ hoặc $0 < x$. Vậy $S_1(\{0\})$ có ba điểm, và mỗi công thức trong ba công thức này cô lập kiểu của nó. Theo cùng cách, mỗi $n$-kiểu trên $\{0\}$ được cô lập bởi công thức mô tả thứ tự của $x_1, \dots, x_n$ và $0$.
2. Nói chung là không. Cho $\mathfrak{M}$ có ba phần rời nhau: tập $\mathbb{N}$ với một tên $d_n$ cho mỗi $n$, một tập vô hạn đếm được $Y$, và tập mọi song ánh $f : Y \to \mathbb{N}$. Ngôn ngữ có một vị từ cho mỗi phần và một quan hệ cho $f(y) = k$. Thêm các hằng $c_\alpha$ với $\alpha < \omega_1$. Gọi $T$ là tập các câu đúng trong $\mathfrak{M}$ mỗi khi hữu hạn hằng $c_\alpha$ có trong câu gọi tên các phần tử khác nhau của $Y$. Một hoán vị của $Y$ mở rộng được thành một tự đẳng cấu của $\mathfrak{M}$, nên việc chọn các phần tử khác nhau nào không quan trọng, và $T$ đầy đủ. Cho $\Sigma(x)$ nói rằng $x$ thuộc phần thứ nhất và $x \neq d_n$ với mỗi $n$. Trong một mô hình của $T$, có một song ánh nào đó từ phần thứ hai, một tập không đếm được, lên phần thứ nhất. Vậy mỗi mô hình thực hiện $\Sigma$. Giả sử $\varphi(x)$ cô lập $\Sigma$. Khi đó $\exists x \, \varphi \in T$, nên trong $\mathfrak{M}$, với các giá trị khác nhau trong $Y$ cho các $c_\alpha$ có trong $\varphi$, công thức $\varphi$ có một nghiệm $n$ thuộc phần thứ nhất. Nhưng $\varphi$ kéo theo $x \neq d_n$, mâu thuẫn. Vậy $\Sigma$ không cô lập. Mục 8.3 bổ sung rằng câu trả lời là “có” trong một ngôn ngữ đếm được: nếu $\Sigma$ không cô lập, thì @thm:omty-omitting-types sẽ cho một mô hình bỏ qua $\Sigma$.
3. Giả sử $\varphi(x)$ cô lập tập ấy. Khi đó $\exists x \, \varphi \in T$, vì $T$ đầy đủ, nên $\mathfrak{N} \models \varphi(n)$ với một $n$ nào đó. Vì $T \models \forall x \, (\varphi \to x \neq \bar{n})$, ta được $\mathfrak{N} \models n \neq n$, và điều này sai.
:::

::: answer chk:omty-theorem
1. Theo định nghĩa, $M$ là tập các giá trị $c^{\mathfrak{B}}$ với $c \in C$. Việc phải làm trong chứng minh là chỉ ra rằng tập này là miền của một cấu trúc con và cấu trúc con ấy là sơ cấp. Việc này dùng các nhân chứng của bước $3k + 1$.
2. “Có”, cả hai đều cô lập, mỗi tập được cô lập bởi hội của các công thức của nó: $T$ có một mô hình với ba phần tử khác nhau. Lý thuyết $T$ đầy đủ theo @thm:qelm-examples, nên mỗi mô hình thực hiện cả hai tập theo @prop:omty-isolated-realized. Không mô hình nào bỏ qua chúng. Thật vậy, mỗi mô hình đều vô hạn.
3. Nếu $\Sigma$ không cô lập, thì @thm:omty-omitting-types sẽ cho một mô hình đếm được của $T$ bỏ qua $\Sigma$. Điều này mâu thuẫn với giả thiết.
:::

::: answer chk:omty-prime
1. Lý thuyết này đầy đủ (@prop:dfn-dlo-complete). Cho $a$ là một bộ $n$ phần tử trong $\mathbb{Q}$, và gọi $\theta(x)$ là hội của các công thức $x_i < x_j$ và $x_i = x_j$ mà $a$ thỏa mãn. Cho $\psi \in \operatorname{tp}(a)$. Theo @thm:dfn-dlo-qe, $\psi$ tương đương modulo lý thuyết với một công thức không có lượng từ, và chân trị của công thức này tại một bộ chỉ phụ thuộc vào thứ tự của các thành phần. Vậy $\theta$ kéo theo $\psi$ modulo lý thuyết, và $\theta$ cô lập $\operatorname{tp}(a)$. Do đó $\mathbb{Q}$ đếm được và nguyên tử, nên $\mathbb{Q}$ là mô hình nguyên tố theo phần 2 của @thm:omty-prime-atomic.
2. “Không” và “không”. Cả hai trường đều không đếm được, còn một mô hình nguyên tố trong một ngôn ngữ đếm được thì đếm được theo phần 1 của @thm:omty-prime-atomic. Các mô hình nguyên tố là $\mathbb{R}_{\mathrm{alg}}$ và $\overline{\mathbb{Q}}$ (@ex:omty-prime-fields).
3. Một mô hình đếm được tồn tại theo @thm:mstr-downward, áp dụng cho một mô hình bất kỳ, hoặc theo @thm:omty-omitting-types khi không có kiểu nào phải bỏ qua. Không kiểu nào trong $S_1(T)$ là cô lập, nên không mô hình nào là nguyên tử, và không mô hình nào là nguyên tố.
:::

::: answer chk:omty-small
1. Cho $X$ là một tập số nguyên tố, và cho $\Sigma_X$ nói rằng $\bar{p}$ chia hết $x$ với $p \in X$ và không chia hết $x$ với các số nguyên tố $p$ khác. Một phần hữu hạn của $\Sigma_X$ nhắc đến các số nguyên tố $p_1, \dots, p_s \in X$ và một số số nguyên tố nằm ngoài $X$. Tích $p_1 \cdots p_s$ thỏa mãn phần này trong $\mathfrak{N}$, nên $\Sigma_X$ là một kiểu bộ phận. Chọn một kiểu đầy đủ $q_X \supseteq \Sigma_X$ trong $S_1(T)$. Kiểu $q_X$ xác định $X$, nên $X \mapsto q_X$ là đơn ánh, và $\lvert S_1(T) \rvert \geq 2^{\aleph_0}$.
2. Lý thuyết của một tập vô hạn là $\aleph_0$-phạm trù: giữa hai tập vô hạn đếm được có một song ánh. Vậy mô hình đếm được duy nhất, một tập vô hạn đếm được, vừa là nguyên tố vừa là bão hòa.
3. Cho $\mathfrak{K}$ là một mô hình đếm được. Theo Chương 7, mô hình bão hòa là phổ dụng, nên có một phép nhúng sơ cấp $h \colon \mathfrak{K} \to \mathfrak{M}_{\mathrm{sat}}$. Thay mỗi $h(k)$ bằng $k$ và thay các phần tử khác của $\mathfrak{M}_{\mathrm{sat}}$ bằng các đối tượng mới nằm ngoài $K$. Ta được một bản sao của $\mathfrak{M}_{\mathrm{sat}}$ nhận $\mathfrak{K}$ làm cấu trúc con sơ cấp.
:::

::: answer chk:omty-ryll-nardzewski
1. Lý thuyết này đầy đủ theo @exr:mstr-two-classes. Cho $\mathfrak{M}$ là một mô hình đếm được. Một song ánh của $M$ biến mỗi lớp thành một lớp là một tự đẳng cấu. Vậy hai bộ $n$ phần tử thuộc cùng một quỹ đạo nếu chúng có cùng các đẳng thức $x_i = x_j$ và cùng các quan hệ $E(x_i, x_j)$. Có hữu hạn mẫu như vậy, và phát biểu 5 cho tính $\aleph_0$-phạm trù. Các $2$-kiểu là ba quỹ đạo trên $M^2$: $x_1 = x_2$; $x_1 \neq x_2$ trong cùng một lớp; $x_1, x_2$ trong hai lớp khác nhau.
2. Các công thức $x = c_n$ với $n \in \mathbb{Z}$ thuộc các $1$-kiểu đôi một khác nhau, nên $S_1$ vô hạn. Theo @thm:dfn-dlo-qe, vị trí của $x$ xác định một $1$-kiểu: bằng $c_n$, nằm giữa $c_n$ và $c_{n+1}$, nằm trên mọi $c_n$, hoặc nằm dưới mọi $c_n$. Vậy có $\aleph_0$ kiểu.
3. Với $P(k) = k!$, ta được $1 \cdot 1 + 7 \cdot 2 + 6 \cdot 6 + 1 \cdot 24 = 75$.
:::

::: answer chk:omty-number
1. Phần tử $1$, hoặc một phần tử bất kỳ nằm trên mọi $c_i$. Kiểu của phần tử này chứa $q(x) = \{c_i < x : i \in \mathbb{N}\}$, còn $\mathfrak{M}_a$ bỏ qua $q$.
2. Theo @thm:dfn-dlo-qe, một phép nhúng bảo toàn $<$ và các hằng thì bảo toàn mọi công thức. Mô hình $\mathfrak{M}_a$ là nguyên tố, nên có một phép nhúng từ $\mathfrak{M}_a$ vào cả ba mô hình. Có một phép nhúng từ $\mathfrak{M}_c$ vào mô hình bão hòa $\mathfrak{M}_b$, vì một mô hình bão hòa là phổ dụng. Phép bao hàm $\mathbb{Q} \setminus \{1\} \subseteq \mathbb{Q}$ là một phép nhúng từ $\mathfrak{M}_b$ vào $\mathfrak{M}_c$. Không có phép nhúng nào từ $\mathfrak{M}_b$ hoặc từ $\mathfrak{M}_c$ vào $\mathfrak{M}_a$: một phép nhúng sơ cấp biến một phần tử thực hiện $q$ thành một phần tử thực hiện $q$.
3. Lý thuyết $T_a$ là lý thuyết của cấu trúc $(\mathfrak{N}, a)$. Với mỗi câu $\sigma$ của $\mathcal{L}(d)$, cấu trúc này thỏa mãn $\sigma$ hoặc $\neg \sigma$.
:::

::: answer chk:omty-vaught
1. Đặt $\mathcal{L} = \{P_0, P_1, \dots\}$ với các quan hệ một ngôi và $T = \emptyset$. Với $X \subseteq \mathbb{N}$, xét cấu trúc có một phần tử $b$ và có $P_n = \{b\}$ khi và chỉ khi $n \in X$. Cấu trúc này thực hiện một kiểu chứa $P_n(x)$ khi và chỉ khi $n \in X$. Các kiểu này đôi một khác nhau, nên $\lvert S_1(T) \rvert \geq 2^{\aleph_0}$. Đẳng thức xảy ra, vì một kiểu là một tập công thức. Câu $\exists x \, P_0(x)$ đúng trong một số mô hình và sai trong các mô hình khác, nên $T$ không đầy đủ.
2. Ở cận dưới. Một kiểu $p$ được thực hiện trong một mô hình $\mathfrak{N}$, và mô hình này vô hạn vì $T$ đầy đủ và có mô hình vô hạn. Vậy cấu trúc con sơ cấp đếm được là một mô hình vô hạn đếm được của $T$, và đẳng cấu với một trong các $\mathfrak{M}_i$.
3. Định lý Morley cho phép $I(T, \aleph_0) = \aleph_1$. Nếu giả thuyết continuum không đúng, thì $\aleph_0 < \aleph_1 < 2^{\aleph_0}$, và giá trị này sẽ mâu thuẫn với giả thuyết Vaught.
:::

::: answer chk:omty-arithmetic
1. “Có”, với phép đồng nhất của Mục 8.1. Một mô hình không chuẩn $\mathfrak{M}$ của số học đúng chứa ảnh của $\mathfrak{N}$ như một cấu trúc con sơ cấp, là một mở rộng cuối theo phần 2 của @prop:pa-standard-initial, và là một mở rộng thực sự. Ngược lại, cho $\mathfrak{N} \preccurlyeq \mathfrak{N}'$ là một mở rộng thực sự. Khi đó $\mathfrak{N}'$ là một mô hình của số học đúng, và $\bar{n}^{\mathfrak{N}'} = n$ với mỗi $n$, nên một phần tử mới là không chuẩn.
2. Đặt $a = \bar{n}^{\mathfrak{M}}$ và $m_k = \bar{k}^{\mathfrak{M}}$ với $k < n$. Theo phần 2 của @prop:pa-standard-initial, câu $\forall x \, (x < a \to x = m_0 \vee \dots \vee x = m_{n-1})$ đúng trong $\mathfrak{M}_M$, nên câu này thuộc $T$. Vậy phần hữu hạn $\{x < a, x \neq m_0, \dots, x \neq m_{n-1}\}$ của $\Sigma_a$ không có nghiệm trong mô hình nào của $T$.
3. “Có”. Ta có $\mathfrak{M}_\alpha \preccurlyeq \mathfrak{M}$ theo @thm:mstr-elementary-chain, và đoạn cuối của chứng minh cho thấy rằng mỗi phần tử nằm dưới một phần tử của $M_\alpha$ đều thuộc $M_\alpha$.
:::

## Bài tập

::: solution exr:omty-two-names
Như trong chứng minh của @prop:omty-ehrenfeucht, theo @thm:dfn-dlo-qe mỗi công thức với các hằng $0, 1$ tương đương modulo $T$ với một công thức không có lượng từ. Chân trị của một công thức như vậy tại $b$ chỉ phụ thuộc vào vị trí của $b$. Vậy $S_1(T)$ có năm kiểu, cho bởi $x < 0$, $x = 0$, $0 < x < 1$, $x = 1$ và $1 < x$, và mỗi công thức trong các công thức này cô lập kiểu của nó. Tất cả các kiểu này được thực hiện trong $\mathbb{Q}$.
:::

::: solution exr:omty-naturals-order
Đặt $\delta_0(x)$ là $\forall y \, \neg (y < x)$, và đặt $\delta_{n+1}(x)$ là $\exists y \, (\delta_n(y) \wedge y < x \wedge \neg \exists z \, (y < z \wedge z < x))$. Ta dùng quy nạp: số $0$ là phần tử nhỏ nhất, và $n + 1$ là phần tử duy nhất nằm ngay trên $n$.

Cho $a = (a_1, \dots, a_k)$ trong $\mathbb{N}$ và đặt $\theta(x) = \bigwedge_i \delta_{a_i}(x_i)$. Khi đó $a$ là nghiệm duy nhất của $\theta$ trong $\mathbb{N}$. Vậy với mỗi $\psi \in \operatorname{tp}(a)$, câu $\forall x \, (\theta \to \psi)$ đúng trong $\mathbb{N}$ và thuộc $T$. Ta cũng có $\exists x \, \theta \in T$. Do đó $\theta$ cô lập $\operatorname{tp}(a)$, và $\mathbb{N}$ đếm được và nguyên tử, nên là nguyên tố theo phần 2 của @thm:omty-prime-atomic. Các kiểu của $0, 1, 2, \dots$ đôi một khác nhau, vì $\delta_n$ và $\delta_m$ không có nghiệm chung với $n \neq m$. Vậy $S_1(T)$ vô hạn.
:::

::: solution exr:omty-three-points
Lý thuyết này đầy đủ và có tính chất khử lượng từ (@thm:qelm-examples). Các công thức nguyên tử duy nhất là các đẳng thức, nên mẫu của một bộ ba xác định kiểu của bộ ấy. Năm kiểu được cho bởi $x_1 = x_2 = x_3$; $x_1 = x_2 \neq x_3$; $x_1 = x_3 \neq x_2$; $x_2 = x_3 \neq x_1$; và ba phần tử khác nhau. Hội của các đẳng thức và các bất đẳng thức dạng $\neq$ của một mẫu cô lập kiểu tương ứng, và một tập vô hạn thực hiện cả năm kiểu.
:::

::: solution exr:omty-bell
Theo Mục 8.6 với một mảnh cho mỗi $k$, $B_n$ là số các phân hoạch của $\{1, \dots, n\}$. Trong một phân hoạch của $\{1, \dots, n + 1\}$, với một $k$ nào đó, lớp của $n + 1$ chứa $n - k$ vị trí khác. Có $\binom{n}{n-k} = \binom{n}{k}$ cách chọn các vị trí này, và có $B_k$ cách chia $k$ vị trí còn lại. Từ đó ta được công thức. Khi đó $B_1 = 1$, $B_2 = 2$, $B_3 = 1 + 2 + 2 = 5$, $B_4 = 1 + 3 + 6 + 5 = 15$ và $B_5 = 1 + 4 + 12 + 20 + 15 = 52$.
:::

::: solution exr:omty-finite-acl
Liệt kê $A$ thành $a = (a_1, \dots, a_k)$, có thể với $k = 0$. Cho $b \in \operatorname{acl}(A)$, với một công thức $\varphi(a, y)$ có hữu hạn nghiệm, trong đó có $b$. Đặt $p = \operatorname{tp}(a, b) \in S_{k+1}(T)$. Nếu $\operatorname{tp}(a, b') = p$, thì từ $\varphi(x, y) \in p$ ta có $\mathfrak{M} \models \varphi(a, b')$. Vậy tập các $b'$ này hữu hạn.

Do đó $\operatorname{acl}(A)$ nằm trong một hợp của các tập hữu hạn, mỗi tập ứng với một kiểu trong $S_{k+1}(T)$. Theo @thm:omty-ryll-nardzewski, không gian này hữu hạn, nên $\operatorname{acl}(A)$ hữu hạn. Trong $(\mathbb{Z}, S)$ ta có $\operatorname{acl}(\{0\}) = \mathbb{Z}$ (@ex:mstr-closure-z). Lý thuyết của cấu trúc này đầy đủ và có mô hình vô hạn, nên không phải là $\aleph_0$-phạm trù.
:::

::: solution exr:omty-colors
1. Cho $f$ là một ánh xạ như vậy với miền xác định $D$, và cho $a \in A \setminus D$ có màu $U_j$. Điểm $a$ nằm dưới $D$, nằm giữa hai điểm kề nhau $d < d'$ trong $D$, hoặc nằm trên $D$. Trong trường hợp ở giữa, chọn $b \in U_j$ nằm giữa $f(d)$ và $f(d')$. Nếu $a$ nằm dưới $D$, chọn $e < \min f[D]$, phần tử này tồn tại vì $B$ không có điểm đầu mút, rồi chọn $b \in U_j$ nằm giữa $e$ và $\min f[D]$. Trường hợp còn lại tương tự, và nếu $D = \emptyset$ thì có thể lấy $b \in U_j$ bất kỳ. Khi đó $f \cup \{(a, b)\}$ bảo toàn thứ tự và các màu. Bước lùi được làm theo cùng cách với $f^{-1}$. Liệt kê $A$ và $B$, rồi lần lượt mở rộng cho phần tử còn thiếu đầu tiên của $A$ và của $B$. Hợp thu được là một đẳng cấu bảo toàn các màu.
2. Gọi $U_{j+1}$ là tập các số hữu tỉ có dạng phân số tối giản $u/v$ với $v > 0$, trong đó số mũ của $2$ trong $v$ là một số $t$ thỏa mãn $t \equiv j \pmod r$, với $j = 0, \dots, r - 1$. Các tập này chia $\mathbb{Q}$ thành các phần rời nhau. Cho trước $x < y$ và $j$. Chọn $t \geq 1$ với $t \equiv j \pmod r$ và $2^t (y - x) > 2$. Khoảng $(2^t x, 2^t y)$ chứa một số nguyên lẻ $u$, và $u/2^t \in U_{j+1}$ nằm giữa $x$ và $y$. Vậy $T_r$ có một mô hình đếm được. Các mô hình của lý thuyết này vô hạn, hai mô hình đếm được đẳng cấu với nhau theo phần 1, và $T_r$ đầy đủ theo @thm:mstr-vaught.
3. Cho $\mathfrak{M}$ đếm được. Nếu hai bộ $n$ phần tử có cùng mẫu, cùng thứ tự của các thành phần khác nhau và cùng các màu, thì $a_i \mapsto b_i$ mở rộng được thành một tự đẳng cấu theo phần 1. Các tự đẳng cấu bảo toàn những dữ liệu này, nên mỗi quỹ đạo ứng với đúng một bộ dữ liệu như vậy. Có $S(n, k) \cdot k! \cdot r^k$ cách chọn một mẫu có $k$ lớp, một thứ tự của $k$ thành phần khác nhau và $k$ màu, và mỗi cách chọn đều xuất hiện nhờ tính trù mật. Theo nhận xét sau @thm:omty-ryll-nardzewski, số quỹ đạo là $\lvert S_n(T_r) \rvert$. Với $r = 2$, ta được $\lvert S_1 \rvert = 2$ và $\lvert S_2 \rvert = 2 + 8 = 10$.
:::

::: solution exr:omty-groups
1. Lý thuyết của $G$ là đầy đủ, trong một ngôn ngữ đếm được, và có mô hình vô hạn. Vậy $S_n$ hữu hạn với mỗi $n$ theo @thm:omty-ryll-nardzewski. Một phần tử $a$ có cấp $m$ khi và chỉ khi $\operatorname{tp}(a)$ chứa $x^m = 1$ và $x^j \neq 1$ với $0 < j < m$. Giả sử một $a$ nào đó có cấp vô hạn. Khi đó các phần tử $a^k$, $k \geq 1$, đôi một khác nhau. Vậy các kiểu $\operatorname{tp}(a, a^k) \in S_2$ đôi một khác nhau: kiểu $\operatorname{tp}(a, a^k)$ chứa $y = x^k$, còn $\operatorname{tp}(a, a^j)$ chứa $y \neq x^k$ với $j \neq k$. Đây là một mâu thuẫn. Vậy mỗi cấp đều hữu hạn, và cấp được xác định bởi một trong hữu hạn $1$-kiểu. Do đó các cấp bị chặn.
2. Cho $K$ là một trường vô hạn có lý thuyết là $\aleph_0$-phạm trù. Lập luận của phần 1 chỉ dùng phép nhân, nên áp dụng được cho các phần tử khác không của $K$. Các phần tử này có cấp hữu hạn, với một bội chung $e$. Khi đó mỗi phần tử khác không là một nghiệm của $x^e - 1$, và đa thức này có nhiều nhất $e$ nghiệm trong một trường. Điều này mâu thuẫn với việc $K$ vô hạn.
:::

::: solution exr:omty-integer-names
*Tính đầy đủ.* Gọi $T_m$ là lý thuyết với các hằng $c_{-m}, \dots, c_m$. Trong một mô hình đếm được, các hằng này cắt thứ tự thành $2m + 2$ khoảng mở, mỗi khoảng là một thứ tự trù mật đếm được không có điểm đầu mút. Theo @thm:dfn-cantor, hai mô hình đếm được đẳng cấu với nhau trên từng mảnh, nên $T_m$ đầy đủ theo @thm:mstr-vaught. Mỗi câu thuộc ngôn ngữ của một $T_m \subseteq T$ nào đó.

*Chín mô hình.* Cho $\mathfrak{M}$ đếm được, gọi $U$ là tập các phần tử nằm trên mọi $c_i$ và $D$ là tập các phần tử nằm dưới mọi $c_i$. Mỗi phần tử khác thuộc một $[c_i, c_{i+1})$ nào đó. Như trong @prop:omty-ehrenfeucht, $U$ rỗng, hoặc khác rỗng và không có phần tử nhỏ nhất, hoặc có một phần tử nhỏ nhất. Theo cùng cách, $D$ rỗng, hoặc khác rỗng và không có phần tử lớn nhất, hoặc có một phần tử lớn nhất. Trong mỗi trường hợp khác rỗng, phần của $U$ hoặc $D$ không kể điểm đầu mút là một thứ tự trù mật đếm được không có điểm đầu mút. Hai mô hình thuộc cùng một cặp trường hợp thì đẳng cấu với nhau trên từng mảnh, và một đẳng cấu bảo toàn cặp trường hợp.

Cả chín cặp đều xuất hiện. Với $i \geq 1$, đặt $c_i = i$, hoặc $c_i = 2 - 2^{-i}$ và bỏ đi điểm $2$, hoặc $c_i = 2 - 2^{-i}$. Với $i \geq 0$, đặt $c_{-i} = -i$, hoặc $c_{-i} = -2 + 2^{-i}$ và bỏ đi điểm $-2$, hoặc $c_{-i} = -2 + 2^{-i}$. Miền là $\mathbb{Q}$ trừ đi các điểm đã bỏ. Vì $c_0 \leq 0 < 1 \leq c_1$, các hằng tăng dần. Vậy $I(T, \aleph_0) = 9$.
:::

::: solution exr:omty-few-models
1. Nếu $T$ có một mô hình hữu hạn, thì mọi mô hình đều đẳng cấu với mô hình ấy, và mỗi kiểu được thực hiện trong mô hình ấy, nên mỗi $S_n(T)$ hữu hạn. Nếu không, từ mỗi lớp đẳng cấu của các mô hình đếm được, ta chọn một mô hình, và gọi các mô hình được chọn là $\mathfrak{M}_i$, $i \in I$, với $I$ đếm được. Một kiểu $p \in S_n(T)$ được thực hiện bởi một $a$ nào đó trong một mô hình nào đó. Theo @thm:mstr-downward, bộ $a$ nằm trong một cấu trúc con sơ cấp đếm được, và cấu trúc con này đẳng cấu với một $\mathfrak{M}_i$ nào đó. Vậy $S_n(T)$ là hợp của đếm được tập đếm được, đó là các tập gồm các kiểu được thực hiện trong các $\mathfrak{M}_i$. Hợp này đếm được theo @thm:crd-union-bound.
2. Lý thuyết $T$ nói rằng $S$ là một song ánh và $S^m(x) \neq x$ với mỗi $m \geq 1$. Trong một mô hình, đặt $u \sim v$ nếu $v = S^m(u)$ với một $m \in \mathbb{Z}$ nào đó. Với $u$ trong một lớp $C$, ánh xạ $m \mapsto S^m(u)$ là một song ánh từ $\mathbb{Z}$ lên $C$ biến $m \mapsto m + 1$ thành $S$, vì không có chu trình. Vậy một mô hình đếm được là hợp của $k$ bản sao, $1 \leq k \leq \aleph_0$. Các mô hình có cùng $k$ thì đẳng cấu với nhau, nên $I(T, \aleph_0) \leq \aleph_0$, và $T$ nhỏ theo phần 1.
3. Với $m < 0$, cho $S^m(x)$ có nghĩa là nghiệm $y$ của $S^{-m}(y) = x$. Theo @cor:omty-no-prime-many và @thm:omty-small, có một mô hình nguyên tố $\mathfrak{M}_{\mathrm{pr}}$ và một mô hình bão hòa đếm được. Cho $h \colon \mathfrak{M}_{\mathrm{pr}} \to \mathbb{Z}$ là một phép nhúng sơ cấp. Nếu $u, v$ nằm trong hai bản sao khác nhau, thì $h(v) = S^m(h(u))$ với một $m$ nào đó, và vì $h$ là sơ cấp ta sẽ có $v = S^m(u)$. Vậy $\mathfrak{M}_{\mathrm{pr}} \cong \mathbb{Z}$. Với mỗi $n$, tập các công thức nói rằng $x_1, \dots, x_n$ nằm trong các bản sao khác nhau, tức là $x_j \neq S^m(x_i)$ với $i < j$ và $m \in \mathbb{Z}$, là một kiểu bộ phận: các điểm nằm xa nhau trong $\mathbb{Z}$ thỏa mãn mỗi phần hữu hạn. Mô hình bão hòa thực hiện kiểu này theo bổ đề của Chương 7 về việc chuyển từ một biến sang nhiều biến. Vậy mô hình này có $\aleph_0$ bản sao.
:::

::: solution exr:omty-class-sizes
1. Trong một mô hình đếm được, mỗi lớp hữu hạn là lớp duy nhất có cỡ của nó, và các lớp khác là vô hạn. Gọi $k$ là số lớp vô hạn. Hai mô hình đếm được có cùng $k$ thì đẳng cấu với nhau: ghép các lớp hữu hạn có cỡ bằng nhau, ghép các lớp vô hạn, và chọn các song ánh giữa các lớp được ghép. Một đẳng cấu bảo toàn $k$.
2. Ta gọi một vị trí $(a, b)$ là tốt nếu $a_i \mapsto b_i$ bảo toàn $=$ và $E$, và với mỗi $i$, các lớp của $a_i$ và $b_i$ có cùng cỡ hoặc cả hai đều có ít nhất $m$ phần tử. Vị trí rỗng là tốt. Cho Spoiler chọn $c \in A$ ở một vị trí tốt có ít hơn $m$ thành phần; trường hợp $c \in B$ được xét theo cùng cách.

    - Nếu $c = a_l$, đáp $b_l$.
    - Nếu $c \in [a_i]$ là phần tử mới, đáp một phần tử mới $d \in [b_i]$. Phần tử này tồn tại: nếu hai lớp có cùng cỡ hữu hạn, thì ánh xạ ghép các phần tử đã chọn của chúng và $[a_i]$ còn phần tử $c$ chưa được chọn; nếu cả hai lớp đều lớn, thì có ít hơn $m$ phần tử đã được chọn.
    - Nếu lớp của $c$ có cỡ $s < m$ và không chứa $a_i$ nào, đáp một phần tử của lớp có cỡ $s$ trong $B$. Lớp này không chứa $b_l$ nào, vì nếu không thì $[a_l]$ sẽ có cỡ $s$ và là lớp của $c$.
    - Nếu lớp của $c$ có cỡ ít nhất $m$ và không chứa $a_i$ nào, đáp một phần tử của một lớp có cỡ ít nhất $m$ và không chứa $b_l$ nào. Có vô hạn lớp như vậy.

    Mỗi câu đáp giữ cho vị trí là tốt. Vậy Duplicator thắng trò chơi $m$ vòng. Theo phần 1 của @thm:dfn-ef, mọi $\mathfrak{M}_j$ có cùng các câu đúng. Mỗi mô hình của $T$ là vô hạn và có một cấu trúc con sơ cấp đếm được (@thm:mstr-downward). Theo phần 1, cấu trúc con này đẳng cấu với một $\mathfrak{M}_k$ nào đó, nên mô hình thỏa mãn các câu đúng trong $\mathfrak{M}_0$. Vậy $T$ đầy đủ, và $I(T, \aleph_0) = \aleph_0$ theo phần 1.
3. Cho $a$ là một bộ trong $\mathfrak{M}_0$, và cho $\theta(x)$ nêu các đẳng thức và các quan hệ $E$ của $a$ và nói rằng lớp của $x_i$ có đúng $\lvert [a_i] \rvert$ phần tử. Một nghiệm của $\theta$ trong $\mathfrak{M}_0$ nằm trong cùng các lớp hữu hạn như $a$, nên có một song ánh bên trong các lớp này biến $a$ thành nghiệm ấy. Song ánh này là một tự đẳng cấu. Vậy $\mathfrak{M}_0 \models \forall x \, (\theta \to \psi)$ với mỗi $\psi \in \operatorname{tp}(a)$, và câu này thuộc lý thuyết đầy đủ $T$. Do đó $\mathfrak{M}_0$ là nguyên tử, và là nguyên tố theo @thm:omty-prime-atomic. Lý thuyết $T$ nhỏ theo @exr:omty-few-models, nên mô hình bão hòa đếm được của $T$ tồn tại (@thm:omty-small). Với mỗi $n$, mô hình này thực hiện kiểu bộ phận của $n$ phần tử nằm trong các lớp khác nhau và không thuộc lớp nào có cỡ hữu hạn. Vậy mô hình này có $\aleph_0$ lớp vô hạn và là $\mathfrak{M}_{\aleph_0}$.
:::

::: solution exr:omty-real-field
1. Mỗi phần hữu hạn của $p_\infty$ được một số thực đủ lớn thỏa mãn, nên $p_\infty$ là một kiểu bộ phận. Mỗi số thực nằm dưới một số tự nhiên nào đó, nên $\mathbb{R}$ bỏ qua $p_\infty$. Vì $T$ đầy đủ và $\mathbb{R} \models T$, @prop:omty-isolated-realized cho thấy rằng $p_\infty$ không cô lập.
2. Nếu $b$ thực hiện $p_\infty$, thì $b > 0$, và $\varepsilon = 1/b$ có $\varepsilon > 0$ và $\bar{n} \varepsilon < 1$, vì $\bar{n} < b$. Ngược lại, nếu $\varepsilon > 0$ và $\bar{n} \varepsilon < 1$ với mọi $n \geq 1$, thì $1/\varepsilon > \bar{n}$ với mọi $n$.
3. Cho $K$ là một trường đóng thực $\aleph_0$-bão hòa. Vì $T$ đầy đủ, mỗi phần hữu hạn của $p_\infty$ có một nghiệm trong $K$, nên $p_\infty$ là một kiểu bộ phận trên $\emptyset$ trong $K$. Theo phần 2 của @lem:mtyp-one-variable, trường $K$ thực hiện kiểu này.
:::

::: solution exr:omty-singletons
1. Một mô hình của $T$ có ít nhất $\aleph_1$ phần tử, đó là các giá trị của các $c_\alpha$. Tất cả các tập $P_n$ gộp lại có nhiều nhất $\aleph_0$ phần tử. Vậy có một phần tử không thuộc $P_n$ nào, và phần tử này thực hiện $\Sigma$. Cho $\varphi(x)$ có một nghiệm $b$ trong một mô hình $\mathfrak{K}$ của $T$. Nếu $b \in P_m$, thì $\varphi$ không kéo theo $\neg P_m(x)$. Nếu không, chọn $N$ sao cho $P_N$ không xuất hiện trong $\varphi$, và đổi $P_N$ thành $\{b\}$. Kết quả là một mô hình của $T$ trong đó $\varphi(b)$ và $P_N(b)$ đúng. Vậy $\varphi$ không kéo theo $\neg P_N(x)$, và $\varphi$ không cô lập $\Sigma$.
2. Lý thuyết $T_0$ nói rằng mỗi $P_n$ có nhiều nhất một phần tử. Cấu trúc $\mathbb{N}$ với $P_n = \{n\}$ là một mô hình đếm được bỏ qua $\Sigma$. Mỗi mô hình của $T_0$ bỏ qua $\Sigma$ là hợp của các $P_n$, nên đếm được. Mô hình như vậy không thể chứa $\aleph_1$ giá trị khác nhau của các hằng.
:::

::: solution exr:omty-binary-space
1. Cho mẫu của $a$ có các lớp $C_1, \dots, C_k$, và gọi $b_l$ là giá trị chung trên $C_l$. Khi đó $\sum_i \lambda_i a_i = \sum_l \big( \sum_{i \in C_l} \lambda_i \big) b_l$. Vậy $\lambda \in W_a$ khi và chỉ khi vectơ gồm các tổng trên các lớp thuộc $W_b$. Do đó mẫu và $W_b$ xác định $W_a$, nên xác định $\operatorname{tp}(a)$ theo Mục 8.6. Nếu $e_i - e_j \in W_b$, thì $b_i = b_j$, và điều này sai.
2. Ta có $P(1) = 2$: cả hai không gian con của $\mathbb{F}_2$. Trong $\mathbb{F}_2^2$, vectơ $e_1 - e_2$ là $(1, 1)$, nên $P(2) = 3$: $\{0\}$, $\langle e_1 \rangle$ và $\langle e_2 \rangle$. Trong $\mathbb{F}_2^3$, các vectơ bị cấm là $110$, $101$ và $011$. Các không gian con tốt là $\{0\}$ và các đường thẳng của $100$, $010$, $001$ và $111$. Một mặt phẳng là hạt nhân của một $f \neq 0$ nào đó, và mặt phẳng ấy không chứa vectơ nào trong ba vectơ này chỉ khi $f$ bằng $1$ tại mỗi vectơ. Nhưng tổng của ba vectơ là $0$, còn $1 + 1 + 1 = 1$, nên không mặt phẳng nào là tốt. Do đó $P(3) = 5$. Các tổng là $2$, $2 + 3 = 5$ và $2 + 3 \cdot 3 + 5 = 16$. Số mọi không gian con của $\mathbb{F}_2^3$ là $1 + 7 + 7 + 1 = 16$, vì có $7$ đường thẳng và $7$ hạt nhân của các dạng tuyến tính khác không.
:::

::: solution exr:omty-between
1. Các song ánh đơn điệu bảo toàn $B$. Ngược lại, cho $f$ bảo toàn $B$. Với $x \neq y$, đặt $s(x, y) = +$ nếu $x < y$ và $f(x) < f(y)$ có cùng chân trị, và $s(x, y) = -$ nếu không. Nếu $x < y < z$, thì $f(y)$ nằm giữa $f(x)$ và $f(z)$, nên $s(x, y) = s(y, z) = s(x, z)$. Cho $x < y$ và $u < v$, và chọn $w$ nằm trên $y$ và $v$. Các bộ ba cho $s(x, y) = s(x, w)$, $s(u, v) = s(u, w)$, và $s(x, w) = s(u, w)$ theo bộ ba gồm $x$, $u$ và $w$ nếu $x \neq u$. Vậy $s$ không đổi, và $f$ tăng hoặc giảm.
2. Lý thuyết $T$ đầy đủ và có mô hình vô hạn. Các song ánh tăng là các tự đẳng cấu của $(\mathbb{Q}, B)$. Theo @thm:dfn-dlo-qe và nhận xét sau @thm:omty-ryll-nardzewski, hai bộ $n$ phần tử thuộc cùng một quỹ đạo của $\operatorname{Aut}(\mathbb{Q}, <)$ khi và chỉ khi chúng có cùng mẫu thứ tự. Có $F_n$ quỹ đạo như vậy. Các quỹ đạo của $\operatorname{Aut}(\mathbb{Q}, B)$ là hợp của các quỹ đạo này, nên có hữu hạn quỹ đạo, và phát biểu 5 của @thm:omty-ryll-nardzewski áp dụng được.
3. Đặt $\rho(x) = -x$. Mỗi song ánh giảm có dạng $\rho \circ g$ với $g$ tăng. Vậy quỹ đạo của $a$ dưới $\operatorname{Aut}(\mathbb{Q}, B)$ là $O \cup \rho(O)$, trong đó $O$ là quỹ đạo của $a$ dưới $\operatorname{Aut}(\mathbb{Q}, <)$, và $\rho(O)$ là quỹ đạo có mẫu đảo ngược. Một danh sách các lớp theo thứ tự $K_1 < \dots < K_l$ bằng danh sách đảo ngược của nó chỉ khi $K_1 = K_l$, tức là chỉ khi $l = 1$. Vậy một mẫu giữ nguyên và $F_n - 1$ mẫu còn lại chia thành các cặp. Ta được $1 + (F_n - 1)/2 = (F_n + 1)/2$ quỹ đạo, và theo nhận xét sau @thm:omty-ryll-nardzewski, số kiểu cũng bằng số này.
:::

::: solution exr:omty-scott
1. Cho $a, b$ là $0$-gần nhau. Một giá trị $0$ hoặc $1$ có giá trị tuyệt đối nhỏ hơn $2$, nên giá trị ấy như nhau ở cả hai phía. Mặt khác, $a_i = a_j$ có nghĩa là $\delta(a_i, a_j) = 0$, và $R(a_i, a_j)$ có nghĩa là $\delta(a_i, a_j) = 1$. Vậy ánh xạ bảo toàn $=$ và $R$.
2. Viết $\delta(a_j, c) = \delta(a_j, a_i) + \delta(a_i, c)$, trong đó $\infty$ cộng với một số bằng $\infty$. Nếu $\lvert \delta(a_i, c) \rvert < 2^{k+1}$ với một $i$ nào đó, đặt $c' = S^{\delta(a_i, c)}(b_i)$. Với mỗi $j$, hoặc $\delta(a_j, a_i) = \delta(b_j, b_i)$, và khi đó $\delta(a_j, c) = \delta(b_j, c')$; hoặc cả hai giá trị có giá trị tuyệt đối ít nhất là $2^{k+2}$, và khi đó cả hai giá trị mới có giá trị tuyệt đối ít nhất là $2^{k+2} - 2^{k+1} = 2^{k+1}$. Nếu không, $c$ ở xa mỗi $a_i$. Chọn $c' = S^N(b_1)$ với $N$ lớn hơn $2^{k+1}$ cộng với mọi $\lvert \delta(b_1, b_i) \rvert$ hữu hạn, hoặc chọn $c'$ bất kỳ nếu bộ là rỗng. Khi đó mọi giá trị mới ở cả hai phía có giá trị tuyệt đối ít nhất là $2^{k+1}$. Một điểm $c \in B$ được xét theo cùng cách.
3. Theo phần 1, phần 2 và quy nạp theo $k$, Duplicator thắng từ các bộ $k$-gần nhau khi còn $k$ vòng. Các bộ rỗng là $k$-gần nhau với mỗi $k$. Theo phần 1 của @thm:dfn-ef, hai mô hình bất kỳ thỏa mãn cùng các câu ở mỗi hạng. Vậy mọi mô hình của $T$, trong đó có $(\mathbb{Z}, R)$, có cùng một lý thuyết, và $T$ đầy đủ.
4. Theo dõi một cặp: các điểm $u_1, u_2$ của $\mathfrak{A}$ với $\delta = \infty$ và các điểm $v_1, v_2$ của $\mathfrak{B}$ với $\delta(v_1, v_2) = e$ hữu hạn, và ta có thể giả sử $e > 0$. Spoiler chọn $w = S^{\lfloor e/2 \rfloor}(v_1)$ trong $\mathfrak{B}$. Duplicator đáp một $w'$ nào đó trong $\mathfrak{A}$. Điểm này nằm trong một bản sao khác với bản sao của $u_1$ hoặc của $u_2$, nên ta có một cặp mới với $\delta = \infty$ ở phía $\mathfrak{A}$ và $\lvert \delta \rvert \leq \lceil e/2 \rceil$ ở phía $\mathfrak{B}$. Sau $m$ vòng, giá trị ở phía $\mathfrak{B}$ nhiều nhất là $\lceil \lvert d \rvert / 2^m \rceil \leq 1$. Khi đó ánh xạ không bảo toàn $=$ hoặc không bảo toàn $R$, nên Duplicator thua.
:::

::: solution exr:omty-prime-divisors
1. Một phần hữu hạn nhắc đến các số nguyên tố $p_1, \dots, p_s \in X$ và một số số nguyên tố nằm ngoài $X$. Tích $p_1 \cdots p_s$, hoặc $1$ nếu $s = 0$, thỏa mãn phần này trong $\mathfrak{N}$.
2. Mỗi $\Sigma_X$ được thực hiện trong một mô hình nào đó, và theo @thm:mstr-downward, trong một mô hình đếm được. Một phần tử $b$ chỉ thực hiện $\Sigma_X$ với $X$ là tập các số nguyên tố chia hết $b$. Vậy một mô hình đếm được thực hiện $\Sigma_X$ với đếm được $X$, và các mô hình đẳng cấu thực hiện cùng các $\Sigma_X$. Tập vô hạn các số nguyên tố có $2^{\aleph_0}$ tập con $X$, và mỗi $\Sigma_X$ được thực hiện trong một trong các mô hình được chọn từ các lớp. Nếu có đếm được lớp, thì tập mọi $X$ sẽ là hợp của đếm được tập đếm được. Điều này sai theo @thm:crd-union-bound. Vậy số $\kappa$ các lớp là vô hạn, và $2^{\aleph_0} \leq \kappa \cdot \aleph_0 = \kappa$ theo @thm:crd-hessenberg. Việc đếm các cấu trúc trên $\mathbb{N}$ cho $\kappa \leq 2^{\aleph_0}$.
3. Một mô hình đếm được khác $\mathfrak{N}$ là không chuẩn theo phần 3 của @prop:pa-standard-initial. Vậy thứ tự của mô hình ấy là $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ theo @thm:pa-order-type. Một đẳng cấu còn phải bảo toàn $+$ và $\cdot$, và thứ tự không xác định các phép toán này.
4. Số $n \geq 1$ thực hiện $\Sigma_X$ với $X$ là tập hữu hạn các ước nguyên tố của $n$, và số $0$ thực hiện $\Sigma_X$ với $X$ là tập mọi số nguyên tố. Vậy $\mathfrak{N}$ thực hiện $\Sigma_X$ khi và chỉ khi $X$ hữu hạn hoặc chứa mọi số nguyên tố. Trong các trường hợp này, công thức $x = \bar{n}$, với $n$ là tích các phần tử của $X$ hoặc $n = 0$, cô lập $\Sigma_X$. Với các $X$ khác, $\Sigma_X$ không cô lập theo @prop:omty-isolated-realized.
:::

::: solution exr:omty-exactly-n
*Tính đầy đủ.* Gọi $T_m$ là $T_r$ với các hằng $c_0 < \dots < c_m$ trong $U_1$. Trong một mô hình đếm được, các hằng cắt thứ tự thành $m + 2$ khoảng mở. Mỗi khoảng là một mô hình đếm được của $T_r$: khoảng này khác rỗng, không có điểm đầu mút, và mỗi màu là trù mật trong đó. Theo phần 1 của @exr:omty-colors, các khoảng của hai mô hình lần lượt đẳng cấu với nhau, kể cả các màu. Cùng với $c_i \mapsto c_i$, ta được một đẳng cấu, nên $T_m$ đầy đủ theo @thm:mstr-vaught. Mỗi câu nhắc đến hữu hạn hằng, nên $T$ đầy đủ. Các mô hình dưới đây cho thấy rằng $T$ có mô hình.

*Nhiều nhất $n$ mô hình.* Cho $\mathfrak{M}$ đếm được và gọi $U$ là tập các phần tử nằm trên mọi $c_i$. Đúng một trường hợp xảy ra: $U = \emptyset$; $U \neq \emptyset$ và không có phần tử nhỏ nhất; $U$ có một phần tử nhỏ nhất $s$, và $s \in U_j$ với một $j \leq r$. Ta được $2 + r = n$ trường hợp. Như trong chứng minh của @prop:omty-ehrenfeucht, các hằng cắt phần nằm ngoài $U$ thành một dãy khoảng, mỗi khoảng là một mô hình của $T_r$. Tập $U$ trong trường hợp thứ hai và tập $U \setminus \{s\}$ trong trường hợp thứ ba cũng vậy. Hai mô hình thuộc cùng một trường hợp thì đẳng cấu với nhau trên từng mảnh, với $s \mapsto s'$ có cùng màu. Một đẳng cấu bảo toàn các hằng, nên bảo toàn trường hợp và màu của $s$.

*Cả $n$ trường hợp đều xuất hiện.* Lấy mô hình trên $\mathbb{Q}$ trong phần 2 của @exr:omty-colors. Chọn $c_i \in U_1 \cap (i, i + 1)$ cho trường hợp thứ nhất. Chọn $c_i \in U_1$ tăng dần và có giới hạn $\sqrt{2}$ cho trường hợp thứ hai. Với màu $U_j$, chọn $s \in U_j$ và $c_i \in U_1 \cap (s - 2^{-i}, s - 2^{-i-1})$, nên cận trên nhỏ nhất của các $c_i$ là $s$. Vậy $I(T, \aleph_0) = n$. Với $n = 3$, có một màu, là toàn bộ thứ tự, và $T$ là lý thuyết của @prop:omty-ehrenfeucht.
:::

::: solution exr:omty-triangle-free
1. Có một đồ thị trên một điểm, và hai đồ thị trên hai điểm. Trên ba điểm, $8$ đồ thị trừ đi tam giác cho $7$. Trên bốn điểm có $2^6 = 64$ đồ thị, và có bốn tam giác có thể có. Mỗi tam giác nằm trong $2^3$ đồ thị, hai tam giác có chung một cạnh và cùng nằm trong $2$ đồ thị, còn ba hoặc bốn tam giác phủ mọi cạnh. Nguyên lý bù trừ cho $4 \cdot 8 - 6 \cdot 2 + 4 - 1 = 23$ đồ thị có tam giác, nên có $64 - 23 = 41$ đồ thị không có tam giác.
2. Lời gọi `CountTypes(n, TriangleFree)` cho $1, 3, 14, 98, 1004, 14967$ với $n = 1, \dots, 6$, và kiểm thử `TestTriangleFree` kiểm tra các giá trị này. Tính tay: $1$; $1 + 2 = 3$; $1 + 3 \cdot 2 + 7 = 14$; $1 + 7 \cdot 2 + 6 \cdot 7 + 41 = 98$. Với các giả thiết đã nêu, mỗi $S_n(T)$ hữu hạn, và $T$ đầy đủ, có mô hình vô hạn. Vậy $T$ là $\aleph_0$-phạm trù theo @thm:omty-ryll-nardzewski.
:::
