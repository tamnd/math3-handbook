---
title: "Những hệ quả đầu tiên"
source: content/N15-several-complex-variables/06-levi-problem/04-lvpb-consequences.md
source_hash: "4064917d"
translator: agent
reviewed_by: ""
---

Tính giả lồi dễ xử lý: Mục 4.5 có một danh sách các phép toán giữ tính chất này. Theo @thm:lvpb-levi, bây giờ danh sách đó cũng đúng cho các miền chỉnh hình. Một số điều trong danh sách đã được biết từ Mục 3.6. Hai điều trong mục này thì chưa, và cả hai đều khó chứng minh nếu ta chỉ dùng các hàm chỉnh hình.

## Một tính chất của biên

::: corollary cor:lvpb-local (Miền chỉnh hình là một khái niệm địa phương) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subsetneq \mathbb{C}^n$ là tập mở. Giả sử mỗi $p \in \partial\Omega$ có một lân cận mở $U$ sao cho $\Omega \cap U$ là một miền chỉnh hình. Khi đó $\Omega$ là một miền chỉnh hình.
:::

::: proof
Theo @thm:plsh-holomorphy, mỗi tập $\Omega \cap U$ giả lồi. Theo phần 2 của @cor:plsh-local, $\Omega$ giả lồi. Dùng @thm:lvpb-levi.
:::

Với mỗi $p$, giả thiết cho ta một hàm trên $\Omega \cap U$ dừng lại tại $p$. Kết luận nói về các hàm trên toàn bộ $\Omega$. Vậy đây chính là bước đi từ hàm địa phương đến hàm toàn cục mà ta còn thiếu trong Mục 6.1, và bước này đúng cả tại các điểm yếu. Điều ngược lại cũng đúng: nếu $\Omega$ là một miền chỉnh hình thì $\Omega \cap B$ cũng vậy với mỗi hình cầu $B$, theo phần 2 của @prop:dhol-operations.

## Hợp tăng

::: corollary cor:lvpb-union (Behnke và Stein) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ là các miền chỉnh hình trong $\mathbb{C}^n$. Khi đó $\bigcup_k \Omega_k$ là một miền chỉnh hình.
:::

::: proof
Các tập $\Omega_k$ giả lồi theo @thm:plsh-holomorphy. Theo phần 3 của @prop:plsh-operations, hợp của chúng giả lồi. Bây giờ dùng @thm:lvpb-levi.
:::

Đây là **định lý Behnke-Stein về hợp tăng**. Trong Mục 4.5, bước qua giới hạn chỉ là một dòng: các hàm $-\log d_{\Omega_k}$ giảm tới $-\log d_\Omega$, và giới hạn giảm của các hàm đa điều hòa dưới là đa điều hòa dưới. Ta hãy xem vì sao các định nghĩa của Chương 3 không cho ta một dòng như vậy.

