---
title: Tóm tắt
source: content/P3-probability-theory/01-measure-foundations/summary.md
source_hash: "7ea9661d"
translator: agent
reviewed_by: ""
---

- Vô hạn lần tung một đồng xu cân đối có ba mô hình: tích các đồng xu trên $\{0, 1\}^{\mathbb{N}}$, các chữ số nhị phân của một điểm có phân phối đều trong $[0, 1)$, và một chương trình với hạt giống cố định. Ba mô hình cho cùng các xác suất với cùng các biến cố (@prop:pspace-three-models).
- Một không gian xác suất có thể được đầy đủ hóa bằng cách thêm các tập con của các biến cố không đáng kể (@prop:pspace-complete). Hai độ đo xác suất bằng nhau trên một π-hệ thì bằng nhau trên σ-đại số mà hệ đó sinh ra, nên một phân phối trên $\mathbb{R}$ được xác định bởi các giá trị của nó trên các nửa đường thẳng (@thm:pspace-law-unique).
- Một phần tử ngẫu nhiên của $(E, \mathcal{E})$ là một ánh xạ đo được (@def:pspace-random-element). Chỉ cần kiểm tra nghịch ảnh của một họ sinh (@prop:pspace-measurable-generator). Các vectơ, dãy và hàm liên tục ngẫu nhiên đều là phần tử ngẫu nhiên.
- Phân phối của $X$ là độ đo ảnh $\mu_X = \mathbb{P} \circ X^{-1}$ (@def:pspace-law). Hai phần tử ngẫu nhiên có cùng phân phối thì bằng nhau theo phân phối, kể cả khi chúng nằm trên các không gian khác nhau.
- σ-đại số $\sigma(X) = \{ X^{-1}(B) \}$ chứa các biến cố mà $X$ quyết định (@def:pspace-generated). Với một biến nhận đếm được giá trị, các biến cố của nó là các hợp của các tập mức.
- Bổ đề Doob-Dynkin: $Y$ là $\sigma(X)$-đo được khi và chỉ khi $Y = g(X)$ với một hàm đo được $g$ (@thm:pspace-doob-dynkin). Chứng minh đi từ hàm chỉ thị đến biến đơn giản rồi đến giới hạn.
- Cho một phân phối trên $\mathbb{R}$ cũng như cho một hàm phân phối. Các bước nhảy của hàm này là các nguyên tử, và chỉ có đếm được nguyên tử.
- Phân phối Cantor của $\sum_j 2 b_j 3^{-j}$ không có nguyên tử và tập trung trên tập Cantor, một tập có độ dài $0$. Hàm phân phối của nó là hàm Cantor, trung bình của nó là $1/2$, và phương sai của nó là $1/8$ (@prop:pspace-cantor-law). Đó là một phân phối liên tục kỳ dị (@def:pspace-singular-law).
- Mỗi phân phối trên $\mathbb{R}$ là tổng của một phần rời rạc, một phần liên tục tuyệt đối và một phần liên tục kỳ dị, và các phần này là duy nhất (@thm:pspace-lebesgue-decomposition-law).
- Phép biến đổi phân vị $F^{-1}(U)$ lấy mẫu một phân phối bất kỳ từ một biến đều $U$ (@alg:pspace-quantile). Các chữ số nhị phân của một số đều, được chia cho vô hạn người chơi, cho một dãy các biến độc lập với các phân phối cho trước bất kỳ (@prop:pspace-quantile-sample).
- P3 chứng minh trong trường hợp tổng quát các định lý giới hạn mà P1 đã chứng minh với các điều kiện bổ sung. Các phép tính vẫn như cũ, và nền tảng bên dưới chúng là lý thuyết độ đo của N6.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(\Omega, \mathcal{F}, \mathbb{P})$ | một không gian xác suất | @sec:pspace-recall |
| $(E, \mathcal{E})$ | một không gian đo được, nơi một phần tử ngẫu nhiên nhận giá trị | @sec:pspace-laws |
| $\mu_X$ | phân phối của $X$, tức là xác suất $B \mapsto \mathbb{P}(X \in B)$ | @sec:pspace-laws |
| $\sigma(X)$ | σ-đại số sinh bởi một phần tử ngẫu nhiên $X$ | @sec:pspace-generated |
| $F^{-1}(u)$ | hàm phân vị, tức là $x$ nhỏ nhất với $F(x) \ge u$ | @sec:pspace-quantile |
| $\lambda$ | độ đo Lebesgue trên $[0, 1)$ | @sec:pspace-three-models |
