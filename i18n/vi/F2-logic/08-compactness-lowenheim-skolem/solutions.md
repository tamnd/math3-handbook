---
title: Lời giải
source: content/F2-logic/08-compactness-lowenheim-skolem/solutions.md
source_hash: "b3d0e87f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsk-compactness
1. Không. Tập con hữu hạn $\{ \lambda_{100}, \neg \lambda_{100} \}$ không có mô hình, nên $T$ không khả thỏa hữu hạn và không có mô hình. Chứng minh của @thm:lsk-compactness tìm ra một phép suy dẫn ra $\bot$, và các giả thiết mở của nó tạo thành một tập con hữu hạn như vậy.
2. Một tập con hữu hạn nhắc tới hữu hạn hằng $c_i$, và một cấu trúc có chừng ấy phần tử, với các giá trị khác nhau cho các hằng đó, là một mô hình của tập con này. Vậy $T$ có một mô hình. Một mô hình cụ thể là $\mathbb{N}$ với $c_i$ được diễn giải là $i$.
3. Một mô hình của $T$ là một mô hình của tập con $T_0$ của nó, nên nó thỏa $\sigma$.
:::

::: answer chk:lsk-uses
1. Nó cho một thứ tự tuyến tính vô hạn, chẳng hạn $(\mathbb{N}, <)$, mà ta đã biết từ trước.
2. Có. Trong một trường đặc số $0$, $1 + 1 \neq 0$ có nghịch đảo, và $x + x = (1 + 1) \cdot x = 0$ cho $x = 0$. Điều tương tự đúng trong $\mathbb{F}_p$ với $p > 2$. Trong $\mathbb{F}_2$, phần tử $x = 1$ thỏa $x + x = 0$ và $x \neq 0$. Vậy $\sigma$ đúng với mọi $p > 2$, như @prop:lsk-char-p dự báo với $N = 2$.
3. Câu $\forall x \, (x < x + x \vee x = x + x)$ đúng trong $\mathfrak{N}$, nên $c \leq c + c$ trong $\mathfrak{M}$, và $c + c$ nằm trên mọi chữ số hình thức. Câu $\forall x \, \exists y \, (y + y = x \vee S(y + y) = x)$ đúng trong $\mathfrak{N}$, nên một $d$ như vậy tồn tại trong $\mathfrak{M}$.
:::

::: answer chk:lsk-ultraproducts
1. Cho $U$ là một siêu lọc trên $I$. Khi đó $I = \{0\} \cup \{1\} \cup \{2\}$ nằm trong $U$, nên theo tính chất về hợp, một trong các tập $\{i\}$ nằm trong $U$, và $U$ là siêu lọc chính của $i$.
2. Hoặc tập các cột chẵn, hoặc tập các cột lẻ nằm trong $U$. Trong trường hợp thứ nhất phần tử đó bằng $\bar{0}^{\mathfrak{M}}$, trong trường hợp thứ hai nó bằng $\bar{1}^{\mathfrak{M}}$. Câu $\forall x \, (x < \bar{2} \to (x = \bar{0} \vee x = \bar{1}))$ đúng trong $\mathfrak{N}$, và phần tử đó nằm dưới $\bar{2}$ trong mỗi cột, nên theo @thm:lsk-los nó là một trong hai phần tử kia.
3. Siêu tích theo siêu lọc chính của $\Delta$ đẳng cấu với $\mathfrak{A}_\Delta$, là một mô hình của $\Delta$ nhưng không nhất thiết là một mô hình của $T$. Siêu lọc đó không chứa $X_\sigma$ với $\sigma \notin \Delta$.
:::

