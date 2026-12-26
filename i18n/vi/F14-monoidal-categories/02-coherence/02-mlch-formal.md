---
title: Cấu xạ hình thức
source: content/F14-monoidal-categories/02-coherence/02-mlch-formal.md
source_hash: "d5835584"
translator: agent
reviewed_by: ""
---

"Mọi biểu đồ gồm các phép kết hợp và các phép đơn vị đều giao hoán." Phát biểu này có đúng như nó được viết không? Cho $\mathcal{C}$ là một phạm trù trong đó $(A \otimes A) \otimes A$ và $A \otimes (A \otimes A)$ tình cờ là cùng một vật. Khi đó $\alpha_{A, A, A}$ và ánh xạ đồng nhất là hai cấu xạ từ vật này tới chính nó, và không có gì buộc chúng bằng nhau. Trong @sec:mlch-limits ta sẽ thấy một phạm trù ở đó chúng khác nhau. Vậy một phát biểu chính xác phải nói về các biểu thức $(a \otimes a) \otimes a$ và $a \otimes (a \otimes a)$, luôn khác nhau, chứ không nói về các vật.

## Từ

::: definition def:mlch-word (Từ, dãy chữ, dạng chuẩn)
Cho $S$ là một tập hợp. Các *từ* trên $S$ là các biểu thức mà ta nhận được theo các quy tắc sau. Mỗi $s \in S$ là một từ, và ký hiệu $I$ là một từ. Nếu $v$ và $w$ là các từ, thì $(v \otimes w)$ là một từ. *Dãy chữ* $\bar v$ của một từ $v$ là dãy hữu hạn gồm các chữ trong $S$ của nó, đọc từ trái sang phải. Vậy
$$ \bar s = s , \qquad \bar I = () , \qquad \overline{v \otimes w} = \bar v \, \bar w , $$
trong đó $()$ là dãy rỗng và $\bar v \, \bar w$ là dãy $\bar v$ rồi tới dãy $\bar w$. Với một dãy hữu hạn $p$ các chữ, *dạng chuẩn* $r(p)$ là từ có
$$ r(()) = I , \qquad r(s) = s , \qquad r(s \, p) = s \otimes r(p) \quad \text{với } p \neq () . $$
:::

Ta bỏ cặp dấu ngoặc ngoài cùng. Dạng chuẩn của dãy $a, b, c, d$ là $a \otimes (b \otimes (c \otimes d))$. Một chữ có thể xuất hiện nhiều lần trong một từ. @fig:mlch-words vẽ một từ như một cây. Dãy chữ quên cây và các ký hiệu $I$, và giữ thứ tự của các chữ.

::: figure fig:mlch-words {fig=f14-mlch-words width=0.95}
Một từ và dãy chữ của nó. Bên trái: từ $((I \otimes a) \otimes (b \otimes I)) \otimes c$ vẽ thành một cây, với một nút cho mỗi $\otimes$. Ta đọc các chữ ở đầu các nhánh từ trái sang phải và bỏ hai vật đơn vị. Bên phải: dạng chuẩn của cùng dãy chữ đó, $a \otimes (b \otimes c)$.
:::

## Phạm trù monoidal tự do

Về các cấu xạ, ta lấy mọi biểu thức mà các ánh xạ $\alpha$, $\lambda$ và $\rho$ có thể tạo thành, và ta chỉ đồng nhất hai biểu thức khi các tiên đề buộc ta làm thế.

::: definition def:mlch-free (Phạm trù monoidal tự do)
Cho $S$ là một tập hợp. Các *biểu thức hình thức* trên $S$ được lập như sau, mỗi biểu thức có một nguồn và một đích trong số các từ trên $S$. Với mọi từ $u$, $v$ và $w$ có các biểu thức
$$ 1_v \colon v \to v , \quad \alpha_{u, v, w} \colon (u \otimes v) \otimes w \to u \otimes (v \otimes w) , \quad \lambda_v \colon I \otimes v \to v , \quad \rho_v \colon v \otimes I \to v , $$
và $\alpha_{u, v, w}^{-1}$, $\lambda_v^{-1}$ và $\rho_v^{-1}$ theo chiều ngược lại. Nếu $f \colon u \to v$ và $g \colon v \to w$ là các biểu thức, thì $g \circ f \colon u \to w$ là một biểu thức. Nếu $f \colon v \to w$ và $f' \colon v' \to w'$ là các biểu thức, thì $f \otimes f' \colon v \otimes v' \to w \otimes w'$ là một biểu thức.

