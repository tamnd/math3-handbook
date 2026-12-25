---
title: "Các bài toán tìm kiếm với sự bảo đảm có nghiệm"
source: content/D14-computational-complexity/02-np-revisited/08-npcr-tfnp.md
source_hash: "eef5d542"
translator: agent
reviewed_by: ""
---

Mọi số $N \geq 2$ là một tích các số nguyên tố, nên việc tìm các thừa số luôn có nghiệm. Mục này cho thấy những bài toán như vậy có lẽ không phải là NP-khó. Trước hết ta cần những chứng minh ngắn rằng một số là số nguyên tố.

## Một chứng chỉ cho số nguyên tố

Theo định lý nhỏ Fermat, $b^{p-1} \equiv 1 \pmod p$ với mỗi số nguyên tố $p$ và mỗi $b$ không chia hết cho $p$ (@thm:fermat-little). Ngay từ thế kỷ mười chín, É. Lucas đã biết rằng chỉ một số $g$ cùng với các thừa số nguyên tố của $p - 1$ là đủ để chứng minh $p$ là số nguyên tố. Năm 1975, V. R. Pratt nhận ra rằng một chứng minh như vậy vẫn ngắn nếu mỗi thừa số nguyên tố cũng được kèm một chứng minh cùng loại [@pratt1975]. Một phép đếm nghiệm cho thấy luôn có một số $g$ thích hợp.

::: lemma lem:npcr-generator (Phần tử sinh theo môđun nguyên tố) {lean="none: Phần 2 có trong Mathlib"}
Cho $p$ là một số nguyên tố.

1. Một đa thức bậc $d$ với hệ số nguyên, có hệ số bậc cao nhất không chia hết cho $p$, có không quá $d$ nghiệm trong các lớp thặng dư modulo $p$.
2. Có một số $g$ sao cho $g^{p-1} \equiv 1$ và $g^{(p-1)/q} \not\equiv 1 \pmod p$ với mỗi số nguyên tố $q$ chia hết $p - 1$.
:::

::: proof
1. Ta dùng quy nạp theo $d$. Với $d = 0$, không có nghiệm nào. Cho $d \geq 1$ và cho $r$ là một nghiệm của $F$ modulo $p$. Hiệu $X^i - r^i$ là một bội của $X - r$ với mỗi $i$. Vậy $F(X) - F(r) = (X - r) \, G(X)$, trong đó $G$ có hệ số nguyên, có bậc $d - 1$ và có cùng hệ số bậc cao nhất. Nếu $s$ là một nghiệm khác, thì $p$ chia hết $(s - r) \, G(s)$, nhưng $p$ không chia hết $s - r$. Theo bổ đề Euclid (@thm:euclid-lemma), $s$ là một nghiệm của $G$. Vậy $F$ có không quá $1 + (d - 1)$ nghiệm.

