---
title: "Liên kết: các điểm hữu tỉ trên đường cong eliptic"
source: content/T2-algebraic-number-theory/06-class-group/08-fcls-link-t4.md
source_hash: "5075dc49"
translator: agent
reviewed_by: ""
---


Mục này dành cho bạn đọc của T4, Đường cong eliptic. Các chương sau không phụ thuộc vào nó. T4 chứng minh đầy đủ định lý Mordell cho các đường cong có một điểm hữu tỉ cấp $2$. Trong trường hợp tổng quát, nó dùng hai kết quả của lý thuyết số đại số mà không chứng minh. Một trong hai kết quả đó là @thm:fcls-finite.

## Định lý Mordell-Weil yếu {#sec:fcls-link-weak link=T4}

Cho $E$ là một đường cong eliptic trên một trường số $K$, cho bởi $y^2 = (x - e_1)(x - e_2)(x - e_3)$ với $e_i \in \mathcal{O}_K$. Định lý Mordell-Weil yếu nói rằng $E(K)/mE(K)$ hữu hạn với mọi $m \geq 2$ (@thm:mord-weil, phần (a)). Với $m = 2$, chứng minh biến một điểm $(x, y)$ thành các lớp của $x - e_1$ và $x - e_2$ trong $K^\times/K^{\times2}$. T4 phát biểu rằng ánh xạ này là đơn ánh trên $E(K)/2E(K)$, với một định nghĩa thích hợp tại các điểm cấp $2$. Các giá trị của nó là các lớp của các số $\alpha$ có $v_{\mathfrak{p}}(\alpha)$ chẵn với mọi iđêan nguyên tố $\mathfrak{p}$ ở ngoài một tập hữu hạn $S$, tập các iđêan nguyên tố chia hết $2\Delta$. Vậy còn phải chứng tỏ rằng nhóm các lớp này là hữu hạn.

Mở rộng $S$ bằng hữu hạn iđêan nguyên tố mà các lớp của chúng sinh ra $\operatorname{Cl}(K)$. Việc này làm nhóm lớn hơn, và chỉ cần chứng tỏ rằng nhóm lớn hơn là hữu hạn. Theo @prop:fcls-s-integers, vành $R = \mathcal{O}_{K,S}$ là một miền iđêan chính. Cho $\alpha \in K^\times$ có các định giá chẵn ở ngoài $S$. Khi đó $\alpha R = J^2$ với một iđêan phân $J = \beta R$ của $R$. Vậy $\alpha = u\beta^2$ với một phần tử khả nghịch $u$ của $R$, và $\alpha$ và $u$ có cùng một lớp. Vậy mỗi lớp của nhóm này đến từ $R^\times/R^{\times2}$. Theo một định lý của Chương 7, nhóm $R^\times$ là hữu hạn sinh, nên $R^\times/R^{\times2}$ hữu hạn.

Vậy tính hữu hạn của nhóm lớp đi vào qua một câu: hữu hạn iđêan nguyên tố ở mẫu số làm cho mọi iđêan trở thành iđêan chính. Với $m$ tổng quát, chứng minh có cùng dạng trên trường của các điểm $m$-xoắn [@silverman2009, Section VIII.1].
