---
title: "Kiểm định các bộ sinh, và những gì tiếp theo"
source: content/C13-monte-carlo-methods/02-generating-random-variables/09-rvgn-next.md
source_hash: "62f4e3fc"
translator: agent
reviewed_by: ""
---

Mọi chứng minh của chương này đều giả sử có các biến đều chính xác độc lập, tức là trường hợp lý tưởng của @rem:sim-ideal. Một bộ sinh là một chương trình tất định, nên không chứng minh nào có thể chỉ ra rằng nó đạt được trường hợp lý tưởng đó. Ta chỉ có thể kiểm định nó để tìm các khuyết điểm cụ thể.

## Hai phép kiểm định

Phép kiểm định khối lập phương chia $[0, 1)^3$ thành $k^3$ ô bằng nhau và đếm số bộ ba $(u_{3j}, u_{3j+1}, u_{3j+2})$ trong mỗi ô. Với một bộ sinh lý tưởng, các số đếm có phân phối đa thức, và thống kê $X^2$ của @def:sim-chi-squared có kỳ vọng $k^3 - 1$ (@prop:sim-chi-squared-mean). Ta lấy $10^6$ bộ ba từ RANDU với hạt giống $1$ và từ SplitMix64 với hạt giống $2026$. Cận là điểm mà phân phối khi bình phương vượt quá với xác suất nhỏ hơn $2 \cdot 10^{-8}$.

| $k$ | RANDU | SplitMix64 | cận |
| --- | --- | --- | --- |
| $10$ | $7390.1$ | $979.4$ | $1264.8$ |
| $20$ | $730350.8$ | $8129.5$ | $8714.3$ |
| $30$ | $1608177.1$ | $26702.3$ | $28296.6$ |

RANDU thất bại với mọi $k$: 15 mặt phẳng của nó bỏ trống nhiều ô và dồn điểm vào các ô khác. SplitMix64 qua được phép kiểm định.

Phép kiểm định khoảng cách theo dõi một khoảng $[\alpha, \beta)$ với $p = \beta - \alpha$. Số đầu ra giữa hai lần rơi vào khoảng này có phân phối hình học: nó bằng $j$ với xác suất $p (1 - p)^j$. Ta đếm $10^5$ khoảng cách trong các nhóm $0, 1, \dots, 19$ và $\ge 20$, và cận với $20$ bậc tự do là $77.20$. Với $[0, 0.1)$, RANDU cho $22.68$ và SplitMix64 cho $12.07$. Với $[0, 0.5)$, chúng cho $24.05$ và $29.90$. Cả hai bộ sinh đều qua được. Phép kiểm định khoảng cách xét từng tọa độ một, nên nó không thể thấy các mặt phẳng trong ba chiều. Một phép kiểm định chỉ tìm ra những khuyết điểm mà nó tìm kiếm.

## Các bộ kiểm định

L'Ecuyer và Simard tập hợp nhiều phép kiểm định như vậy trong thư viện TestU01, với các bộ kiểm định định sẵn cho các số đều và cho các bit. Họ áp dụng các bộ kiểm định cho một danh sách dài các bộ sinh được dùng rộng rãi [@lecuyer2007]. Salmon và các đồng tác giả báo cáo rằng Philox và Threefry qua được bộ kiểm định BigCrush của TestU01 [@salmon2011]. Đây là các báo cáo thực nghiệm. Cuốn sách này không chứng minh chúng, và việc qua được kiểm định là bằng chứng, không phải là định lý.

## Những gì tiếp theo

Chương này đã chứng minh rằng các bộ lấy mẫu của chúng ta là chính xác với các biến đều chính xác. @prop:rvgn-float-uniform đo cái giá của việc làm tròn. Hai thói quen bảo vệ một phép tính: dùng một bộ sinh qua được các bộ kiểm định, và lặp lại một kết quả quan trọng với một bộ sinh thứ hai có thiết kế khác.

Việc dùng các bit ngẫu nhiên bên trong thuật toán, chẳng hạn cho phép băm và cho các phép kiểm tra tính nguyên tố, thuộc về cuốn sách về các thuật toán ngẫu nhiên.

::: check chk:rvgn-next

1. Tại sao phép kiểm định khối lập phương lấy các bộ ba rời nhau mà không lấy các bộ ba chồng lên nhau $(u_j, u_{j+1}, u_{j+2})$?
2. Với phép kiểm định khoảng cách có $p = 0.1$, xác suất của nhóm $\ge 20$ là bao nhiêu?
:::