::: answer chk:lsk-elementary
1. Không. Câu $\exists x \, \forall y \, (x = y \vee x < y)$ đúng trong $(\mathbb{N}, <)$ và sai trong $(\mathbb{Z}, <)$.
2. Đặt $A = \{ a_1, \dots, a_n \}$. Công thức $\exists y \, (\neg y = x_1 \wedge \dots \wedge \neg y = x_n)$ sai trong $\mathfrak{A}$ tại $a_1, \dots, a_n$, nên nó sai trong $\mathfrak{B}$ tại đó. Vậy mỗi $b \in B$ bằng một $a_i$ nào đó, và $B = A$.
3. Khoảng $(1, 2)$. Đặt $h(x) = x$ ngoài $[1, 2]$, $h(x) = 1 + \frac{x - 1}{2 (\sqrt{2} - 1)}$ trên $[1, \sqrt{2}]$ và $h(x) = \tfrac{3}{2} + \frac{x - \sqrt{2}}{2 (2 - \sqrt{2})}$ trên $[\sqrt{2}, 2]$.
:::

::: answer chk:lsk-downward
1. Mỗi $a_i$ nằm trong một giai đoạn $A_{k_i}$ nào đó. Gọi $k$ là số lớn nhất trong các $k_i$. Vì các giai đoạn tăng dần, mọi $a_i$ nằm trong $A_k$.
2. Tập $\mathbb{Q} \cup \{ \sqrt{2} \}$ với thứ tự. Với một tập hữu hạn $F$ gồm các phần tử của nó và một số thực $b$, một ánh xạ như trong @ex:lsk-q-in-r, với các điểm gãy trong $F$, giữ cố định $F$ và đưa $b$ tới một số hữu tỉ. Vậy tiêu chuẩn Tarski-Vaught đúng, như trong @exr:lsk-automorphisms.
3. Chỉ có $(\mathbb{N}, <)$. Cho $\mathfrak{A} \preccurlyeq (\mathbb{N}, <)$. Công thức $\forall z \, \neg (z < y)$ có đúng một nhân chứng là $0$, nên tiêu chuẩn đưa $0$ vào $A$. Với $a \in A$, công thức $a < y \wedge \forall z \, \neg (a < z \wedge z < y)$ có đúng một nhân chứng là $a + 1$, nên $a + 1 \in A$. Bằng quy nạp, $A = \mathbb{N}$.
:::

::: answer chk:lsk-upward
1. Một tập con hữu hạn có thể chứa nhiều câu $\neg d_k = d_l$, và các hằng của chúng cần các giá trị khác nhau trong $A$. Nếu $A$ có $m$ phần tử, $\operatorname{Th}(\mathfrak{A}_A)$ chứa một câu nói “có đúng $m$ phần tử”, và với $m + 1$ hằng $d_k$ khác nhau thì tập $\Sigma$ không có mô hình.
2. Nếu $A$ có $m$ phần tử, $\mathfrak{A}$ thỏa câu $\lambda_m \wedge \neg \lambda_{m + 1}$. Vậy $\mathfrak{B}$ thỏa câu đó, $B$ có $m$ phần tử, và $A \subseteq B$ cho $A = B$.
3. Có, cho cả hai câu hỏi. @thm:lsk-upward cho một mô hình không đếm được. Với một mô hình đếm được, thêm các hằng $c$ và $d$, và các câu $c < d$ và “có ít nhất $n$ phần tử nằm giữa $c$ và $d$” với mỗi $n$. Mỗi phần hữu hạn có một mô hình $(\mathbb{Z}, <)$, nên theo @thm:lsk-compactness và @cor:henk-countable-model có một mô hình đếm được. Nó không đẳng cấu với $(\mathbb{Z}, <)$, nơi giữa hai phần tử chỉ có hữu hạn phần tử.
:::

::: answer chk:lsk-limits
1. $c_0 = 3$, $c_1 = 2$, $c_2 = 1$ và $c_3 = 0$.
2. Có. Thêm vào các tiên đề của thứ tự tuyến tính câu $\exists x \, \forall y \, (x = y \vee x < y)$.
3. Bước từ “không có mô hình” tới “mâu thuẫn”. Nó dùng định lý đầy đủ, và @sec:lsk-limits chỉ ra rằng logic bậc hai không có hệ chứng minh đầy đủ nào với các phép suy dẫn hữu hạn.
:::

## Bài tập

