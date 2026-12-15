---
title: Biến ngẫu nhiên và phân phối
source: content/P1-probability/03-random-variables/index.md
source_hash: "d01b51bc"
translator: agent
reviewed_by: ""
---

Tung một đồng xu ba lần. Không gian mẫu có tám kết cục, từ TTT đến HHH, và mỗi kết cục có xác suất $\frac18$. Thường thì bạn không quan tâm kết cục nào trong tám kết cục đã xảy ra. Bạn quan tâm đến một con số, chẳng hạn số lần ra mặt ngửa. Con số này phụ thuộc vào kết cục: HHT cho 2 và TTT cho 0. Vậy nó là một hàm trên không gian mẫu, nhận giá trị trong $\mathbb{R}$. @fig:rv-map vẽ hàm này thành các mũi tên đi từ các kết cục đến các điểm 0, 1, 2 và 3 trên trục số.

::: figure fig:rv-map {fig=p1-random-variable-map width=0.8}
Ba lần tung một đồng xu và số lần ra mặt ngửa $X$. Mỗi kết cục ở bên trái đi đến số lần ra mặt ngửa của nó trên trục số. Tập $B = [2, \infty)$ trên trục số quay ngược về thành biến cố $X^{-1}(B)$ “ít nhất hai lần ra mặt ngửa”, gồm bốn kết cục và có xác suất $\frac12$.
:::

Một hàm từ các kết cục vào các số là một biến ngẫu nhiên, và từ chương này trở đi nó là đối tượng chính của xác suất. Câu hỏi “khả năng để $X$ ít nhất bằng 2 là bao nhiêu?” trở thành một câu hỏi về một tập kết cục: tập các $\omega$ với $X(\omega) \ge 2$. Trong @fig:rv-map, tập này được tô đậm. Nó là nghịch ảnh của $[2, \infty)$ qua $X$, và xác suất của nó là $\frac48 = \frac12$.

Trong một mô hình hữu hạn, mọi tập kết cục đều là biến cố, nên cách làm này luôn dùng được. Trong các mô hình có vô hạn kết cục của Chương 1, không phải tập nào cũng là biến cố. Vì vậy một biến ngẫu nhiên phải là một hàm có các nghịch ảnh là biến cố. Điều kiện này là tính đo được, và @sec:rv-random-variables giải thích nó cẩn thận. Sau đó, các kết cục lùi vào hậu trường. Các số $\mathbb{P}(X \in B)$ tạo thành một xác suất trên trục số, gọi là phân phối của $X$, và một hàm một biến, $F_X(x) = \mathbb{P}(X \le x)$, chứa toàn bộ phân phối đó.

Phần lớn các biến ngẫu nhiên của giáo trình này hoặc rời rạc, được mô tả bằng một danh sách các xác suất, hoặc có mật độ, được mô tả bằng một tích phân. Cuối chương, hàm phân vị biến một số ngẫu nhiên đều thành một biến ngẫu nhiên có phân phối cho trước bất kỳ, và một chương trình Go ngắn kiểm tra điều đó.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích vì sao một biến ngẫu nhiên phải là một hàm đo được, và kiểm tra tính đo được bằng các nửa đường thẳng;
- tìm phân phối của một biến ngẫu nhiên và phân biệt nó với chính biến ngẫu nhiên đó;
- phát biểu và chứng minh các tính chất của hàm phân phối, và tính xác suất của các khoảng từ hàm đó;
- làm việc với hàm khối xác suất và với mật độ, và nhận biết một biến ngẫu nhiên có hàm nào trong hai hàm đó, hay không có hàm nào;
- tìm hàm phân phối và mật độ của một hàm của biến ngẫu nhiên;
- tính phân vị và trung vị, và mô phỏng một biến ngẫu nhiên từ một số ngẫu nhiên đều.

## Kiến thức cần có

Bạn cần Chương 1: không gian xác suất, σ-đại số $\mathcal{B}(\mathbb{R})$ các tập Borel, tính liên tục của xác suất và xác suất đều trên một khoảng. Chương 2 cho các biến cố độc lập mà một số ví dụ và bài tập dùng đến. Từ N1, bạn cần chuỗi số hạng không âm (Chương 4), đạo hàm (Chương 7) và tích phân Riemann (Chương 10). Bạn cũng cần định lý cơ bản của giải tích (Chương 11), phép đổi biến và tích phân suy rộng trên nửa đường thẳng (Chương 12). Từ F1, bạn cần ảnh và nghịch ảnh của một tập qua một hàm.
