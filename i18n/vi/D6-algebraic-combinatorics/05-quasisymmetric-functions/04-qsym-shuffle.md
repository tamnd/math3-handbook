---
title: "Tích trộn"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/04-qsym-shuffle.md
source_hash: "063845a3"
translator: agent
reviewed_by: ""
---

Bổ đề cơ bản biến các câu hỏi về tập sắp thứ tự thành các câu hỏi về từ. Trong mục này, ta áp dụng nó cho một tập sắp thứ tự gồm hai xích đặt cạnh nhau. Kết quả cho phép nhân các hàm $F_\alpha$, và tích có các hệ số không âm trong cơ sở $F_\alpha$.

## Cách trộn hai từ

Ta dùng tập điểm giảm của @def:pst-descent cho mọi từ $u = u_1 \cdots u_k$ gồm các số nguyên khác nhau: $\operatorname{Des}(u)$ là tập các $j \in \{1, \dots, k - 1\}$ sao cho $u_j > u_{j+1}$. Cho $u$ và $v$ là hai từ như vậy, không có chữ chung, có độ dài $k$ và $l$. Một **cách trộn** của $u$ và $v$ là một từ có độ dài $k + l$ chứa $u$ và $v$ làm dãy con. Vậy các chữ của $u$ giữ nguyên thứ tự của chúng, và các chữ của $v$ cũng vậy. Gọi $\operatorname{Sh}(u, v)$ là tập các cách trộn. Một cách trộn được xác định bởi tập $k$ chỗ mang các chữ của $u$, nên $\operatorname{Sh}(u, v)$ có $\binom{k + l}{k}$ phần tử.

Với $u = 21$ và $v = 3$, chữ $3$ có thể đứng ở ba chỗ. Các cách trộn là

$$ 213 , \qquad 231 , \qquad 321 , $$

với các tập điểm giảm $\{1\}$, $\{2\}$ và $\{1, 2\}$.

## Quy tắc nhân

::: theorem thm:qsym-shuffle (Tích trộn) {lean="none: Mathlib không có hàm tựa đối xứng"}
Cho $u$ và $v$ là hai từ gồm các số nguyên khác nhau, không có chữ chung, có độ dài $k$ và $l$. Đặt $n = k + l$.

