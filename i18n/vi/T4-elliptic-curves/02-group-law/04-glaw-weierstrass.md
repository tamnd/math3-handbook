---
title: Phương trình Weierstrass
source: content/T4-elliptic-curves/02-group-law/04-glaw-weierstrass.md
source_hash: "6143f955"
translator: agent
reviewed_by: ""
---

Mục này nghiên cứu dạng đầy đủ của @sec:glaw-formulas, dạng dùng được trong mọi đặc số. Nó gắn với phương trình các đại lượng quyết định khi nào đường cong không kỳ dị.

## Phương trình tổng quát

::: definition def:glaw-weierstrass (Phương trình Weierstrass)
Cho $K$ là một trường. Một **phương trình Weierstrass** trên $K$ là một phương trình
$$ y^2 + a_1xy + a_3y = x^3 + a_2x^2 + a_4x + a_6 $$ {#eq:glaw-weierstrass}
với $a_1, a_2, a_3, a_4, a_6 \in K$. Dạng xạ ảnh của nó là
$$ y^2z + a_1xyz + a_3yz^2 = x^3 + a_2x^2z + a_4xz^2 + a_6z^3 . $$
Ta viết phương trình này là $[a_1, a_2, a_3, a_4, a_6]$.
:::

Đường thẳng $z = 0$ chỉ cắt đường cong tại $O = [0 : 1 : 0]$, ba lần, và đạo hàm theo $z$ tại $O$ bằng 1. Vậy $O$ là một điểm uốn không kỳ dị của mọi phương trình Weierstrass.

## Hoàn thành bình phương và lập phương

Cho đặc số của $K$ khác 2. Đặt $\eta = 2y + a_1x + a_3$. Khi đó $\eta^2 = 4y^2 + 4y(a_1x + a_3) + (a_1x + a_3)^2$, và @eq:glaw-weierstrass biến hai số hạng đầu thành $4(x^3 + a_2x^2 + a_4x + a_6)$. Vậy
$$ \eta^2 = 4x^3 + b_2x^2 + 2b_4x + b_6 , $$ {#eq:glaw-square}
với
$$ b_2 = a_1^2 + 4a_2 , \qquad b_4 = 2a_4 + a_1a_3 , \qquad b_6 = a_3^2 + 4a_6 . $$
Cho đặc số cũng khác 3. Phép thế $x = x' - b_2/12$ khử số hạng $b_2x^2$. Để giữ các số nguyên, viết $x = (X - 3b_2)/36$ và $\eta = Y/108$. Khi đó @eq:glaw-square trở thành
$$ Y^2 = X^3 - 27c_4X - 54c_6 , $$ {#eq:glaw-short-from-long}
với
$$ c_4 = b_2^2 - 24b_4 , \qquad c_6 = -b_2^3 + 36b_2b_4 - 216b_6 . $$
@exr:glaw-xy-weierstrass thực hiện việc này cho $y^2 + xy = x^3 - 1$.

## Biệt thức

Ta cần thêm một đại lượng. Đặt
$$ b_8 = a_1^2a_6 + 4a_2a_6 - a_1a_3a_4 + a_2a_3^2 - a_4^2 . $$

::: definition def:glaw-discriminant (Biệt thức và các đại lượng b và c)
Với phương trình Weierstrass $[a_1, a_2, a_3, a_4, a_6]$, các đại lượng $b_2, b_4, b_6, b_8$ và $c_4, c_6$ là các đa thức theo các $a_i$ cho ở trên. **Biệt thức của phương trình Weierstrass** là
$$ \Delta = -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6 . $$ {#eq:glaw-delta}
:::

Đây là các đa thức theo các $a_i$ với hệ số nguyên, nên chúng có nghĩa trên mọi trường. Một trang tính toán đại số xác nhận hai đồng nhất thức:
$$ 4b_8 = b_2b_6 - b_4^2 , \qquad 1728\Delta = c_4^3 - c_6^2 . $$ {#eq:glaw-identities}
Các đại lượng $b_i$ và $c_i$ có trọng số $i$, và $\Delta$ có trọng số 12. Với dạng rút gọn $[0, 0, 0, a, b]$, ta tìm được $c_4 = -48a$, $c_6 = -864b$ và $\Delta = -16(4a^3 + 27b^2)$.

Khi đặc số khác 2, viết @eq:glaw-square thành $\eta^2 = 4f(x)$ với $f$ đơn khởi. Khai triển trực tiếp cho $\Delta = 16 \operatorname{disc}(f)$, trong đó $\operatorname{disc}(f)$ là [[polynomial-discriminant|biệt thức của đa thức]] (@def:cgal-discriminant).

Các đường cong xuyên suốt của tập sách này có các giá trị sau.

| đường cong | $[a_1, a_2, a_3, a_4, a_6]$ | $c_4$ | $c_6$ | $\Delta$ |
|:---|:---|---:|---:|---:|
| $y^2 = x^3 - 2$ | $[0, 0, 0, 0, -2]$ | 0 | 1728 | $-1728$ |
| $y^2 = x^3 + 1$ | $[0, 0, 0, 0, 1]$ | 0 | $-864$ | $-432$ |
| $y^2 = x^3 - x$ | $[0, 0, 0, -1, 0]$ | 48 | 0 | 64 |
| $y^2 + y = x^3 - x$ | $[0, 0, 1, -1, 0]$ | 48 | $-216$ | 37 |
| $y^2 + xy = x^3 - 1$ | $[1, 0, 0, 0, -1]$ | 1 | 863 | $-431$ |

Với đường cong có chuẩn dẫn 37, $b_4 = -2$, $b_6 = 1$ và $\Delta = 64 - 27 = 37$.

## Các phương trình không kỳ dị

::: definition def:glaw-elliptic-curve (Đường cong eliptic trên một trường)
Một **đường cong eliptic trên một trường** $K$ là một phương trình Weierstrass trên $K$ mà đường cong xạ ảnh của nó không kỳ dị, cùng với điểm $O = [0 : 1 : 0]$ của nó. Nhóm $E(K)$ của nó là tập các điểm của đường cong có tọa độ trong $K$, với phép toán của @def:glaw-group.
:::

Định nghĩa của luật nhóm chỉ dùng các đường thẳng, điểm uốn $O$ và tính bất khả quy, nên nó có nghĩa với dạng đầy đủ. Tính kết hợp trong đặc số 2 và 3 không được @sec:glaw-associativity bao quát; xem [@silverman2009, Proposition III.3.4(e)].

::: theorem thm:glaw-nonsingular-delta (Biệt thức phát hiện các điểm kỳ dị)
Một phương trình Weierstrass trên $K$ không kỳ dị khi và chỉ khi $\Delta \neq 0$.
:::

::: proof
Vì $O$ không kỳ dị, chỉ các điểm afin là đáng xét, và ta có thể giả sử $K$ đóng đại số. Gọi $F$ là hiệu hai vế của @eq:glaw-weierstrass.

Cho đặc số khác 2. Trong tọa độ $(x, \eta)$, đường cong là $\eta^2 = 4f(x)$, và một điểm là kỳ dị đúng khi $\eta = 0$ và $x$ là một nghiệm kép của $f$. Một nghiệm như vậy tồn tại đúng khi $\Delta = 16\operatorname{disc}(f) = 0$.

Cho đặc số bằng 2. Khi đó $F_y = a_1x + a_3$ và $F_x = a_1y + x^2 + a_4$, vì $2 = 0$ và $3 = 1$ trong $K$. Rút gọn @eq:glaw-delta theo môđulô 2 cho $\Delta = a_1^4b_8 + a_3^4 + a_1^3a_3^3$, với $b_8 = a_1^2a_6 + a_1a_3a_4 + a_2a_3^2 + a_4^2$.

Nếu $a_1 = 0$ thì $\Delta = a_3^4$. Khi $a_3 \neq 0$, đạo hàm riêng $F_y = a_3$ không bao giờ triệt tiêu, và đường cong không kỳ dị. Khi $a_3 = 0$, lấy $x_0$ với $x_0^2 = a_4$, và $y_0$ với $y_0^2 = x_0^3 + a_2x_0^2 + a_4x_0 + a_6$. Khi đó $(x_0, y_0)$ là một điểm kỳ dị.

Nếu $a_1 \neq 0$ thì $F_y = 0$ và $F_x = 0$ có nghiệm duy nhất $x_0 = a_3/a_1$, $y_0 = (x_0^2 + a_4)/a_1$. Đường cong kỳ dị đúng khi $F(x_0, y_0) = 0$. Khai triển cho $a_1^6 F(x_0, y_0) = \Delta$ trong đặc số 2, và khẳng định được suy ra.
:::

Trong đặc số 2, dạng rút gọn có $a_1 = a_3 = 0$, nên $\Delta = 0$, trong khi $y^2 + y = x^3$ có $\Delta = 1$.

::: example ex:glaw-delta-f5 (Cùng một phương trình trên hai trường)
Trên $\mathbb{F}_5$, đường cong $y^2 = x^3 + x + 1$ có $\Delta = -496 \equiv 4$, nên nó là một đường cong eliptic, và @sec:glaw-fields tìm ra chín điểm của nó. Tiếp theo lấy $y^2 = x^3 + 2x + 2$. Trên $\mathbb{Q}$, nó có $\Delta = -16(32 + 108) = -2240 = -2^6 \cdot 5 \cdot 7$, khác 0. Trên $\mathbb{F}_5$, cùng phương trình đó có $\Delta = 0$. Thật vậy, $x^3 + 2x + 2 \equiv (x - 1)^2(x + 2) \pmod 5$. Chương 3 gọi 5 là một số nguyên tố có rút gọn xấu.
:::

## Thuật toán

::: algorithm alg:glaw-invariants (Các bất biến của một phương trình Weierstrass)
Đầu vào: các hệ số $a_1, a_2, a_3, a_4, a_6$ trong một trường $K$.
1. $b_2 \gets a_1^2 + 4a_2$; $b_4 \gets 2a_4 + a_1a_3$; $b_6 \gets a_3^2 + 4a_6$
2. $b_8 \gets a_1^2a_6 + 4a_2a_6 - a_1a_3a_4 + a_2a_3^2 - a_4^2$
3. $c_4 \gets b_2^2 - 24b_4$; $c_6 \gets -b_2^3 + 36b_2b_4 - 216b_6$
4. $\Delta \gets -b_2^2b_8 - 8b_4^3 - 27b_6^2 + 9b_2b_4b_6$
5. nếu $\Delta \neq 0$ thì $j \gets c_4^3/\Delta$ (@sec:glaw-j-invariant)
6. trả về $b_2, b_4, b_6, b_8, c_4, c_6, \Delta$ và $j$
:::

Các phương thức `Invariants` và `J` trong `examples/T4/ellcurve/invariants.go` thực hiện các bước này trên $\mathbb{Q}$ và $\mathbb{F}_p$. Các phép thử kiểm tra bảng ở trên và @eq:glaw-identities.

::: check chk:glaw-weierstrass
1. Hãy viết $y^2 + xy + y = x^3$ dưới dạng $[a_1, a_2, a_3, a_4, a_6]$ và tìm $b_2$, $b_4$, $b_6$.
2. Đường cong $y^2 = x^3 + 1$ có không kỳ dị trên $\mathbb{F}_3$ không?
3. Vì sao hệ số $a_5$ không xuất hiện?
:::
