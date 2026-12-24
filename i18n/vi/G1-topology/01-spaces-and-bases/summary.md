---
title: Tóm tắt
source: content/G1-topology/01-spaces-and-bases/summary.md
source_hash: "d910d490"
translator: agent
reviewed_by: ""
---

- Một tôpô trên $X$ là một họ tập, các tập mở, chứa $\varnothing$ và $X$ và đóng với các phép hợp và các phép giao hữu hạn (@def:tsp-topology). Các tập mở của một không gian mêtric tạo thành một tôpô. Tôpô rời rạc, tôpô thô, tôpô đối hữu hạn, tôpô đối đếm được và không gian Sierpiński là các ví dụ khác, và nhiều tôpô trong số đó không đến từ mêtric nào.
- Một tập là đóng khi phần bù của nó mở. Bao đóng là tập đóng nhỏ nhất chứa một tập, phần trong là tập mở lớn nhất nằm trong tập đó, và biên là hiệu của chúng. Một điểm nằm trong bao đóng đúng khi mỗi tập mở quanh nó đều gặp tập đó (@prop:tsp-closure-limit-points).
- Bao đóng là một toán tử bao đóng Kuratowski, và mỗi toán tử như vậy đến từ đúng một tôpô (@thm:tsp-closure-axioms). Bao đóng và phần bù cho nhiều nhất 14 tập từ một tập (@thm:tsp-fourteen).
- Một tập là mở đúng khi nó là một lân cận của mỗi điểm của nó. Giới hạn của dãy không nhất thiết duy nhất, và trong tôpô đối đếm được, dãy không tìm được bao đóng (@prop:tsp-cocountable-sequences).
- Một cơ sở sinh ra một tôpô có các tập mở là các hợp của các tập cơ sở (@thm:tsp-basis-criterion). Cơ sở dùng để so sánh các tôpô (@prop:tsp-finer-bases): đường thẳng Sorgenfrey mịn hơn thực sự $\mathbb{R}$.
- Một tôpô hữu hạn được xác định bởi các tập mở nhỏ nhất $U_x$. Một chương trình đếm được 209 527 tôpô trên sáu điểm (@alg:tsp-count).
- Mỗi họ tập là một tiền cơ sở của một tôpô (@prop:tsp-subbasis-generates). Các tia mở của một thứ tự toàn phần cho tôpô thứ tự, như trên $\mathbb{R}$, trên hình vuông có thứ tự và trên $[0, \omega_1)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{T}$ | một tôpô trên một tập $X$, họ các tập mở của nó | @sec:tsp-axioms |
| $\overline{A}$ | bao đóng của một tập $A$ của một không gian tôpô | @sec:tsp-closed |
| $\operatorname{int} A$ | phần trong của một tập $A$ của một không gian tôpô | @sec:tsp-closed |
| $\partial A$ | biên của một tập $A$ của một không gian tôpô | @sec:tsp-closed |
| $\mathbb{R}_{\ell}$ | đường thẳng Sorgenfrey, đường thẳng thực với các khoảng nửa mở $[a, b)$ làm một cơ sở | @sec:tsp-bases |
