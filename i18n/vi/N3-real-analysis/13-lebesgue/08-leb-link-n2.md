---
title: "Liên kết: thể tích không và độ đo không"
source: content/N3-real-analysis/13-lebesgue/08-leb-link-n2.md
source_hash: "6f60d1f9"
translator: agent
reviewed_by: ""
---

Mục này so sánh các tập có độ đo không với các tập có thể tích không của N2. Các chương sau không phụ thuộc vào nó.

## Thể tích không và độ đo không {#sec:leb-content-zero link=N2}

N2 lấy tích phân trên các miền trong $\mathbb{R}^n$ với các tập có [[content-zero]] (@def:content-zero): các tập mà hữu hạn hộp có tổng thể tích nhỏ có thể phủ. Trên đường thẳng các hộp là các khoảng đóng. Một tập có thể tích không thì có độ đo không: mở rộng mỗi khoảng đóng trong hữu hạn khoảng đó thành một khoảng mở dài gấp đôi. Sự khác biệt giữa hai khái niệm là sự khác biệt giữa phủ hữu hạn và phủ đếm được. N2 đã cho ví dụ các số hữu tỉ của $[0, 1]$, có độ đo không nhưng không có thể tích không (@rem:mult-measure-zero). Với các tập compact hai khái niệm trùng nhau: một phủ của một tập compact bởi các khoảng mở có một phủ con hữu hạn (@thm:cpt-heine-borel), với tổng độ dài còn nhỏ hơn.

Định lý N2 về các hàm có bước nhảy (@thm:mult-integrable-content-zero) đòi hỏi các điểm gián đoạn tạo thành một tập có thể tích không. @thm:leb-criterion chỉ đòi hỏi độ đo không, và nó cho cả chiều ngược lại. Hàm Thomae cho thấy sự khác biệt. Các điểm gián đoạn của nó là các số hữu tỉ của $[0, 1]$, không có thể tích không, nên định lý N2 không áp dụng được. Tiêu chuẩn cho thấy hàm này khả tích. Chứng minh của @thm:leb-criterion vẫn đúng trong một hộp của $\mathbb{R}^n$ mà không cần thay đổi, với các hộp thay cho các khoảng.

N2 gọi một tập bị chặn $A$ là [[jordan-measurable]] khi biên của nó có thể tích không (@def:jordan-measurable). Hàm chỉ tiêu $\mathbf 1_A$ gián đoạn đúng tại các điểm của $\partial A$: gần một điểm như vậy có các điểm của $A$ và các điểm ngoài $A$. Biên là đóng và bị chặn, nên nó compact, và nó có thể tích không đúng khi nó có độ đo không. Cùng với @thm:leb-criterion, điều này cho một chứng minh ngắn rằng $A$ đo được Jordan khi và chỉ khi $\mathbf 1_A$ khả tích Riemann trên một hộp chứa $A$.

Tập Cantor béo $S$ đóng và không có điểm trong, nên $\partial S = S$. Nó không có độ đo không (@prop:leb-fat-cantor), nên nó không đo được Jordan, mặc dù nó là một tập con đóng của $[0, 1]$. Phần bù $G$ của nó trong $[0, 1]$ là mở và là hợp của đếm được các khoảng mở rời nhau có tổng độ dài $\frac12$. Biên của nó cũng chứa $S$, nên nó cũng không đo được Jordan. Giống như tập các điểm có tọa độ hữu tỉ trong @pit:mult-not-jordan, các tập này không có độ dài theo nghĩa của N2. Chúng có độ đo Lebesgue $\lambda(S) = \lambda(G) = \frac12$.
