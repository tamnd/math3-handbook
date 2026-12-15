---
title: Phân phối đồng thời
source: content/P1-probability/07-joint-distributions/index.md
source_hash: "8c854e0b"
translator: agent
reviewed_by: ""
---

Năm 1889, Joseph Bertrand đặt ra một câu hỏi đơn giản [@bertrand1889]. Vẽ ngẫu nhiên một dây cung của một đường tròn. Xác suất để dây cung dài hơn cạnh của tam giác đều nội tiếp đường tròn là bao nhiêu? Ông đưa ra ba câu trả lời, $\frac13$, $\frac12$ và $\frac14$, và mỗi câu trả lời đều có một chứng minh đúng. @fig:jd-bertrand-chords cho thấy ba cách vẽ dây cung.

::: figure fig:jd-bertrand-chords {fig=p1-bertrand-chords width=1}
Ba cách vẽ một dây cung ngẫu nhiên của đường tròn đơn vị, mỗi cách 40 dây cung. Một dây cung được tô đậm khi nó dài hơn cạnh $\sqrt3$ của tam giác nội tiếp. (a) Hai đầu mút, mỗi đầu mút có phân phối đều trên đường tròn: tỉ lệ dây cung dài là $\frac13$. (b) Một hướng có phân phối đều và một khoảng cách đến tâm có phân phối đều trên $[0, 1]$: tỉ lệ là $\frac12$. (c) Một trung điểm có phân phối đều trong hình tròn: tỉ lệ là $\frac14$.
:::

Không có lỗi nào trong các chứng minh. Cụm từ “ngẫu nhiên” không mô tả một phép thử duy nhất. Mỗi phương pháp trong hình lấy hai số ngẫu nhiên: hai góc, hoặc một góc và một khoảng cách, hoặc hai tọa độ của một điểm. Câu trả lời phụ thuộc vào cách hai số này được phân phối cùng nhau, và ba phương pháp dùng ba phân phối đồng thời khác nhau. Để nói về một dây cung ngẫu nhiên, ta phải nói rõ ta muốn nói đến phân phối đồng thời nào.

Chương này nghiên cứu nhiều biến ngẫu nhiên cùng lúc. Một cặp $(X, Y)$ có một phân phối đồng thời, cho bởi một hàm khối xác suất đồng thời hoặc một mật độ đồng thời, và từ đó ta lấy lại được phân phối của $X$ và của $Y$, tức là các phân phối biên. Với các biến độc lập, phân phối của $X + Y$ là một tích chập và các phương sai cộng lại với nhau. Hiệp phương sai và hệ số tương quan đo mức độ hai biến cùng biến thiên. Cuối chương, ta đổi biến trong mặt phẳng, điều này giải quyết các câu trả lời của Bertrand, và ta gặp phân phối chuẩn hai chiều.

## Mục tiêu

Học xong chương này, bạn có thể:

- mô tả một cặp biến ngẫu nhiên bằng một hàm phân phối đồng thời, hàm khối xác suất đồng thời hoặc mật độ đồng thời, tìm các phân phối biên, và kiểm tra tính độc lập;
- tính phân phối của tổng các biến độc lập như một tích chập, và chứng minh rằng tổng của các biến Poisson độc lập có phân phối Poisson;
- tính hiệp phương sai và hệ số tương quan, và dùng chúng để tìm phương sai của một tổng;
- đổi biến trong mặt phẳng, giải thích nghịch lý Bertrand và kiểm tra ba câu trả lời của nó bằng mô phỏng;
- làm việc với phân phối chuẩn hai chiều: mật độ, các phân phối biên và các đường mức của nó.

## Kiến thức cần có

Bạn cần tính liên tục của xác suất (@thm:continuity-of-probability), các biến cố độc lập toàn phần (@def:mutually-independent), các biến ngẫu nhiên cùng với hàm phân phối, hàm khối xác suất và mật độ của chúng (@def:random-variable, @def:distribution-function, @def:pmf, @def:density), và kỳ vọng cùng các quy tắc của nó (@def:expectation-general, @thm:linearity-expectation, @thm:lotus, @def:variance). Chương 5 và Chương 6 cho các phân phối có tên. Tích phân bội hai trên các miền đơn giản lấy từ N2, Chương 10, và mỗi lần dùng ta sẽ nói rõ ta dùng gì.