Cho $\sim$ là quan hệ tương đương nhỏ nhất trên các biểu thức có cùng nguồn và cùng đích sao cho

1. nó tương thích với $\circ$ và $\otimes$: từ $f \sim g$ và $f' \sim g'$ suy ra $f' \circ f \sim g' \circ g$ và $f \otimes f' \sim g \otimes g'$, mỗi khi các biểu thức này được xác định;
2. nó chứa các luật của một phạm trù, hai quy tắc làm cho $\otimes$ là một hàm tử, và các đẳng thức làm cho $\alpha^{-1}$, $\lambda^{-1}$ và $\rho^{-1}$ là các nghịch đảo;
3. nó chứa tính tự nhiên của $\alpha$, $\lambda$ và $\rho$, ngũ giác @eq:mcc-pentagon và tam giác @eq:mcc-triangle.

**Phạm trù monoidal tự do** $\mathcal{F}(S)$ có các vật là các từ trên $S$ và các cấu xạ là các lớp biểu thức. Ta gọi các cấu xạ của nó là các *cấu xạ hình thức*.
:::

Theo quy tắc 1, các phép toán $\circ$ và $\otimes$ được định nghĩa trên các lớp, và theo quy tắc 2 và 3, mọi tiên đề của một phạm trù monoidal được thỏa mãn. Vậy $\mathcal{F}(S)$ là một phạm trù monoidal. Mỗi cấu xạ hình thức là một đẳng cấu, vì mỗi biểu thức chỉ có các phần khả nghịch.

Định nghĩa này giống định nghĩa của một nhóm bằng các phần tử sinh và các hệ thức. Ta mô tả được mọi ánh xạ đi ra từ $\mathcal{F}(S)$, nhưng ta chưa thấy được những biểu thức nào bằng nhau. Nhắc lại rằng một [[monoidal-functor|hàm tử monoidal]] là ngặt nếu $\varphi$ và $\varphi_0$ là các ánh xạ đồng nhất (@def:mcc-monoidal-functor).

::: proposition prop:mlch-free (Tính chất phổ dụng của phạm trù monoidal tự do)
Cho $\mathcal{C}$ là một phạm trù monoidal, và chọn một vật $X_s$ của $\mathcal{C}$ cho mỗi $s \in S$. Khi đó có đúng một hàm tử monoidal ngặt $\operatorname{ev}_X \colon \mathcal{F}(S) \to \mathcal{C}$ thỏa mãn $\operatorname{ev}_X(s) = X_s$ với mọi $s \in S$.
:::

::: proof
Một hàm tử monoidal ngặt $E$ thỏa mãn $E(I) = I$ và $E(v \otimes w) = E(v) \otimes E(w)$. Bằng quy nạp theo độ dài của một từ, các giá trị $X_s$ xác định $E$ trên các vật. Các đẳng thức của @def:mcc-monoidal-functor với các ánh xạ đồng nhất làm $\varphi$ và $\varphi_0$ nói rằng $E(\alpha_{u, v, w}) = \alpha_{E(u), E(v), E(w)}$, và cũng như vậy cho $\lambda$ và $\rho$. Vậy $E$ được xác định trên các phần tử sinh, và do đó trên mọi biểu thức, vì $E(g \circ f) = E(g) \circ E(f)$ và $E(f \otimes g) = E(f) \otimes E(g)$. Điều này chứng minh tính duy nhất.

Để chứng minh sự tồn tại, ta lấy các đẳng thức này làm định nghĩa của $E$ trên các từ và trên các biểu thức. Gọi hai biểu thức là tương đương nếu $E$ có cùng giá trị trên chúng. Quan hệ này tương thích với $\circ$ và $\otimes$, và nó chứa các tiên đề, vì chúng đúng trong $\mathcal{C}$. Vậy nó chứa quan hệ nhỏ nhất $\sim$ thuộc loại này, và $E$ được định nghĩa trên các lớp. Nó giữ hợp thành, các ánh xạ đồng nhất và mọi ánh xạ cấu trúc, nên nó là một hàm tử monoidal ngặt.
:::

Ta viết $v(X)$ cho vật $\operatorname{ev}_X(v)$ và $f(X)$ cho cấu xạ $\operatorname{ev}_X(f)$. Với từ $v = (a \otimes b) \otimes I$, ta có $v(X) = (X_a \otimes X_b) \otimes I$.

