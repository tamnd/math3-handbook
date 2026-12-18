---
title: "Liên kết: xác suất cũng cần điều đó"
source: content/N6-measure/01-riemann-not-enough/08-riem-link-p1.md
source_hash: "e81d2e7e"
translator: agent
reviewed_by: ""
---

Mục này so sánh chương với Chương 1 của P1 và liệt kê các kết quả của P1 mà tập này chứng minh. Các chương sau không phụ thuộc vào nó.

## Xác suất cũng cần điều đó {#sec:riem-probability link=P1}

P1 đã gặp trở ngại của @sec:riem-vitali dưới dạng một con quay công bằng trên $[0, 1)$. @sec:ps-vitali chứng minh bằng một [[vitali-set|tập Vitali]] (@def:ps-vitali-set) rằng không có xác suất nào trên mọi tập con của $[0, 1)$ có các tính chất đó (@thm:no-uniform-all-subsets). Chứng minh ấy chính là chứng minh của @thm:riem-vitali trên đường tròn của @fig:riem-vitali-circle, với tổng khối lượng $1$ thay cho các cận $1$ và $3$.

P1 đã rút ra cùng kết luận như @sec:riem-plan: [[uniform-probability|xác suất đều]] chỉ được định nghĩa trên các tập Borel, và @thm:uniform-interval-exists khẳng định rằng nó tồn tại ở đó và duy nhất. P1 đã thừa nhận nó và một số kết quả khác; mỗi kết quả được chứng minh trong một mục Liên kết của chương có đủ công cụ.

1. Chương 3 chứng minh @thm:uniform-interval-exists: độ đo Lebesgue trên các tập Borel của $[0, 1]$ là xác suất đều.
2. Chương 2 chứng minh rằng một hàm phân phối xác định một xác suất trên $\mathbb{R}$ (@thm:rv-uniqueness) và một hàm phân phối đồng thời xác định luật đồng thời (@thm:jd-joint-cdf-determines), cùng khẳng định về việc gộp nhóm của P1, Chương 7.
3. Chương 7 dựng phép tung đồng xu vô hạn lần (@thm:cp-coin-tossing) và các dãy độc lập với các luật cho trước bất kỳ, và chứng minh công thức đuôi $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$, chính là công thức bánh nhiều tầng của @eq:riem-layer-cake cho một xác suất.
4. Chương 5 và 6 chứng minh @thm:exp-general-agrees và định lý hội tụ đơn điệu cho kỳ vọng.
5. Chương 9 chứng minh @thm:conditional-expectation-exists bằng định lý Radon và Nikodym.
6. Chương 7 và 8 chứng minh luật mạnh số lớn (@thm:strong-law).

Một xác suất là một độ đo có tổng khối lượng $1$, nên các mục Liên kết chỉ cần dịch: một biến cố là một tập đo được, một biến ngẫu nhiên là một hàm đo được, một kỳ vọng là một tích phân.

::: check chk:riem-probability
1. Vì sao chứng minh cho đường tròn chỉ cần cận $1$, trong khi chứng minh của @thm:riem-vitali trên đường thẳng cần cả $1$ và $3$?
2. Viết công thức đuôi cho một biến ngẫu nhiên $X$ nhận các giá trị $1$, $2$ và $3$ với xác suất $\frac13$ mỗi giá trị, và kiểm tra nó.
:::
