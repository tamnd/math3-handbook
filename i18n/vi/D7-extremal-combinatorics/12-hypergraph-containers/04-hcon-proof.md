---
title: "Chứng minh bổ đề container"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/04-hcon-proof.md
source_hash: "97282cb5"
translator: agent
reviewed_by: ""
---

## Một bước với các bộ ba

Ta bắt đầu bằng một ví dụ. Siêu đồ thị của ví dụ này ứng với phương trình $x + y = z$.

::: example ex:hcon-link (Từ bộ ba đến cặp)
Cho $V = [7]$, và cho các cạnh của $\mathcal{H}$ là chín bộ ba $\{x, y, x + y\}$ với $x < y$ và $x + y \le 7$:
$$ 123, \ 134, \ 145, \ 156, \ 167, \ 235, \ 246, \ 257, \ 347 . $$
Số 1 nằm trong năm bộ ba, và mỗi số khác nằm trong không quá bốn bộ ba. Cho $I$ là một tập độc lập. Ta hỏi: có phải $1 \in I$ không?

Nếu câu trả lời là “không”, ta loại 1 và xét các bộ ba khác.

Nếu câu trả lời là “có”, thì $I$ không chứa đồng thời 2 và 3, vì $123$ là một cạnh. Tương tự, tập này không chứa trọn cặp nào trong các cặp $34$, $45$, $56$, $67$. Vậy $I$ là một tập độc lập trong đồ thị có năm cạnh này. Đồ thị đó là một đường đi (@fig:hcon-link). Câu hỏi về các bộ ba đã trở thành một câu hỏi về các cặp, và thêm một bước nữa thuộc loại này dẫn đến các phần tử riêng lẻ, và những phần tử này bị loại.
:::

::: figure fig:hcon-link {fig=d7-hcon-link width=1}
Một bước từ bộ ba đến cặp, với các bộ ba $\{x, y, x + y\}$ trong $[7]$. Bên trái: năm bộ ba chứa 1, được vẽ thành các tam giác. Bên phải: nếu $1 \in I$, thì $I$ không chứa hai đỉnh kề nhau nào trên đường đi $2, 3, \dots, 7$.
:::

Nói chung, một câu trả lời “có” chỉ cho ít cặp. Vì vậy một bước của chứng minh đặt nhiều câu hỏi, cho đến khi có $b$ câu trả lời “có”, và thu thập mọi cặp do các câu trả lời này sinh ra. Có một mối nguy hiểm. Các cặp có thể tập trung vào một chỗ: một đỉnh $u$ có thể nằm trong nhiều cặp. Khi đó bước tiếp theo loại $u$ và hầu như không loại gì khác. Vì vậy ta phải theo dõi các bậc trong siêu đồ thị mới. Khi một tập $T$ có bậc lớn trong siêu đồ thị đó, ta không tạo thêm cạnh nào chứa $T$ nữa.

## Một vòng

Cho $\mathcal{H}$, $V$, $N$, $b$ và $r$ như trong @lem:hcon-container. Nếu $b > N$, ta thay $b$ bằng $N$. Khi đó @eq:hcon-condition vẫn đúng, vì theo @eq:hcon-delta-falls, ta có $\Delta_\ell(\mathcal{H}) \le \Delta_1(\mathcal{H}) \le e(\mathcal{H})/r$. Cận $(k-1)b$ của dấu vân tay trở nên nhỏ hơn. Vậy từ đây ta giả sử $b \le N$. Ta cố định một thứ tự của $V$.

Trong quá trình chứng minh, cùng một cặp có thể sinh ra từ hai bộ ba khác nhau. Ta phải đếm cặp đó hai lần, nếu không phép đếm cạnh sẽ sai. Với $1 \le i \le k$, một *$i$-họ* là một danh sách hữu hạn các tập con có $i$ phần tử của $V$, trong đó một tập có thể xuất hiện nhiều lần. Ta viết $e(\mathcal{G})$ cho độ dài của danh sách, và $d_{\mathcal{G}}(T)$ cho số thành viên của danh sách chứa $T$. Vậy một thành viên xuất hiện ba lần được đếm ba lần. Ta định nghĩa $\Delta_\ell(\mathcal{G})$ như trước. Siêu đồ thị $\mathcal{H}$ là một $k$-họ. Một tập là độc lập trong $\mathcal{G}$ nếu nó không chứa thành viên nào của $\mathcal{G}$.

