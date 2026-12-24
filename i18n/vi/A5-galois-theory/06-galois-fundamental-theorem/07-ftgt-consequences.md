---
title: Những hệ quả đầu tiên
source: content/A5-galois-theory/06-galois-fundamental-theorem/07-ftgt-consequences.md
source_hash: "d0f93be6"
translator: agent
reviewed_by: ""
---

Định lý cơ bản biến các câu hỏi về trường thành các câu hỏi về nhóm hữu hạn. Mục này dùng nó ba lần. Mục chứng minh định lý cơ bản của đại số từ định lý Sylow. Mục hoàn tất tiêu chuẩn cho các số dựng được mà Chương 3 còn để ngỏ ở @sec:rcc-converse. Và mục tính nhóm Galois của một trường được tạo từ hai trường nhỏ hơn.

## Định lý cơ bản của đại số

S23 đã phát biểu rằng mọi đa thức phức khác hằng đều có một nghiệm phức (@thm:fta-fundamental). Sau đây là một chứng minh chỉ dùng hai sự kiện từ giải tích, và đưa tất cả phần còn lại vào nhóm.

1. Một đa thức thực bậc lẻ có một nghiệm thực. Với $\lvert x\rvert$ lớn, dấu của nó là dấu của hạng tử cao nhất, nên nó nhận cả hai dấu, và định lý giá trị trung gian (N1, @thm:intermediate-value) cho một nghiệm.
2. Mọi số phức đều có một căn bậc hai phức: $re^{i\varphi}$ có căn bậc hai $\sqrt r\,e^{i\varphi/2}$.

Từ sự kiện thứ nhất, $\mathbb{R}$ không có mở rộng bậc lẻ $m > 1$ nào. Một mở rộng $E$ như vậy là $\mathbb{R}(\alpha)$ với một $\alpha$ nào đó, theo định lý phần tử nguyên thủy (@thm:sepn-primitive-element). Đa thức tối tiểu của $\alpha$ bất khả quy và có bậc lẻ $m$. Theo sự kiện thứ nhất, nó có một nghiệm thực, nên $m = 1$. Từ sự kiện thứ hai, $\mathbb{C}$ không có mở rộng bậc 2 nào. Một mở rộng như vậy sẽ là $\mathbb{C}(\sqrt d)$ với $d \in \mathbb{C}$, theo nhận xét trước @thm:rcc-tower, và $d$ đã có một căn bậc hai trong $\mathbb{C}$.

::: theorem thm:ftgt-fta (Định lý cơ bản của đại số)
Mọi đa thức khác hằng $f \in \mathbb{C}[x]$ đều có một nghiệm trong $\mathbb{C}$.
:::

::: proof
Cho $E$ là một trường phân rã của $f$ trên $\mathbb{C}$. Chỉ cần chứng minh rằng mọi mở rộng hữu hạn $E$ của $\mathbb{C}$ chính là $\mathbb{C}$.

Theo công thức tháp, $E/\mathbb{R}$ hữu hạn, và nó tách được vì đặc số bằng 0. Cho $L$ là một bao đóng chuẩn tắc của $E/\mathbb{R}$ (@def:sepn-normal-closure). Khi đó $L/\mathbb{R}$ là Galois, như đã chỉ ra ở cuối @sec:ftgt-galois, và $\mathbb{R} \subset \mathbb{C} \subseteq E \subseteq L$. Cho $G = \operatorname{Gal}(L/\mathbb{R})$ và viết $\lvert G\rvert = 2^km$ với $m$ lẻ.

Theo định lý Sylow thứ nhất (A3, @thm:syl-first), $G$ có một nhóm con $P$ cấp $2^k$. Theo @thm:ftgt-fundamental, trường cố định $L^P$ của nó có bậc $[G : P] = m$ trên $\mathbb{R}$. Bậc này lẻ, nên $m = 1$, và $G$ là một 2-nhóm.

