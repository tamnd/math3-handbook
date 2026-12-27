---
title: "Định lý bỏ qua kiểu"
source: content/F8-model-theory/08-omitting-types/03-omty-theorem.md
source_hash: "7d2e93a8"
translator: agent
reviewed_by: ""
---

Mục 8.2 đã chỉ ra rằng mỗi mô hình của một lý thuyết đầy đủ thực hiện mỗi kiểu cô lập. **Định lý bỏ qua kiểu** trong mục này chứng minh chiều ngược lại trong một ngôn ngữ đếm được: một kiểu mà không công thức nào cô lập thì bị một mô hình đếm được nào đó bỏ qua. Chứng minh dựng mô hình từ các hằng, như trong chứng minh định lý đầy đủ ở F2, và ở mỗi bước loại bỏ một khả năng thực hiện kiểu ấy.

## Định lý

::: theorem thm:omty-omitting-types (Bỏ qua kiểu)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được, và cho $T$ là một tập $\mathcal{L}$-câu có mô hình. Với mỗi $j \in \mathbb{N}$, cho $\Sigma_j$ là một kiểu bộ phận của $T$ theo $n_j$ biến, không cô lập trên $T$. Khi đó $T$ có một mô hình đếm được bỏ qua mỗi $\Sigma_j$.
:::

Mô hình này có thể hữu hạn. Họ các kiểu cũng có thể hữu hạn: ta chỉ cần lặp lại một kiểu của họ. Nếu họ là rỗng, ta bỏ các bước $3k+2$ trong chứng minh.

::: proof
Cho $C = \{c_0, c_1, c_2, \dots\}$ là một tập ký hiệu hằng mới và đặt $\mathcal{L}^+ = \mathcal{L} \cup C$. Ngôn ngữ $\mathcal{L}^+$ đếm được, nên ta có thể liệt kê các câu của ngôn ngữ này thành $\sigma_0, \sigma_1, \sigma_2, \dots$. Ta cũng có thể liệt kê các cặp $(j, e)$, trong đó $j \in \mathbb{N}$ và $e$ là một bộ $n_j$ hằng lấy từ $C$, thành $(j_0, e_0), (j_1, e_1), \dots$. Một bộ $e$ có thể chứa một hằng nhiều lần.

Ta dựng các tập hữu hạn $\Delta_0 \subseteq \Delta_1 \subseteq \Delta_2 \subseteq \cdots$ gồm các $\mathcal{L}^+$-câu sao cho $T \cup \Delta_s$ có một mô hình với mỗi $s$. Đặt $\Delta_0 = \emptyset$. Với mỗi $k$ có ba bước, và @fig:omty-witnesses liệt kê các bước ấy.

*Bước $3k$, quyết định $\sigma_k$.* Nếu $T \cup \Delta_{3k} \cup \{\sigma_k\}$ có một mô hình, ta đặt $\Delta_{3k+1} = \Delta_{3k} \cup \{\sigma_k\}$. Nếu không, ta đặt $\Delta_{3k+1} = \Delta_{3k} \cup \{\neg \sigma_k\}$. Trong trường hợp thứ hai, một mô hình của $T \cup \Delta_{3k}$ thỏa mãn $\neg \sigma_k$, nên $T \cup \Delta_{3k+1}$ có một mô hình.

*Bước $3k+1$, thêm một nhân chứng.* Nếu $\sigma_k \in \Delta_{3k+1}$ và $\sigma_k$ là $\exists y \, \psi(y)$, ta chọn một hằng $c \in C$ không xuất hiện trong $\Delta_{3k+1}$. Ta chọn được như vậy, vì $\Delta_{3k+1}$ hữu hạn. Đặt $\Delta_{3k+2} = \Delta_{3k+1} \cup \{\psi(c)\}$. Theo phần 2 của @lem:mstr-new-constants, $T \cup \Delta_{3k+1} \cup \{\psi(c)\}$ có một mô hình khi và chỉ khi $T \cup \Delta_{3k+1} \cup \{\exists y \, \psi\}$ có một mô hình, và tập thứ hai chính là $T \cup \Delta_{3k+1}$. Trong trường hợp còn lại, ta đặt $\Delta_{3k+2} = \Delta_{3k+1}$.

