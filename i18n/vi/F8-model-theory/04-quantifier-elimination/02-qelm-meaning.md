---
title: "Khử lượng từ cho ta điều gì"
source: content/F8-model-theory/04-quantifier-elimination/02-qelm-meaning.md
source_hash: "193c062a"
translator: agent
reviewed_by: ""
---

Trong một phép khử, mọi lượng từ đều bị loại bỏ, và ta kiểm tra được phần còn lại ngay trong cấu trúc nhỏ nhất chứa các tham số. Mục này rút ra ba hệ quả: các phép nhúng trở thành sơ cấp, các lý thuyết trở thành đầy đủ, và các câu trở thành quyết định được. Sau đó mục này chỉ ra rằng mọi lý thuyết đều có tính chất khử lượng từ nếu ta thay đổi ngôn ngữ.

## Nhắc lại

Một lý thuyết $T$ có tính chất khử lượng từ nếu mỗi công thức $\varphi(x_1, \dots, x_n)$ tương đương modulo $T$ với một công thức $\theta(x_1, \dots, x_n)$ không có lượng từ (@def:dfn-quantifier-elimination). “Tương đương modulo $T$” có nghĩa là $T \models \forall x \, (\varphi \leftrightarrow \theta)$. Khi một công thức không chứa lượng từ nào, ta gọi công thức ấy là *không có lượng từ*. Các công thức nguyên tử và phủ định của chúng là các *literal*. Chỉ cần khử một lượng từ khỏi các công thức $\exists x \, \psi$ trong đó $\psi$ là một hội các literal (@lem:dfn-qe-one). Phần còn lại là quy nạp.

::: example ex:qelm-between (Giữa hai nghiệm)
Những $x$ nào trong một thứ tự trù mật không có điểm đầu mút nằm hẳn giữa hai nghiệm của điều kiện $a < y < b$? Công thức là
$$ \exists y \, \exists z \, (a < y \wedge y < b \wedge a < z \wedge z < b \wedge y < x \wedge x < z) . $$
Trước hết ta khử $z$. Phần tử này phải nằm trên $a$ và $x$ và nằm dưới $b$. Trong một thứ tự trù mật, một $z$ như vậy tồn tại khi và chỉ khi $a < b$ và $x < b$. Công thức trở thành $a < b \wedge x < b \wedge \exists y \, (a < y \wedge y < b \wedge y < x)$. Bước thứ hai tương tự: một $y$ như vậy tồn tại khi và chỉ khi $a < b$ và $a < x$. Kết quả là $a < b \wedge x < b \wedge a < x$, hay ngắn hơn là $a < x \wedge x < b$. Vậy các điểm nằm giữa hai nghiệm chính là các nghiệm.

Trong $(\mathbb{Z}, <)$, điều này sai. Với $a = 0$ và $b = 3$, các nghiệm là $1$ và $2$, và không số nguyên nào nằm hẳn giữa hai nghiệm này. Phép khử đã dùng tính trù mật của thứ tự, và dùng hai lần.
:::

## Các phép nhúng và các lý thuyết đầy đủ

::: proposition prop:qelm-elementary (Các mô hình con là sơ cấp)
Cho $T$ là một lý thuyết có tính chất khử lượng từ, và cho $\mathfrak{M}$ và $\mathfrak{N}$ là các mô hình của $T$.

1. Nếu $\mathfrak{A}$ là một cấu trúc con của $\mathfrak{M}$ và của $\mathfrak{N}$, thì $\mathfrak{M} \models \varphi(a)$ khi và chỉ khi $\mathfrak{N} \models \varphi(a)$, với mỗi công thức $\varphi(x)$ và mỗi bộ $a$ trong $A$.
2. Nếu $\mathfrak{M} \subseteq \mathfrak{N}$, thì $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
:::

::: proof
1. Cho $\theta(x)$ là một công thức không có lượng từ và tương đương với $\varphi(x)$ modulo $T$. Một công thức không có lượng từ có cùng chân trị tại $a$ trong một cấu trúc và trong các cấu trúc con của cấu trúc ấy (@prop:fol-substructure-qf). Vậy $\mathfrak{M} \models \varphi(a)$ khi và chỉ khi $\mathfrak{A} \models \theta(a)$, và điều tương tự đúng với $\mathfrak{N}$.
2. Lấy $\mathfrak{A} = \mathfrak{M}$ trong phần 1.
:::

