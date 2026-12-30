---
title: "Siêu tích lớn thế nào"
source: content/F8-model-theory/03-ultraproducts/03-ulpr-size.md
source_hash: "b91f9291"
translator: agent
reviewed_by: ""
---

Mục này đếm các phần tử của các siêu tích, trước hết trên một tập chỉ số đếm được, sau đó trên một tập chỉ số vô hạn bất kỳ.

## Các nhân tử đếm được trên một tập đếm được

Nếu các nhân tử có nhiều nhất $n$ phần tử với hầu hết $i$ theo $U$, thì siêu tích cũng vậy, vì có một câu diễn đạt tính chất này (@prop:fol-at-least-n). Định lý tiếp theo xét trường hợp còn lại.

::: theorem thm:ulpr-size-countable (Cỡ của một siêu tích của các cấu trúc đếm được)
Cho $U$ là một siêu lọc không chính trên một tập vô hạn đếm được $I$. Giả sử $\lvert M_i \rvert \leq \aleph_0$ với hầu hết $i$ theo $U$, và với mỗi $n \in \mathbb{N}$, ta có $\lvert M_i \rvert \geq n$ với hầu hết $i$ theo $U$. Khi đó $\prod_{i \in I} \mathfrak{M}_i / U$ có đúng $2^{\aleph_0}$ phần tử.
:::

::: lean thm:ulpr-size-countable
:::

Cận trên có được bằng cách đếm các hàm. Với cận dưới, ta cần nhiều hàm sao cho không có hai hàm nào trong số đó trùng nhau trên một tập thuộc $U$. Các nhánh của một cây cho ta những hàm như vậy, như ở @fig:ulpr-tree: hai nhánh khác nhau tách ra ở một mức nào đó và không bao giờ gặp lại nhau.

::: figure fig:ulpr-tree {fig=f8-ulpr-tree width=0.9}
Các mức đầu tiên của cây nhị phân. Mức $k$ có $2^k$ điểm, và chúng là $2^k$ phần tử khác nhau của một nhân tử có ít nhất $2^k$ phần tử. Một nhánh chọn một điểm ở mỗi mức, nên nhánh ấy là một phần tử của tích. Hai nhánh được đánh dấu trùng nhau ở các mức 0 và 1 và khác nhau ở mọi mức sau đó. Hình vẽ dừng ở mức 4, còn các nhánh thì không dừng.
:::

::: proof
Một song ánh từ $I$ tới $\mathbb{N}$ chuyển $U$ thành một siêu lọc trên $\mathbb{N}$, nên ta có thể lấy $I = \mathbb{N}$.

*Cận trên.* Gọi $X \in U$ là tập các $i$ có $\lvert M_i \rvert \leq \aleph_0$. Lớp $[a]$ chỉ phụ thuộc vào các giá trị của $a$ trên $X$. Vậy số lớp không vượt quá số hàm trong $\prod_{i \in X} M_i$, và có nhiều nhất $\aleph_0^{\aleph_0} = 2^{\aleph_0}$ hàm như vậy (@prop:crd-continuum).

*Cận dưới.* Với $i \in \mathbb{N}$, gọi $k(i)$ là số $k \leq i$ lớn nhất thỏa mãn $2^k \leq \lvert M_i \rvert$. Số này tồn tại, vì $M_i$ không rỗng. Với mỗi $m$, ta có $k(i) \geq m$ nếu $i \geq m$ và $\lvert M_i \rvert \geq 2^m$, nên $k(i) \geq m$ với hầu hết $i$ theo $U$. Chọn một đơn ánh $e_i$ từ tập $\{0, 1\}^{k(i)}$ các dãy có độ dài $k(i)$ vào $M_i$. Với một dãy $\beta \colon \mathbb{N} \to \{0, 1\}$, đặt
$$ a_\beta(i) = e_i\bigl( \beta(0), \beta(1), \dots, \beta(k(i) - 1) \bigr) . $$
Giả sử $\beta \neq \gamma$, và $\beta(m) \neq \gamma(m)$. Nếu $k(i) \geq m + 1$, thì $a_\beta(i) \neq a_\gamma(i)$. Bất đẳng thức này đúng với hầu hết $i$ theo $U$, nên $[a_\beta] \neq [a_\gamma]$. Có $2^{\aleph_0}$ dãy $\beta$, nên có ít nhất $2^{\aleph_0}$ lớp.
:::

