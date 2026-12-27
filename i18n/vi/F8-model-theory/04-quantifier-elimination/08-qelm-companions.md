---
title: "Lý thuyết tốt nhất nằm trên một lý thuyết"
source: content/F8-model-theory/04-quantifier-elimination/08-qelm-companions.md
source_hash: "14647175"
translator: agent
reviewed_by: ""
---

Các thứ tự tuyến tính đóng tồn tại là các mô hình của $\operatorname{DLO}$. Vậy trong trường hợp này, tính chất “mọi nghiệm có thể có đều tồn tại” viết được bằng các tiên đề bậc nhất. Khi nào làm được như vậy, và ta được lợi gì?

## Bạn mô hình

::: definition def:qelm-model-companion (Bạn mô hình)
Cho $T$ là một $\mathcal{L}$-lý thuyết. Một **bạn mô hình** (model companion) của $T$ là một $\mathcal{L}$-lý thuyết $T^*$ đầy đủ theo mô hình và có hai tính chất. Mỗi mô hình của $T$ là một cấu trúc con của một mô hình của $T^*$. Mỗi mô hình của $T^*$ là một cấu trúc con của một mô hình của $T$.
:::

Theo @thm:cpct-universal-part, hai tính chất này nói rằng $T$ và $T^*$ có cùng các hệ quả phổ dụng, $T_\forall = T^*_\forall$. Vậy bạn mô hình không thêm phát biểu phổ dụng mới nào. Bạn mô hình thêm các nghiệm.

::: example ex:qelm-companions (Ba bạn mô hình)
1. Lý thuyết $T_\infty$ là một bạn mô hình của lý thuyết rỗng trong ngôn ngữ không có ký hiệu nào. Mỗi tập là tập con của một tập vô hạn.
2. Lý thuyết $\operatorname{DLO}$ là một bạn mô hình của lý thuyết các thứ tự tuyến tính. Một thứ tự tuyến tính $L$ nhúng được vào thứ tự trù mật $L \times \mathbb{Q}$, và $\operatorname{DLO}$ đầy đủ theo mô hình.
3. Lý thuyết $T_K$ là một bạn mô hình của lý thuyết tất cả các không gian vectơ trên $K$.

Chương 5 chỉ ra rằng lý thuyết các trường đóng đại số là bạn mô hình của lý thuyết các trường. Chương 6 chỉ ra điều tương tự cho các trường đóng thực và các trường có thứ tự.
:::

::: theorem thm:qelm-companion (Sự tồn tại và tính duy nhất của bạn mô hình)
Cho $T$ là một $\mathcal{L}$-lý thuyết.

1. Hai bạn mô hình của $T$ có cùng các mô hình.
2. Cho $T$ là một lý thuyết quy nạp. Nếu $T^*$ là một bạn mô hình của $T$, thì các mô hình của $T^*$ đúng là các mô hình đóng tồn tại của $T$.
3. Cho $T$ là một lý thuyết quy nạp. Nếu một tập $T^*$ các $\mathcal{L}$-câu có các mô hình đúng là các mô hình đóng tồn tại của $T$, thì $T^*$ là một bạn mô hình của $T$.
:::

::: proof
Trước hết ta chứng minh phần 2. Phần này dùng khẳng định sau.

(∗) *Cho $\mathfrak{M} \subseteq \mathfrak{N}$, cho $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$, và cho $\sigma$ là một câu $\forall\exists$ đúng trong $\mathfrak{N}$. Khi đó $\sigma$ đúng trong $\mathfrak{M}$.* Thật vậy, cho $\sigma$ là $\forall x \, \exists y \, \theta(x, y)$, và cho $a$ là một bộ trong $M$. Công thức tồn tại $\exists y \, \theta(a, y)$ đúng trong $\mathfrak{N}$, nên đúng trong $\mathfrak{M}$.

*Phần 2, các mô hình của $T^*$ là các mô hình đóng tồn tại của $T$.* Cho $\mathfrak{M} \models T^*$. Trước hết, ta lấy một mô hình bất kỳ $\mathfrak{N} \supseteq \mathfrak{M}$ của $T$ và chỉ ra rằng $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$. Có một mô hình $\mathfrak{M}' \supseteq \mathfrak{N}$ của $T^*$. Vì $T^*$ đầy đủ theo mô hình, $\mathfrak{M} \preccurlyeq \mathfrak{M}'$. Vậy $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$, theo @lem:qelm-ec-sandwich. Bây giờ, $T$ có các tiên đề dạng $\forall\exists$, và có ít nhất một mô hình $\mathfrak{N} \supseteq \mathfrak{M}$ của $T$. Theo (∗), các tiên đề này đúng trong $\mathfrak{M}$. Vậy $\mathfrak{M}$ là một mô hình của $T$, và là mô hình đóng tồn tại.

