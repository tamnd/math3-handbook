---
title: "Bài tập"
source: content/D3-graph-theory/09-directed-graphs/exercises.md
source_hash: "6b237fa1"
translator: agent
reviewed_by: ""
---

::: exercise exr:dig-topological-count {level=1}
Cho $D$ là một đồ thị có hướng không chu trình. Chứng minh rằng $D$ có đúng một thứ tự tô pô khi và chỉ khi $D$ có một đường đi Hamilton có hướng.
:::

::: exercise exr:dig-strong-components {level=1 compute=true}
Các cung là $12$, $21$, $23$, $34$, $45$, $53$, $46$, $67$, $78$ và $86$. Tìm các thành phần liên thông mạnh và đồ thị co. Kiểm tra câu trả lời bằng `Strong` và `Condensation` trong `examples/D3/digraph`.
:::

::: exercise exr:dig-scores {level=1 compute=true}
Liệt kê các dãy điểm của các giải đấu trên năm đỉnh bằng @thm:dig-landau-scores, và kiểm tra danh sách bằng `Landau`. Những dãy nào thuộc về các giải đấu mạnh?
:::

::: exercise exr:dig-transitive-triangle {level=2}
Chứng minh rằng một giải đấu là bắc cầu khi và chỉ khi nó không có chu trình có hướng độ dài 3.
:::

::: exercise exr:dig-count-n4 {level=2 compute=true}
Có $2^6 = 64$ giải đấu trên tập đỉnh $\{1, 2, 3, 4\}$. Đếm xem có bao nhiêu giải đấu có mỗi dãy trong bốn dãy điểm của @fig:dig-landau. Kiểm tra các số đếm bằng `Scores` và một vòng lặp qua 64 giải đấu.
:::

::: exercise exr:dig-unique-path {level=2}
Chứng minh rằng một giải đấu bắc cầu có đúng một đường đi Hamilton.
:::

::: exercise exr:dig-de-bruijn-3-2 {level=2}
Vẽ $B(3, 2)$, tìm một chu trình Euler, và viết ra một dãy de Bruijn cho $k = 3$ và $n = 2$. So sánh nó với `DeBruijn(3, 2)`.
:::

::: exercise exr:dig-three-kings {level=2}
Cho $T$ là một giải đấu trong đó không đỉnh nào thắng mọi đỉnh khác. Chứng minh rằng $T$ có ít nhất ba vua. Gợi ý: nếu $u$ thua một đỉnh nào đó, một vua của giải đấu con trên các đỉnh thắng $u$ là một vua của $T$.
:::

::: exercise exr:dig-robbins-dfs {level=3}
Cho $G$ là một đồ thị liên thông không có cầu. Chạy tìm kiếm theo chiều sâu từ một gốc $r$, định hướng mỗi cạnh cây ra xa $r$ và mỗi cạnh khác về phía $r$. Chứng minh rằng kết quả là mạnh. Đây là `Orient` trong `examples/D3/digraph`.
:::

::: exercise exr:dig-camion-direct {level=3}
Đưa ra một chứng minh trực tiếp rằng một giải đấu mạnh $T$ với $n \ge 3$ đỉnh có một chu trình Hamilton. Trước hết chứng minh rằng $T$ có một chu trình có hướng, lấy một chu trình dài nhất, và chứng minh rằng độ dài của nó là $n$.
:::

::: exercise exr:dig-strong-scores {level=3}
Cho $s_1 \le \dots \le s_n$ là dãy điểm của một giải đấu $T$. Chứng minh rằng $T$ mạnh khi và chỉ khi $s_1 + \dots + s_k > \binom{k}{2}$ với $1 \le k < n$.
:::

::: exercise exr:dig-richardson-strong {level=3}
Cho $D$ là một đồ thị có hướng mạnh không có chu trình có hướng độ dài lẻ. Cố định một đỉnh $r$. Chứng minh rằng mọi hành trình có hướng từ $r$ tới một đỉnh $v$ có độ dài cùng tính chẵn lẻ. Sau đó chứng minh rằng tập các đỉnh có khoảng cách chẵn từ $r$ là một nhân.
:::

::: exercise exr:dig-insertion-count {level=3}
Một thuật toán tìm một đường đi Hamilton của một giải đấu trên $n$ đỉnh. Nó chỉ biết về giải đấu bằng cách hỏi ai thắng trận đấu giữa hai đỉnh. Chứng minh rằng trong trường hợp xấu nhất nó phải hỏi ít nhất $\log_2 n!$ lần. Gợi ý: trả lời như một giải đấu bắc cầu sẽ trả lời.
:::

::: exercise exr:dig-robbins-paper {level=4}
Đọc bài báo của H. E. Robbins [@robbins1939]. Phát biểu bài toán giao thông mà nó giải, và so sánh chứng minh trong đó với chứng minh của @thm:dig-robbins.
:::

::: exercise exr:dig-landau-paper {level=4}
Đọc bài báo của H. G. Landau về cấu trúc điểm [@landau1953]. Câu hỏi nào về xã hội động vật đã dẫn ông tới dãy điểm? So sánh chứng minh của ông cho @thm:dig-landau-scores với chứng minh bằng định lý Hall.
:::

::: exercise exr:dig-semi-kernel-paper {level=4}
Đọc ghi chú của V. Chvátal và L. Lovász [@chvatal1974]. Chuyển định lý của họ về dạng của @def:dig-semi-kernel, và so sánh chứng minh của họ với chứng minh của @thm:dig-semi-kernel.
:::
