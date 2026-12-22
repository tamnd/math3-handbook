---
title: Bổ đề
source: content/D2-combinatorics/02-lgv/02-lgv-lemma.md
source_hash: "e6a6d6e6"
translator: agent
reviewed_by: ""
---

Định thức của ma trận đường đi là một tổng có dấu trên các hoán vị. Mục này đọc mỗi số hạng của tổng đó như một họ đường đi, rồi triệt tiêu các họ có hai đường đi gặp nhau. Những gì còn lại là các họ đường đi không chạm nhau. Đây là **bổ đề Lindström-Gessel-Viennot**.

## Họ đường đi

::: definition def:lgv-path-family (Họ đường đi)
Cho $G$ là một đồ thị có hướng hữu hạn không có chu trình với các nguồn $a_1, \dots, a_k$ và các đích $b_1, \dots, b_k$. Một **họ đường đi** là một cặp $(\sigma, \mathbf{P})$ gồm một hoán vị $\sigma$ của $[k]$ và một danh sách $\mathbf{P} = (P_1, \dots, P_k)$ trong đó $P_i$ là một đường đi từ $a_i$ tới $b_{\sigma(i)}$. Dấu của nó là $\operatorname{sgn} \sigma$ và trọng số của nó là $w(\mathbf{P}) = w(P_1) w(P_2) \cdots w(P_k)$.
:::

::: lean def:lgv-path-family
:::

::: definition def:lgv-nonintersecting (Họ đường đi không giao nhau)
Một họ đường đi là **không giao nhau** nếu không có hai đường đi nào của nó có một đỉnh chung. Hai đường đi có một đỉnh chung thì gặp nhau tại đó.
:::

::: lean def:lgv-nonintersecting
:::

Các đường đi gặp nhau có thể cắt nhau hay chỉ chạm nhau, và một đỉnh chung có thể là một đầu mút của một đường đi. Trong @fig:lgv-opening ba đường đi không gặp nhau, nên chúng tạo thành một họ không giao nhau với $\sigma$ là hoán vị đồng nhất.

