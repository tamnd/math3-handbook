---
title: "Phương pháp"
source: content/F8-model-theory/02-compactness-uses/02-cpct-method.md
source_hash: "68ff2010"
translator: agent
reviewed_by: ""
---

Chứng minh trong Mục 2.1 có bốn bước, và nội dung riêng của bài toán chỉ xuất hiện ở bước cuối. Mục này cố định khuôn mẫu ấy, dùng nó cho các thứ tự, và nói rõ những gì khuôn mẫu ấy không cho ta.

## Bốn bước

@fig:cpct-steps trình bày các bước, với cách tô màu trong mỗi bước.

::: figure fig:cpct-steps {fig=f8-cpct-steps width=0.95}
Bốn bước của một chứng minh bằng tính compact, với ví dụ là việc tô màu một đồ thị. Hình vẽ bỏ qua phần cuối của mỗi chứng minh: từ mô hình của mọi câu, ta phải đọc ra đối tượng cần tìm.
:::

Mỗi bước trả lời một câu hỏi.

1. *Những ký hiệu mới nào?* Ta cần tên cho các bộ phận của đối tượng cần tìm, và thường cần cả tên cho các phần tử đã cho.
2. *Những câu nào?* Các câu nói mọi điều ta muốn biết về đối tượng, mỗi câu là một điều kiện nhỏ.
3. *Một phần hữu hạn nói gì?* Phần ấy chứa hữu hạn tên. Vì thế nó nói về một mảnh hữu hạn của bài toán.
4. *Mô hình nào thỏa mãn phần hữu hạn?* Ở đây ta dùng giả thiết, hoặc dùng một định lý về các đối tượng hữu hạn.

Một điều kiện cần vô hạn công thức trong cùng một câu thì không đưa vào Bước 2 được, như ta đã thấy khi tô màu bằng vô hạn màu.

## Mở rộng một thứ tự

Ở đây ta lấy khái niệm *thứ tự bộ phận* trên một tập $X$ ở dạng ngặt: đó là một quan hệ bắc cầu $<$ trên $X$ sao cho không có $x$ nào thỏa mãn $x < x$. Hai phần tử khác nhau có thể không so sánh được. Trong một *thứ tự tuyến tính*, hai phần tử khác nhau luôn so sánh được. Một thứ tự tuyến tính $<'$ *mở rộng* $<$ nếu $x < y$ kéo theo $x <' y$.

::: lemma lem:cpct-finite-order (Trường hợp hữu hạn)
Mỗi thứ tự bộ phận trên một tập hữu hạn mở rộng được thành một thứ tự tuyến tính trên cùng tập đó.
:::

::: proof
Ta dùng quy nạp theo số phần tử. Với tập rỗng thì không có gì phải làm. Cho $X$ hữu hạn và khác rỗng. Khi đó $X$ có một phần tử tối tiểu $m$: ta bắt đầu từ một phần tử tùy ý, và chuyển sang một phần tử nhỏ hơn chừng nào còn có phần tử như vậy. Do tính bắc cầu, không phần tử nào xuất hiện hai lần, nên quá trình này dừng lại. Theo giả thiết quy nạp, thứ tự trên $X \setminus \{m\}$ mở rộng được thành một thứ tự tuyến tính trên tập ấy. Đặt $m$ trước mọi phần tử khác. Cách đặt này giữ lại mọi quan hệ, vì không phần tử nào nhỏ hơn $m$.
:::

::: lean lem:cpct-finite-order
:::

::: theorem thm:cpct-order-extension (Mở rộng thành một thứ tự tuyến tính)
Cho $<$ là một thứ tự bộ phận trên một tập $X$. Khi đó có một thứ tự tuyến tính trên $X$ mở rộng $<$.
:::

::: proof
*Bước 1, các ký hiệu mới.* Ngôn ngữ có một ký hiệu quan hệ hai ngôi $\prec$ và một hằng $c_x$ cho mỗi $x \in X$.

*Bước 2, các câu.* Cho $\Sigma$ chứa các tiên đề của thứ tự tuyến tính viết cho $\prec$, các câu $c_x \neq c_y$ với mọi $x \neq y$ trong $X$, và các câu $c_x \prec c_y$ với mọi $x, y$ trong $X$ mà $x < y$.

*Bước 3, một phần hữu hạn.* Trong một phần hữu hạn của $\Sigma$ chỉ có hữu hạn hằng xuất hiện. Cho $Y \subseteq X$ là một tập hữu hạn chứa các phần tử mang những tên này. Nếu $X$ khác rỗng, ta chọn $Y$ khác rỗng.

*Bước 4, một mô hình của phần hữu hạn.* Theo @lem:cpct-finite-order, có một thứ tự tuyến tính $<_Y$ trên $Y$ mở rộng hạn chế của $<$ trên $Y$. Lấy cấu trúc $(Y, <_Y)$, cho $c_x$ giá trị $x$ với $x \in Y$, và cho các hằng còn lại những giá trị tùy ý trong $Y$. Mọi câu của phần hữu hạn đều đúng.