Chứng minh dựng các họ $\mathcal{G}_k = \mathcal{H}, \mathcal{G}_{k-1}, \dots, \mathcal{G}_1$, trong đó $\mathcal{G}_i$ là một $i$-họ. Các cận cho bậc của các họ này là
$$ D_\ell^{(i)} = 2^{k-i} \Big( \frac bN \Big)^{k - i + \ell - 1} \frac{e(\mathcal{H})}{r} \qquad (1 \le \ell \le i \le k) . $$ {#eq:hcon-degree-bounds}
Với $i = k$, đây là các cận trong @eq:hcon-condition. Từ định nghĩa suy ra ngay hai hệ thức:
$$ D_{\ell+1}^{(i)} = \tfrac12 D_\ell^{(i-1)} , \qquad D_\ell^{(i)} = \frac{N}{2b}\, D_\ell^{(i-1)} \qquad (1 \le \ell \le i - 1) . $$ {#eq:hcon-bounds-relations}

::: algorithm alg:hcon-round (Một vòng của bổ đề container)
Đầu vào: một số $i$ với $1 \le i \le k$, một $i$-họ $\mathcal{G}$ và một tập $I \subseteq V$.

1. Bắt đầu với $\mathcal{A} = \mathcal{G}$, một $(i-1)$-họ rỗng $\mathcal{G}^*$, và $S_i = W_i = \emptyset$.
2. Nếu $\mathcal{A}$ không có thành viên nào, thì dừng lại. Nếu $i \ge 2$ và $\lvert S_i \rvert = b$, thì dừng lại. Kết quả là $S_i$, $W_i$ và $\mathcal{G}^*$.
3. Gọi $v$ là một đỉnh có bậc lớn nhất trong $\mathcal{A}$. Nếu có nhiều đỉnh như vậy, lấy đỉnh đầu tiên theo thứ tự của $V$.
4. Nếu $v \in I$, đưa $v$ vào $S_i$, và với mỗi thành viên $E$ của $\mathcal{A}$ thỏa mãn $v \in E$, thêm $E \setminus \{v\}$ vào $\mathcal{G}^*$. Nếu $v \notin I$, đưa $v$ vào $W_i$.
5. Xóa khỏi $\mathcal{A}$ mọi thành viên chứa $v$. Sau đó xóa khỏi $\mathcal{A}$ mọi thành viên chứa một tập *đầy*. Một tập $T$ với $1 \le \lvert T \rvert \le i - 1$ là đầy nếu $d_{\mathcal{G}^*}(T) > \frac12 D_{\lvert T \rvert}^{(i-1)}$. Quay lại bước 2.
:::

Trong bước 3, họ $\mathcal{A}$ có ít nhất một thành viên, nên $v$ có bậc dương. Sau bước 5, bậc của $v$ trong $\mathcal{A}$ bằng 0. Vậy trong một vòng, không đỉnh nào được hỏi đến hai lần, và vòng này kết thúc. Tập $W_i$ là tập các đỉnh mà vòng này loại.

::: lemma lem:hcon-round (Một vòng làm được gì)
Cho $1 \le i \le k$, cho $\mathcal{G}$ là một $i$-họ với $\Delta_\ell(\mathcal{G}) \le D_\ell^{(i)}$ khi $1 \le \ell \le i$, và cho $I$ là một tập độc lập trong $\mathcal{G}$. Gọi $S_i$, $W_i$ và $\mathcal{G}^*$ là kết quả của @alg:hcon-round.

1. Tập $I$ độc lập trong $\mathcal{G}^*$. Nếu $i = 1$, thì $S_1 = \emptyset$ và $\mathcal{G}^*$ không có thành viên nào.
2. Nếu $i \ge 2$, thì $\Delta_\ell(\mathcal{G}^*) \le D_\ell^{(i-1)}$ với $1 \le \ell \le i - 1$.
3. Nếu $i \ge 2$, thì
$$ e(\mathcal{G}) \le 2^i\, \frac Nb\, e(\mathcal{G}^*) + \lvert W_i \rvert \, D_1^{(i)} . $$ {#eq:hcon-edge-count}
Nếu $i = 1$, thì $e(\mathcal{G}) \le \lvert W_1 \rvert \, D_1^{(1)}$.
:::

::: proof
*Phần 1.* Mỗi thành viên của $\mathcal{G}^*$ có dạng $E \setminus \{v\}$ với $v \in I$ và $E$ thuộc $\mathcal{G}$. Nếu thành viên đó là tập con của $I$, thì $E \subseteq I$, và điều này không thể xảy ra. Nếu $i = 1$ và ta hỏi về $v$, thì $\{v\}$ là một thành viên của $\mathcal{G}$, nên $v \notin I$. Do đó không có câu trả lời “có” nào.

*Phần 2.* Cho $1 \le \lvert T \rvert = \ell \le i - 1$. Bậc $d_{\mathcal{G}^*}(T)$ tăng như thế nào? Trong một lần thực hiện bước 4, các thành viên mới chứa $T$ là các tập $E \setminus \{v\}$ với $T \subseteq E \setminus \{v\}$. Vậy $E$ chứa tập $T \cup \{v\}$ có $\ell + 1$ phần tử. Số thành viên như vậy không vượt quá $\Delta_{\ell+1}(\mathcal{G}) \le D_{\ell+1}^{(i)} = \frac12 D_\ell^{(i-1)}$. Khi $T$ trở thành đầy, bước 5 xóa mọi thành viên của $\mathcal{A}$ chứa $T$. Sau đó không có thành viên mới nào của $\mathcal{G}^*$ chứa $T$. Vậy trước lần tăng cuối cùng, bậc của $T$ không vượt quá $\frac12 D_\ell^{(i-1)}$, và khi vòng kết thúc, bậc này không vượt quá $D_\ell^{(i-1)}$.

*Phần 3.* Cho $i \ge 2$. Ta chia các thành viên $E$ của $\mathcal{G}$ theo số phận của chúng.

*(a)* Thành viên $E$ bị xóa vì nó chứa đỉnh $v$ của bước 3, và $v \in I$. Mỗi $E$ như vậy cho một thành viên của $\mathcal{G}^*$. Vậy có $e(\mathcal{G}^*)$ thành viên loại này.

*(b)* Thành viên $E$ bị xóa vì nó chứa $v$, và $v \notin I$. Số thành viên loại này không vượt quá $\lvert W_i \rvert \, \Delta_1(\mathcal{G}) \le \lvert W_i \rvert \, D_1^{(i)}$.

*(c)* Thành viên $E$ bị xóa vì nó chứa một tập đầy. Gọi $M_\ell$ là số tập có $\ell$ phần tử là đầy khi vòng kết thúc. Một tập đầy thì mãi là đầy, vì các bậc trong $\mathcal{G}^*$ không giảm. Mỗi thành viên của $\mathcal{G}^*$ có $\binom{i-1}{\ell}$ tập con có $\ell$ phần tử, nên
$$ M_\ell \cdot \tfrac12 D_\ell^{(i-1)} \le \sum_{\lvert T \rvert = \ell} d_{\mathcal{G}^*}(T) = \binom{i-1}{\ell} e(\mathcal{G}^*) . $$
Một tập đầy $T$ có $\ell$ phần tử nằm trong không quá $D_\ell^{(i)} = \frac{N}{2b} D_\ell^{(i-1)}$ thành viên của $\mathcal{G}$. Vậy số thành viên bị xóa không vượt quá
$$ \sum_{\ell=1}^{i-1} M_\ell\, D_\ell^{(i)} \le \sum_{\ell=1}^{i-1} \binom{i-1}{\ell} \frac Nb \, e(\mathcal{G}^*) = (2^{i-1} - 1) \frac Nb \, e(\mathcal{G}^*) . $$

*(d)* Thành viên $E$ vẫn còn trong $\mathcal{A}$ khi vòng kết thúc. Gọi $\mathcal{A}'$ là họ $\mathcal{A}$ cuối cùng này. Nếu họ này khác rỗng, thì đã có $b$ câu trả lời “có”. Mỗi lần như vậy, đỉnh $v$ có bậc lớn nhất trong họ $\mathcal{A}$ tại thời điểm đó, và $\mathcal{A}$ chỉ nhỏ dần đi. Vậy mỗi đỉnh trong $b$ đỉnh này cho ít nhất $\Delta_1(\mathcal{A}')$ thành viên của $\mathcal{G}^*$, và $e(\mathcal{G}^*) \ge b\, \Delta_1(\mathcal{A}')$. Tổng các bậc trong $\mathcal{A}'$ là $i\, e(\mathcal{A}') \le N \Delta_1(\mathcal{A}')$. Do đó
$$ e(\mathcal{A}') \le \frac{N}{i\, b} \, e(\mathcal{G}^*) . $$

Ta cộng bốn số này và dùng $1 \le N/b$ trong (a). Hệ số của $\frac Nb e(\mathcal{G}^*)$ không vượt quá $1 + (2^{i-1} - 1) + \frac1i \le 2^i$. Đó là @eq:hcon-edge-count.

Bây giờ cho $i = 1$. Khi đó không có tập $T$ nào trong bước 5 và không có câu trả lời “có” nào, và vòng kết thúc với một họ $\mathcal{A}$ rỗng. Vậy chỉ có (b) xảy ra.
:::

Bất đẳng thức @eq:hcon-edge-count là phần cốt lõi của chứng minh. Nó nói rằng một vòng thành công theo một trong hai cách. Hoặc $\mathcal{G}^*$ có nhiều thành viên, ít nhất là một tỉ lệ cố định của $\frac bN e(\mathcal{G})$. Hoặc vòng này loại nhiều đỉnh.

## Toàn bộ lần chạy

Toàn bộ thuật toán cho tập $I$ như sau. Bắt đầu với $\mathcal{G}_k = \mathcal{H}$. Với $i = k, k-1, \dots, 1$, thực hiện một vòng với $\mathcal{G}_i$ và $I$. Nếu $\lvert W_i \rvert \ge \delta r$, thì lần chạy kết thúc sau vòng này. Nếu không, cho $\mathcal{G}_{i-1}$ là họ $\mathcal{G}^*$ của vòng này, và tiếp tục. Gọi $S(I)$ là hợp của các tập $S_i$, và $W(I)$ là hợp của các tập $W_i$, lấy trên mọi vòng của lần chạy.

::: proof {of=lem:hcon-container}
Cho $I$ là một tập độc lập của $\mathcal{H}$. Ta có $b \le N$, như đã giải thích ở trên. Theo phần 1 và phần 2 của @lem:hcon-round và theo quy nạp, tập $I$ độc lập trong mỗi họ $\mathcal{G}_i$ của lần chạy, và $\Delta_\ell(\mathcal{G}_i) \le D_\ell^{(i)}$ với mọi $\ell$. Vậy bổ đề đó áp dụng được cho mỗi vòng.

*Lần chạy loại nhiều đỉnh.* Ta khẳng định rằng lần chạy kết thúc sau một vòng với $\lvert W_i \rvert \ge \delta r$. Đặt $\alpha_k = 1$ và $\alpha_{i-1} = 2^{-(i+1)} \alpha_i$ với $i = k, \dots, 2$. Ta chứng minh rằng nếu vòng $i$ được thực hiện, thì
$$ e(\mathcal{G}_i) \ge \alpha_i \Big( \frac bN \Big)^{k-i} e(\mathcal{H}) . $$ {#eq:hcon-many-edges}
Bất đẳng thức này đúng với $i = k$. Giả sử nó đúng với một $i$ nào đó. Nếu $i \ge 2$, thì theo @eq:hcon-edge-count, có ít nhất một trong hai số hạng ở vế phải không nhỏ hơn $\frac12 e(\mathcal{G}_i)$.

Nếu đó là số hạng thứ nhất, thì họ mới có
$$ e(\mathcal{G}^*) \ge 2^{-(i+1)}\, \frac bN \, e(\mathcal{G}_i) \ge \alpha_{i-1} \Big( \frac bN \Big)^{k - i + 1} e(\mathcal{H}) $$
thành viên. Vậy @eq:hcon-many-edges đúng với $i - 1$ nếu có vòng tiếp theo.

Nếu đó là số hạng thứ hai, hoặc nếu $i = 1$, thì $\lvert W_i \rvert \ge \frac12 e(\mathcal{G}_i)/D_1^{(i)}$. Ta thay @eq:hcon-many-edges và $D_1^{(i)} = 2^{k-i} (b/N)^{k-i} e(\mathcal{H})/r$ vào. Các lũy thừa của $b/N$ triệt tiêu, và
$$ \lvert W_i \rvert \ge \alpha_i\, 2^{-(k-i+1)}\, r . $$
Ta có $\alpha_i = 2^{-c}$ với $c = \sum_{j=i+1}^{k} (j+1)$. Vậy vế phải là $2^{-c'} r$ với $c' = c + k - i + 1$, và $c'$ lớn nhất khi $i = 1$. Khi đó
$$ c' = \sum_{j=2}^{k} (j+1) + k = \frac{k^2 + 5k - 4}{2} \le k(k+1) , $$
vì $2k(k+1) - (k^2 + 5k - 4) = k^2 - 3k + 4 > 0$. Vậy $\lvert W_i \rvert \ge \delta r$, và lần chạy kết thúc tại đây. Trong vòng $i = 1$, trường hợp này luôn xảy ra. Khẳng định được chứng minh.

*Tính chất 1.* Chỉ các phần tử của $I$ được đưa vào các tập $S_i$. Mỗi vòng trong các vòng $k, \dots, 2$ đưa vào không quá $b$ phần tử, và vòng 1 không đưa vào phần tử nào. Vậy $\lvert S(I) \rvert \le (k-1) b$.

*Dấu vân tay quyết định lần chạy.* Cho $v$ là một đỉnh được hỏi đến trong một vòng nào đó của lần chạy cho $I$. Nếu $v \in I$, thì $v \in S(I)$. Nếu $v \notin I$, thì $v \notin S(I)$. Bây giờ cho $J$ là một tập độc lập bất kỳ của $\mathcal{H}$ có tính chất
$$ v \in J \iff v \in S(I) \quad \text{với mỗi đỉnh } v \text{ được hỏi đến trong lần chạy cho } I . $$ {#eq:hcon-same-answers}
Ta so sánh hai lần chạy cho $I$ và cho $J$. Hai lần chạy bắt đầu với cùng một họ. Chừng nào các họ $\mathcal{A}$ và $\mathcal{G}^*$ và các tập $S_i$ và $W_i$ còn giống nhau, bước 3 còn lấy cùng một đỉnh trong cả hai lần chạy, và theo @eq:hcon-same-answers, hai câu trả lời giống nhau. Vậy sau bước đó, mọi tập và mọi họ vẫn giống nhau. Các quy tắc kết thúc một vòng và kết thúc lần chạy chỉ dùng các tập này. Do đó hai lần chạy giống hệt nhau. Nói riêng, $S(J) = S(I)$ và $W(J) = W(I)$.

*Hàm $f$.* Cho $I$ và $J$ là các tập độc lập với $S(I) = S(J)$. Một đỉnh $v$ được hỏi đến trong lần chạy cho $I$ không nhất thiết được hỏi đến trong lần chạy cho $J$, nên ta so sánh hai lần chạy một lần nữa. Chừng nào hai lần chạy còn giống nhau, đỉnh $v$ tiếp theo vẫn là cùng một đỉnh. Đỉnh này được hỏi đến trong cả hai lần chạy, nên $v \in I$ khi và chỉ khi $v \in S(I) = S(J)$, và điều đó đúng khi và chỉ khi $v \in J$. Vậy hai lần chạy giống hệt nhau, và $W(I) = W(J)$. Do đó
$$ f(S(I)) = V \setminus W(I) $$
là một định nghĩa hợp lệ. Với một tập $S$ không phải là dấu vân tay, ta đặt $f(S) = V$.

*Tính chất 2.* Tập $W(I)$ chỉ chứa các đỉnh ngoài $I$. Vậy $S(I) \subseteq I \subseteq f(S(I))$. Theo khẳng định ở trên, $\lvert W(I) \rvert \ge \delta r$.

*Tính chất 3.* Cho $S(I) \subseteq I' \subseteq I$, và cho $v$ là một đỉnh được hỏi đến trong lần chạy cho $I$. Nếu $v \in S(I)$, thì $v \in I'$. Nếu $v \notin S(I)$, thì $v \notin I$, nên $v \notin I'$. Vậy @eq:hcon-same-answers đúng với $J = I'$, và $S(I') = S(I)$.
:::

Chương trình của chương này cũng có thuật toán trên. Chương trình chạy thuật toán trên các siêu đồ thị ngẫu nhiên có không quá 8 đỉnh với $k = 2$ và $k = 3$, với mỗi $b$ và với $r$ lớn nhất có thể, và cho mỗi tập độc lập. Mọi khẳng định của @lem:hcon-round và @lem:hcon-container đều đúng trong 527 trường hợp này.

::: remark rem:hcon-order
Một đỉnh có thể được hỏi đến trong nhiều vòng. Việc này không gây hại gì, vì các câu trả lời về đỉnh đó giống nhau. Một đỉnh nằm ngoài $f(S)$ đã được hỏi đến và không thuộc $I$. Nhưng một đỉnh thuộc $f(S)$ cũng có thể đã được hỏi đến: đó là các phần tử của $S$. Mọi phần tử khác của $f(S)$ không hề được hỏi đến trong lần chạy.
:::

::: check chk:hcon-proof
1. Trong @ex:hcon-link, cho câu trả lời về 1 là “không”. Những bộ ba nào còn lại, và đỉnh nào được hỏi đến tiếp theo?
2. Quy tắc về các tập đầy được dùng trong bước nào của chứng minh, và điều gì sai nếu không có quy tắc này?
3. Với $k = 2$, có bao nhiêu vòng, và vòng thứ hai làm gì?
:::
