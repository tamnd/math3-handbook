---
title: "Đồ thị cung và đồ thị đường cong"
source: content/G17-geometric-group-theory/10-mapping-class-groups/08-mcgs-graphs.md
source_hash: "501df60e"
translator: agent
reviewed_by: ""
---

Nhóm lớp ánh xạ tác động lên các đồ thị có đỉnh là các đường cong hoặc các cung. Với các cung, ta chứng minh rằng đồ thị là hyperbolic, với một hằng số chung cho mọi mặt, theo Hensel, Przytycki và Webb [@henselprzytyckiwebb2015].

Cho $S$ là mặt đóng với một tập khác rỗng $P$ gồm các điểm đánh dấu. Một cung có các đầu mút trong $P$, có thể cả hai ở cùng một điểm, và phần trong của nó được nhúng trong $S \setminus P$. Nó là *cốt yếu* nếu nó không là biên của một đĩa không có điểm đánh dấu bên trong. Cho $F$ là $S$ với một lỗ nhỏ tại mỗi điểm đánh dấu. Trong $F$, một cung có các đầu mút trên $\partial F$, và các phép đẳng luân có thể trượt các đầu mút dọc theo các đường tròn.

::: definition def:mcgs-arc-graph (Đồ thị cung)
**Đồ thị cung** $\mathcal{A}(S)$ có các đỉnh là các lớp đẳng luân của những cung cốt yếu. Hai lớp khác nhau được nối bằng một cạnh có độ dài $1$ nếu chúng có các đại diện rời nhau trong $F$. Ta viết $d$ cho khoảng cách.
:::

Mặt cầu có một điểm đánh dấu không có cung cốt yếu nào, và mặt cầu có hai điểm đánh dấu có đúng một lớp. Trong mọi trường hợp khác, $\chi(F) < 0$. Khi đó phủ phổ dụng $\tilde F$ là một đĩa đóng bỏ đi một phần của đường tròn biên, và biên của nó gồm các đường.

Hai cung hoành có các đầu mút khác nhau là căng với nhau nếu chúng không có đa giác hai đỉnh và không có *nửa đa giác hai đỉnh* (half-bigon). Đây là một đĩa trong $F$ được giới hạn bởi một mảnh của mỗi cung và một đoạn của $\partial F$, trong đó hai mảnh chỉ gặp nhau tại một đỉnh.

::: lemma lem:mcgs-arcs-tight (Các cung căng với nhau) {lean="none: not in Mathlib"}
1. Có thể làm cho hữu hạn cung cốt yếu đôi một căng với nhau bằng các phép đẳng luân.
2. Cho $a, b$ là các cung cốt yếu căng với nhau. Một nâng của $a$ và một nâng của $b$ gặp nhau nhiều nhất một lần. Nếu chúng gặp nhau, thì bốn đầu mút của chúng nằm trên bốn đường khác nhau của $\partial \tilde F$.
3. Các cung căng với nhau mà đẳng luân với các cung rời nhau thì rời nhau.
:::

::: proof
1. Chứng minh của @lem:mcgs-tight-family dùng được với các đa giác hai đỉnh và các nửa đa giác hai đỉnh. Một cung thứ ba đi xuyên qua một đa giác nhỏ nhất từ cạnh cung này đến cạnh cung kia hoặc đến $\partial F$. Nếu không, nó cắt ra một đa giác nhỏ hơn, hoặc nó không cốt yếu.
2. Các đầu mút của một nâng nằm trên hai đường khác nhau, vì cung là cốt yếu. Giả sử hai nâng gặp nhau hai lần, hoặc gặp nhau và có các đầu mút trên một đường chung. Khi đó có một đĩa $D$ trong $\tilde F$ như sau. Nó được giới hạn bởi một mảnh $\alpha$ của một nâng của $a$, một mảnh $\beta$ của một nâng của $b$, và có thể một đoạn $\epsilon$ của $\partial \tilde F$. Lấy một đĩa nhỏ nhất. Như trước đây, không nâng nào gặp phần trong của $D$, và $D$ và $gD$ có các phần trong rời nhau với mỗi phép biến đổi phủ $g \neq 1$. Không $g$ nào như vậy bảo toàn một nâng của một cung, vì một cung là compact. Nếu $\epsilon$ và $g\epsilon$ chồng lên nhau, thì một đầu mút của một cung nằm bên trong một trong hai đoạn này, hoặc một đầu mút của $a$ là một đầu mút của $b$. Cả hai điều đều bị loại trừ. Vậy $D$ được nhúng trong $F$ và là một đa giác hai đỉnh hoặc nửa đa giác hai đỉnh, mâu thuẫn.
3. Nếu các cung căng với nhau mà cắt nhau, thì có hai nâng cắt nhau, và theo phần 2, mỗi nâng tách các đầu mút của nâng kia. Một phép đẳng luân nâng lên được và bảo toàn các đường chứa các đầu mút. Vậy các cung cắt nhau sau mọi phép đẳng luân.
:::