Bây giờ ta có thể nói định lý bàn về những biểu đồ nào. Một **biểu đồ hình thức** trong $\mathcal{C}$ là ảnh của một biểu đồ trong một $\mathcal{F}(S)$ nào đó qua một hàm tử $\operatorname{ev}_X$. Nói bằng lời: mỗi vật của biểu đồ đi kèm một từ có dấu ngoặc. Mỗi mũi tên được lập từ $\alpha$, $\lambda$, $\rho$, các nghịch đảo của chúng và các ánh xạ đồng nhất bằng $\circ$ và $\otimes$. Sau một mũi tên kết thúc ở một từ chỉ có thể là một mũi tên bắt đầu ở cùng từ đó.

::: example ex:mlch-two-formal-routes (Hai đường đi hình thức)
Cho $v = ((I \otimes a) \otimes (b \otimes I)) \otimes c$, từ của @fig:mlch-words. Dãy chữ của nó là $a, b, c$, và dạng chuẩn của nó là $a \otimes (b \otimes c)$. Một đường đi bỏ các vật đơn vị trước:
$$ ((I \otimes a) \otimes (b \otimes I)) \otimes c \xrightarrow{(\lambda_a \otimes \rho_b) \otimes 1} (a \otimes b) \otimes c \xrightarrow{\alpha_{a, b, c}} a \otimes (b \otimes c) . $$
Đường đi kia dời các dấu ngoặc trước và gặp vật đơn vị thứ hai ở giữa một bộ ba:
$$ \begin{aligned} v &\xrightarrow{\alpha} (I \otimes a) \otimes ((b \otimes I) \otimes c) \xrightarrow{\lambda_a \otimes 1} a \otimes ((b \otimes I) \otimes c) \\ &\xrightarrow{1 \otimes \alpha_{b, I, c}} a \otimes (b \otimes (I \otimes c)) \xrightarrow{1 \otimes (1 \otimes \lambda_c)} a \otimes (b \otimes c) . \end{aligned} $$
Chúng là cùng một cấu xạ hình thức. Theo tam giác, $(1_b \otimes \lambda_c) \circ \alpha_{b, I, c} = \rho_b \otimes 1_c$. Vậy đường đi thứ hai là $(\lambda_a \otimes (\rho_b \otimes 1_c)) \circ \alpha_{I \otimes a, b \otimes I, c}$. Theo tính tự nhiên của $\alpha$, cấu xạ này là $\alpha_{a, b, c} \circ ((\lambda_a \otimes \rho_b) \otimes 1_c)$, tức đường đi thứ nhất.
:::

## Phạm trù monoidal ngặt

::: definition def:mlch-strict (Phạm trù monoidal ngặt)
Một **phạm trù monoidal ngặt** là một phạm trù monoidal trong đó mỗi $\alpha_{A, B, C}$, mỗi $\lambda_A$ và mỗi $\rho_A$ là một cấu xạ đồng nhất.
:::

Khi đó $(A \otimes B) \otimes C = A \otimes (B \otimes C)$ và $I \otimes A = A = A \otimes I$ như các vật, và theo tính tự nhiên, các đẳng thức ấy cũng đúng cho các cấu xạ. Ngược lại, cho $\otimes \colon \mathcal{D} \times \mathcal{D} \to \mathcal{D}$ là một hàm tử và $I$ là một vật sao cho các đẳng thức này đúng cho các vật và cho các cấu xạ. Khi đó $\mathcal{D}$ với các ánh xạ đồng nhất làm ánh xạ cấu trúc là một phạm trù monoidal ngặt. Các ma trận với tích Kronecker và các hàm tử $\mathcal{C} \to \mathcal{C}$ của một phạm trù nhỏ với phép hợp thành là các ví dụ.

Trong một phạm trù monoidal ngặt ta có thể viết $X_1 \otimes X_2 \otimes \dots \otimes X_n$ không có dấu ngoặc. Vật $v(X)$ chỉ phụ thuộc vào dãy chữ của $v$, và mỗi $f(X)$ là một ánh xạ đồng nhất. Vậy mỗi biểu đồ hình thức giao hoán ở đó, vì một lý do tầm thường.

::: check chk:mlch-formal
1. Tìm dãy chữ và dạng chuẩn của $(I \otimes I) \otimes (a \otimes (b \otimes a))$.
2. Cho $S = \{a\}$. Những từ nào của $\mathcal{F}(S)$ có dãy chữ $a$ và có nhiều nhất một ký hiệu $I$?
3. Có cấu xạ hình thức nào từ $a \otimes b$ tới $b \otimes a$ không?
4. Trong một phạm trù monoidal, cho $X \otimes X = X$. Biểu đồ gồm hai mũi tên $\alpha_{X, X, X}$ và $1_X$ từ $X$ tới $X$ có là hình thức không?
:::
