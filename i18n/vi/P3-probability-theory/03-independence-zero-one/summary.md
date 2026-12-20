---
title: Tóm tắt
source: content/P3-probability-theory/03-independence-zero-one/summary.md
source_hash: "cf11b15c"
translator: agent
reviewed_by: ""
---

- Các σ-đại số $\mathcal{F}_i$ độc lập khi quy tắc tích đúng cho một biến cố lấy từ mỗi σ-đại số trong một số hữu hạn σ-đại số của họ (@def:indep-sigma-algebras). Các biến ngẫu nhiên độc lập khi các σ-đại số của chúng độc lập. Trên hai con xúc xắc, $\sigma(X)$ và $\sigma(Y)$ vượt qua cả $4096$ phép kiểm tra quy tắc tích.
- Chỉ cần kiểm tra quy tắc tích trên các π-hệ sinh ra các σ-đại số (@thm:indep-pi-system). Các nhóm rời nhau của các σ-đại số độc lập sinh ra các σ-đại số độc lập (@thm:indep-grouping), nên các hàm của những khối rời nhau trong một dãy độc lập là độc lập.
- Phân phối đồng thời của các biến độc lập là tích các phân phối của chúng (@prop:indep-product-law), và kỳ vọng của một tích bằng tích các kỳ vọng (@prop:indep-mean-product). Các dãy độc lập với các phân phối cho trước tồn tại, và định lý mở rộng Kolmogorov dựng một dãy từ các phân phối tương thích của các phần hữu hạn của nó.
- Tính độc lập đôi một yếu hơn tính độc lập. Từ $k$ bit cân đối, các tổng theo môđun $2$ cho $2^k - 1$ bit cân đối độc lập đôi một (@prop:indep-xor). Phương sai của các biến độc lập đôi một cộng được với nhau (@prop:indep-variance-pairwise), nên bất đẳng thức Chebyshev và luật yếu vẫn đúng. Các bit như vậy cần ít bit ngẫu nhiên hơn, và điều này khử ngẫu nhiên các thuật toán.
- Bổ đề Borel-Cantelli thứ hai đúng cho các biến cố độc lập đôi một, và tổng quát hơn khi $\operatorname{Var}(N_n) / m_n^2 \to 0$ (@thm:indep-borel-cantelli-pairwise). Các chuỗi $c \log_2 n$ mặt ngửa liên tiếp bắt đầu tại $n$ xảy ra vô hạn lần khi $c < 1$ và hữu hạn lần khi $c > 1$, và chuỗi liên tiếp dài nhất trong $n$ lần tung cân đối thỏa mãn $L_n / \log_2 n \to 1$ (@prop:indep-longest-run).
- σ-đại số đuôi chứa các biến cố không phụ thuộc vào bất kỳ số hữu hạn biến nào (@def:indep-tail). Luật 0-1 Kolmogorov nói rằng một biến cố đuôi của một dãy độc lập có xác suất $0$ hoặc $1$, vì nó độc lập với chính nó (@thm:indep-kolmogorov-01). Các biến đuôi là hằng số hầu chắc chắn, và với các hệ số độc lập cùng phân phối không bằng $0$ hầu chắc chắn, bán kính hội tụ của $\sum_n X_n z^n$ bằng $1$ hoặc $0$, tùy theo $\mathbb{E}[\log^+ \lvert X_1 \rvert]$ hữu hạn hay không.
- Một biến cố khả hoán không thay đổi dưới các hoán vị hữu hạn của dãy (@def:indep-exchangeable). Với các biến độc lập cùng phân phối, nó có xác suất $0$ hoặc $1$ theo luật 0-1 Hewitt-Savage (@thm:indep-hewitt-savage). Do đó một bước ngẫu nhiên trở về $0$ vô hạn lần với xác suất $0$ hoặc $1$, và $\limsup_n S_n$ là một hằng số.
- Một luật 0-1 biến câu hỏi “xác suất bằng bao nhiêu?” thành “nó bằng $0$ hay $1$?”. Với chuỗi ngẫu nhiên, mô hình thấm và số chuẩn tắc, một lập luận thứ hai quyết định là giá trị nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sigma(X_i : i \in I)$ | σ-đại số sinh bởi các biến $X_i$ | @sec:indep-generators |
| $Y_S$ | tính chẵn lẻ $\sum_{i \in S} B_i \bmod 2$ của các bit trong $S$ | @sec:indep-pairwise |
| $L_n$ | độ dài của chuỗi mặt ngửa liên tiếp dài nhất trong $n$ lần tung | @sec:indep-borel-cantelli |
| $\mathcal{T}$ | σ-đại số đuôi của một dãy | @sec:indep-tail |
| $\log^+ x$ | phần dương $\max(\log x, 0)$ | @sec:indep-tail |