## Cung kỳ lân

Cho $a$ và $b$ căng với nhau, và chọn một đầu mút $\alpha$ của $a$ và một đầu mút $\beta$ của $b$. Ta viết $[x, y]_a$ cho mảnh của $a$ giữa $x$ và $y$. Cho $\pi$ là một giao điểm sao cho $a' = [\alpha, \pi]_a$ và $b' = [\pi, \beta]_b$ chỉ gặp nhau tại $\pi$. Khi đó $a' \cup b'$ được gọi là một *cung kỳ lân* (unicorn arc) với đỉnh $\pi$. Nó được nhúng, và theo phần 2 của bổ đề, các đầu mút của một nâng nằm trên các đường khác nhau. Vậy nó là cốt yếu.

Ta sắp thứ tự các cung kỳ lân theo các mảnh của $a$ trong chúng, mảnh dài nhất trước. Nếu mảnh của $a$ trong một cung dài hơn mảnh của $a$ trong một cung khác, thì mảnh của $b$ trong cung thứ nhất ngắn hơn. Đường đi kỳ lân $\mathcal{P}(a, b)$ là dãy $(c_0, c_1, \dots, c_n)$, trong đó $c_0 = a$, $c_n = b$ và $c_1, \dots, c_{n-1}$ là các cung kỳ lân theo thứ tự này. Nó phụ thuộc vào các đầu mút $\alpha, \beta$, mà ta không viết ra, nhưng ngoài ra chỉ phụ thuộc vào các lớp đẳng luân. Thật vậy, thứ tự mà các nâng của $b$ cắt một nâng của $a$ không đổi trong một phép đẳng luân. Đường đi $\mathcal{P}(b, a)$ là đường đi theo chiều ngược lại (@fig:mcgs-unicorn).

::: figure fig:mcgs-unicorn {fig=g17-mcgs-unicorn width=1.0}
Đường đi kỳ lân $(a, c_1, c_2, c_3, b)$ trên một mặt cầu có sáu điểm đánh dấu. (a) Các cung $a$ và $b$. (b) đến (d) Các cung kỳ lân với các đỉnh $\pi_3$, $\pi_2$, $\pi_1$. Các cung liên tiếp có thể được đẩy ra khỏi nhau.
:::

::: lemma lem:mcgs-unicorn (Các đường đi kỳ lân) {lean="none: not in Mathlib"}
Cho $a, b, d$ là các cung cốt yếu đôi một căng với nhau, với các đầu mút đã chọn $\alpha, \beta, \delta$. Ta gọi hai đỉnh là gần nhau nếu chúng bằng nhau hoặc kề nhau.

1. Các cung liên tiếp của $\mathcal{P}(a, b)$ gần nhau.
2. Với $c \in \mathcal{P}(a, b)$, có một đỉnh gần $c$ trong $\mathcal{P}(a, d)$ hoặc trong $\mathcal{P}(d, b)$.
3. Có $c_{ab} \in \mathcal{P}(a, b)$, $c_{bd} \in \mathcal{P}(b, d)$, $c_{ad} \in \mathcal{P}(a, d)$ đôi một gần nhau.
4. Với $0 \leq i < j \leq n$, đường đi $\mathcal{P}(c_i, c_j)$ là $(c_i, c_{i+1}, \dots, c_j)$, hoặc $j = i + 2$ và $c_i, c_j$ gần nhau.
:::

