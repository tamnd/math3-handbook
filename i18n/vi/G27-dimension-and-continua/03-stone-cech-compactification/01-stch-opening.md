---
title: "Compact hóa lớn nhất"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/01-stch-opening.md
source_hash: "5755fced"
translator: agent
reviewed_by: ""
---

Một compact hóa thêm các điểm vào một không gian để làm cho nó compact. Các compact hóa khác nhau thêm những điểm khác nhau, và mỗi compact hóa cho phép một tập hàm bị chặn khác mở rộng lên nó.

## Ba compact hóa của khoảng mở

Khoảng mở $(0, 1)$ trù mật trong ba không gian compact của @fig:stch-opening. Với mỗi không gian, ta hỏi những hàm liên tục bị chặn $f \colon (0, 1) \to \mathbb{R}$ nào mở rộng được lên nó.

1. Đường tròn $S^1$, với $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$. Nó thêm một điểm, và nó là compact hóa một điểm (@thm:tcpt-one-point). Một hàm mở rộng được khi và chỉ khi các giới hạn của nó tại $0$ và tại $1$ tồn tại và bằng nhau.
2. Đoạn $[0, 1]$. Nó thêm hai điểm. Một hàm mở rộng được khi và chỉ khi các giới hạn của nó tại $0$ và tại $1$ tồn tại.
3. Bao đóng $S$ của đường cong $e(t) = (t, \sin(1/t))$ trong mặt phẳng. Nó thêm đoạn thẳng $\{ 0 \} \times [-1, 1]$ và điểm $(1, \sin 1)$. Hàm $\sin(1/t)$ không có giới hạn tại $0$, nhưng nó mở rộng được lên $S$, thành tọa độ thứ hai.

Đường cong $e$ là một phép nhúng, có ánh xạ ngược là tọa độ thứ nhất. Tọa độ thứ nhất ánh xạ $S$ lên $[0, 1]$, và $t \mapsto (\cos 2 \pi t, \sin 2 \pi t)$ ánh xạ $[0, 1]$ lên $S^1$; cả hai ánh xạ đều là ánh xạ đồng nhất trên $(0, 1)$. Không không gian nào trong danh sách giữ được mọi hàm bị chặn: hàm $\sin(1/(1 - t))$ không mở rộng được lên không gian nào trong số đó. Compact hóa Stone-Čech $\beta (0, 1)$ của G1 giữ được tất cả các hàm bị chặn (@def:tych-stone-cech).

## Hai compact hóa của tập các số tự nhiên

Không gian rời rạc $\mathbb{N}$ có compact hóa một điểm $\mathbb{N} \cup \{ \infty \}$. Một dãy bị chặn $(a_n)$ mở rộng được lên nó khi và chỉ khi dãy đó hội tụ.

G1 đã dựng $\beta \mathbb{N}$ như không gian các siêu lọc trên $\mathbb{N}$, và mỗi dãy bị chặn mở rộng được lên nó (@thm:tych-beta-n). Mở rộng của $a_n = (-1)^n$ bằng $1$ trên bao đóng $\hat{E}$ của tập $E$ các số chẵn, và bằng $-1$ trên bao đóng của tập các số lẻ. Hai bao đóng này rời nhau và vừa mở vừa đóng, và mỗi bao đóng chứa những siêu lọc tự do, nên điểm $\infty$ bị tách làm đôi.

G1 đã dựng $\beta X$ trong một khối lập phương, và cách dựng đó không cho ta hình dung nào về các điểm mới. Mục 3.3 dựng lại nó, và mỗi điểm mới là một họ cực đại gồm những tập không điểm. Chương này dùng tiên đề chọn ở mọi chỗ.

::: check chk:stch-opening
1. Chỉ ra rằng $f(t) = \sin(1/t)$ trên $(0, 1)$ không có mở rộng liên tục lên $[0, 1]$.
2. Tìm một hàm liên tục bị chặn trên $(0, 1)$ mở rộng được lên $[0, 1]$ nhưng không mở rộng được lên đường tròn.
3. Dãy $a_n = (-1)^n$ mở rộng được lên $\beta \mathbb{N}$. Vì sao nó không mở rộng được lên $\mathbb{N} \cup \{ \infty \}$?
:::
