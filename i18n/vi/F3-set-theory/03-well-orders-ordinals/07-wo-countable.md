---
title: Số thứ tự đếm được
source: content/F3-set-theory/03-well-orders-ordinals/07-wo-countable.md
source_hash: "1ba080b4"
translator: agent
reviewed_by: ""
---

Các số thứ tự trong @fig:wo-opening đều đếm được: mỗi số là kiểu của một thứ tự tốt trên một tập đếm được. Chúng cũng đều được vẽ bên trong khoảng $[0, 1]$ các số hữu tỉ. Đây không phải là ngẫu nhiên. Mục này chỉ ra rằng mỗi số thứ tự đếm được là kiểu của một tập số hữu tỉ được sắp tốt, đưa ra các tập như vậy cho một số số thứ tự đếm được lớn, và gọi tên số thứ tự đầu tiên không đếm được.

Một số thứ tự là *đếm được* nếu nó là một tập đếm được theo nghĩa của F1 (F1, Mục 10.3): hữu hạn hoặc cùng lực lượng với $\mathbb{N}$. Các số thứ tự $n$, $\omega$, $\omega + 1$, $\omega \cdot 2$ và $\omega^2$ đều đếm được. Số cuối là kiểu của $\mathbb{N} \times \mathbb{N}$, một tập đếm được theo F1 (@prop:card-product-countable).

## Các thứ tự đếm được bên trong tập số hữu tỉ

::: theorem thm:wo-countable-in-q (Các thứ tự đếm được nhúng vào ℚ)
Cho $(A, <)$ là một thứ tự tuyến tính đếm được. Khi đó có một ánh xạ tăng $f : A \to \mathbb{Q}$. Ảnh của nó là một tập con của $\mathbb{Q}$ đẳng cấu với $A$. Nói riêng, mỗi số thứ tự đếm được là kiểu thứ tự của một tập con được sắp tốt của $\mathbb{Q}$, và thậm chí của $\mathbb{Q} \cap (0, 1)$.
:::

::: proof
Liệt kê các phần tử của $A$ thành $a_0, a_1, a_2, \dots$, không lặp lại (một danh sách hữu hạn nếu $A$ hữu hạn). Ta định nghĩa $f(a_n)$ bằng đệ quy theo $n$, sao cho ở mỗi bước $f$ tăng trên $\{a_0, \dots, a_n\}$. Đặt $f(a_0) = 0$. Giả sử $f(a_0), \dots, f(a_{n-1})$ đã được định nghĩa. Gọi $L$ là tập các $f(a_i)$ với $i < n$ và $a_i < a_n$, và $U$ là tập các $f(a_i)$ với $i < n$ và $a_i > a_n$. Mỗi phần tử của $L$ nằm dưới mỗi phần tử của $U$, vì cho tới lúc này $f$ tăng. Đặt
$$ f(a_n) = \begin{cases} (\max L + \min U)/2 & \text{nếu } L \text{ và } U \text{ khác rỗng,} \\ \max L + 1 & \text{nếu chỉ } L \text{ khác rỗng,} \\ \min U - 1 & \text{nếu chỉ } U \text{ khác rỗng,} \\ 0 & \text{nếu } n = 0 . \end{cases} $$
Khi đó $f(a_n)$ nằm trên mỗi phần tử của $L$ và nằm dưới mỗi phần tử của $U$, nên $f$ tăng trên $\{a_0, \dots, a_n\}$. Vậy $f$ tăng trên $A$. Để rơi vào $(0, 1)$, hãy hợp $f$ với ánh xạ tăng $x \mapsto \tfrac{1}{2} + \tfrac{x}{2(1 + |x|)}$, ánh xạ đưa $\mathbb{Q}$ vào $\mathbb{Q} \cap (0, 1)$.
:::

::: lean thm:wo-countable-in-q
:::