::: solution exr:lsk-small-claims
1. Giả sử không có số $n$ như vậy. Khi đó với mỗi $n$, tập $T \cup \{ \neg \sigma, \lambda_n \}$ có một mô hình. Vậy mỗi tập con hữu hạn của $T \cup \{ \neg \sigma \} \cup \{ \lambda_n : n \geq 1 \}$ có một mô hình, và theo @thm:lsk-compactness cả tập có một mô hình. Đây là một mô hình vô hạn của $T$ trong đó $\sigma$ sai.
2. Thêm các hằng $c, c_0, c_1, \dots$ và các câu $c_i < c$ và $\neg c_i = c_j$ với $i \neq j$. Một phần hữu hạn được thỏa trong $(\mathbb{N}, <)$ với các giá trị nhỏ khác nhau cho các $c_i$ và một giá trị lớn cho $c$. Một mô hình của cả tập, khi bỏ các hằng đi, là một mô hình của $\operatorname{Th}(\mathbb{N}, <)$, và giá trị của $c$ có vô hạn phần tử nằm dưới nó.
3. Thêm các hằng $c_i$ và các câu $P(c_i)$ và $\neg c_i = c_j$ với $i \neq j$. Một phần hữu hạn nhắc tới $m$ hằng và được thỏa trong một mô hình của $T$ mà trong đó $P$ có $m$ phần tử. Theo tính compact, cả tập có một mô hình, và trong đó $P$ vô hạn.
:::

::: solution exr:lsk-q-substructures
$(\mathbb{Z}, <)$ thì không: $\exists y \, (x_1 < y \wedge y < x_2)$ đúng trong $\mathbb{Q}$ tại $0, 1$ và sai trong $\mathbb{Z}$. Tập $\{0\}$ thì không: $\exists y \, (y < x)$ đúng trong $\mathbb{Q}$ tại $0$. Các số hữu tỉ dương và các số hữu tỉ trong $(0, 1)$ thì có. Cho $F$ là một tập hữu hạn gồm các phần tử của cấu trúc con và $b \in \mathbb{Q}$. Một ánh xạ tuyến tính trên hữu hạn khoảng, với các điểm gãy hữu tỉ và giá trị hữu tỉ tại đó, là một đẳng cấu từ $(\mathbb{Q}, <)$ lên chính nó. Chọn một ánh xạ như vậy giữ cố định $F$ và đưa $b$ vào cấu trúc con, như trong @ex:lsk-q-in-r. Nếu $F$ rỗng, phép tịnh tiến $x \mapsto x - b + \tfrac{1}{2}$ dùng được. Rồi áp dụng @exr:lsk-automorphisms.
:::

::: solution exr:lsk-finite-filters
Cho $G$ là một lọc thực sự trên $I$. Nó có hữu hạn phần tử, nên giao $X$ của tất cả chúng nằm trong $G$, và $X \neq \emptyset$ vì $G$ là lọc thực sự. Mỗi tập chứa $X$ nằm trong $G$, và mỗi phần tử của $G$ chứa $X$. Vậy $G$ là lọc chính của $X$. Ngược lại, mỗi $X$ không rỗng cho một lọc thực sự. Vậy có $2^n - 1$ lọc thực sự, và $G$ là một siêu lọc đúng khi $X$ có một phần tử, nên có $n$ siêu lọc. Với $I = \{0, 1, 2\}$, bảy lọc là các lọc chính của $\{0\}$, $\{1\}$, $\{2\}$, $\{0, 1\}$, $\{0, 2\}$, $\{1, 2\}$ và $I$, và ba lọc đầu là các siêu lọc.
:::

::: solution exr:lsk-finite-ultrapower
Cho $a \colon I \to A$, với các giá trị $v_1, \dots, v_m$. Khi đó $I$ là hợp của các tập $a^{-1}(v_j)$, nên một trong các tập này nằm trong $U$, và $a \sim_U$ hàm hằng $v_j$. Vậy ánh xạ đường chéo là toàn ánh. Nó là đơn ánh vì nó là một phép nhúng sơ cấp (@prop:lsk-diagonal). Một phép nhúng sơ cấp là toàn ánh thì là một đẳng cấu.
:::

