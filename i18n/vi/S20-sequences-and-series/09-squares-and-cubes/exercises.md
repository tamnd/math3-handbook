---
title: Bài tập
source: content/S20-sequences-and-series/09-squares-and-cubes/exercises.md
source_hash: "28e7afd0"
translator: agent
reviewed_by: ""
---

::: exercise exr:sqc-compute {level=1}
Tính (a) $1^2 + 2^2 + \dots + 15^2$, (b) $1^3 + 2^3 + \dots + 15^3$, (c) $21^2 + 22^2 + \dots + 30^2$.
:::

::: exercise exr:sqc-oranges {level=1}
Minh xếp một tháp cam đáy vuông có 12 tầng. (a) Bạn ấy cần bao nhiêu quả cam? (b) Năm tầng dưới cùng có bao nhiêu quả cam?
:::

::: exercise exr:sqc-rules {level=1}
Dùng các quy tắc tính tổng và các công thức của chương này. Tính (a) $\sum_{k=1}^{20} (k^2 - k)$, (b) $\sum_{k=1}^{10} (2k + 1)^2$, (c) $\sum_{k=1}^{6} (k^3 - 6k)$.
:::

::: exercise exr:sqc-find-n {level=1}
(a) Một tháp quả bóng đáy vuông chứa 506 quả bóng. Tháp có bao nhiêu tầng? (b) Với $n$ nào thì $1^3 + 2^3 + \dots + n^3 = 2025$?
:::

::: exercise exr:sqc-row-six {level=1}
(a) Viết hàng 6 của @fig:sqc-nicomachus và kiểm tra rằng tổng của nó là $6^3$. (b) Số lẻ 99 nằm ở hàng nào?
:::

::: exercise exr:sqc-tetra-count {level=1}
Kenji xếp các lon thành một đống tam giác có 8 tầng. (a) Tầng dưới cùng có bao nhiêu lon? (b) Đống có bao nhiêu lon? (c) Một đống tam giác gồm 220 lon có bao nhiêu tầng?
:::

::: exercise exr:sqc-even-squares {level=2}
Tìm một công thức cho $2^2 + 4^2 + 6^2 + \dots + (2n)^2$, và kiểm tra nó với $n = 3$.
:::

::: exercise exr:sqc-odd-induction {level=2}
Chứng minh bằng quy nạp rằng $1^2 + 3^2 + \dots + (2n - 1)^2 = \frac{n(2n - 1)(2n + 1)}{3}$ với mọi $n \ge 1$.
:::

::: exercise exr:sqc-rect-pile {level=2}
Một đống hộp có mỗi tầng là một hình chữ nhật. Tầng trên cùng là 1 nhân 2 hộp, tầng tiếp theo là 2 nhân 3, và cứ thế. Tầng thứ $k$ là $k$ nhân $k + 1$ hộp. (a) Một đống $n$ tầng có bao nhiêu hộp? (b) Một đống có tầng dưới cùng là 5 nhân 6 có bao nhiêu hộp?
:::

::: exercise exr:sqc-chessboard {level=2}
Bạn có thể tìm được bao nhiêu hình vuông với mọi kích thước trên một bảng gồm $n$ nhân $n$ ô vuông đơn vị? Trước hết, hãy đếm các hình vuông cạnh $k$. Có bao nhiêu hình vuông trên một bàn cờ vua 8 nhân 8?
:::

::: exercise exr:sqc-odd-cubes {level=2}
Chứng minh rằng $1^3 + 3^3 + 5^3 + \dots + (2n - 1)^3 = n^2(2n^2 - 1)$. Hãy dùng tổng của tất cả các lập phương đến $(2n)^3$ và bỏ đi các lập phương chẵn.
:::

::: exercise exr:sqc-reverse-product {level=2}
Chứng tỏ rằng $1 \cdot n + 2 \cdot (n - 1) + 3 \cdot (n - 2) + \dots + n \cdot 1 = \mathrm{Te}_n$. Kiểm tra điều đó với $n = 4$.
:::

::: exercise exr:sqc-cubes-fold {level=2}
Dùng $(k + 1)^4 - k^4 = 4k^3 + 6k^2 + 4k + 1$ và một tổng thu gọn, như trong @sec:sqc-telescoping, để tìm một công thức cho $1^3 + 2^3 + \dots + n^3$. So sánh nó với @thm:sqc-cubes.
:::

::: exercise exr:sqc-cube-bounds {level=2}
Chứng minh rằng $\frac{n^4}{4} < 1^3 + 2^3 + \dots + n^3 < \frac{(n + 1)^4}{4}$ với mọi $n \ge 1$.
:::

::: exercise exr:sqc-three-neighbours {level=2}
Chứng minh rằng $1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \dots + n(n + 1)(n + 2) = \frac{n(n + 1)(n + 2)(n + 3)}{4}$. Trước hết, hãy khai triển số hạng.
:::

::: exercise exr:sqc-fourth {level=3}
Dùng $(k + 1)^5 - k^5$ và phương pháp của @sec:sqc-telescoping để chứng minh rằng $\sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}$.
:::

::: exercise exr:sqc-rectangles {level=3}
Một lưới $n$ nhân $n$ ô vuông đơn vị được vẽ bằng $n + 1$ đường ngang và $n + 1$ đường dọc. Có bao nhiêu hình chữ nhật với mọi kích thước trong lưới? Chứng tỏ rằng câu trả lời là $1^3 + 2^3 + \dots + n^3$.
:::

::: exercise exr:sqc-spread {level=3}
Cho $m = \frac{n + 1}{2}$ là trung bình của $1, 2, \dots, n$. Chứng minh rằng $\sum_{k=1}^{n} (k - m)^2 = \frac{(n - 1)n(n + 1)}{12}$.
:::

## Cùng trao đổi

1. Chương này đưa ra bốn cách để đi đến công thức của $\sum k^2$: một bảng các tỉ số, quy nạp, ba tam giác và một tổng thu gọn. Bạn sẽ dùng cách nào để giải thích công thức cho một người bạn? Bạn sẽ dùng cách nào để tìm $\sum k^5$?
2. Vì sao $P_n$ gần với $\frac{n^3}{3}$ khi $n$ lớn? Hãy dùng hình ảnh của một tháp quả bóng và một hình chóp đặc.
3. Tổng của $n$ lập phương đầu tiên là một số chính phương với mọi $n$, nhưng tổng của $n$ số chính phương đầu tiên là một số chính phương chỉ khi $n = 1$ và $n = 24$. Điều này có làm bạn ngạc nhiên không?
