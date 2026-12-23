---
title: "Các nhóm"
source: content/G9-differential-topology/08-cobordism/02-cobd-groups.md
source_hash: "0b40e6e7"
translator: agent
reviewed_by: ""
---

Trong chương này, một đa tạp đóng là một đa tạp compact không có biên. Nó có thể có hữu hạn thành phần liên thông, tất cả có cùng số chiều, và nó có thể rỗng. Tập rỗng là một đa tạp với số chiều tùy ý, và nó có đúng một định hướng.

## Định nghĩa

::: definition def:cobd-cobordism (Cobordism) {lean="none: Mathlib chỉ có SingularManifold cho các đối tượng của một lý thuyết bordism, và không có quan hệ cobordism"}
Cho $M$ và $M'$ là các $n$-đa tạp đóng. Một **cobordism** từ $M$ đến $M'$ là một $(n+1)$-đa tạp compact $W$ cùng với một vi phôi $\partial W \cong M \sqcup M'$. Nếu có một cobordism như thế, ta nói $M$ và $M'$ *cobordant* với nhau.

Giả sử $M$ và $M'$ có định hướng. Một *cobordism có định hướng* từ $M$ đến $M'$ là một $(n+1)$-đa tạp compact có định hướng $W$ cùng với một vi phôi bảo toàn định hướng $\partial W \cong (-M) \sqcup M'$, trong đó $\partial W$ mang [[boundary-orientation|định hướng biên]]. Ta viết $\partial W = M' - M$. Nếu có một cobordism như thế, ta nói $M$ và $M'$ *cobordant có định hướng* với nhau.
:::

Ta nói một đa tạp *là biên* nếu nó cobordant với đa tạp rỗng, tức là nếu nó là biên của một đa tạp compact. Khi có định hướng, ta đòi hỏi một đa tạp compact có định hướng $W$ với $\partial W = M$.

Ví dụ đầu tiên là hình trụ $W = [0, 1] \times M$. Vectơ hướng ra ngoài là $\partial_t$ tại $t = 1$ và $-\partial_t$ tại $t = 0$, và nó đứng đầu. Vậy $\partial W = \{1\} \times M - \{0\} \times M$, như trong Chương 4, và $W$ là một cobordism có định hướng từ $M$ đến $M$. Cùng đa tạp $W$ này cũng là một cobordism từ $M \sqcup M$ đến $\emptyset$. *Mỗi đa tạp cùng với một bản sao thứ hai của nó là biên.* Khi có định hướng, chính $M \sqcup (-M)$ là biên. Gọi đầu nào là đầu bắt đầu chỉ là chuyện đặt tên, nhưng dấu phải đi theo cách gọi đó.

::: pitfall pit:cobd-coarse (Cobordant không có nghĩa là gần như bằng nhau)
Các đa tạp cobordant với nhau không nhất thiết có cùng đồng điều, cùng kiểu đồng luân hay cùng số thành phần liên thông. Ngoài ra, quan hệ này đòi hỏi $W$ compact. Mỗi đa tạp đóng $M$ là biên của đa tạp không compact $[0, 1) \times M$, nên nếu bỏ từ "compact" thì mọi đa tạp đều cobordant với nhau.
:::

## Tổng và tích

::: theorem thm:cobd-group (Các nhóm và vành cobordism) {lean="none: Mathlib không có quan hệ cobordism"}
1. Quan hệ cobordant là một quan hệ tương đương trên các $n$-đa tạp đóng, và quan hệ cobordant có định hướng là một quan hệ tương đương trên các $n$-đa tạp đóng có định hướng. Các đa tạp vi phôi với nhau thì cobordant với nhau, và khi có định hướng, điều này vẫn đúng nếu vi phôi bảo toàn định hướng. Trong mỗi trường hợp, các lớp tạo thành một tập hợp. Tập các lớp $[M]$ không có định hướng là $\mathfrak{N}_n$, và tập các lớp có định hướng là $\Omega_n$.
2. Với $[M] + [N] = [M \sqcup N]$, cả hai tập này là các nhóm abel. Phần tử không là $[\emptyset]$, tức là lớp gồm mọi đa tạp là biên. Trong $\Omega_n$, ta có $-[M] = [-M]$. Trong $\mathfrak{N}_n$, ta có $2[M] = 0$ với mỗi $M$.
3. Với $[M] \cdot [N] = [M \times N]$, các tổng trực tiếp $\mathfrak{N}_* = \bigoplus_n \mathfrak{N}_n$ và $\Omega_* = \bigoplus_n \Omega_n$ là các vành phân bậc kết hợp, và lớp của một điểm là phần tử đơn vị. Vành $\mathfrak{N}_*$ giao hoán. Trong $\Omega_*$, ta có $xy = (-1)^{mn} yx$ với $x \in \Omega_m$ và $y \in \Omega_n$.
:::

