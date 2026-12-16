---
title: Bài tập
source: content/D11-olympiad-combinatorics/08-colouring-tiling/exercises.md
source_hash: "8fe9f309"
translator: agent
reviewed_by: ""
---

::: exercise exr:tile-two-cells {level=1}
Bảng nào trong các bảng sau lát được bằng domino? (a) Bảng $8 \times 8$ bớt các ô $(0, 0)$ và $(3, 4)$. (b) Bảng $8 \times 8$ bớt các ô $(0, 0)$ và $(3, 5)$. (c) Bảng $7 \times 7$ bớt ô $(0, 1)$.
:::

::: exercise exr:tile-odd-tour {level=1}
(a) Một quân xe đi trên một bảng có số ô lẻ, mỗi lần một ô theo hàng hoặc cột. Chứng minh rằng nó không thể thăm mọi ô một lần và trở về điểm xuất phát bằng một bước nữa. (b) Chứng minh rằng bảng $5 \times 5$ không có hành trình khép kín nào của quân mã.
:::

::: exercise exr:tile-ten-by-ten {level=1}
(a) Bảng $10 \times 10$ có lát được bằng các thanh $1 \times 4$ không? (b) Nó có lát được bằng các tetromino chữ T không? (c) Bảng $10 \times 12$ có lát được bằng các viên gạch $2 \times 4$ không?
:::

::: exercise exr:tile-five-tetrominoes {level=1}
Lấy năm tetromino của @chk:tile-polyominoes, mỗi loại một mảnh: thanh, hình vuông, chữ T, chữ L và chữ S. Chúng có tổng cộng 20 ô. Chứng minh rằng chúng không lát được bảng $4 \times 5$. Dùng cách tô màu bàn cờ vua.
:::

::: exercise exr:tile-tromino-four {level=1}
Dùng chứng minh của @thm:tile-tromino để lát bảng $4 \times 4$ bớt ô $(1, 2)$ bằng các tromino chữ L. Liệt kê các ô của mỗi tromino.
:::

::: exercise exr:tile-two-by-ten {level=1}
Tìm $T(2, n)$ với $n = 1, \dots, 10$. Có bao nhiêu cách lát bảng $2 \times 10$ không dùng quân domino dọc nào? Có bao nhiêu cách dùng đúng hai quân domino dọc?
:::

::: exercise exr:tile-three-table {level=1}
Dùng các hệ thức truy hồi của @prop:tile-three-by-n để tìm $f(n)$ và $g(n)$ với $n \le 10$. Kiểm tra rằng $g(n) = 0$ với $n$ chẵn và $f(n) = 0$ với $n$ lẻ, và giải thích cả hai sự kiện bằng cách đếm ô.
:::

::: exercise exr:tile-five-by-five {level=2}
Chứng minh rằng bảng $5 \times 5$ bớt một ô lát được bằng domino khi và chỉ khi ô bị bỏ có màu tối, tức là khi $x + y$ chẵn. Dùng một đường đi qua mọi ô, đi dọc các hàng, lần lượt từ trái sang phải và từ phải sang trái.
:::

::: exercise exr:tile-monomino-build {level=2}
Lát bảng $8 \times 8$ bằng 21 thanh $1 \times 3$ và một ô đơn tại $(2, 2)$, như @ex:tile-monomino đã hứa. Bắt đầu với khối $5 \times 5$ gồm các ô $(x, y)$ với $x, y \le 4$. Giải thích vì sao khi đó ba vị trí còn lại cũng được.
:::

::: exercise exr:tile-replace {level=2}
Một sàn nhà hình chữ nhật được phủ bằng các viên gạch thuộc hai loại, hình vuông $2 \times 2$ và thanh $1 \times 4$, có thể nằm theo hướng nào cũng được. Một viên gạch bị vỡ, và viên gạch dự phòng duy nhất thuộc loại kia. Chứng minh rằng không thể phủ lại sàn với viên gạch dự phòng thay cho viên bị vỡ. Xét các ô $(x, y)$ với $x$ và $y$ đều chẵn.
:::

::: exercise exr:tile-l-tetromino {level=2}
Một tetromino chữ L là một thanh ba ô cùng một ô nữa bên cạnh một đầu, tạo thành một góc vuông. Chứng minh rằng nếu bảng $m \times n$ lát được bằng các tetromino chữ L, thì $8$ chia hết $mn$. Tô các cột, hoặc các hàng, lần lượt tối và sáng.
:::

::: exercise exr:tile-seven-monomino {level=2}
Bảng $7 \times 7$ được lát bằng 16 thanh $1 \times 3$ và một ô đơn. (a) Dùng phương pháp của @ex:tile-monomino để chứng minh rằng ô đơn là một trong chín ô $(x, y)$ với $x$ và $y$ thuộc $\{0, 3, 6\}$. (b) Tìm các cách lát với ô đơn tại $(0, 0)$ và tại $(3, 3)$.
:::

