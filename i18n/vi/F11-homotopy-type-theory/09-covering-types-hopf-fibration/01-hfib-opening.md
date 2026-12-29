---
title: "Các vòng tròn lấp đầy không gian"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/01-hfib-opening.md
source_hash: "4096bfe3"
translator: agent
reviewed_by: ""
---

Hãy lấy một chiếc vòng đeo chìa khóa và luồn một chiếc vòng thứ hai qua nó, để hai vòng giữ lấy nhau như hai mắt xích. Bạn không thể tách chúng ra nếu không cắt. Bây giờ hãy thử thêm một vòng thứ ba giữ lấy mỗi vòng trong hai vòng đầu theo cùng cách đó, và không chạm vào vòng nào. Hãy vẽ nó. Nó đi qua vòng thứ nhất một lần, qua vòng thứ hai một lần, và không chạm vào vòng nào.

Năm 1931, Hopf tìm ra cách lấp đầy toàn bộ không gian bằng những vòng tròn như thế [@hopf1931]. Hai vòng tròn bất kỳ móc vào nhau một lần, và không có hai vòng nào gặp nhau. Một vòng là một đường thẳng, tức là một đường tròn đi qua điểm ở vô cực. Các vòng khác nằm trên các mặt xuyến lồng nhau quanh một vòng ở giữa, như trong @fig:hfib-rings. Các vòng tròn là các thớ của một ánh xạ từ mặt cầu $S^3$ tới mặt cầu $S^2$: ở phía trên mỗi điểm của $S^2$ có một vòng tròn. Vì các vòng tròn móc vào nhau, ánh xạ này không đồng luân với ánh xạ hằng nào, và do đó $\pi_3(S^2)$ không tầm thường.

Trong lý thuyết kiểu, một ánh xạ mà mọi thớ có cùng một dạng là một họ kiểu. Một họ trên $S^2$ với thớ $S^1$ được cho bởi một tương đương của $S^1$ với chính nó cho mỗi điểm của $S^1$, vì $S^2$ là phép treo của $S^1$. Phép nhân của đường tròn cho các tương đương này. Khi đó không gian toàn phần là một phép nối $S^1 * S^1$, và đó là $S^3$ theo Chương 6. Chương này dựng họ đó và đọc ra các nhóm đồng luân từ nó.

Trước hết ta cần hai công cụ. Công cụ thứ nhất là sự phân loại các phủ: một họ tập hợp trên một kiểu liên thông cũng chính là một tập hợp có tác động của nhóm cơ bản. Công cụ thứ hai là dãy khớp dài của một ánh xạ. Dãy này liên kết các nhóm đồng luân của đáy, của không gian toàn phần và của thớ. Với họ Hopf, nó cho $\pi_2(S^2) \cong \mathbb{Z}$, từ $\pi_1(S^1) \cong \mathbb{Z}$ của Chương 8.

::: check chk:hfib-opening

1. Trong hình bạn vẽ, vòng thứ ba đi qua vòng thứ nhất bao nhiêu lần?
2. Các vòng tròn của Hopf lấp đầy không gian. Hai vòng trong số đó có thể gặp nhau không?
3. Trong chương này, nhóm nào của Chương 8 cho $\pi_2(S^2)$?
:::
