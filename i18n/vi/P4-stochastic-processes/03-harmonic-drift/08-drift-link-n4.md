---
title: "Liên kết: hàm Lyapunov trong N4"
source: content/P4-stochastic-processes/03-harmonic-drift/08-drift-link-n4.md
source_hash: "fcdb8b32"
translator: agent
reviewed_by: ""
---

Mục này so sánh các điều kiện độ trôi với lý thuyết ổn định của N4. Không phần nào về sau phụ thuộc vào nó.

## Các hàm giảm dọc theo một quỹ đạo {#sec:drift-lyapunov-link link=N4}

N4 nghiên cứu các nghiệm của một phương trình vi phân $\mathbf{x}' = \mathbf{f}(\mathbf{x})$ gần một điểm cân bằng $\mathbf{p}$. Một [[lyapunov-function|hàm Lyapunov]] $V$ dương trừ tại $\mathbf{p}$, và đạo hàm của nó dọc theo các nghiệm, $\dot V(\mathbf{x}) = \nabla V(\mathbf{x}) \cdot \mathbf{f}(\mathbf{x})$, không vượt quá $0$ (@def:lyap-function). Khi đó $\mathbf{p}$ ổn định (@thm:lyap-stability). Nếu $\dot V < 0$ tại các điểm khác $\mathbf{p}$ thì các nghiệm gần $\mathbf{p}$ tiến đến $\mathbf{p}$ (@thm:lyap-asymptotic). Điểm mấu chốt của phương pháp là $\dot V$ chỉ cần đến $\mathbf{f}$, không cần đến các nghiệm. Cũng vậy, độ trôi $PV - V$ chỉ cần đến ma trận $P$, không cần đến phân phối dừng. Tên thứ hai của tiêu chuẩn ở Mục 3.6 ghi lại điều này.

Một xích tất định cho thấy hai ý tưởng này là một. Cho $T : S \to S$ là một ánh xạ, và đặt $P(x, T(x)) = 1$. Quỹ đạo của xích từ $x$ là quỹ đạo $x, T(x), T(T(x)), \ldots$ của ánh xạ, và độ trôi của $V$ tại $x$ là $V(T(x)) - V(x)$. Đây là thay đổi của $V$ trong một bước, cũng như $\dot V$ là thay đổi trong một đơn vị thời gian dọc theo một nghiệm. Nếu thay đổi này không vượt quá $-\varepsilon$ ngoài $F$ thì quỹ đạo nằm trong $F$ sau nhiều nhất $V(x)/\varepsilon$ bước, vì $V$ không thể xuống dưới $0$. @thm:drift-foster nói điều tương tự cho thời gian trung bình của một quỹ đạo ngẫu nhiên.

Tính ngẫu nhiên thay đổi ba điều.

- Với một nghiệm, $V$ giảm tại mọi thời điểm. Với một xích, hàm này chỉ giảm theo trung bình, và một bước riêng lẻ có thể đi lên rất xa. Trong @fig:drift-opening (a), hàng chờ nhảy lên hết lần này đến lần khác, dù độ trôi của nó là $-0.2$. Vì vậy lập luận theo từng quỹ đạo của N4 không dùng được, và sự hội tụ của các martingale trên thế chỗ cho nó.
- Xích không dừng lại tại một điểm. Một tập hữu hạn $F$ thay cho điểm cân bằng, và điều kiện độ trôi không nói gì bên trong $F$ ngoài việc $PV$ hữu hạn. Thay cho một điểm giới hạn, ta có một phân phối giới hạn, tức là phân phối dừng $\pi$.
- Độ lớn của độ trôi là quan trọng. Với một nghiệm trong một tập compact, $\dot V < 0$ là đủ để có hội tụ. Với một xích, độ trôi $0$ vẫn cho tính hồi quy. Tuy vậy, để thời gian quay lại trung bình hữu hạn, ta cần một độ trôi dưới một hằng số $-\varepsilon$ với một cách chọn $V$ nào đó. Hàng đợi với $\rho = 1$ tách hai trường hợp này.

Với một ánh xạ tất định $T$ mà mọi quỹ đạo của nó đều đến $F$, gọi $V(x)$ là số bước từ $x$ đến $F$. Ngoài $F$, hàm này giảm đúng $1$ sau mỗi bước. Trong @prop:drift-foster-converse, trung bình $\mathbb{E}_x[\tau_F]$ đóng vai trò này: ngoài $F$, nó giảm đúng $1$ theo trung bình.

| | Phương trình vi phân (N4) | Xích trên một tập đếm được |
| --- | --- | --- |
| thay đổi của $V$ | $\dot V = \nabla V \cdot \mathbf{f}$ | độ trôi $PV - V$ |
| đích | điểm cân bằng $\mathbf{p}$ | một tập hữu hạn $F$ |
| thay đổi không vượt quá $0$ | $\mathbf{p}$ ổn định | hồi quy, nếu $V$ tiến ra vô cùng |
| giảm ngặt | các nghiệm gần $\mathbf{p}$ tiến đến $\mathbf{p}$ | hồi quy dương, với độ trôi không vượt quá $-\varepsilon$ |
| tốc độ | từ một cận như $\dot V \le -cV$ | từ một cận như $PV \le \lambda V$ |
