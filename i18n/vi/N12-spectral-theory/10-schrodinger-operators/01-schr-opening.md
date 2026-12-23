---
title: "Các vạch của hiđrô"
source: content/N12-spectral-theory/10-schrodinger-operators/01-schr-opening.md
source_hash: "8b8496af"
translator: agent
reviewed_by: ""
---

Năm 1885, Balmer nhận thấy bốn vạch nhìn thấy được của hiđrô có các bước sóng $B n^2/(n^2 - 4)$ với $n = 3, 4, 5, 6$ và cùng một hằng số $B$ [@balmer1885]. Tần số của chúng tỉ lệ với
$$ \frac14 - \frac1{n^2} , \qquad n = 3, 4, 5, \ldots $$ {#eq:schr-balmer}
Cho $H = -\Delta - 1/|x|$ trên $L^2(\mathbb{R}^3)$. @sec:schr-hydrogen chứng minh rằng các trị riêng âm của nó là $E_n = -1/(4n^2)$. Khi đó
$$ E_n - E_2 = \frac14 \Big( \frac14 - \frac1{n^2} \Big) , $$
nên các hiệu của các trị riêng chính là các số của Balmer. Trong cơ học lượng tử, một trạng thái có năng lượng $E_n$ rơi xuống trạng thái có năng lượng $E_2$ và phát ra ánh sáng có tần số tỉ lệ với $E_n - E_2$.

Chương 9 đã chứng minh rằng $H$ có vô hạn trị riêng âm (@thm:mmax-coulomb-infinite), và Chương 8 chứng minh rằng $\sigma_{ess}(H) = [0, \infty)$ (@ex:essp-hydrogen). Chương này chứng minh rằng các số $-1/(4n^2)$ là tất cả các trị riêng âm, và bội của $E_n$ là $n^2$. Chứng minh đưa $H$ về các toán tử trên nửa đường thẳng bằng các hàm điều hòa cầu, rồi giải phương trình xuyên tâm bằng một chuỗi lũy thừa buộc phải dừng. Trước hết ta giải dao động tử, một bài toán đơn giản hơn, ở đó các toán tử cấp một làm hết công việc.

::: check chk:schr-opening
1. Chứng minh rằng các tần số @eq:schr-balmer tăng theo $n$ và dần tới $\frac14$.
2. Các vạch Lyman là các bước chuyển xuống $n = 1$. Những số nào thay cho $\frac14 - \frac1{n^2}$?
:::