Bây giờ cho $H = \operatorname{Gal}(L/\mathbb{C})$, một nhóm con của $G$ có cấp $2^{k-1}$, vì $[\mathbb{C} : \mathbb{R}] = 2$. Giả sử $k \geq 2$. Theo @prop:jh-p-group-series, $H$ có một nhóm con $H_1$ chỉ số 2. Trường cố định $L^{H_1}$ của nó có bậc $[H : H_1] = 2$ trên $\mathbb{C}$, điều này không thể xảy ra. Vậy $k = 1$ và $L = \mathbb{C}$. Vì $E \subseteq L$ nên $E = \mathbb{C}$.
:::

::: lean thm:ftgt-fta
:::

@fig:ftgt-fta vẽ hai nửa của chứng minh. Giải tích chỉ xuất hiện trong hai sự kiện. Định lý Sylow đẩy phần lẻ của bậc xuống $\mathbb{R}$, nơi nó phải biến mất, và 2-nhóm còn lại sẽ cần một mở rộng bậc hai của $\mathbb{C}$.

::: figure fig:ftgt-fta {fig=a5-ftgt-fta width=0.7}
Chứng minh của @thm:ftgt-fta dưới dạng hai tháp trên $\mathbb{R}$ bên trong một mở rộng Galois $L$ với $\lvert\operatorname{Gal}(L/\mathbb{R})\rvert = 2^km$, $m$ lẻ. Phải: trường cố định $L^P$ của một 2-nhóm con Sylow có bậc lẻ $m$ trên $\mathbb{R}$, nên $m = 1$. Trái: một trường $E'$ bậc 2 trên $\mathbb{C}$ sẽ đến từ một nhóm con chỉ số 2, và nó không thể tồn tại, nên $L = \mathbb{C}$.
:::

## Các số dựng được

@sec:rcc-converse đã phát biểu không chứng minh rằng một số là dựng được đúng khi trường phân rã của đa thức tối tiểu của nó có bậc là một lũy thừa của 2. Định lý cơ bản cho chứng minh.

::: theorem thm:ftgt-constructible-2group (Các số dựng được và các 2-nhóm) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Cho $z \in \mathbb{C}$ đại số trên $\mathbb{Q}$, và cho $L \subset \mathbb{C}$ là trường phân rã trên $\mathbb{Q}$ của đa thức tối tiểu của nó. Khi đó $z$ dựng được đúng khi $[L : \mathbb{Q}]$ là một lũy thừa của 2, tức là khi $\operatorname{Gal}(L/\mathbb{Q})$ là một 2-nhóm.
:::

::: proof
Giả sử $[L : \mathbb{Q}] = 2^k$, và cho $G = \operatorname{Gal}(L/\mathbb{Q})$. Vì $L/\mathbb{Q}$ là Galois nên $\lvert G\rvert = 2^k$. Theo @prop:jh-p-group-series, có các nhóm con $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_k = \{1\}$ với $\lvert G_i\rvert = 2^{k-i}$. Cho $K_i = L^{G_i}$. Theo @thm:ftgt-fundamental, $\mathbb{Q} = K_0 \subset K_1 \subset \dots \subset K_k = L$ và $[L : K_i] = 2^{k-i}$, nên mỗi bước có bậc 2. Đây là một tháp các mở rộng bậc hai với $z \in L$ ở đỉnh, nên $z$ dựng được theo @thm:rcc-tower.

Ngược lại, cho $z$ dựng được. Theo @thm:rcc-tower, có một tháp $\mathbb{Q} = K_0 \subset \dots \subset K_n$ trong $\mathbb{C}$ với $z \in K_n$ và $K_i = K_{i-1}(\alpha_i)$, trong đó $\alpha_i^2 = d_i \in K_{i-1}$. Cho $M \subset \mathbb{C}$ là trường phân rã trên $\mathbb{Q}$ của tích các đa thức phân biệt trong số $m_{\alpha_1}, \dots, m_{\alpha_n}$. Nó là Galois trên $\mathbb{Q}$; cho $G = \operatorname{Gal}(M/\mathbb{Q})$. Theo @prop:ftgt-orbit-minpoly, các nghiệm của $m_{\alpha_i}$ là các $\sigma(\alpha_i)$ với $\sigma \in G$, nên các phần tử này sinh ra $M$.