Vậy $\mathbb{K}$ có $2^{\aleph_0}$ phần tử, và mỗi siêu lũy thừa của $(\mathbb{Z}, +)$ hoặc của $(\mathbb{Q}, <)$ theo một siêu lọc không chính trên $\mathbb{N}$ cũng vậy. Một siêu tích của các cấu trúc đếm được theo một $U$ như thế thì hữu hạn hoặc có $2^{\aleph_0}$ phần tử. Với một siêu lọc chính, định lý không đúng, vì khi đó siêu tích có cỡ của một nhân tử.

::: example ex:ulpr-complex (Các số phức từ các trường hữu hạn)
Cho $\overline{\mathbb{F}_p}$ là một bao đóng đại số của $\mathbb{F}_p$, và đặt $L = \prod_p \overline{\mathbb{F}_p} / U$ với một siêu lọc không chính $U$ trên tập các số nguyên tố. Với mỗi $n \geq 1$, có một câu nói rằng mỗi đa thức monic bậc $n$ đều có nghiệm. Câu này đúng trong mọi nhân tử, nên $L$ là một trường đóng đại số. Như trong @ex:ulpr-characteristic, $L$ có đặc số 0. Mỗi $\overline{\mathbb{F}_p}$ là vô hạn đếm được, vì trường này là hợp của một xích tăng thực sự các trường hữu hạn (@prop:aclo-fpbar). Vậy $\lvert L \rvert = 2^{\aleph_0} = \lvert \mathbb{C} \rvert$. Hai trường đóng đại số đặc số 0 có cùng một cỡ không đếm được thì đẳng cấu với nhau (@prop:mstr-spectra). Do đó
$$ \prod_p \overline{\mathbb{F}_p} / U \cong \mathbb{C} . $$
Tiên đề chọn cho ta đẳng cấu này, và ta không có quy tắc nào để tính đẳng cấu ấy. Nhưng hệ quả thì cụ thể: nếu một câu của ngôn ngữ các vành đúng trong $\overline{\mathbb{F}_p}$ với mọi $p$ trừ hữu hạn $p$, thì câu ấy đúng trong $\mathbb{C}$. Chương 5 bắt đầu từ kết quả này.
:::

## Siêu lọc chính quy

Cho $\kappa = \lvert I \rvert$ là một bản số vô hạn bất kỳ. Một siêu lũy thừa của $\mathfrak{M}$ trên $I$ có nhiều nhất $\lvert M \rvert^{\kappa}$ phần tử, vì chỉ có chừng ấy hàm. Khái niệm tiếp theo bảo đảm rằng siêu lũy thừa đạt tới số này.

::: definition def:ulpr-regular (Siêu lọc chính quy)
Một **siêu lọc chính quy** trên một tập vô hạn $I$ là một siêu lọc $U$ trên $I$ sao cho có một tập $E \subseteq U$ với $\lvert E \rvert = \lvert I \rvert$, trong đó mỗi $i \in I$ chỉ thuộc hữu hạn phần tử của $E$.
:::

::: lean def:ulpr-regular
:::

Trên $\mathbb{N}$, mỗi siêu lọc không chính đều chính quy. Ta lấy $E$ gồm các tập $\{n, n + 1, n + 2, \dots\}$ với $n \in \mathbb{N}$. Các tập này nằm trong $U$, vì chúng có phần bù hữu hạn, và $i$ thuộc $i + 1$ tập trong số đó. Một siêu lọc chính thì không chính quy: mỗi phần tử của siêu lọc ấy chứa cùng một điểm $i_0$.

::: proposition prop:ulpr-regular-exists (Siêu lọc chính quy tồn tại)
Trên mỗi tập vô hạn $I$ có một siêu lọc chính quy.
:::

