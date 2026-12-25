---
title: "Lời giải"
source: content/D14-computational-complexity/02-np-revisited/solutions.md
source_hash: "fd40112a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:npcr-opening
1. Mọi tập trong $\mathrm{P}$ trừ tập rỗng và $\{0, 1\}^*$. Một tập $A \in \mathrm{P}$ quy dẫn được về một tập $B$ như vậy: đưa $x$ tới một từ cố định trong $B$ nếu $x \in A$, và tới một từ cố định ngoài $B$ nếu không.
2. Khi đó bài toán phân tích thừa số là NP-đầy đủ. Vì bài toán này thuộc $\mathrm{NP} \cap \mathrm{coNP}$, ta suy ra $\mathrm{NP} = \mathrm{coNP}$ (@prop:npcr-factoring).
3. Chỉ có $a = 11$. Mệnh đề tuyển thứ hai cho $x_7 = 1$, rồi mệnh đề tuyển thứ nhất cho $x_2 = 1$.
:::

::: answer chk:npcr-short
1. Các bước $1, \dots, n$, trong đó máy đoán một chữ cái của $y$, và bước $n + 1$, trong đó máy đoán $d$. Với $n = 3$ có $2^4 = 16$ nhánh.
2. Ta có $p(s) = 0$ với $s \leq n + 1$ và với $s = 2n + 2$. Với $n + 2 \leq s \leq 2n + 1$, ta có $p(s) = 2n + 2 - s$.
3. Điều kiện rằng một ô không có đầu đọc giữ nguyên ký hiệu của nó. Công thức của ta không có biến nào cho các ô. Ký hiệu trong một ảnh tức thời được so sánh trực tiếp với ảnh tức thời trong đó ký hiệu này đã được viết.
:::

::: answer chk:npcr-tally
1. Ta có $\operatorname{bin}(13) = 1101$, nên $x = 101$. Từ rỗng có số $1$.
2. Máy cho $U$ chạy $M$. Nếu $M$ đoán, thì ta chỉ được $U \in \mathrm{NP}$, là điều ta đã biết.
3. Mỗi tập con của một tập thưa đều thưa, với cùng đa thức. Phần bù của một tập thưa không bao giờ thưa, vì phần bù này có ít nhất $2^n - p(n)$ từ có độ dài $n$.
:::

::: answer chk:npcr-ladner
1. Ta cần $n^{H(n)} = 25$. Độ dài $n = 5$ với $H(5) = 2$ là phù hợp. Độ dài $n = 25$ sẽ cần $H(25) = 1$. Vậy đó là các công thức thỏa được có mã gồm $5$ chữ cái.
2. Từ $m^{H(m)} \leq n^k + k$ với $H(m) = 1$, ta chỉ được $m \leq n^k + k$. Vậy $\psi$ có thể dài hơn $\varphi$. Ta cần $H(m) > k$ để có một công thức ngắn hơn.
3. Giai đoạn thứ nhất không bao giờ kết thúc, nên $H(n) = 1$ với mọi $n$. (Khi đó $\mathrm{SAT} \in \mathrm{P}$.)
:::

::: answer chk:npcr-isomorphism
1. Mệnh đề tuyển cuối cùng được viết hai lần liền nhau là $(x_5)$. Đứng sau nó là $(\neg x_6)$ và $(x_7)$, nên từ cần tìm là $01$.
2. Từ $1$ là giá trị của $g$ tại từ rỗng, và từ rỗng không phải là một giá trị của $f$. Xích dừng ở bên phải, nên $h(1)$ là từ rỗng. Xích của $01$ là $01, 0$, rồi tới từ rỗng ở bên trái. Xích này dừng ở bên trái, nên $h(01) = f(01) = 010$. Từ $0$ không phải là một giá trị của $g$, nên $h(0) = f(0) = 00$.
3. Khi chặn thời gian, và khi chỉ ra rằng các xích kết thúc. Nếu $f$ và $g$ chỉ là đơn ánh, thì một xích có thể vô hạn, hoặc có thể gồm một số từ tăng theo hàm mũ.
:::

::: answer chk:npcr-sparse
1. Có, theo @lem:npcr-pruning. Trong mỗi vòng, có không quá một từ với nhãn $t_0$ ở lại trong danh sách.
2. Đầu trái của $u^*$ có thể nằm bên trái $a^*$. Khi đó nhãn của $u^*$ không thuộc $S$, và nhãn này có thể bằng nhãn của một từ nằm xa hơn về bên trái. Vậy Bước 2 có thể bỏ $u^*$, và Bước 3 cũng có thể làm như vậy.
3. Bây giờ $B = 2^{\sqrt{q(N)}}$. Nếu phép quy dẫn chỉ làm cho các từ dài ra theo một hệ số hằng số, thì $\mathrm{SAT}$ quyết định được trong thời gian $2^{O(\sqrt N)}$. Nếu $q(N)$ tăng như $N^2$ hoặc nhanh hơn, thì chứng minh không cho gì tốt hơn việc kiểm tra mọi phép gán.
:::