*Phần 2, chiều ngược lại.* Cho $\mathfrak{M}$ là một mô hình đóng tồn tại của $T$. Có một mô hình $\mathfrak{M}' \supseteq \mathfrak{M}$ của $T^*$. Theo nửa thứ nhất, $\mathfrak{M}'$ là một mô hình của $T$, nên $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{M}'$. Lý thuyết $T^*$ là quy nạp, vì đầy đủ theo mô hình: một xích các mô hình của lý thuyết này là một xích sơ cấp, nên hợp của xích là một mô hình, và ta áp dụng được @thm:cpct-chang-los-suszko (@exr:qelm-inductive). Theo (∗), các tiên đề dạng $\forall\exists$ của $T^*$ đúng trong $\mathfrak{M}$.

*Phần 1.* Cho $T^*$ là một bạn mô hình của $T$. Các mô hình của $T_\forall$ là các cấu trúc con của các mô hình của $T$, và đó cũng là các cấu trúc con của các mô hình của $T^*$. Vậy $T^*$ cũng là một bạn mô hình của $T_\forall$. Lý thuyết $T_\forall$ là phổ dụng, nên là quy nạp. Theo phần 2, các mô hình của $T^*$ là các mô hình đóng tồn tại của $T_\forall$. Lớp này chỉ phụ thuộc vào $T$.

*Phần 3.* Cho $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T^*$. Cả hai là mô hình của $T$, và $\mathfrak{M}$ là một mô hình đóng tồn tại của $T$. Vậy $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$, và $T^*$ đầy đủ theo mô hình, theo @thm:qelm-robinson-test. Mỗi mô hình của $T^*$ là một mô hình của $T$. Mỗi mô hình của $T$ là một cấu trúc con của một mô hình của $T^*$, theo @thm:qelm-existentially-closed.
:::

Vậy đối với một lý thuyết quy nạp, bạn mô hình tồn tại khi và chỉ khi lớp các mô hình đóng tồn tại của lý thuyết có một hệ tiên đề bậc nhất. Bạn mô hình không nhất thiết đầy đủ. Bạn mô hình của lý thuyết các trường không đầy đủ, vì đặc số là tùy ý.

## Các nhóm không có bạn mô hình

Đối với các trường, dễ nói khi nào một hệ phương trình giải được trong một trường lớn hơn: hệ ấy không được dẫn tới $1 = 0$. Đối với các nhóm, một điều kiện loại này có thể cần vô hạn công thức, và khi đó không có bạn mô hình.

::: theorem thm:qelm-groups (Lý thuyết các nhóm không có bạn mô hình)
Lý thuyết các nhóm trong ngôn ngữ $\{\cdot, {}^{-1}, 1\}$ không có bạn mô hình.
:::

::: proof
Gọi $\chi(x, y)$ là công thức $\forall z \, (zx = xz \to zy = yz)$. Công thức này nói rằng $y$ giao hoán với mọi phần tử giao hoán với $x$. Ta dùng hai khẳng định từ @exr:qelm-groups, và lời giải của bài tập ấy chứng minh cả hai.

1. Một nhóm đóng tồn tại $G$ có một mở rộng sơ cấp $G'$ với các phần tử $a \neq 1$ và $c$ sao cho $\chi(a, c)$ đúng và $c$ không phải là một lũy thừa của $a$.
2. Nếu $c$ không phải là một lũy thừa của $a \neq 1$ trong một nhóm $G'$, thì $G'$ là một nhóm con của một nhóm $H$ có một phần tử $t$ giao hoán với $a$ và không giao hoán với $c$.

Giả sử $T^*$ là một bạn mô hình. Lý thuyết các nhóm là quy nạp, nên có một mô hình đóng tồn tại $G$ theo @thm:qelm-existentially-closed, và $G$ là một mô hình của $T^*$ theo @thm:qelm-companion. Lấy $G' \succcurlyeq G$ cùng với $a$ và $c$ từ khẳng định 1. Khi đó $G'$ là một mô hình của $T^*$, vì thỏa mãn cùng các câu như $G$. Lấy $H \supseteq G'$ từ khẳng định 2, và một mô hình $K \supseteq H$ của $T^*$. Vì $T^*$ đầy đủ theo mô hình, $G' \preccurlyeq K$, nên $\chi(a, c)$ đúng trong $K$. Nhưng $t \in K$ giao hoán với $a$ và không giao hoán với $c$, mâu thuẫn.
:::

Khẳng định thứ nhất là nguyên nhân khiến bạn mô hình không tồn tại. Trong một nhóm đóng tồn tại với $a \neq 1$, công thức $\chi(a, c)$ đúng khi và chỉ khi $c$ là một lũy thừa của $a$, theo khẳng định thứ hai. Cụm từ “lũy thừa của $a$” nói về vô hạn số mũ, và tính compact thêm vào một phần tử không phải là lũy thừa nào của $a$.

::: check chk:qelm-companions

1. Tìm bạn mô hình của lý thuyết các thứ tự tuyến tính có phần tử đầu tiên, trong ngôn ngữ $\{<, c\}$ với một hằng $c$ cho phần tử này.
2. Cho $T$ là một lý thuyết đầy đủ theo mô hình. Bạn mô hình của $T$ là gì?
3. Lý thuyết $T_\infty$ có phải là một bạn mô hình của lý thuyết các tập có nhiều nhất $5$ phần tử không?
:::
