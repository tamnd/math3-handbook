---
title: "Hai mặt cầu trông như nhau"
source: content/G9-differential-topology/10-exotic-spheres/01-exot-opening.md
source_hash: "f300f206"
translator: agent
reviewed_by: ""
---

Một đa tạp đóng có một hàm Morse với đúng hai điểm tới hạn thì đồng phôi với một mặt cầu (@thm:mrse-reeb). Chứng minh dán hai đĩa dọc theo biên của chúng. Ánh xạ dán là một vi phôi $\varphi$ của $S^{n-1}$. Có một đồng phôi từ kết quả đến $S^n$ biến mỗi tia của đĩa thứ hai thành một tia, như trong @eq:hcob-cone. Nói chung, ánh xạ này không trơn tại tâm của đĩa.

Vậy chứng minh để ngỏ một câu hỏi. Có thể một ánh xạ khác là trơn, và cũng có thể không ánh xạ nào trơn. Năm 1956, Milnor tìm được các đa tạp có số chiều $7$ có một hàm như thế nhưng không vi phôi với $S^7$ [@milnor1956].

::: definition def:exot-exotic-sphere (Mặt cầu lạ) {lean="none: Mathlib không có ví dụ nào về hai cấu trúc trơn trên cùng một đa tạp được chứng minh là khác nhau"}
Một **mặt cầu lạ** có số chiều $n$ là một đa tạp trơn đồng phôi với $S^n$ và không vi phôi với $S^n$ có cấu trúc trơn thông thường.
:::

## Điều gì khác nhau?

@fig:exot-opening cho thấy tình huống này rõ đến mức mà một hình vẽ trong số chiều thấp có thể làm được. Ta lấy một mặt cầu tôpô với hai lưới. Mỗi lưới tự nó đều tốt, nhưng một hàm trơn đối với lưới này thì không trơn đối với lưới kia. Một mặt cầu lạ là một mặt cầu tôpô có một tập bản đồ thứ hai như thế. Các bản đồ của nó khớp với nhau một cách trơn. Nhưng chúng không khớp với các bản đồ của mặt cầu thông thường, và không đồng phôi nào từ mặt cầu đến chính nó sửa được điều này.

Hình vẽ chỉ có thể cho thấy nửa đầu. Trong các số chiều $1$, $2$ và $3$, mỗi đa tạp đồng phôi với $S^n$ cũng vi phôi với nó. Với $n = 1$, điều này suy ra từ @prop:pou-one-manifolds, và với $n = 2$, từ @thm:hndl-surfaces. Với $n = 3$, Moise chứng minh rằng hai 3-đa tạp đồng phôi với nhau thì cũng đẳng cấu với nhau như các đa tạp tuyến tính từng khúc [@moise1977]. Khi đó các định lý của Munkres và của Whitehead cho vi phôi cần tìm. Vậy các ví dụ đầu tiên nằm trong những số chiều mà ta không vẽ được.

Ta cần dùng từ một cách cẩn thận. Nếu $\psi \colon \mathbb{R} \to \mathbb{R}$ là $\psi(x) = x^3$ thì $\{\psi\}$ là một tập bản đồ của $\mathbb{R}$ không khớp với tập bản đồ thông thường. Nhưng $\psi$ là một vi phôi từ đường thẳng mới này đến đường thẳng thông thường. Vậy hai tập bản đồ thì khác nhau, còn hai đa tạp thì vi phôi với nhau. Với một mặt cầu lạ, ta đòi hỏi nhiều hơn: không được có bất kỳ vi phôi nào.

## Làm thế nào để chứng minh điều đó?

Để chứng tỏ rằng hai đa tạp vi phôi với nhau, ta viết ra một ánh xạ. Để chứng tỏ rằng chúng không vi phôi với nhau, ta phải loại trừ mọi ánh xạ cùng một lúc. Muốn vậy, ta cần một con số chỉ phụ thuộc vào đa tạp trơn và nhận hai giá trị khác nhau.

Các nhóm đồng điều không giúp được. Chúng như nhau với các không gian đồng phôi, và nhóm cơ bản cũng như tích cup cũng vậy. Con số này phải thấy được các đạo hàm. Nó đến từ ba bước.

1. Đa tạp $M$ có số chiều $7$ của ta là biên của một đa tạp compact $W$ có số chiều $8$ mà ta biết rõ.
2. Giả sử $M$ vi phôi với $S^7$. Khi đó ta có thể đóng $W$ bằng một đĩa $D^8$ và được một đa tạp *trơn* đóng $N$. Nếu $M$ chỉ đồng phôi với $S^7$ thì ta chỉ được một đa tạp tôpô.
3. Một đa tạp trơn đóng có số chiều $8$ thỏa mãn một phương trình giữa các số nguyên, đó là định lý ký số @eq:cobd-l-genus. Nếu $N$ không thỏa mãn phương trình này thì $M$ không vi phôi với $S^7$.

Vậy ta tìm một 8-đa tạp chỉ có thể tồn tại như một đa tạp tôpô. @sec:exot-bundles và @sec:exot-reeb xây dựng các ứng viên cho $M$ và chứng tỏ rằng chúng là các mặt cầu tôpô. @sec:exot-invariant làm cho các bước 2 và 3 trở nên chính xác, và tìm ra một số modulo $7$. Một phép dựng thứ hai trong @sec:exot-plumbing xuất phát từ ma trận $E_8$. Sau đó ta xét mọi mặt cầu lạ có cùng một số chiều. Cùng với mặt cầu chuẩn tắc, chúng tạo thành một nhóm (@sec:exot-group), và trong nhiều số chiều, ta biết cấp của nhóm này (@sec:exot-table).

::: check chk:exot-opening
1. Cho $M$ đồng phôi với $S^7$ qua một ánh xạ $g$. Hãy chứng tỏ rằng $S^7$ có một tập bản đồ mà đối với nó $g$ là một vi phôi. Tại sao tập bản đồ này gồm các bản đồ là hàm trơn của nhau?
2. Trong các số $\chi(M)$, $\sigma(M)$ và hạng của $H_3(M)$, những số nào có thể phân biệt một mặt cầu lạ với $S^n$?
3. Trong bước 2, tại sao $W \cup D^8$ vẫn là một đa tạp tôpô nếu $\partial W$ chỉ đồng phôi với $S^7$?
:::
