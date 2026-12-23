---
title: Các miền đơn liên
source: content/N5-complex-analysis/10-riemann-mapping/06-rmt-simply-connected.md
source_hash: "4b600382"
translator: agent
reviewed_by: ""
---

Chương 3 định nghĩa miền đơn liên qua đồng luân: mọi đường cong đóng đều có thể co về một điểm (@def:cint-simply-connected). Những sách khác dùng các điều kiện khác: chỉ số vòng quấn, nguyên hàm, lôgarit. Định lý ánh xạ khép kín một vòng các phép kéo theo và cho thấy tất cả các điều kiện này trùng nhau.

::: theorem thm:rmt-simply-connected (Các miền đơn liên) {lean="none: rests on thm:rmt-riemann-mapping"}
Với một miền $U \subseteq \mathbb{C}$ các điều kiện sau là tương đương.

1. $U$ đơn liên: mọi đường cong đóng trong $U$ đều đồng luân không trong $U$.
2. $n(\gamma, b) = 0$ với mọi đường cong đóng trơn từng khúc $\gamma$ trong $U$ và mọi $b \notin U$.
3. Mọi hàm chỉnh hình trên $U$ đều có một nguyên hàm trên $U$.
4. Mọi hàm chỉnh hình trên $U$ không có không điểm đều có một lôgarit chỉnh hình.
5. Mọi hàm chỉnh hình trên $U$ không có không điểm đều có một căn bậc hai chỉnh hình.
6. $U = \mathbb{C}$, hoặc $U$ tương đương bảo giác với $\mathbb{D}$.
7. $U$ đồng phôi với $\mathbb{D}$.
:::

::: proof
1 kéo theo 2. Với $b \notin U$ hàm $\frac{1}{z - b}$ chỉnh hình trên $U$. Theo định lý Cauchy cho miền đơn liên (@thm:cint-simply-connected) tích phân của nó dọc theo $\gamma$ bằng $0$, nên $n(\gamma, b) = 0$.

2 kéo theo 3. Cho $f$ chỉnh hình trên $U$ và $\gamma$ là một đường cong đóng trơn từng khúc trong $U$. Theo 2, chu trình $\gamma$ thỏa mãn giả thiết của @thm:cif-general-formula, nên $\oint_\gamma f \, dz = 0$. Theo @thm:cint-primitive-exists $f$ có một nguyên hàm.

3 kéo theo 4. Cho $f$ không có không điểm. Khi đó $f'/f$ chỉnh hình, nên nó có một nguyên hàm $L$. Hàm $f e^{-L}$ có đạo hàm $(f' - f L') e^{-L} = 0$, nên nó là một hằng số $C \ne 0$ trên miền $U$. Chọn $c$ với $e^c = C$. Khi đó $e^{L + c} = f$.

4 kéo theo 5. Nếu $e^{L} = f$ thì $h = e^{L/2}$ thỏa mãn $h^2 = f$.

5 kéo theo 6. Giả sử $U \ne \mathbb{C}$. Chứng minh định lý ánh xạ Riemann trong @sec:rmt-proof chỉ dùng tính đơn liên để lấy căn bậc hai của các hàm không có không điểm, và 5 cung cấp các căn đó. Vậy $U$ tương đương bảo giác với $\mathbb{D}$.

6 kéo theo 7. Một ánh xạ bảo giác là một phép đồng phôi, và $z \mapsto \frac{z}{1 + |z|}$ là một phép đồng phôi từ $\mathbb{C}$ lên $\mathbb{D}$.

7 kéo theo 1. Cho $\Phi \colon U \to \mathbb{D}$ là một phép đồng phôi và $\gamma$ là một đường cong đóng trong $U$. Đường cong $\Phi \circ \gamma$ trong tập lồi $\mathbb{D}$ đồng luân không qua $H(s, t) = (1 - t) \, \Phi(\gamma(s))$. Khi đó $\Phi^{-1} \circ H$ là một phép đồng luân trong $U$ từ $\gamma$ tới đường cong hằng tại $\Phi^{-1}(0)$, như trong @def:cint-homotopy.
:::

Định lý có một đặc điểm đáng ngạc nhiên: các điều kiện giải tích 3, 4 và 5 kéo theo các điều kiện tôpô 1 và 7. Chứng minh đi qua định lý ánh xạ, và do đó qua định lý Montel. Có những chứng minh chỉ dùng tôpô, nhưng chúng dài hơn.

Điều kiện 2 cho một phép thử thực tế. Một miền không đơn liên ngay khi nó có một đường cong đóng quấn quanh một điểm nằm ngoài nó. Hình vành khăn $\{ 1 < |z| < 2 \}$ không thỏa mãn: đường tròn $|z| = 3/2$ quấn một lần quanh $0$. Vậy hình vành khăn không tương đương bảo giác với đĩa, và theo điều kiện 5 hàm $z$ không có căn bậc hai trên nó.

::: example ex:rmt-complement (Phần bù của các tập liên thông)
Cho $E \subseteq \mathbb{C}$ đóng và liên thông, với $E$ không bị chặn, và cho $U = \mathbb{C} \setminus E$ liên thông. Khi đó $U$ đơn liên. Thật vậy, cho $\gamma$ là một đường cong đóng trong $U$ và $b \in E$. Chỉ số $n(\gamma, \cdot)$ không đổi trên tập liên thông $E$, tập này nằm trong phần bù của vết của $\gamma$ (@thm:cint-index-integer). Vì $E$ không bị chặn, nó giao thành phần không bị chặn của phần bù đó, nơi chỉ số bằng $0$. Vậy $n(\gamma, b) = 0$, và điều kiện 2 thỏa mãn. Điều này bao gồm mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ và mặt phẳng bỏ đi một tia bất kỳ hay một đường cong không bị chặn bất kỳ không có vòng lặp.
:::

::: check chk:rmt-simply-connected
Miền nào sau đây là đơn liên: (a) $\mathbb{C} \setminus [0, 1]$; (b) $\mathbb{C} \setminus [0, \infty)$; (c) $\mathbb{D} \setminus [0, 1)$; (d) $\mathbb{D} \setminus \{ 0 \}$?
:::
