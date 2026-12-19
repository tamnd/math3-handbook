---
title: Cấu trúc con sơ cấp
source: content/F2-logic/08-compactness-lowenheim-skolem/04-lsk-elementary.md
source_hash: "9301ab09"
translator: agent
reviewed_by: ""
---

Các cấu trúc đẳng cấu thỏa cùng các công thức (@thm:fol-isomorphism-invariance). Mục này nghiên cứu những cách yếu hơn để hai cấu trúc khớp với nhau. Hai cấu trúc có thể thỏa cùng các câu, và một cấu trúc con có thể thỏa cùng các công thức như cấu trúc lớn hơn, khi lấy các phần tử của chính nó làm giá trị của biến. Các quan hệ này là công cụ của @sec:lsk-downward và @sec:lsk-upward.

## Tương đương sơ cấp

::: definition def:lsk-elementary-equivalence (Tương đương sơ cấp)
Hai $\mathcal{L}$-cấu trúc $\mathfrak{A}$ và $\mathfrak{B}$ là **tương đương sơ cấp**, viết là $\mathfrak{A} \equiv \mathfrak{B}$, khi chúng thỏa cùng các câu của $\mathcal{L}$, tức là khi $\operatorname{Th}(\mathfrak{A}) = \operatorname{Th}(\mathfrak{B})$.
:::

::: lean def:lsk-elementary-equivalence
:::

Theo @thm:fol-isomorphism-invariance, các cấu trúc đẳng cấu thì tương đương sơ cấp. Chiều ngược lại không đúng. Cấu trúc $\mathfrak{M}$ của @prop:lsk-nonstandard-n là một mô hình của $\operatorname{Th}(\mathfrak{N})$, nên $\operatorname{Th}(\mathfrak{N}) \subseteq \operatorname{Th}(\mathfrak{M})$. Với mỗi câu $\sigma$, một trong hai câu $\sigma$ và $\neg \sigma$ nằm trong $\operatorname{Th}(\mathfrak{N})$, và $\mathfrak{M}$ không thỏa cả hai. Vậy $\operatorname{Th}(\mathfrak{M}) = \operatorname{Th}(\mathfrak{N})$ và $\mathfrak{M} \equiv \mathfrak{N}$, nhưng $\mathfrak{M} \not\cong \mathfrak{N}$. Cùng lập luận đó chỉ ra rằng các mô hình của $\operatorname{Th}(\mathfrak{A})$ đúng là các cấu trúc tương đương sơ cấp với $\mathfrak{A}$.

## Cấu trúc con sơ cấp

Một cấu trúc con thỏa cùng các công thức không có lượng từ như cấu trúc lớn hơn (@prop:fol-substructure-qf). Khi có lượng từ, điều này có thể sai. Đặt $\mathfrak{A} = (\mathbb{N}, <)$ và $\mathfrak{B} = (\mathbb{Z}, <)$. Khi đó $\mathfrak{A} \subseteq \mathfrak{B}$. Công thức $\exists y \, (y < x)$ sai trong $\mathfrak{A}$ tại $0$, và đúng trong $\mathfrak{B}$ tại $0$, với nhân chứng $-1$ nằm ngoài $\mathbb{N}$.

::: definition def:lsk-elementary-substructure (Cấu trúc con sơ cấp)
Cho $\mathfrak{A} \subseteq \mathfrak{B}$. Khi đó $\mathfrak{A}$ là một **cấu trúc con sơ cấp** của $\mathfrak{B}$, viết là $\mathfrak{A} \preccurlyeq \mathfrak{B}$, khi với mỗi công thức $\varphi(x_1, \dots, x_n)$ và mọi $a_1, \dots, a_n \in A$,
$$ \mathfrak{A} \models \varphi[a_1, \dots, a_n] \quad \text{khi và chỉ khi} \quad \mathfrak{B} \models \varphi[a_1, \dots, a_n] . $$
Ta cũng nói rằng $\mathfrak{B}$ là một *mở rộng sơ cấp* của $\mathfrak{A}$.
:::

::: lean def:lsk-elementary-substructure
:::

Trường hợp $n = 0$ cho thấy $\mathfrak{A} \preccurlyeq \mathfrak{B}$ kéo theo $\mathfrak{A} \equiv \mathfrak{B}$. Chiều ngược lại không đúng: @exr:lsk-shifted-n cho một cấu trúc con đẳng cấu với cấu trúc lớn hơn, nên tương đương sơ cấp với nó, nhưng không phải là cấu trúc con sơ cấp. Quan hệ này hành xử tốt dọc theo các xích.