*Bước $3k+2$, loại bỏ một khả năng thực hiện.* Đặt $(j, e) = (j_k, e_k)$, $m = n_j$ và $e = (e_1, \dots, e_m)$. Từ đây, $e_i$ là thành phần thứ $i$ của $e$; chỉ trong cặp $(j_k, e_k)$, $e_k$ mới là cả một bộ. Gọi $\delta$ là hội của các câu trong $\Delta_{3k+2}$, hoặc là câu $\forall z \, z = z$ nếu tập này rỗng. Ta đổi tên các biến buộc của $\delta$ sao cho không $x_l$ nào và không $z_t$ nào xuất hiện trong $\delta$. Gọi $d_1, \dots, d_r$ là các hằng của $C$ có trong $\delta$ mà không nằm trong số $e_1, \dots, e_m$. Trong $\delta$, ta thay mỗi $d_t$ bằng một biến mới $z_t$, và thay mỗi hằng $e_i$ bằng biến $x_l$ với $l$ nhỏ nhất sao cho $e_l = e_i$. Ta được một $\mathcal{L}$-công thức $\delta'(x, z)$. Đặt
$$ \chi(x) = \exists z \, \delta'(x, z) \wedge \bigwedge_{e_i = e_l} x_i = x_l . $$
Trong một mô hình của $T \cup \Delta_{3k+2}$, bộ $(e_1, \dots, e_m)$ thỏa mãn $\chi$, nên $T \cup \{\exists x \, \chi\}$ có một mô hình. Theo giả thiết, $\chi$ không cô lập $\Sigma_j$ trên $T$. Vậy có $\sigma \in \Sigma_j$ thỏa mãn $T \not\models \forall x \, (\chi \to \sigma)$. Cho $\mathfrak{K}$ là một mô hình của $T$ và $a \in K^m$ sao cho $\mathfrak{K} \models \chi(a) \wedge \neg \sigma(a)$, và cho $b$ là một bộ thỏa mãn $\mathfrak{K} \models \delta'(a, b)$. Ta diễn giải $e_i$ là $a_i$, và cách diễn giải này được xác định tốt vì $a_i = a_l$ khi $e_i = e_l$; ta diễn giải $d_t$ là $b_t$, và diễn giải các hằng còn lại của $C$ một cách tùy ý. Ta được một mô hình của $T \cup \Delta_{3k+2} \cup \{\neg \sigma(e)\}$. Đặt $\Delta_{3k+3} = \Delta_{3k+2} \cup \{\neg \sigma(e)\}$.

Đặt $\Delta^* = \bigcup_s \Delta_s$. Mỗi tập con hữu hạn của $T \cup \Delta^*$ nằm trong một tập $T \cup \Delta_s$ nào đó, nên có một mô hình, và theo @thm:lsk-compactness, $T \cup \Delta^*$ có một mô hình $\mathfrak{B}$. Bây giờ ta chứng minh hai tính chất.

1. Với mỗi $\mathcal{L}^+$-câu $\sigma$, đúng một trong hai câu $\sigma$ và $\neg \sigma$ thuộc $\Delta^*$. Có ít nhất một câu thuộc tập này, do bước $3k$ với $\sigma = \sigma_k$. Nếu cả hai câu đều thuộc tập này, thì chúng cùng thuộc một $\Delta_s$ nào đó, và $T \cup \Delta_s$ không có mô hình nào.
2. Nếu $\exists y \, \psi \in \Delta^*$, thì $\psi(c) \in \Delta^*$ với một $c \in C$ nào đó. Thật vậy, $\exists y \, \psi$ là một $\sigma_k$ nào đó, và theo tính chất 1, bước $3k$ đã đưa chính $\sigma_k$ vào $\Delta_{3k+1}$. Sau đó bước $3k+1$ đã thêm một nhân chứng.

Theo tính chất 1, $\Delta^*$ là tập các $\mathcal{L}^+$-câu đúng trong $\mathfrak{B}$. Thật vậy, nếu $\mathfrak{B} \models \sigma$ và $\sigma \notin \Delta^*$, thì $\neg \sigma \in \Delta^*$, và $\mathfrak{B} \models \neg \sigma$.

