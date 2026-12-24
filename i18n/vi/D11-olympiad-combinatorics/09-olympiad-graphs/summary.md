---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/summary.md
source_hash: "4cc74a36"
translator: agent
reviewed_by: ""
---

- Một bài toán về người, chuyến bay hoặc ủy ban trở thành một bài toán đồ thị sau khi chọn các đỉnh và các cạnh. Bổ đề bắt tay làm cho tổng các bậc chẵn, nên chín người không thể mỗi người quen đúng ba người khác (@ex:ogr-nine-people). Bốn quân mã di chuyển trên một chu trình tám ô, nên chúng giữ nguyên thứ tự và cần 16 nước đi (@ex:ogr-knights). Bậc nhỏ nhất ít nhất $(n - 1)/2$ làm cho hai đỉnh bất kỳ cách nhau nhiều nhất 2 (@prop:ogr-close).
- Mọi giải đấu đều có một đường đi qua mọi người chơi (@thm:ogr-redei). Phép chèn với tìm kiếm chia đôi dựng đường đi với khoảng $n \log_2 n$ ván (@alg:ogr-insertion). Một người chơi có điểm số $s(v)$ lớn nhất tới được mọi người chơi khác trong nhiều nhất hai bước, nên người đó là một vua (@prop:ogr-king).
- Một đồ thị không có tam giác có nhiều nhất $n^2/4$ cạnh, bằng quy nạp trên hai đầu mút của một cạnh (@prop:ogr-triangle). Một đồ thị có $m$ cạnh có ít nhất $m (4m - n^2)/(3n)$ tam giác, nhờ các láng giềng chung trên mỗi cạnh (@prop:ogr-many-triangles).
- Một hành trình dọc theo các cạnh chưa dùng cho mỗi đỉnh hai nhãn liên tiếp, điều này giải quyết IMO 1991 (@prop:ogr-imo1991). Các đỉnh của mọi đồ thị chia được thành hai tập với mọi bậc bên trong mỗi tập đều chẵn, bằng cách bỏ một đỉnh bậc lẻ và lấy bù các cạnh giữa các láng giềng của nó (@thm:ogr-gallai-even).
- Nếu các bậc ở một phía của một đa đồ thị hai phía ít nhất là $d$ và ở phía kia nhiều nhất là $d$, thì một cặp ghép phủ phía thứ nhất (@lem:ogr-degree-hall). Điều này giải quyết trò ảo thuật năm lá bài: một chiến lược tồn tại khi và chỉ khi bộ bài có nhiều nhất 124 lá (@prop:ogr-card-trick). Một đa đồ thị hai phía chia được thành $\Delta(G)$ cặp ghép, điều này cho các thời khóa biểu với số tiết ít nhất (@prop:ogr-timetable).
- Mười bảy người với ba chủ đề có ba người viết cho nhau về một chủ đề (@prop:ogr-scientists). Các góc pha đếm các tam giác đơn sắc: có ít nhất $\binom{n}{3} - \frac{n}{2} \lfloor (n - 1)^2/4 \rfloor$ tam giác như vậy (@prop:ogr-goodman). Trong IMO 1992, 33 đoạn thẳng được tô màu giữa chín điểm buộc phải có một tam giác cùng một màu, còn 32 thì không (@prop:ogr-imo1992).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $s(v)$ | điểm số của một người chơi $v$ trong một giải đấu, số người chơi mà $v$ thắng | @sec:ogr-tournaments |
