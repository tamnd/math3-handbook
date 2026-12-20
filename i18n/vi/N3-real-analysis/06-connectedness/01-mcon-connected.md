---
title: Phép tách và tập liên thông
source: content/N3-real-analysis/06-connectedness/01-mcon-connected.md
source_hash: "64f2aa3a"
translator: agent
reviewed_by: ""
---

Một tập tách thành hai mảnh khi ta có thể đặt mỗi mảnh vào một tập mở riêng, không có điểm nào nằm trong cả hai. Mục này biến hình ảnh đó thành một định nghĩa.

::: definition def:mcon-separation (Phép tách)
Một **phép tách** của một không gian mêtric $X$ là một cặp $(U, V)$ các tập mở của $X$ rời nhau và khác rỗng, với $U \cup V = X$.
:::

::: lean def:mcon-separation
:::

Hai tập của một phép tách là phần bù của nhau, nên mỗi tập vừa đóng vừa mở. Vậy một phép tách cũng chính là một tập $U$ vừa mở vừa đóng, với $U \ne \emptyset$ và $U \ne X$, cùng với phần bù $V = X \setminus U$ của nó.

::: definition def:mcon-connected (Tập liên thông)
Một không gian mêtric $X$ là **liên thông** khi nó không có phép tách nào. Một tập con $A$ của một không gian mêtric là một **tập liên thông** khi $A$ với mêtric cảm sinh là một không gian liên thông.
:::

::: lean def:mcon-connected
:::

Không gian rỗng là liên thông, và mỗi không gian một điểm cũng vậy. Theo @prop:mtop-relatively-open, các tập mở của không gian con $A$ là các tập $A \cap U$ với $U$ mở trong $X$. Vậy $A$ không liên thông khi và chỉ khi có các tập mở $U$ và $V$ của $X$ với
$$ A \subseteq U \cup V , \qquad A \cap U \cap V = \emptyset , \qquad A \cap U \ne \emptyset , \qquad A \cap V \ne \emptyset . $$
Các tập $U$ và $V$ có thể giao nhau bên ngoài $A$. Trong @fig:mcon-opening, chúng hoàn toàn không giao nhau.

::: example ex:mcon-not-connected (Các không gian không liên thông)
1. Tập $A = [0, 1] \cup [2, 3]$ của $\mathbb{R}$ không liên thông. Các tập mở $U = (-\infty, \tfrac32)$ và $V = (\tfrac32, \infty)$ tách nó.
2. Không gian $\mathbb{Q}$ không liên thông. Các tập $\{ x \in \mathbb{Q} : x < \sqrt 2 \}$ và $\{ x \in \mathbb{Q} : x > \sqrt 2 \}$ là mở trong $\mathbb{Q}$, rời nhau và khác rỗng, và hợp của chúng là $\mathbb{Q}$, vì $\sqrt 2$ là số vô tỉ.
3. Một không gian với mêtric rời rạc và có ít nhất hai điểm thì không liên thông. Mỗi tập $U$ là mở, vì nó chứa hình cầu $B(x, 1) = \{ x \}$ quanh mỗi điểm của nó. Vậy một điểm $x$ bất kỳ cho phép tách $(\{ x \}, X \setminus \{ x \})$.
4. Hypebol $H = \{ (x, y) \in \mathbb{R}^2 : xy = 1 \}$ không liên thông. Các nửa mặt phẳng mở $x > 0$ và $x < 0$ tách nó.
:::

Trong mỗi ví dụ, không gian rã thành hai mảnh với một khoảng trống giữa chúng. Khoảng trống có thể nhỏ chỉ bằng một điểm bị thiếu, như trong $\mathbb{Q}$. Trong một không gian với một siêu mêtric, mọi hình cầu đều vừa mở vừa đóng. Vậy, như với $\mathbb{Q}$, không có không gian nào như vậy với hai điểm trở lên là liên thông. @sec:mcon-components quay lại điều này.

Mệnh đề tiếp theo cho hai dạng khác của định nghĩa. Dạng thứ hai, với các ánh xạ vào $\{ 0, 1 \}$, làm cho nhiều chứng minh của chương này ngắn gọn.

::: proposition prop:mcon-two-values (Tính liên thông bằng tập và bằng hàm)
Với một không gian mêtric $X$, các điều sau là tương đương.

1. Không gian $X$ liên thông.
2. Các tập con duy nhất của $X$ vừa mở vừa đóng là $\emptyset$ và $X$.
3. Mỗi ánh xạ liên tục $f \colon X \to \{ 0, 1 \}$ là hằng. Ở đây $\{ 0, 1 \}$ mang mêtric của $\mathbb{R}$.
:::

::: proof
*(1) và (2) trùng nhau.* Một tập $U \ne \emptyset, X$ vừa mở vừa đóng cho phép tách $(U, X \setminus U)$. Mỗi phép tách $(U, V)$ cho một tập $U$ như vậy.

*(2) suy ra (3).* Các tập $\{ 0 \}$ và $\{ 1 \}$ là mở trong $\{ 0, 1 \}$, vì các hình cầu bán kính $\tfrac12$ quanh hai điểm chính là các điểm đó. Vậy $f^{-1}(\{ 0 \})$ và $f^{-1}(\{ 1 \})$ là mở theo @thm:mcont-open-preimage, và chúng là phần bù của nhau. Vậy $f^{-1}(\{ 0 \})$ vừa mở vừa đóng. Theo (2), nó là $X$ hoặc $\emptyset$, và $f$ là hằng.

*(3) suy ra (1).* Cho $(U, V)$ là một phép tách. Ánh xạ bằng $0$ trên $U$ và bằng $1$ trên $V$ là liên tục, vì nghịch ảnh của mỗi tập con của $\{ 0, 1 \}$ là một trong các tập mở $\emptyset$, $U$, $V$ và $X$. Nó không phải là hằng, trái với (3).
:::

::: lean prop:mcon-two-values
:::

Phần 3 đúng với các ánh xạ vào một không gian bất kỳ với mêtric rời rạc. Một ánh xạ liên tục từ một không gian liên thông vào một không gian như vậy là hằng: nếu $f$ nhận hai giá trị, thì nghịch ảnh của một trong hai giá trị đó sẽ vừa mở vừa đóng.

::: check chk:mcon-connected
1. Tìm một phép tách của tập $\{ x \in \mathbb{R} : x^2 > 1 \}$.
2. Chứng minh rằng tập $\{ 1/n : n \ge 1 \}$ của $\mathbb{R}$ không liên thông. Tập $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ có liên thông không?
3. Cho $U$ và $V$ là các tập mở của $X$ tách một tập con $A$. $U$ và $V$ có nhất thiết rời nhau không?
:::