Chứng minh chỉ dùng một tính chất của $\mathbb{Q}$: giữa hai số hữu tỉ có một số hữu tỉ thứ ba, và không có số hữu tỉ nhỏ nhất hay lớn nhất. Nó không lựa chọn gì ngoài danh sách của $A$, vì mỗi giá trị được cho bởi một công thức. Nó là một nửa của phương pháp tiến lùi của Cantor, phương pháp chỉ ra rằng mỗi thứ tự tuyến tính trù mật đếm được khác rỗng không có điểm đầu mút đều đẳng cấu với $\mathbb{Q}$ (@exr:wo-embed-in-q).

Chiều ngược lại có sẵn: một tập con của $\mathbb{Q}$ là đếm được, vì $\mathbb{Q}$ đếm được. Vậy các số thứ tự đếm được đúng là các kiểu của các tập con được sắp tốt của $\mathbb{Q}$. Điều tương tự đúng với $\mathbb{R}$ thay cho $\mathbb{Q}$: một tập con được sắp tốt của $\mathbb{R}$ là đếm được, mặc dù $\mathbb{R}$ thì không (@exr:wo-real-countable).

## Vẽ các số thứ tự đếm được lớn

Chứng minh của @thm:wo-countable-in-q cho một tập các số hữu tỉ, nhưng không cho một hình vẽ. Với các số thứ tự của @fig:wo-opening ta có thể làm tốt hơn, và đặt các điểm theo một quy tắc.

*Số thứ tự $\omega$.* Đặt $n$ tại $1 - 2^{-n}$. Các điểm $0, \tfrac{1}{2}, \tfrac{3}{4}, \tfrac{7}{8}, \dots$ leo dần về 1 và không bao giờ tới 1.

*Số thứ tự $\omega^2$.* Cắt $[0, 1)$ thành các mảnh $I_j = [1 - 2^{-j}, 1 - 2^{-(j+1)})$ với $j = 0, 1, 2, \dots$ Mỗi mảnh là một khoảng nửa mở có độ dài $2^{-(j+1)}$. Đặt một bản sao thu nhỏ của $\omega$ vào $I_j$, như trên. Bản sao trong $I_j$ đứng trước bản sao trong $I_{j+1}$, nên thứ tự là thứ tự từ điển trên $\mathbb{N} \times \mathbb{N}$, có kiểu $\omega^2$. @fig:wo-omega-squared-q cho thấy những bản sao đầu tiên.

::: figure fig:wo-omega-squared-q {fig=f3-wo-omega-squared-q width=0.95}
Số thứ tự $\omega^2$ dưới dạng một tập các số hữu tỉ. Một bản sao thu nhỏ của $\omega$ lấp đầy mảnh $[0, \tfrac{1}{2})$ và dồn dần về $\tfrac{1}{2}$, bản sao tiếp theo lấp đầy $[\tfrac{1}{2}, \tfrac{3}{4})$, và cứ thế. Các bản sao dồn dần về 1, số không thuộc tập.
:::

*Các số thứ tự $\omega^n$.* Làm lại cùng bước đó, ta được $\omega^3$: đặt một bản sao của tập cho $\omega^2$ vào mỗi mảnh $I_j$. Bằng quy nạp theo $n$, có một tập $Q_n \subseteq [0, 1)$ các số hữu tỉ có kiểu $\omega^n$, trong đó $\omega^n$ là tên của kiểu của $\mathbb{N}^n$ với thứ tự từ điển.

*Số thứ tự $\omega^\omega$.* Đặt một bản sao thu nhỏ của $Q_j$ vào mảnh $I_j$, với mỗi $j$. Kết quả có một bản sao của $\omega^0 = 1$, rồi một bản sao của $\omega^1$, rồi một bản sao của $\omega^2$, và cứ thế, nối tiếp nhau. Kiểu của nó được gọi là $\omega^\omega$. Đó là số thứ tự nhỏ nhất nằm trên mọi $\omega^n$, như Chương 5 chỉ ra.