::: proof
1. Cho $c = a' \cup b'$ với đỉnh $\pi$, và đi theo $a$ từ $\alpha$ vượt qua $\pi$. Nếu ta không bao giờ gặp lại $b'$, thì $c$ là $c_1$, và ta có thể đẩy nó ra khỏi $a$. Nếu không, cho $\pi'$ là điểm đầu tiên của $b'$ mà ta gặp. Khi đó $u = [\alpha, \pi']_a \cup [\pi', \beta]_b$ là một cung kỳ lân, và nó là cung đứng ngay trước $c$. Các cung $c$ và $u$ có chung một mảnh ở mỗi đầu, và giữa $\pi$ và $\pi'$ chúng rời nhau. Vậy có thể đẩy $u$ ra khỏi $c$. Do tính đối xứng, $c_{n-1}$ và $b$ gần nhau.

2. Nếu $c \cap d = \emptyset$, lấy $d$. Nếu không, cho $\sigma$ là điểm đầu tiên của $c$ trên $d$, nhìn từ $\delta$. Nếu $\sigma \in a$, thì $[\alpha, \sigma]_a \cup [\sigma, \delta]_d$ là một cung kỳ lân cho $a$ và $d$. Nó rời $c$ tại $\sigma$ và không gặp lại $c$, nên có thể đẩy nó ra khỏi $c$. Nếu $\sigma \in b$, ta được một cung trong $\mathcal{P}(d, b)$.

3. Nếu hai trong ba cung rời nhau, chẳng hạn $a$ và $b$, lấy $a, b, a$ cho $c_{ab}, c_{bd}, c_{ad}$. Nếu có $c_i$ không gặp $d$, lấy $c_i, d, d$. Nếu không, cho $\sigma_i$ là điểm đầu tiên của $c_i$ trên $d$ kể từ $\delta$, và viết $c_i = a_i \cup b_i$. Vì $\sigma_0 \in a$ và $\sigma_n \in b$, có một $i$ với $\sigma_i \in a_i$ và $\sigma_{i+1} \in b_{i+1}$. Do tính đối xứng giữa $a$ và $b$, cho $\sigma_i$ đứng trước $\sigma_{i+1}$ trên đường đi từ $\delta$. Đặt $s = [\delta, \sigma_{i+1}]_d$. Nó chỉ gặp $c_{i+1}$ tại $\sigma_{i+1}$. Trong các điểm của $a \cap s$, cho $\pi'$ là điểm gần $\alpha$ nhất dọc theo $a$. Nó tồn tại và nằm trong $a_i$, vì $\sigma_i \in s$. Bây giờ lấy $c_{ab} = c_{i+1}$, $c_{bd} = [\beta, \sigma_{i+1}]_b \cup s$ và $c_{ad} = [\alpha, \pi']_a \cup [\pi', \delta]_d$. Theo cách chọn, đây là các đỉnh của các đường đi, và $c_{ab}, c_{bd}$ gần nhau như trong phần 2. Theo phần 1, các cung $a_i$ và $b_{i+1}$ chỉ gặp nhau tại các đỉnh của $c_i$ và $c_{i+1}$, và không đỉnh nào trong hai đỉnh này nằm trong $[\beta, \sigma_{i+1}]_b \cap [\alpha, \pi']_a$. Vậy $c_{ad}$ và $c_{bd}$ có chung một mảnh của $d$ và sau đó rời nhau. Hơn nữa, $c_{ad}$ đi theo $a_{i+1}$, rời $c_{i+1}$ tại đỉnh của nó, và không gặp lại nó. Vậy cả ba đôi một gần nhau.

4. Bằng cách dùng lặp lại, và do tính đối xứng, chỉ cần xét $i = 0$ và $j = n - 1 \geq 2$. Cho $c = c_{n-1} = a' \cup b'$ với đỉnh $\pi$. Vì $c$ là cung kỳ lân cuối cùng, $a'$ chỉ gặp $b$ tại $\pi$. Cho $\tilde c$ là $c$ với $a'$ được đẩy ra khỏi $a$ về phía mà $b'$ rời đi. Khi đó $\tilde c \cap a = (b' \cap a) \setminus \{ \pi \}$. Nếu $\tilde c$ và $a$ căng với nhau, thì các cung kỳ lân cho $a$ và $\tilde c$ có cùng các đỉnh như $c_1, \dots, c_{n-2}$, và ta xong.

Nếu không, có một đa giác hai đỉnh hoặc nửa đa giác hai đỉnh nhỏ nhất $D$ của $\tilde c$ và $a$. Cạnh của nó trên $\tilde c$ chứa bản sao đã đẩy của $a'$, vì $a$ và $b$ căng với nhau. Bản sao này không gặp $a$. Vậy $D$ là một nửa đa giác hai đỉnh có cạnh trên $\tilde c$ chạy dọc theo bản sao của $a'$ đến $\pi$ rồi dọc theo $b$ đến điểm tiếp theo $\pi'$ của $a$. Cho $a''$ là cạnh của nó trên $a$. Một sợi của $b$ đi vào $D$ qua $a''$ chỉ có thể đi ra qua $a''$ hoặc $\partial F$, trái với tính căng. Vậy $a''$ chỉ gặp $b$ tại $\pi'$, và $\pi \notin a''$. Do đó $a''$ dẫn từ $\pi'$ đến đầu mút kia của $a$, không phải đến $\alpha$. Đẩy $\tilde c$ qua $D$ đến một cung $\bar c$. Cung này là $a'' \cup [\pi', \beta]_b$ được đẩy ra khỏi $a''$. Giả sử $\bar c$ và $a$ không căng với nhau. Cùng lập luận với $a''$ thay cho $a'$ cho một điểm của $b$ trên $a$, khác $\pi$, sao cho mảnh từ đó đến $\alpha$ chỉ gặp $b$ tại điểm này. Điều này không thể xảy ra, vì $a'$ kết thúc tại $\pi$. Vậy $\bar c$ và $a$ căng với nhau, với các giao điểm của $b'$ và $a$ trừ $\pi$ và $\pi'$.

