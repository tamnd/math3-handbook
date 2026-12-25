---
title: "Các phần tử khả nghịch với hữu hạn số nguyên tố ở mẫu số"
source: content/T2-algebraic-number-theory/07-unit-theorem/07-unth-s-units.md
source_hash: "1305d502"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}$, các phần tử khả nghịch duy nhất là $1$ và $-1$. Nếu ta cho phép số nguyên tố $2$ ở các mẫu số thì $2, \frac12, 4, \frac14, \dots$ cũng trở thành phần tử khả nghịch. Ta tìm các phần tử khả nghịch mới bằng nhóm lớp, và khi đó định lý về các phần tử khả nghịch lại đúng với một hạng lớn hơn.

## Nhóm các phần tử S-khả nghịch

Cho $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $\mathcal{O}_K$. Chương 6 định nghĩa vành $\mathcal{O}_{K,S}$ các [[s-integers|số S-nguyên]] (@def:fcls-s-integers): các phần tử $\alpha \in K$ với $\alpha = 0$ hoặc $v_{\mathfrak{p}}(\alpha) \geq 0$ với mọi iđêan nguyên tố $\mathfrak{p} \notin S$.

::: definition def:unth-s-unit (Phần tử S-khả nghịch)
Một **phần tử S-khả nghịch** của $K$ là một phần tử khả nghịch của vành $\mathcal{O}_{K,S}$. Đó là một phần tử $u \in K^{\times}$ với $v_{\mathfrak{p}}(u) = 0$ với mọi iđêan nguyên tố $\mathfrak{p} \notin S$. Nhóm các phần tử $S$-khả nghịch được viết là $\mathcal{O}_{K,S}^{\times}$.
:::

::: lean def:unth-s-unit
:::

Nói cách khác, iđêan $(u)$ là một tích các lũy thừa của các iđêan nguyên tố trong $S$, với các số mũ trong $\mathbb{Z}$. Với $K = \mathbb{Q}$ và $S = \{2, 3\}$, các phần tử $S$-khả nghịch là các số $\pm2^a3^b$. Với $S = \emptyset$, chúng là các phần tử khả nghịch của $K$.

::: theorem thm:unth-s-units (Định lý về các phần tử S-khả nghịch) {lean="none: Mathlib không có định lý về các phần tử S-khả nghịch, mà chứng minh mở rộng định lý Dirichlet về phần tử khả nghịch bằng các nguyên tố trong S"}
Cho $K$ là một trường số có ký số $(r_1, r_2)$ và $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $\mathcal{O}_K$. Khi đó
$$ \mathcal{O}_{K,S}^{\times} \cong \mu_K \times \mathbb{Z}^{r_1+r_2-1+\lvert S\rvert} . $$
:::

::: proof
Cho $S = \{\mathfrak{p}_1, \dots, \mathfrak{p}_s\}$. Ánh xạ
$$ v \colon \mathcal{O}_{K,S}^{\times} \to \mathbb{Z}^s, \qquad v(u) = (v_{\mathfrak{p}_1}(u), \dots, v_{\mathfrak{p}_s}(u)) $$
là một đồng cấu. Nếu $v(u) = 0$ thì mọi định giá của $u$ là $0$, nên $(u) = (1)$ và $u$ là một phần tử khả nghịch của $\mathcal{O}_K$. Vậy hạt nhân là $\mathcal{O}_K^{\times}$. Với ảnh, cho $h = h_K$ là số lớp (@def:fcls-class-number). Nó hữu hạn theo @thm:fcls-finite. Lớp của $\mathfrak{p}_i$ có cấp chia hết $h$, nên $\mathfrak{p}_i^h = (\pi_i)$ là iđêan chính. Do đó $\pi_i$ là một phần tử $S$-khả nghịch, và $v(\pi_i)$ là $h$ lần vectơ chuẩn thứ $i$. Vậy $h\mathbb{Z}^s \subseteq v(\mathcal{O}_{K,S}^{\times}) \subseteq \mathbb{Z}^s$. Theo A3, @thm:fab-subgroup-free, ảnh là tự do, và hạng của nó là $s$.

