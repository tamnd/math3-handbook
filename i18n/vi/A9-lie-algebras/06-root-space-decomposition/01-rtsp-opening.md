---
title: "Đường chéo của sl_3"
source: content/A9-lie-algebras/06-root-space-decomposition/01-rtsp-opening.md
source_hash: "2e7aaadd"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với đại số có hình mà cả chương mô phỏng.

## Sáu vectơ riêng cho mọi ma trận đường chéo

Cho $H$ là không gian các ma trận đường chéo $h = \operatorname{diag}(h_1, h_2, h_3)$ với $h_1 + h_2 + h_3 = 0$. Nó có số chiều $2$. Theo @eq:lalg-matrix-units,
$$ [h, E_{ij}] = (h_i - h_j)E_{ij}, \qquad [h, h'] = 0 \quad \text{với } h, h' \in H . $$ {#eq:rtsp-diagonal}
Vậy $E_{ij}$ là một vectơ riêng của $\operatorname{ad} h$ cho mọi $h \in H$ cùng một lúc. Trị riêng thay đổi theo $h$, và nó thay đổi một cách tuyến tính. Nó là giá trị tại $h$ của hàm $\varepsilon_i - \varepsilon_j \in H^*$. Với $i \neq j$ sáu hàm này khác nhau, và không hàm nào bằng $0$. Vậy
$$ \mathfrak{sl}_3 = H \oplus \mathbb{C}E_{12} \oplus \mathbb{C}E_{13} \oplus \mathbb{C}E_{23} \oplus \mathbb{C}E_{21} \oplus \mathbb{C}E_{31} \oplus \mathbb{C}E_{32}, $$ {#eq:rtsp-sl3}
với $8 = 2 + 6$. Không gian $H$ là phần mà trên đó cả $H$ tác động bằng $0$. @fig:rtsp-matrix-positions cho thấy hàm nào thuộc về vị trí nào của ma trận.

::: figure fig:rtsp-matrix-positions {fig=a9-rtsp-matrix-positions width=0.7}
Chín vị trí của một ma trận $3 \times 3$. Một vị trí $(i, j)$ nằm ngoài đường chéo mang hàm $\varepsilon_i - \varepsilon_j$. Ba sắc độ ở phía trên đường chéo trở lại ở phía dưới cho các hàm đối. Các vị trí trên đường chéo thuộc về $H$.
:::

Không phải mọi phần tử của $H$ đều đủ cho cách tách này. Với $h = \operatorname{diag}(1, 0, -1)$ cả $E_{12}$ và $E_{23}$ có trị riêng $1$, nên không gian riêng của $\operatorname{ad} h$ ứng với $1$ là một mặt phẳng. Phần tử $\operatorname{diag}(1, -1, 0)$ phân biệt hai ma trận này, với các trị riêng $2$ và $-1$. Các hàm trên cả $H$ phân biệt cả sáu.

## Các hàm biết gì về các móc

Sáu hàm này đã chứa một phần lớn của phép nhân của $\mathfrak{sl}_3$. Ví dụ, $[E_{12}, E_{23}] = E_{13}$, và $(\varepsilon_1 - \varepsilon_2) + (\varepsilon_2 - \varepsilon_3) = \varepsilon_1 - \varepsilon_3$. Ngoài ra $[E_{12}, E_{13}] = 0$, và tổng $2\varepsilon_1 - \varepsilon_2 - \varepsilon_3$ không phải là một trong sáu hàm. Móc $[E_{12}, E_{21}] = \operatorname{diag}(1, -1, 0)$ nằm trong $H$, và hai hàm có tổng bằng $0$. Trong mỗi trường hợp, móc đi đến vị trí mà tổng gọi tên, hoặc nó bằng $0$.

::: example ex:rtsp-values (Sáu giá trị cho một ma trận)
Cho $h = \operatorname{diag}(2, 1, -3)$. Các giá trị của sáu hàm tại $h$ là $h_1 - h_2 = 1$, $h_2 - h_3 = 4$ và $h_1 - h_3 = 5$, cùng các số đối của chúng. Vậy đa thức đặc trưng của $\operatorname{ad} h$ trên $\mathfrak{sl}_3$ là $t^2(t^2 - 1)(t^2 - 16)(t^2 - 25)$. Nhân tử $t^2$ đến từ $H$. Các nhân tử khác đi thành cặp, vì cùng với $\varepsilon_i - \varepsilon_j$ hàm đối của nó cũng xuất hiện. Hệ thức $1 + 4 = 5$ là tổng ở trên.
:::

## Các câu hỏi

Có phải mọi đại số Lie nửa đơn trên $\mathbb{C}$ đều có một đại số con $H$ và một cách tách như trong @eq:rtsp-sl3? Nếu có, thì tập các hàm có thể là gì? Lục giác có ba tính chất mà ta có thể kiểm tra trong trường hợp tổng quát.

- Cùng với mỗi hàm, hàm đối của nó cũng xuất hiện, và không có bội nào khác.
- Mỗi hàm thuộc về một đường thẳng trong $L$.
- Lục giác biến thành chính nó dưới phép phản xạ qua đường thẳng trực giao với mỗi vectơ trong sáu vectơ.

Các Mục 6.2 đến 6.4 dựng $H$, và các Mục 6.5 đến 6.8 chứng minh ba tính chất cho mọi $L$.

::: check chk:rtsp-opening
1. Những hàm nào trong sáu hàm có giá trị $3$ tại $h = \operatorname{diag}(2, -1, -1)$?
2. Tìm $[E_{13}, E_{32}]$ và $[E_{13}, E_{21}]$, và so sánh chúng với các tổng của các hàm.
3. Có bao nhiêu hàm $\varepsilon_i - \varepsilon_j$ với $i \neq j$ cho $\mathfrak{sl}_n$? Kiểm tra rằng số các hàm và số chiều của $H$ có tổng là $n^2 - 1$.
:::