::: solution exr:lsk-finite-variants
1. Một tập như vậy sẽ có mô hình có $2m$ phần tử với mỗi $m$, nên theo @prop:lsk-large-finite-models nó sẽ có một mô hình vô hạn.
2. Một cấu trúc thỏa mọi $\lambda_n$ đúng khi nó có ít nhất $n$ phần tử với mỗi $n$. Nếu hữu hạn câu có các mô hình là các cấu trúc vô hạn, thì hội của chúng sẽ là một câu như vậy, điều mà @prop:lsk-finite-not-axiomatizable loại trừ.
:::

::: solution exr:lsk-char-zero
Giả sử có một tập hữu hạn như vậy, và gọi $\sigma$ là hội các phần tử của nó. Khi đó $\sigma$ đúng trong mỗi trường đặc số $0$. Theo @prop:lsk-char-p, nó đúng trong $\mathbb{F}_p$ với mỗi số nguyên tố $p$ đủ lớn. Nhưng $\mathbb{F}_p$ không có đặc số $0$, nên nó không phải là một mô hình của tập đó.
:::

::: solution exr:lsk-shifted-n
Ánh xạ $n \mapsto n - 1$ là một song ánh từ $\mathbb{N} \setminus \{0\}$ lên $\mathbb{N}$ và giữ thứ tự, nên nó là một đẳng cấu, và $\mathfrak{A} \equiv \mathfrak{B}$ theo @thm:fol-isomorphism-invariance. Đặt $\varphi(x) = \neg \exists y \, (y < x)$ và $a = 1$. Khi đó $\mathfrak{A} \models \varphi[1]$, vì $1$ là phần tử nhỏ nhất của $A$, còn $\mathfrak{B} \models \varphi[1]$ sai, vì $0 < 1$. Tiêu chuẩn bỏ sót nhân chứng $0$ của $\exists y \, (y < x)$ tại $1$.
:::

::: solution exr:lsk-char-p-converse
Giả sử $\sigma$ sai trong mỗi trường đặc số $0$. Khi đó $\neg \sigma$ đúng trong mỗi trường đó, và theo @prop:lsk-char-p có $N$ sao cho $\neg \sigma$ đúng trong mỗi trường đặc số $p > N$. Điều này mâu thuẫn với giả thiết tại một số nguyên tố $p > N$ trong tập vô hạn kia. Làm ví dụ, lấy $\sigma = \exists x \, (x \cdot x = 1 + 1)$. Nó sai trong $\mathbb{Q}$ và đúng trong $\mathbb{R}$. Nếu $2$ là một số chính phương trong $\mathbb{F}_p$, thì nó là số chính phương trong mỗi trường đặc số $p$, vì trường đó chứa một bản sao của $\mathbb{F}_p$. Có vô hạn số $p$ như vậy: cho các số nguyên tố $p_1, \dots, p_k$, gọi $P$ là tích của chúng và $q$ là một ước nguyên tố của $2 P^2 - 1$. Khi đó $q$ lẻ, khác mỗi $p_i$, và $2 \equiv (P^{-1})^2$ modulo $q$.
:::

::: solution exr:lsk-compute
Có $46$ số nguyên tố $p < 200$. Dữ liệu:

- $\neg (1 + 1 = 0)$ chỉ sai tại $p = 2$.
- $\exists x \, (x \cdot x = 1 + 1)$ sai tại $25$ số nguyên tố, trong đó có $3, 5, 11, 13$ và $197$.
- $\exists x \, (x \cdot x + 1 = 0)$ sai tại $24$ số nguyên tố, trong đó có $3, 7, 11, 19$ và $199$.
- $\exists x \, (x \cdot x + 1 + 1 = 0)$ sai tại $25$ số nguyên tố, trong đó có $5, 7, 13, 23$ và $199$.
- Tuyển của ba câu vừa rồi đúng tại cả $46$ số nguyên tố.
- $\exists x \, \exists y \, (x \cdot x + y \cdot y + 1 = 0)$ đúng tại cả $46$ số nguyên tố.
- $\forall x \, (x \cdot x \cdot x = x)$ chỉ đúng tại $2$ và $3$.
- $\forall x \, \exists y \, (y \cdot y \cdot y = x)$ sai tại $21$ số nguyên tố, đúng là tại các số nguyên tố $p$ có $p \equiv 1 \pmod 3$ trong phạm vi này, từ $7$ tới $199$.
- Câu về nghịch đảo đúng tại cả $46$ số nguyên tố.

