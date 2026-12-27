---
title: "Đa tập hữu hạn"
source: content/F13-proof-theory/03-ordinal-notations/08-onot-multisets.md
source_hash: "3192caff"
translator: agent
reviewed_by: ""
---

Chứng minh rằng trò chơi tự do kết thúc đã dùng các số thứ tự. Các mức là các số. Nếu các mức là những thứ khác thì sao, chẳng hạn là các đầu vào của một chương trình đang chờ kết quả của các lời gọi của nó? Hai đầu vào có thể không so sánh được với nhau, và khi đó không có mã nào cho một trạng thái. Nhưng quy tắc của trò chơi vẫn có nghĩa, và trò chơi vẫn kết thúc. Mục này chứng minh điều đó mà hoàn toàn không dùng số thứ tự, rồi tìm số thứ tự trong trường hợp mỗi mức có một số thứ tự.

## Thứ tự

Cho $A$ là một tập với một quan hệ $<$. Ta đọc $y < x$ là “$y$ đơn giản hơn $x$”. Một trạng thái của trò chơi là một đa tập hữu hạn $M$ trên $A$: một họ hữu hạn các phần tử, trong đó một phần tử có thể xuất hiện hơn một lần. Gọi $M + K$ là đa tập gồm mọi phần tử của $M$ và của $K$, được đếm gộp lại.

::: definition def:onot-multiset-order (Thứ tự trên các đa tập) {lean="none: dự kiến làm trong math3-lean, từ quan hệ cho một nước đi trong Mathlib"}
Cho $<$ là một quan hệ trên $A$. Một *nước đi* lấy một phần tử $x$ ra khỏi một đa tập hữu hạn và đặt vào hữu hạn phần tử $y_1, \dots, y_r$ có $y_i < x$ với mỗi $i$, trong đó $r \ge 0$. Vậy nó dẫn từ $K + \{x\}$ tới $K + \{y_1, \dots, y_r\}$. **Thứ tự trên các đa tập** hữu hạn trên $A$ là quan hệ $N <_{\mathrm{m}} M$, đúng khi ta đi được từ $M$ tới $N$ bằng một hay nhiều nước đi.
:::

::: example ex:onot-moves (Nước đi khi không có thứ tự tuyến tính)
Cho $A$ là tập các số $1, 2, 3, \dots$, và viết $y < x$ khi $y$ chia hết $x$ và $y \ne x$. Từ $\{12\}$, một nước đi tới $\{4, 4, 6\}$, và nước đi tiếp theo tới $\{4, 6, 2, 1, 1\}$. Không ván chơi nào dẫn từ $\{12\}$ tới $\{5\}$, mặc dù $5$ là một số nhỏ hơn. Hai đa tập $\{4\}$ và $\{6\}$ không so sánh được với nhau.
:::

## Mỗi ván chơi đều kết thúc

::: theorem thm:onot-multiset (Đa tập trên một quan hệ bị chặn dưới tốt) {lean="none: dự kiến làm trong math3-lean, từ bổ đề về một nước đi trong Mathlib"}
Cho $<$ là một quan hệ [[well-founded-relation|bị chặn dưới tốt]] trên $A$. Khi đó thứ tự trên các đa tập hữu hạn trên $A$ là bị chặn dưới tốt. Nói riêng, không có dãy vô hạn các nước đi.
:::

Quan hệ này không cần tuyến tính, và cũng không cần bắc cầu. Kế hoạch của chứng minh có ba bước. Ta gom các đa tập mà mọi ván chơi từ chúng đều kết thúc vào một tập $W$. Ta chỉ ra rằng $W$ đóng đối với việc thêm một phần tử. Sau đó ta dựng mỗi đa tập từ đa tập rỗng.

::: proof
Một *kết quả* của $M$ là một đa tập mà một nước đi từ $M$ dẫn tới. Ta gọi một tập $X$ gồm các đa tập hữu hạn là *đóng* nếu nó chứa mỗi $M$ có mọi kết quả đều thuộc $X$. Gọi $W$ là giao của tất cả các tập đóng. Tập $W$ cũng đóng: nếu mọi kết quả của $M$ thuộc $W$ thì chúng thuộc mỗi tập đóng $X$, nên $M$ thuộc mỗi tập đóng $X$, và $M \in W$.

