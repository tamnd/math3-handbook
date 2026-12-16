---
title: Tóm tắt
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/summary.md
source_hash: "dd3f6a87"
translator: agent
reviewed_by: ""
---

- Một điểm của một tập hữu hạn ở vị trí tổng quát là một đỉnh của bao lồi đúng khi nó không nằm trong tam giác nào tạo bởi ba điểm khác (@prop:cgeo-corner). Vì vậy các bộ bốn điểm quyết định vị trí lồi (@cor:cgeo-four). Chuỗi đơn điệu tính bao lồi sau một phép sắp xếp bằng dấu của một tích chéo (@alg:cgeo-hull).
- $n$ đường thẳng ở vị trí tổng quát tạo ra $2n$ miền không bị chặn và $\binom{n-1}{2}$ miền bị chặn (@prop:cgeo-bounded). Với $n$ điểm đỏ và $n + 1$ điểm xanh, $n$ đường thẳng tách được hai màu, và các điểm trên một đường tròn cho thấy $n - 1$ đường thẳng là không đủ; điều này giải quyết IMO 2013 (@prop:cgeo-colombian).
- Một đường thẳng quay quanh một điểm thay đổi số đếm bên trái của nó từng đơn vị một. Một lần đổi tâm quay giữ nguyên số đếm (@lem:cgeo-swap), nên một cối xay gió bắt đầu với $\lfloor (n-1)/2 \rfloor$ điểm ở bên trái dùng mọi điểm làm tâm quay vô hạn lần, điều này giải quyết IMO 2011 (@prop:cgeo-windmill). Một bước đi trên các điểm được sắp theo góc tìm ra một đường thẳng qua một điểm đỏ và một điểm xanh chia đôi cả hai màu (@prop:cgeo-red-blue).
- Mọi đa giác đều có một đường chéo (@lem:cgeo-diagonal), và mọi phép tam giác phân của một đa giác có $n$ đỉnh có $n - 3$ đường chéo và $n - 2$ tam giác (@thm:cgeo-triangulation). Ba màu trên các đỉnh đặt $\lfloor n/3 \rfloor$ người canh vào mọi phòng tranh, và cái lược cần đúng chừng ấy người (@thm:cgeo-art-gallery). Trong một phép chia một đa giác đều $2m$ cạnh, có nhiều nhất $m$ tam giác cân có hai cạnh tốt, điều này cho đáp số 1003 trong IMO 2006 (@prop:cgeo-isosceles).
- Một đoạn thẳng nối hai điểm lưới chứa $\gcd(a, b) + 1$ điểm lưới (@lem:cgeo-segment). Diện tích của một đa giác lưới là $I + B/2 - 1$, vì cả hai vế đều cộng lại khi đa giác bị cắt và trùng nhau trên các hình chữ nhật và các tam giác vuông (@thm:cgeo-pick). Một điểm lưới nhìn thấy được từ gốc tọa độ đúng khi các tọa độ của nó nguyên tố cùng nhau (@prop:cgeo-visible).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | số điểm lưới bên trong một đa giác lưới | @sec:cgeo-lattice |
| $B$ | số điểm lưới trên biên của một đa giác lưới | @sec:cgeo-lattice |
