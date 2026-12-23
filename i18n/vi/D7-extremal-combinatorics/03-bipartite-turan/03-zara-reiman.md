---
title: "Dấu bằng và mặt phẳng xạ ảnh"
source: content/D7-extremal-combinatorics/03-bipartite-turan/03-zara-reiman.md
source_hash: "3a04705e"
translator: agent
reviewed_by: ""
---

Với các khối cỡ 2 nhân 2, phép đếm các cặp có thể thực hiện mà không mất mát gì. Kết quả là một cận đạt được vô hạn lần, và các ma trận đạt cận này là các hình học.

Cho $q \ge 0$ là một số nguyên. Một [mặt phẳng xạ ảnh]{.idx} cấp $q$ gồm $q^2 + q + 1$ điểm và $q^2 + q + 1$ đường thẳng. Mỗi đường thẳng là một tập gồm $q + 1$ điểm, và hai điểm khác nhau bất kỳ nằm trên đúng một đường thẳng. [[incidence-matrix|Ma trận liên thuộc]] có một hàng cho mỗi điểm và một cột cho mỗi đường thẳng, với số 1 ở chỗ mà điểm nằm trên đường thẳng. Mặt phẳng Fano có cấp 2. Các cấp 0 và 1 là các dạng tầm thường mà phần lớn các sách bỏ qua: một điểm trên một đường thẳng, và một tam giác với ba cạnh của nó. Với một số nguyên tố $p$, mặt phẳng trên $\mathbb{F}_p$ ở @sec:tur-bipartite có cấp $p$.

