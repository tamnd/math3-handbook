---
title: "Tóm tắt"
source: content/S17-functions-and-graphs/06-inverse/summary.md
source_hash: "8630f28d"
translator: agent
reviewed_by: ""
---

1. Một hàm số $f$ là đơn ánh khi các đầu vào khác nhau cho các đầu ra khác nhau: $f(x_1) = f(x_2)$ cho $x_1 = x_2$.
2. Phép thử đường thẳng nằm ngang: $f$ là đơn ánh khi và chỉ khi mọi đường thẳng nằm ngang cắt đồ thị của nó nhiều nhất một lần.
3. Một hàm số đồng biến trên tập xác định của nó, hoặc nghịch biến trên tập xác định của nó, là đơn ánh. Điều ngược lại sai: $\frac1x$ là đơn ánh, nhưng không đồng biến cũng không nghịch biến trên toàn bộ tập xác định của nó.
4. Cho $f$ là đơn ánh có tập xác định $A$ và tập giá trị $B$. Hàm số ngược $f^{-1}$ có tập xác định $B$, và $f^{-1}(y)$ là số $x$ duy nhất thuộc $A$ sao cho $f(x) = y$.
5. Các quy tắc triệt tiêu: $f^{-1}(f(x)) = x$ với $x$ thuộc $A$, và $f(f^{-1}(y)) = y$ với $y$ thuộc $B$. Một hàm số $g$ thỏa mãn cả hai quy tắc là $f^{-1}$.
6. Để tìm $f^{-1}$, hãy giải $y = f(x)$ theo $x$. Các giá trị của $y$ để phương trình này có nghiệm tạo thành tập giá trị của $f$, tức là tập xác định của $f^{-1}$.
7. Kí hiệu $f^{-1}(x)$ không phải là $\frac{1}{f(x)}$.
8. Điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $(b, a)$ nằm trên đồ thị của $f^{-1}$. Vậy đồ thị của $f^{-1}$ là ảnh đối xứng của đồ thị của $f$ qua đường thẳng $y = x$.
9. Hàm số ngược của một hàm số đồng biến là hàm số đồng biến. Với một hàm số đồng biến $f$, đồ thị của $f$ và $f^{-1}$ chỉ cắt nhau trên đường thẳng $y = x$, tại nơi $f(a) = a$.
10. Một hàm số không là đơn ánh có hàm số ngược sau khi thu hẹp tập xác định của nó. Căn bậc hai là hàm số ngược của $x^2$ trên $[0, \infty)$.
11. Thu hẹp của $a(x - p)^2 + q$ với $a > 0$ trên $[p, \infty)$ có hàm số ngược $p + \sqrt{\frac{x - q}{a}}$ trên $[q, \infty)$.
12. $(f^{-1})^{-1} = f$, và $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$: hãy làm ngược lại cỗ máy cuối cùng trước tiên, như với tất và giày.
13. Nếu $g(x) = f(x - h) + k$, thì $g^{-1}(x) = f^{-1}(x - k) + h$.
14. Một hàm số có $f(f(x)) = x$ với mọi $x$ là hàm số ngược của chính nó. Đồ thị của nó đối xứng qua đường thẳng $y = x$.