Vậy $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$, và mỗi tập con vô hạn của một tập là một cấu trúc con sơ cấp. Các số nguyên chẵn trong $(\mathbb{Z}, <)$ thì không phải là một cấu trúc con sơ cấp (@ex:mstr-even-integers). Do đó lý thuyết của $(\mathbb{Z}, <)$ không có tính chất khử lượng từ.

::: proposition prop:qelm-complete (Đầy đủ nhờ một cấu trúc nhỏ)
Cho $T$ là một lý thuyết có tính chất khử lượng từ và có mô hình.

1. Nếu có một $\mathcal{L}$-cấu trúc $\mathfrak{A}$ nhúng được vào mỗi mô hình của $T$, thì $T$ đầy đủ.
2. Nếu $\mathcal{L}$ không có ký hiệu hằng, thì $T$ đầy đủ.
:::

::: proof
Cho $\sigma$ là một câu, và cho $\theta$ là một câu không có lượng từ và tương đương với $\sigma$ modulo $T$.

1. Một phép nhúng là một đẳng cấu từ $\mathfrak{A}$ tới một cấu trúc con. Vậy với mỗi mô hình $\mathfrak{M}$ của $T$, ta có $\mathfrak{M} \models \sigma$ khi và chỉ khi $\mathfrak{A} \models \theta$. Vế phải không phụ thuộc vào $\mathfrak{M}$. Vậy $\sigma$ đúng trong mọi mô hình của $T$, hoặc sai trong mọi mô hình.
2. Khi không có hằng, không có hạng thức nào không chứa biến, nên câu nguyên tử duy nhất là $\bot$. Do đó $\theta$ tương đương với $\bot$ hoặc với $\neg \bot$, và $\sigma$ sai trong mọi mô hình của $T$ hoặc đúng trong mọi mô hình.
:::

Trong phần 1, cấu trúc $\mathfrak{A}$ không nhất thiết là một mô hình của $T$. Với các không gian vectơ vô hạn, ta có thể lấy không gian $0$. Không thể bỏ điều kiện rằng có một cấu trúc nhúng được vào mỗi mô hình. Chương 5 khử các lượng từ cho tất cả các trường đóng đại số cùng một lúc, và lý thuyết ấy không quyết định câu $1 + 1 = 0$. Không vành nào nhúng được cả vào $\mathbb{C}$ lẫn vào một trường đặc số $2$.

## Quyết định

Một câu không có lượng từ thì không có biến. Câu ấy nói về hữu hạn phần tử có tên, và thường ta tính được chân trị của câu.

::: remark rem:qelm-decision (Từ phép khử tới thủ tục quyết định)
Cho $T$ như trong phần 1 của mệnh đề. Giả sử một chương trình tìm được, với mỗi công thức, một công thức tương đương không có lượng từ, và một chương trình khác quyết định được, với mỗi câu không có lượng từ, câu ấy có đúng trong $\mathfrak{A}$ hay không. Khi đó hai chương trình kết hợp lại quyết định được $T \models \sigma$ có đúng hay không, với mỗi câu $\sigma$.

Nếu ta chỉ biết rằng có thể khử lượng từ, nhưng có một chương trình liệt kê các tiên đề của $T$, thì vẫn có một chương trình tìm được công thức không có lượng từ. Chương trình ấy liệt kê mọi chứng minh từ $T$ và chờ một chứng minh của $\forall x \, (\varphi \leftrightarrow \theta)$ với một $\theta$ không có lượng từ. Ta biết rằng chương trình dừng, nhưng ta không có cận nào cho thời gian.
:::

Cách thứ hai không cần ý tưởng nào về $T$, và cách này vô dụng trong thực hành. Mục 4.6 và 4.9 theo cách thứ nhất.

## Một ngôn ngữ lớn hơn

Phép khử phụ thuộc vào ngôn ngữ, như ta đã thấy với $\mathbb{R}$. Ta có thể buộc phép khử xảy ra bằng cách đặt một tên cho mỗi công thức.