*Bước 1: nếu $a \in A$ và $M \in W$ thì $M + \{a\} \in W$.* Ta dùng quy nạp bị chặn dưới tốt theo $a$ (@prop:tfr-well-founded-induction). Giả sử khẳng định đúng với mọi $b < a$ và mọi đa tập trong $W$. Đặt
$$ X = \{ M \in W : M + \{a\} \in W \} . $$
Ta chỉ ra rằng $X$ đóng. Cho $M$ là một đa tập có mọi kết quả đều thuộc $X$. Khi đó các kết quả này thuộc $W$, và $M \in W$ vì $W$ đóng. Ta phải chỉ ra $M + \{a\} \in W$, và muốn vậy chỉ cần mọi kết quả của $M + \{a\}$ thuộc $W$. Một nước đi từ $M + \{a\}$ có một trong hai dạng.

- Nước đi lấy ra một phần tử của $M$. Khi đó kết quả là $M' + \{a\}$ với $M'$ là một kết quả của $M$. Ta có $M' \in X$, nên $M' + \{a\} \in W$ theo định nghĩa của $X$.
- Nước đi lấy ra phần tử mới $a$. Khi đó kết quả là $M + \{b_1, \dots, b_r\}$ với $b_i < a$. Ta biết $M \in W$. Theo giả thiết quy nạp, $M + \{b_1\} \in W$, rồi $M + \{b_1, b_2\} \in W$, và cứ thế tiếp tục. Sau $r$ bước, kết quả thuộc $W$.

Vậy $M \in X$, và $X$ đóng. Khi đó $W \subseteq X$, vì $W$ nằm trong mỗi tập đóng. Đây là khẳng định cho $a$.

*Bước 2: mỗi đa tập hữu hạn thuộc $W$.* Đa tập rỗng không có kết quả nào, nên nó thuộc mỗi tập đóng. Mỗi đa tập hữu hạn khác được tạo từ đa tập rỗng bằng cách thêm từng phần tử một. Theo bước 1, tất cả chúng thuộc $W$.

*Bước 3: thứ tự trên các đa tập là bị chặn dưới tốt.* Cho $S$ là một tập các đa tập hữu hạn không có phần tử cực tiểu đối với $<_{\mathrm{m}}$. Ta chỉ ra rằng $S$ rỗng. Gọi $X$ là tập tất cả các $M$ sao cho $M \notin S$ và không có $N <_{\mathrm{m}} M$ nào thuộc $S$. Ta chỉ ra rằng $X$ đóng. Giả sử mọi kết quả của $M$ thuộc $X$. Nếu $N <_{\mathrm{m}} M$ thì nước đi đầu tiên trong các nước đi từ $M$ tới $N$ cho ta một kết quả $M'$ của $M$, và $N = M'$ hoặc $N <_{\mathrm{m}} M'$. Vậy $N \notin S$. Nếu $M$ thuộc $S$ thì nó là một phần tử cực tiểu của $S$. Vậy $M \notin S$, và $M \in X$. Do đó $X$ đóng, và nó chứa $W$, tức là chứa tập tất cả các đa tập hữu hạn theo bước 2. Vậy $S$ rỗng.

Một dãy vô hạn các nước đi $M_0, M_1, M_2, \dots$ sẽ cho ta một tập khác rỗng $\{M_0, M_1, \dots\}$ không có phần tử cực tiểu.
:::

Bước 1 là trung tâm của chứng minh. Người chơi có thể đáp lại một phần tử $a$ bằng một triệu phần tử, nhưng mỗi phần tử đó đơn giản hơn $a$, và với các phần tử đơn giản hơn thì khẳng định đã được biết.

## Kiểu trên một số thứ tự

