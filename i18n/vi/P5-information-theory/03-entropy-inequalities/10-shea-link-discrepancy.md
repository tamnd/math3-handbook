---
title: "Các phép tô màu một phần trong D4"
source: content/P5-information-theory/03-entropy-inequalities/10-shea-link-discrepancy.md
source_hash: "b98a3204"
translator: agent
reviewed_by: ""
---

## Các phép tô màu một phần nhờ entropy {#sec:shea-link-partial-coloring link=D4}

D4 tô các phần tử $1, \ldots, n$ bằng $+1$ và $-1$ sao cho trong mỗi tập của một họ gồm nhiều tập, hai dấu xuất hiện với số lần gần bằng nhau. Một bước quan trọng cho một [[partial-coloring|phép tô màu một phần]]: ít nhất một tỉ lệ cố định các phần tử có dấu, còn các phần tử khác nhận số 0. Bước này lấy hai phép tô màu có các tổng gần bằng nhau trên mọi tập, và nửa hiệu của chúng là một phép tô màu một phần. Vì vậy D4 cần nhiều phép tô màu có các tổng nằm trong cùng những hộp nhỏ. Trong D4, @prop:dsc-box-count tìm ra các phép tô màu này bằng các trọng số và một phép đếm.

Entropy cho cùng một phép đếm. Cho $\chi$ là một phép tô màu ngẫu nhiên có phân phối đều, nên $H(\chi) = n$. Gọi $B_j$ là số hiệu của hộp chứa tổng trên tập thứ $j$, và đặt $B = (B_1, \ldots, B_m)$. Danh sách $B$ là một hàm của $\chi$, nên $n = H(B) + H(\chi \mid B)$. Tính cộng tính dưới cho $H(B) \le H(B_1) + \cdots + H(B_m)$. Giả sử tổng ở vế phải không vượt quá $c n$ với một số $c < 1$. Khi đó $H(\chi \mid B) \ge (1 - c) n$. Đây là một trung bình trên các giá trị $b$ của $B$. Vậy có một giá trị $b$ với $H(\chi \mid B = b) \ge (1 - c) n$, và theo @thm:entr-bounds có ít nhất $2^{(1 - c) n}$ phép tô màu có danh sách $b$.

Ở đây cả các tập lẫn các hộp đều không cần một tính độc lập nào, vì tính cộng tính dưới đúng với mọi biến. Việc còn lại là chặn entropy của một số hiệu hộp $B_j$. Một tập có $s$ phần tử có tổng cỡ $\sqrt s$, và các hộp rộng hơn $\sqrt s$ nhiều, trong đó một hộp có tâm tại 0, làm cho $H(B_j)$ nhỏ. D4 còn cần hai phép tô màu trong số này khác nhau ở nhiều chỗ, và chứng minh điều đó từ việc có rất nhiều phép tô màu như vậy.