Các câu đúng với mọi $p$ lớn trong dữ liệu là $\neg (1 + 1 = 0)$, câu tuyển, câu với $x \cdot x + y \cdot y + 1$, và câu về nghịch đảo. Trong số này, $\neg (1 + 1 = 0)$ và câu về nghịch đảo đúng trong $\mathbb{Q}$. Câu tuyển và câu với $x \cdot x + y \cdot y + 1$ sai trong $\mathbb{Q}$, nên chúng lại cho thấy chiều ngược của @prop:lsk-char-p không đúng. Câu tuyển đúng trong $\mathbb{F}_p$ vì ở đó tích của hai phần tử không chính phương là một số chính phương, và $(-1) \cdot 2 = -2$. Ánh xạ lập phương $x \mapsto x^3$ là một song ánh của $\mathbb{F}_p$ đúng khi $3$ không chia hết $p - 1$, một sự kiện của đại số, và điều này giải thích quy luật.
:::

::: solution exr:lsk-ultrapower-order
Trong cột $i$, $d(i) + d(i) = 2i = e(i)$, nên $d + d = e$ đúng trong mọi cột. $d(i) < e(i)$ đúng với $i \geq 1$, và tập này có phần bù hữu hạn, nên nó nằm trong $U$. Theo @thm:lsk-los, $d$ thỏa $\exists y \, (y + y = x)$ trong $\mathfrak{M}$ đúng khi tập các cột $i$ với $i$ chẵn nằm trong $U$. Nếu không, tập các $i$ lẻ nằm trong $U$, và $d$ thỏa $\exists y \, (S(y + y) = x)$.
:::

::: solution exr:lsk-los-forall
Viết $X = \| \psi[\vec{a}] \|$ và $Y = \| \chi[\vec{a}] \|$. Khi đó $\| (\psi \to \chi)[\vec{a}] \| = (I \setminus X) \cup Y$. Theo tính chất về hợp và phần 4, tập này nằm trong $U$ đúng khi $X \notin U$ hoặc $Y \in U$, mà theo giả thiết quy nạp nghĩa là $\psi$ sai hoặc $\chi$ đúng trong siêu tích. Với $\leftrightarrow$, tập đó là $(X \cap Y) \cup ((I \setminus X) \cap (I \setminus Y))$, tập này nằm trong $U$ đúng khi $X$ và $Y$ cùng nằm trong $U$ hoặc cùng không nằm trong $U$. Với $\forall y \, \psi$, gọi $Z$ là tập các $i$ sao cho $\psi$ đúng tại $\vec{a}(i)$ và mỗi $b \in A_i$. Nếu $Z \in U$, thì với mỗi $b$ trong tích, $\| \psi[\vec{a}, b] \| \supseteq Z$ nằm trong $U$, nên $\psi$ đúng tại $[b]$ với mỗi $[b]$. Nếu $Z \notin U$, thì $I \setminus Z \in U$. Chọn $b(i) \in A_i$ với $\psi$ sai tại $\vec{a}(i), b(i)$ khi $i \notin Z$, và $b(i)$ bất kỳ khi $i \in Z$. Khi đó $\| \psi[\vec{a}, b] \|$ không giao với $I \setminus Z$, nên nó không nằm trong $U$, và $\psi$ sai tại $[b]$. Các trường hợp $\neg$, $\to$, $\leftrightarrow$ và $\forall$ dùng phần 4, và chúng hỏng với một lọc không phải là siêu lọc.
:::

