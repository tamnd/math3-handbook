---
title: Đồ thị không có tam giác với sắc số lớn
source: content/D3-graph-theory/05-vertex-coloring/03-vcol-mycielski.md
source_hash: "f85bee98"
translator: agent
reviewed_by: ""
---

Cận clique $\chi(G) \ge \omega(G)$ là chính xác với nhiều đồ thị, và một câu hỏi tự nhiên là liệu $\chi(G)$ có luôn gần $\omega(G)$ không. Các chu trình lẻ $C_5, C_7, \dots$ đã cho thấy có thể có $\chi = 3$ với $\omega = 2$. Mục này chỉ ra rằng không có cận nào dạng $\chi(G) \le f(\omega(G))$ đúng: có những đồ thị không có tam giác với sắc số bất kỳ. Độ dài của các chu trình cho một thang đo tiện lợi cho những đồ thị như vậy.

::: definition def:vcol-girth (Chu vi vòng)
**Chu vi vòng** $g(G)$ của một đồ thị $G$ có chu trình là độ dài của một chu trình ngắn nhất của $G$. Một rừng có chu vi vòng $\infty$.
:::

::: lean def:vcol-girth
:::

Vậy một đồ thị không có tam giác khi và chỉ khi chu vi vòng của nó ít nhất là 4. Đồ thị Petersen có chu vi vòng 5, hình lập phương $Q_3$ và $K_{3,3}$ có chu vi vòng 4, và $K_n$ có chu vi vòng 3 với $n \ge 3$. Chương trình `Girth` trong `examples/D3/coloring` chạy một phép tìm kiếm theo chiều rộng từ mỗi đỉnh $s$. Một cạnh không thuộc cây $vw$ khép một chu trình có độ dài nhiều nhất $\operatorname{dist}(s, v) + \operatorname{dist}(s, w) + 1$, và giá trị nhỏ nhất trong các giá trị này trên mọi $s$ và $vw$ là chu vi vòng.

## Phép dựng Mycielski

Năm 1955 J. Mycielski tìm ra một phép dựng tăng sắc số lên một và giữ cho đồ thị không có tam giác [@mycielski1955]. D1 đã đưa nó vào @exr:col-mycielski. Bây giờ ta chứng minh các tính chất của nó.

::: definition def:vcol-mycielskian (Đồ thị Mycielski)
Cho $G$ là một đồ thị với các đỉnh $v_1, \dots, v_n$. **Đồ thị Mycielski** $M(G)$ có các đỉnh $v_1, \dots, v_n$, các đỉnh mới $u_1, \dots, u_n$ và thêm một đỉnh $w$. Các cạnh của nó là các cạnh của $G$, một cạnh $u_i v_j$ với mỗi cạnh $v_i v_j$ của $G$, và các cạnh $u_i w$ với mọi $i$.
:::

::: lean def:vcol-mycielskian
:::

Đỉnh $u_i$ là một bản sao của $v_i$: nó có cùng các đỉnh kề trong số $v_1, \dots, v_n$ như $v_i$. Các bản sao đôi một không kề nhau, và đỉnh trung tâm $w$ kề với tất cả chúng. Vậy $M(G)$ có $2n + 1$ đỉnh và $3m + n$ cạnh. @fig:vcol-mycielski vẽ $M(C_5)$ thành ba tầng.

::: figure fig:vcol-mycielski {fig=d3-vcol-mycielski width=0.6}
Đồ thị Mycielski $M(C_5)$. Hàng dưới là chu trình $C_5$, hàng giữa chứa các bản sao $u_i$, mỗi bản sao được nối với hai đỉnh kề của $v_i$, và đỉnh trên cùng $w$ được nối với mọi bản sao. Các màu là các màu của phần đầu chứng minh @thm:vcol-mycielski: mỗi $u_i$ có màu của $v_i$, và $w$ có một màu mới.
:::

::: theorem thm:vcol-mycielski (Định lý Mycielski) {lean="none: Mathlib has no Mycielski graph; the proof for the chromatic number is long"}
Cho $G$ là một đồ thị có ít nhất một cạnh. Khi đó $\chi(M(G)) = \chi(G) + 1$ và $\omega(M(G)) = \omega(G)$. Đặc biệt, nếu $G$ không có tam giác, thì $M(G)$ không có tam giác.
:::

::: proof
Cho $k = \chi(G)$, và cho $c$ là một cách tô màu đúng của $G$ bằng các màu $1, \dots, k$. Cho $v_i$ và $u_i$ màu $c(v_i)$, và cho $w$ màu $k + 1$. Một cạnh $u_i v_j$ đến từ một cạnh $v_i v_j$, nên $c(v_i) \ne c(v_j)$. Các bản sao không kề nhau, và $w$ có một màu riêng. Vậy đây là một cách tô màu đúng bằng $k + 1$ màu, và $\chi(M(G)) \le k + 1$.

