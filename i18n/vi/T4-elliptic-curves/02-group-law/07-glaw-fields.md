---
title: Nhóm trên các trường khác
source: content/T4-elliptic-curves/02-group-law/07-glaw-fields.md
source_hash: "51445981"
translator: agent
reviewed_by: ""
---

Luật nhóm chỉ dùng các phép toán của trường, nên mỗi trường cho một nhóm. Mục này xét các số thực, các số phức và các trường hữu hạn.

## Trường lớn hơn cho nhóm lớn hơn

Cho $K \subset L$ là các trường và $E$ là một đường cong eliptic trên $K$. Khi đó $E$ là một đường cong eliptic trên $L$, với cùng $\Delta \neq 0$, và $E(K) \subset E(L)$. Các công thức của @prop:glaw-formulas cho cùng một kết quả trong $K$ và trong $L$, nên $E(K)$ là một nhóm con của $E(L)$.

Với một đường cong trên $\mathbb{Q}$, điều này cho $E(\mathbb{Q}) \subset E(\mathbb{R}) \subset E(\mathbb{C})$, và trên $\mathbb{F}_p$ nó cho $E(\mathbb{F}_p) \subset E(\mathbb{F}_{p^n})$.

## Các điểm thực

Cho $E$ là $y^2 = x^3 + ax + b$ với $a, b \in \mathbb{R}$ và $\Delta \neq 0$, và đặt $f(x) = x^3 + ax + b$. Một điểm thực cần $f(x) \geq 0$, và dấu của $\Delta = 16\operatorname{disc}(f)$ cho biết số nghiệm thực của $f$.

- Nếu $\Delta < 0$ thì $f$ có một nghiệm thực $e$, và các điểm thực tạo thành một đường cong trên $[e, \infty)$.
- Nếu $\Delta > 0$ thì $f$ có các nghiệm thực $e_1 < e_2 < e_3$, và các điểm thực tạo thành một ôvan trên $[e_1, e_2]$ và một nhánh trên $[e_3, \infty)$.

Trong mặt phẳng xạ ảnh, nhánh cùng với $O$ tạo thành một đường cong đóng, nên $E(\mathbb{R})$ là một hoặc hai đường cong đóng (@fig:glaw-real). Ta viết $E^0(\mathbb{R})$ cho mảnh chứa $O$.

::: proposition prop:glaw-real-components (Các điểm thực)
Cho $E$ là $y^2 = x^3 + ax + b$ trên $\mathbb{R}$. Khi đó $E^0(\mathbb{R})$ là một nhóm con của $E(\mathbb{R})$. Nếu $\Delta < 0$ thì nó là toàn bộ $E(\mathbb{R})$. Nếu $\Delta > 0$ thì nó có chỉ số 2, và ôvan là lớp ghép còn lại của nó.
:::

::: proof
Với $\Delta < 0$ thì không có gì phải chứng minh, nên giả sử $\Delta > 0$. Bước chính là: một đường thẳng thực cắt ôvan tại 0 hoặc 2 điểm, tính cả bội.

Điều này rõ ràng với các đường thẳng đứng và với đường thẳng ở vô cực. Một đường thẳng $y = mx + c$ cắt $E$ tại các chỗ mà $g(x) = f(x) - (mx + c)^2$ triệt tiêu. Chọn $\xi$ với $e_2 < \xi < e_3$. Khi đó $g(\xi) \leq f(\xi) < 0$, trong khi $g(x) > 0$ với $x$ lớn. Vậy $g$ có một số lẻ nghiệm trong $(\xi, \infty)$, và đó là các điểm trên nhánh. Các nghiệm thực còn lại, gồm 1 hoặc 3 trừ đi một số lẻ, là các điểm trên ôvan.

Bây giờ cho $P, Q \in E^0(\mathbb{R})$. Đường thẳng qua chúng cắt ôvan tại 0 hoặc 2 điểm, nên $P * Q$ không nằm trên ôvan. Một phép đối xứng giữ nguyên từng mảnh, nên $P + Q$ và $-P$ nằm trong $E^0(\mathbb{R})$.

Cho $P$ nằm trên ôvan và $Q \in E^0(\mathbb{R})$. Đường thẳng qua chúng cắt ôvan tại $P$, nên cũng cắt tại $P * Q$, và $P + Q$ nằm trên ôvan. Ngược lại, với $P'$ trên ôvan, đường thẳng qua $P$ và $P'$ có điểm thứ ba nằm trong $E^0(\mathbb{R})$, nên $P + P' \in E^0(\mathbb{R})$. Với $P' = P$ điều này cho $2P \in E^0(\mathbb{R})$, nên $P' - P \in E^0(\mathbb{R})$, và chỉ số là 2.
:::

Còn có kết quả mạnh hơn: $E^0(\mathbb{R})$ đẳng cấu với nhóm đường tròn $\mathbb{R}/\mathbb{Z}$, và do đó
$$ E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \quad (\Delta < 0) , \qquad E(\mathbb{R}) \cong \mathbb{R}/\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z} \quad (\Delta > 0) . $$
Chứng minh đi qua các điểm phức, mà lưới của chúng được phép liên hợp phức biến thành chính nó; @exr:glaw-real-circles hoàn thiện chứng minh này.

::: figure fig:glaw-real {fig=t4-glaw-real width=0.95}
Trên: các điểm thực của $y^2 = x^3 - 2$, với $\Delta < 0$, tạo thành một mảnh, và nhóm là một đường tròn. Dưới: các điểm thực của $y^2 = x^3 - x$, với $\Delta > 0$, tạo thành nhánh $E^0(\mathbb{R})$ qua $O$ và một ôvan, và nhóm là hai đường tròn. Bên phải, mỗi nhóm được vẽ thành các đường tròn, với $O$ được đánh dấu và các điểm 2-xoắn được chỉ ra.
:::