::: solution exr:lsk-automorphisms
Cho $\mathfrak{B} \models \varphi[a_1, \dots, a_n, b]$ với $a_i \in A$ và $b \in B$. Cho $h$ giữ cố định $F = \{ a_1, \dots, a_n \}$ với $h(b) \in A$. Theo @thm:fol-isomorphism-invariance, $\mathfrak{B} \models \varphi[a_1, \dots, a_n, h(b)]$, nên tiêu chuẩn Tarski-Vaught đúng. @ex:lsk-q-in-r dựng các ánh xạ $h$ như vậy cho $(\mathbb{Q}, <) \subseteq (\mathbb{R}, <)$, và lời giải của @exr:lsk-q-substructures làm điều đó cho các tập con của $\mathbb{Q}$.
:::

::: solution exr:lsk-elementary-union
Mỗi bộ của $A$ nằm trong một $A_k$, nên $\mathfrak{A}$ xác định tốt, và $\mathfrak{A}_k \subseteq \mathfrak{A}$. Theo @prop:lsk-elementary-chain, $\mathfrak{A}_k \preccurlyeq \mathfrak{A}_m$ với $k \leq m$. Chứng minh khẳng định cho mọi $k$ cùng một lúc, bằng quy nạp theo $\varphi$. Công thức nguyên tử suy ra từ @prop:fol-substructure-qf, và các phép nối suy ra từ giả thiết quy nạp. Cho $\varphi = \exists y \, \psi$ và $\vec{a}$ trong $A_k$. Một nhân chứng trong $A_k$ cho $\mathfrak{A}_k$ là một nhân chứng cho $\mathfrak{A}$ theo giả thiết quy nạp. Nếu $\mathfrak{A} \models \psi[\vec{a}, b]$ với $b \in A_m$, $m \geq k$, thì $\mathfrak{A}_m \models \psi[\vec{a}, b]$ theo giả thiết quy nạp, nên $\mathfrak{A}_m \models \varphi[\vec{a}]$, và $\mathfrak{A}_k \models \varphi[\vec{a}]$ vì $\mathfrak{A}_k \preccurlyeq \mathfrak{A}_m$. Trường hợp $\forall$ suy ra theo cùng cách với $\neg \exists y \, \neg \psi$.
:::

::: solution exr:lsk-finite-below
Giả sử $T$ là một tập như vậy. Khi đó $(\mathbb{N}, <)$ là một mô hình của $T$. Thêm các hằng $c, c_0, c_1, \dots$ và các câu $c_i < c$ và $\neg c_i = c_j$ với $i \neq j$. Một phần hữu hạn có một mô hình $(\mathbb{N}, <)$ với một giá trị lớn cho $c$. Một mô hình của cả tập có một phần tử có vô hạn phần tử nằm dưới nó, mâu thuẫn. Một thứ tự tuyến tính trong đó mỗi phần tử chỉ có hữu hạn phần tử nằm dưới nó là một thứ tự tốt. Trong một tập con không rỗng, lấy một phần tử $x$. Phần tử nhỏ nhất trong hữu hạn phần tử của tập con nằm tại hoặc dưới $x$ là phần tử nhỏ nhất của tập con. Chiều ngược lại không đúng: $\mathbb{N}$ thêm một phần tử nằm trên mọi số là một thứ tự tốt, và phần tử mới có vô hạn phần tử nằm dưới nó.
:::

::: solution exr:lsk-connected
Giả sử các mô hình của $T$ là các đồ thị liên thông. Cho $\delta_0$ là $\neg c = d$, $\delta_1$ là $\neg E(c, d)$, và với $n \geq 2$ cho $\delta_n$ là
$$ \neg \exists x_1 \cdots \exists x_{n - 1} \, (E(c, x_1) \wedge E(x_1, x_2) \wedge \dots \wedge E(x_{n - 1}, d)) . $$
Một tập con hữu hạn của $T \cup \{ \delta_n : n \geq 0 \}$ chỉ chứa $\delta_n$ với $n \leq m$. Lấy đường đi có các đỉnh $0, 1, \dots, m + 1$ và các cạnh giữa $i$ và $i + 1$, với $c = 0$ và $d = m + 1$. Nó liên thông, và một lối đi độ dài $n$ từ $0$ đi nhiều nhất $n$ bước, nên nó không tới được $m + 1$ khi $n \leq m$. Theo tính compact, cả tập có một mô hình. Theo giả thiết nó là một đồ thị liên thông, nhưng không lối đi nào nối $c$ với $d$, mâu thuẫn.
:::

