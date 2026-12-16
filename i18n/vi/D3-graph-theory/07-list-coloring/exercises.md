---
title: "Bài tập"
source: content/D3-graph-theory/07-list-coloring/exercises.md
source_hash: "52ce73f7"
translator: agent
reviewed_by: ""
---


::: exercise exr:lcol-small {level=1 compute=true}
Tìm số chọn của đường đi $P_4$, hình sao $K_{1,4}$, các chu trình $C_4$ và $C_5$, đồ thị đầy đủ $K_4$ và bánh xe $W_4$ có bốn đỉnh vành. Hãy kiểm tra các giá trị của bạn bằng `Choosable` trong `examples/D3/listcolor`, với các danh sách lấy từ các màu $1, \dots, 5$.
:::

::: exercise exr:lcol-c4-lists {level=1}
Cho chu trình độ dài 4 $v_1 v_2 v_3 v_4$ có các danh sách $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{4, 1\}$. Tìm mọi $L$-tô màu.
:::

::: exercise exr:lcol-kernel-small {level=1}
Đồ thị có hướng $D$ có các đỉnh $1, \dots, 5$ và các cung $12$, $23$, $34$, $45$, $51$ và $13$. Tìm mọi nhân của $D$. Chu trình có hướng độ dài 5 không có cung $13$ có nhân không?
:::

::: exercise exr:lcol-k33 {level=2}
Chứng minh rằng $\operatorname{ch}(K_{3,3}) = 3$. Cho hai phía là $A$ và $B$, với các danh sách kích thước 3. Trước hết hãy xét trường hợp hai danh sách trên $A$ có chung một màu.
:::

::: exercise exr:lcol-k24 {level=2 compute=true}
Chứng minh rằng $\operatorname{ch}(K_{2,4}) = 3$. Dùng các danh sách của @sec:lcol-two-choosable cho cận dưới và số tô màu cho cận trên. Rồi kiểm tra bằng `BadLists` rằng $K_{2,3}$ không có danh sách xấu nào kích thước 2.
:::

::: exercise exr:lcol-trees {level=2}
Chứng minh rằng mọi cây có ít nhất một cạnh đều có số chọn 2. Những rừng nào là 1-chọn được?
:::

::: exercise exr:lcol-planar-bipartite {level=2}
Hoàn thành chứng minh của @cor:lcol-planar-bipartite.

1. Cho $G$ là một đồ thị trong đó mọi tập $S$ các cạnh gặp ít nhất $|S|/2$ đỉnh. Dựng một đồ thị hai phía với các cạnh của $G$ ở một phía và hai bản sao của mỗi đỉnh ở phía kia. Dùng @thm:hall để chỉ ra rằng $G$ có một định hướng với mọi bậc ra nhiều nhất là 2.
2. Chứng minh rằng mọi đồ thị con Euler của một định hướng của một đồ thị hai phía có một số chẵn cung.
:::

::: exercise exr:lcol-acyclic-kernel {level=2}
Cho $D$ là một đồ thị có hướng không có chu trình có hướng.

1. Chứng minh rằng $D$ có một đỉnh có bậc ra 0.
2. Chứng minh rằng $D$ có một nhân. Hãy bắt đầu với các đỉnh có bậc ra 0, rồi loại bỏ chúng cùng các đỉnh có một cung đi vào chúng.
3. Suy ra rằng $D$ là hoàn hảo nhân, và rằng @thm:lcol-kernel-coloring chứa cận tham lam $\operatorname{ch}(G) \le \operatorname{col}(G)$.
:::

::: exercise exr:lcol-even-cycle-kernel {level=3}
Định hướng một chu trình chẵn $C_{2n}$ vòng quanh chu trình. Chứng minh rằng định hướng này là hoàn hảo nhân, và suy ra từ @thm:lcol-kernel-coloring một chứng minh thứ hai rằng các chu trình chẵn là 2-chọn được. Vì sao lập luận thất bại với các chu trình lẻ?
:::

::: exercise exr:lcol-precolor {level=3}
Cho $G$ là một đồ thị phẳng với các danh sách kích thước 5, và cho $v$ là một đỉnh. Dùng @thm:lcol-thomassen để chỉ ra rằng mọi màu của $L(v)$ đều mở rộng được thành một $L$-tô màu của $G$. Rồi cho $uv$ là một cạnh, và chỉ ra rằng hai màu khác nhau bất kỳ từ $L(u)$ và $L(v)$ đều mở rộng được.
:::

::: exercise exr:lcol-many-sides {level=3}
Cho $k \ge 2$. Chứng minh rằng $K_{k, k^k}$ không $k$-chọn được. Hãy cho $k$ đỉnh của phía nhỏ các danh sách rời nhau $A_1, \dots, A_k$ kích thước $k$, và cho mỗi đỉnh của phía lớn một trong $k^k$ tập gặp mỗi $A_i$ tại một màu.
:::

::: exercise exr:lcol-thomassen-paper {level=4}
Hãy đọc bài báo của Thomassen [@thomassen1994]. Nó ngắn. So sánh chứng minh của nó với chứng minh của @thm:lcol-thomassen, và giải thích cách nó quy một đồ thị phẳng đã vẽ tổng quát về một gần tam giác phân.
:::

::: exercise exr:lcol-voigt-paper {level=4}
Hãy đọc bài báo của Voigt [@voigt1993]. Mô tả đồ thị của bà, đếm số đỉnh của nó, và so sánh nó với đồ thị $H$ của @sec:lcol-voigt.
:::

::: exercise exr:lcol-galvin-paper {level=4}
Hãy đọc bài báo của Galvin [@galvin1995]. Giải thích cách chứng minh của nó dùng các cặp ghép ổn định, và cách nó bao quát các đa đồ thị hai phía.
:::

::: exercise exr:lcol-alon-tarsi-paper {level=4}
Hãy đọc bài báo của Alon và Tarsi [@alon1992]. Phát biểu kết quả về đa thức mà chứng minh của họ sử dụng, và giải thích vì sao nó cho @thm:lcol-alon-tarsi.
:::