Nếu $\pi'$ không phải là đỉnh của một cung kỳ lân cho $a$ và $b$, ta xong như trước. Nếu nó là đỉnh của một cung kỳ lân $u$, thì $u$ có mảnh của $a$ dài nhất, vì không có điểm nào của $b$ nằm sau $\pi'$. Vậy $u = c_1$. Mảnh của $a$ giữa $\pi$ và $\pi'$ không gặp $b'$ ở bên trong. Vậy $u$ là cung đứng ngay trước $c$ trong đường đi, theo phần 1. Do đó $j = 2$. Hơn nữa, $\bar c \cap a = \emptyset$, nên $a$ và $c$ gần nhau.
:::

## Đồ thị cung là hyperbolic

::: theorem thm:mcgs-arc-graph (Hensel, Przytycki, Webb) {lean="none: not in Mathlib"}
Cho $S$ là mặt đóng có $n \geq 1$ điểm đánh dấu, và không phải là mặt cầu có một điểm đánh dấu. Khi đó $\mathcal{A}(S)$ liên thông. Với mỗi tam giác có các cạnh trắc địa và có các đỉnh tại các đỉnh của đồ thị, có một đỉnh của đồ thị cách mỗi cạnh một khoảng nhiều nhất là $7$. Đồ thị này là $100$-hyperbolic theo nghĩa của @def:hypg-hyperbolic.
:::

::: proof
Mặt cầu có hai điểm đánh dấu cho một đỉnh. Trong mọi trường hợp khác, các đường đi kỳ lân nối hai đỉnh bất kỳ.

*Bước 1.* Cho $x_0, \dots, x_m$ là các cung đôi một căng với nhau với $m \leq 2^r$ và với $x_i, x_{i+1}$ gần nhau với mọi $i$. Khi đó với mỗi $c \in \mathcal{P}(x_0, x_m)$, có $x_i$ thỏa mãn $d(c, x_i) \leq r$. Điều này suy ra bằng $r$ lần dùng phần 2 của @lem:mcgs-unicorn, với $d$ là một cung ở giữa.

*Bước 2: mỗi $c \in \mathcal{P}(a, b)$ cách mỗi đường trắc địa $\mathcal{G}$ từ $a$ đến $b$ một khoảng nhiều nhất là $6$.* Cho $c$ có khoảng cách lớn nhất $k$, và cho $k \geq 1$. Đi dọc theo đường đi từ $c$ về phía $a$, và cho $a'$ là đỉnh đầu tiên với $d(a', c) = 2k$, hoặc $a' = a$ nếu không có đỉnh nào như vậy. Định nghĩa $b'$ theo cùng cách về phía $b$. Đường đi $\mathcal{P}(a', b')$ chứa $c$. Nếu không, theo phần 4 của bổ đề, $a', c, b'$ liên tiếp nhau và $a', b'$ gần nhau. Khi đó cả hai cách $c$ một khoảng nhiều nhất là $1 < 2k$, nên $a' = a$ và $b' = b$. Nhưng đường đi của hai cung gần nhau không có đỉnh thứ ba.

Cho $a'', b'' \in \mathcal{G}$ là các đỉnh gần nhất với $a'$ và $b'$, nên $d(a', a'') \leq k$ và $d(b', b'') \leq k$. Khi đó $d(a'', b'') \leq 6k$. Ta đi từ $a'$ đến $a''$, dọc theo $\mathcal{G}$ đến $b''$, rồi đến $b'$, luôn đi trên các đường trắc địa. Đường đi này có nhiều nhất $8k$ cạnh. Theo bước 1, một trong các đỉnh $x$ của nó có $d(c, x) \leq \lceil \log_2 8k \rceil$. Nếu $x \in \mathcal{G}$, thì $d(c, x) \geq k$ theo cách chọn $k$. Nếu $x$ nằm giữa $a'$ và $a'' \neq a'$, thì $a' \neq a$, và $d(c, x) \geq 2k - k = k$. Điều tương tự đúng tại $b'$. Vậy $k \leq 3 + \lceil \log_2 k \rceil$, và từ đó $k \leq 6$.

