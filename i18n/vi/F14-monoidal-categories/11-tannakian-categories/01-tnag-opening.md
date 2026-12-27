---
title: "Mỗi đại số một nhóm"
source: content/F14-monoidal-categories/11-tannakian-categories/01-tnag-opening.md
source_hash: "b9d8fdee"
translator: agent
reviewed_by: ""
---

Một ma trận với bốn hệ số $a, b, c, d$ thuộc $\operatorname{SL}_2$ nếu $ad - bc = 1$. Điều kiện này có nghĩa với các hệ số trong bất kỳ vành giao hoán nào. Vậy $\operatorname{SL}_2$ là nhóm nào?

Cố định một trường $K$. Trong chương này, một đại số trên $K$ có tính kết hợp và có đơn vị, và $\mathsf{CAlg}_K$ là phạm trù các đại số giao hoán trên $K$ và các đồng cấu giữa chúng. Với $R$ trong $\mathsf{CAlg}_K$, gọi $\operatorname{SL}_2(R)$ là nhóm các ma trận $2 \times 2$ trên $R$ có định thức bằng 1. Đặt
$$ H = K[a, b, c, d] / (ad - bc - 1) . $$
Một đồng cấu đại số $H \to R$ là một cách chọn bốn phần tử của $R$ cho $a, b, c, d$ sao cho $ad - bc = 1$. Vậy
$$ \operatorname{SL}_2(R) = \operatorname{Hom}(H, R) $$ {#eq:tnag-sl2-points}
với tư cách là các tập hợp, trong đó Hom được lấy trong $\mathsf{CAlg}_K$. Chỉ một đại số $H$ lưu trữ tất cả các nhóm $\operatorname{SL}_2(R)$.

::: example ex:tnag-sl2 (Luật nhóm của $\operatorname{SL}_2$ viết trong đại số tương ứng)
Các phần tử $a, b, c, d$ của $H$ là các hàm: $a(g)$ là hệ số của ma trận $g$ ở hàng 1 và cột 1. Phép nhân ma trận nói rằng $a(gh) = a(g) a(h) + b(g) c(h)$. Ta viết vế phải thành một phần tử của $H \otimes H$, với các hàm của $g$ ở bên trái và các hàm của $h$ ở bên phải. Cách viết này cho ta *phép đối nhân*:
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$ {#eq:tnag-sl2-coproduct}
Bốn phần tử này là các hệ số của tích của hai ma trận có định thức bằng 1 trên đại số giao hoán $H \otimes H$. Vậy $\Delta(a) \Delta(d) - \Delta(b) \Delta(c) = 1$, và $\Delta$ là một đồng cấu $H \to H \otimes H$. Ma trận đơn vị cho ta $\varepsilon(a) = \varepsilon(d) = 1$ và $\varepsilon(b) = \varepsilon(c) = 0$. Ma trận nghịch đảo cho ta ánh xạ đối cực $S(a) = d$, $S(b) = -b$, $S(c) = -c$, $S(d) = a$. Chẳng hạn, $\sum S(a_1) a_2 = S(a) a + S(b) c = da - bc = 1 = \varepsilon(a)$.
:::

Vậy $H$ là một đại số Hopf giao hoán, và ba ánh xạ của nó là phép nhân, phần tử trung hòa và phép lấy nghịch đảo của nhóm.

## Vì sao các điểm trên trường là không đủ

Lấy $K = \mathbb{F}_2$ và phạm trù các không gian $V = \bigoplus_n V_n$ hữu hạn chiều và phân bậc theo $\mathbb{Z}$. Một họ ánh xạ tuyến tính $\theta_V \colon V \to V$ tự nhiên và tương thích với $\otimes$ là một số $t_n$ trên mỗi bậc $n$, với $t_0 = 1$ và $t_{m + n} = t_m t_n$. Vậy $t_n = t^n$ với một phần tử khả nghịch $t$. Trên $\mathbb{F}_2$, phần tử khả nghịch duy nhất là $1$. Nhóm các họ này là nhóm tầm thường, còn phạm trù đang xét không phải là phạm trù các không gian vectơ.

Bây giờ cho $\theta_V$ là một ánh xạ $R$-tuyến tính của $V \otimes R$, với một đại số $R$. Cùng phép tính ấy cho $t \in R^\times$. Với một $R$ đủ lớn, nhóm $R^\times$ thấy được mọi bậc. Quy tắc $R \mapsto R^\times$ là một nhóm theo nghĩa của chương này. Không có nhóm hữu hạn nào cho ta phạm trù này, vì phạm trù này có vô hạn vật đơn.

Các nhóm mà ta cần được cho bởi các phương trình đa thức, như $\operatorname{SL}_2$, hoặc là giới hạn của các nhóm như thế. Các giới hạn này còn được gọi là *nhóm đại số xạ ảnh (pro-algebraic)*. Định lý chính ở @sec:tnag-main-theorem nói rằng không có nhóm nào khác xuất hiện.

::: check chk:tnag-opening
1. Kiểm tra $\sum S(b_1) b_2 = \varepsilon(b)$ trong $H$.
2. Nhóm $\operatorname{SL}_2(\mathbb{F}_2)$ có bao nhiêu phần tử? Những ma trận $1 + eN$ nào thuộc $\operatorname{SL}_2(\mathbb{F}_2[e])$, với $e^2 = 0$?
3. Tìm các họ $\theta$ của mục này khi $K = \mathbb{F}_3$.
:::
