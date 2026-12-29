---
title: "Đóng đối với một quy tắc"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/01-ltc-opening.md
source_hash: "0c3c8922"
translator: agent
reviewed_by: ""
---

Nhiều họ tập hợp trong đại số và trong tôpô có cùng một hình dạng. Mỗi họ là một tập hợp các tập con đóng đối với một quy tắc, và tập hợp này được sắp thứ tự theo quan hệ bao hàm. Mục này xem xét bốn họ như vậy và đặt một câu hỏi về cả bốn họ. Mục này không có chứng minh. Phần còn lại của chương đưa ra các công cụ để trả lời câu hỏi.

@fig:ltc-opening, ở đầu chương, cho thấy bốn họ. Một đoạn thẳng đi lên từ một tập $A$ tới một tập $B$ khi $A \subset B$ và không có thành viên nào của họ nằm thực sự giữa chúng.

Họ thứ nhất là tập các nhóm con của $S_3$, nhóm các hoán vị của $\{1, 2, 3\}$ (@def:cos-subgroup-lattice). Họ này có sáu thành viên: nhóm tầm thường $\{e\}$, ba nhóm con $\langle (1\,2) \rangle$, $\langle (1\,3) \rangle$, $\langle (2\,3) \rangle$ cấp $2$, nhóm con $\langle (1\,2\,3) \rangle$ cấp $3$, và $S_3$. Quy tắc là: tích của hai phần tử của tập và nghịch đảo của một phần tử của tập lại thuộc tập.

Họ thứ hai là tập các không gian con của $\mathbb{R}^2$: không gian không, các đường thẳng qua $0$, và mặt phẳng. Quy tắc là: tổng của hai vectơ của tập và một bội của một vectơ của tập lại thuộc tập.

Họ thứ ba là tập các tập đóng của một không gian tôpô. Lấy $X = \{1, 2, 3\}$, và cho các tập mở là $\varnothing$, $\{1\}$, $\{2\}$, $\{1, 2\}$ và $X$. Các tập đóng là phần bù của chúng: $X$, $\{2, 3\}$, $\{1, 3\}$, $\{3\}$ và $\varnothing$.

Họ thứ tư là tập các quan hệ tương đương trên một tập (@def:equivalence-relation). Trên $\{1, 2, 3\}$ có năm quan hệ như vậy: quan hệ bằng nhau, ba quan hệ nối một cặp điểm, và quan hệ nối mọi điểm. Quy tắc là: quan hệ có tính phản xạ, đối xứng và bắc cầu. Trên một tập có bốn điểm có mười lăm quan hệ tương đương, và @sec:ltc-two-definitions vẽ chúng.

Trong mỗi họ, hai thành viên $A$ và $B$ có một thành viên nhỏ nhất chứa cả hai. Đó là cận trên nhỏ nhất của $\{A, B\}$ trong thứ tự bao hàm (@def:least-upper-bound). Ở ba trong bốn họ, thành viên nhỏ nhất này thường không phải là hợp $A \cup B$.

- Trong $S_3$, hợp của $\langle (1\,2) \rangle$ và $\langle (1\,3) \rangle$ có ba phần tử $e$, $(1\,2)$ và $(1\,3)$. Hợp này không phải là một nhóm con, vì tích $(1\,2)(1\,3)$ là một $3$-chu trình không thuộc hợp. Nhóm con nhỏ nhất chứa cả hai là $S_3$.
- Trong $\mathbb{R}^2$, hợp của hai đường thẳng khác nhau không phải là một không gian con. Không gian con nhỏ nhất chứa cả hai là mặt phẳng.
- Với các quan hệ tương đương trên $\{1, 2, 3\}$, hợp của quan hệ nối $1$ và $2$ với quan hệ nối $2$ và $3$ không có tính bắc cầu. Hợp này cho $1$ quan hệ với $2$ và $2$ quan hệ với $3$, nhưng không cho $1$ quan hệ với $3$. Quan hệ tương đương nhỏ nhất chứa cả hai nối cả ba điểm.

Với các tập đóng, hợp của hai tập đóng là tập đóng. Nhưng hợp của vô hạn tập đóng không nhất thiết đóng: trong $\mathbb{R}$, các đoạn đóng $[1/n, 1]$ với $n \ge 1$ có hợp là $(0, 1]$. Tập đóng nhỏ nhất chứa tất cả các đoạn đó là $[0, 1]$.

Trong mỗi họ, hai thành viên $A$ và $B$ cũng có một thành viên lớn nhất nằm trong cả hai, và ở đây thành viên đó là giao $A \cap B$. Giao của các nhóm con là một nhóm con, giao của các không gian con là một không gian con, và điều tương tự đúng cho các tập đóng và cho các quan hệ tương đương. Điều này đúng cho giao của bao nhiêu thành viên cũng được, không chỉ của hai thành viên.

Bây giờ là câu hỏi. Cho $F$ là một trong các họ này, và cho $f$ là một ánh xạ từ $F$ vào chính nó giữ nguyên quan hệ bao hàm: $A \subseteq B$ kéo theo $f(A) \subseteq f(B)$. $f$ có nhất thiết có một điểm bất động, tức là một thành viên $A$ với $f(A) = A$, hay không?

Đây là một phép thử. Trong $S_3$, cho $f(H) = (1\,2) H (1\,2)$, liên hợp của $H$ bởi $(1\,2)$. Một liên hợp của một nhóm con là một nhóm con, và phép liên hợp giữ nguyên quan hệ bao hàm. Ánh xạ $f$ giữ cố định $\{e\}$, $\langle (1\,2) \rangle$, $\langle (1\,2\,3) \rangle$ và $S_3$, và nó đổi chỗ $\langle (1\,3) \rangle$ và $\langle (2\,3) \rangle$. Vậy $f$ có bốn điểm bất động.

Một họ không có phần tử lớn nhất có thể có một ánh xạ không có điểm bất động. Tập số nguyên $\mathbb{Z}$ với thứ tự thông thường có ánh xạ $n \mapsto n + 1$. Ánh xạ này giữ nguyên thứ tự, và nó không giữ cố định số nguyên nào. Trong $\mathbb{Z}$, hai phần tử bất kỳ cũng có một cận trên nhỏ nhất, là số lớn hơn trong hai số đó. Vậy câu trả lời phải dùng nhiều hơn các cận của các cặp.

@sec:ltc-two-definitions đến @sec:ltc-knaster-tarski định nghĩa dàn và dàn đầy đủ và chứng minh định lý điểm bất động, và @sec:ltc-closure-operators đến @sec:ltc-polarities tìm các dàn đầy đủ trong các toán tử bao đóng và trong các quan hệ.

::: check chk:ltc-opening

1. Tìm không gian con nhỏ nhất của $\mathbb{R}^2$ chứa đường thẳng qua $(1, 0)$ và đường thẳng qua $(0, 1)$. Tìm không gian con lớn nhất nằm trong cả hai đường thẳng.
2. Trong tôpô trên $\{1, 2, 3\}$ của mục này, tìm tập đóng nhỏ nhất chứa $1$, và tập đóng nhỏ nhất chứa $1$ và $2$.
3. Cho $f(H) = (1\,2\,3) H (1\,2\,3)^{-1}$ trên các nhóm con của $S_3$. Tìm các điểm bất động của $f$.
:::