2. Với $p = 2$, lấy $g = 1$. Nếu $p > 2$, cho $q$ là một ước nguyên tố của $p - 1$, và gọi $q^e$ là lũy thừa cao nhất của $q$ chia hết $p - 1$. Theo Phần 1, có không quá $\frac{p-1}q < p - 1$ lớp thặng dư là nghiệm của $X^{(p-1)/q} - 1$. Vậy có một số $b_q$ không chia hết cho $p$ sao cho $b_q^{(p-1)/q} \not\equiv 1$. Đặt $c_q = b_q^{(p-1)/q^e}$. Khi đó
$$ c_q^{\,q^e} \equiv 1 \quad \text{và} \quad c_q^{\,q^{e-1}} \not\equiv 1 \pmod p . $$ {#eq:npcr-prime-power-order}
Gọi $g$ là tích của các $c_q$ với mọi ước nguyên tố $q$ của $p - 1$. Khi đó $g^{p-1} \equiv 1$. Bây giờ cố định $q$. Với mỗi ước nguyên tố $q'$ khác, số mũ $\frac{p-1}q$ vẫn là một bội của lũy thừa cao nhất của $q'$ chia hết $p - 1$, nên $c_{q'}^{(p-1)/q} \equiv 1$. Vậy $g^{(p-1)/q} \equiv c_q^{(p-1)/q} = a^s$, trong đó $a = c_q^{\,q^{e-1}}$ và $s = \frac{p-1}{q^e}$. Nếu giá trị này là $1$, thì $a^s \equiv 1$ và $a^q \equiv 1$. Vì $q$ không chia hết $s$, có các số nguyên $i, j$ sao cho $is + jq = 1$, và do đó $a \equiv (a^s)^i (a^q)^j \equiv 1$, mâu thuẫn với @eq:npcr-prime-power-order.
:::

::: proposition prop:npcr-pratt (Chứng chỉ Pratt) {lean="none: có trong Mathlib dưới tên của Lucas"}
Cho $M \geq 2$, và cho $g$ là một số nguyên sao cho $g^{M-1} \equiv 1$ và $g^{(M-1)/q} \not\equiv 1 \pmod M$ với mỗi số nguyên tố $q$ chia hết $M - 1$. Khi đó $M$ là số nguyên tố.
:::

::: proof
Gọi $k \geq 1$ là số mũ nhỏ nhất sao cho $g^k \equiv 1 \pmod M$. Phép chia có dư cho thấy $k$ chia hết $M - 1$. Nếu $k < M - 1$, thì có một số nguyên tố $q$ chia hết $\frac{M-1}k$, nên $k$ chia hết $\frac{M-1}q$, và $g^{(M-1)/q} \equiv 1$, mâu thuẫn. Vậy $k = M - 1$, và các lũy thừa $g^0, g^1, \dots, g^{M-2}$ đôi một khác nhau modulo $M$. Đó là $M - 1$ lớp thặng dư, và không lớp nào là $0$. Vậy mỗi lớp thặng dư khác $0$ là một lũy thừa của $g$ và có nghịch đảo. Một ước $d$ của $M$ với $1 < d < M$ không có nghịch đảo modulo $M$. Vậy $M$ là số nguyên tố.
:::

Các thừa số $q$ phải là số nguyên tố. Vì vậy mỗi thừa số lẻ $q$ có một chứng chỉ riêng, và cứ tiếp tục như thế. Ta được một cây các số nguyên tố. Gọi $\nu(p)$ là số nút của cây này, trong đó số nguyên tố $2$ không cần nút nào. Ta khẳng định $\nu(p) \leq \log p$ với mỗi số nguyên tố lẻ $p$. Nếu các thừa số nguyên tố lẻ của $p - 1$, kể cả lặp lại, là $q_1, \dots, q_k$, thì $2 q_1 \cdots q_k \leq p - 1$. Theo quy nạp, $\nu(p) \leq 1 + \sum_i \log q_i \leq 1 + \log \frac{p-1}2 < \log p$. Mỗi nút chứa $p$, $g$ và các thừa số của $p - 1$, tất cả là $O(\log p)$ chữ số. Vậy toàn bộ chứng chỉ có $O(\log^2 p)$ chữ số. Các lũy thừa được tính bằng bình phương liên tiếp, nên việc kiểm tra mất thời gian đa thức theo $\log p$.

## Phân tích thừa số

Gọi $\mathrm{FACTOR}$ là tập mọi cặp $\langle N, d \rangle$ với $N \geq 1$ sao cho $N$ có một ước $e$ với $1 < e \leq d$. Các số được viết ở dạng nhị phân.

::: proposition prop:npcr-factoring (Bài toán phân tích thừa số có chứng minh ngắn cho cả hai câu trả lời) {lean="none: chưa có trong Mathlib"}
Ta có $\mathrm{FACTOR} \in \mathrm{NP} \cap \mathrm{coNP}$. Nếu $\mathrm{FACTOR}$ là NP-đầy đủ, thì $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proof
*Câu trả lời “có”.* Chứng chỉ là $e$. Bộ kiểm chứng làm phép chia.

*Câu trả lời “không”.* Chứng chỉ gồm các số nguyên tố $p_1, \dots, p_k$ với $N = p_1 \cdots p_k$ và một chứng chỉ Pratt cho mỗi số đó. Bộ kiểm chứng nhân các số lại, kiểm tra các chứng chỉ, và kiểm tra rằng mọi $p_i > d$. Vì $k \leq \log N$, tất cả việc này mất thời gian đa thức. Theo @lem:npcr-generator, một chứng chỉ tồn tại với mỗi $N \geq 2$. Nó chứng minh câu trả lời “không”: mỗi ước $e > 1$ của $N$ có một thừa số nguyên tố, và thừa số này là một trong các $p_i$ theo tính duy nhất của phép phân tích (@thm:fundamental-theorem-arithmetic). Vậy $e \geq p_i > d$. Với $N = 1$, câu trả lời luôn là “không”.

*Tính NP-đầy đủ.* Giả sử mỗi $A \in \mathrm{NP}$ quy dẫn được về $\mathrm{FACTOR}$ bằng một hàm $f$ nào đó. Cùng hàm $f$ đó quy dẫn phần bù của $A$ về phần bù của $\mathrm{FACTOR}$, và phần bù này thuộc $\mathrm{NP}$. Vậy $\mathrm{coNP} \subseteq \mathrm{NP}$, và khi lấy phần bù ta được $\mathrm{NP} \subseteq \mathrm{coNP}$.
:::

::: example ex:npcr-10403 (Không có ước nào tới 100)
Ta chứng minh rằng $\langle 10\,403, 100 \rangle \notin \mathrm{FACTOR}$. Chứng chỉ bắt đầu bằng $10\,403 = 101 \cdot 103$, và cả hai thừa số đều lớn hơn $100$.

| Số nguyên tố $p$ | $p - 1$ | $g$ | Các lũy thừa $g^{(p-1)/q}$ modulo $p$ |
| --- | --- | --- | --- |
| $101$ | $2^2 \cdot 5^2$ | $2$ | $2^{50} \equiv 100$, $2^{20} \equiv 95$ |
| $5$ | $2^2$ | $2$ | $2^2 \equiv 4$ |
| $103$ | $2 \cdot 3 \cdot 17$ | $5$ | $5^{51} \equiv 102$, $5^{34} \equiv 56$, $5^6 \equiv 72$ |
| $3$ | $2$ | $2$ | $2^1 \equiv 2$ |
| $17$ | $2^4$ | $3$ | $3^8 \equiv 16$ |

Ta cũng kiểm tra $g^{p-1} \equiv 1$ trong mỗi hàng, như `examples/D14/npsets/pratt.go` làm. Chứng chỉ có $O(\log^2 N)$ chữ số, trong khi phép chia thử có thể cần $\sqrt N$ bước.
:::

## Lớp TFNP

::: definition def:npcr-tfnp (Lớp TFNP) {lean="none: chưa có trong Mathlib"}
Cho $R$ là một tập các cặp từ quyết định được trong thời gian đa thức, và cho $p$ là một đa thức. Giả sử với mỗi $x$ có một $y$ sao cho $|y| \leq p(|x|)$ và $(x, y) \in R$. [[tfnp-class|**Lớp TFNP**]] gồm các bài toán tìm kiếm cho mọi $R$ như vậy: cho $x$, tìm một $y$ nào đó sao cho $|y| \leq p(|x|)$ và $(x, y) \in R$.

Một *bộ giải* cho $R$ là một hàm đưa mỗi $x$ tới một $y$ như vậy. Một bài toán tìm kiếm $R$ là *NP-khó* nếu có một máy $M$ quyết định $\mathrm{SAT}$ với sự trợ giúp của một bộ giải $s$ bất kỳ cho $R$, trong thời gian đa thức với cùng một cận cho mọi bộ giải. Máy này có thể viết ra các từ $x$ và nhận câu trả lời $s(x)$ trong một bước.
:::

Bài toán phân tích thừa số thuộc $\mathrm{TFNP}$: lấy các cặp gồm một số và danh sách các thừa số nguyên tố của số đó, kèm các chứng chỉ. Nói chung, sự bảo đảm có nghiệm đến từ một định lý.

::: example ex:npcr-odd-vertex (Một đỉnh bậc lẻ khác)
Trong một đồ thị hữu hạn, số đỉnh bậc lẻ là số chẵn. Vậy nếu ta biết một đỉnh bậc lẻ, thì có một đỉnh bậc lẻ khác. Lấy các đỉnh là các từ có $n$ chữ cái. Đầu vào chứa một máy nhỏ tính danh sách các láng giềng của một đỉnh, và một cận thời gian viết bằng các nét gạch. Chỉ hai từ đầu tiên của danh sách được tính, và một cạnh chỉ được tính nếu mỗi đầu của nó nêu tên đầu kia. Khi đó đồ thị gồm các đường đi và các chu trình, và một đỉnh bậc lẻ là đầu của một đường đi. Ta có thể đi từ đầu đã biết tới đầu kia, như trong @fig:npcr-tfnp. Nhưng đường đi có thể có gần $2^n$ đỉnh, và người ta chưa biết phương pháp nào trong thời gian đa thức. Nếu một đầu vào không có dạng này, hoặc nếu đỉnh đã cho không có bậc lẻ, thì mỗi từ đều được tính là một nghiệm. Vậy bài toán này thuộc $\mathrm{TFNP}$.
:::

::: figure fig:npcr-tfnp {fig=d14-npcr-tfnp width=0.8}
Một đồ thị trên $16$ từ có độ dài $4$, trong đó mỗi đỉnh có không quá hai láng giềng. Đỉnh đã biết $0000$ có bậc $1$, và đầu kia $1101$ của đường đi qua nó là một nghiệm. Hai đầu của đường đi thứ hai cũng là các nghiệm, nhưng khi đi từ $0000$ ta không bao giờ tìm ra chúng.
:::

::: proposition prop:npcr-tfnp (Các bài toán trong TFNP có lẽ không phải là NP-khó) {lean="none: chưa có trong Mathlib"}
Nếu một bài toán nào đó trong $\mathrm{TFNP}$ là NP-khó, thì $\mathrm{NP} = \mathrm{coNP}$.
:::

::: proof
Gọi $R$ là bài toán đó, với đa thức $p$, và cho $M$ là máy quyết định $\mathrm{SAT}$ với một bộ giải bất kỳ cho $R$. Ta đưa ra các chứng chỉ cho các công thức không thỏa được. Một chứng chỉ cho $\varphi$ là một danh sách $y_1, \dots, y_k$ các câu trả lời. Bộ kiểm chứng chạy $M$ trên $\varphi$. Khi $M$ đặt câu hỏi thứ $i$ của nó là $x_i$, bộ kiểm chứng kiểm tra rằng $|y_i| \leq p(|x_i|)$ và $(x_i, y_i) \in R$, và rằng $y_i = y_l$ nếu trước đó $x_i = x_l$ đã được hỏi. Sau đó bộ kiểm chứng đi tiếp với câu trả lời $y_i$. Nó chấp nhận nếu mọi phép kiểm tra thành công và $M$ nói rằng $\varphi$ không thỏa được. Việc này mất thời gian đa thức.

Nếu $\varphi$ không thỏa được, lấy một bộ giải $s$ bất kỳ. Danh sách các câu trả lời của bộ giải này là một chứng chỉ. Ngược lại, giả sử bộ kiểm chứng chấp nhận một danh sách nào đó. Các câu trả lời trong danh sách là một phần của một bộ giải, vì mọi từ khác đều có một nghiệm nào đó. Với bộ giải này, $M$ cho câu trả lời đúng. Vậy $\varphi$ không thỏa được.

Vậy phần bù của $\mathrm{SAT}$ thuộc $\mathrm{NP}$, và như trước đây $\mathrm{NP} = \mathrm{coNP}$.
:::

Mệnh đề này và lớp $\mathrm{TFNP}$ là của N. Megiddo và C. H. Papadimitriou [@megiddopapadimitriou1991].

Một *phép quy dẫn* giữa các bài toán tìm kiếm đưa một đầu vào tới một đầu vào, và đưa một nghiệm ngược trở lại thành một nghiệm, cả hai trong thời gian đa thức. Lớp $\mathrm{PPAD}$ của Papadimitriou [@papadimitriou1994a] chứa các bài toán tìm kiếm quy dẫn được về một dạng của @ex:npcr-odd-vertex với các cạnh có hướng. Mỗi đỉnh có không quá một cạnh đi vào và không quá một cạnh đi ra, ta biết một điểm xuất phát không có cạnh đi vào, và ta cần tìm một đầu khác.

J. F. Nash chứng minh rằng mỗi trò chơi hữu hạn có một điểm cân bằng: một cách chọn các chiến lược ngẫu nhiên sao cho không người chơi nào được lợi nếu chỉ một mình người đó thay đổi. C. Daskalakis, P. W. Goldberg và C. H. Papadimitriou [@daskalakis2009], và X. Chen, X. Deng và S.-H. Teng [@chendengteng2009] cho các trò chơi có hai người chơi, đã chứng minh rằng việc tìm một điểm cân bằng là đầy đủ cho $\mathrm{PPAD}$. Với ba người chơi trở lên, ta chỉ đòi hỏi một xấp xỉ tốt, vì các số có thể vô tỉ. Ở đây không có chứng minh. Vào ngày 24 tháng 12 năm 2026, câu hỏi những bài toán như vậy có thuật toán trong thời gian đa thức hay không vẫn còn mở.

Chứng minh của @prop:npcr-tfnp tương đối hóa được: bộ kiểm chứng chạy $M$ và kiểm tra các cặp, và cả hai việc đều có thể dùng một lời sấm.

::: check chk:npcr-tfnp
1. Kiểm tra rằng $g = 3$ không chứng minh được theo @prop:npcr-pratt rằng $13$ là số nguyên tố. Còn $g = 2$ thì sao?
2. Vì sao bộ kiểm chứng trong chứng minh của @prop:npcr-tfnp phải kiểm tra rằng các câu hỏi bằng nhau có các câu trả lời bằng nhau?
3. Trong một đồ thị như ở @ex:npcr-odd-vertex, bài toán “tìm đầu kia của đường đi bắt đầu từ đỉnh đã biết” có thuộc $\mathrm{TFNP}$ theo cùng lập luận đó không?
:::
