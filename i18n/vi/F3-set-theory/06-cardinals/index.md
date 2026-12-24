---
title: Bản số và lực lượng của tích và hợp
source: content/F3-set-theory/06-cardinals/index.md
source_hash: "79175909"
translator: agent
reviewed_by: ""
---

Liệt kê các cặp số tự nhiên theo từng hình vuông: đầu tiên là $(0, 0)$, rồi ba cặp có thành phần lớn nhất là $1$, rồi năm cặp có thành phần lớn nhất là $2$, và cứ thế. Mỗi cặp nhận một vị trí, và mỗi vị trí nhận một cặp. Vậy có bao nhiêu số tự nhiên thì có bấy nhiêu cặp số tự nhiên. @fig:crd-opening cho thấy cách liệt kê trên hình vuông $5 \times 5$. Cùng thứ tự đó, trên các cặp của một số thứ tự đầu vô hạn bất kỳ, chứng minh rằng $\kappa \cdot \kappa = \kappa$ với mỗi bản số vô hạn $\kappa$.

::: figure fig:crd-opening {fig=f3-crd-opening width=0.55}
Thứ tự chính tắc trên $5 \times 5$. Đường đi nối các cặp theo thứ tự, và mỗi cặp mang vị trí của nó. Đường đi lấp đầy hình vuông $1 \times 1$, rồi $2 \times 2$, rồi $3 \times 3$, và cứ thế, trước khi rời mỗi hình vuông. Vậy hình vuông $n \times n$ chứa các vị trí từ $0$ đến $n^2 - 1$.
:::

F1 đã so sánh kích thước của các tập, nhưng không nói kích thước là gì. Chương này biến các kích thước thành các tập. Bản số của một tập là số thứ tự nhỏ nhất có kích thước đó, và các bản số là các số thứ tự đầu. Định lý Hartogs cho, với mỗi tập, một số thứ tự quá lớn để có thể đơn ánh vào tập đó, mà không dùng tiên đề chọn. Nhờ nó, các bản số vô hạn tạo thành một danh sách tăng duy nhất, các aleph $\aleph_0 < \aleph_1 < \aleph_2 < \dots$. Sau đó chương định nghĩa tổng, tích và lũy thừa của các bản số, chứng minh rằng tổng và tích của các bản số vô hạn là giá trị lớn nhất, và tính lực lượng của các tập trong giải tích. Mục cuối phát biểu cùng các sự kiện đó trong Lean.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra số thứ tự nào là bản số, và tìm bản số của một tập được sắp thứ tự tốt;
- chứng minh định lý Hartogs, và định nghĩa các aleph $\aleph_\alpha$ và các số thứ tự đầu $\omega_\alpha$;
- cộng, nhân và lấy lũy thừa các bản số, và dùng các luật của các phép toán này;
- chứng minh rằng $\kappa \cdot \kappa = \kappa$ với mỗi bản số vô hạn, và rằng $\kappa + \lambda = \kappa \cdot \lambda = \max(\kappa, \lambda)$ khi một trong hai là vô hạn và cả hai khác $0$;
- tính hàm ghép cặp của Cantor và thứ tự chính tắc của $\omega \times \omega$, bằng @alg:crd-cantor-pairing và @alg:crd-canonical-order;
- chặn lực lượng của một hợp các tập, và nói tiên đề chọn tham gia ở đâu;
- tìm lực lượng của $\mathbb{R}$, $\mathbb{R}^n$, $C(\mathbb{R})$ và $\mathbb{R}^{\mathbb{R}}$ dưới dạng các số beth;
- đọc các phát biểu Mathlib `Cardinal.mul_eq_self`, `Cardinal.power_def` và `Cardinal.mk_real`.

## Kiến thức cần có

Bạn cần các tập cùng lực lượng, định lý Schröder-Bernstein và định lý Cantor từ F1, Chương 10 (@def:equinumerous, @thm:schroeder-bernstein, @thm:cantor-power-set). Bạn cần số thứ tự và kiểu thứ tự từ Chương 3 (@def:wo-ordinal, @thm:wo-ordinal-type), và quy nạp và đệ quy siêu hạn từ Chương 4 (@thm:tfr-induction, @thm:tfr-recursion). Chương 5 cho các phép toán số thứ tự mà chương này đối chiếu với các phép toán bản số. Mục 6.8 dùng Lean của các chương trước.