Theo @thm:det-formula,
$$ \det M = \sum_{\sigma} \operatorname{sgn} \sigma \prod_{i=1}^{k} m(a_i, b_{\sigma(i)}) = \sum_{\sigma} \operatorname{sgn} \sigma \prod_{i=1}^{k} \sum_{P_i \colon a_i \to b_{\sigma(i)}} w(P_i) . $$
Khai triển tích của các tổng: một số hạng chọn một đường đi $P_i$ từ $a_i$ tới $b_{\sigma(i)}$ cho mỗi $i$. Vậy
$$ \det M = \sum_{(\sigma, \mathbf{P})} \operatorname{sgn} \sigma \; w(\mathbf{P}) , $$ {#eq:lgv-det-families}
tổng lấy trên mọi họ đường đi. Theo ngôn ngữ của Chương 1, $\det M$ là tổng có dấu của tập các họ đường đi, với dấu $\operatorname{sgn} \sigma$ và trọng số $w(\mathbf{P})$.

## Phép tráo đuôi

::: theorem thm:lgv-lemma (Bổ đề Lindström-Gessel-Viennot) {lean="none: the sign-reversing tail-swap involution on path families is long"}
Cho $G$ là một đồ thị có hướng hữu hạn không có chu trình với các trọng số trong một vành giao hoán, với các nguồn $a_1, \dots, a_k$, các đích $b_1, \dots, b_k$ và ma trận đường đi $M$. Khi đó
$$ \det M = \sum_{(\sigma, \mathbf{P}) \text{ không giao nhau}} \operatorname{sgn} \sigma \; w(\mathbf{P}) , $$ {#eq:lgv-lemma}
tổng lấy trên các họ đường đi không giao nhau.
:::

::: proof
Theo @eq:lgv-det-families, $\det M$ là tổng có dấu của mọi họ đường đi. Ta đưa ra một phép đối hợp $\iota$ trên các họ đường đi, giữ cố định các họ không giao nhau, còn với các họ khác thì giữ nguyên trọng số và đổi dấu. Khi đó @thm:invol-signed-sum cho @eq:lgv-lemma.

Cho $(\sigma, \mathbf{P})$ là một họ trong đó có hai đường đi gặp nhau. Gọi $i$ là chỉ số nhỏ nhất sao cho $P_i$ gặp một đường đi khác. Gọi $v$ là đỉnh đầu tiên của $P_i$ nằm trên một đường đi khác, và gọi $j$ là chỉ số nhỏ nhất $j \ne i$ sao cho $v$ nằm trên $P_j$. Viết $P_i = H_i T_i$ và $P_j = H_j T_j$, trong đó phần đầu $H$ chạy tới $v$ và phần đuôi $T$ chạy tiếp từ $v$. [Phép tráo đuôi]{.idx} cho các đường đi mới
$$ P'_i = H_i T_j , \qquad P'_j = H_j T_i , $$
và giữ nguyên mọi đường đi khác. Bây giờ $P'_i$ đi từ $a_i$ tới $b_{\sigma(j)}$ và $P'_j$ đi từ $a_j$ tới $b_{\sigma(i)}$. Vậy họ mới thuộc về hoán vị $\sigma' = \sigma \circ (i \; j)$, có dấu ngược lại theo @lem:sign-exchange. Các đường đi mới dùng cùng các cạnh như các đường đi cũ, nên trọng số không đổi.

Còn phải chứng tỏ rằng một phép tráo đuôi thứ hai cho lại $(\sigma, \mathbf{P})$. Để làm điều đó, chỉ cần họ mới có cùng $i$, $v$ và $j$. Tập các đỉnh mà $P'_i$ và $P'_j$ cùng phủ bằng tập mà $P_i$ và $P_j$ phủ. Vậy một đường đi $P_l$ với $l < i$ cũng không gặp đường đi nào khác trong họ mới, và $P'_i$ vẫn gặp $P'_j$ tại $v$. Vậy $i$ giữ nguyên. Các đỉnh của $P'_i$ trước $v$ là các đỉnh của $H_i$. Không đỉnh nào trong số đó nằm trên một đường đi cũ khác $P_i$. Chúng cũng không nằm trên $T_i$, vì một đường đi không lặp lại một đỉnh. Vậy không đỉnh nào nằm trên $P'_j$ hay trên một đường đi khác, và $v$ giữ nguyên. Các đường đi qua $v$ là $P'_i$, $P'_j$ và cùng các đường đi khác như trước, nên $j$ giữ nguyên.
:::

@fig:lgv-tail-swap cho thấy một phép tráo. Hai đường đi gặp nhau hai lần, nhưng chỉ điểm gặp đầu tiên trên $P_1$ được tính, và sau phép tráo nó vẫn là điểm gặp đầu tiên.

::: figure fig:lgv-tail-swap {fig=d2-lgv-tail-swap width=1.0}
Phép tráo đuôi. Bên trái: $P_1$ từ $A_1$ tới $B_1$, nét liền, và $P_2$ từ $A_2$ tới $B_2$, nét đứt, gặp nhau lần đầu tại $v$. Bên phải: sau $v$ mỗi đường đi theo đường kia, nên các đường đi mới kết thúc tại $B_2$ và $B_1$. Một phép tráo thứ hai tại $v$ cho lại các đường đi cũ.
:::

::: pitfall
Ba lựa chọn không được thay đổi qua phép tráo. Một quy tắc như "lấy cặp nhỏ nhất $i < j$ các đường đi gặp nhau, và tráo tại đỉnh chung đầu tiên của chúng" có thể sai khi có ba đường đi. Sau phép tráo, $P'_i$ mang phần đuôi của $P_j$, phần này có thể gặp một đường đi $P_l$ với $l < j$ mà $P_i$ không gặp. Khi đó phép tráo tiếp theo dùng cặp $(i, l)$ và không hoàn tác phép tráo thứ nhất. Khi thiết kế một ánh xạ như vậy, hãy kiểm tra rằng mỗi lựa chọn là như nhau đối với họ mới (@exr:lgv-swap-involution).
:::

Trong ví dụ của @fig:lgv-path-matrix, bổ đề nói rằng sáu số hạng của định thức thu gọn lại thành các họ không giao nhau. Có bốn họ như vậy, tất cả với $\sigma$ là hoán vị đồng nhất. Nếu $a_2$ đi qua $v_1$, thì $a_1$ phải đi thẳng tới $b_1$, và $a_3$ đi đường nào cũng được, cho ta hai họ có trọng số 2. Nếu $a_2$ đi qua $v_2$, thì $a_3$ đi thẳng tới $b_3$, và $a_1$ đi đường nào cũng được, cho ta hai họ có trọng số 1. Tổng là $2 + 2 + 1 + 1 = 6 = \det M$. Phép kiểm thử `TestLemmaOnGrids` kiểm tra bổ đề trên 300 lưới nhỏ với các nguồn, các đích và các trọng số ngẫu nhiên, đối chiếu với hàm `SignedFamilies`, hàm liệt kê từng họ không giao nhau một.

Bổ đề không có điều kiện nào về vị trí của các nguồn và các đích, và tổng có thể có các số hạng mang cả hai dấu. Mục tiếp theo tìm xem khi nào chỉ hoán vị đồng nhất còn lại. Khi đó định thức là một số đếm, không có dấu.

::: check chk:lgv-lemma
1. Viết ra sáu số hạng của $\det M$ với ma trận của @fig:lgv-path-matrix. Những hoán vị nào cho một số hạng khác không?
2. Trong ô bên trái của @fig:lgv-tail-swap, các đường đi gặp nhau tại $v = (2, 2)$ và tại $(3, 3)$. Thay vào đó, hãy tráo các phần đuôi tại $(3, 3)$. Sau đó áp dụng phép tráo của chứng minh cho kết quả. Bạn có được cặp cũ không?
:::