*Bước 3.* Cho $a, b, d$ là các đỉnh của một tam giác. Làm cho chúng căng với nhau và chọn các đầu mút. Lấy $c_{ab}, c_{bd}, c_{ad}$ từ phần 3 của bổ đề. Theo bước 2, mỗi đỉnh này cách cạnh của nó một khoảng nhiều nhất là $6$. Vậy $c_{ab}$ cách mỗi cạnh một khoảng nhiều nhất là $7$.

*Bước 4.* Cho $x$ là một đỉnh trên cạnh $\mathcal{G}$ từ $a$ đến $b$. Với mỗi đỉnh của $\mathcal{P}(a, b)$, đánh dấu một điểm của $\mathcal{G}$ cách nó nhiều nhất là $6$. Các dấu của hai đỉnh kề nhau cách nhau nhiều nhất $13$, nên $x$ cách một dấu nào đó nhiều nhất $6$, và cách một đỉnh $c$ của đường đi nhiều nhất $12$. Theo phần 2 của bổ đề và bước 2, $c$ cách hợp của hai cạnh kia một khoảng nhiều nhất là $7$, và $x$ nhiều nhất là $19$. Với các điểm bên trong các cạnh của đồ thị, ta được $20$. Nếu các đỉnh của một tam giác nằm bên trong các cạnh của đồ thị, hãy cắt bỏ ở hai đầu các cạnh của tam giác những đoạn ngắn hơn $1$. Phần còn lại và ba cạnh ngắn tạo thành một hình lục giác có các đỉnh tại các đỉnh của đồ thị. Bốn tam giác lấp đầy nó, nên mỗi cạnh nằm trong lân cận bán kính $80$ của các cạnh khác. Với tam giác, điều này cho một số nhỏ hơn $100$.
:::

::: definition def:mcgs-curve-graph (Đồ thị đường cong)
Cho $S_g$ là mặt đóng có giống $g \geq 2$. **Đồ thị đường cong** $\mathcal{C}(S_g)$ có các đỉnh là các lớp đẳng luân của những đường cong cốt yếu. Hai lớp khác nhau được nối bằng một cạnh nếu chúng có các đại diện rời nhau.
:::

Harvey đã đưa ra đồ thị này [@harvey1981]. Nó liên thông. Thật vậy, hai đường cong cắt nhau đúng một lần nằm trong một mặt xuyến có một lỗ mà biên rời với cả hai, nên @lem:mcgs-connected cho các đường đi. Một đường cong tách thì không gặp một đường cong không tách nào đó. Masur và Minsky đã chứng minh rằng $\mathcal{C}(S_g)$ là hyperbolic [@masurminsky1999]. Ta phát biểu phiên bản có hằng số [@henselprzytyckiwebb2015]. Với mọi $g \geq 2$ và với mỗi tam giác trắc địa, có một đỉnh của đồ thị cách mỗi cạnh của tam giác một khoảng nhiều nhất là $17$. Chứng minh đi từ các đường cong đến các cung, và ta không trình bày nó.

::: proposition prop:mcgs-not-hyperbolic (Nhóm này không hyperbolic) {lean="none: not in Mathlib"}
Với $g \geq 2$, nhóm $\operatorname{Mod}(S_g)$ không hyperbolic.
:::

::: proof
Nhóm này hữu hạn sinh theo @thm:mcgs-dehn-lickorish. Lấy hai đường cong cốt yếu rời nhau $a, b$ không đẳng luân với nhau. Khi đó $T_a$ và $T_b$ giao hoán. Cho $T_a^mT_b^n = 1$. Theo @lem:mcgs-partner, có $c$ với $i(a, c) \geq 1$ và $i(b, c) = 0$. Vậy $c = T_a^mT_b^n(c) = T_a^m(c)$, và @eq:mcgs-twist-formula cho $m = 0$. Tương tự, $n = 0$. Vậy $\langle T_a, T_b \rangle \cong \mathbb{Z}^2$, và @cor:hypg-no-plane áp dụng được.
:::

::: check chk:mcgs-graphs
1. Đồ thị cung của mặt cầu có ba điểm đánh dấu có bao nhiêu đỉnh?
2. Cho $a$ và $b$ căng với nhau và có một giao điểm. Bốn cách chọn các đầu mút cho những đường đi kỳ lân nào?
:::
