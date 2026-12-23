---
title: "Tóm tắt"
source: content/D3-graph-theory/07-list-coloring/summary.md
source_hash: "48f2db5a"
translator: agent
reviewed_by: ""
---


- Một phép gán danh sách $L$ cho mỗi đỉnh một tập màu, và một $L$-tô màu là một cách tô màu đúng lấy màu của mỗi đỉnh từ danh sách của đỉnh đó. Một đồ thị là $k$-chọn được nếu mọi cách gán các danh sách kích thước $k$ đều có một $L$-tô màu, và số chọn $\operatorname{ch}(G)$ là số $k$ nhỏ nhất như vậy. Nó thỏa mãn $\chi \le \operatorname{ch} \le \operatorname{col} \le \Delta + 1$.
- Khoảng cách giữa $\operatorname{ch}$ và $\chi$ không bị chặn: $K_{m,m}$ với $m = \binom{2k-1}{k}$ là đồ thị hai phía và không $k$-chọn được. $K_{3,3}$ không 2-chọn được.
- Erdős, Rubin và Taylor: một đồ thị liên thông là 2-chọn được khi và chỉ khi lõi của nó là $K_1$, một chu trình chẵn hoặc $\theta_{2,2,2m}$. Các chu trình chẵn và $K_{2,3}$ là 2-chọn được.
- Một đồ thị liên thông có một cách tô màu từ các danh sách kích thước $\deg(v)$ trừ khi nó là một cây Gallai. Với các đồ thị 2-liên thông, một cạnh có hai danh sách khác nhau cho thứ tự tham lam chỗ dư, và các danh sách bằng nhau quy về định lý Brooks.
- Định lý Thomassen: trong một gần tam giác phân có hai đỉnh ngoài kề nhau đã được tô màu trước, các danh sách kích thước 3 trên chu trình ngoài và kích thước 5 bên trong là đủ. Phép quy nạp tách theo một dây cung, hoặc loại bỏ một đỉnh ngoài và giữ lại hai màu của nó để dự phòng. Vì vậy mọi đồ thị phẳng đều 5-chọn được.
- Có những đồ thị phẳng không 4-chọn được (Voigt): các bản sao của một khối ghép buộc một cặp màu xấu trên một cạnh. Các đồ thị phẳng không có tam giác là 4-chọn được, và các đồ thị phẳng hai phía là 3-chọn được theo định lý Alon-Tarsi về định hướng.
- Một nhân của một đồ thị có hướng là một tập độc lập nhận một cung từ mọi đỉnh khác. Nếu một định hướng là hoàn hảo nhân, các danh sách dài hơn bậc ra là đủ.
- Định lý Galvin: các đồ thị hai phía có $\operatorname{ch}' = \Delta$. Các cặp ghép ổn định cho các nhân của một định hướng của đồ thị đường với các bậc ra nhiều nhất là $\Delta - 1$. Giả thuyết tô màu theo danh sách $\operatorname{ch}' = \chi'$ với mọi đa đồ thị còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | một phép gán danh sách | @sec:lcol-lists |
| $\operatorname{ch}(G)$ | số chọn của $G$ | @sec:lcol-lists |
| $\theta_{a,b,c}$ | hai đỉnh nối với nhau bởi ba đường đi rời nhau ở bên trong, có độ dài $a$, $b$, $c$ | @sec:lcol-two-choosable |
| $\operatorname{ch}'(G)$ | chỉ số sắc số danh sách của $G$ | @sec:lcol-galvin |
