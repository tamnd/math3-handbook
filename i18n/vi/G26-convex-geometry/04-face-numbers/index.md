---
title: "Dàn các mặt và số các mặt"
source: content/G26-convex-geometry/04-face-numbers/index.md
source_hash: "c684d33c"
translator: agent
reviewed_by: ""
---

Một hình lập phương có $8$ đỉnh, $12$ cạnh và $6$ mặt hình vuông, và $8 - 12 + 6 = 2$. Chương này hỏi các số đếm như vậy có thể là những số nào. Các mặt của một đa diện lồi, sắp theo quan hệ bao hàm, lập thành một dàn hữu hạn. Mỗi đoạn trong dàn này lại là dàn các mặt của một đa diện lồi, và phép lấy cực lật ngược dàn. Các sự kiện này cho phép ta quy nạp theo số chiều.

Công cụ chính thứ nhất là thứ tự bóc vỏ. Đi theo một đường thẳng qua một đa diện lồi ra tới vô cùng rồi quay lại từ phía bên kia, ta gặp các siêu phẳng của các mặt tối đa theo một thứ tự. Bruggesser và Mani đã chứng minh rằng thứ tự này dựng biên của đa diện lồi từng mặt tối đa một. Mỗi mặt tối đa mới cắt các mặt tối đa trước nó theo một phần được dựng theo cùng cách đó, với số chiều nhỏ hơn một. Hệ thức Euler $\sum_i (-1)^i f_i = 1 - (-1)^d$ suy ra bằng quy nạp, và ngoài nó không có hệ thức tuyến tính nào đúng cho mọi đa diện lồi có cùng số chiều.

Công cụ thứ hai là một hàm tuyến tính tổng quát trên một đa diện đơn. Tại mỗi đỉnh, ta đếm các cạnh đi xuống. Số $h_i$ các đỉnh có $i$ cạnh đi xuống không phụ thuộc vào hàm, và $h_i = h_{d-i}$. Với các số này ta chứng minh định lý chặn trên của McMullen: trong các đa diện lồi có số chiều $d$ và có $n$ đỉnh, đa diện cyclic có nhiều mặt nhất ở mỗi số chiều.

Trong số chiều $3$, ta tìm mọi bộ ba $(V, E, F)$ của các đa diện lồi. Chương này kết thúc với đồ thị của một đa diện lồi: định lý Balinski về tính liên thông của đồ thị, và chứng minh của Kalai rằng đồ thị của một đa diện đơn xác định mọi mặt của nó.

::: figure fig:fltc-region {fig=g26-fltc-region width=0.8}
Các cặp $(V, F)$ gồm số đỉnh và số mặt tối đa của các đa diện lồi có số chiều $3$, với $V, F \le 12$. Mỗi chấm đánh dấu một cặp có xảy ra. Các chấm lấp đầy miền giữa hai đường thẳng $F = 2V - 4$ và $V = 2F - 4$, và tại mỗi chấm ta có $E = V + F - 2$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm dàn các mặt và f-vectơ của một đa diện lồi nhỏ, và dùng các đoạn và phép lấy cực để nghiên cứu dàn này;
- sắp các mặt tối đa của một đa diện lồi theo một thứ tự bóc vỏ theo đường thẳng, và chứng minh hệ thức Euler bằng quy nạp;
- tính h-vectơ của một đa diện đơn hoặc một đa diện đơn hình từ một hàm tuyến tính, và dùng các hệ thức Dehn-Sommerville;
- quyết định những bộ ba $(V, E, F)$ nào là số đếm của một đa diện lồi có số chiều $3$;
- tìm các mặt tối đa của một đa diện cyclic bằng điều kiện chẵn Gale, và tính f-vectơ của nó;
- phát biểu và chứng minh định lý chặn trên, và phát biểu g-định lý;
- chứng minh định lý Balinski, và dựng lại một đa diện đơn từ đồ thị của nó.

## Kiến thức cần có

Từ Chương 1 của sách này bạn cần bao afin và số chiều (@def:cvxh-affine-hull), phần trong tương đối (@def:cvxh-relative-interior, @prop:cvxh-relative-interior) và các tổ hợp lồi (@prop:cvxh-combinations). Từ Chương 2 bạn cần hàm tựa và các mặt $F(K, u)$ (@def:cbod-support-function).

Từ Chương 3 bạn cần định lý chính (@thm:pltp-main), các mặt và các hàng của chúng (@def:pltp-face, @lem:pltp-normal-cone, @prop:pltp-faces) và các mặt tối đa (@thm:pltp-facets). Bạn cũng cần đa diện cực và các mặt của nó (@thm:pltp-polar, @prop:pltp-polar-faces), đa diện đơn và đa diện đơn hình (@def:pltp-simple, @prop:pltp-simple-simplicial), các gờ (@prop:pltp-ridge), đa diện hoán vị (@prop:pltp-permutahedron) và các mặt tối đa của đa diện chữ thập (@exr:pltp-cross-facets).

Từ A1 bạn cần hạng của một ma trận (@def:rank) và ma trận Vandermonde (@prop:lsq-vandermonde). Từ F1 bạn cần phép quy nạp và các hệ số nhị thức (@def:binomial-coefficient, @thm:binomial-theorem).