::: answer chk:npcr-universal-search
1. Từ $2^{j - 8} \geq 40$ ta được $j = 14$, khi $A_4$ được $64$ bước. Chương trình $A_3$ thành công muộn hơn, trong giai đoạn $16$.
2. Tổng trở thành $2^j \sum_{i \leq j/2} 2^i$, khoảng $2^{3j/2}$. Vậy chi phí cho tới lúc thành công sẽ tăng như $t^{3/2}$ chứ không như $t \log t$.
3. Chạy $W$ trên $\varphi$ trong $r(|\varphi|)$ bước. Nếu máy đã dừng, trả lời “có”. Nếu máy chưa dừng, thì $\varphi$ không thỏa được, và ta trả lời “không”.
:::

::: answer chk:npcr-tfnp
1. Ta có $3^3 = 27 \equiv 1 \pmod{13}$, nên $3^{12/2} \equiv 1$, và $g = 3$ không đạt với $q = 2$. Với $g = 2$, ta có $2^6 \equiv 12$, $2^4 \equiv 3$ và $2^{12} \equiv 1$. Cùng với chứng chỉ của $3$, điều này chứng minh rằng $13$ là số nguyên tố.
2. Máy $M$ đúng với mỗi bộ giải, và một bộ giải là một hàm. Nếu cùng một câu hỏi nhận hai câu trả lời khác nhau, thì không bộ giải nào cho danh sách này, và $M$ có thể nói bất cứ điều gì.
3. Không. Với một đỉnh $y$, ta kiểm tra được trong thời gian đa thức rằng $y$ có bậc lẻ, nhưng ta không biết phép kiểm tra nhanh nào cho việc $y$ nằm trên đường đi bắt đầu từ đỉnh đã biết. Vậy ta không biết quan hệ này có quyết định được trong thời gian đa thức hay không.
:::

::: answer chk:npcr-link-isomorphism
1. Mỗi đường đi có $2$ tự đẳng cấu. Vậy có $2 \cdot 2 = 4$ tự đẳng cấu giữ nguyên hai phần và $4$ tự đẳng cấu đổi chỗ chúng, tổng cộng là $8$.
2. Mỗi phần tử của nhóm là một tích các phần tử sinh. Một tích các hoán vị giữ nguyên hai phần cũng giữ nguyên chúng. Vậy nếu có một phần tử nào đó đổi chỗ hai phần, thì có một phần tử sinh làm như vậy.
:::

## Bài tập

::: solution exr:npcr-tally-sparse
Các từ có độ dài không vượt quá $n$ trong một tập đơn ký hiệu nằm trong số $1^0, 1^1, \dots, 1^n$. Vậy có không quá $n + 1$ từ, và tập mọi $1^m$ có đúng $n + 1$ từ. Vậy $p(n) = n + 1$ là cận nhỏ nhất. Tập $\{ 0^m : m \geq 0 \}$ là tập thưa, có một từ với mỗi độ dài, và không phải là tập đơn ký hiệu.
:::

::: solution exr:npcr-three-sat-padding
$$ \mathrm{pad}(\varphi, 10) = (x_1 \vee \neg x_2 \vee x_3) \wedge (x_4 \vee x_5 \vee x_6) \wedge (x_4 \vee x_5 \vee x_6) \wedge (x_7 \vee x_8 \vee x_9) \wedge (\neg x_{10} \vee \neg x_{11} \vee \neg x_{12}) . $$

1. Các mệnh đề tuyển mới không có biến nào chung với $\varphi$ và không có biến nào chung với nhau, trừ hai mệnh đề bằng nhau. Mỗi mệnh đề trong số đó đều có thể được thỏa mãn. Vậy công thức mới thỏa được khi và chỉ khi $\varphi$ thỏa được.
2. Mã mới chứa mã của $\varphi$ và ít nhất thêm một chữ cái cho mỗi chữ cái của $y$ và cho dấu mốc.
3. Dấu mốc là mệnh đề tuyển cuối cùng được viết hai lần liền nhau, vì các mệnh đề tuyển đứng sau nó có các biến khác nhau. Các dấu đứng sau dấu mốc cho $y$.

Nếu $x$ không phải là mã, thì thay cho $\varphi$ là tám mệnh đề tuyển trên ba biến, lặp lại $|x| + 1$ lần. Không phép gán nào thỏa mãn cả tám mệnh đề, nên câu trả lời là “không”, đúng như phải có với $x$. Công thức này dài hơn $x$. Hai mệnh đề tuyển liên tiếp trong công thức luôn khác nhau, nhưng ta thậm chí không cần điều này, vì dấu mốc đứng sau đó.
:::

::: solution exr:npcr-primes
*Không phải số nguyên tố.* Chứng chỉ cho $M \geq 2$ là một ước $d$ với $1 < d < M$. Các số $0$ và $1$ không cần chứng chỉ. Vậy $\mathrm{PRIMES} \in \mathrm{coNP}$.

*Số nguyên tố.* Chứng chỉ là cây các chứng chỉ Pratt của @sec:npcr-tfnp. Theo @prop:npcr-pratt, chứng chỉ này chỉ tồn tại với các số nguyên tố, và theo @lem:npcr-generator, mỗi số nguyên tố có một chứng chỉ. Nó có $O(\log^2 p)$ chữ số và được kiểm tra trong thời gian đa thức theo $\log p$. Vậy $\mathrm{PRIMES} \in \mathrm{NP}$.

