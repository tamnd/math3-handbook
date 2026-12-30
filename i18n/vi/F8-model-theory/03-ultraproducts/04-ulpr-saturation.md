---
title: "Siêu tích không có chỗ trống"
source: content/F8-model-theory/03-ultraproducts/04-ulpr-saturation.md
source_hash: "77240612"
translator: agent
reviewed_by: ""
---

Một phương trình, một bất phương trình, một điều kiện thứ ba: trong một siêu tích, ta có thể giải đồng thời vô hạn điều kiện, nếu mỗi phần hữu hạn của chúng có nghiệm. Tính compact cho một nghiệm như vậy trong một mở rộng sơ cấp (@thm:lsk-compactness). Ở đây nghiệm nằm ngay trong chính cấu trúc.

## Một nghiệm đầu tiên

::: example ex:ulpr-transcendental (Một phần tử siêu việt của $\mathbb{K}$)
Có phần tử nào của $\mathbb{K}$ không là nghiệm của bất kỳ đa thức $f \neq 0$ nào với hệ số nguyên không? Tập các đa thức như vậy là đếm được. Ta viết các đa thức ấy là $f_0, f_1, f_2, \dots$, nên các điều kiện là $f_n(x) \neq 0$ với $n \in \mathbb{N}$. Trong $\mathbb{F}_p$, ta không thể thỏa mãn tất cả các điều kiện, vì mỗi phần tử là một nghiệm của $x^p - x$. Nhưng ta có thể thỏa mãn nhiều điều kiện nếu $p$ lớn. Với một số nguyên tố $p$, gọi $n(p)$ là số $n \leq p$ lớn nhất sao cho có một $b \in \mathbb{F}_p$ thỏa mãn $f_j(b) \neq 0$ với mỗi $j < n$, và lấy $b(p)$ là một phần tử như vậy. Với $n$ cố định, các đa thức $f_0, \dots, f_{n - 1}$ có tổng cộng nhiều nhất $d$ nghiệm trong $\mathbb{F}_p$, trong đó $d$ là tổng các bậc của chúng, nếu $p$ không chia hết hệ số cao nhất nào của chúng. Vậy $n(p) \geq n$ với mọi $p$ đủ lớn. Do đó $f_n([b]) \neq 0$ trong $\mathbb{K}$ với mỗi $n$, và $[b]$ siêu việt trên $\mathbb{Q}$.
:::

Chứng minh tổng quát cũng làm như vậy: tại mỗi chỉ số, ta thỏa mãn càng nhiều điều kiện càng tốt, cho tới một cận tăng dần. Trong ví dụ, cận là $n \leq p$. Trong trường hợp tổng quát, cận đến từ siêu lọc.

::: definition def:ulpr-countably-incomplete (Siêu lọc không đầy đủ đếm được)
Một **siêu lọc không đầy đủ đếm được** trên $I$ là một siêu lọc $U$ trên $I$ sao cho có các tập $X_0, X_1, X_2, \dots$ trong $U$ với $\bigcap_{n \in \mathbb{N}} X_n = \emptyset$.
:::

::: lean def:ulpr-countably-incomplete
:::

Nếu ta thay $X_n$ bằng $X_0 \cap \dots \cap X_n$, thì các tập mới vẫn nằm trong $U$, và chúng tạo thành một dãy giảm $X_0 \supseteq X_1 \supseteq \cdots$ có giao rỗng. Khi đó với mỗi $i \in X_0$ có một tập $X_n$ cuối cùng chứa $i$. Một siêu lọc không chính trên $\mathbb{N}$ là không đầy đủ đếm được, với $X_n = \{n, n + 1, \dots\}$. Mỗi siêu lọc chính quy là không đầy đủ đếm được: không chỉ số nào thuộc vô hạn phần tử của $E$, nên ta lấy vô hạn phần tử khác nhau của $E$. Một siêu lọc chính không phải là siêu lọc không đầy đủ đếm được. Những ví dụ khác về các siêu lọc không có tính chất này cần các tập rất lớn, và các tiên đề của ZFC không chứng minh được rằng những siêu lọc ấy tồn tại [@keisler2010, Mục 5].

## Một tập đếm được các điều kiện

::: theorem thm:ulpr-countable-saturation (Một số đếm được các điều kiện có nghiệm chung)
Cho $\mathcal{L}$ đếm được, cho $U$ là một siêu lọc không đầy đủ đếm được trên $I$, và đặt $\mathfrak{M} = \prod_{i \in I} \mathfrak{M}_i / U$. Cho $A \subseteq M$ đếm được, và cho $\Sigma(x)$ là một tập $\mathcal{L}(A)$-công thức theo các biến $x = (x_1, \dots, x_k)$. Nếu với mỗi tập hữu hạn $\Sigma_0 \subseteq \Sigma$ có một bộ trong $M^k$ thỏa mãn mọi công thức của $\Sigma_0$, thì có một bộ trong $M^k$ thỏa mãn mọi công thức của $\Sigma$.
:::

::: lean thm:ulpr-countable-saturation
:::

Chứng minh chọn một nghiệm trong mỗi nhân tử, như ở @fig:ulpr-saturation.

::: figure fig:ulpr-saturation {fig=f8-ulpr-saturation width=0.9}
Cách chọn nghiệm. Cột trên chỉ số $i$ cho thấy các số $n$ có $i \in Y_n$, nên $n(i) + 1$ điều kiện đầu tiên có một nghiệm chung trong $\mathfrak{M}_i$, và $b(i)$ là một nghiệm như vậy. Các chỉ số có cột đạt tới một độ cao cho trước tạo thành một tập thuộc $U$. Hình vẽ cho thấy mười chỉ số, và một trong số đó không có cột.
:::