Theo tính compact, tập $\Sigma$ có một mô hình $\mathfrak{M}$. Với $x, y \in X$, đặt $x <' y$ nếu $\mathfrak{M} \models c_x \prec c_y$. Giá trị của các hằng là những phần tử khác nhau của một thứ tự tuyến tính. Vì thế hai phần tử khác nhau của $X$ luôn so sánh được, và $<'$ là một thứ tự tuyến tính trên $X$. Thứ tự này mở rộng $<$ nhờ loại câu cuối cùng. Với $X = \emptyset$ thì không có gì phải chứng minh.
:::

::: lean thm:cpct-order-extension
:::

Mô hình có thể có nhiều phần tử hơn hẳn $X$, và ta chỉ giữ lại thứ tự của nó trên các tên. Cách làm này dùng được cho các tính chất phổ dụng như tính bắc cầu. F2 có trường hợp đếm được trong logic mệnh đề (@ex:psc-order). Với mọi tập, định lý này là của Szpilrajn, người đã công bố nó năm 1930 [@szpilrajn1930].

::: example ex:cpct-divisibility (Quan hệ chia hết trong một thứ tự tuyến tính)
Trên các số nguyên dương, cho $x < y$ nghĩa là $x$ chia hết $y$ và $x \neq y$. Hai số 2 và 3 không so sánh được. Thứ tự thông thường của các số nguyên mở rộng thứ tự bộ phận này, vì một ước của $y$ không vượt quá $y$. Còn có những mở rộng tuyến tính khác. Cho $\Omega(n)$ là số các thừa số nguyên tố của $n$, đếm cả số bội. Đặt $x$ trước $y$ nếu $\Omega(x) < \Omega(y)$, hoặc nếu $\Omega(x) = \Omega(y)$ và $x$ nhỏ hơn $y$ theo thứ tự thông thường. Danh sách bắt đầu bằng 1, tiếp theo là mọi số nguyên tố, rồi đến các tích của hai số nguyên tố $4, 6, 9, 10, \dots$, và cứ như thế. Nếu $x$ chia hết $y$ và $x \neq y$, thì $\Omega(x) < \Omega(y)$, nên thứ tự tuyến tính này cũng mở rộng quan hệ chia hết. Trong thứ tự ấy, số 4 có vô hạn phần tử đứng trước nó. @fig:cpct-extension cho thấy các ước của 12 với hai thứ tự tuyến tính.
:::

::: figure fig:cpct-extension {fig=f8-cpct-extension width=0.95}
Bên trái: các ước của 12, trong đó các đường nối dẫn lên từ một số tới các bội của nó, từng bước một. Bên phải: hai thứ tự tuyến tính mở rộng quan hệ chia hết, với các số nhỏ ở dưới cùng. Thứ tự đầu là thứ tự thông thường, còn trong thứ tự thứ hai, số 3 đứng trước 2 và số 6 đứng trước 4. Còn ba mở rộng tuyến tính nữa mà hình vẽ bỏ qua.
:::

Nếu $x$ và $y$ không so sánh được, ta có thể chọn phần tử nào đứng trước. Ta thêm quan hệ $x < y$ vào thứ tự bộ phận, cùng với mọi quan hệ $u < w$ mà $u \leq x$ và $y \leq w$. Kết quả lại là một thứ tự bộ phận (bạn hãy kiểm tra, hoặc xem lời giải của câu hỏi 2 dưới đây), và ta mở rộng nó theo định lý. Vậy một thứ tự bộ phận là giao của mọi thứ tự tuyến tính mở rộng nó.

## Những gì phương pháp không cho ta

*Không có cách xây dựng.* Chứng minh không cho một quy tắc quyết định phần tử nào đứng trước trong hai phần tử không so sánh được. Nó chỉ ra rằng có một thứ tự, và nó dùng tiên đề chọn thông qua định lý compact. Với các tập con của $\mathbb{N}$, sắp theo quan hệ bao hàm, ta viết ra được một mở rộng tuyến tính (câu hỏi 3).

*Không có cận.* F2 dùng tính compact để chứng minh rằng một câu đúng trong mọi trường đặc số $0$ thì đúng trong mọi trường đặc số $p$, với mọi $p$ đủ lớn (@prop:lsk-char-p). Chứng minh ấy lấy một phần hữu hạn của một tập câu, và nó không nói $p$ phải lớn đến mức nào. Mục 2.8 gặp cùng vấn đề này ở định lý Ramsey.

::: check chk:cpct-method

1. Vì sao chứng minh của @thm:cpct-order-extension cần các câu $c_x \neq c_y$?
2. Cho $x$ và $y$ không so sánh được trong một thứ tự bộ phận. Thêm mọi cặp $(u, w)$ với $u \leq x$ và $y \leq w$. Vì sao trong quan hệ mới không phần tử nào nhỏ hơn chính nó?
3. Viết ra một thứ tự tuyến tính trên tập mọi tập con của $\mathbb{N}$ mở rộng quan hệ bao hàm.
:::