*Số nguyên tố $29$.* Ta có $28 = 2^2 \cdot 7$ và lấy $g = 2$. Khi đó $2^{14} \equiv 28$, $2^4 \equiv 16$ và $2^{28} \equiv 1 \pmod{29}$. Với $7$, ta có $6 = 2 \cdot 3$ và lấy $g = 3$: ta được $3^3 \equiv 6$, $3^2 \equiv 2$, $3^6 \equiv 1 \pmod 7$. Với $3$, lấy $g = 2$: ta được $2^1 \equiv 2$ và $2^2 \equiv 1 \pmod 3$.
:::

::: solution exr:npcr-factor
Cho $N \geq 2$. Số $d$ nhỏ nhất sao cho $\langle N, d \rangle \in \mathrm{FACTOR}$ là ước $p > 1$ nhỏ nhất của $N$, và ước này là số nguyên tố. Đặt câu hỏi với $d = 2, 4, 8, \dots$ cho tới khi câu trả lời là “có”, tại $d = 2^i$. Ở đây $i = \lceil \log p \rceil$. Sau đó chia đôi khoảng từ $2^{i-1}$ tới $2^i$ nhiều lần liên tiếp, với thêm $i - 1$ câu hỏi, để tìm $p$. Tổng cộng có $2 \lceil \log p \rceil - 1 < 2 \log p + 1$ câu hỏi. Sau đó tiếp tục với $N / p$. Các lôgarit của các thừa số nguyên tố có tổng là $\log N$, và có không quá $\log N$ thừa số. Vậy ít hơn $3 \log N$ câu hỏi là đủ. Mỗi câu hỏi mất thời gian đa thức theo $\log N$.

Một số có $600$ chữ số nhỏ hơn $10^{600} < 2^{1994}$. Vậy ít hơn $5982$ câu hỏi là đủ.
:::

::: solution exr:npcr-count-sets
Một tập đơn ký hiệu được cho bởi một tập số tự nhiên. Vậy có $2^{\aleph_0}$ tập đơn ký hiệu, tức là không đếm được. Mỗi tập đơn ký hiệu đều thưa, và tất cả chỉ có $2^{\aleph_0}$ tập các từ. Vậy cũng có $2^{\aleph_0}$ tập thưa.

Cho tới độ dài $n$ có $2^{n+1}$ phần có thể có của các tập đơn ký hiệu, vì mỗi từ trong $n + 1$ từ có thể thuộc tập hoặc không. Có $2^{n+1} - 1$ từ có độ dài không vượt quá $n$. Một phần có không quá $p(n)$ từ được cho bởi một danh sách gồm $p(n)$ mục, trong đó mỗi mục là một từ hoặc một dấu cho “không có từ nào”. Vậy có không quá $(2^{n+1})^{p(n)} = 2^{(n+1) p(n)}$ phần của các tập thưa. Số tập gồm các từ có độ dài không vượt quá $n$ là $2^{2^{n+1} - 1}$. Với $n$ lớn, số này lớn hơn rất nhiều, vì $(n + 1) p(n)$ là đa thức.
:::

::: solution exr:npcr-exp-nexp
Cho $A \in \mathrm{NEXP}$ được một máy không tất định quyết định trong thời gian $c \, 2^{n^k}$, với $k \geq 1$. Đặt $A' = \{ x \, 0 \, 1^{|x|^k} : x \in A \}$. Một từ đã chèn có độ dài $m = n + 1 + n^k$. Một máy không tất định kiểm tra dạng của từ và chạy máy cho $A$ trên $x$, việc này mất không quá $c \, 2^{n^k} \leq c \, 2^m$ bước. Vậy $A' \in \mathrm{NE} = \mathrm{E}$. Để quyết định $A$, viết $x \, 0 \, 1^{n^k}$ và chạy máy cho $A'$, trong thời gian $2^{O(n + 1 + n^k)}$. Vậy $A \in \mathrm{EXP}$.

Theo chiều ngược lại, giả sử $\mathrm{EXP} = \mathrm{NEXP}$ và $A \in \mathrm{NE}$. Khi đó $A \in \mathrm{EXP}$, chẳng hạn trong thời gian $2^{n^5}$. Để xuống tới $2^{O(n)}$, ta sẽ phải làm cho các từ ngắn đi, mà việc chèn thêm chỉ làm cho chúng dài ra.
:::

::: solution exr:npcr-tally-converse
Giả sử $U_A \in \mathrm{NP}$. Với đầu vào $x$, viết $1^{m(x)}$ trong $2^{O(|x|)}$ bước, và chạy máy không tất định cho $U_A$. Máy này mất thời gian đa thức theo $m(x) < 2^{|x| + 1}$, tức là $2^{O(|x|)}$. Vậy $A \in \mathrm{NE}$.

Giả sử $A \in \mathrm{E}$. Với một từ có chứa chữ cái $0$, hoặc với từ rỗng, trả lời “không”. Với $1^m$, trong đó $m \geq 1$, đếm để tìm $\operatorname{bin}(m) = 1x$, và quyết định xem có $x \in A$ hay không. Việc này mất $2^{O(|x|)}$ bước, và vì $2^{|x|} \leq m$, số bước này là đa thức theo $m$. Vậy $U_A \in \mathrm{P}$.
:::