Với một $\mathcal{L}$-lý thuyết $T$, gọi $\mathcal{L}^+$ là ngôn ngữ $\mathcal{L}$ cùng với một vị từ $n$ ngôi mới $P_\varphi$ cho mỗi $\mathcal{L}$-công thức $\varphi(x_1, \dots, x_n)$ và mỗi danh sách gồm $n \geq 1$ biến chứa các biến tự do của công thức ấy. Gọi $T^+$ là $T$ cùng với các câu $\forall x \, (P_\varphi(x) \leftrightarrow \varphi(x))$.

::: proposition prop:qelm-every-theory (Khử lượng từ bằng các tên)
1. Mỗi mô hình của $T$ có đúng một mở rộng ngôn ngữ là mô hình của $T^+$, và thu hẹp của mỗi mô hình của $T^+$ là một mô hình của $T$.
2. Mỗi $\mathcal{L}^+$-công thức $\psi(x_1, \dots, x_n)$ với $n \geq 1$ tương đương modulo $T^+$ với một công thức $P_\varphi(x_1, \dots, x_n)$.
3. Nếu $\mathcal{L}$ có một ký hiệu hằng, thì $T^+$ có tính chất khử lượng từ. Nếu $\mathcal{L}$ không có ký hiệu hằng nào, thì $T^+$ có tính chất khử lượng từ khi và chỉ khi $T$ đầy đủ hoặc không có mô hình.
:::

::: proof
1. Các tiên đề nói rõ tập của $P_\varphi$ là gì, và các tiên đề đúng với cách chọn này.
2. Một công thức nguyên tử $P_\chi(t_1, \dots, t_k)$ tương đương với $\chi(t_1, \dots, t_k)$, sau khi đổi các biến buộc của $\chi$. Theo cách này, ta thay mọi phần nguyên tử của $\psi$ có vị từ mới. Kết quả là một $\mathcal{L}$-công thức $\varphi(x_1, \dots, x_n)$, và công thức này tương đương với $P_\varphi(x_1, \dots, x_n)$.
3. Với $n \geq 1$, dùng phần 2. Bây giờ cho $\sigma$ là một $\mathcal{L}^+$-câu. Theo phần 2, với một biến $x$ không xuất hiện trong $\sigma$, câu này tương đương với $P_\varphi(x)$ với mỗi giá trị của $x$. Nếu có một ký hiệu hằng $c$, thì $\sigma$ tương đương với câu không có lượng từ $P_\varphi(c)$. Giả sử không có ký hiệu hằng nào. Nếu $T$ đầy đủ, ta thay các vị từ mới trong $\sigma$ như trong phần 2. Kết quả là một $\mathcal{L}$-câu, nên câu này đúng trong mọi mô hình của $T$ hoặc không đúng trong mô hình nào, và $\sigma$ tương đương với $\neg \bot$ hoặc với $\bot$. Nếu $T$ không có mô hình, mọi câu tương đương với nhau modulo $T^+$. Nếu $T$ có một mô hình và $T^+$ có tính chất khử lượng từ, thì $T^+$ đầy đủ theo phần 2 của @prop:qelm-complete, và $T$ cũng vậy.
:::

Mệnh đề này dễ, và không cho thông tin nào về $T$: các công thức nguyên tử mới phức tạp không kém các công thức cũ. Một phép khử có ích nếu ta hiểu các tập mà những công thức nguyên tử định nghĩa. Vì vậy nghệ thuật nằm ở việc chọn một ngôn ngữ có ít ký hiệu. Với trường số thực, chỉ cần thêm thứ tự, và với phép cộng các số nguyên, chỉ cần thêm tính chia hết cho các số cố định.

::: check chk:qelm-meaning

1. Cho $T$ là lý thuyết các tập vô hạn với hai hằng $c$ và $d$, không có tiên đề nào về hai hằng này. Lý thuyết $T$ có tính chất khử lượng từ. Lý thuyết này có đầy đủ không?
2. Khử các lượng từ khỏi $\forall y \, (y < a \to y < b)$ trong các thứ tự trù mật không có điểm đầu mút.
3. Cho $T$ là một lý thuyết có tính chất khử lượng từ, và cho $\mathfrak{A}$ là một cấu trúc con của một mô hình $\mathfrak{M}$ của $T$. Có phải $\mathfrak{A} \preccurlyeq \mathfrak{M}$ không?
:::
