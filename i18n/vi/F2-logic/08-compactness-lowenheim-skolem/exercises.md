---
title: Bài tập
source: content/F2-logic/08-compactness-lowenheim-skolem/exercises.md
source_hash: "7155be26"
translator: agent
reviewed_by: ""
---

::: exercise exr:lsk-small-claims {level=1}
Dùng @thm:lsk-compactness hoặc @cor:lsk-compactness-consequence.

1. Cho $T$ là một lý thuyết và $\sigma$ là một câu đúng trong mỗi mô hình vô hạn của $T$. Chỉ ra rằng có một số $n$ sao cho $\sigma$ đúng trong mỗi mô hình của $T$ có ít nhất $n$ phần tử.
2. Cho $\mathcal{L} = \{ < \}$. Chỉ ra rằng $\operatorname{Th}(\mathbb{N}, <)$ có một mô hình với một phần tử có vô hạn phần tử nằm dưới nó.
3. Giả sử $T$ có một mô hình trong đó $P$ có đúng $n$ phần tử, với mỗi $n \geq 1$. Chỉ ra rằng $T$ có một mô hình trong đó $P$ vô hạn.
:::

::: exercise exr:lsk-q-substructures {level=1}
Trong các cấu trúc con sau của $(\mathbb{Q}, <)$, cấu trúc nào là cấu trúc con sơ cấp: $(\mathbb{Z}, <)$; các số hữu tỉ dương với thứ tự; các số hữu tỉ trong khoảng $(0, 1)$ với thứ tự; tập $\{0\}$? Dùng tiêu chuẩn Tarski-Vaught và phương pháp của @ex:lsk-q-in-r.
:::

::: exercise exr:lsk-finite-filters {level=1}
Cho $I$ là một tập hữu hạn có $n$ phần tử. Chỉ ra rằng mỗi lọc thực sự của $\mathcal{P}(I)$ là lọc chính $\{ Y : X \subseteq Y \}$ của một tập không rỗng $X \subseteq I$. Đếm số lọc thực sự và số siêu lọc trên $I$, và liệt kê chúng với $I = \{0, 1, 2\}$.
:::

::: exercise exr:lsk-finite-ultrapower {level=1}
Cho $\mathfrak{A}$ là một cấu trúc hữu hạn và $U$ là một siêu lọc trên một tập $I$. Chỉ ra rằng phép nhúng đường chéo của @prop:lsk-diagonal là một song ánh từ $A$ lên $A^I / U$. Vậy $\mathfrak{A}^I / U \cong \mathfrak{A}$. Gợi ý: một hàm $a \colon I \to A$ chỉ nhận hữu hạn giá trị.
:::

::: exercise exr:lsk-finite-variants {level=2}
Cho $\mathcal{L}$ là một ngôn ngữ.

1. Chỉ ra rằng không tập câu nào có các mô hình đúng là các cấu trúc hữu hạn có số phần tử chẵn.
2. Chỉ ra rằng các cấu trúc vô hạn là các mô hình của $\{ \lambda_n : n \geq 1 \}$, nhưng không phải là các mô hình của một tập câu hữu hạn nào.
:::

::: exercise exr:lsk-char-zero {level=2}
Chỉ ra rằng không có tập hữu hạn câu nào của $\mathcal{L}_{\mathrm{ring}}$ mà các mô hình của nó đúng là các trường đặc số $0$. Gợi ý: một tập hữu hạn có thể thay bằng một câu, và @prop:lsk-char-p áp dụng được cho câu đó.
:::

::: exercise exr:lsk-shifted-n {level=2}
Cho $\mathfrak{B} = (\mathbb{N}, <)$ và cho $\mathfrak{A}$ là cấu trúc con của nó trên $\mathbb{N} \setminus \{0\}$. Chỉ ra rằng $n \mapsto n - 1$ là một đẳng cấu từ $\mathfrak{A}$ lên $\mathfrak{B}$, nên $\mathfrak{A} \equiv \mathfrak{B}$. Rồi cho một công thức $\varphi(x)$ và một phần tử $a \in A$ sao cho $\mathfrak{A} \models \varphi[a]$ còn $\mathfrak{B} \models \varphi[a]$ sai. Tiêu chuẩn Tarski-Vaught bỏ sót nhân chứng nào?
:::

