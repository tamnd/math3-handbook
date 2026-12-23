---
title: "Phức hoàn hảo"
source: content/A10-homological-algebra/12-derived-categories/08-dcat-perfect.md
source_hash: "bd591537"
translator: agent
reviewed_by: ""
---

## Các vật nhỏ trong một phạm trù lớn

Các vật của $\mathsf{D}(R)$ có thể rất lớn. Vật nào trong số chúng là hữu hạn? Có hai câu trả lời, một câu dùng các môđun và một câu chỉ dùng các cấu xạ.

::: definition def:dcat-perfect (Phức hoàn hảo) {lean="none: Mathlib không có các phức hoàn hảo"}
Một **phức hoàn hảo** là một vật của $\mathsf{D}(R)$ đẳng cấu với một phức bị chặn gồm các $R$-môđun xạ ảnh hữu hạn sinh.
:::

Câu trả lời dùng các cấu xạ là vật compact của @def:tria-compact. Nó không nhắc đến môđun, nên mọi tương đương $\mathsf{D}(R) \to \mathsf{D}(S)$ đều bảo toàn nó. Ta sẽ thấy hai câu trả lời trùng nhau (@thm:dcat-perfect). Hai bổ đề chuẩn bị cho nửa khó hơn.

::: lemma lem:dcat-cells (Các ô) {lean="none: phát biểu dùng các phức hoàn hảo, mà Mathlib không có"}
Mọi $X$ trong $\mathsf{D}(R)$ đẳng cấu với một phức $P$ gồm các môđun tự do có các phức con $0 = F_0 \subseteq F_1 \subseteq F_2 \subseteq \cdots$ với hợp là $P$, sao cho mỗi $F_n/F_{n-1}$ là một phức môđun tự do có vi phân bằng không.
:::

::: proof
Ta dựng $F_n$ cùng với các cấu xạ phức $f_n\colon F_n \to X$, trong đó $f_{n+1}$ mở rộng $f_n$. Cho $C$ là nón của $f_n$. Với mỗi $i$, lấy một phần tử cơ sở $e_c$ cho mỗi đối chu trình $c = (z, x) \in Z^{i-1}(C) \subseteq F_n^i \oplus X^{i-1}$, tức là với $dz = 0$ và $f_n(z) + dx = 0$. Đặt $e_c$ vào bậc $i - 1$ của $F_{n+1}$, với $de_c = -z$ và $f_{n+1}(e_c) = x$. Với $n = 0$ mọi đối chu trình $x$ của $X$ đều xuất hiện, nên $f_1$ là toàn ánh trên đối đồng điều, và mọi $f_n$ sau đó cũng vậy. Nếu lớp của $z \in Z^i(F_n)$ đi đến $0$ trong $H^i(X)$, thì $f_n(z) = -dx$ với một $x$ nào đó, và $z = -de_c$ là một đối bờ trong $F_{n+1}$. Vậy hợp $P \to X$ là đơn ánh trên đối đồng điều, và nó là một tựa đẳng cấu.
:::

Các phần tử cơ sở $e_c$ là các *ô* của $P$. Vì $de$ là một tổ hợp của hữu hạn ô thuộc các tầng thấp hơn, quy nạp theo tầng cho thấy mỗi ô nằm trong một phức con được sinh bởi hữu hạn ô. Ta gọi một phức con như vậy là hữu hạn. Nó là một phức bị chặn gồm các môđun tự do hữu hạn sinh.

::: lemma lem:dcat-summand (Hạng tử trực tiếp) {lean="none: phát biểu dùng các phức hoàn hảo, mà Mathlib không có"}
Một hạng tử trực tiếp của một phức hoàn hảo trong $\mathsf{D}(R)$ là hoàn hảo.
:::

::: proof
Cho $X \oplus Y \cong P$, trong đó $P$ là một phức gồm các môđun xạ ảnh hữu hạn sinh ở các bậc $a, \dots, m$. Ta dùng quy nạp theo $m - a$. Nếu $m = a$, thì $X \cong H^m(X)[-m]$, và $H^m(X)$ là một hạng tử trực tiếp của $P^m$. Vậy $X$ là hoàn hảo.

