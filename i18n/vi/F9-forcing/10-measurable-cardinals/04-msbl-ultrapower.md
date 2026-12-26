---
title: "Siêu lũy thừa của vũ trụ"
source: content/F9-forcing/10-measurable-cardinals/04-msbl-ultrapower.md
source_hash: "f61c1fb7"
translator: agent
reviewed_by: ""
---

Trong F2, siêu lũy thừa của một cấu trúc $\mathfrak{B}$ gồm các lớp của những hàm đi từ một tập chỉ số vào $B$. Bây giờ ta lấy $\mathfrak{B}$ là vũ trụ $\mathbf{V}$ với quan hệ $\in$. Đây không phải là một tập, nên ta phải cẩn thận ở ba chỗ. Các lớp của hàm quá lớn, tính đúng trong $\mathbf{V}$ không diễn đạt được bằng một công thức duy nhất, và kết quả là một lớp chứ không phải là một tập.

Cho $S$ là một tập và $U$ là một siêu lọc trên $S$. Trong mục này, một *hàm* $f, g, \dots$ luôn là một hàm có tập xác định $S$ và có các giá trị là những tập bất kỳ.

## Các lớp

Với các hàm $f$ và $g$, đặt
$$ f =_U g \iff \{s \in S : f(s) = g(s)\} \in U, \qquad f \in_U g \iff \{s \in S : f(s) \in g(s)\} \in U . $$ {#eq:msbl-ult-relations}
Như trong F2, quan hệ $=_U$ là một quan hệ tương đương, và $\in_U$ tương thích với nó. Nhưng các hàm $g$ với $g =_U f$ tạo thành một lớp thực sự nếu $U$ chứa một tập khác $S$: bên ngoài tập này, $g$ có thể có giá trị bất kỳ. Một lớp thực sự không thể là phần tử của bất cứ thứ gì. Ta dùng một mẹo của Dana Scott và chỉ giữ lại các hàm có hạng nhỏ nhất có thể (@def:cum-rank).

::: definition def:msbl-ultrapower (Siêu lũy thừa của vũ trụ)
Với một hàm $f$, cho $[f]$ là tập mọi $g$ với $g =_U f$ sao cho không $g'$ nào với $g' =_U f$ có hạng nhỏ hơn hạng của $g$. **Siêu lũy thừa của vũ trụ** theo $U$ là lớp
$$ \operatorname{Ult}(\mathbf{V}, U) = \{[f] : f \text{ là một hàm có tập xác định } S\} $$
với quan hệ $E$ được cho bởi: $[f] \mathrel{E} [g]$ khi và chỉ khi $f \in_U g$.
:::

Tập $[f]$ khác rỗng, và nó là một tập vì nó nằm trong một $V_\alpha$ nào đó. Ta có $[f] = [g]$ khi và chỉ khi $f =_U g$. Vậy $\operatorname{Ult}(\mathbf{V}, U)$ là một lớp được định nghĩa bởi một công thức với tham số $U$, và $E$ cũng vậy. @fig:msbl-ultrapower cho thấy hai hàm có cùng một lớp.

::: figure fig:msbl-ultrapower {fig=f9-msbl-ultrapower width=0.8}
Hai hàm $f$ và $g$ trên $S$ trùng nhau trên một tập lớn. Phần của $S$ mà trên đó chúng khác nhau có độ đo $0$. Vậy chúng là cùng một phần tử $[f] = [g]$ của siêu lũy thừa.
:::

## Định lý Łoś, từng công thức một

Trong F2, định lý Łoś (@thm:lsk-los) là một phát biểu về mọi công thức. Ở đây không thể như vậy: theo định lý Tarski (@thm:inc-tarski), “$\varphi$ đúng trong $\mathbf{V}$” không phải là một công thức với biến $\varphi$. Vậy ta được một sơ đồ: một định lý cho mỗi công thức. Với một công thức $\varphi$, cho $\varphi^{\operatorname{Ult}}$ là công thức có được khi ta thay $\in$ bằng $E$ và cho mọi lượng từ chạy trên $\operatorname{Ult}(\mathbf{V}, U)$.

::: theorem thm:msbl-los (Định lý Łoś cho vũ trụ)
Cho $\varphi(x_1, \dots, x_n)$ là một công thức của lý thuyết tập hợp. ZFC chứng minh: với mỗi siêu lọc $U$ trên một tập $S$ và mọi hàm $f_1, \dots, f_n$ có tập xác định $S$,
$$ \varphi^{\operatorname{Ult}}([f_1], \dots, [f_n]) \iff \{s \in S : \varphi(f_1(s), \dots, f_n(s))\} \in U . $$ {#eq:msbl-los}
:::

::: proof
Ta dùng quy nạp theo $\varphi$. Phép quy nạp diễn ra bên ngoài ZFC: từ các chứng minh cho các phần của $\varphi$, ta dựng một chứng minh cho $\varphi$. Ta viết $\| \varphi \|$ cho tập ở vế phải của @eq:msbl-los.

Với $x_1 = x_2$ và $x_1 \in x_2$, khẳng định chính là định nghĩa. Với $\neg \varphi$ và $\varphi \wedge \psi$, khẳng định suy ra từ hai sự kiện về siêu lọc: $S \setminus A \in U$ khi và chỉ khi $A \notin U$, và $A \cap B \in U$ khi và chỉ khi $A \in U$ và $B \in U$.

Cho $\varphi$ là $\exists y\, \psi(y, x_1, \dots, x_n)$. Nếu $\varphi^{\operatorname{Ult}}$ đúng với $[f_1], \dots, [f_n]$, thì có một hàm $g$ sao cho $\psi^{\operatorname{Ult}}$ đúng với $[g], [f_1], \dots, [f_n]$. Theo khẳng định cho $\psi$, tập $\| \psi(g, f_1, \dots, f_n) \|$ thuộc $U$. Tập này là tập con của $\| \varphi(f_1, \dots, f_n) \|$, nên $\| \varphi(f_1, \dots, f_n) \|$ cũng thuộc $U$.

Ngược lại, cho $A = \| \varphi(f_1, \dots, f_n) \| \in U$. Với mỗi $s \in A$, có một $y$ thỏa mãn $\psi(y, f_1(s), \dots, f_n(s))$. Các $y$ như vậy có thể tạo thành một lớp thực sự. Vì thế, với mỗi $s \in A$, ta lấy tập các $y$ như vậy có hạng nhỏ nhất, và theo tiên đề chọn, ta chọn một phần tử $g(s)$ của tập này. Với $s \notin A$, đặt $g(s) = \emptyset$. Khi đó $A \subseteq \| \psi(g, f_1, \dots, f_n) \|$. Vậy tập này thuộc $U$, và theo khẳng định cho $\psi$, công thức $\varphi^{\operatorname{Ult}}$ đúng với $[f_1], \dots, [f_n]$.
:::

Với một tập $x$, cho $c_x$ là hàm hằng trên $S$ có giá trị $x$. Nếu ta đặt các hàm hằng vào @eq:msbl-los, thì tập ở vế phải là $S$ hoặc $\emptyset$. Vậy với mỗi $\varphi$, ta được
$$ \varphi^{\operatorname{Ult}}([c_{x_1}], \dots, [c_{x_n}]) \iff \varphi(x_1, \dots, x_n) . $$ {#eq:msbl-constants}
Nói riêng, mỗi tiên đề của ZFC đều đúng trong $\operatorname{Ult}(\mathbf{V}, U)$. Điều này đúng với mỗi siêu lọc, kể cả với một siêu lọc trên $\omega$.

## Khi nào siêu lũy thừa bị chặn dưới tốt

Ta muốn so sánh $\operatorname{Ult}(\mathbf{V}, U)$ với $\mathbf{V}$, và để làm việc đó, ta muốn có một lớp bắc cầu. Một lớp với một quan hệ có một phép co thành một lớp bắc cầu nếu quan hệ đó bị chặn dưới tốt, giống tập và có tính ngoại diên.

::: theorem thm:msbl-ultrapower-wf (Các siêu lũy thừa bị chặn dưới tốt)
Cho $U$ là một siêu lọc trên một tập $S$. Quan hệ $E$ của $\operatorname{Ult}(\mathbf{V}, U)$ bị chặn dưới tốt khi và chỉ khi $U$ là đầy đủ đếm được. Trong trường hợp này, có đúng một lớp bắc cầu $M$ và đúng một đẳng cấu $\pi$ từ $(\operatorname{Ult}(\mathbf{V}, U), E)$ đến $(M, \in)$.
:::

::: proof
Chứng minh có ba phần. Nếu $U$ là đầy đủ đếm được, thì một dãy giảm vô hạn đối với $E$ sẽ cho một dãy giảm các tập tại một điểm $s$. Nếu $U$ không đầy đủ đếm được, thì ta viết ra một dãy giảm. Trong trường hợp tốt, phép đệ quy theo $E$ cho ta phép co.

*Các siêu lọc đầy đủ đếm được.* Cho $U$ là đầy đủ đếm được, và giả sử có một tập khác rỗng các phần tử của siêu lũy thừa không có phần tử tối tiểu đối với $E$. Khi đó ta có thể chọn các hàm $f_0, f_1, \dots$ với $[f_{n + 1}] \mathrel{E} [f_n]$ với mỗi $n$. Các tập $B_n = \{s : f_{n + 1}(s) \in f_n(s)\}$ thuộc $U$, và $\bigcap_n B_n$ cũng vậy. Lấy một $s$ trong giao này. Khi đó $f_0(s) \ni f_1(s) \ni f_2(s) \ni \dots$, trái với tiên đề chính quy.

*Các siêu lọc khác.* Cho $A_n \in U$ với $n \in \omega$, trong đó $\bigcap_n A_n \notin U$. Ta có thể thay $A_n$ bằng $A_0 \cap \dots \cap A_n$, rồi bỏ $\bigcap_n A_n$ khỏi mỗi tập, vì phần bù của giao này thuộc $U$. Vậy ta có thể giả sử rằng $A_0 \supseteq A_1 \supseteq \dots$ và $\bigcap_n A_n = \emptyset$. Với $s \in S$, cho $r(s)$ là số các $n$ với $s \in A_n$. Số này hữu hạn. Đặt $f_n(s) = \max(r(s) - n, 0)$. Với $s \in A_n$, ta có $r(s) \ge n + 1$, nên $f_{n + 1}(s) \in f_n(s)$. Do đó $[f_{n + 1}] \mathrel{E} [f_n]$ với mỗi $n$, và $E$ không bị chặn dưới tốt.

*Phép co.* Cho $U$ là đầy đủ đếm được. Quan hệ $E$ *có tính ngoại diên*, vì theo @thm:msbl-los, tiên đề ngoại diên đúng trong siêu lũy thừa. Quan hệ này *giống tập*: nếu $[g] \mathrel{E} [f]$, thì ta có thể thay đổi $g$ trên một tập có độ đo $0$ để có $g(s) \in f(s) \cup \{\emptyset\}$ với mọi $s$. Các hàm thuộc loại này tạo thành một tập, nên các $[g]$ với $[g] \mathrel{E} [f]$ tạo thành một tập.

Theo @thm:absm-recursion, có đúng một hàm lớp $\pi$ trên $\operatorname{Ult}(\mathbf{V}, U)$ với
$$ \pi(x) = \{\pi(y) : y \mathrel{E} x\} . $$ {#eq:msbl-collapse}
Cho $M$ là lớp các giá trị của nó. Khi đó $M$ bắc cầu, và $y \mathrel{E} x$ kéo theo $\pi(y) \in \pi(x)$. Phần còn lại giống như trong định lý Mostowski cho các tập (@thm:tfr-mostowski). Thứ nhất, $\pi$ là đơn ánh. Nếu không, lấy một $x$ tối tiểu đối với $E$ sao cho $\pi(x) = \pi(x')$ với một $x' \ne x$ nào đó. Có một $x$ như vậy, vì $E$ bị chặn dưới tốt và giống tập. Với $y \mathrel{E} x$, có một $y' \mathrel{E} x'$ với $\pi(y) = \pi(y')$, và $y = y'$ theo cách chọn $x$. Với $y' \mathrel{E} x'$, có một $y \mathrel{E} x$ với $\pi(y) = \pi(y')$, và lại có $y = y'$. Vậy $x$ và $x'$ có cùng các phần tử theo nghĩa của $E$, và $x = x'$. Thứ hai, nếu $\pi(y) \in \pi(x)$, thì $\pi(y) = \pi(z)$ với một $z \mathrel{E} x$ nào đó. Vậy $y = z$ và $y \mathrel{E} x$. Một đẳng cấu đến một lớp bắc cầu phải thỏa mãn @eq:msbl-collapse, nên $\pi$ và $M$ là duy nhất.
:::

Trong chứng minh này, chữ “lớp” luôn có nghĩa là một lớp có một định nghĩa. Ở đây định nghĩa của $M$ và $\pi$ chỉ dùng tham số $U$. Định lý về “mọi lớp bắc cầu” lại là một sơ đồ.

Ta thấy rằng các hàm trong @eq:msbl-descending không phải là một sự tình cờ. Bảng trong Mục 10.1 chính là chứng minh của phần thứ hai với $S = \omega$ và $A_n = \{k : k > n\}$.

## Phép nhúng

Từ đây trở đi, cho $U$ là đầy đủ đếm được. Ta quên lớp $\operatorname{Ult}(\mathbf{V}, U)$ và làm việc với phép co $M$ của nó. Ta viết $[f]$ cho phần tử $\pi([f])$ của $M$. Vậy mỗi phần tử của $M$ là $[f]$ với một hàm $f$ nào đó trên $S$, và
$$ [f] \in [g] \iff \{s : f(s) \in g(s)\} \in U, \qquad [f] = [g] \iff \{s : f(s) = g(s)\} \in U . $$ {#eq:msbl-brackets}
Với một tập $x$, đặt $j(x) = [c_x]$. Cách đặt này định nghĩa một hàm lớp $j : \mathbf{V} \to M$.

Vì $\pi$ là một đẳng cấu, @thm:msbl-los đúng với $M$: với mỗi công thức $\varphi$, công thức tương đối hóa $\varphi^M([f_1], \dots, [f_n])$ đúng khi và chỉ khi $\{s : \varphi(f_1(s), \dots, f_n(s))\} \in U$. Với các hàm hằng, ta được
$$ \varphi(x_1, \dots, x_n) \iff \varphi^M(j(x_1), \dots, j(x_n)) . $$ {#eq:msbl-elementary}

Lớp $M$ là gì? Đó là một lớp bắc cầu, và mỗi tiên đề của ZFC đều đúng trong đó. Lớp này chứa mọi số thứ tự. Thật vậy, nếu $\alpha$ là một số thứ tự, thì $j(\alpha)$ là một số thứ tự của $M$, và $j$ là hàm tăng trên các số thứ tự. Vậy $j(\alpha) \ge \alpha$, vì một ánh xạ tăng trên các số thứ tự không bao giờ có giá trị nhỏ hơn đối số. Do đó $\alpha \in M$, vì $M$ bắc cầu. Vậy $M$ là một [[inner-model|mô hình trong]] mà trong đó tiên đề chọn đúng.

Nếu $U$ là siêu lọc chính, thì ta không được gì mới: $M = \mathbf{V}$ và $j$ là hàm đồng nhất (@exr:msbl-principal-ult). Trong mục sau, ta xét một siêu lọc không chính $U$ trên một bản số đo được. Khi đó $M$ khác $\mathbf{V}$, và $j$ dời một số thứ tự.

::: check chk:msbl-ultrapower
1. Cho $U$ là một siêu lọc trên $S$. Phần tử nào của siêu lũy thừa thỏa mãn định nghĩa của tập rỗng? Hãy mô tả mọi hàm trong lớp của nó đối với $=_U$.
2. Cho $f(s) = \{a(s), b(s)\}$ với hai hàm $a$ và $b$. Chỉ ra rằng $[f] = \{[a], [b]\}$ trong $M$.
3. Chứng minh của @thm:msbl-los dùng ở chỗ nào việc $U$ là một siêu lọc chứ không chỉ là một bộ lọc?
4. Cho $U$ là một siêu lọc không chính trên $\omega$. Câu “không có dãy số thứ tự giảm vô hạn nào” đúng trong $\operatorname{Ult}(\mathbf{V}, U)$. Vì sao điều này không mâu thuẫn với @eq:msbl-descending?
:::