Chọn các phần tử $S$-khả nghịch $\eta_1, \dots, \eta_s$ có ảnh là một cơ sở của $v(\mathcal{O}_{K,S}^{\times})$. Với mỗi phần tử $S$-khả nghịch $u$, có các số nguyên duy nhất $l_i$ với $v(u) = \sum_il_iv(\eta_i)$. Khi đó $u\eta_1^{-l_1}\cdots\eta_s^{-l_s}$ nằm trong hạt nhân $\mathcal{O}_K^{\times}$. Vậy $\mathcal{O}_{K,S}^{\times} \cong \mathcal{O}_K^{\times} \times \mathbb{Z}^s$, và @thm:unth-dirichlet cho nhân tử thứ nhất.
:::

Chứng minh cho thấy cách tìm các phần tử sinh: một hệ phần tử khả nghịch cơ bản, và một phần tử $S$-khả nghịch cho mỗi vectơ của một cơ sở của ảnh. Ảnh là toàn bộ $\mathbb{Z}^s$ khi và chỉ khi mọi iđêan nguyên tố trong $S$ là iđêan chính.

::: example ex:unth-s-units (Hai nhóm các phần tử S-khả nghịch)
1. Cho $K = \mathbb{Q}(\sqrt2)$ và cho $S$ gồm $(\sqrt2)$ và hai iđêan nguyên tố $(3 + \sqrt2)$, $(3 - \sqrt2)$ trên $7$. Tất cả đều là iđêan chính. Vậy các phần tử $S$-khả nghịch là $\pm(1 + \sqrt2)^a(\sqrt2)^b(3 + \sqrt2)^c(3 - \sqrt2)^d$, và hạng là $4$.
2. Cho $K = \mathbb{Q}(\sqrt{-5})$ và $S = \{\mathfrak{p}_2\}$ với $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$. Hạng là $0 + 1$. Iđêan $\mathfrak{p}_2$ không phải iđêan chính, vì $x^2 + 5y^2 = 2$ không có nghiệm nguyên. Nhưng $\mathfrak{p}_2^2 = (2)$. Vậy ảnh là $2\mathbb{Z}$, và các phần tử $S$-khả nghịch là $\pm2^a$.
:::

Với $K = \mathbb{Q}$, ta có thể vẽ nhóm này, như trong @fig:unth-s-units. Vectơ $(\log\lvert u\rvert, v_2(u), v_3(u))$ được xác định bởi hai tọa độ cuối của nó. Vậy các phần tử $S$-khả nghịch dương với $S = \{2, 3\}$ là các điểm của $\mathbb{Z}^2$.

::: figure fig:unth-s-units {fig=t2-unth-s-units width=0.72}
Các phần tử $S$-khả nghịch dương $2^a3^b$ của $\mathbb{Q}$ với $S = \{2, 3\}$, vẽ thành các điểm $(a, b)$ của một dàn có hạng $2$. Trên đường thẳng $a\log2 + b\log3 = 0$, số $2^a3^b$ sẽ là $1$. Không có điểm nào ngoài gốc tọa độ nằm trên nó. Các điểm được đánh dấu $(3, 0)$ và $(0, 2)$ là $8$ và $9$, trên hai đường thẳng song song với đường thẳng đó và gần nhau.
:::

## Phương trình $x + y = 1$