::: exercise exr:tile-four-by-n {level=2 compute=true}
Dùng chương trình `examples/D11/tiling` để tìm $T(4, n)$ với $n \le 10$. Kiểm tra rằng $a_n = T(4, n)$ thỏa $a_n = a_{n-1} + 5 a_{n-2} + a_{n-3} - a_{n-4}$ với $4 \le n \le 10$. Sau đó tìm $T(5, 10)$, $T(6, 6)$ và $T(8, 8)$, và đối chiếu hai giá trị cuối với @eq:tile-kasteleyn.
:::

::: exercise exr:tile-three-closed {level=2}
Đặt $t_k = T(3, 2k)$. Dùng $t_k = 4 t_{k-1} - t_{k-2}$ với $t_0 = 1$ và $t_1 = 3$ để chứng minh rằng
$$ t_k = \frac{(3 + \sqrt3)(2 + \sqrt3)^k + (3 - \sqrt3)(2 - \sqrt3)^k}{6}. $$
Kiểm tra công thức với $k = 2$, và giải thích vì sao $t_k$ là số nguyên gần nhất với $(3 + \sqrt3)(2 + \sqrt3)^k / 6$.
:::

::: exercise exr:tile-kasteleyn-two {level=2}
Với $m = 2$, công thức @eq:tile-kasteleyn trở thành $T(2, n) = \prod_{k=1}^{\lceil n/2 \rceil} \left(1 + 4 \cos^2 \frac{\pi k}{n + 1}\right)$. Kiểm tra nó với $n = 1, 2, 3, 4$ bằng tính toán chính xác. Với $n = 4$, dùng $\cos \frac{\pi}{5} = \frac{1 + \sqrt5}{4}$ và $\cos \frac{2\pi}{5} = \frac{\sqrt5 - 1}{4}$.
:::

::: exercise exr:tile-gomory-general {level=3}
Cho $m \ge 2$ chẵn và $n \ge 2$. Chứng minh rằng bảng $m \times n$ có một đường đi khép kín qua mọi ô bằng các bước giữa các ô láng giềng. Suy ra rằng bảng bớt một ô tối và một ô sáng lát được bằng domino.
:::

::: exercise exr:tile-tromino-five {level=3}
Chứng minh rằng bảng $5 \times 5$ bớt ô $(x, y)$ lát được bằng các tromino chữ L khi và chỉ khi $x$ và $y$ đều chẵn. Với điều kiện cần, xét chín ô có cả hai tọa độ chẵn. Với điều kiện đủ, dùng các phép đối xứng của bảng để quy về ba ô.
:::

::: exercise exr:tile-integer-side-complex {level=3}
Đưa ra một chứng minh thứ hai của @thm:tile-integer-side với trọng số phức $f(x, y) = e^{2\pi i (x + y)}$. Chứng minh rằng tích phân của $f$ trên một hình chữ nhật $[a, b] \times [c, d]$ bằng 0 khi và chỉ khi $b - a$ hoặc $d - c$ là số nguyên.
:::

::: exercise exr:tile-bars-box {level=3}
Một hộp gồm $a \times b \times c$ khối lập phương đơn vị được lấp đầy bằng các thanh $1 \times 1 \times k$ khối lập phương, theo ba hướng. Chứng minh rằng $k$ chia hết $a$, $b$ hoặc $c$. Dùng trọng số $\omega^{x + y + z}$ của @sec:tile-weights.
:::

::: exercise exr:tile-l-tetromino-sufficient {level=3}
Chứng minh rằng với $m, n \ge 2$, bảng $m \times n$ lát được bằng các tetromino chữ L khi và chỉ khi $8$ chia hết $mn$. Dùng @exr:tile-l-tetromino, các cách lát bảng $2 \times 4$ và bảng $3 \times 8$, và sự kiện rằng mọi số nguyên $m \ge 2$ là tổng của các số 2 và 3.
:::

::: exercise exr:tile-hooks {level=4 source=imo2004}
Một hình móc câu là một hình gồm sáu ô: một hàng ba ô, thêm một ô dưới mỗi đầu của hàng, và thêm một ô dưới ô bên trái trong hai ô đó. Các phép xoay và phép đối xứng của một hình móc câu cũng là hình móc câu. Tìm mọi bảng $m \times n$ lát được bằng các hình móc câu. Đây là Bài 3 của kỳ thi Olympic Toán học Quốc tế lần thứ 45, tổ chức tại Athens năm 2004.
:::

## Cùng trao đổi

- Một cách tô màu chứng minh rằng một cách lát không tồn tại, và một phép xây dựng chứng minh rằng có một cách lát. Hãy cùng một người bạn thảo luận xem nửa nào khó hơn trong @prop:tile-solitaire, trong @thm:tile-tromino và trong @exr:tile-tromino-five, và vì sao.
- Hãy giảng bàn cờ bị cắt góc của @ex:tile-mutilated và sau đó @thm:tile-gomory cho một người bạn với một bàn cờ thật và hai đồng xu. Để bạn của bạn đặt các đồng xu, và cùng nhau vẽ đường đi khép kín.
- Một dự án nhỏ: mở rộng chương trình `examples/D11/tiling` để đếm các cách lát của một bảng có một số ô bị bỏ. Tìm số cách lát bằng domino của bảng $8 \times 8$ bớt hai ô khác màu, với một vài lựa chọn của các ô. Sau đó so sánh các số đếm với $T(8, 8)$.