*Số thứ tự $\varepsilon_0$.* Chương 5 định nghĩa $\omega^\alpha$ với mỗi số thứ tự $\alpha$. Kiểu của $\omega$ bản sao của $\omega^\alpha$ xếp thành hàng là $\omega^{\alpha + 1}$, như trên, và một bước giới hạn xếp các khối nối tiếp nhau, như với $\omega^\omega$. Điều này cho các số thứ tự $\omega^{\omega^\omega}$, rồi $\omega^{\omega^{\omega^\omega}}$, và cứ thế. Số thứ tự nhỏ nhất nằm trên tất cả chúng được gọi là $\varepsilon_0$. Chương 5 chỉ ra rằng nó là số thứ tự $\varepsilon$ nhỏ nhất với $\omega^\varepsilon = \varepsilon$, và rằng nó đếm được. Vậy theo @thm:wo-countable-in-q, nó cũng là kiểu của một tập các số hữu tỉ. Đó là số thứ tự đứng sau định lý Goodstein trong Chương 5.

Mỗi tập trên là một tập các số hữu tỉ với một quy tắc đơn giản, và mỗi tập đều được sắp tốt. Các kiểu thứ tự tăng nhanh, nhưng tất cả đều đếm được, và tất cả đều nằm gọn trong $[0, 1)$.

## Số thứ tự không đếm được đầu tiên

Có phải mọi số thứ tự đều đếm được? Không. Một số thứ tự đếm được là kiểu của một thứ tự tốt trên một tập con của $\mathbb{N}$, và các thứ tự tốt trên các tập con của $\mathbb{N}$ tạo thành một tập $\mathcal{W}$, một tập con của $\mathcal{P}(\mathbb{N} \times \mathbb{N})$. Theo tiên đề thay thế, các kiểu thứ tự của các phần tử của $\mathcal{W}$ tạo thành một tập
$$ \omega_1 = \{\operatorname{type}(R) : R \in \mathcal{W}\} , $$
tập của mọi số thứ tự đếm được. Nó bắc cầu, vì một phần tử của một số thứ tự đếm được là một tập con của số đó và do đó đếm được. Theo @prop:wo-sup nó là một số thứ tự. Nếu $\omega_1$ đếm được thì $\omega_1 \in \omega_1$, điều này sai. Vậy $\omega_1$ là số thứ tự nhỏ nhất không đếm được: mỗi số thứ tự nhỏ hơn là một phần tử của nó, và do đó đếm được.

Lập luận này không dùng tiên đề chọn. Chương 6 thực hiện nó cho một tập bất kỳ thay cho $\mathbb{N}$, dưới dạng định lý Hartogs, và ở đó dùng số thứ tự $\omega_1$ làm bản số không đếm được đầu tiên.

::: pitfall
Số thứ tự $\omega_1$ không phải là kiểu của bất kỳ tập con nào của $\mathbb{Q}$ hay của $\mathbb{R}$, theo @exr:wo-real-countable. Vậy phương pháp của mục này, vẽ các số thứ tự thành các hàng điểm trong $[0, 1)$, dừng lại ở $\omega_1$. Một hình vẽ của $\omega_1$ dưới dạng một đường thẳng phải có một tập điểm không đếm được, trong đó mỗi điểm chỉ có đếm được điểm nằm bên trái nó.
:::

::: check chk:wo-countable
1. Hãy cho năm giá trị đầu $f(a_0), \dots, f(a_4)$ trong chứng minh của @thm:wo-countable-in-q với thứ tự $\mathbb{N}$ được liệt kê thành $3, 0, 1, 4, 2$.
2. Trong tập cho $\omega^2$, số hữu tỉ nào đại diện cho điểm $(2, 1)$?
3. $\omega + 5$ có phải là một phần tử của $\omega_1$ không? $\omega_1$ có phải là một phần tử của $\omega_1 + 1$ không?
:::