::: solution exr:npcr-graph-padding
Trong cả hai phần, ta mã hóa $y$ thành từ $y'$ gồm các chữ cái của $y$, mỗi chữ cái viết hai lần, rồi tới $01$. Ta đặt chữ cái cuối cùng của $y'$ lên đầu tiên, để một hàm giải mã bắt đầu từ đỉnh cuối cùng đọc $y'$ từ đầu. Hàm này đọc từng cặp chữ cái chừng nào hai chữ cái còn bằng nhau, và cặp $01$ cho biết phải dừng ở đâu. Nếu hết đỉnh, hàm cũng dừng.

(a) Cho $x$ là mã của $(G, k)$. Thêm ba đỉnh được nối với nhau và với mọi đỉnh của $G$. Sau đó, với mỗi chữ cái của $y'$, thêm một cặp đỉnh, có cạnh nối giữa chúng nếu chữ cái là $1$ và không có cạnh nối nếu chữ cái là $0$. Số mới là $k + 3$. Nếu $G$ có một clique với $k$ đỉnh, thì clique này cùng với ba đỉnh kia cho một clique với $k + 3$ đỉnh. Ngược lại, cho $K$ là một clique với $k + 3 \geq 3$ đỉnh. Một đỉnh của một cặp có không quá một láng giềng, nên $K$ không chứa đỉnh nào như vậy. Nếu ta bỏ ba đỉnh mới, thì còn lại ít nhất $k$ đỉnh của $G$. Hàm giải mã xem hai đỉnh cuối cùng, rồi hai đỉnh đứng trước chúng, và cứ như thế. Một từ không phải là mã được thay bằng đồ thị có $|x| + 2$ đỉnh và không có cạnh nào, với $k = 2$. Ma trận của đồ thị mới có nhiều hơn $|x| + |y|$ phần tử, vì có $4|y| + 7$ đỉnh được thêm vào.

(b) Với mỗi chữ cái của $y'$, dùng một bộ ba đỉnh $a, b, c$, với các cạnh $ab$ và $bc$, và với cạnh $ac$ chỉ khi chữ cái là $1$. Nối $v$ với đỉnh $a$ của bộ ba thứ nhất, và nối đỉnh $c$ của mỗi bộ ba với đỉnh $a$ của bộ ba tiếp theo. Nếu $G$ có một đường đi Hamilton, đi tiếp từ đỉnh cuối cùng của đường đi này tới $u$, tới $v$, rồi dọc theo xích. Ngược lại, giả sử đồ thị mới có một đường đi Hamilton. Khi bỏ cạnh $uv$, đồ thị tách thành hai phần, một phần gồm $G$ và $u$, phần kia gồm $v$ và xích. Vậy đường đi này dùng cạnh $uv$ đúng một lần. Phần của đường đi đứng trước cạnh này, hoặc đứng sau nó, là một đường đi qua mọi đỉnh của $G$ và qua $u$, và có $u$ ở một đầu. Bỏ $u$ đi, ta được một đường đi Hamilton của $G$. Một từ không phải là mã được thay bằng một đồ thị có $|x| + 2$ đỉnh và không có cạnh nào. Vì bài toán này là NP-đầy đủ (@exr:ckl-ham-path), nó đẳng cấu với $\mathrm{SAT}$ trong thời gian đa thức.
:::

::: solution exr:npcr-finite
Giả sử $F$ là một tập hữu hạn và NP-khó. Khi đó $\mathrm{SAT} \le_p F$. Một máy có một bảng cho $F$ quyết định $F$ trong thời gian đa thức, nên $\mathrm{SAT} \in \mathrm{P}$ và $\mathrm{P} = \mathrm{NP}$, mâu thuẫn. Một tập có phần bù hữu hạn cũng thuộc $\mathrm{P}$, với một bảng cho phần bù. Vậy tập đó cũng không phải là NP-khó.
:::

::: solution exr:npcr-tfnp-hard
Nếu $\mathrm{NP} = \mathrm{coNP}$, thì phần bù của $\mathrm{SAT}$ thuộc $\mathrm{NP}$. Vậy phần bù này có một bộ kiểm chứng $V$ với các chứng chỉ có độ dài đa thức. Cho $R$ gồm các cặp $(x, 1a)$ mà $x$ là mã của một công thức và $a$ thỏa mãn công thức đó, và các cặp $(x, 0z)$ mà $V$ chấp nhận $z$ làm chứng chỉ cho $x \notin \mathrm{SAT}$. Quan hệ này quyết định được trong thời gian đa thức. Với mỗi $x$, một trong hai loại $y$ tồn tại, vì $x$ thuộc $\mathrm{SAT}$ hoặc không. Vậy $R$ thuộc $\mathrm{TFNP}$.

Một máy quyết định $\mathrm{SAT}$ bằng một câu hỏi: máy hỏi $s(x)$ và nói “có” khi và chỉ khi chữ cái đầu tiên là $1$. Vậy $R$ là NP-khó.
:::

