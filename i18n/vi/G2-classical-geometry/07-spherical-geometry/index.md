---
title: Hình học cầu
source: content/G2-classical-geometry/07-spherical-geometry/index.md
source_hash: "9f17d429"
translator: agent
reviewed_by: ""
---

Hãy đi từ cực bắc về phía nam tới xích đạo, rồi rẽ trái một góc vuông. Đi một phần tư vòng xích đạo, rẽ trái lần nữa, rồi đi ngược về cực. Đường đi của bạn là tam giác của @fig:sph-opening. Nó có ba góc vuông, nên tổng các góc của nó là $3\pi/2$.

::: figure fig:sph-opening {fig=g2-sph-opening width=0.5}
Tam giác một phần tám, với các đỉnh nằm trên ba nửa trục dương. Mỗi góc bằng $\pi/2$, và diện tích của nó là $4\pi/8 = \pi/2$, tức là tổng các góc trừ đi $\pi$.
:::

Các nhà thiên văn đã dùng hình học của mặt cầu trong hai nghìn năm. Trong chương này ta xem nó như một hình học có điểm, đường thẳng, khoảng cách và chuyển động. Các đường thẳng của nó là các đường tròn lớn, và hai đường bất kỳ trong số đó đều gặp nhau, nên mặt cầu không có đường song song.

Mọi công cụ đều đến từ đại số tuyến tính trong $\mathbb{R}^3$. Khoảng cách của hai điểm là góc giữa chúng, và các chuyển động là các ma trận trực giao. Diện tích của một tam giác là tổng các góc của nó trừ đi $\pi$, nên hai tam giác có cùng các góc thì có cùng kích thước.

## Mục tiêu

Sau chương này bạn có thể:

- tính khoảng cách của hai điểm trên mặt cầu, và đường tròn lớn đi qua chúng;
- mô tả mỗi phép đẳng cự của mặt cầu như một ma trận trực giao và như một tích của nhiều nhất ba phép đối xứng;
- giải một tam giác cầu bằng định lý côsin và định lý sin, và dùng tam giác cực;
- chứng minh định lý Girard về diện tích của một tam giác, và dùng nó để chứng minh công thức Euler $V - E + F = 2$;
- tính phép chiếu nổi, và chứng minh rằng nó biến đường tròn thành đường tròn hoặc đường thẳng và giữ nguyên góc;
- giải thích vì sao mặt phẳng eliptic không có đường song song và vì sao nó không phải là một mặt phẳng Hilbert;
- giải các tam giác trên Trái Đất bằng máy tính.

## Kiến thức cần có

Từ A1 bạn cần [[inner-product|tích trong]] của $\mathbb{R}^3$, [[cross-product|tích có hướng]], [[determinant|định thức]] và [[orthogonal-matrix|các ma trận trực giao]]. Một phép phản xạ qua một mặt phẳng đi qua $0$ là một [[householder-reflection|phép phản xạ Householder]]. Từ Chương 1 bạn cần tiên đề Playfair (@def:hax-playfair) và các mặt phẳng Hilbert (@def:hax-hilbert-plane).