::: proof
Gọi $J$ là tập các tập con hữu hạn của $I$. Khi đó $\lvert J \rvert = \lvert I \rvert$, vì có $\lvert I \rvert^n = \lvert I \rvert$ dãy có độ dài $n \geq 1$ trong $I$ (@thm:crd-hessenberg). Vậy chỉ cần tìm một siêu lọc chính quy trên $J$, rồi một song ánh từ $J$ tới $I$ chuyển siêu lọc ấy sang $I$.

Với $i \in I$, đặt $X_i = \{\Delta \in J : i \in \Delta\}$. Tập $\{i_1, \dots, i_n\}$ thuộc $X_{i_1} \cap \dots \cap X_{i_n}$, nên theo @lem:lsk-fip có một siêu lọc $U$ trên $J$ chứa mỗi $X_i$. Đặt $E = \{X_i : i \in I\}$. Nếu $i \neq j$, thì $\{i\}$ thuộc $X_i$ và không thuộc $X_j$. Vậy $\lvert E \rvert = \lvert I \rvert = \lvert J \rvert$. Một phần tử $\Delta \in J$ chỉ thuộc $X_i$ với hữu hạn chỉ số $i \in \Delta$.
:::

::: lean prop:ulpr-regular-exists
:::

::: theorem thm:ulpr-size-regular (Siêu lũy thừa theo một siêu lọc chính quy)
Cho $U$ là một siêu lọc chính quy trên $I$, và cho $\mathfrak{M}$ là một cấu trúc vô hạn. Khi đó $\lvert M^I / U \rvert = \lvert M \rvert^{\lvert I \rvert}$.
:::

::: proof
Số lớp không vượt quá số $\lvert M \rvert^{\lvert I \rvert}$ các hàm từ $I$ tới $M$. Với chiều còn lại, cho $E$ như trong @def:ulpr-regular. Có $\lvert M \rvert^{\lvert E \rvert} = \lvert M \rvert^{\lvert I \rvert}$ hàm $g \colon E \to M$, và ta gán cho mỗi hàm $g$ này một hàm $a_g \colon I \to M$.

Chọn một thứ tự tuyến tính trên $E$. Vì $M$ vô hạn, chỉ có $\lvert M \rvert$ dãy hữu hạn các phần tử của $M$. Vậy có một đơn ánh $c$ từ tập các dãy này vào $M$. Với $i \in I$, gọi $X_1 < \dots < X_n$ là các phần tử của $E$ chứa $i$, và đặt
$$ a_g(i) = c\bigl( g(X_1), \dots, g(X_n) \bigr) . $$
Giả sử $g \neq h$, và $g(X) \neq h(X)$ với một $X \in E$ nào đó. Với mỗi $i \in X$, tập $X$ là một trong các tập $X_1, \dots, X_n$, nên hai dãy khác nhau tại vị trí của $X$, và $a_g(i) \neq a_h(i)$. Vì $X \in U$, ta được $[a_g] \neq [a_h]$. Vậy có ít nhất $\lvert M \rvert^{\lvert I \rvert}$ lớp.
:::

::: lean thm:ulpr-size-regular
:::

Đây lại là ý tưởng của cây: một giá trị mã hóa một mảnh hữu hạn của $g$. Theo định lý, một cấu trúc vô hạn đếm được có một mở rộng sơ cấp cỡ $\aleph_0^\kappa = 2^\kappa$ với mỗi $\kappa$ vô hạn.

::: check chk:ulpr-size
1. Đặt $M_i = \{0, 1, \dots, i\}$ với $i \in \mathbb{N}$, và cho $U$ là một siêu lọc không chính. Siêu tích $\prod_i M_i / U$ có bao nhiêu phần tử? Có bao nhiêu phần tử nếu ta thay $M_i$ bằng $\{0, 1, 2\}$ với mỗi $i$ chẵn?
2. Chứng minh của @thm:ulpr-size-countable dùng ở đâu giả thiết $U$ không phải là siêu lọc chính?
3. Một siêu lũy thừa của $(\mathbb{R}, <)$ theo một siêu lọc không chính trên $\mathbb{N}$ có bao nhiêu phần tử?
:::