Đặt $M = \{c^{\mathfrak{B}} : c \in C\}$. Nếu $f$ là một ký hiệu hàm hoặc một ký hiệu hằng của $\mathcal{L}$ và $c'_1, \dots, c'_q \in C$, thì $\mathfrak{B} \models \exists y \, y = f(c'_1, \dots, c'_q)$. Theo tính chất 2, có một $c \in C$ mà câu $c = f(c'_1, \dots, c'_q)$ thuộc $\Delta^*$, nên $f^{\mathfrak{B}}$ ánh xạ $M^q$ vào $M$. Do đó $M$ là miền của một cấu trúc con $\mathfrak{M}^+$ của $\mathfrak{B}$. Cũng lập luận ấy, với một $\mathcal{L}^+$-công thức $\psi(c'_1, \dots, c'_q, y)$ thay cho đẳng thức, cho ta điều kiện của @thm:lsk-tarski-vaught, nên $\mathfrak{M}^+ \preccurlyeq \mathfrak{B}$. Gọi $\mathfrak{M}$ là thu hẹp của $\mathfrak{M}^+$ về $\mathcal{L}$. Cấu trúc này là một mô hình của $T$, vì $T$ đúng trong $\mathfrak{B}$, và đếm được, vì $C$ đếm được.

Cho $a \in M^{n_j}$. Chọn các hằng $e_1, \dots, e_m \in C$ sao cho $a_i = e_i^{\mathfrak{B}}$. Cặp $(j, e)$ là $(j_k, e_k)$ với một $k$ nào đó, nên bước $3k+2$ đã đưa $\neg \sigma(e)$ vào $\Delta^*$ với một $\sigma \in \Sigma_j$ nào đó. Khi đó $\mathfrak{B} \models \neg \sigma(e)$, và do đó $\mathfrak{M} \models \neg \sigma(a)$, vì $\mathfrak{M}^+ \preccurlyeq \mathfrak{B}$. Vậy $a$ không thực hiện $\Sigma_j$, và $\mathfrak{M}$ bỏ qua mỗi $\Sigma_j$.
:::

::: figure fig:omty-witnesses {fig=f8-omty-witnesses width=0.9}
Danh sách công việc của chứng minh. Các bước đi theo từng nhóm ba bước. Bước $3k$ quyết định câu $\sigma_k$, bước $3k+1$ thêm một nhân chứng cho $\sigma_k$ nếu câu này bắt đầu bằng $\exists$, và bước $3k+2$ bảo đảm rằng bộ $e_k$ không thực hiện $\Sigma_{j_k}$. Mỗi bước thêm nhiều nhất một câu và vẫn giữ được một mô hình.
:::

Mỗi phần tử của $\mathfrak{M}$ có một tên trong $C$, và do đó mỗi bộ cũng có tên, có thể với các hằng lặp lại. Đó là lý do bước $3k+2$ phải xử lý cả các bộ có hằng lặp lại. Các đẳng thức $x_i = x_l$ trong $\chi$ bảo đảm rằng bộ $a$ thỏa mãn $\neg \sigma$ phù hợp với các chỗ lặp lại ấy.

Cùng với @prop:omty-isolated-realized, ta được câu trả lời trọn vẹn cho một lý thuyết đầy đủ trong một ngôn ngữ đếm được. Một kiểu bộ phận của $T$ bị một mô hình đếm được nào đó bỏ qua khi và chỉ khi kiểu ấy không cô lập trên $T$. Điều tương tự đúng với một kiểu $p$ trên một tập tham số đếm được $A$ trong một cấu trúc $\mathfrak{M}$ của một ngôn ngữ đếm được. Ta áp dụng định lý cho lý thuyết đầy đủ $\operatorname{Th}(\mathfrak{M}_A)$ trong ngôn ngữ đếm được $\mathcal{L}(A)$. Một mô hình đếm được của lý thuyết này bỏ qua $p$ là một cấu trúc $\mathfrak{K} \equiv \mathfrak{M}$ cùng với một ánh xạ sơ cấp bộ phận $a \mapsto a^{\mathfrak{K}}$ từ $A$ vào $K$, và không bộ nào của $K$ thực hiện ảnh của $p$.

::: example ex:omty-arithmetic-omit (Trở lại với số học đúng)
Kiểu $\Sigma = \{\bar{n} < x : n \in \mathbb{N}\}$ trong Mục 8.1 không cô lập trên số học đúng $T$. Vậy $T$ có một mô hình đếm được bỏ qua $\Sigma$. Mỗi mô hình của $T$ bỏ qua $\Sigma$ thì không có phần tử không chuẩn nào, nên đẳng cấu với $\mathfrak{N}$ theo phần 3 của @prop:pa-standard-initial. Ở đây định lý cho ta một mô hình mà ta đã biết.

Bây giờ ta thêm một hằng $c$ và đặt $T' = T \cup \{\bar{n} < c : n \in \mathbb{N}\}$. Kiểu $\{x < c\} \cup \{x \neq \bar{n} : n \in \mathbb{N}\}$ nói rằng $x$ là một phần tử không chuẩn nhỏ hơn $c$. Mỗi mô hình của $T'$ thực hiện kiểu này, bằng phần tử $c - 1$, nên theo định lý có một công thức cô lập kiểu này trên $T'$. Công thức $S(x) = c$ là một công thức như vậy.
:::

