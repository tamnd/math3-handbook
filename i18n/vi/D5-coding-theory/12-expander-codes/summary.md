---
title: "Tóm tắt"
source: content/D5-coding-theory/12-expander-codes/summary.md
source_hash: "7249f828"
translator: agent
reviewed_by: ""
---

- Đồ thị Tanner của một ma trận cỡ $m \times n$ nối vị trí $i$ với phép kiểm tra $j$ khi phần tử tương ứng khác 0. Mã có tốc độ ít nhất là $1 - m/n$, và ít nhất là $1 - c/d$ với một đồ thị $(c, d)$-chính quy.
- Trong một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$, mọi tập khác rỗng $S$ gồm nhiều nhất $\gamma n$ vị trí có nhiều hơn $\alpha c|S|$ láng giềng.
- Với $\alpha \ge 1/2$, một tập như vậy có một láng giềng duy nhất. Vì vậy các từ mã khác không có trọng số lớn hơn $\gamma n$.
- Các đồ thị ngẫu nhiên với $c$ cạnh tại mỗi vị trí là đồ thị giãn nở với xác suất cao, với một $\gamma > 0$ nào đó, nếu $\alpha < 1 - 1/c$.
- Với $\alpha \ge 3/4$, thuật toán lật bit sửa được mọi mẫu gồm nhiều nhất $\gamma n/2$ lỗi. Với một hàng đợi, nó cần $O(n)$ phép toán.
- Trong một đồ thị $d$-chính quy, số cạnh giữa $S$ và $T$ sai khác $d|S||T|/N$ nhiều nhất là $\lambda \sqrt{|S||T|}$.
- Một mã trên các cạnh, với một mã trong tại mỗi đỉnh, có tốc độ ít nhất là $2r_0 - 1$ và khoảng cách tương đối ít nhất là $\delta_0(\delta_0 - \lambda/d)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(G)$ | mã nhị phân của đồ thị Tanner $G$ | @sec:expc-opening |
| $c$, $d$ | bậc của các vị trí, và bậc của các phép kiểm tra hoặc một cận của nó | @sec:expc-ldpc |
| $G_{1000}$ | đồ thị $(5, 10)$-chính quy ngẫu nhiên với 1000 vị trí và hạt giống 1 | @sec:expc-ldpc |
| $N(S)$ | tập các phép kiểm tra được nối với ít nhất một vị trí của $S$ | @sec:expc-expanders |
| $\gamma$, $\alpha$ | kích thước của các tập nhỏ, tính theo tỉ lệ của $n$, và độ giãn nở của chúng | @sec:expc-expanders |
| $u$, $v$ | số phép kiểm tra không thỏa và số vị trí sai | @sec:expc-flipping |
| $\lambda$ | độ lớn lớn nhất của một trị riêng khác trị riêng đầu tiên $d$ | @sec:expc-spectral |
| $e(S, T)$ | số cặp $(s, t) \in S \times T$ được nối bởi một cạnh | @sec:expc-spectral |
| $r_0$, $\delta_0$ | tốc độ và khoảng cách tương đối của mã trong | @sec:expc-spectral |
