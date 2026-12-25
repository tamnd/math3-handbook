---
title: "Các tập không có cấp số cộng"
source: content/N16-ergodic-theory/11-multiple-recurrence/01-fmr-opening.md
source_hash: "2ef89b00"
translator: agent
reviewed_by: ""
---

Ba số $a, a + n, a + 2n$ với $n \ge 1$ tạo thành một cấp số cộng ba số hạng. Số ở giữa là trung bình cộng của hai số kia. Ta có thể chọn được bao nhiêu số trong các số $1, \dots, 9$ nếu không có ba số nào trong đó tạo thành một cấp số cộng? Năm số là được: $\{1, 2, 4, 8, 9\}$. Sáu số thì không được. Với $N = 1, 2, \dots, 9$ các tập lớn nhất có $1, 2, 2, 3, 4, 4, 4, 4, 5$ phần tử. Ta viết $r_3(N)$ cho số này, và $r_k(N)$ cho các cấp số cộng $k$ số hạng.

@fig:fmr-opening cho thấy $r_3(N)$ với $N \le 27$. Với $N = 27$ các tập lớn nhất có $11$ phần tử. Tỉ lệ $r_3(N) / N$ giảm từ $1$ xuống $\frac{11}{27}$. Nó có dần tới $0$ không, hay nó luôn lớn hơn một số dương nào đó với mọi $N$? Câu hỏi này cũng có nghĩa với mỗi $k$.

## Hai mật độ

Để đặt câu hỏi cho các tập vô hạn, ta cần khái niệm tỉ lệ của một tập trong các số nguyên.

::: definition def:fmr-density (Các mật độ trên)
Cho $E \subseteq \mathbb{Z}$. **Mật độ trên** của $E$ là
$$ \overline{d}(E) = \limsup_{N \to \infty} \frac{\lvert E \cap \{1, \dots, N\} \rvert}{N} . $$ {#eq:fmr-upper-density}
**Mật độ Banach trên** của $E$ là
$$ d^*(E) = \lim_{N \to \infty} \; \max_{M \in \mathbb{Z}} \frac{\lvert E \cap [M, M + N) \rvert}{N} . $$ {#eq:fmr-banach-density}
:::

Gọi $s_N$ là giá trị lớn nhất của $\lvert E \cap [M, M + N) \rvert$ theo $M$. Dãy này dưới cộng tính: $s_{N + N'} \le s_N + s_{N'}$, vì một khoảng có độ dài $N + N'$ tách được thành hai khoảng. Theo bổ đề Fekete (@lem:bkh-fekete) giới hạn tồn tại, và nó là cận dưới đúng của các số $\frac{s_N}{N}$. Nói riêng
$$ \overline{d}(E) \le d^*(E) \le 1 . $$ {#eq:fmr-two-densities}
Mật độ thứ nhất xét các khoảng bắt đầu tại $1$, còn mật độ thứ hai xét mọi khoảng.

::: example ex:fmr-blocks (Các khối dài)
Cho $E$ là hợp của các khoảng $[m^3, m^3 + m]$ với $m \ge 1$ (@fig:fmr-density). Mỗi khoảng chứa $m + 1$ số nguyên. Nếu $m^3 \le N < (m+1)^3$, thì
$$ \lvert E \cap \{1, \dots, N\} \rvert \le \sum_{j=1}^{m} (j + 1) = \frac{m(m + 3)}{2} \le 2 m^2 \le 2 N^{2/3} . $$
Vậy $\overline{d}(E) = 0$. Nhưng $E$ chứa các khối có mọi độ dài, nên $d^*(E) = 1$.
:::

::: figure fig:fmr-density {fig=n16-fmr-density width=0.95}
Tập của @ex:fmr-blocks tới $N = 400$. Trên: các khối. Dưới: tỉ lệ của $E$ trong $\{1, \dots, N\}$, và tỉ lệ trong khoảng tốt nhất có độ dài $N$ đối với toàn bộ tập $E$, bằng $1$.
:::

Tập của @ex:fmr-blocks có các cấp số cộng với mọi độ dài, vì nó có các khối với mọi độ dài. Vậy ở đây độ lớn của tập tại một vài chỗ là đã đủ. Ta hỏi rằng điều đó có luôn đủ không.

## Câu hỏi của Erdős và Turán

Năm 1936 Erdős và Turán nghiên cứu $r_3(N)$ [@erdosturan1936]. Họ phỏng đoán rằng mọi tập số nguyên có mật độ dương đều chứa các cấp số cộng với mọi độ dài, theo lời kể của Gowers [@gowers2001, Section 1]. Định lý van der Waerden (@thm:prc-vdw) nói rằng trong mỗi cách tô bằng hữu hạn màu có một màu chứa các cấp số cộng dài, nhưng không nói đó là màu nào. Giả thuyết nói rằng màu có mật độ lớn nhất là một màu như vậy. Roth chứng minh nó cho ba số hạng [@roth1953], và Szemerédi cho mọi độ dài [@szemeredi1975].

Chương này chứng minh đầy đủ định lý Szemerédi: *một tập $E$ các số nguyên với $d^*(E) > 0$ chứa các cấp số cộng với mọi độ dài* (@thm:fmr-szemeredi). Theo @eq:fmr-two-densities giả thiết đúng nếu $\overline{d}(E) > 0$. Chứng minh này là của Furstenberg [@furstenberg1977]. Nó biến $E$ thành một tập $A$ có độ đo dương trong một hệ. Nó biến một cấp số cộng trong $E$ thành một điểm của $A$ quay lại $A$ tại các thời điểm $n, 2n, \dots, (k-1)n$. Ta cần cùng một $n$ cho tất cả các lần quay lại này, và đó là **sự hồi quy bội**. Định lý Poincaré (@thm:prc-poincare) là trường hợp quay lại một lần.

::: pitfall pit:fmr-infinite (Không có cấp số cộng vô hạn)
Mật độ dương không cho một cấp số cộng vô hạn. Từ tập các số nguyên dương, hãy bỏ đi một số của mỗi cấp số cộng $a, a + n, a + 2n, \dots$ với $a, n \ge 1$. Có đếm được cấp số cộng như vậy. Với cấp số cộng thứ $i$ ta có thể chọn một số lớn hơn $2^i$, và phần còn lại vẫn có mật độ $1$.
:::

::: check chk:fmr-opening
1. Tìm một tập ba phần tử trong $\{1, 2, 3, 4\}$ không có cấp số cộng ba số hạng. Vì sao $r_3(5) \ge 4$?
2. Hai mật độ của tập các số chẵn là gì? Còn của tập các số nguyên âm thì sao?
3. Cho $d^*(E) = 1$. Chứng minh rằng $E$ chứa các khối có mọi độ dài.
:::