1. Tích của hai hàm cơ bản là
$$ F_{k, \operatorname{Des}(u)} \, F_{l, \operatorname{Des}(v)} = \sum_{w \in \operatorname{Sh}(u, v)} F_{n, \operatorname{Des}(w)} . $$ {#eq:qsym-shuffle}
2. Với mỗi $S \subseteq \{1, \dots, n - 1\}$, số các cách trộn $w \in \operatorname{Sh}(u, v)$ có $\operatorname{Des}(w) = S$ chỉ phụ thuộc vào $k$, $l$, $\operatorname{Des}(u)$ và $\operatorname{Des}(v)$.
:::

::: proof
Với phần 1, cho $P$ là hợp rời của các xích $a_1 <_P \dots <_P a_k$ và $b_1 <_P \dots <_P b_l$. Không có $a_i$ nào so sánh được với một $b_j$. Các chữ của $u$ và $v$ là $n$ số nguyên khác nhau. Cho $\theta$ gán cho $a_i$ thứ hạng của $u_i$ trong $n$ số nguyên này, và gán cho $b_j$ thứ hạng của $v_j$. Khi đó $\theta \colon P \to \{1, \dots, n\}$ là một cách gán nhãn, và các phép so sánh giữa các nhãn chính là các phép so sánh giữa các chữ.

Một ánh xạ $\sigma$ trên $P$ là một $(P, \theta)$-phân hoạch khi và chỉ khi các thu hẹp của nó lên hai xích là các P-phân hoạch của các xích, với các nhãn mà $\theta$ gán cho chúng. Chỉ các phép so sánh giữa các nhãn tham gia vào định nghĩa. Vậy ta có thể thay các nhãn này bằng $1, \dots, k$ và $1, \dots, l$ mà vẫn giữ nguyên thứ tự giữa chúng. Sự tương đương này đúng vì các điều kiện của @def:qsym-p-partition chỉ nói về các cặp so sánh được, và các cặp này nằm trong một xích. Đơn thức của $\sigma$ là tích các đơn thức của hai thu hẹp. Vậy $K_{P, \theta}$ là tích các hàm của hai xích. Theo trường hợp một xích trong @sec:qsym-p-partitions, các hàm này là $F_{k, \operatorname{Des}(u)}$ và $F_{l, \operatorname{Des}(v)}$.

Một mở rộng tuyến tính của $P$ giữ nguyên thứ tự của các $a_i$ và thứ tự của các $b_j$. Nó có thể trộn hai danh sách theo mọi cách. Thay mỗi $a_i$ bằng $u_i$ và mỗi $b_j$ bằng $v_j$. Điều này cho một song ánh từ tập các mở rộng tuyến tính lên $\operatorname{Sh}(u, v)$. Từ của mở rộng tuyến tính trong $\mathcal{L}(P, \theta)$ có cùng các điểm giảm với cách trộn, vì $\theta$ giữ nguyên các phép so sánh. Vậy @thm:qsym-fundamental-lemma cho @eq:qsym-shuffle.

Với phần 2, gọi $c_S$ là số các cách trộn có tập điểm giảm $S$. Theo phần 1, $\sum_S c_S F_{n, S}$ bằng vế trái của @eq:qsym-shuffle, và vế trái chỉ phụ thuộc vào $k$, $l$, $\operatorname{Des}(u)$ và $\operatorname{Des}(v)$. Các $F_{n, S}$ độc lập tuyến tính theo phần 4 của @prop:qsym-bases. Vậy các hệ số $c_S$ được xác định bởi vế trái.
:::

Với $u = 21$ và $v = 3$, định lý cho

$$ F_{2, \{1\}} \, F_{1, \varnothing} = F_{3, \{1\}} + F_{3, \{2\}} + F_{3, \{1, 2\}} . $$ {#eq:qsym-shuffle-example}

Lúc đầu, phần 2 có thể trông lạ. Thay vào đó, lấy $u = 31$ và $v = 2$. Các tập điểm giảm lại là $\{1\}$ và $\varnothing$. Các cách trộn là $231$, $321$ và $312$, một tập từ khác. Nhưng các tập điểm giảm $\{2\}$, $\{1, 2\}$ và $\{1\}$ của chúng giống như trước. Gói kiểm tra @eq:qsym-shuffle-example bằng tập sắp thứ tự gồm hai xích và bằng tích các $M_\alpha$ của nó.

Mỗi cặp tập đều xuất hiện trong định lý. Cho $D \subseteq \{1, \dots, k - 1\}$ và $E \subseteq \{1, \dots, l - 1\}$, chọn một hoán vị $u \in S_k$ có tập điểm giảm $D$. Chẳng hạn, viết $k, k - 1, \dots, 1$, cắt hàng này sau các chỗ trong $D$, và đảo ngược mỗi đoạn. Chọn $v$ có tập điểm giảm $E$ trên các chữ $k + 1, \dots, k + l$ theo cùng cách. Vậy định lý nhân được hai hàm cơ bản bất kỳ. Tích của $F_\alpha$ và $F_\beta$ là một tổng các $F_\gamma$ với các hệ số $\ge 0$, và tổng các hệ số là $\binom{k + l}{k}$.

## Hoán vị và lũy thừa của $h_1$

Một từ có một chữ không có điểm giảm, và $F_{1, \varnothing} = h_1$. Áp dụng phần 1 của @thm:qsym-shuffle $n - 1$ lần cho các từ $1$, $2$, $\dots$, $n$. Các cách trộn của chúng là mọi hoán vị của $\{1, \dots, n\}$, nên

$$ h_1^n = \sum_{w \in S_n} F_{n, \operatorname{Des}(w)} . $$ {#eq:qsym-h1n}

Đây cũng là bổ đề cơ bản cho một phản xích có $n$ phần tử. Ta dùng thêm một sự kiện về các hệ số. Đơn thức $x_1 x_2 \cdots x_n$ có hệ số $1$ trong mỗi $F_{n, D}$. Thật vậy, dãy chỉ số không giảm duy nhất của nó là $1, 2, \dots, n$, và dãy này tăng ngặt ở mọi chỗ. Vậy với $f \in \operatorname{QSym}^n$ được viết thành $\sum_D c_D F_{n, D}$, hệ số của $x_1 \cdots x_n$ là $\sum_D c_D$. Với $h_1^n$, điều này cho $n!$, số cách khai triển tích.

::: check chk:qsym-shuffle
1. Liệt kê các cách trộn của $12$ và $3$, và khai triển $F_{2, \varnothing} F_{1, \varnothing}$ theo cơ sở $F_\alpha$.
2. Dùng @eq:qsym-shuffle-example để viết $F_{11} F_1$ thành một tổng các $F_\alpha$ với các hợp thành $\alpha \vDash 3$.
3. Liệt kê sáu cách trộn của $u = 21$ và $v = 43$ cùng với các tập điểm giảm của chúng. Tập điểm giảm nào xuất hiện hai lần?
:::
