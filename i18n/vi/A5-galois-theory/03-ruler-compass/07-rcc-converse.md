---
title: Nơi phép đếm bậc dừng lại
source: content/A5-galois-theory/03-ruler-compass/07-rcc-converse.md
source_hash: "5eb60043"
translator: agent
reviewed_by: ""
---

@thm:rcc-wantzel cho một điều kiện cần: một số dựng được có bậc là một lũy thừa của 2. Mọi số bậc 1 hoặc 2 đều dựng được, theo công thức nghiệm. Bậc 4 là trường hợp đầu tiên mà điều kiện này không đủ.

## Một đa thức bậc bốn không có bước bậc hai

::: example ex:rcc-quartic (Một đa thức bậc bốn bất khả quy)
Cho $f = x^4 - x - 1$. Nó có một nghiệm thực $\alpha \approx 1.2207$, vì $f(1) = -1 < 0 < 13 = f(2)$. Ta chứng minh rằng $f$ bất khả quy trên $\mathbb{Q}$.

Một nghiệm hữu tỉ phải là $\pm 1$, và $f(1) = -1$, $f(-1) = 1$. Vậy $f$ không có nhân tử bậc 1. Theo bổ đề Gauss về đa thức (@thm:pring-gauss-lemma), một nhân tử bậc 2 sẽ cho một phân tích $f = (x^2 + ax + b)(x^2 - ax + c)$ với $a, b, c \in \mathbb{Z}$; hai hệ số của $x$ có tổng bằng 0, vì $f$ không có số hạng $x^3$. So sánh các hệ số còn lại,
$$ bc = -1, \qquad a(c - b) = -1, \qquad b + c - a^2 = 0 . $$
Từ $bc = -1$, $\{b, c\} = \{1, -1\}$ và $b + c = 0$. Khi đó $a^2 = 0$, và $a(c - b) = 0 \neq -1$. Vậy không có phân tích nào như vậy, và $f$ bất khả quy. Nghiệm $\alpha$ có bậc 4 trên $\mathbb{Q}$, một lũy thừa của 2.
:::

Thế nhưng $\alpha$ không dựng được. Lý do nằm ở các đối xứng của bốn nghiệm của $f$. Chương 6 gắn với $f$ nhóm Galois của nó, một nhóm các hoán vị của các nghiệm. Chương đó chứng minh rằng một số là dựng được đúng khi nhóm Galois của đa thức tối tiểu của nó có cấp là một lũy thừa của 2. Chương 10 tính được rằng nhóm Galois của $x^4 - x - 1$ là toàn bộ $S_4$, có cấp 24, từ biệt thức $-283$ của nó và một giải thức bậc ba. Vì 24 không phải là một lũy thừa của 2, $\alpha$ không dựng được.

::: remark rem:rcc-why-degree-fails (Vì sao bậc không thấy được điều này)
Giả sử $\alpha$ nằm trong một tháp $\mathbb{Q} = K_0 \subset \dots \subset K_n$. Công thức tháp cho $[\mathbb{Q}(\alpha) : \mathbb{Q}] \mid 2^n$, và không cho gì thêm. Tháp không nhất thiết đi qua $\mathbb{Q}(\alpha)$, và $\mathbb{Q}(\alpha)$ không nhất thiết chứa $K_1$. Một chứng minh rằng không có tháp nào phải xét mọi trường mà một tháp có thể đi qua. Đó là các trường con của trường phân rã của $f$, và định lý cơ bản của Chương 6 liệt kê chúng theo các nhóm con của nhóm Galois.
:::

## Tiêu chuẩn đầy đủ

Để tham khảo, đây là nơi lý thuyết kết thúc. Nó cần Chương 6 và 7.

1. Một số $z$ đại số trên $\mathbb{Q}$ là dựng được đúng khi trường phân rã của đa thức tối tiểu của nó có bậc trên $\mathbb{Q}$ là một lũy thừa của 2.
2. $n$-giác đều là dựng được đúng khi $n = 2^k p_1 \cdots p_r$ với các số nguyên tố Fermat phân biệt $p_i$, và điều này xảy ra đúng khi $\varphi(n)$ là một lũy thừa của 2.

Phần 1 kéo theo @thm:rcc-wantzel, vì bậc của $z$ chia hết bậc của trường phân rã. Với $\sqrt 2 + \sqrt 3$, trường phân rã là $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có bậc 4, và phần 1 khớp với @prop:rcc-field. Với $x^4 - x - 1$, trường phân rã có bậc 24.

::: pitfall pit:rcc-degree-four (Bậc 4 không phải là giấy thông hành)
“Bậc là 4, nên số đó dựng được” là một lỗi thường gặp. Bậc phải là một lũy thừa của 2, và bậc của trường phân rã cũng vậy. Với một đa thức bậc bốn, trường phân rã có thể có bậc 4, 8, 12 hoặc 24. Chỉ các bậc 4 và 8 cho phép một phép dựng.
:::

::: check chk:rcc-converse
1. Chứng minh rằng $x^4 - x - 1$ có đúng hai nghiệm thực.
2. Một nghiệm thực của $x^4 - 4x^2 + 2$ có dựng được không? (Giải nó như một phương trình bậc hai theo $x^2$.)
3. Mọi số bậc 2 trên $\mathbb{Q}$ có dựng được không? Bậc 8 thì sao?
:::