::: solution exr:npcr-sparse-conp
Phần bù của $\mathrm{Left}$ thuộc $\mathrm{coNP}$, nên phần bù này quy dẫn được về $S$ bằng một hàm $f$ nào đó. Như trước, gọi $B$ là cận cho số nhãn trong $S$, tính trên mọi độ dài mà nhãn có thể có, và gán cho $u$ nhãn của đầu phải của khoảng ứng với $u$. Cho $\varphi$ là một công thức thỏa được. Khi đó $a < a^*$ khi và chỉ khi nhãn của $a$ thuộc $S$.

Trong mỗi vòng, tách mọi từ. Sau đó, trong các từ có nhãn bằng nhau, giữ từ ngoài cùng bên trái, và nếu còn lại nhiều hơn $B + 1$ từ, chỉ giữ $B + 1$ từ ngoài cùng bên trái. Ta chỉ ra rằng $u^*$ ở lại. Đầu phải của $u^*$ lớn hơn hoặc bằng $a^*$, nên nhãn của $u^*$ không thuộc $S$. Một từ $u' < u^*$ có đầu phải nhỏ hơn $a^*$, nên nhãn của $u'$ thuộc $S$. Vậy $u'$ và $u^*$ có nhãn khác nhau, và $u^*$ không bị bỏ vì trùng nhãn. Sau bước này, các từ $u' < u^*$ trong danh sách có các nhãn khác nhau trong $S$, nên có không quá $B$ từ như vậy. Vậy $u^*$ là một trong $B + 1$ từ ngoài cùng bên trái.

Các danh sách có không quá $2(B + 1)$ từ sau khi tách, và cuối cùng có không quá $B + 1$ phép gán được kiểm tra. Nếu $\varphi$ không thỏa được, thì không phép kiểm tra nào thành công. Vậy $\mathrm{SAT} \in \mathrm{P}$.
:::

::: solution exr:npcr-slow-growth
(a) Ta có $n^{h(n)} = 2^{h(n) \log n} \geq 2^n$. Cho một từ $w$, tìm $\varphi$ với $n = |\varphi|$ và số $e$ các chữ số một, tính $h(n)$, và kiểm tra rằng $e = n^{h(n)}$, trong đó phép nhân dừng khi kết quả vượt quá $e$. Nếu đẳng thức này đúng, thì $|w| > 2^n$, và có không quá $2^n$ phép gán. Vậy ta kiểm tra được mọi phép gán trong thời gian đa thức theo $|w|$. Với $n = 1$, dùng một bảng.

(b) Trường hợp 1 dùng điều này. Nếu $S \in \mathrm{P}$, thì $H$ không đổi kể từ một lúc nào đó, và vì vậy ánh xạ từ $\varphi$ tới từ đã chèn mất thời gian đa thức. Với $h(n) = \lceil \log \log n \rceil$, từ đã chèn có khoảng $n^{\log \log n}$ chữ cái. Nếu $S_h \in \mathrm{P}$, ta chỉ được rằng $\mathrm{SAT}$ quyết định được trong thời gian $n^{O(\log \log n)}$. Điều này không mâu thuẫn với $\mathrm{P} \neq \mathrm{NP}$, nên ta không chỉ ra được $S_h \notin \mathrm{P}$. Trường hợp 2 cũng dùng được cho $h$, vì $h$ tiến tới vô cùng.

(c) Thứ nhất, có $2^{n+1} - 1$ từ có không quá $n$ chữ cái, và với nhiều từ trong số đó ta phải quyết định xem một công thức có độ dài gần bằng $n$ có thỏa được hay không. Vậy ta không thấy cách nào để tính hàm $H$ này trong thời gian đa thức theo $n$, và ta không biết có $S \in \mathrm{NP}$ hay không. Thứ hai, các máy $P_1, P_2, \dots$ có các cận thời gian đa thức khác nhau, và không đa thức nào chặn được tất cả các cận đó. Vậy chỉ một lần chạy của mỗi $P_i$ với $i \leq H(n)$ trên một từ có độ dài $n$ cũng có thể mất quá nhiều thời gian. Tiến trình $\Pi$ tránh được cả hai vấn đề, vì nó bị ngắt sau $n$ bước, dù đang ở đâu.
:::

::: solution exr:npcr-incomparable
Cho $f_1, f_2, \dots$ là một danh sách mọi hàm tính được trong thời gian đa thức, được cho bởi các máy có đồng hồ như trong @prop:tihi-clocked-list, nhưng có đầu ra. Ta xây dựng một tiến trình $R$ với các giai đoạn $k = 1, 2, \dots$, và gọi $\sigma(n)$ là giai đoạn của tiến trình sau $n$ bước. Đặt
$$ A = \{ x \in \mathrm{SAT} : \sigma(|x|) \text{ lẻ} \}, \qquad B = \{ x \in \mathrm{SAT} : \sigma(|x|) \text{ chẵn} \} . $$