Nếu các mức là các số thứ tự thì các đa tập được sắp thứ tự tuyến tính, và ta có thể gọi tên kiểu của chúng. Các mức $0, 1, 2, \dots$ của @sec:onot-opening đã cho ta các số thứ tự nhỏ hơn $\omega^\omega$. Sau đây là quy tắc tổng quát.

::: proposition prop:onot-multiset-type (Kiểu của thứ tự trên các đa tập) {lean="none: dự kiến làm trong math3-lean với một kiểu riêng cho các mã"}
Cho $\alpha$ là một số thứ tự, và lấy tập $A = \alpha$ gồm các số thứ tự nhỏ hơn $\alpha$ với thứ tự của nó. Với một đa tập hữu hạn $M = \{\xi_1, \dots, \xi_k\}$ trên $\alpha$, đặt
$$ h(M) = \omega^{\xi_1} \oplus \dots \oplus \omega^{\xi_k} . $$
Khi đó $h$ là một song ánh từ tập các đa tập hữu hạn trên $\alpha$ lên tập các số thứ tự nhỏ hơn $\omega^\alpha$, và $N <_{\mathrm{m}} M$ khi và chỉ khi $h(N) < h(M)$. Vậy thứ tự trên các đa tập trên $\alpha$ là một thứ tự tốt có kiểu $\omega^\alpha$.
:::

::: proof
Theo @def:onot-natural-sum, $h(M)$ là dạng chuẩn có các số mũ là các phần tử của $M$ xếp theo thứ tự giảm dần. Một số thứ tự nhỏ hơn $\omega^\alpha$ khi và chỉ khi mọi số mũ trong dạng chuẩn của nó nhỏ hơn $\alpha$, như trong phần 4 của @prop:onot-natural-sum. Theo @thm:oar-cantor-normal-form, mỗi số thứ tự có đúng một dạng chuẩn. Vậy $h$ là đơn ánh, và các giá trị của nó là tất cả các số thứ tự nhỏ hơn $\omega^\alpha$.

*Một nước đi làm cho $h$ nhỏ đi.* Giả sử nước đi dẫn từ $K + \{\xi\}$ tới $K + \{\eta_1, \dots, \eta_r\}$ với $\eta_i < \xi$. Theo phần 4 của @prop:onot-natural-sum, ta có $\omega^{\eta_1} \oplus \dots \oplus \omega^{\eta_r} < \omega^\xi$. Theo phần 2, thứ tự giữ nguyên khi ta cộng $h(K)$ vào cả hai vế. Vậy $h$ giảm ở mỗi nước đi, và $N <_{\mathrm{m}} M$ kéo theo $h(N) < h(M)$.

*Chiều ngược lại.* Giả sử $h(N) < h(M)$. Gọi $\xi$ là phần tử lớn nhất có số lần xuất hiện trong $M$ và trong $N$ khác nhau. Theo @lem:onot-count, nó xuất hiện nhiều lần hơn trong $M$, chẳng hạn $c$ lần trong $M$ và $d$ lần trong $N$ với $d < c$. Ta bắt đầu từ $M$. Lấy ra mọi phần tử nhỏ hơn $\xi$, mỗi nước đi một phần tử, và không đặt gì vào chỗ của chúng. Lấy ra $c - d - 1$ bản sao của $\xi$ theo cùng cách. Sau đó lấy ra thêm một bản sao của $\xi$ và đặt vào mọi phần tử của $N$ nhỏ hơn $\xi$. Kết quả là $N$. Đã có ít nhất một nước đi, nên $N <_{\mathrm{m}} M$.
:::

Các trường hợp nhỏ nhất là một phép thử. Với $\alpha = 0$ chỉ có đa tập rỗng, và $\omega^0 = 1$. Với $\alpha = 1$, mọi hộp có mức $0$, một trạng thái là một số, và kiểu là $\omega^1$. Với $\alpha = 2$ có $c_1$ hộp mức 1 và $c_0$ hộp mức 0, và kiểu là $\omega^2$. Nếu các mức là tất cả các mã dưới $\varepsilon_0$ thì kiểu là $\omega^{\varepsilon_0} = \varepsilon_0$: các trạng thái có cùng kiểu với các mức.