Một nhóm con hữu hạn của $E(\mathbb{Q})$ nằm trong $E(\mathbb{R})$, nên nó là nhóm cyclic hoặc là tích của $\mathbb{Z}/2\mathbb{Z}$ với một nhóm cyclic. Với $y^2 = x^3 - x$, các điểm hữu tỉ $O$, $(0, 0)$, $(\pm 1, 0)$ tạo thành $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

## Các điểm phức

Trên $\mathbb{C}$, với $Y = 2y$ đường cong trở thành $Y^2 = 4x^3 - g_2x - g_3$ với $g_2^3 - 27g_3^2 = \Delta \neq 0$. Theo @thm:ell-uniformization có một lưới $\Lambda$ với các bất biến này, và $\Phi(z) = (\wp(z), \wp'(z))$ là một đẳng cấu nhóm lên đường cong (@prop:ell-torus-curve, @eq:ell-group-law). Vậy
$$ E(\mathbb{C}) \cong \mathbb{C}/\Lambda \cong \mathbb{R}/\mathbb{Z} \times \mathbb{R}/\mathbb{Z} . $$
Do đó các điểm có cấp chia hết $n$ của nó tạo thành một nhóm $\mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z}$, như Chương 8 chỉ ra chi tiết.

## Các điểm trên một trường hữu hạn

Trên $\mathbb{F}_p$ có $p$ giá trị của $x$, mỗi giá trị có nhiều nhất hai giá trị của $y$, nên $E(\mathbb{F}_p)$ là một nhóm abel hữu hạn có nhiều nhất $2p + 1$ phần tử. Nó là một tích của các nhóm cyclic (@thm:fab-structure), và Chương 6 chỉ ra rằng hai nhân tử là đủ.

::: example ex:glaw-f5-points (Chín điểm trên trường có năm phần tử)
Trên $\mathbb{F}_5$ lấy $y^2 = x^3 + x + 1$, một đường cong eliptic theo @ex:glaw-delta-f5. Các số chính phương trong $\mathbb{F}_5$ là $0$, $1 = (\pm 1)^2$ và $4 = (\pm 2)^2$.

| $x$ | 0 | 1 | 2 | 3 | 4 |
|:---|---:|---:|---:|---:|---:|
| $x^3 + x + 1$ | 1 | 3 | 1 | 1 | 4 |
| $y$ | $1, 4$ | không có | $1, 4$ | $1, 4$ | $2, 3$ |

Vậy có tám điểm afin, và cùng với $O$ nhóm có 9 phần tử.
:::

Một nhóm cấp 9 là $\mathbb{Z}/9\mathbb{Z}$ hoặc $\mathbb{Z}/3\mathbb{Z} \times \mathbb{Z}/3\mathbb{Z}$. Tiếp tuyến tại $P = (0, 1)$ có hệ số góc $1/2 = 3$ trong $\mathbb{F}_5$, nên $x_3 = 9 \equiv 4$ và $y_3 = -13 \equiv 2$. Tiếp tục như vậy,
$$ P = (0, 1), \; 2P = (4, 2), \; 3P = (2, 1), \; 4P = (3, 4), \; 5P = (3, 1), $$
$$ 6P = (2, 4), \; 7P = (4, 3), \; 8P = (0, 4), \; 9P = O . $$

::: proposition prop:glaw-f5-cyclic (Một nhóm cyclic cấp chín)
Nhóm của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ là nhóm cyclic cấp 9, sinh bởi $(0, 1)$.
:::

::: proof
Danh sách cho thấy $3P \neq O$ và $9P = O$, nên $P$ có cấp 9.
:::

Đường thẳng qua $P$ và $2P$ là $y = 4x + 1$. Trong năm điểm của nó trong $\mathbb{F}_5^2$, ba điểm nằm trên đường cong: $P$, $2P$ và $(2, 4) = 6P$. Vậy $P + 2P = -6P = 3P$. Trong lưới các thặng dư, đường thẳng đi ra ở cạnh trên và quay lại ở cạnh dưới (@fig:glaw-fp-grid).

::: figure fig:glaw-fp-grid {fig=t4-glaw-fp-grid width=0.7}
Chín điểm của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ trong lưới 5 nhân 5 các thặng dư, được ghi nhãn bằng các bội của $P = (0, 1)$. Đường thẳng $y = 4x + 1$ qua $P$ và $2P$ quấn quanh lưới, và điểm thứ ba của nó trên đường cong là $6P = (2, 4)$.
:::

Tệp thử của `ellcurve` kiểm tra rằng có chín điểm và mọi tổng đều nằm trên đường cong. Nó cũng so các bội của $(0, 1)$ với một danh sách tới $9P = O$. Chương 7 dùng các nhóm $E(\mathbb{F}_p)$ cho mật mã học và cho phân tích thừa số.

::: check chk:glaw-fields
1. Với $y^2 = x^3 + 1$, $E(\mathbb{R})$ có bao nhiêu thành phần?
2. Trên $\mathbb{F}_5$, tính $P + 8P$ với $P = (0, 1)$ trên $y^2 = x^3 + x + 1$ mà không dùng các công thức.
3. Vì sao một đường cong trên $\mathbb{F}_p$ có nhiều nhất $2p + 1$ điểm?
:::
