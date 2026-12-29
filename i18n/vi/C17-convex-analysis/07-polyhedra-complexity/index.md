---
title: "Tập đa diện và độ phức tạp của quy hoạch tuyến tính"
source: content/C17-convex-analysis/07-polyhedra-complexity/index.md
source_hash: "36be1235"
translator: agent
reviewed_by: ""
---

Một [[linear-program|quy hoạch tuyến tính]] với $m$ bất đẳng thức và $n$ ẩn có tập chấp nhận được là một tập đa diện. [[simplex-method|Phương pháp đơn hình]] đi dọc theo các cạnh của tập này (@fig:lpcx-cube), và với quy tắc Dantzig nó đi qua cả $2^n$ đỉnh của khối lập phương Klee-Minty. Chương này đặt hai câu hỏi về bức tranh đó. Có thể giải một quy hoạch tuyến tính trong thời gian đa thức theo cỡ của dữ liệu không? Một hành trình giữa hai đỉnh cần bao nhiêu cạnh? Câu trả lời cho câu hỏi thứ nhất là có: phương pháp ellipsoid của Khachiyan làm được điều đó. Với câu hỏi thứ hai, ta chứng minh cận $(n - d)^{\log_2 d}$ của Kalai, Kleitman và Todd. Ta cũng dựng đa diện lồi của Santos, đa diện này vượt quá cận $n - d$ mà Hirsch đề xuất năm 1957.

::: figure fig:lpcx-cube {fig=c17-lpcx-cube width=0.55}
Khối lập phương $[0, 1]^3$ với $6$ mặt tối đa. Hành trình nét đậm $0, e_1, e_1 + e_2, \mathbf{1}$ có $3$ cạnh, và không có hành trình nào ngắn hơn từ $0$ đến $\mathbf{1}$, vì mỗi cạnh chỉ đổi một tọa độ.
:::

Các công cụ là các mặt của một tập đa diện, bổ đề Farkas dạng afin, chặn sai số Hoffman, và các cận cho độ lớn của các số trong một đỉnh. Các chương trình nằm trong `examples/C17/polyhedra/`. Chúng tính các đỉnh, các cạnh và các khoảng cách bằng số nguyên chính xác.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả các mặt của một tập đa diện bằng các bất đẳng thức chặt của nó, và tìm một cặp nghiệm tối ưu bù chặt;
- chặn khoảng cách tới một tập đa diện bằng mức vi phạm các bất đẳng thức của nó;
- chặn độ lớn của các số trong các đỉnh của một hệ hữu tỉ;
- chạy phương pháp ellipsoid, và chứng minh rằng nó quyết định tính chấp nhận được sau $O(n^2 L)$ bước;
- chứng minh cận $(n - d)^{\log_2 d}$ cho đường kính của một tập đa diện;
- từ một đa diện con thoi dựng một đa diện con thoi dài hơn, với thêm một chiều và thêm một mặt tối đa, và dùng điều này để vượt quá cận của Hirsch.

## Kiến thức cần có

Từ C4 bạn cần các tập đa diện và các điểm cực biên của chúng (@def:cvxs-polyhedron, @prop:cvxs-extreme-active, @prop:cvxs-pointed) và bổ đề Carathéodory cho nón (@lem:cvxs-caratheodory-cone). Bạn cần phép chiếu lên một tập lồi đóng (@thm:cvxs-projection) và bổ đề Farkas (@thm:cvxs-farkas, @cor:cvxs-farkas-inequalities). Bạn cũng cần các quy hoạch tuyến tính ở dạng chuẩn, các bài toán đối ngẫu của chúng và các nghiệm cơ sở của chúng (@def:lpsx-standard-form, @def:lpsx-dual, @prop:lpsx-bfs-extreme). Cuối cùng, bạn cần định lý đối ngẫu (@thm:lpsx-duality), điều kiện bù (@prop:lpsx-complementary-slackness), bốn trường hợp (@prop:lpsx-four-cases) và khối lập phương Klee-Minty (@prop:lpsx-klee-minty).

Trong chương này $A$ là một ma trận cỡ $m \times n$ với các hàng $a_1^{\mathsf T}, \dots, a_m^{\mathsf T}$, và $P = \{ x \in \mathbb{R}^n : A x \le b \}$. Với $I \subseteq [m] = \{ 1, \dots, m \}$, ma trận $A_I$ gồm các hàng $a_i^{\mathsf T}$ với $i \in I$. Các chuẩn là chuẩn Euclid.