Ta gọi $\mathfrak{N}_n$ và $\Omega_n$ là **nhóm cobordism** thứ $n$ không có định hướng và có định hướng, và gọi $\mathfrak{N}_*$ và $\Omega_*$ là **vành cobordism** không có định hướng và có định hướng.

::: proof
*Phần 1.* Ta viết chứng minh cho trường hợp có định hướng; với trường hợp kia, hãy bỏ các dấu đi. Cho $\varphi \colon M \to M'$ là một vi phôi bảo toàn định hướng. Khi đó $[0, 1] \times M$, với ánh xạ đồng nhất tại $0$ và $\varphi$ tại $1$, là một cobordism từ $M$ đến $M'$. Với $\varphi = \mathrm{id}$, đây là tính phản xạ. Nếu $\partial W = M' - M$ thì $\partial(-W) = M - M'$, nên quan hệ này đối xứng. Giả sử $\partial W = M' - M$ và $\partial W' = M'' - M'$. Hãy dán $W$ và $W'$ dọc theo $M'$ (@prop:tubn-gluing). Trong $\partial W$, phần này mang định hướng của $M'$, còn trong $\partial W'$, nó mang định hướng ngược lại. Vậy ánh xạ dán đảo ngược các định hướng biên, và phần 4 của mệnh đề đó cho một định hướng của $W \cup W'$ mở rộng cả hai định hướng. Biên của nó là $M'' - M$.

Theo @thm:msrd-whitney, mỗi $n$-đa tạp đóng vi phôi với một đa tạp con của $\mathbb{R}^{2n+1}$. Vậy mỗi lớp chứa một đa tạp con của $\mathbb{R}^{2n+1}$, có định hướng trong trường hợp có định hướng. Các đa tạp con này tạo thành một tập hợp, nên các lớp cũng tạo thành một tập hợp.

*Phần 2.* Nếu $\partial W = M' - M$ và $\partial V = N' - N$ thì $\partial(W \sqcup V) = M' \sqcup N' - M \sqcup N$. Vậy tổng được xác định tốt. Nó có tính kết hợp và giao hoán, với phần tử không là $[\emptyset]$, vì hợp rời có các tính chất này, sai khác một vi phôi. Đẳng thức $[M] = 0$ có nghĩa chính xác là $M$ là biên. Hình trụ có biên là $M \sqcup (-M)$, và khi không có định hướng thì biên là $M \sqcup M$. Từ đó suy ra hai khẳng định cuối.

*Phần 3.* Giả sử $\partial W = M' - M$ và cho $N$ là một đa tạp đóng. Các vectơ hướng ra ngoài của $W \times N$ là các vectơ hướng ra ngoài của $W$, và chúng đứng đầu, nên $\partial(W \times N) = \partial W \times N = M' \times N - M \times N$. Giả sử $\partial V = N' - N$. Tại một điểm biên của $M \times V$ có một cơ sở dương dạng (cơ sở của $TM$, vectơ hướng ra ngoài, cơ sở của $T\partial V$). Để đưa vectơ hướng ra ngoài lên đầu, ta cần $m = \dim M$ phép đổi chỗ. Vậy $\partial(M \times V) = (-1)^m M \times \partial V$, và $(-1)^m (M \times V)$ là một cobordism có định hướng từ $M \times N$ đến $M \times N'$. Vậy tích được xác định tốt. Nó có tính phân phối và kết hợp vì các luật này đúng với các tập hợp, và điểm mang dấu $+1$ là phần tử đơn vị. Phép đổi chỗ $M \times N \to N \times M$ là một vi phôi nhân định hướng với $(-1)^{mn}$.
:::

