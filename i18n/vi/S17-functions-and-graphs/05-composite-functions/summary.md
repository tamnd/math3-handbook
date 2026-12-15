---
title: "Tóm tắt"
source: content/S17-functions-and-graphs/05-composite-functions/summary.md
source_hash: "717ba193"
translator: agent
reviewed_by: ""
---

1. Hàm hợp $g \circ f$ có quy tắc $(g \circ f)(x) = g(f(x))$. Hàm số bên trong $f$ tác động trước. Tập xác định chứa các $x$ thuộc tập xác định của $f$ mà $f(x)$ thuộc tập xác định của $g$.
2. Để lấy hàm hợp từ bảng, mũi tên hay đồ thị, hãy đi theo $f$ trước rồi theo $g$, với từng đầu vào một.
3. Các phép biến đổi đầu ra đặt một cỗ máy sau $f$: $f(x) + k = (s_k \circ f)(x)$. Các phép biến đổi đầu vào đặt một cỗ máy trước $f$: $f(x - h) = (f \circ s_{-h})(x)$.
4. Nói chung $g \circ f \ne f \circ g$. Các hàm số bậc nhất $ax + b$ và $cx + d$ giao hoán với nhau khi và chỉ khi $b(c - 1) = d(a - 1)$.
5. Tính chất kết hợp: $h \circ (g \circ f) = (h \circ g) \circ f$. Hàm số đồng nhất $\mathrm{id}(x) = x$ thỏa mãn $f \circ \mathrm{id} = \mathrm{id} \circ f = f$.
6. Hãy tìm tập xác định của $g \circ f$ trước khi rút gọn công thức. Chẳng hạn, $(\sqrt x)^2 = x$ chỉ với $x \ge 0$, còn $\sqrt{x^2} = |x|$ với mọi $x$.
7. Tập giá trị của $g \circ f$ gồm các giá trị của $g$ trên các đầu ra của $f$. Đỉnh của hàm số bên ngoài chỉ được tính khi hàm số bên trong đạt tới nó.
8. Để tách một hàm số, hãy hỏi phép toán nào đến cuối cùng. Mọi phép biến đổi kết hợp $a f(b(x - h)) + k$ đều là $A \circ f \circ B$ với $A$ và $B$ bậc nhất.
9. Để giải $g(f(x)) = c$, trước hết giải $g(u) = c$, rồi giải $f(x) = u$ với mỗi $u$ nằm trong tập giá trị của $f$.
10. Các phép lặp là $f^1 = f$ và $f^{n + 1} = f \circ f^n$. Phép lặp $f^2(x) = f(f(x))$ không phải là bình phương $\big(f(x)\big)^2$.
11. Một điểm bất động thỏa mãn $f(p) = p$. Các điểm bất động nằm ở nơi đồ thị của $f$ cắt đường thẳng $y = x$.
12. Với $f(x) = ax + b$ và $a \ne 1$, điểm bất động là $p = \frac{b}{1 - a}$ và $f^n(x) - p = a^n (x - p)$. Với $|a| < 1$, các giá trị lặp tiến gần tới $p$; với $|a| > 1$, chúng đi ra xa.
13. Một sơ đồ mạng nhện cho thấy các giá trị lặp: đi theo chiều dọc tới đồ thị của $f$, rồi theo chiều ngang tới đường thẳng $y = x$, và lặp lại.