Cho $m > a$. Môđun $H^m(P) = H^m(X) \oplus H^m(Y)$ là một môđun thương của $P^m$. Vậy có các ánh xạ $R^s \to H^m(X)$ và $R^t \to H^m(Y)$ là toàn ánh. Chúng là các cấu xạ $R^s[-m] \to X$ và $R^t[-m] \to Y$, với các vật thứ ba $X_1$ và $Y_1$. Tổng $X_1 \oplus Y_1$ là nón của một cấu xạ phức $R^{s+t}[-m] \to P$. Nón này là
$$ P^a \to \cdots \to P^{m-2} \to P^{m-1} \oplus R^{s+t} \to P^m , $$
và ánh xạ cuối của nó là toàn ánh. Vậy ánh xạ này chẻ ra, và hạt nhân $K$ của nó là hữu hạn sinh và xạ ảnh. Nón tựa đẳng cấu với $P^a \to \cdots \to P^{m-2} \to K$, phức này kết thúc ở bậc $m - 1$. Theo giả thiết quy nạp $X_1$ là hoàn hảo. Bây giờ $X$ là vật thứ ba của một cấu xạ $X_1[-1] \to R^s[-m]$ giữa các phức hoàn hảo. Theo @prop:dcat-hom đây là một cấu xạ phức gồm các môđun xạ ảnh, và nón của nó là hoàn hảo.
:::

::: theorem thm:dcat-perfect (Hoàn hảo nghĩa là compact) {lean="none: phát biểu dùng các phức hoàn hảo, mà Mathlib không có"}
Một phức $X$ là hoàn hảo đúng khi nó là một vật compact của $\mathsf{D}(R)$.
:::

::: proof
*Một phức hoàn hảo là compact.* Ta có $\operatorname{Hom}_{\mathsf{D}(R)}(R, X) = H^0(X)$, và đối đồng điều giao hoán với tổng trực tiếp. Vậy $R$ là compact, và các dịch chuyển của nó, các tổng hữu hạn của chúng cùng các hạng tử trực tiếp của các tổng này cũng vậy. Theo bổ đề năm, vật thứ ba của một tam giác phân biệt là compact nếu hai vật kia là compact. Một phức bị chặn gồm các môđun xạ ảnh hữu hạn sinh được tạo từ các số hạng của nó bằng hữu hạn tam giác như vậy.

*Một phức compact là hoàn hảo.* Cho $X$ là compact và cho $F_n$ và $P \cong X$ như trong @lem:dcat-cells. Dãy $0 \to \bigoplus F_n \to \bigoplus F_n \to P \to 0$ như trong @eq:dcat-telescope cho thấy $P$ là đối giới hạn đồng luân của các $F_n$. Theo @prop:tria-hocolim đẳng cấu $X \to P$ phân tích qua một $F_n$ nào đó. Ta khẳng định: *mọi cấu xạ $g\colon X \to F_n$ phân tích qua một phức con hữu hạn của $F_n$*. Điều này đúng với mỗi phức có $n$ tầng ô, và ta dùng quy nạp theo $n$. Với $n = 0$ điều này rõ ràng.

Hợp thành $X \to F_n \to F_n/F_{n-1}$ đi vào một tổng trực tiếp của các dịch chuyển của $R$. Vì $X$ là compact, hữu hạn hạng tử là đủ. Cho $E \subseteq F_n$ là một phức con hữu hạn chứa các ô của những hạng tử này, và đặt $E' = E \cap F_{n-1}$. Hợp thành $X \to F_n/E \to F_n/(E + F_{n-1})$ bằng $0$. Vậy $X \to F_n/E$ phân tích qua $(E + F_{n-1})/E \cong F_{n-1}/E'$. Đây là một phức có $n - 1$ tầng ô. Theo giả thiết quy nạp, cấu xạ đến nó phân tích qua $E''/E'$ với một phức con hữu hạn $E''$ của $F_{n-1}$ chứa $E'$. Vậy hợp thành $X \to F_n \to F_n/(E + E'')$ bằng $0$, và $g$ phân tích qua phức con hữu hạn $E + E''$.