Tổng liên thông không cho thêm điều gì mới. Đa tạp $M \mathbin{\#} N$ nhận được từ $M \sqcup N$ bằng phẫu thuật trên hai điểm (@def:tubn-connected-sum, @def:hndl-surgery), với các phép nhúng đĩa phù hợp với các định hướng. Phẫu thuật này đặt một ống $[-1, 1] \times S^{n-1}$ vào giữa hai mảnh. Ống này là một vành cổ, nên kết quả vi phôi với phép dán trực tiếp. Theo @prop:hndl-trace, vết của phẫu thuật này là một cobordism có định hướng. Vậy với các đa tạp liên thông có định hướng có số chiều $n \geq 2$, ta có
$$ [M \mathbin{\#} N] = [M] + [N] \quad \text{trong } \Omega_n , $$ {#eq:cobd-sum}
và khi không có định hướng, đẳng thức này cũng đúng trong $\mathfrak{N}_n$, với mỗi cách chọn các đĩa.

## Số chiều 0, 1 và 2

::: proposition prop:cobd-low (Các nhóm ở số chiều thấp) {lean="none: Mathlib không có quan hệ cobordism và không có phân loại các mặt"}
1. $\Omega_0 \cong \mathbb{Z}$ theo tổng các dấu của các điểm, và $\mathfrak{N}_0 \cong \mathbb{Z}/2$ theo số điểm.
2. $\Omega_1 = 0$ và $\mathfrak{N}_1 = 0$.
3. $\Omega_2 = 0$, và $\mathfrak{N}_2 \cong \mathbb{Z}/2$ với phần tử sinh $[\mathbb{R}P^2]$.
:::

::: proof
*Phần 1.* Một 0-đa tạp đóng có định hướng là một tập hữu hạn các điểm mang dấu. Tổng các dấu của biên của một 1-đa tạp compact có định hướng bằng $0$ (@eq:oint-sum-zero). Vậy tổng các dấu là một đồng cấu $s \colon \Omega_0 \to \mathbb{Z}$, và nó là toàn ánh. Nếu $s = 0$, hãy ghép các điểm thành từng cặp có dấu ngược nhau. Mỗi cặp là biên của một đoạn thẳng, nên lớp này bằng $0$. Khi không có dấu, một tập hữu hạn là biên khi và chỉ khi số điểm của nó chẵn, theo @prop:pou-one-manifolds.

*Phần 2.* Theo @prop:pou-one-manifolds, một 1-đa tạp đóng là một hợp hữu hạn các đường tròn. Mỗi đường tròn là biên của một đĩa, và nếu chọn đúng định hướng của đĩa thì điều này đúng với cả hai định hướng của đường tròn.

*Phần 3.* Mặt cầu $S^2$ là biên của quả cầu, và mặt xuyến $T^2 = S^1 \times S^1$ là biên của $D^2 \times S^1$, với mỗi định hướng. Theo @thm:hndl-surfaces, một mặt đóng liên thông có định hướng là $S^2$ hoặc $\#^g \, T^2$, và @eq:cobd-sum cho $[\#^g \, T^2] = g [T^2] = 0$. Vậy $\Omega_2 = 0$. Một mặt đóng liên thông không định hướng được là $\#^h \, \mathbb{R}P^2$, và lớp của nó là $h [\mathbb{R}P^2]$ trong $\mathfrak{N}_2$. Vì $2[\mathbb{R}P^2] = 0$, nhóm $\mathfrak{N}_2$ có nhiều nhất hai phần tử là $0$ và $[\mathbb{R}P^2]$. Hai phần tử này khác nhau, vì $\chi(\mathbb{R}P^2) = 1$ là số lẻ còn đặc trưng Euler của một biên là số chẵn (@eq:hndl-euler-boundary).
:::

Chứng minh này cũng cho thấy cách đọc ra lớp của một mặt đóng trong $\mathfrak{N}_2$: lớp đó là $\chi$ modulo $2$.

::: example ex:cobd-klein (Chai Klein là biên)
Theo @ex:tubn-rp2-sum, chai Klein là $\mathbb{R}P^2 \mathbin{\#} \mathbb{R}P^2$. Vậy lớp của nó là $2[\mathbb{R}P^2] = 0$. Ta cũng có thể nhìn thấy một 3-đa tạp có biên này. Lấy $[0, 1] \times D^2$, và dán hai đầu bằng một phép phản xạ của đĩa. Biên của *chai Klein đặc* này là $[0, 1] \times S^1$ với hai đầu được dán bằng một phép phản xạ của đường tròn, và đó là chai Klein. Chai Klein chỉ là biên theo nghĩa không có định hướng, vì chính nó không định hướng được.
:::

::: example ex:cobd-rp3 (Không gian xạ ảnh 3 chiều là biên)
Cho $E = \{ (x, v) \in S^2 \times \mathbb{R}^3 : x \cdot v = 0 \}$ là phân thớ tiếp xúc của mặt cầu, và cho $D(E)$ là phần có $|v| \leq 1$. Đây là một 4-đa tạp compact, vì $1$ là một giá trị chính quy của $|v|^2$ trên $E$. Biên của nó là tập các cặp vectơ đơn vị vuông góc với nhau. Ánh xạ $(x, v) \mapsto (x, v, x \times v)$ là một vi phôi từ tập này lên $SO(3)$, trong đó ba vectơ là các cột. Theo @thm:lgp-su2-so3, $SO(3) \cong \mathbb{R}P^3$. Vậy $\mathbb{R}P^3$ là không gian toàn phần của một phân thớ đường tròn trên $S^2$, và nó là biên của phân thớ đĩa. Không gian $E$ định hướng được như một đa tạp: một cơ sở dương của $T_xS^2$ cho một cơ sở của $T_xS^2 \oplus E_x$, và hai cách chọn cho cùng một định hướng. Vậy ta cũng có $[\mathbb{R}P^3] = 0$ trong $\Omega_3$.
:::

Mặt phẳng xạ ảnh thì khác. Trong Mục 8.6, ta sẽ thấy rằng không có $\mathbb{R}P^{2k}$ nào với $k \geq 0$ là biên.

## Các cobordism như những mũi tên

Ta có thể dùng một cobordism như một mũi tên từ $M$ đến $M'$, và dán các mũi tên nối tiếp nhau. Hai cobordism có định hướng từ $M$ đến $M'$ cho cùng một mũi tên nếu có một vi phôi giữa chúng là ánh xạ đồng nhất trên biên. Theo phần 3 của @prop:tubn-gluing, đa tạp nhận được khi dán không phụ thuộc vào các vành cổ, nên phép hợp thành được xác định tốt. Nó có tính kết hợp, và hình trụ là mũi tên đồng nhất. Các đối tượng và các mũi tên với một phép hợp thành như vậy tạo thành một *phạm trù*. Ở đây các đối tượng là các $n$-đa tạp đóng có định hướng, và hợp rời đặt các đối tượng và các mũi tên cạnh nhau.

Atiyah [@atiyah1988] mô tả một *lý thuyết trường tôpô* bằng các tiên đề kiểu này. Theo cách nói của ta, đó là một quy tắc $Z$ gán cho mỗi đối tượng một không gian vectơ phức hữu hạn chiều và cho mỗi mũi tên một ánh xạ tuyến tính. Quy tắc này tôn trọng phép hợp thành và các mũi tên đồng nhất, biến các hợp rời thành các tích tensor, và $Z(\emptyset) = \mathbb{C}$. Một quy tắc $Z$ như vậy gán cho mỗi $(n+1)$-đa tạp đóng một số, vì một đa tạp đóng là một mũi tên từ $\emptyset$ đến $\emptyset$.

Với $n = 1$, mọi đối tượng là các hợp của các đường tròn. Đặt $A = Z(S^1)$. Chiếc quần, đọc từ hai đường tròn đến một đường tròn, cho một ánh xạ tuyến tính $m \colon A \otimes A \to A$. Đĩa, đọc như một mũi tên từ $\emptyset$ đến $S^1$, cho một phần tử $1 \in A$. Khi dán đĩa vào một trong hai lối vào của chiếc quần, ta được một hình trụ. Vậy $1$ là phần tử đơn vị của tích $m$. Hãy dán hai chiếc quần theo hai cách có thể. Cả hai kết quả là một mặt cầu bỏ đi bốn đĩa, và theo sự phân loại các mặt, có một vi phôi giữa hai kết quả này tôn trọng bốn đường tròn. Vậy $m$ có tính kết hợp, và theo cùng cách đó, nó có tính giao hoán. Đĩa đọc theo chiều ngược lại cho một ánh xạ tuyến tính $\varepsilon \colon A \to \mathbb{C}$. Hình trụ, đọc từ hai đường tròn đến $\emptyset$, cho dạng $(a, b) \mapsto \varepsilon(ab)$, và dạng này không suy biến. Vậy một lý thuyết ở số chiều 2 cho một đại số giao hoán hữu hạn chiều $A$ cùng với một ánh xạ $\varepsilon$ như thế, và các luật của đại số là các hình vẽ của các mặt.

Ta không dùng lại ngôn ngữ này. Các nhóm $\mathfrak{N}_n$ và $\Omega_n$ đặt ra một câu hỏi đơn giản hơn: không hỏi có bao nhiêu mũi tên, mà hỏi có mũi tên nào không.

::: check chk:cobd-groups
1. Cho $M$ là một đa tạp đóng có định hướng có một vi phôi $M \to M$ đảo ngược định hướng. Hãy chứng tỏ rằng $2[M] = 0$ trong $\Omega_n$.
2. Trong $\Omega_*$, quy tắc cho $xy$ và $yx$ nói gì về $x^2$ nếu $x$ có bậc lẻ?
3. Hãy tính lớp trong $\mathfrak{N}_2$ của $T^2 \mathbin{\#} \mathbb{R}P^2$, và của hợp rời của ba chai Klein và năm mặt phẳng xạ ảnh.
:::