::: exercise exr:lsk-char-p-converse {level=2}
Cho $\sigma$ là một câu của $\mathcal{L}_{\mathrm{ring}}$ đúng trong mỗi trường đặc số $p$, với vô hạn số nguyên tố $p$. Dùng @prop:lsk-char-p để chỉ ra rằng $\sigma$ đúng trong một trường đặc số $0$ nào đó. Cho một ví dụ cho thấy $\sigma$ không nhất thiết đúng trong mỗi trường đặc số $0$.
:::

::: exercise exr:lsk-compute {level=2 compute=true}
Viết một chương trình tính giá trị các câu của ngôn ngữ $\{0, 1, +, \cdot\}$ trong $\mathbb{F}_p$, chẳng hạn với `Structure` và `True` của examples/F2/fol. Với mỗi số nguyên tố $p < 200$, tính giá trị của: $\neg (1 + 1 = 0)$; $\exists x \, (x \cdot x = 1 + 1)$; $\exists x \, (x \cdot x + 1 = 0)$; $\exists x \, (x \cdot x + 1 + 1 = 0)$; tuyển của ba câu vừa rồi; $\exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0)$; $\forall x \, (x \cdot x \cdot x = x)$; $\forall x \, \exists y \, (y \cdot y \cdot y = x)$; $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$. Theo dữ liệu của bạn, những câu nào đúng với mọi $p$ lớn? Những câu nào trong số đó đúng trong $\mathbb{Q}$? So sánh với @prop:lsk-char-p và @exr:lsk-char-p-converse, và tìm một quy luật cho các số nguyên tố mà tại đó câu áp chót sai.
:::

::: exercise exr:lsk-ultrapower-order {level=2}
Cho $\mathfrak{M} = \mathfrak{N}^{\mathbb{N}} / U$ như trong @ex:lsk-ultrapower-n, với $d = [(0, 1, 2, 3, \dots)]$ và $e = [(0, 2, 4, 6, \dots)]$. Chỉ ra rằng $d + d = e$ và $d < e$ trong $\mathfrak{M}$. Câu $\forall x \, \exists y \, (y + y = x \vee S(y + y) = x)$ đúng trong $\mathfrak{N}$. Chỉ ra rằng $d$ chẵn trong $\mathfrak{M}$ nếu tập các số chẵn nằm trong $U$, và lẻ nếu ngược lại.
:::

::: exercise exr:lsk-los-forall {level=3}
Hoàn thành chứng minh của @thm:lsk-los: chứng minh các trường hợp $\varphi = (\psi \to \chi)$, $\varphi = (\psi \leftrightarrow \chi)$ và $\varphi = \forall y \, \psi$. Dùng các tính chất của một siêu lọc trong danh sách ở @sec:lsk-ultraproducts. Mỗi trường hợp dùng tính chất nào, và trường hợp nào sẽ hỏng với một lọc không phải là siêu lọc?
:::

::: exercise exr:lsk-automorphisms {level=3}
Cho $\mathfrak{A} \subseteq \mathfrak{B}$. Giả sử với mỗi tập hữu hạn $F \subseteq A$ và mỗi $b \in B$ có một đẳng cấu $h$ từ $\mathfrak{B}$ lên $\mathfrak{B}$ với $h(a) = a$ với mỗi $a \in F$ và $h(b) \in A$. Chỉ ra rằng $\mathfrak{A} \preccurlyeq \mathfrak{B}$. Giải thích @ex:lsk-q-in-r và @exr:lsk-q-substructures dùng điều này như thế nào.
:::

::: exercise exr:lsk-elementary-union {level=3}
Cho $\mathfrak{A}_0 \preccurlyeq \mathfrak{A}_1 \preccurlyeq \mathfrak{A}_2 \preccurlyeq \dots$ là một xích các $\mathcal{L}$-cấu trúc, và cho $\mathfrak{A}$ là cấu trúc trên $A = \bigcup_k A_k$ khớp với mỗi $\mathfrak{A}_k$ trên $A_k$. Chỉ ra rằng $\mathfrak{A}_k \preccurlyeq \mathfrak{A}$ với mỗi $k$. Chứng minh bằng quy nạp theo $\varphi$ rằng, với $\vec{a}$ trong $A_k$, $\mathfrak{A}_k \models \varphi[\vec{a}]$ khi và chỉ khi $\mathfrak{A} \models \varphi[\vec{a}]$.
:::

