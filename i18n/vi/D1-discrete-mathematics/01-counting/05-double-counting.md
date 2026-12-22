---
title: Song ánh và đếm bằng hai cách
source: content/D1-discrete-mathematics/01-counting/05-double-counting.md
source_hash: "bc127c33"
translator: agent
reviewed_by: ""
---

Hãy liệt kê các tập con của $[3]$ theo tính chẵn lẻ của số phần tử. Các tập con chẵn là $\varnothing$, $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$. Các tập con lẻ là $\{1\}$, $\{2\}$, $\{3\}$ và $\{1, 2, 3\}$. Mỗi loại có bốn tập. Đây có phải là chuyện ngẫu nhiên của $n = 3$ không? @fig:bijection-proof ghép hai danh sách bằng một quy tắc: thêm 1 vào nếu 1 chưa có, và bỏ 1 ra nếu 1 đã có. Quy tắc này làm số phần tử thay đổi một đơn vị, nên nó gửi chẵn thành lẻ và lẻ thành chẵn.

::: figure fig:bijection-proof {fig=d1-bijection-proof width=0.75}
Các tập con của $\{1, 2, 3\}$ có số phần tử chẵn (bên trái) và có số phần tử lẻ (bên phải). Mỗi mũi tên đảo phần tử 1. Các mũi tên ghép hai cột thành từng cặp, nên hai cột có số phần tử bằng nhau.
:::

## Chứng minh bằng song ánh

::: proposition prop:cnt-even-odd (Tập con chẵn và tập con lẻ)
Cho $n \ge 1$. Khi đó số tập con có số phần tử chẵn của $[n]$ bằng số tập con có số phần tử lẻ, và cả hai đều bằng $2^{n-1}$.
:::

::: proof
Gọi $E$ và $O$ lần lượt là tập các tập con của $[n]$ có số phần tử chẵn và có số phần tử lẻ. Với một tập con $S$, đặt $t(S) = S \setminus \{1\}$ nếu $1 \in S$ và $t(S) = S \cup \{1\}$ nếu $1 \notin S$. Khi đó $\lvert t(S) \rvert = \lvert S \rvert \pm 1$, nên $t$ gửi $E$ vào $O$ và gửi $O$ vào $E$. Ngoài ra $t(t(S)) = S$, vì đảo phần tử 1 hai lần thì không thay đổi gì. Vậy thu hẹp của $t$ trên $E$ là một song ánh từ $E$ tới $O$, có ánh xạ ngược là thu hẹp của $t$ trên $O$. Theo @prop:cnt-same-size, $\lvert E \rvert = \lvert O \rvert$. Hai tập này rời nhau và cùng nhau chứa tất cả $2^n$ tập con (@thm:count-subsets), nên quy tắc cộng cho $\lvert E \rvert + \lvert O \rvert = 2^n$, và mỗi tập có $2^{n-1}$ phần tử.
:::

::: lean prop:cnt-even-odd
:::

Chứng minh trên cho thấy một phương pháp. Một **chứng minh song ánh** chỉ ra hai tập hữu hạn có cùng số phần tử bằng một song ánh giữa chúng, và như vậy chuyển việc đếm từ một tập ta chưa biết sang một tập ta đã biết. Một song ánh tốt còn giải thích vì sao hai số phần tử bằng nhau, điều mà một phép tính thường không làm được. Điều kiện $n \ge 1$ là cần thiết: với $n = 0$, tập con duy nhất là $\varnothing$, có số phần tử chẵn, và ánh xạ $t$ cần phần tử 1 tồn tại.

::: example ex:cnt-complement-bijection (Tập con lớn và tập con nhỏ)
Gọi $s(n, k)$ là số tập con $k$ phần tử của $[n]$. Phép lấy phần bù $S \mapsto [n] \setminus S$ gửi một tập con $k$ phần tử thành một tập con $(n - k)$ phần tử, và áp dụng nó hai lần thì được lại $S$. Vậy nó là một song ánh, và $s(n, k) = s(n, n - k)$. Chẳng hạn, số tập con 4 phần tử của $[5]$ bằng số tập con 1 phần tử, cụ thể là 5. Chương 3 chỉ ra rằng $s(n, k)$ là hệ số nhị thức của F1 Chương 7.
:::

## Một tập, hai cách đếm

Một câu lạc bộ có 4 thành viên và tổ chức 5 hoạt động. Mỗi thành viên tham gia một số hoạt động. @fig:double-count-matrix ghi các dữ kiện thành một bảng gồm các số 0 và 1: phần tử ở hàng $i$ và cột $j$ bằng 1 nếu thành viên $i$ tham gia hoạt động $j$. Đếm các số 1 theo hàng, bạn được số hoạt động của mỗi thành viên. Đếm chúng theo cột, bạn được số thành viên của mỗi hoạt động. Cả hai cách đếm đều cho số các số 1 trong bảng, nên tổng các tổng hàng bằng tổng các tổng cột.

::: figure fig:double-count-matrix {fig=d1-double-count-matrix width=0.6}
Một bảng gồm các số 0 và 1 cho 4 thành viên và 5 hoạt động. Các tổng hàng ở bên phải và các tổng cột ở bên dưới là những danh sách khác nhau, nhưng cả hai đều có tổng là 11, số các số 1.
:::