::: proposition prop:lsk-elementary-chain (Xích các cấu trúc con sơ cấp)
Cho $\mathfrak{A}$, $\mathfrak{B}$ và $\mathfrak{C}$ là các $\mathcal{L}$-cấu trúc.

1. Nếu $\mathfrak{A} \preccurlyeq \mathfrak{B}$ và $\mathfrak{B} \preccurlyeq \mathfrak{C}$, thì $\mathfrak{A} \preccurlyeq \mathfrak{C}$.
2. Nếu $\mathfrak{A} \preccurlyeq \mathfrak{C}$, $\mathfrak{B} \preccurlyeq \mathfrak{C}$ và $\mathfrak{A} \subseteq \mathfrak{B}$, thì $\mathfrak{A} \preccurlyeq \mathfrak{B}$.
:::

::: proof
Cho $\varphi(x_1, \dots, x_n)$ là một công thức và $a_1, \dots, a_n \in A$, và viết $\vec{a}$ cho danh sách này. @fig:lsk-elementary-chain cho thấy tình huống. Với phần 1, $\mathfrak{A} \models \varphi[\vec{a}]$ khi và chỉ khi $\mathfrak{B} \models \varphi[\vec{a}]$, vì $\mathfrak{A} \preccurlyeq \mathfrak{B}$, và điều này đúng khi và chỉ khi $\mathfrak{C} \models \varphi[\vec{a}]$, vì $\vec{a}$ nằm trong $B$ và $\mathfrak{B} \preccurlyeq \mathfrak{C}$. Với phần 2, cả $\mathfrak{A} \models \varphi[\vec{a}]$ lẫn $\mathfrak{B} \models \varphi[\vec{a}]$ đều đúng khi và chỉ khi $\mathfrak{C} \models \varphi[\vec{a}]$. Ngoài ra $\mathfrak{A} \subseteq \mathfrak{B}$ là giả thiết đã cho.
:::

::: figure fig:lsk-elementary-chain {fig=f2-lsk-elementary-chain width=0.9}
Một xích $\mathfrak{A} \preccurlyeq \mathfrak{B} \preccurlyeq \mathfrak{C}$ dưới dạng các miền lồng nhau. Một công thức $\varphi(x)$ với một giá trị $a \in A$ có cùng chân trị trong cả ba cấu trúc. Một công thức với một giá trị $b \in B \setminus A$ có cùng chân trị trong $\mathfrak{B}$ và $\mathfrak{C}$, còn $\mathfrak{A}$ không tính được nó tại $b$.
:::

## Tiêu chuẩn Tarski-Vaught

Định nghĩa của $\mathfrak{A} \preccurlyeq \mathfrak{B}$ hỏi về chân lý trong $\mathfrak{A}$. Tiêu chuẩn tiếp theo chỉ hỏi về chân lý trong $\mathfrak{B}$. Vì thế nó áp dụng được cho một tập con $A$ của $B$ trước khi ta biết bất kỳ điều gì về cấu trúc trên $A$.

::: theorem thm:lsk-tarski-vaught (Tiêu chuẩn Tarski-Vaught)
Cho $\mathfrak{A} \subseteq \mathfrak{B}$. Khi đó $\mathfrak{A} \preccurlyeq \mathfrak{B}$ khi và chỉ khi, với mỗi công thức $\varphi(x_1, \dots, x_n, y)$ và mọi $a_1, \dots, a_n \in A$: nếu $\mathfrak{B} \models \exists y \, \varphi[a_1, \dots, a_n]$, thì $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ với một $b \in A$ nào đó.
:::

Ta gọi điều kiện của @thm:lsk-tarski-vaught là **tiêu chuẩn Tarski-Vaught**. @fig:lsk-tarski-vaught minh họa nó.

::: proof
Cho $\mathfrak{A} \preccurlyeq \mathfrak{B}$ và $\mathfrak{B} \models \exists y \, \varphi[\vec{a}]$. Khi đó $\mathfrak{A} \models \exists y \, \varphi[\vec{a}]$, nên $\mathfrak{A} \models \varphi[\vec{a}, b]$ với một $b \in A$ nào đó, và $\mathfrak{B} \models \varphi[\vec{a}, b]$ vì $\mathfrak{A} \preccurlyeq \mathfrak{B}$.