::: theorem thm:zara-reiman (Reiman)
Với mọi $n \ge 1$, ta có
$$ z(n, n; 2, 2) \le \frac{n}{2} \left( 1 + \sqrt{4n - 3} \right) . $$ {#eq:zara-reiman}
Cho một ma trận có $n$ hàng và $n$ cột, không có hình chữ nhật. Số các số 1 của nó bằng vế phải khi và chỉ khi nó là ma trận liên thuộc của một mặt phẳng xạ ảnh.
:::

::: proof
*Cận.* Cho một ma trận không có hình chữ nhật, và gọi $c_1, \dots, c_n$ là số các số 1 trong các cột của nó, với tổng $e$. Mỗi cặp hàng xuất hiện ở không quá một cột, nên $\sum_j \binom{c_j}{2} \le \binom{n}{2}$, tức là
$$ \sum_{j=1}^{n} c_j^2 - e \le n(n - 1) . $$
Theo bất đẳng thức Cauchy-Schwarz, $\sum_j c_j^2 \ge e^2/n$. Vậy $e^2 - ne - n^2 (n - 1) \le 0$. Do đó $e$ không quá nghiệm lớn hơn của đa thức $x^2 - nx - n^2(n - 1)$, và nghiệm này là
$$ \frac{1}{2} \left( n + \sqrt{n^2 + 4 n^2 (n - 1)} \right) = \frac{n}{2} \left( 1 + \sqrt{4n - 3} \right) . $$

*Đẳng thức cho một mặt phẳng.* Giả sử $e$ bằng nghiệm này. Khi đó cả hai bất đẳng thức ở trên đều là đẳng thức. Đẳng thức trong bất đẳng thức Cauchy-Schwarz nói rằng mọi $c_j$ bằng nhau, nên $c_j = e/n = \frac{1}{2}(1 + \sqrt{4n - 3})$. Gọi số nguyên này là $q + 1$. Nó ít nhất bằng 1, nên $q \ge 0$. Từ $(2q + 1)^2 = 4n - 3$ ta được $n = q^2 + q + 1$. Đẳng thức trong bất đẳng thức thứ nhất nói rằng mỗi cặp hàng xuất hiện ở đúng một cột. Vậy các hàng và các cột là các điểm và các đường thẳng của một mặt phẳng xạ ảnh cấp $q$.

*Một mặt phẳng cho đẳng thức.* Cho ma trận là ma trận liên thuộc của một mặt phẳng cấp $q$, với $n = q^2 + q + 1$. Nếu có một hình chữ nhật thì hai điểm sẽ nằm trên hai đường thẳng. Số các số 1 là $n(q + 1)$. Vì $\sqrt{4n - 3} = 2q + 1$, đây chính là vế phải của @eq:zara-reiman.
:::

Định nghĩa của một mặt phẳng nói về các điểm và các cặp điểm. Từ đó suy ra các mệnh đề đối ngẫu: mỗi điểm nằm trên $q + 1$ đường thẳng, và hai đường thẳng khác nhau gặp nhau tại đúng một điểm (@exr:zara-order-three).

::: example ex:zara-reiman-values (Cận với n nhỏ)
Với $n = 1, \dots, 7$, vế phải của @eq:zara-reiman sau khi làm tròn xuống là $1, 3, 6, 9, 12, 16, 21$. Đây là các giá trị đúng trong @ex:zara-small. Khác biệt đầu tiên xuất hiện khi $n = 8$: cận là $4(1 + \sqrt{29}) \approx 25.54$, tức là 25, còn phép tìm kiếm ở @sec:zara-computing cho $z(8, 8; 2, 2) = 24$. @fig:zara-reiman cho thấy các giá trị đến $n = 21$. Trong khoảng này, cận đạt được khi và chỉ khi $n = 1, 3, 7, 13, 21$, ứng với các cấp 0, 1, 2, 3, 4.
:::

::: figure fig:zara-reiman {fig=d7-zara-reiman width=1}
Các giá trị của $z(n, n; 2, 2)$ với $1 \le n \le 21$, vẽ thành các chấm, và cận $\frac{n}{2}(1 + \sqrt{4n - 3})$, vẽ thành một đường cong. Các vòng tròn đánh dấu $n = 1, 3, 7, 13, 21$, nơi giá trị nằm trên đường cong. Các giá trị là 1, 3, 6, 9, 12, 16, 21, 24, 29, 34, 39, 45, 52, 56, 61, 67, 74, 81, 88, 96, 105 [@oeisa072567].
:::

Với những $q$ nào thì có một mặt phẳng? Nếu $q$ là một lũy thừa của một số nguyên tố thì các điểm và các đường thẳng của mặt phẳng xạ ảnh trên trường có $q$ phần tử cho một mặt phẳng như vậy. Ta chỉ cần điều này với số nguyên tố $q = p$. Chưa ai biết một mặt phẳng nào có cấp $q \ge 2$ khác, và câu hỏi liệu có mặt phẳng như vậy hay không vẫn còn mở. Theo một định lý của Bruck và Ryser, không có mặt phẳng nào cấp 6 [@bruck1949]. Vậy cận với $n = 43$, bằng $43 \cdot 7 = 301$, không đạt được.

## Đồ thị không có chu trình 4 đỉnh

Theo @prop:zara-graphs, định lý cho $\operatorname{ex}(n, C_4) \le \frac{n}{4} (1 + \sqrt{4n - 3})$. Với $n = q^2 + q + 1$, vế phải là $\frac{1}{2} (q + 1)(q^2 + q + 1)$. Với một số nguyên tố $q$, đồ thị cực có $\frac{1}{2} q (q + 1)^2$ cạnh (@thm:tur-polarity). Hiệu của chúng chỉ là $\frac{1}{2}(q + 1)$, tức là một nửa cho mỗi đỉnh có khuyên mà ta đã phải bỏ. Z. Füredi chứng minh rằng đồ thị cực là tốt nhất: với mỗi lũy thừa $q > 13$ của một số nguyên tố, ta có
$$ \operatorname{ex}(q^2 + q + 1, C_4) = \frac{1}{2} q (q + 1)^2 $$
[@furedi1996a]. Ta phát biểu điều này mà không chứng minh. Với các $n$ khác, giá trị chính xác chỉ được biết trong một số ít trường hợp.

::: check chk:zara-reiman
1. Tính cận của @thm:zara-reiman với $n = 31$. Cận này có đạt được không?
2. Hai bất đẳng thức nào là đẳng thức với một mặt phẳng xạ ảnh, và chúng nói điều gì?
3. So sánh $\frac{1}{2} q (q+1)^2$ khi $q = 2$ với $\operatorname{ex}(7, C_4)$.
:::