Cho $F_i = \mathbb{Q}(\sigma(\alpha_j) : \sigma \in G, \ j \leq i)$, sao cho $F_0 = \mathbb{Q}$ và $F_n = M$. Phần tử $d_i$ là một đa thức theo $\alpha_1, \dots, \alpha_{i-1}$ với hệ số hữu tỉ. Vậy $\sigma(d_i)$ là cùng đa thức đó theo $\sigma(\alpha_1), \dots, \sigma(\alpha_{i-1})$, và nó nằm trong $F_{i-1}$. Mỗi $\sigma(\alpha_i)$ là một căn bậc hai của $\sigma(d_i)$. Vậy $F_i$ có được từ $F_{i-1}$ bằng cách ghép thêm lần lượt từng căn bậc hai, và mỗi bước có bậc 1 hoặc 2. Do đó $[M : \mathbb{Q}]$ là một lũy thừa của 2.

Trường $M$ chuẩn tắc trên $\mathbb{Q}$ và chứa $z \in K_n$, nên nó chứa mọi nghiệm của đa thức tối tiểu của $z$, và $L \subseteq M$. Theo công thức tháp, $[L : \mathbb{Q}]$ chia hết $[M : \mathbb{Q}]$, nên nó là một lũy thừa của 2.
:::

Định lý giải quyết điều mà bậc không giải quyết được. Một nghiệm của $x^4 - x - 1$ có bậc 4. Chương 10 chỉ ra rằng trường phân rã của nó có nhóm $S_4$, cấp 24, nên nghiệm đó không dựng được. Ở phía bên kia, một nghiệm của $x^4 - 4x^2 + 2$ là $\sqrt{2 + \sqrt 2} = 2\cos(\pi/8)$. Trường phân rã $\mathbb{Q}(\sqrt{2 + \sqrt 2})$ của nó có bậc 4, và định lý phù hợp với phép dựng bằng hai căn bậc hai.

## Các trường hợp thành

Khi ghép hai mở rộng Galois với nhau, các nhóm của chúng kết hợp lại. Mệnh đề tiếp theo là công cụ cho việc này, và Chương 7 và 8 dùng nó thường xuyên.

::: proposition prop:ftgt-compositum (Nhóm Galois của các trường hợp thành) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K \subseteq L$ và $K \subseteq F$ là các trường nằm trong một trường chung, với $L/K$ là Galois hữu hạn.

1. $LF/F$ là Galois, và phép thu hẹp $\sigma \mapsto \sigma|_L$ là một đẳng cấu $\operatorname{Gal}(LF/F) \to \operatorname{Gal}(L/L \cap F)$. Đặc biệt, $[LF : F] = [L : L \cap F]$.
2. Nếu $F/K$ cũng là Galois hữu hạn thì $LF/K$ là Galois, và $\sigma \mapsto (\sigma|_L, \sigma|_F)$ là một đồng cấu đơn ánh $\operatorname{Gal}(LF/K) \to \operatorname{Gal}(L/K) \times \operatorname{Gal}(F/K)$. Nó là toàn ánh đúng khi $L \cap F = K$.
:::

::: proof
1. Theo @thm:ftgt-galois-equiv, $L$ là trường phân rã trên $K$ của một đa thức tách được $f \in K[x]$. Khi đó $LF$ được sinh trên $F$ bởi các nghiệm của $f$, nên nó là trường phân rã của $f$ trên $F$, và $LF/F$ là Galois. Mỗi $\sigma \in \operatorname{Gal}(LF/F)$ giữ cố định $K$ và hoán vị các nghiệm của $f$, là các phần tử sinh ra $L$, nên $\sigma(L) = L$ và $\sigma|_L \in \operatorname{Gal}(L/K)$. Phép thu hẹp là một đồng cấu. Nếu $\sigma|_L = 1$ thì $\sigma$ giữ cố định $L$ và $F$, do đó giữ cố định $LF$, nên $\sigma = 1$.