Ngược lại, giả sử tiêu chuẩn đúng. Ta chứng minh bằng quy nạp theo số phép nối và lượng từ trong $\varphi$ rằng $\mathfrak{A} \models \varphi[\vec{a}]$ khi và chỉ khi $\mathfrak{B} \models \varphi[\vec{a}]$, với mọi $\vec{a}$ trong $A$. Với $\varphi$ nguyên tử, đây là @prop:fol-substructure-qf. Các trường hợp phép nối suy ra từ các mệnh đề của @def:fol-satisfaction và giả thiết quy nạp. Cho $\varphi$ là $\exists y \, \psi(\vec{x}, y)$. Nếu $\mathfrak{A} \models \varphi[\vec{a}]$, thì $\mathfrak{A} \models \psi[\vec{a}, b]$ với một $b \in A$ nào đó, nên $\mathfrak{B} \models \psi[\vec{a}, b]$ theo giả thiết quy nạp, và $\mathfrak{B} \models \varphi[\vec{a}]$. Nếu $\mathfrak{B} \models \varphi[\vec{a}]$, thì tiêu chuẩn cho $b \in A$ với $\mathfrak{B} \models \psi[\vec{a}, b]$. Theo giả thiết quy nạp $\mathfrak{A} \models \psi[\vec{a}, b]$, nên $\mathfrak{A} \models \varphi[\vec{a}]$. Cho $\varphi$ là $\forall y \, \psi(\vec{x}, y)$. Khi đó $\mathfrak{B} \models \varphi[\vec{a}]$ sai khi và chỉ khi $\mathfrak{B} \models \exists y \, \neg \psi[\vec{a}]$. Theo tiêu chuẩn áp dụng cho $\neg \psi$, điều này đúng khi và chỉ khi $\mathfrak{B} \models \neg \psi[\vec{a}, b]$ với một $b \in A$ nào đó. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi $\mathfrak{A} \models \neg \psi[\vec{a}, b]$ với một $b \in A$ nào đó, tức là khi và chỉ khi $\mathfrak{A} \models \varphi[\vec{a}]$ sai.
:::

::: lean thm:lsk-tarski-vaught
:::

::: figure fig:lsk-tarski-vaught {fig=f2-lsk-tarski-vaught width=0.9}
Tiêu chuẩn Tarski-Vaught. Miền $A$ là một phần của $B$. Với các tham số $\vec{a}$ trong $A$, công thức $\varphi(\vec{a}, y)$ có các nhân chứng trong $B$ (các chấm). Tiêu chuẩn đòi hỏi ít nhất một nhân chứng nằm trong $A$, như chấm đặc. Nếu mọi nhân chứng nằm ngoài $A$, như với công thức $\exists y \, (y < x)$ tại $0$ trong $\mathbb{N} \subseteq \mathbb{Z}$, thì $\mathfrak{A}$ không phải là một cấu trúc con sơ cấp.
:::

::: example ex:lsk-q-in-r (Các số hữu tỉ trong các số thực)
Đặt $\mathfrak{A} = (\mathbb{Q}, <)$ và $\mathfrak{B} = (\mathbb{R}, <)$. Ta chứng minh $\mathfrak{A} \preccurlyeq \mathfrak{B}$ bằng tiêu chuẩn. Cho $a_1 < \dots < a_n$ là các số hữu tỉ, và cho $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ với một số thực $b$. Nếu $b$ là một trong các $a_k$, thì nó nằm trong $\mathbb{Q}$. Nếu không, $b$ nằm trong một trong các khoảng mở mà $a_1, \dots, a_n$ chia đường thẳng ra. Chọn một số hữu tỉ $q$ trong cùng khoảng đó. Cho $h \colon \mathbb{R} \to \mathbb{R}$ là ánh xạ đồng nhất ngoài khoảng này, và trên khoảng này cho $h$ tuyến tính ở mỗi phía của $b$, với $h(b) = q$ và cùng các đầu mút. Với khoảng đầu tiên và khoảng cuối cùng, $h$ là một phép tịnh tiến ở phía không bị chặn của $b$. Khi đó $h$ là một song ánh tăng, nên là một đẳng cấu từ $\mathfrak{B}$ tới $\mathfrak{B}$, và $h(a_k) = a_k$. Theo @thm:fol-isomorphism-invariance, $\mathfrak{B} \models \varphi[a_1, \dots, a_n, q]$. Vậy tiêu chuẩn đúng, với nhân chứng $q \in \mathbb{Q}$.
:::