::: exercise exr:lsk-finite-below {level=3}
Cho $\mathcal{L} = \{ < \}$. Chỉ ra rằng không có tập câu nào mà các mô hình của nó đúng là các thứ tự tuyến tính trong đó mỗi phần tử chỉ có hữu hạn phần tử nằm dưới nó. So sánh với @prop:lsk-well-order-not-axiomatizable: lớp nào trong hai lớp chứa lớp kia?
:::

::: exercise exr:lsk-connected {level=3}
Cho $\mathcal{L} = \{ E \}$ với một ký hiệu quan hệ hai ngôi. Một đồ thị là một mô hình của các câu nói rằng $E$ đối xứng và phản phản xạ, và nó liên thông khi mỗi hai đỉnh được nối bởi một đường đi hữu hạn dọc theo $E$. Chỉ ra rằng không tập câu nào của $\mathcal{L}$ có các mô hình đúng là các đồ thị liên thông. Thêm các hằng $c$ và $d$ và, với mỗi $n$, câu $\delta_n$ nói rằng không có đường đi độ dài $n$ từ $c$ tới $d$. Dùng một đường đi có nhiều đỉnh cho các tập con hữu hạn.
:::

::: exercise exr:lsk-los {level=4 source=los1955}
Đọc phát biểu của định lý về siêu tích trong [@los1955]. Viết nó theo ký hiệu của @def:lsk-ultraproduct, và so sánh các giả thiết của nó với @thm:lsk-los. Rồi chứng minh dạng sau của định lý cho siêu lũy thừa. Với mỗi công thức $\varphi(x_1, \dots, x_n)$ và $a_1, \dots, a_n \in B^I$, tập $\| \varphi[a_1, \dots, a_n] \|$ nằm trong $U$ khi và chỉ khi $\mathfrak{B}^I / U \models \varphi[[a_1], \dots, [a_n]]$. Cho một chứng minh bằng quy nạp chỉ dùng các phép nối $\neg$ và $\wedge$ và lượng từ $\exists$.
:::

::: exercise exr:lsk-skolem {level=4 source=skolem1934}
Trong [@skolem1934], một cấu trúc thỏa các câu đúng của số học và không đẳng cấu với $\mathfrak{N}$ được dựng từ các hàm trên $\mathbb{N}$, không dùng siêu lọc. Hãy chứng minh bước thay thế cho siêu lọc. Cho $S_0, S_1, S_2, \dots$ là một danh sách các tập con của $\mathbb{N}$. Dựng một tập vô hạn $J \subseteq \mathbb{N}$ sao cho, với mỗi $k$, $J \cap S_k$ hữu hạn hoặc $J \setminus S_k$ hữu hạn. Gợi ý: chọn các tập vô hạn $J_0 \supseteq J_1 \supseteq \dots$ với $J_{k + 1} \subseteq S_k$ hoặc $J_{k + 1} \cap S_k = \emptyset$, và lấy một phần tử từ mỗi tập. Rồi giải thích tại sao, với đếm được tập $\| \varphi[f_1, \dots, f_n] \|$ có $f_i$ trong một tập đếm được các hàm, một tập $J$ như vậy có thể đóng vai trò của $U$ trong @thm:lsk-los.
:::

::: exercise exr:lsk-lowenheim {level=4 source=lowenheim1915}
Đọc phát biểu của định lý chính trong [@lowenheim1915], được viết trong phép tính quan hệ. Chứng minh trường hợp sau của nó trong ngôn ngữ của chương này. Cho $\mathcal{L}$ chỉ có các ký hiệu quan hệ, và cho $\sigma = \forall x \, \exists y \, \varphi(x, y)$ với $\varphi$ không có lượng từ. Cho $\mathfrak{B}$ là một mô hình của $\sigma$, $b_0 \in B$ và $g \colon B \to B$ là một hàm với $\mathfrak{B} \models \varphi[b, g(b)]$ với mỗi $b$. Chỉ ra rằng cấu trúc con trên $\{ b_0, g(b_0), g(g(b_0)), \dots \}$ là một mô hình đếm được của $\sigma$. Bạn có thể xử lý theo cùng cách những câu nào có dạng $\forall x \, \forall y \, \exists z \, \varphi$?
:::
