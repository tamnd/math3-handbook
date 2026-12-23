---
title: "Tựa đẳng cự và bổ đề Švarc-Milnor"
source: content/G17-geometric-group-theory/02-quasi-isometries/index.md
source_hash: "500452d4"
translator: agent
reviewed_by: ""
---

Hãy nhìn các điểm của $\mathbb{Z}^2$ từ những chỗ ngày càng xa. Từ gần, bạn thấy các điểm riêng lẻ với các khoảng trống giữa chúng. Từ xa, các khoảng trống quá nhỏ để nhìn thấy, và bức hình là một hình vuông đặc (@fig:qiso-opening). Một mêtric từ cũng như vậy: một tập phần tử sinh mới làm thay đổi các khoảng cách nhỏ, nhưng hình dạng ở các khoảng cách lớn vẫn còn. Chương này làm cho điều đó trở nên chính xác.

::: figure fig:qiso-opening {fig=g17-qiso-opening width=1.0}
Các điểm của $\mathbb{Z}^2$ trong các hình vuông $[-3, 3]^2$, $[-9, 9]^2$ và $[-27, 27]^2$, được vẽ với cùng một cỡ hình vuông và cùng một cỡ chấm.
:::

Một tựa đẳng cự bảo toàn các khoảng cách, sai khác một nhân tử và một sai số. Định lý chính nói rằng một nhóm tựa đẳng cự với mỗi không gian mà nó tác động tốt lên đó.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng tỏ bằng các hằng số cụ thể rằng một ánh xạ là một tựa đẳng cự, hoặc không phải là tựa đẳng cự;
- kiểm tra các giả thiết của bổ đề Švarc-Milnor, và dùng nó cho nhóm cơ bản của một không gian compact;
- dựng các hình tám cạnh lát mặt phẳng hyperbolic, và nhóm mặt di chuyển chúng;
- chứng minh hai nhóm không tựa đẳng cự với nhau, bằng một tính chất mà các tựa đẳng cự bảo toàn;
- tính nón tiệm cận của $\mathbb{Z}^n$.

## Kiến thức cần có

Từ Chương 1 bạn cần mêtric từ (@def:wmet-word-metric), không gian trắc địa (@def:wmet-geodesic-space), các nhóm thông ước với nhau (@def:wmet-commensurable) và hàm Dehn (@def:wmet-dehn-function). Từ A3 bạn cần đồ thị Cayley và phép trình bày (@def:cos-cayley-graph, @def:pres-presentation), và từ G5 không gian phủ (@def:covr-covering, @thm:covr-deck-group) và các nhóm mặt (@prop:svk-surfaces). Mục 2.4 dùng mặt phẳng hyperbolic của G3 (@def:ccs-hyperbolic-plane), và Mục 2.7 dùng siêu lọc (@def:club-ultrafilter).

Mọi không gian mêtric trong chương này đều khác rỗng. Ký hiệu $B(x, r)$ là hình cầu đóng bán kính $r$ quanh $x$. Một nhóm hữu hạn sinh $G$ có một mêtric từ $d(g, h) = |g^{-1}h|$. Mỗi cạnh của đồ thị Cayley $\mathrm{Cay}(G, S)$ có độ dài $1$, và $G$ tác động lên đồ thị này từ bên trái bằng các phép đẳng cự.