::: solution exr:lsk-los
Các công thức $(\psi \vee \chi)$, $(\psi \to \chi)$, $(\psi \leftrightarrow \chi)$ và $\forall y \, \psi$ tương đương với $\neg (\neg \psi \wedge \neg \chi)$, $\neg (\psi \wedge \neg \chi)$, hội của hai phép kéo theo, và $\neg \exists y \, \neg \psi$. Các công thức tương đương có cùng tập $\| \cdot \|$ và cùng chân trị trong siêu lũy thừa. Vậy chỉ cần chứng minh khẳng định cho các công thức dựng bằng $\neg$, $\wedge$ và $\exists$, và chứng minh của @thm:lsk-los xử lý ba trường hợp này. Với siêu lũy thừa, mỗi cột là $\mathfrak{B}$, nên các tập là $\{ i : \mathfrak{B} \models \varphi[a_1(i), \dots, a_n(i)] \}$.
:::

::: solution exr:lsk-skolem
Đặt $J_0 = \mathbb{N}$. Nếu $J_k \cap S_k$ vô hạn, đặt $J_{k + 1} = J_k \cap S_k$, còn nếu không, đặt $J_{k + 1} = J_k \setminus S_k$, tập này vô hạn. Chọn $j_k \in J_{k + 1}$ với $j_k > j_{k - 1}$, và đặt $J = \{ j_0, j_1, \dots \}$. Với mỗi $k$, các phần tử $j_m$ với $m \geq k$ nằm trong $J_{k + 1}$, nên hoặc mọi phần tử của $J$ trừ hữu hạn phần tử nằm trong $S_k$, hoặc mọi phần tử trừ hữu hạn phần tử nằm ngoài nó. Gọi một tập trong danh sách là lớn khi nó chứa mọi phần tử của $J$ trừ hữu hạn phần tử. Với các tập trong danh sách, đúng một trong hai tập, tập đó và phần bù của nó, là lớn, và giao của hai tập lớn là lớn. Chứng minh của @thm:lsk-los dùng các tính chất này. Nó cần danh sách chứa mỗi tập $\| \varphi[f_1, \dots, f_n] \|$ mà phép quy nạp gặp, và cần các nhân chứng của trường hợp $\exists$ chọn được trong số các hàm. Các nhân chứng nhỏ nhất cho những hàm như vậy, và chỉ có đếm được công thức và hàm xuất hiện.
:::

::: solution exr:lsk-lowenheim
Đặt $C = \{ b_0, g(b_0), g(g(b_0)), \dots \}$. Nó đếm được, vì là ảnh của $\mathbb{N}$. Ngôn ngữ chỉ có ký hiệu quan hệ, nên $C$ là miền của một cấu trúc con $\mathfrak{C}$. Với $c \in C$, ta cũng có $g(c) \in C$, và $\mathfrak{B} \models \varphi[c, g(c)]$. Vì $\varphi$ không có lượng từ, $\mathfrak{C} \models \varphi[c, g(c)]$ theo @prop:fol-substructure-qf. Vậy $\mathfrak{C} \models \sigma$. Với $\forall x \, \forall y \, \exists z \, \varphi$, lấy $g \colon B^2 \to B$ và các giai đoạn $C_0 = \{ b_0 \}$ và $C_{k + 1} = C_k \cup \{ g(c, c') : c, c' \in C_k \}$. Hợp này đếm được và cùng lập luận đó áp dụng được. Cũng như vậy, mỗi câu $\forall x_1 \cdots \forall x_n \, \exists y \, \varphi$ với $\varphi$ không có lượng từ, và mỗi hội hữu hạn các câu như vậy, có một mô hình đếm được nếu nó có một mô hình.
:::