::: proof
Vì $\mathcal{L}(A)$ đếm được, $\Sigma$ đếm được. Ta có thể giả sử $\Sigma$ không rỗng, và viết $\Sigma = \{\varphi_0, \varphi_1, \dots\}$, có thể có lặp lại. Với mỗi tham số trong $A$, chọn một hàm đại diện cho tham số ấy. Vậy $\varphi_n$ là $\varphi_n(x, [a_n])$ với một $\mathcal{L}$-công thức $\varphi_n(x, y_n)$ và một bộ $a_n$ các hàm. Cho $X_0 \supseteq X_1 \supseteq \cdots$ là các tập trong $U$ có giao rỗng. Với $n \in \mathbb{N}$, đặt
$$ Y_n = X_n \cap \lVert \exists x \, (\varphi_0(x, a_0) \wedge \dots \wedge \varphi_n(x, a_n)) \rVert . $$
Theo giả thiết, câu $\exists x \, (\varphi_0(x, [a_0]) \wedge \dots \wedge \varphi_n(x, [a_n]))$ đúng trong $\mathfrak{M}$, nên $Y_n \in U$ theo định lý Łoś. Ngoài ra $Y_0 \supseteq Y_1 \supseteq \cdots$, và giao của mọi $Y_n$ là rỗng.

Vậy với mỗi $i \in Y_0$ có một số $n$ lớn nhất sao cho $i \in Y_n$. Gọi số này là $n(i)$. Chọn $b(i) \in M_i^k$ thỏa mãn
$$ \mathfrak{M}_i \models \varphi_0(b(i), a_0(i)) \wedge \dots \wedge \varphi_{n(i)}(b(i), a_{n(i)}(i)) . $$
Với $i \notin Y_0$, lấy $b(i)$ là một bộ bất kỳ trong $M_i^k$. Bây giờ cố định $j$. Nếu $i \in Y_j$, thì $n(i) \geq j$, nên $\mathfrak{M}_i \models \varphi_j(b(i), a_j(i))$. Tập các chỉ số $i$ này chứa $Y_j$, nên tập ấy nằm trong $U$, và $\mathfrak{M} \models \varphi_j([b], [a_j])$. Khẳng định này đúng với mỗi $j$, nên bộ $[b]$ thỏa mãn $\Sigma$.
:::

Chương 7 đặt tên cho tính chất này và nghiên cứu tính chất ấy.

::: example ex:ulpr-cofinal (Không tập đếm được nào lên tới đỉnh)
Cho $\mathfrak{M}$ là siêu lũy thừa của $(\mathbb{N}, <)$ theo một siêu lọc không chính trên $\mathbb{N}$. Với một tập đếm được $A \subseteq M$, lấy các công thức $x > c_m$ với $m \in A$. Mỗi phần hữu hạn của tập các công thức này có nghiệm, vì $\mathfrak{M}$ không có phần tử lớn nhất. Vậy có một $b \in M$ nằm trên toàn bộ $A$. Trong $(\mathbb{R}, <)$, tập đếm được $\mathbb{N}$ không có cận trên. Vậy $(\mathbb{R}, <)$ không đẳng cấu với một siêu tích nào của các thứ tự tuyến tính theo một siêu lọc không đầy đủ đếm được.
:::

## Những gì có thể sai

Định lý có một điều kiện về siêu lọc, một điều kiện về các tham số và một điều kiện về ngôn ngữ. Nếu bỏ bất kỳ điều kiện nào trong ba điều kiện này, định lý có thể không còn đúng.

- *Siêu lọc.* Giả sử $U$ là siêu lọc chính. Siêu lũy thừa của $(\mathbb{N}, <)$ đẳng cấu với $(\mathbb{N}, <)$, và các điều kiện $x > 0$, $x > 1$, $x > 2$ và cứ như thế, không có nghiệm chung trong siêu lũy thừa ấy.
- *Các tham số.* Giả sử $\mathfrak{M}$ vô hạn, và $\Sigma$ chứa công thức $x \neq c_m$ với mỗi $m \in M$. Mỗi phần hữu hạn có nghiệm, còn $\Sigma$ không có nghiệm nào.
- *Ngôn ngữ.* Giả sử $\mathcal{L}$ có một hằng $c_f$ cho mỗi hàm $f \colon \mathbb{N} \to \mathbb{N}$. Với $i \in \mathbb{N}$, gọi $\mathfrak{M}_i$ là cấu trúc có miền $\mathbb{N}$, trong đó $c_f$ có nghĩa là $f(i)$. Trong một siêu tích của các $\mathfrak{M}_i$ theo một $U$ không chính, mỗi phần tử là giá trị $[f]$ của một hằng. Siêu tích này có vô hạn phần tử. Vậy mỗi phần hữu hạn của các điều kiện $x \neq c_f$ có nghiệm, nhưng các điều kiện ấy không có nghiệm chung, mặc dù chúng không có tham số.

Trong trường hợp cuối, chứng minh dừng lại ở bước đầu tiên: các điều kiện không xếp được thành một danh sách $\varphi_0, \varphi_1, \dots$, nên cụm từ “số $n$ lớn nhất” không có nghĩa.

::: check chk:ulpr-saturation
1. Cho $\mathfrak{M}$ như trong @ex:ulpr-cofinal, và cho $d_0 > d_1 > d_2 > \cdots$ là các phần tử của $M$ nằm trên mọi phần tử của $\mathbb{N}$. Có phần tử nào của $M$ nằm trên $\mathbb{N}$ và nằm dưới mỗi $d_n$ không?
2. Trong chứng minh, tính chất nào của các tập $X_n$ bảo đảm rằng $n(i)$ tồn tại?
3. Giả sử $\Sigma$ hữu hạn. Khi đó định lý có cần một điều kiện về $U$ không?
:::