Một bảng gồm các số 0 và 1 là một [[relation|quan hệ]] theo nghĩa của F1 Chương 6: đó là tập $R$ các cặp (thành viên, hoạt động) có số 1. Định lý dưới đây phát biểu cùng điều đó cho mọi quan hệ giữa hai tập hữu hạn.

::: theorem thm:double-counting (Đếm bằng hai cách)
Cho $A$ và $B$ là các tập hữu hạn và $R \subseteq A \times B$. Với $a \in A$, gọi $r(a)$ là số các $b \in B$ có $(a, b) \in R$, và với $b \in B$, gọi $c(b)$ là số các $a \in A$ có $(a, b) \in R$. Khi đó
$$ \sum_{a \in A} r(a) = \lvert R \rvert = \sum_{b \in B} c(b) . $$ {#eq:cnt-double}
:::

::: proof
Với $a \in A$, đặt $R_a = \{(a, b) \in R : b \in B\}$, tức là các cặp của $R$ bắt đầu bằng $a$. Mỗi cặp của $R$ thuộc đúng một tập $R_a$, nên các tập $R_a$ rời nhau và có hợp là $R$. Ánh xạ $(a, b) \mapsto b$ là một song ánh từ $R_a$ tới tập các $b$ có $(a, b) \in R$, nên $\lvert R_a \rvert = r(a)$. Quy tắc cộng (@thm:sum-rule) cho $\lvert R \rvert = \sum_a r(a)$. Cùng lập luận đó với các cặp kết thúc bằng $b$ cho $\lvert R \rvert = \sum_b c(b)$.
:::

::: lean thm:double-counting
:::

Để chứng minh một đẳng thức bằng phương pháp **đếm bằng hai cách**, hãy tìm một tập mà cả hai vế cùng đếm, rồi đếm tập đó theo hai cách. Tập $R$ là toàn bộ ý tưởng, nên hãy gọi tên nó trong chứng minh.

::: example ex:cnt-committees (Các ủy ban)
Một hội có 10 thành viên lập các ủy ban, mỗi ủy ban 4 thành viên, và mỗi thành viên ngồi trong đúng 6 ủy ban. Có bao nhiêu ủy ban? Gọi $R$ là tập các cặp (thành viên, ủy ban) mà thành viên thuộc ủy ban. Đếm theo thành viên, $\lvert R \rvert = 10 \cdot 6 = 60$. Đếm theo ủy ban, $\lvert R \rvert = 4c$, trong đó $c$ là số ủy ban. Vậy $c = 15$. Đếm bằng hai cách còn cho ta một phép thử: với 10 thành viên, các ủy ban 4 người và mỗi thành viên ngồi trong 5 ủy ban, sẽ có $50/4$ ủy ban, không phải số nguyên, nên không có hội nào như thế.
:::

::: example ex:cnt-divisor-sum (Một tổng các số ước)
Gọi $d(k)$ là số ước dương của $k$. Khi đó
$$ d(1) + d(2) + \dots + d(n) = \Bigl\lfloor \frac{n}{1} \Bigr\rfloor + \Bigl\lfloor \frac{n}{2} \Bigr\rfloor + \dots + \Bigl\lfloor \frac{n}{n} \Bigr\rfloor , $$ {#eq:cnt-divisor-sum}
trong đó $\lfloor x \rfloor$ là phần nguyên của $x$. Lấy $A = B = [n]$ và gọi $R$ là tập các cặp $(k, j)$ với $j$ là một ước của $k$. Hàng của $k$ chứa $d(k)$ ước của $k$, nên vế trái bằng $\lvert R \rvert$. Cột của $j$ chứa các bội của $j$ trong $[n]$, cụ thể là $j, 2j, \dots, qj$ với $q = \lfloor n/j \rfloor$, nên vế phải cũng bằng $\lvert R \rvert$. Với $n = 6$, vế trái là $1 + 2 + 2 + 3 + 2 + 4 = 14$, và vế phải là $6 + 3 + 2 + 1 + 1 + 1 = 14$.
:::

Vế phải của @eq:cnt-divisor-sum có $n$ số hạng dễ tính, trong khi mỗi số hạng ở vế trái đòi hỏi phải tìm các ước. Hàm `FloorSum` trong `examples/D1/enumerate/count.go` dùng vế phải, và các phép thử so sánh nó với một phép đếm trực tiếp cho mọi $n$ đến 500.

::: pitfall pit:cnt-name-the-set (Gọi tên tập được đếm)
Câu “đếm các cặp theo hai cách” chưa phải là một chứng minh cho đến khi bạn nói rõ đó là những cặp nào. Trong @ex:cnt-committees, các cặp (thành viên, ủy ban) dùng được. Các cặp (thành viên, thành viên) mà cả hai cùng ngồi trong một ủy ban chung thì đếm một thứ khác, và với chúng phép tính sẽ sai.
:::

::: check chk:cnt-double
1. Trong một trường học, mỗi học sinh trong 30 học sinh học 3 môn, và mỗi môn có 18 học sinh. Có bao nhiêu môn học?
2. Hãy cho một song ánh chứng tỏ rằng số tập con 2 phần tử của $[n]$ bằng số tập con $n - 2$ phần tử.
3. Tính $d(1) + \dots + d(10)$ bằng @eq:cnt-divisor-sum.
:::
