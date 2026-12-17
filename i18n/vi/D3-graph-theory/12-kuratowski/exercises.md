---
title: "Bài tập"
source: content/D3-graph-theory/12-kuratowski/exercises.md
source_hash: "ea19b997"
translator: agent
reviewed_by: ""
---

::: exercise exr:kur-cube-dual {level=1}
Vẽ đồ thị đối ngẫu của khối lập phương $Q_3$ và đồ thị đối ngẫu của khối bát diện. Đó là những đồ thị nào? Kiểm tra số đỉnh, số cạnh và số mặt bằng @prop:kur-dual-faces.
:::

::: exercise exr:kur-dual-dual {level=2}
Cho $G$ là một đồ thị phẳng đã vẽ liên thông. Chứng minh rằng mỗi mặt của $G^{*}$ chứa đúng một đỉnh của $G$, và rằng $(G^{*})^{*}$ lại là $G$. Dùng @prop:kur-dual-faces.
:::

::: exercise exr:kur-dual-loops {level=2}
Cho $G$ là một đa đồ thị phẳng đã vẽ liên thông và $e$ là một cạnh. Chứng minh rằng $e^{*}$ là một khuyên của $G^{*}$ khi và chỉ khi $e$ là một cầu của $G$. Chứng minh thêm rằng $e^{*}$ là một cầu của $G^{*}$ khi và chỉ khi $e$ là một khuyên của $G$.
:::

::: exercise exr:kur-petersen-two-ways {level=1}
Chứng minh theo hai cách rằng đồ thị Petersen không phẳng. Trước hết dùng công thức Euler và sự kiện rằng nó không có chu trình nào ngắn hơn 5. Sau đó dùng một đồ thị con Kuratowski khác với đồ thị con trong @fig:kur-subdivision.
:::

::: exercise exr:kur-k44-matching {level=1}
Xóa một cặp ghép hoàn hảo khỏi $K_{4,4}$. Kết quả có phẳng không? Xóa một cặp ghép hoàn hảo khỏi $K_6$. Kết quả có phẳng không?
:::

::: exercise exr:kur-cubic-minor {level=2}
Cho $H$ là một đồ thị có bậc lớn nhất nhiều nhất 3. Chứng minh rằng $H$ là một minor của $G$ khi và chỉ khi $H$ là một minor tô pô của $G$.
:::

::: exercise exr:kur-outerplanar {level=3}
Một đồ thị là [phẳng ngoài]{.idx} nếu nó có một hình vẽ với mọi đỉnh nằm trên biên của mặt ngoài.

1. Chứng minh rằng $G$ phẳng ngoài khi và chỉ khi đồ thị $G + v$, với một đỉnh mới $v$ nối với mọi đỉnh của $G$, là phẳng.
2. Chứng minh rằng $G$ phẳng ngoài khi và chỉ khi nó không có phép chia nhỏ nào của $K_4$ và không có phép chia nhỏ nào của $K_{2,3}$.
:::

::: exercise exr:kur-program-planarity {level=1 compute=true}
Dùng `Embed` và `Kuratowski` trong `examples/D3/planarity` để quyết định đồ thị nào trong các đồ thị sau là phẳng: $K_{3,3}$ thêm một cạnh, $K_6$ bỏ một cặp ghép hoàn hảo, khối lập phương $Q_4$, và đồ thị Petersen bỏ một đỉnh. Với mỗi đồ thị không phẳng, cho biết loại đồ thị con Kuratowski mà chương trình tìm ra.
:::

::: exercise exr:kur-tutte-prism {level=1 compute=true}
Lăng trụ tam giác có một tam giác ngoài $u_1 u_2 u_3$, một tam giác trong $v_1 v_2 v_3$, và các cạnh $u_i v_i$. Đặt $u_1$, $u_2$, $u_3$ tại $(0, 0)$, $(3, 0)$ và $(0, 3)$, và tính cách vẽ của Tutte bằng tay. Sau đó làm tương tự với các đỉnh đa giác $(0, 0)$, $(1, 1)$ và $(2, 4)$, mà `Tutte` dùng, và kiểm tra kết quả bằng chương trình.
:::

