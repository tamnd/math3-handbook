---
title: "Một nghìn điểm"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/01-dimr-opening.md
source_hash: "72c23df3"
translator: agent
reviewed_by: ""
---

Lấy $n = 1000$ điểm trong $\mathbb{R}^{10000}$. Mỗi điểm là vectơ 0-1 của một tập gồm $50$ tọa độ, được rút ngẫu nhiên đều. Hai điểm như vậy nằm cách nhau nhiều nhất là $10$; trong mẫu của chúng tôi, mọi khoảng cách đều nằm giữa $\sqrt{88}$ và $10$. Bây giờ hãy rút một ma trận $G$ cỡ $300 \times 10000$ gồm các số chuẩn tắc độc lập, và ánh xạ mỗi điểm $x$ tới $f(x) = Gx/\sqrt{300}$ trong $\mathbb{R}^{300}$. Số chiều giảm đi hơn $33$ lần. Các khoảng cách có còn giữ được không? Hãy đoán trước khi đọc bảng.

| Cặp | $\lVert x - y \rVert$ | $\lVert f(x) - f(y) \rVert$ | Thay đổi |
| --- | --- | --- | --- |
| 1, 2 | $10$ | $10.7021$ | $+7.02\%$ |
| 3, 4 | $10$ | $10.6185$ | $+6.18\%$ |
| 5, 6 | $9.7980$ | $9.3526$ | $-4.55\%$ |
| 7, 8 | $9.8995$ | $9.4785$ | $-4.25\%$ |
| 9, 10 | $9.8995$ | $10.3299$ | $+4.35\%$ |
| 11, 12 | $10$ | $10.5695$ | $+5.70\%$ |
| 13, 14 | $10$ | $10.2871$ | $+2.87\%$ |
| 15, 16 | $10$ | $10.2229$ | $+2.23\%$ |
| 17, 18 | $9.8995$ | $10.6946$ | $+8.03\%$ |
| 19, 20 | $10$ | $10.7833$ | $+7.83\%$ |

Cả mười khoảng cách đều thay đổi ít hơn $10\%$. Các điểm đến từ bộ sinh PCG của Go với hạt giống $(2026, 7)$, và ma trận đến từ hạt giống $(2026, 300)$; mã nằm trong `examples/D15/dimred`. Trên cả $499500$ cặp, $98.68\%$ các khoảng cách thay đổi ít hơn $10\%$, và thay đổi lớn nhất là $19.63\%$. @fig:dimr-distances cho thấy cùng lần chạy đó với các số hàng khác.

::: figure fig:dimr-distances {fig=d15-dimr-distances width=0.85}
Sự thay đổi của các khoảng cách giữa cùng $1000$ điểm đó theo số hàng $k$, với hạt giống $(2026, k)$ cho ma trận. Các chấm: thay đổi lớn nhất trên cả $499500$ cặp. Các vòng tròn: mức thay đổi mà $90\%$ các cặp không vượt quá. Đường cong: giá trị chính xác của mức $90\%$ này cho một cặp.
:::

Vì sao cách này có tác dụng, và cần bao nhiêu hàng để mọi thay đổi đều nhỏ? Mỗi tọa độ của $f(x) - f(y)$ là một số có phân phối chuẩn với trung bình $0$ và phương sai $\lVert x - y \rVert^2/300$, và $300$ tọa độ này độc lập. Vậy bình phương độ dài của $f(x) - f(y)$ là một tổng gồm $300$ bình phương độc lập, và tổng này có trung bình $\lVert x - y \rVert^2$. Một tổng như vậy ở gần trung bình của nó. @sec:dimr-jl biến điều này thành một định lý: $k = O(\log n/\varepsilon^2)$ hàng giữ mọi bình phương khoảng cách trong phạm vi các thừa số $1 \pm \varepsilon$, và $k$ không phụ thuộc vào số chiều. @sec:dimr-achlioptas thay các số chuẩn tắc bằng các dấu ngẫu nhiên, và @sec:dimr-keeps tính $k$.

Nửa sau của chương tìm một điểm gần. Ta lưu một tập $P$ gồm $n$ điểm, rồi một điểm truy vấn $q$ đến. Có điểm nào của $P$ nằm trong khoảng cách $r$ tính từ $q$ không? Một phép tìm kiếm toàn bộ tính $n$ khoảng cách. Một phép chiếu làm mỗi khoảng cách rẻ hơn, nhưng không làm giảm số các khoảng cách. Phép băm nhạy địa phương thì làm được điều đó: nó băm các điểm sao cho các điểm gần nhau có xu hướng chung một thùng, và nó chỉ xem các thùng của $q$ (@sec:dimr-lsh). @sec:dimr-bit-sampling và @sec:dimr-minhash cho các phép băm như vậy với các từ bit, với các tập và với các góc.

::: check chk:dimr-opening

1. Khoảng cách của cặp $1, 2$ tăng $7.02\%$. Bình phương khoảng cách của cặp này tăng bao nhiêu?
2. Ma trận $G$ có phụ thuộc vào các điểm không?
:::
