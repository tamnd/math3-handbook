---
title: Chu trình Hamilton vượt qua Dirac
source: content/D3-graph-theory/04-hamiltonicity/index.md
source_hash: "a1493b12"
translator: agent
reviewed_by: ""
---

Năm 1857 Hamilton bán một trò chơi đố, trò chơi icosian: tìm một vòng đi dọc theo các cạnh của một khối mười hai mặt đi qua mỗi góc một lần. Đồ thị bên trái của @fig:ham-opening cho thấy một lời giải. Đồ thị bên phải cũng đến từ một khối có chín mặt, nhưng không có vòng đi nào. Mỗi cạnh của nó nối một chấm đặc với một chấm rỗng, nên một vòng đi phải luân phiên giữa hai loại. Có năm chấm đặc và sáu chấm rỗng, nên vòng đi không thể khép lại.

::: figure fig:ham-opening {fig=d3-ham-opening width=0.8}
(a) Khối mười hai mặt với một chu trình Hamilton. (b) Đồ thị Herschel, với 11 đỉnh và 18 cạnh. Mỗi cạnh nối một trong 5 đỉnh đặc với một trong 6 đỉnh rỗng, nên đồ thị không có chu trình Hamilton.
:::

D1 đã chứng minh định lý Dirac: một đồ thị có $n \ge 3$ đỉnh với mọi bậc ít nhất $n/2$ là đồ thị Hamilton. Chương này đi xa hơn theo hai hướng. Thứ nhất, ta tìm các điều kiện yếu hơn mà vẫn cho một chu trình Hamilton. Đó là điều kiện Ore về các cặp bậc, bao đóng của Bondy và Chvátal, điều kiện Chvátal về dãy bậc, và định lý Chvátal và Erdős. Thứ hai, ta tìm cách chỉ ra rằng một đồ thị không có chu trình Hamilton: đếm số thành phần, độ bền, một phân tích trường hợp đầy đủ cho đồ thị Petersen, và công thức Grinberg cho đồ thị phẳng đã vẽ. Cuối cùng ta tính chu trình Hamilton, chính xác bằng một quy hoạch động và nhanh bằng một heuristic.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh một đồ thị là đồ thị Hamilton bằng các điều kiện Ore, Chvátal và Chvátal-Erdős, và bằng bao đóng của nó;
- chuyển một phát biểu về chu trình Hamilton thành một phát biểu về đường đi Hamilton, và ngược lại;
- chỉ ra rằng một đồ thị không có chu trình Hamilton bằng độ bền, bằng một phép đếm hai phía, bằng một phân tích trường hợp hoặc bằng công thức Grinberg;
- tìm một chu trình Hamilton của một đồ thị 20 đỉnh một cách chính xác trong thời gian $2^n n^2$, và của một đồ thị ngẫu nhiên lớn bằng các phép quay.

## Kiến thức cần có

Từ D1 bạn cần [[hamiltonian-cycle|chu trình Hamilton]], định lý Dirac (@thm:dirac) với hình minh họa @fig:dirac-rotation, @prop:conn-hamilton-components, [[independent-set|tập độc lập]], [[plane-graph|đồ thị phẳng đã vẽ]] với các mặt của chúng và công thức Euler. Từ Chương 1 bạn cần [[k-connected-graph|độ liên thông]] $\kappa(G)$, bổ đề quạt (@lem:kcon-fan) và định lý Dirac về chu trình (@prop:kcon-dirac-cycle).
