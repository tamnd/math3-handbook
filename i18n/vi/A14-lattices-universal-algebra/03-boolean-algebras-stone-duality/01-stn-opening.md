---
title: "Một đại số không có đủ hội"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/01-stn-opening.md
source_hash: "2ca65a8f"
translator: agent
reviewed_by: ""
---

F2 đã chứng minh rằng một đại số Boole hữu hạn $B$ đẳng cấu với tập lũy thừa của tập các nguyên tử của nó (@thm:bool-finite-representation). Phép đẳng cấu biến $b$ thành tập các nguyên tử nằm dưới $b$. Mục này đưa ra một đại số Boole vô hạn không phải là một tập lũy thừa, và hỏi đại số đó mô tả đối tượng nào.

Cho $\operatorname{FC}(\mathbb{N})$ là tập các tập con $a \subseteq \mathbb{N}$ sao cho $a$ hữu hạn hoặc $\mathbb{N} \setminus a$ hữu hạn. Hợp của hai tập như vậy lại là một tập như vậy: nếu một trong hai tập là đối hữu hạn thì hợp là đối hữu hạn. Phần bù của một tập hữu hạn là đối hữu hạn, và ngược lại. Vậy $\operatorname{FC}(\mathbb{N})$ đóng đối với phép hợp, phép giao và phép lấy phần bù, và nó chứa $\varnothing$ và $\mathbb{N}$. Do đó nó là một đại số Boole các tập, gọi là *đại số hữu hạn-đối hữu hạn* của $\mathbb{N}$.

Các nguyên tử của nó là các tập $\{n\}$. Mỗi phần tử khác không chứa một nguyên tử, như trong một tập lũy thừa. Nhưng đại số này đếm được, vì tập các tập con hữu hạn của $\mathbb{N}$ là đếm được. Một tập lũy thừa vô hạn thì không đếm được. Một tập lũy thừa hữu hạn thì có hữu hạn phần tử. Vậy $\operatorname{FC}(\mathbb{N})$ không đẳng cấu với tập lũy thừa nào.

Chỗ khiếm khuyết là một hội bị thiếu. Cho $E = \{\{0\}, \{2\}, \{4\}, \dots\}$ là tập các nguyên tử có phần tử chẵn. Một cận trên của $E$ trong $\operatorname{FC}(\mathbb{N})$ chứa mọi số chẵn, nên nó là đối hữu hạn. Nếu $u$ là một cận trên như vậy và $m$ là một số lẻ thuộc $u$, thì $u \setminus \{m\}$ là một cận trên nhỏ hơn. Vậy $E$ không có cận trên nhỏ nhất. Trong một tập lũy thừa, mỗi họ đều có một hội, đó là hợp của họ.

Bây giờ xét không gian $\mathbb{N}^* = \mathbb{N} \cup \{\infty\}$, [[one-point-compactification|compact hóa một điểm]] của không gian rời rạc $\mathbb{N}$ (@def:tcpt-one-point). Một tập là mở trong $\mathbb{N}^*$ khi nó là một tập con của $\mathbb{N}$, hoặc khi nó chứa $\infty$ và chỉ thiếu hữu hạn số tự nhiên. Khi đó một tập con hữu hạn của $\mathbb{N}$ vừa mở vừa đóng. Một tập con đối hữu hạn của $\mathbb{N}$ cùng với $\infty$ cũng vừa mở vừa đóng. @ex:stn-finite-cofinite và @thm:stn-stone-space chỉ ra rằng đây là tất cả các tập vừa mở vừa đóng, nên chúng lập thành một bản sao của $\operatorname{FC}(\mathbb{N})$. Các số chẵn lập thành một tập mở, và bao đóng của tập này có thêm điểm $\infty$. Đây là dạng của hội bị thiếu trong không gian.

Vậy một đại số Boole không phải là một tập lũy thừa vẫn có thể là một đại số các tập vừa mở vừa đóng trong một không gian compact. Chương này chỉ ra rằng điều đó luôn đúng, và không gian là duy nhất sai khác một phép đồng phôi. @fig:stn-dictionary ở cuối @sec:stn-maps cho toàn bộ bảng đối chiếu.

::: check chk:stn-opening

1. Tập các số nguyên tố có là một phần tử của $\operatorname{FC}(\mathbb{N})$ không?
2. Cho $Z$ là tập mọi nguyên tử của $\operatorname{FC}(\mathbb{N})$. Tập $Z$ có cận trên nhỏ nhất không?
:::