::: exercise exr:kur-tutte-two-connected {level=2}
Cho một đồ thị phẳng 2-liên thông và một chu trình mặt $C$ sao cho @eq:kur-barycentre đặt một đỉnh trong lên một cạnh của đa giác. Cho một ví dụ khác trong đó hai đỉnh trong rơi vào cùng một điểm. Bước nào của chứng minh @prop:kur-barycentre-solution không đúng trong trường hợp thứ nhất?
:::

::: exercise exr:kur-dmp-k33 {level=2}
Chạy @alg:kur-dmp bằng tay trên $K_{3,3}$, bắt đầu từ một chu trình độ dài 6. Chứng minh rằng thuật toán tới một mảnh không có mặt chấp nhận được nào.
:::

::: exercise exr:kur-blocks {level=1}
Chứng minh rằng một đồ thị phẳng khi và chỉ khi mỗi khối của nó phẳng.
:::

::: exercise exr:kur-degree-five-count {level=1}
Cho $T$ là một tam giác phân phẳng có bậc nhỏ nhất 5, và cho $n_d$ là số đỉnh bậc $d$ của nó. Chứng minh rằng $n_5 = 12 + \sum_{d \ge 7} (d - 6)\, n_d$. Suy ra rằng $T$ có ít nhất 12 đỉnh, và cho một ví dụ có đúng 12 đỉnh.
:::

::: exercise exr:kur-heawood-table {level=1 compute=true}
Tính $H(g)$ với $g = 0, 1, \dots, 10$ bằng `Heawood`. Kiểm tra rằng $h = H(g)$ thỏa mãn $(h - 3)(h - 4) \le 12 g < (h - 2)(h - 3)$ với mỗi $g$.
:::

::: exercise exr:kur-k4-rotation {level=1 compute=true}
Đồ thị $K_4$ có 16 hệ quay. Tìm số đường đi mặt của mỗi hệ quay bằng `Faces`, và số hệ quay có mỗi giống. Giải thích vì sao $f$ luôn là số chẵn.
:::

::: exercise exr:kur-genus-k5-k33 {level=2}
Chứng minh rằng $\gamma(K_5) = \gamma(K_{3,3}) = 1$. Với một đồ thị hai phía liên thông có $n \ge 3$ đỉnh và một hệ quay có giống $g$, chứng minh rằng $m \le 2(n - 2 + 2g)$.
:::

::: exercise exr:kur-genus-kn-lower {level=2}
Dùng @eq:kur-genus-edges để chứng minh rằng $\gamma(K_n) \ge (n - 3)(n - 4)/12$ với $n \ge 3$. Đây là nửa dễ của @thm:kur-ringel-youngs. Nó cho gì với $K_8$?
:::

::: exercise exr:kur-papers-kuratowski {level=4}
Đọc bài báo của Kuratowski [@kuratowski1930] và chứng minh của Thomassen [@thomassen1981]. Kuratowski làm việc với các đường cong trong mặt phẳng, còn Thomassen làm việc với đồ thị. Bổ đề Thomassen (@thm:kcon-contractible-edge) thay thế những bước nào trong chứng minh của Kuratowski? Hãy so sánh thêm với bài báo của Wagner [@wagner1937].
:::

::: exercise exr:kur-papers-drawing {level=4}
Đọc bài báo "How to draw a graph" của Tutte [@tutte1963] và bài báo của Hopcroft và Tarjan [@hopcroft1974]. Tính chất nào của đồ thị 3-liên thông làm cho cách vẽ của Tutte không có điểm cắt? Cấu trúc dữ liệu nào cho thời gian chạy tuyến tính của Hopcroft và Tarjan?
:::

::: exercise exr:kur-papers-four-color {level=4}
Đọc bài viết của Gonthier [@gonthier2008] và bài báo của Robertson, Sanders, Seymour và Thomas [@robertson1997]. Liệt kê những gì người đọc phải tin với mỗi chứng minh. Sau đó đọc cách Ringel và Youngs giải quyết bài toán giống của $K_n$ [@ringel1968], và giải thích vì sao không cần máy tính cho các mặt có giống $g \ge 1$.
:::