Cho $H$ là ảnh. Ta chứng minh $L^H = L \cap F$. Mọi phần tử của $F$ đều được mọi $\sigma$ giữ cố định, nên $L \cap F \subseteq L^H$. Ngược lại, nếu $a \in L$ được $H$ giữ cố định thì $\sigma(a) = \sigma|_L(a) = a$ với mọi $\sigma \in \operatorname{Gal}(LF/F)$. Theo điều kiện (d) của @thm:ftgt-galois-equiv cho $LF/F$, $a \in F$. Vậy $L^H = L \cap F$, và theo @thm:ftgt-fundamental, $H = \operatorname{Gal}(L/L \cap F)$. Các đẳng thức về bậc suy ra từ điều kiện (c).

2. Cho $L$ và $F$ là các trường phân rã trên $K$ của các đa thức tách được $f$ và $g$. Khi đó $LF$ là trường phân rã của tích các nhân tử bất khả quy phân biệt của $fg$, một đa thức tách được. Vậy $LF/K$ là Galois. Như trong phần 1, mỗi $\sigma \in \operatorname{Gal}(LF/K)$ biến $L$ thành $L$ và $F$ thành $F$. Vậy ánh xạ được xác định, và nó là một đồng cấu. Một phần tử trong hạt nhân của nó giữ cố định $L$ và $F$, nên nó là phần tử đơn vị. Theo phần 1 và công thức tháp,
$$ [LF : K] = [LF : F][F : K] = [L : L \cap F][F : K] . $$
Ánh xạ là toàn ánh đúng khi $[LF : K] = [L : K][F : K]$, tức là khi $[L : L \cap F] = [L : K]$, tức là khi $L \cap F = K$.
:::

::: example ex:ftgt-compositum (Hai trường hợp thành)
1. Cho $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$ và $F = \mathbb{Q}(\sqrt 5)$. Theo @prop:ftgt-v4, các trường con bậc hai của $L$ là $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$ và $\mathbb{Q}(\sqrt 6)$, và không trường nào là $\mathbb{Q}(\sqrt 5)$. Vậy $L \cap F = \mathbb{Q}$, và theo phần 2, $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5)/\mathbb{Q}) \cong V_4 \times \mathbb{Z}/2$, có cấp 8.
2. Cho $L = \mathbb{Q}(\omega)$ và $F = \mathbb{Q}(\sqrt[3]{2})$. Các bậc 2 và 3 của chúng nguyên tố cùng nhau, nên $L \cap F = \mathbb{Q}$ theo công thức tháp. Theo phần 1, $\operatorname{Gal}(\mathbb{Q}(\sqrt[3]{2}, \omega)/\mathbb{Q}(\sqrt[3]{2})) \cong \operatorname{Gal}(\mathbb{Q}(\omega)/\mathbb{Q})$, có cấp 2. Ở đây $F$ không Galois trên $\mathbb{Q}$, và phần 1 không cần điều đó.
:::

::: pitfall pit:ftgt-compositum-not-product (Tích trực tiếp cần giao tầm thường)
$\mathbb{Q}(\sqrt 2)$ và $\mathbb{Q}(\sqrt 2, \sqrt 3)$ là Galois trên $\mathbb{Q}$, với các nhóm cấp 2 và 4. Trường hợp thành của chúng là $\mathbb{Q}(\sqrt 2, \sqrt 3)$, có bậc 4, không phải 8. Giao của chúng là $\mathbb{Q}(\sqrt 2)$, không phải $\mathbb{Q}$, và ánh xạ của phần 2 không là toàn ánh.
:::

::: check chk:ftgt-consequences
1. Trong chứng minh của @thm:ftgt-fta, vì sao bậc $[L^P : \mathbb{R}]$ là lẻ?
2. $2\cos(2\pi/7)$ có dựng được không? Hãy dùng bậc của $\mathbb{Q}(\zeta_7)$ và @thm:ftgt-constructible-2group.
3. Tìm $[\mathbb{Q}(\sqrt 2, i) : \mathbb{Q}(i)]$ theo phần 1 của @prop:ftgt-compositum.
:::