Vậy đẳng cấu $X \to P$ phân tích qua một phức con hữu hạn $E$ của $P$, và $1_X$ phân tích thành $X \to E \to X$. Theo @prop:tria-mono-splits và @exr:tria-split, $X$ là một hạng tử trực tiếp của $E$, và theo @lem:dcat-summand nó là hoàn hảo.
:::

@fig:dcat-perfect cho thấy vị trí của các phức hoàn hảo trong số mọi phức nhóm abel.

::: figure fig:dcat-perfect {fig=a10-dcat-perfect width=0.95}
Ba cỡ của các phức nhóm abel, với các ví dụ. Các phức hoàn hảo là những phức chỉ có hữu hạn nhóm đối đồng điều khác $0$, và mọi nhóm này đều hữu hạn sinh. Vùng tiếp theo cho phép các nhóm lớn ở hữu hạn bậc, và vùng cuối gồm mọi phức.
:::

::: example ex:dcat-perfect (Nhóm cấp hai trên hai vành)
Trên $\mathbb{Z}$ môđun $\mathbb{Z}/2$ là hoàn hảo, vì nó đẳng cấu với $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$. Trên $\mathbb{Z}/4$ thì không. Nếu $P$ là một phức bị chặn gồm các môđun xạ ảnh, thì $\operatorname{Hom}(P, \mathbb{Z}/2[n]) = 0$ với mọi $n$ đủ lớn. Nhưng $\operatorname{Ext}_{\mathbb{Z}/4}^n(\mathbb{Z}/2, \mathbb{Z}/2) \neq 0$ với mọi $n \geq 0$. Phức $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ của @ex:dcat-z4-complex là hoàn hảo, còn hai môđun đối đồng điều của nó thì không.
:::

Trên một vành Noether trái, một ví dụ như vậy cần chiều toàn cục vô hạn.

::: proposition prop:dcat-perfect-finite (Các vành có chiều toàn cục hữu hạn) {lean="none: phát biểu dùng các phức hoàn hảo, mà Mathlib không có"}
Cho $R$ là vành Noether trái có chiều toàn cục hữu hạn. Một phức $X$ là hoàn hảo đúng khi $\bigoplus_i H^i(X)$ là hữu hạn sinh.
:::

::: proof
Đối đồng điều của một phức hoàn hảo là bị chặn và hữu hạn sinh, vì $R$ là Noether. Ngược lại, cho $P \to X$ là giải thức của @prop:dcat-finitely-generated, với $H^i(P) = 0$ với $i < n$. Phức $\cdots \to P^{n-1} \to P^n$ là một giải thức của $M = P^n/B^n(P)$. Cho $g$ là chiều toàn cục. Theo @thm:resl-syzygy môđun $L = P^{n-g}/B^{n-g}(P)$ là xạ ảnh. Vậy $P \to (L \to P^{n-g+1} \to \cdots)$ là một tựa đẳng cấu đến một phức bị chặn gồm các môđun xạ ảnh hữu hạn sinh.
:::

Mệnh đề này áp dụng cho $\mathbb{Z}$, và cho $k[x_1, \dots, x_n]$ theo định lý syzygy của Chương 5. Với $\mathbb{Z}/4$ nó sai, và thương Verdier của $\mathsf{D}^b(\mathsf{mod}_{\mathbb{Z}/4})$ theo các phức hoàn hảo khác $0$.

::: check chk:dcat-perfect
1. $\bigoplus_{n \geq 0} \mathbb{Z}[n]$ có là một phức nhóm abel hoàn hảo không?
2. Cho $R$ là một trường. Những phức nào là hoàn hảo?
3. Cho $X$ là hoàn hảo và cho $Y$ là một môđun. Vì sao $\operatorname{Hom}_{\mathsf{D}(R)}(X, Y[n]) = 0$ với mọi $n$ trừ hữu hạn giá trị?
:::