## Các ngôn ngữ không đếm được

Ta không thể bỏ giả thiết về ngôn ngữ.

::: example ex:omty-uncountable (Một lý thuyết trong một ngôn ngữ không đếm được)
Cho $\mathcal{L}$ có các ký hiệu hằng $c_\alpha$ với $\alpha < \omega_1$ và $d_n$ với $n \in \mathbb{N}$, và cho $T$ nói rằng các $c_\alpha$ đôi một khác nhau và các $d_n$ đôi một khác nhau. Đặt $\Sigma(x) = \{x \neq d_n : n \in \mathbb{N}\}$.

*Mỗi mô hình đều thực hiện $\Sigma$.* Một mô hình của $T$ có ít nhất $\aleph_1$ phần tử, đó là các giá trị của các $c_\alpha$. Chỉ có đếm được phần tử trong số đó là giá trị của các $d_n$, nên có một phần tử khác với mỗi $d_n$. Nói riêng, $\Sigma$ là một kiểu bộ phận của $T$.

*Không công thức nào cô lập $\Sigma$.* Cho $\varphi(x)$ là một công thức, cho $\mathfrak{K} \models T$ và cho $b \in K$ thỏa mãn $\mathfrak{K} \models \varphi(b)$. Nếu $b = d_m^{\mathfrak{K}}$ với một $m$ nào đó, thì $T \not\models \forall x \, (\varphi \to x \neq d_m)$. Nếu không, ta chọn $N$ sao cho $d_N$ không xuất hiện trong $\varphi$, và gọi $\mathfrak{K}'$ là cấu trúc nhận được từ $\mathfrak{K}$ khi chuyển giá trị của $d_N$ sang $b$. Các giá trị của các $d_n$ trong $\mathfrak{K}'$ vẫn đôi một khác nhau, nên $\mathfrak{K}' \models T$. Ta cũng có $\mathfrak{K}' \models \varphi(b)$, vì $\varphi$ không nhắc đến $d_N$, và $\mathfrak{K}' \models b = d_N$. Vậy $T \not\models \forall x \, (\varphi \to x \neq d_N)$.

Vậy $T$ có một mô hình, $\Sigma$ không cô lập, và không mô hình nào của $T$ bỏ qua $\Sigma$. Lý thuyết $T$ không đầy đủ, và ví dụ này cần đến điều đó. Trong một lý thuyết đầy đủ mở rộng $T$, mỗi $d_n$ bằng nhiều nhất một $c_\alpha$. Vậy có một $c_\alpha$ khác với mỗi $d_n$, và khi đó công thức $x = c_\alpha$ cô lập $\Sigma$. Nhưng khi ngôn ngữ không đếm được, ngay cả với các lý thuyết đầy đủ, định lý cũng không còn đúng. Lời giải của phần kiểm tra trong Mục 8.2 đưa ra một lý thuyết đầy đủ trong một ngôn ngữ không đếm được. Lý thuyết ấy có một kiểu không cô lập mà không mô hình nào bỏ qua.
:::

Chứng minh của định lý hỏng ở chỗ liệt kê các câu. Trong một ngôn ngữ không đếm được, các bước của phép dựng phải chạy qua một danh sách không đếm được, và ở một bước giới hạn, tập hữu hạn $\Delta_s$ trở thành vô hạn. Khi đó lập luận của bước $3k+2$ không dùng được nữa, vì lập luận này cần hội của $\Delta_s$ dưới dạng một công thức.

::: check chk:omty-theorem

1. Trong chứng minh, vì sao mỗi phần tử của $\mathfrak{M}$ có một tên trong $C$?
2. Cho $T$ là lý thuyết của một tập vô hạn trong ngôn ngữ rỗng. Kiểu $\{x_1 \neq x_2\}$ có cô lập không? Kiểu $\{x_1 \neq x_2, x_2 \neq x_3, x_1 \neq x_3\}$ có cô lập không? Những mô hình nào bỏ qua kiểu này?
3. Cho $T$ là một lý thuyết đầy đủ trong một ngôn ngữ đếm được và cho $\Sigma$ là một kiểu bộ phận của $T$ được thực hiện trong mỗi mô hình đếm được của $T$. Chỉ ra rằng $\Sigma$ là cô lập.
:::
