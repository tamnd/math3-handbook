---
title: Các hàm tách các tập đóng
source: content/N3-real-analysis/05-continuous-maps/06-mcont-urysohn.md
source_hash: "023cea24"
translator: agent
reviewed_by: ""
---

Trên một không gian mêtric có nhiều hàm thực liên tục. Các hàm khoảng cách của @ex:mcont-distance là liên tục, và chúng có thể được kết hợp thành các hàm có giá trị cho trước trên các tập cho trước. Mục này dựng một hàm liên tục bằng $0$ trên một tập đóng và bằng $1$ trên một tập đóng khác.

Điểm xuất phát là khoảng cách tới một tập. Theo định nghĩa của bao đóng (@def:mtop-closure), $d(x, A) = 0$ khi và chỉ khi $x \in \overline{A}$. Vậy với một tập đóng $A$,
$$ d(x, A) = 0 \quad \text{khi và chỉ khi} \quad x \in A . $$ {#eq:mcont-zero-set}

::: proposition prop:mcont-urysohn (Một hàm tách hai tập đóng)
Cho $A$ và $B$ là hai tập đóng khác rỗng rời nhau của một không gian mêtric $X$, và đặt
$$ g(x) = \frac{d(x, A)}{d(x, A) + d(x, B)} , \qquad x \in X . $$
Khi đó $g$ là một ánh xạ liên tục từ $X$ vào $[0, 1]$, với $g(x) = 0$ khi và chỉ khi $x \in A$ và $g(x) = 1$ khi và chỉ khi $x \in B$.
:::

::: proof
Mẫu số dương tại mỗi điểm: nếu $d(x, A) + d(x, B) = 0$, thì cả hai khoảng cách đều bằng $0$, và theo @eq:mcont-zero-set điểm $x$ nằm trong $A \cap B$, mà tập này rỗng. Tử số và mẫu số liên tục theo @ex:mcont-distance, nên $g$ liên tục theo @prop:mcont-composition. Các giá trị nằm trong $[0, 1]$ vì tử số nhiều nhất bằng mẫu số. Cuối cùng, $g(x) = 0$ khi và chỉ khi $d(x, A) = 0$, và $g(x) = 1$ khi và chỉ khi $d(x, B) = 0$. Theo @eq:mcont-zero-set, đây là các điểm của $A$ và của $B$.
:::

::: lean prop:mcont-urysohn
:::

@fig:mcont-urysohn cho thấy các đường mức của $g$ với một hình vuông $A$ và một hình tròn $B$ của mặt phẳng. Hàm $a + (b - a) g$ liên tục, bằng $a$ trên $A$ và bằng $b$ trên $B$, với hai số $a$ và $b$ bất kỳ.

::: figure fig:mcont-urysohn {fig=n3-mcont-urysohn width=0.95}
Các đường mức của $g(x) = d(x, A)/(d(x, A) + d(x, B))$ với một hình vuông đóng $A$ và một hình tròn đóng $B$ của mặt phẳng, tại các giá trị $0.1$, $0.2$, $0.5$, $0.8$ và $0.9$. Hàm bằng $0$ trên $A$ và bằng $1$ trên $B$. Ở xa cả hai tập, nó gần $\tfrac12$, vì khi đó hai khoảng cách gần bằng nhau.
:::

Các hàm loại này mang tên Pavel Urysohn, người đã chứng minh rằng chúng tồn tại trên một lớp không gian rộng hơn, nơi không có sẵn mêtric nào. Khi đó chứng minh khó hơn nhiều. Trong một không gian mêtric, khoảng cách biến nó thành một công thức.

## Hệ quả

Mệnh đề và @eq:mcont-zero-set cho ba tính chất của các tập đóng của một không gian mêtric.

::: corollary cor:mcont-closed-sets (Các tập đóng của một không gian mêtric)
Cho $X$ là một không gian mêtric.

1. Mỗi tập đóng $A$ của $X$ là tập không điểm $\{ x : f(x) = 0 \}$ của một hàm liên tục $f \colon X \to [0, \infty)$.
2. Mỗi tập đóng $A$ là giao của đếm được các tập mở $U_n = \{ x : d(x, A) < 1/n \}$.
3. Hai tập đóng rời nhau $A$ và $B$ nằm trong hai tập mở rời nhau $U \supseteq A$ và $V \supseteq B$.
:::

::: proof
1. Lấy $f(x) = d(x, A)$ khi $A$ khác rỗng, và $f = 1$ khi $A$ rỗng.
2. Mỗi $U_n$ là mở theo @thm:mcont-open-preimage và chứa $A$. Một điểm nằm trong mọi $U_n$ có $d(x, A) = 0$, nên nó nằm trong $A$ theo @eq:mcont-zero-set.
3. Khi $A$ hoặc $B$ rỗng, lấy $U = A$ và $V = X$, hoặc ngược lại. Trong trường hợp còn lại, lấy $U = \{ g < \tfrac12 \}$ và $V = \{ g > \tfrac12 \}$, với $g$ từ @prop:mcont-urysohn. Cả hai đều mở theo @thm:mcont-open-preimage, và chúng rời nhau.
:::

::: lean cor:mcont-closed-sets
:::

Phần 2 nói rằng mỗi tập đóng là một giao đếm được của các tập mở. Lấy phần bù, mỗi tập mở là một hợp đếm được của các tập đóng. Chương 9 và Chương 13 quay lại các tập thuộc những loại này.

Một hàm liên tục trên một tập $A \subseteq X$ không nhất thiết thác triển được thành một hàm liên tục trên $X$ khi $A$ không đóng. Ví dụ, hàm $\sin(1/x)$ trên $(0, 1]$ không có thác triển liên tục lên $[0, 1]$. Trên một tập đóng, mỗi hàm thực liên tục bị chặn thác triển được lên toàn không gian với cùng các chặn. Đây là định lý Tietze, và @exr:mcont-tietze chứng minh nó từ @prop:mcont-urysohn.

::: check chk:mcont-urysohn
1. Với $A = \{ 0 \}$ và $B = \{ 1 \}$ trong $\mathbb{R}$, viết $g$ của @prop:mcont-urysohn thành một công thức trên mỗi khoảng $(-\infty, 0]$, $[0, 1]$ và $[1, \infty)$.
2. Cho $A$ là tập các số nguyên. Tìm một hàm liên tục trên $\mathbb{R}$ có tập không điểm là $A$, không dùng khoảng cách.
3. Tìm một hàm liên tục $f \colon \mathbb{R}^2 \to [0, 1]$ với $f = 0$ trên trục $x$ và $f = 1$ trên hypebol $xy = 1$. Một hàm $f$ như vậy có thể liên tục đều không?
:::