*Tiến trình.* Giả sử giai đoạn $k = 2i - 1$ bắt đầu sau $r$ bước. Tiến trình $R$ lần lượt đi qua các từ $x$ với $|x| \geq r$. Với mỗi từ, nó tính $f_i(x)$ và kiểm tra xem có đúng một trong hai khẳng định $x \in A$ và $f_i(x) \in B$ là đúng hay không. Nếu có, giai đoạn kết thúc. Trong giai đoạn $k = 2i$, nó làm như vậy với $A$ và $B$ đổi chỗ cho nhau. Để quyết định một câu hỏi như thế cho một từ $w$, tiến trình cần $\sigma(|w|)$. Trước đó nó đã viết $w$ ra, việc này mất $|w|$ bước, nên $\sigma(|w|)$ được cho bởi quá khứ của chính nó. Vậy $\sigma$ được định nghĩa đúng đắn, và $\sigma(n)$ được tính từ $1^n$ trong thời gian đa thức, như trong @lem:npcr-ladner-h. Vậy $A, B \in \mathrm{NP}$.

*Mỗi giai đoạn đều kết thúc.* Giả sử giai đoạn $k = 2i - 1$ bắt đầu sau $r$ bước và không bao giờ kết thúc. Khi đó $\sigma(n) = k$ với mọi $n \geq r$. Vậy $B$ chỉ chứa các từ có ít hơn $r$ chữ cái, và $B$ hữu hạn. Với $|x| \geq r$, ta có $x \in A$ khi và chỉ khi $x \in \mathrm{SAT}$. Vì không tìm thấy chỗ khác nhau nào, $x \in \mathrm{SAT}$ khi và chỉ khi $f_i(x) \in B$, với mọi $x$ sao cho $|x| \geq r$. Điều này cho một cách quyết định $\mathrm{SAT}$ trong thời gian đa thức, mâu thuẫn. Với $k$ chẵn, đổi chỗ $A$ và $B$.

Vậy với mỗi $i$, hàm $f_i$ không phải là một phép quy dẫn từ $A$ về $B$, và cũng không phải là một phép quy dẫn từ $B$ về $A$.

*Trung gian.* Tập $B$ không rỗng, vì tập rỗng quy dẫn được về $A$, do $A$ không phải là tập mọi từ. Tập $B$ cũng không phải là tập mọi từ. Vậy nếu $A \in \mathrm{P}$, thì $A \le_p B$, mâu thuẫn. Nếu $A$ là NP-đầy đủ, thì $B \le_p A$, mâu thuẫn. Điều tương tự đúng khi đổi chỗ $A$ và $B$.
:::

::: solution exr:npcr-density
Cho $f_1, f_2, \dots$ như trong lời giải của @exr:npcr-incomparable. Ta lại có một tiến trình $R$, và $\sigma(n)$ là giai đoạn của tiến trình sau $n$ bước. Đặt
$$ C = \{ 0x : x \in A \} \cup \{ 1x : x \in B, \ \sigma(|x|) \text{ chẵn} \} . $$
Giả sử giai đoạn $k$ bắt đầu sau $r$ bước.

- Nếu $k = 2i$, thì $R$ tìm một từ $x$ với $|x| \geq r$ sao cho đúng một trong hai khẳng định $x \in B$ và $f_i(1x) \in A$ là đúng.
- Nếu $k = 2i - 1$, thì $R$ tìm một từ $x$ sao cho đúng một trong hai khẳng định $x \in B$ và $f_i(x) \in C$ là đúng.

Để quyết định $A$ và $B$, tiến trình dùng các máy cố định cho hai tập này, và mọi bước của các máy đó đều được tính. Như trước, $\sigma$ được định nghĩa đúng đắn và được tính từ $1^n$ trong thời gian đa thức.

*Mỗi giai đoạn đều kết thúc.* Giả sử giai đoạn $k = 2i$ không bao giờ kết thúc. Khi đó $x \in B$ khi và chỉ khi $f_i(1x) \in A$, với mọi $x$ sao cho $|x| \geq r$. Với hữu hạn từ $x$ còn lại, dùng một từ cố định trong $A$ hoặc một từ cố định ngoài $A$. Đây là một phép quy dẫn từ $B$ về $A$, mâu thuẫn. Giả sử giai đoạn $k = 2i - 1$ không bao giờ kết thúc. Khi đó $f_i$ quy dẫn $B$ về $C$. Nhưng $\sigma(n)$ lẻ với mọi $n \geq r$, nên $C$ và $\{ 0x : x \in A \}$ chỉ khác nhau ở hữu hạn từ. Vậy $C \le_p A$, và $B \le_p A$, mâu thuẫn.

*Kết quả.* Trong giai đoạn $k = 2i$, tiến trình tìm ra một từ $x$. Khi tìm ra từ này, nó đã làm nhiều hơn $|x|$ bước và vẫn còn ở giai đoạn $k$, nên $\sigma(|x|) = k$ là số chẵn. Vậy $1x \in C$ khi và chỉ khi $x \in B$, và $f_i$ không quy dẫn $C$ về $A$. Các giai đoạn $2i - 1$ cho thấy không có $f_i$ nào quy dẫn $B$ về $C$.