Giả sử $M(G)$ có một cách tô màu đúng $c'$ bằng $k$ màu. Đặt lại tên các màu sao cho $c'(w) = k$. Không bản sao $u_i$ nào có màu $k$, vì mọi bản sao đều kề với $w$. Định nghĩa một cách tô màu $c''$ của $G$: cho $c''(v_i) = c'(u_i)$ nếu $c'(v_i) = k$, và $c''(v_i) = c'(v_i)$ trong trường hợp còn lại. Khi đó $c''$ chỉ dùng các màu $1, \dots, k - 1$. Ta chỉ ra rằng $c''$ là tô màu đúng. Cho $v_i v_j$ là một cạnh của $G$. Nếu không đầu mút nào có màu $k$ dưới $c'$, thì $c''$ trùng với $c'$ ở cả hai đầu mút. Cả hai đầu mút không thể cùng có màu $k$, vì $c'$ là tô màu đúng. Nếu $c'(v_i) = k$ và $c'(v_j) \ne k$, thì $c''(v_i) = c'(u_i)$ và $c''(v_j) = c'(v_j)$, và hai màu này khác nhau vì $u_i v_j$ là một cạnh của $M(G)$. Vậy $G$ có một cách tô màu đúng bằng $k - 1$ màu, mâu thuẫn với $k = \chi(G)$. Do đó $\chi(M(G)) = k + 1$.

Về các clique, đồ thị $M(G)$ chứa $G$, nên $\omega(M(G)) \ge \omega(G)$. Cho $K$ là một clique của $M(G)$. Nếu $w \in K$, thì các đỉnh khác của $K$ là các bản sao, mà các bản sao đôi một không kề nhau, nên $\lvert K \rvert \le 2 \le \omega(G)$. Nếu $w \notin K$, thì $K$ chứa nhiều nhất một bản sao $u_i$. Nếu nó chứa một bản sao, thì $v_i \notin K$, vì $u_i v_i$ không phải là một cạnh, và các đỉnh khác của $K$ là các đỉnh kề của $v_i$. Thay $u_i$ bằng $v_i$. Kết quả là một clique của $G$ có cùng cỡ. Trong mọi trường hợp $\lvert K \rvert \le \omega(G)$.
:::

::: corollary cor:vcol-triangle-free (Đồ thị không có tam giác với nhiều màu) {lean="none: rests on Mycielski's theorem"}
Với mọi $k \ge 2$, có một đồ thị không có tam giác với sắc số $k$.
:::

::: proof
Bắt đầu với $K_2$, đồ thị có $\chi = 2$ và không có tam giác, và áp dụng $M$ lặp đi lặp lại. Theo @thm:vcol-mycielski, $k - 2$ bước cho một đồ thị không có tam giác với $\chi = k$.
:::

Bước đầu tiên cho $M(K_2) = C_5$. Bước thứ hai cho $M(C_5)$, **đồ thị Grötzsch** của @fig:vcol-opening, với 11 đỉnh và 20 cạnh. Nó là đồ thị không có tam giác nhỏ nhất với $\chi = 4$, một sự kiện mà ta không chứng minh. Nói chung phép dựng cho $3 \cdot 2^{k-2} - 1$ đỉnh với $\chi = k$. Các phép thử trong `examples/D3/coloring` kiểm tra @thm:vcol-mycielski trên các đồ thị nhỏ ngẫu nhiên và trên đồ thị Grötzsch.

Các đồ thị Mycielski từ $M(C_5)$ trở đi có chu vi vòng 4. Trong $M(C_5)$ các đỉnh $v_1, v_2, v_3, u_2$ tạo thành một chu trình độ dài 4, vì $u_2$ kề với $v_1$ và $v_3$, và mỗi đồ thị sau chứa đồ thị trước nó. Phép dựng ngăn được các tam giác, nhưng không ngăn được các chu trình độ dài 4. A. A. Zykov đã tìm ra một phép dựng khác sáu năm trước đó [@zykov1949].

::: theorem thm:vcol-zykov (Phép dựng Zykov) {lean="none: the proof for the chromatic number of the construction is long"}
Cho $H_1, \dots, H_k$ là các đồ thị rời nhau không có tam giác với $\chi(H_i) = i$. Với mỗi cách chọn các đỉnh $x_1 \in H_1, \dots, x_k \in H_k$, thêm một đỉnh mới kề với $x_1, \dots, x_k$. Kết quả là một đồ thị không có tam giác với sắc số $k + 1$.
:::

Chứng minh là @exr:vcol-zykov. Cả hai phép dựng đều cho các chu trình ngắn độ dài 4. Để loại bỏ mọi chu trình ngắn cùng một lúc, mục tiếp theo dùng sự ngẫu nhiên thay cho một phép dựng.

::: check chk:vcol-mycielski
1. Vẽ $M(K_2)$ và kiểm tra rằng nó là $C_5$.
2. $M(K_1)$ là gì? Vì sao @thm:vcol-mycielski giả thiết $G$ có một cạnh?
3. $M(M(C_5))$ có bao nhiêu đỉnh và bao nhiêu cạnh?
:::
