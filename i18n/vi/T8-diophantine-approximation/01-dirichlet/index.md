---
title: "Định lý Dirichlet về xấp xỉ"
source: content/T8-diophantine-approximation/01-dirichlet/index.md
source_hash: "c72393d0"
translator: agent
reviewed_by: ""
---

Các phân số $\frac{58}{41}$ và $\frac{71}{41}$ nằm gần $\sqrt2$ và $\sqrt3$, và chúng có cùng mẫu số. Ta có thể làm tốt hơn với một mẫu số nhỏ hơn $1000$ không? @fig:dgeo-two-numbers vẽ các bội của $(\sqrt2, \sqrt3)$ sau khi bỏ phần nguyên. Một mẫu số chung tốt là một bội nằm gần một góc của hình vuông. Không có $q$ nào nhỏ hơn $1183$ đến gần hơn $41$.

::: figure fig:dgeo-two-numbers {fig=t8-dgeo-two-numbers width=0.62}
Các điểm $q(\sqrt2, \sqrt3)$ theo môđun $1$ với $q = 1, \dots, 300$. Các chấm lớn ứng với $q = 1, 3, 7, 22, 34, 41$. Mỗi chấm lớn gần một góc hơn mọi điểm trước nó, nếu khoảng cách là số lớn hơn trong hai sai số.
:::

Liên phân số của một số tìm ra mọi xấp xỉ tốt nhất của số đó. Với nhiều số thì không có quy tắc nào như vậy. Thay vào đó, các mẫu số cùng với sai số của chúng tạo thành một dàn, và một mẫu số tốt là một vectơ ngắn của dàn ấy. Định lý Minkowski cho biết phải có một vectơ ngắn đến mức nào. Định lý thứ hai của ông và dàn đối ngẫu so sánh các xấp xỉ của $n$ số với các giá trị nhỏ của một dạng tuyến tính. Thuật toán LLL tìm ra các vectơ.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh định lý Dirichlet cho một hệ dạng tuyến tính;
- dùng một chuẩn để chứng tỏ rằng có những số là xấp xỉ kém;
- tính các cực tiểu liên tiếp, và chứng minh định lý Minkowski thứ hai cho các ellipsoid;
- chuyển qua lại giữa một mẫu số chung và các giá trị nhỏ của một dạng tuyến tính;
- xác định các bội của một điểm đến gần những điểm nào theo môđun $1$;
- chạy thuật toán LLL, và dùng nó để tìm một mẫu số chung hoặc một hệ thức nguyên.

## Kiến thức cần có

Từ T2, bạn cần các dàn, đối thể tích của chúng và định lý Minkowski về vật lồi (Chương 5). Bạn cũng cần các phép nhúng và chuẩn của một trường số (Chương 1 và 2). Từ T1, bạn cần liên phân số (Chương 7). Từ N2, bạn cần định lý giá trị lớn nhất nhỏ nhất (Chương 2) và thể tích (Chương 11). Từ A1, bạn cần định thức và quá trình Gram-Schmidt. Một chứng minh dùng các cơ sở xếp chồng của A4. Phần cuối của @sec:dgeo-opening ấn định các chữ cái dùng trong cả quyển.