*Các phép quy dẫn.* Ta có $A \le_p C$ nhờ $x \mapsto 0x$. Để có $C \le_p B$, đưa $0x$ tới $f(x)$, trong đó $f$ quy dẫn $A$ về $B$. Đưa $1x$ tới $x$ nếu $\sigma(|x|)$ chẵn. Mọi từ khác được đưa tới một từ cố định ngoài $B$. Một từ như vậy tồn tại: tập mọi từ quy dẫn được về $A$, vì $A$ không rỗng, còn $B$ thì không quy dẫn được về $A$.
:::

::: solution exr:npcr-clause-count
Một điều kiện trên $m$ biến cho $3 \cdot 2^m - 3$ mệnh đề tuyển. Có $2n + 2$ ảnh tức thời, mỗi ảnh có $9$ bit.

| Điều kiện | Số biến | Số mệnh đề tuyển cho mỗi điều kiện | Số điều kiện |
| --- | --- | --- | --- |
| bắt đầu | $4$ | $45$ | $1$ |
| trạng thái | $9 + 4 = 13$ | $24\,573$ | $2n + 1$ |
| ký hiệu làm việc, ô mới | $2$ | $9$ | $n + 2$ |
| ký hiệu làm việc, ô cũ | $9 + 2 = 11$ | $6141$ | $n$ |
| ký hiệu đầu vào, một chữ cái | $1 + 2 = 3$ | $21$ | $2n$ |
| ký hiệu đầu vào, một ký hiệu trống | $2$ | $9$ | $2$ |
| lựa chọn | $9$ | $1533$ | $2n + 2$ |
| kết thúc | $9$ | $1533$ | $1$ |
| các chữ cái của $x$ | | $1$ | $n$ |

Các đầu đọc ở trên một ô mới trong các bước $1, \dots, n + 1$ và $2n + 2$. Tổng các số hạng hằng số là $45 + 24\,573 + 18 + 18 + 3066 + 1533 = 29\,253$. Hệ số của $n$ là $49\,146 + 9 + 6141 + 42 + 3066 + 1 = 58\,405$. Với $n = 3$, có $175\,215 + 29\,253 = 204\,468$ mệnh đề tuyển. Phép kiểm thử của chương trình kiểm tra công thức này với $n \leq 4$.
:::

::: solution exr:npcr-uniform-diagonal
(a) Nếu một trong hai lớp rỗng, thì ta bỏ các giai đoạn dưới đây của lớp đó. Cho $C_1, C_2, \dots$ và $C'_1, C'_2, \dots$ là các danh sách của $\mathcal{C}_1$ và $\mathcal{C}_2$. Ta dùng một tiến trình $R$ và giai đoạn $\sigma(n)$ của tiến trình này sau $n$ bước, và đặt
$$ A = \{ x \in A_1 : \sigma(|x|) \text{ lẻ} \} \cup \{ x \in A_2 : \sigma(|x|) \text{ chẵn} \} . $$
Giả sử giai đoạn $k$ bắt đầu sau $r$ bước. Nếu $k = 2i - 1$, thì $R$ tìm một từ $x$ với $|x| \geq r$ mà ở đó $A_1$ và $C_i$ khác nhau. Nếu $k = 2i$, thì nó tìm một từ như vậy mà ở đó $A_2$ và $C'_i$ khác nhau. Tiến trình $R$ dùng các thuật toán cho $A_1$, $A_2$ và hai danh sách. Một từ $x$ như vậy tồn tại: nếu không, $A_1$ chỉ khác $C_i$ ở hữu hạn từ, nên $A_1 \in \mathcal{C}_1$, mâu thuẫn, và điều tương tự đúng cho $A_2$. Khi tìm ra $x$, tổng cộng $R$ đã làm nhiều hơn $|x|$ bước, nên $\sigma(|x|) = k$. Vậy $A$ khớp với $A_1$ ở $x$ nếu $k$ lẻ, và $A \neq C_i$. Theo cùng cách đó, $A \neq C'_i$ với mọi $i$.

Giả sử $A_1 \in \mathrm{P}$, và lấy $b_1 \in A_2$ và $b_0 \notin A_2$. Đưa $x$ tới $x$ nếu $\sigma(|x|)$ chẵn. Nếu $\sigma(|x|)$ lẻ, đưa $x$ tới $b_1$ nếu $x \in A_1$ và tới $b_0$ nếu không. Việc này mất thời gian đa thức, vì $\sigma(n)$ được tính từ $1^n$ trong thời gian đa thức. Vậy $A \le_p A_2$.

(b) Với $\mathrm{P}$, lấy các tập mà các máy $P_1, P_2, \dots$ của @prop:tihi-clocked-list quyết định. Với các tập NP-đầy đủ, cho $L_1, L_2, \dots$ là các tập của các máy không tất định có đồng hồ đa thức, đó là mọi tập trong $\mathrm{NP}$, và cho $f_1, f_2, \dots$ là các hàm tính được trong thời gian đa thức. Với mỗi cặp $(i, k)$, định nghĩa một tập $C_{i,k}$ như sau. Với đầu vào $x$, kiểm tra với mọi từ $z$ sao cho $|z| < |x|$ xem có phải $z \in \mathrm{SAT}$ khi và chỉ khi $f_k(z) \in L_i$ hay không. Nếu mọi phép kiểm tra thành công, thì $x \in C_{i,k}$ khi và chỉ khi $x \in L_i$. Nếu có một phép kiểm tra thất bại, thì $x \in C_{i,k}$ khi và chỉ khi $x \in \mathrm{SAT}$.

