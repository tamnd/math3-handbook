---
title: Tóm tắt
source: content/G1-topology/02-maps-and-homeomorphisms/summary.md
source_hash: "e2dc1a20"
translator: agent
reviewed_by: ""
---

- Một ánh xạ $f \colon X \to Y$ là liên tục khi nghịch ảnh của mỗi tập mở là tập mở (@def:tmap-continuous). Điều này xảy ra đúng khi nghịch ảnh của mỗi tập đóng là tập đóng, đúng khi $f$ liên tục tại mỗi điểm, và đúng khi nghịch ảnh của mỗi phần tử của một cơ sở là tập mở (@thm:tmap-equivalent-forms). Với các không gian mêtric, đây là tính liên tục của N3.
- Các ánh xạ hằng, ánh xạ đồng nhất và hợp của các ánh xạ liên tục đều liên tục (@prop:tmap-composition), và các thu hẹp cũng vậy. Các ánh xạ liên tục trên những tập của một phủ đóng hữu hạn hay của một phủ mở, và trùng nhau ở chỗ các tập gặp nhau, thì dán lại thành một ánh xạ liên tục (@thm:tmap-pasting). Chỉ cần kiểm tra trên một tiền cơ sở (@prop:tmap-subbasis-test).
- Một phép đồng phôi là một song ánh liên tục có ánh xạ ngược liên tục, và $X \cong Y$ nghĩa là có một phép như vậy (@def:tmap-homeomorphism). Khoảng $(0, 1)$ đồng phôi với $\mathbb{R}$, và đường tròn bỏ đi một điểm cũng vậy, nhờ phép chiếu nổi (@prop:tmap-stereographic). Ánh xạ quấn $[0, 1)$ quanh đường tròn là một song ánh liên tục nhưng không phải phép đồng phôi (@ex:tmap-wrap). Một phép nhúng là một phép đồng phôi lên ảnh của nó (@def:tmap-embedding).
- Ánh xạ mở biến các tập mở thành tập mở, và ánh xạ đóng biến các tập đóng thành tập đóng (@def:tmap-open-map, @def:tmap-closed-map). Một song ánh liên tục là phép đồng phôi đúng khi nó mở, và đúng khi nó đóng (@prop:tmap-open-bijection). Phép chiếu của mặt phẳng lên một đường thẳng là mở nhưng không đóng (@ex:tmap-projection).
- Tôpô đầu của các ánh xạ $f_i \colon X \to Y_i$ là tôpô thô nhất làm cho chúng liên tục, và một ánh xạ vào nó liên tục khi các ánh xạ hợp của nó với các $f_i$ liên tục (@thm:tmap-initial-universal). Tôpô cuối của các ánh xạ $g_i \colon X_i \to Y$ là tôpô mịn nhất như vậy, và một ánh xạ ra từ nó liên tục khi các ánh xạ hợp của nó với các $g_i$ liên tục (@thm:tmap-final-universal).
- Ánh xạ liên tục giữ nguyên giới hạn của các dãy (@prop:tmap-sequential). Ánh xạ đồng nhất từ đường thẳng đối đếm được vào đường thẳng rời rạc giữ nguyên chúng nhưng không liên tục (@ex:tmap-cocountable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X \cong Y$ | hai không gian $X$ và $Y$ đồng phôi | @sec:tmap-homeomorphisms |
| $f^{-1}(V)$ | nghịch ảnh của $V$ qua $f$, các điểm mà $f$ biến vào $V$ | @sec:tmap-continuity |