Đặt $\Omega = \bigcup_k \Omega_k$. Ta biết những hàm trên $\Omega_k$ dừng lại ở biên của $\Omega_k$, nhưng nói chung các hàm này không thác triển được lên $\Omega_{k+1}$. Vậy đó không phải là các hàm trên $\Omega$. Ta cũng có thể thử dùng các bao. Một tập compact $K \subset \Omega$ là tập con của $\Omega_k$ với $k \ge k_0$, và mỗi bao $\hat K_{\Omega_k}$ compact. Miền lớn hơn có ít hàm chỉnh hình hơn sau khi hạn chế, nên
$$ \hat K_{\Omega_k} \subseteq \hat K_{\Omega_{k+1}} \subseteq \cdots . $$ {#eq:lvpb-growing}
Các bao lớn dần theo $k$. Trong Chương 3 không có gì ngăn các bao này đi đến biên của $\Omega$ khi qua giới hạn. Còn các số $-\log d_{\Omega_k}(z)$ thay đổi theo hướng có lợi.

::: example ex:lvpb-union (Một hợp có công thức tường minh)
Với $k \ge 1$, đặt
$$ \Omega_k = \Bigl\{ (z, w) \in \mathbb{C}^2 : \lvert w \rvert^2 \bigl( \lvert z \rvert^2 + \tfrac1k \bigr) < 1 \Bigr\} , \qquad \Omega = \{ (z, w) \in \mathbb{C}^2 : \lvert zw \rvert < 1 \} . $$ {#eq:lvpb-union}
Các tập này tăng, và hợp của chúng là $\Omega$: nếu $\lvert zw \rvert < 1$ thì bất đẳng thức của $\Omega_k$ đúng với $k$ lớn. Mỗi $\Omega_k$ là miền $\lvert w \rvert < e^{-v_k(z)}$ với $v_k = \frac12 \log(\lvert z \rvert^2 + \frac1k)$. Đây là một miền chỉnh hình theo @thm:lvpb-levi và @prop:plsh-hartogs-domain, hoặc vì đây là nghịch ảnh của hình cầu $B_2$ qua ánh xạ $(z, w) \mapsto (zw, w/\sqrt k)$.

Khoảng cách từ $(0, 0.8)$ đến phần bù của $\Omega_k$ là $0.200$ với $k = 1$, xấp xỉ $0.769$ với $k = 4$ và $0.882$ với $k = 16$. Với $\Omega$, khoảng cách này xấp xỉ $0.917$. @fig:lvpb-union cho thấy các miền trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$, cùng với hàm $-\log d_{\Omega_k}$ trên một đoạn thẳng bắt đầu từ điểm này.
:::

::: figure fig:lvpb-union {fig=n15-lvpb-union width=0.95 panels=2}
Bên trái: các miền của @eq:lvpb-union với $k = 1, 4, 16$ và hợp của tất cả các miền, cùng với đoạn thẳng từ $(0, 0.8)$ đến $(1.1, 0.8)$. Bên phải: hàm $-\log d_{\Omega_k}$ tại các điểm của đoạn thẳng, với các giá trị $k$ đó và với $\Omega$. Các hàm giảm tới đường cong thấp nhất. Đường cong ứng với $k = 1$ dần tới $\infty$ tại $\lvert z \rvert = 0.75$, nơi đoạn thẳng ra khỏi $\Omega_1$.
:::

Chữ *tăng* là cần thiết. Hình Hartogs $H$ của @eq:dhol-figure là hợp của hai tập
$$ \{ \lvert z \rvert < a , \ \lvert w \rvert < 1 \} \qquad \text{và} \qquad \{ \lvert z \rvert < 1 , \ b < \lvert w \rvert < 1 \} . $$
Cả hai đều là tích của các miền phẳng, nên là miền chỉnh hình, nhưng $H$ thì không.

Có một trường hợp hữu ích theo chiều ngược lại: mỗi miền chỉnh hình $\Omega$ là hợp của các tập $\{ p < m \}$, $m \in \mathbb{N}$, với $p$ lấy từ @thm:plsh-exhaustion. Theo phần 5 của @prop:plsh-operations và @thm:lvpb-levi, đó là các miền chỉnh hình bị chặn, có bao đóng compact trong $\Omega$.

## Miền ống và các tiêu chuẩn khác

Đối với miền ống, ta không cần điều gì mới. @thm:plsh-tube nói rằng $T_\omega$ là miền chỉnh hình khi và chỉ khi tập mở liên thông $\omega$ lồi. Với $\omega$ lồi, ở đó ta chỉ dùng các hàm tuyến tính. Vậy trong lớp miền này, bài toán Levi đã được giải trước chương này. Đối với các miền Reinhardt đầy đủ cũng vậy, theo @thm:dhol-reinhardt. Miền Hartogs $\lvert w \rvert < e^{-v(z)}$ trên một tập mở $G$ trong mặt phẳng thì khác: ở đó $v$ là một hàm điều hòa dưới bất kỳ, và ta đã cần đến định lý.

Còn một tiêu chuẩn nữa, đến từ chính việc giải $\bar\partial u = f$. Nếu phương trình này có nghiệm trơn trên $\Omega \subseteq \mathbb{C}^2$ với mỗi dạng trơn, đóng $f$, thì $\Omega$ là một miền chỉnh hình. Đây là @prop:lvpb-converse. Ta chứng minh mệnh đề này trong Mục 6.6, vì chứng minh cần thác triển một hàm từ một đường thẳng phức.

::: check chk:lvpb-consequences
1. Cho $\Omega_1 \supseteq \Omega_2 \supseteq \cdots$ là các miền chỉnh hình. Phần trong của $\bigcap_k \Omega_k$ có là miền chỉnh hình không? Bạn có cần đến chương này để trả lời không?
2. Trong @cor:lvpb-local, thay “$\Omega \cap U$ là một miền chỉnh hình” bằng “có một hàm trong $\mathcal{O}(\Omega \cap U)$ không bị chặn ở gần $p$”. Hãy thử phát biểu mới với $\Omega = \Delta^2 \setminus \{ (0, 0) \}$ tại điểm $p = (0, 0)$.
3. Cho $K$ là đường tròn $\{ (e^{i\theta}, 0) \}$. Tìm bao của tập này trong mỗi $\Omega_k$ của @eq:lvpb-union. Bao này có phụ thuộc vào $k$ không?
:::