## Các chương trình dừng

::: example ex:onot-ackermann (Hàm Ackermann dừng)
Hàm của @def:prec-ackermann có các phương trình $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ và $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Vì sao việc tính toán kết thúc?

*Bằng các cặp.* Sắp thứ tự các cặp $(m, n)$ theo số thứ nhất, và theo số thứ hai nếu các số thứ nhất trùng nhau. Đây là một thứ tự tốt có kiểu $\omega^2$, với $(m, n)$ ở vị trí $\omega \cdot m + n$. Trong mỗi phương trình, các lời gọi ở vế phải có các cặp nhỏ hơn: $(m, 1)$ và $(m + 1, n)$ và $(m, \text{số bất kỳ})$. Vậy bằng quy nạp bị chặn dưới tốt, $A(m, n)$ có một giá trị với mỗi cặp.

*Bằng các đa tập.* Một chiếc máy giữ một ngăn xếp các số $s_1, \dots, s_k, n$. Số cuối cùng $n$ là một đối số đã sẵn sàng, còn các số khác chờ đối số thứ hai của chúng. @alg:prec-ackermann làm việc trên hai số cuối. Ta gán cho ngăn xếp đa tập các cặp sau:
$$ \{ (s_1 + 1, 0), \; \dots, \; (s_{k - 1} + 1, 0), \; (s_k, n) \} . $$ {#eq:onot-stack}
Ta khẳng định rằng mỗi bước của máy là một hoặc hai nước đi trong thứ tự trên các đa tập ứng với thứ tự của các cặp.

- Nếu phần cuối của ngăn xếp là $m + 1, n + 1$ thì phần cuối mới là $m, m + 1, n$. Cặp $(m + 1, n + 1)$ đi ra, và các cặp $(m + 1, 0)$ và $(m + 1, n)$ đi vào. Cả hai đều nhỏ hơn.
- Nếu phần cuối là $m + 1, 0$ thì phần cuối mới là $m, 1$. Cặp $(m + 1, 0)$ đi ra, và $(m, 1)$ đi vào.
- Nếu phần cuối là $0, n$ thì phần cuối mới là $n + 1$. Cặp $(0, n)$ đi ra mà không có gì vào chỗ của nó. Nếu có một số $s$ chờ ở trước nó thì $(s + 1, 0)$ cũng đi ra, và $(s, n + 1)$ đi vào.

Theo @thm:onot-multiset, máy dừng với mỗi đầu vào. Theo @prop:onot-multiset-type, các trạng thái có các số thứ tự nhỏ hơn $\omega^{\omega^2}$. Với ngăn xếp $1, 1$, các số thứ tự này là $\omega^{\omega + 1}$, $\omega^\omega \cdot 2$, $\omega^\omega + \omega$, $\omega^2$ và $0$, và số cuối cùng là $A(1, 1) = 3$. Với $A(2, 1) = 5$, máy cần 14 bước, và phép kiểm thử của chương trình kiểm tra rằng số thứ tự giảm ở mỗi bước đó.
:::

Chứng minh thứ nhất dùng một số thứ tự nhỏ hơn, và nó nói về các giá trị. Chứng minh thứ hai nói về các trạng thái của máy. Nó không cần biết giá trị mà một lời gọi sẽ trả về. Đây là cách dùng mà Dershowitz và Manna nghĩ tới khi đưa ra thứ tự trên các đa tập [@dershowitzmanna1979]: một chương trình thay một lời gọi đang chờ bằng hữu hạn lời gọi đơn giản hơn thì dừng.

::: check chk:onot-multisets

1. Lấy thứ tự của @ex:onot-moves. Đưa ra một ván chơi từ $\{6\}$ có nhiều nước đi nhất có thể, nếu mỗi nước đi đặt vào nhiều nhất hai phần tử.
2. Điều gì trong định lý không còn đúng nếu $A$ là tập các số nguyên với thứ tự thông thường?
3. Chứng minh dùng việc mỗi nước đi chỉ đặt vào hữu hạn phần tử ở chỗ nào?
:::