Các điểm $8$ và $9$ của hình là các phần tử $S$-khả nghịch có hiệu $1$. Điều này xảy ra bao nhiêu lần? Ta chia $8 + 1 = 9$ cho $9$ và được một nghiệm của $x + y = 1$. Ta gọi **phương trình phần tử S-khả nghịch** là phương trình
$$ x + y = 1, \qquad x, y \in \mathcal{O}_{K,S}^{\times} . $$ {#eq:unth-s-unit-equation}
Nhiều câu hỏi dẫn tới nó, vì một tổng các phần tử khả nghịch bằng $0$ có thể được chia cho một trong các số hạng.

::: example ex:unth-two (Trường hợp $K = \mathbb{Q}$, $S = \{2\}$)
Cho $x = \pm2^a$ và $y = \pm2^b$ với $x + y = 1$. Nếu cả hai dương thì cả hai nhỏ hơn $1$. Vậy cả hai nhiều nhất là $\frac12$, và $x = y = \frac12$. Nếu một trong hai số âm, chẳng hạn $y$, thì $x = 1 + \lvert y\rvert$ và $2^a = 1 + 2^b$. Vậy $2^a > 1$ là một số nguyên chẵn, $2^b$ là lẻ, và $b = 0$, $a = 1$. Các nghiệm là
$$ (\tfrac12, \tfrac12), \quad (2, -1), \quad (-1, 2) . $$
:::

::: proposition prop:unth-two-three (Trường hợp $S = \{2, 3\}$) {lean="none: 21 nghiệm cho các nguyên tố 2 và 3 cần một phép xét trường hợp đầy đủ mà Mathlib không có"}
Phương trình $x + y = 1$ có đúng $21$ nghiệm $(x, y)$ là các phần tử $S$-khả nghịch của $\mathbb{Q}$ với $S = \{2, 3\}$. Chúng đến từ bốn đẳng thức
$$ 1 + 1 = 2, \qquad 1 + 2 = 3, \qquad 1 + 3 = 4, \qquad 1 + 8 = 9 $$
khi ta chia cho một trong các số hạng và đổi dấu.
:::

Chứng minh là @exr:unth-two-three. Sau khi bỏ các nhân tử chung, ta phải giải $2^a - 3^b = \pm1$, và việc này chỉ cần các đồng dư và một phép phân tích thành nhân tử. Chẳng hạn, $1 + 8 = 9$ cho sáu nghiệm $(\frac19, \frac89)$, $(\frac89, \frac19)$, $(9, -8)$, $(-8, 9)$, $(\frac98, -\frac18)$ và $(-\frac18, \frac98)$.

Với các trường và các tập $S$ lớn hơn, những lập luận sơ cấp như vậy không đủ. Nhưng tính hữu hạn là tổng quát.

::: theorem thm:unth-s-unit-equation (Tính hữu hạn, phát biểu mà không chứng minh) {lean="none: tính hữu hạn của các phương trình phần tử S-khả nghịch cần lý thuyết của Baker hoặc của Schmidt, mà Mathlib không có"}
Cho $K$ là một trường số và $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $\mathcal{O}_K$. Phương trình $x + y = 1$ chỉ có hữu hạn nghiệm là các phần tử $S$-khả nghịch của $K$.
:::

Công trình năm 1921 của Siegel cho trường hợp các phần tử khả nghịch của $K$ [@siegel1921a], và Mahler xử lý $K = \mathbb{Q}$ với $S$ bất kỳ vào năm 1933 [@mahler1933]. Trường hợp tổng quát suy ra từ một định lý của Parry năm 1950 [@parry1950], như phần mở đầu của [@evertsegyory2013] giải thích. Ta không dùng nó. Các chứng minh ban đầu không cho một cận cho độ lớn của các nghiệm, nên chúng không cho một phương pháp để tìm tất cả. Các chứng minh sau này thì có. Tập $S$ phải được cố định. Mỗi số hữu tỉ $x \neq 0, 1$ cho một nghiệm $x + (1 - x) = 1$ với một tập hữu hạn $S$ nào đó.

::: check chk:unth-s-units
1. Tìm hạng của nhóm các phần tử $S$-khả nghịch với $K = \mathbb{Q}(\sqrt[3]2)$ khi $S$ gồm mọi iđêan nguyên tố trên $2$ và $5$.
2. Cho $K = \mathbb{Q}(\sqrt{-5})$ và cho $S$ gồm hai iđêan nguyên tố trên $3$. Tìm các phần tử sinh của nhóm các phần tử $S$-khả nghịch.
3. Những nghiệm nào của $x + y = 1$ với $S = \{2, 3\}$ đến từ $1 + 1 = 2$ và $1 + 2 = 3$?
:::