## Phép nhúng sơ cấp

::: definition def:lsk-elementary-embedding (Phép nhúng sơ cấp)
Cho $\mathfrak{A}$ và $\mathfrak{B}$ là các $\mathcal{L}$-cấu trúc. Một **phép nhúng sơ cấp** của $\mathfrak{A}$ vào $\mathfrak{B}$ là một hàm $h \colon A \to B$ sao cho với mỗi công thức $\varphi(x_1, \dots, x_n)$ và mọi $a_1, \dots, a_n \in A$,
$$ \mathfrak{A} \models \varphi[a_1, \dots, a_n] \quad \text{khi và chỉ khi} \quad \mathfrak{B} \models \varphi[h(a_1), \dots, h(a_n)] . $$
:::

::: lean def:lsk-elementary-embedding
:::

Một phép nhúng sơ cấp là đơn ánh: áp dụng định nghĩa cho $x_1 = x_2$. Với các công thức nguyên tử $c = x_1$, $f(x_1, \dots, x_n) = x_{n + 1}$ và $R(x_1, \dots, x_n)$, ta suy ra ảnh $h[A]$ là miền của một cấu trúc con của $\mathfrak{B}$ và $h$ là một đẳng cấu từ $\mathfrak{A}$ lên cấu trúc con đó. Ảnh này là một cấu trúc con sơ cấp của $\mathfrak{B}$. Ngược lại, ánh xạ bao hàm của một cấu trúc con sơ cấp là một phép nhúng sơ cấp, và mỗi đẳng cấu cũng vậy. Vậy một phép nhúng sơ cấp là một đẳng cấu lên một cấu trúc con sơ cấp. Các siêu lũy thừa cho ta các phép nhúng sơ cấp.

::: proposition prop:lsk-diagonal (Phép nhúng đường chéo)
Cho $\mathfrak{B}$ là một $\mathcal{L}$-cấu trúc và $U$ là một siêu lọc trên $I$. Ánh xạ $d \colon B \to B^I / U$ đưa $b$ tới lớp của hàm hằng có giá trị $b$ là một phép nhúng sơ cấp của $\mathfrak{B}$ vào $\mathfrak{B}^I / U$.
:::

::: proof
Cho $\varphi(x_1, \dots, x_n)$ là một công thức và $b_1, \dots, b_n \in B$, và cho $\hat{b}_k$ là hàm hằng có giá trị $b_k$. Trong mỗi cột $i$, cấu trúc là $\mathfrak{B}$ và các giá trị là $b_1, \dots, b_n$. Vậy $\| \varphi[\hat{b}_1, \dots, \hat{b}_n] \|$ là $I$ nếu $\mathfrak{B} \models \varphi[b_1, \dots, b_n]$, và là $\emptyset$ nếu ngược lại. Theo @thm:lsk-los, $\mathfrak{B}^I / U \models \varphi[d(b_1), \dots, d(b_n)]$ khi và chỉ khi $\mathfrak{B} \models \varphi[b_1, \dots, b_n]$.
:::

::: lean prop:lsk-diagonal
:::

Trong @ex:lsk-ultrapower-n, $d(n)$ là giá trị của $\bar{n}$, nên giá trị của các số hạng số tạo thành một cấu trúc con sơ cấp của $\mathfrak{M}$, đẳng cấu với $\mathfrak{N}$. Cũng như vậy, trường $\mathfrak{R}$ các số thực nhúng sơ cấp vào siêu lũy thừa của @sec:lsk-ultraproducts chứa phần tử vô cùng bé $\varepsilon$.

::: check chk:lsk-elementary
1. $(\mathbb{N}, <)$ có tương đương sơ cấp với $(\mathbb{Z}, <)$ không? Cho một câu thể hiện câu trả lời.
2. Cho $\mathfrak{A} \subseteq \mathfrak{B}$ với $\mathfrak{A} \preccurlyeq \mathfrak{B}$, và cho $A$ hữu hạn. Chỉ ra rằng $A = B$. Dùng công thức $\exists y \, (\neg y = x_1 \wedge \dots \wedge \neg y = x_n)$ tại các phần tử $a_1, \dots, a_n$ của $A$.
3. Trong @ex:lsk-q-in-r, khoảng nào chứa $b = \sqrt{2}$ khi $a_1 = 1$ và $a_2 = 2$? Viết ra một ánh xạ $h$ với $h(\sqrt{2}) = \tfrac{3}{2}$.
:::
