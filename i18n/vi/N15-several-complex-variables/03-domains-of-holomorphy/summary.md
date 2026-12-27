---
title: "Tóm tắt"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/summary.md
source_hash: "148b4ada"
translator: agent
reviewed_by: ""
---

- Một tập mở $\Omega$ là một miền chỉnh hình nếu không có cặp $V$, $W$ nào mà qua đó mọi hàm trong $\mathcal{O}(\Omega)$ đều thác triển được (@def:dhol-domain). Các tập mở trong mặt phẳng là miền chỉnh hình, và tích của các miền chỉnh hình cũng vậy (@prop:dhol-first).
- Bao $\hat K_\Omega$ là tập các điểm mà tại đó không có hàm nào trong $\mathcal{O}(\Omega)$ có môđun lớn hơn giá trị lớn nhất của môđun trên $K$. Bao bị chặn và đóng trong $\Omega$. Bao compact khi và chỉ khi nó cách xa biên (@prop:dhol-hull).
- Tại mỗi điểm của bao, mọi hàm có chuỗi Taylor hội tụ trên một đa đĩa có bán kính chỉ phụ thuộc vào $K$ (@lem:dhol-radius). Vậy trong một miền chỉnh hình, bao có cùng khoảng cách đến phần bù như $K$ (@cor:dhol-radius).
- Định lý Cartan-Thullen: $\Omega$ là một miền chỉnh hình khi và chỉ khi $\Omega$ lồi chỉnh hình, và khi và chỉ khi có một hàm chung dừng lại ở toàn bộ biên (@thm:dhol-cartan-thullen).
- Các tập mở lồi, các giao hữu hạn, các nghịch ảnh và các khối đa diện giải tích là miền chỉnh hình (@prop:dhol-operations). Các hợp thì không nhất thiết.
- Quanh một tập compact là bao của chính nó có những khối đa diện giải tích nhỏ (@cor:dhol-polyhedra).
- Tam giác Hartogs là một miền chỉnh hình, nhưng mỗi hàm chỉnh hình ở gần bao đóng của tam giác này đều thác triển được lên $\Delta^2$ (@ex:dhol-triangle).
- Một miền Reinhardt đầy đủ là miền chỉnh hình khi và chỉ khi miền đó lồi lôgarit, và khi và chỉ khi miền đó là miền hội tụ của một chuỗi lũy thừa (@thm:dhol-reinhardt).
- Một tập lồi đa thức trong mặt phẳng có phần bù liên thông. Trong $\mathbb{C}^2$, tôpô không quyết định được: trong hai đường tròn, một đường tròn lồi đa thức còn đường tròn kia thì không (@ex:dhol-circles).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V$, $W$ | các tập mở trong định nghĩa của miền chỉnh hình | @sec:dhol-definitions |
| $C$, $p$ | một thành phần liên thông của $V \cap \Omega$ và một điểm biên của thành phần đó trong $V$ | @sec:dhol-definitions |
| $\hat K_\Omega$ | bao lồi chỉnh hình của $K$ trong $\Omega$ | @sec:dhol-hull |
| $\delta_r(z)$ | số $t$ lớn nhất với $P(z, tr) \subseteq \Omega$ | @sec:dhol-radius |
| $\delta_r(M)$ | infimum của $\delta_r$ trên tập $M$ | @sec:dhol-radius |
| $\lVert z \rVert_r$ | chuẩn $\max_j \lvert z_j \rvert / r_j$ | @sec:dhol-radius |
| $T$ | tam giác Hartogs | @sec:dhol-examples |
| $\hat K$ | bao đa thức của $K$ | @sec:dhol-polynomial |