Nếu $f_k$ quy dẫn $\mathrm{SAT}$ về $L_i$, thì $C_{i,k} = L_i$ là NP-đầy đủ, và mỗi tập NP-đầy đủ xuất hiện theo cách này. Nếu không, thì có một phép kiểm tra thất bại với mọi $x$ đủ dài, và $C_{i,k}$ chỉ khác $\mathrm{SAT}$ ở hữu hạn từ. Một tập như vậy cũng là NP-đầy đủ: tập này thuộc $\mathrm{NP}$, và ta được một phép quy dẫn từ $\mathrm{SAT}$ nếu ta thay đổi ánh xạ đồng nhất ở hữu hạn từ này.

(c) Giả sử $\mathrm{P} \neq \mathrm{NP}$. Cho $A_1$ là tập rỗng và $\mathcal{C}_1$ là lớp các tập NP-đầy đủ. Không tập nào ngoài tập rỗng quy dẫn được về $A_1$, nên $A_1 \notin \mathcal{C}_1$. Đặt $A_2 = \mathrm{SAT}$ và $\mathcal{C}_2 = \mathrm{P}$. Lớp $\mathrm{P}$ đóng với các thay đổi hữu hạn. Lớp $\mathcal{C}_1$ cũng vậy: cho $C$ là một tập NP-đầy đủ và cho $C'$ là một tập chỉ khác $C$ ở hữu hạn từ. Theo @exr:npcr-finite, cả $C$ và phần bù của nó đều vô hạn, nên $C'$ chứa một từ $b_1$ và không chứa một từ $b_0$ nào đó. Trong một phép quy dẫn từ $\mathrm{SAT}$ về $C$, thay mỗi giá trị mà ở đó $C$ và $C'$ khác nhau bằng $b_1$ hoặc $b_0$. Bây giờ (a) cho một tập $A \le_p \mathrm{SAT}$ không phải là NP-đầy đủ và cũng không thuộc $\mathrm{P}$. Vì $A \le_p \mathrm{SAT}$, tập này thuộc $\mathrm{NP}$.
:::

::: solution exr:npcr-compute-pruning
Phép kiểm thử `TestCompute` của gói cho các số sau đây với $50$ công thức trong mỗi hàng.

| $m$ | $B$ | Trung bình | Giá trị lớn nhất | $2Bm$ | Số nút của cây |
| --- | --- | --- | --- | --- | --- |
| $8$ | $4$ | $50.9$ | $54$ | $64$ | $510$ |
| $8$ | $8$ | $84.9$ | $94$ | $128$ | $510$ |
| $12$ | $4$ | $83.1$ | $86$ | $96$ | $8190$ |
| $12$ | $8$ | $149.2$ | $158$ | $192$ | $8190$ |
| $16$ | $4$ | $115.4$ | $118$ | $128$ | $131\,070$ |
| $16$ | $8$ | $210.7$ | $220$ | $256$ | $131\,070$ |

Các số tăng như $m$ chứ không như $2^m$. Chúng luôn nhỏ hơn $2Bm$ một chút. Trong các vòng đầu tiên, cây có ít hơn $2B$ từ, và về sau một số từ có nhãn bằng nhau, nên danh sách thường ngắn hơn $B$.
:::

::: solution exr:npcr-lean
Định lý `schroeder_bernstein_of_rel` cho một song ánh $h$ sao cho $x$ và $h(x)$ thỏa mãn một quan hệ đã chọn, miễn là quan hệ này đúng với mọi cặp $(x, f(x))$ và $(g(y), y)$. Ta lấy quan hệ nói lên cả hai điều mà ta muốn.

```lean
import Mathlib.SetTheory.Cardinal.SchroederBernstein

open Function in
theorem same_set {A B : Set (List Bool)} {f g : List Bool → List Bool}
    (hf : Injective f) (hg : Injective g)
    (hA : ∀ x, x ∈ A ↔ f x ∈ B) (hB : ∀ y, y ∈ B ↔ g y ∈ A)
    (hlen : ∀ y, y.length < (g y).length) :
    ∃ h : List Bool → List Bool, Bijective h ∧ (∀ x, x ∈ A ↔ h x ∈ B) ∧
      ∀ x, (h x).length ≤ max (f x).length x.length := by
  obtain ⟨h, hb, hR⟩ := Embedding.schroeder_bernstein_of_rel hf hg
    (fun x y => (x ∈ A ↔ y ∈ B) ∧ y.length ≤ max (f x).length x.length)
    (fun x => ⟨hA x, le_max_left _ _⟩)
    (fun y => ⟨(hB y).symm, (hlen y).le.trans (le_max_right _ _)⟩)
  exact ⟨h, hb, fun x => (hR x).1, fun x => (hR x).2⟩
```

Định lý này không nói rằng $h$ và $h^{-1}$ tính được trong thời gian đa thức. Muốn vậy, ta cần thêm hai điều: các hàm ngược của $f$ và $g$ tính được trong thời gian đa thức, và các xích ngắn.
:::
