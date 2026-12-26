---
title: "Một thứ tự tốt của mọi tập"
source: content/F9-forcing/03-choice-gch-in-l/02-gchl-order.md
source_hash: "ac55a020"
translator: agent
reviewed_by: ""
---

Một thư viện xếp mỗi cuốn sách mới lên giá khi sách về. Nếu hai cuốn về cùng một ngày thì chúng được xếp theo độ dài của nhan đề, rồi theo các chữ cái. Sau một thời gian, thư viện có một danh sách gồm mọi cuốn sách của mình, và không ai phải chọn gì cả. Có thể xếp các tập của các tầng của $\mathbf{L}$ vào một danh sách theo cùng cách đó. Ngày là tầng. Nhan đề là một công thức cùng với các tham số của nó.

Mục này làm việc trong ZF. Ta không dùng tiên đề chọn, và ở cuối mục ta chứng minh tiên đề này từ $\mathbf{V} = \mathbf{L}$.

## Tên cho các tập mới

Theo @def:cstr-def, mỗi phần tử của $L_{\alpha + 1}$ có dạng
$$ D(L_\alpha, \varphi, a) = \{b \in L_\alpha : (L_\alpha, \in) \models \varphi[a[0 \mapsto b]]\} , $$
trong đó $\varphi$ là mã của một công thức và $a$ là một phép gán cho các biến tự do khác của công thức đó. Ta có thể chỉ dùng các phép gán có một dạng chuẩn. Cho $\alpha \ge 1$, khi đó $L_\alpha$ khác rỗng. Nếu các biến của $\varphi$ nằm trong số $x_0, \dots, x_n$ thì ta cho mỗi biến trong $x_1, \dots, x_n$ chưa có giá trị nhận giá trị $\emptyset$. Việc này không làm tập $D$ thay đổi. Khi đó $a$ trở thành một dãy hữu hạn $(a_1, \dots, a_n)$ các phần tử của $L_\alpha$, với $a_i$ là giá trị của $x_i$. Với $\alpha = 0$, dãy rỗng là đủ.

Một tập có nhiều tên như vậy. Ta cần một thứ tự của các tên để có thể lấy tên nhỏ nhất.

*Các mã.* Mọi mã đều thuộc $V_\omega$. Song ánh Ackermann cho mỗi $x \in V_\omega$ ứng với một số tự nhiên $\#x = \sum_{y \in x} 2^{\#y}$ (@thm:zfc-ackermann). Ta sắp thứ tự các mã theo các số này.

*Các tham số.* Cho $<$ là một thứ tự tốt của một tập $A$. Ta sắp thứ tự các dãy hữu hạn các phần tử của $A$. Dãy ngắn hơn đứng trước dãy dài hơn. Với hai dãy khác nhau có cùng độ dài, ta xét vị trí đầu tiên mà chúng khác nhau, và dãy có thành phần nhỏ hơn đứng trước. Đây là một thứ tự tốt. Thật vậy, một tập khác rỗng các dãy có một độ dài nhỏ nhất. Trong số các dãy có độ dài này, lấy những dãy có thành phần thứ nhất nhỏ nhất, trong số đó lấy những dãy có thành phần thứ hai nhỏ nhất, và cứ thế tiếp tục. Sau hữu hạn bước chỉ còn lại một dãy.

::: definition def:gchl-order (Thứ tự tốt chính tắc của L)
Ta định nghĩa bằng đệ quy một thứ tự $<_\alpha$ của tập $L_\alpha$. Cho $<_0$ là thứ tự rỗng.

*Bước kế tiếp.* Cho trước $<_\alpha$. Với mỗi $x \in L_{\alpha + 1} \setminus L_\alpha$, cho $\varphi_x$ là mã $\varphi$ đầu tiên sao cho $x = D(L_\alpha, \varphi, a)$ với một dãy hữu hạn $a$ nào đó. Cho $a_x$ là dãy đầu tiên như vậy ứng với $\varphi = \varphi_x$, theo thứ tự các dãy mà $<_\alpha$ cho. Với $x, y \in L_{\alpha + 1}$, đặt $x <_{\alpha + 1} y$ nếu một trong các trường hợp sau xảy ra:

1. ta có $x, y \in L_\alpha$ và $x <_\alpha y$;
2. ta có $x \in L_\alpha$ và $y \notin L_\alpha$;
3. ta có $x, y \notin L_\alpha$, và $\varphi_x$ đứng trước $\varphi_y$;
4. ta có $x, y \notin L_\alpha$ và $\varphi_x = \varphi_y$, và $a_x$ đứng trước $a_y$.

*Bước giới hạn.* Với một số thứ tự giới hạn $\lambda$, cho $<_\lambda$ là hợp của các thứ tự $<_\alpha$ với $\alpha < \lambda$.

**Thứ tự tốt chính tắc của L** là quan hệ $x <_{\mathbf{L}} y$ trên $\mathbf{L}$ có nghĩa là: có một $\alpha$ với $x <_\alpha y$.
:::

Nói gọn: *trước hết là tầng, rồi đến công thức, rồi đến các tham số*. @fig:gchl-order cho thấy ba phép so sánh này.

::: figure fig:gchl-order {fig=f9-gchl-order width=0.95}
Cách so sánh hai tập khác nhau $x$ và $y$. Nếu chúng mới ở hai tầng khác nhau thì tầng sớm hơn thắng. Nếu chúng mới ở cùng một tầng, ta so sánh công thức đầu tiên định nghĩa $x$ với công thức đầu tiên định nghĩa $y$. Nếu công thức giống nhau thì các tham số đầu tiên quyết định. Các tham số là phần tử của tầng bên dưới, và thứ tự của tầng đó đã biết.
:::

Thứ tự này phụ thuộc vào cách ta viết các công thức thành các tập. Một cách mã hóa khác cho một thứ tự khác. Mọi điều sau đây đều đúng với mỗi cách mã hóa cố định, và ta giữ cách mã hóa của @sec:absm-recursion.

::: proposition prop:gchl-order-basic (Đây là một thứ tự tốt)
Lý thuyết ZF chứng minh:

1. với mỗi $\alpha$, quan hệ $<_\alpha$ là một thứ tự tốt của $L_\alpha$;
2. với $\beta \le \alpha$, thứ tự $<_\alpha$ trùng với $<_\beta$ trên $L_\beta$, và $L_\beta$ là một đoạn đầu của $L_\alpha$;
3. quan hệ $<_{\mathbf{L}}$ là một thứ tự tốt của lớp $\mathbf{L}$, mỗi tầng là một đoạn đầu, và với mỗi $x \in \mathbf{L}$, lớp $\{z : z <_{\mathbf{L}} x\}$ là một tập.
:::

::: proof
Ta chứng minh cùng lúc phần 1 và phần 2 bằng quy nạp theo $\alpha$. Với $\alpha = 0$, không có gì phải làm.

*Bước kế tiếp.* Giả sử các khẳng định đúng với $\alpha$. Cặp $(\varphi_x, a_x)$ xác định $x$, vì $x = D(L_\alpha, \varphi_x, a_x)$. Vậy $x \mapsto (\varphi_x, a_x)$ là một đơn ánh từ $L_{\alpha + 1} \setminus L_\alpha$ vào tập các cặp gồm một mã và một dãy hữu hạn. Trường hợp 3 và 4 cho thứ tự từ điển của các cặp, và đây là một thứ tự tốt. Vậy các phần tử mới được sắp thứ tự tốt. Theo trường hợp 1 và 2, các phần tử cũ đứng trước chúng, theo thứ tự $<_\alpha$. Vậy $<_{\alpha + 1}$ gồm một thứ tự tốt và một thứ tự tốt khác tiếp theo sau. Đây là một thứ tự tốt, và $L_\alpha$ là một đoạn đầu của nó. Với $\beta < \alpha$, tập $L_\beta$ là một đoạn đầu của $L_\alpha$, nên cũng là một đoạn đầu của $L_{\alpha + 1}$.

*Bước giới hạn.* Cho $\lambda$ là một số thứ tự giới hạn. Theo phần 2 cho các số thứ tự nhỏ hơn $\lambda$, trong các thứ tự $<_\alpha$ với $\alpha < \lambda$, thứ tự sau luôn mở rộng thứ tự trước. Vậy hợp của chúng là một thứ tự tuyến tính của $L_\lambda$, và mỗi $L_\alpha$ với $\alpha < \lambda$ là một đoạn đầu. Cho $S \subseteq L_\lambda$ khác rỗng. Khi đó $S \cap L_\alpha$ khác rỗng với một $\alpha < \lambda$ nào đó. Phần tử nhỏ nhất của $S \cap L_\alpha$ theo $<_\alpha$ là phần tử nhỏ nhất của $S$, vì mọi phần tử của $S$ nằm ngoài $L_\alpha$ đứng sau các phần tử nằm trong $L_\alpha$.

*Phần 3.* Lập luận của bước giới hạn cũng dùng được cho hợp trên mọi số thứ tự. Nếu $x \in L_\alpha$ thì mọi $z <_{\mathbf{L}} x$ đều thuộc $L_\alpha$, nên chúng tạo thành một tập theo tiên đề tách.
:::

::: example ex:gchl-two-reals (Hai số thực, hai công thức)
Cho $E$ là tập các số chẵn. Ta gọi một tập $s \subseteq n + 1$ là một *thang* cho $n$ nếu $0 \in s$, $n \in s$, và với mỗi $k < n$, đúng một trong hai số $k$ và $k + 1$ thuộc $s$. Trên $L_\omega$, tập $E$ được định nghĩa bằng công thức này: “$x_0$ là một số tự nhiên, và có một thang cho $x_0$”. Công thức không cần tham số nào, và $E \in L_{\omega + 1}$. Tập $E$ không thuộc $L_\omega$, vì nó vô hạn. Vậy bậc xây dựng của $E$ là $\omega$.

Số thực thứ hai là $\mathrm{Tr}$. Công thức của nó nói về $L_{\omega + 1}$ (@prop:cstr-arithmetical). Công thức nói rằng $x_0$ là mã của một câu của số học, và có một tập $S$ gồm các cặp một mã và một phép gán sao cho $S$ chứa $(x_0, \emptyset)$. Tập $S$ này phải tuân theo các quy tắc chân lý với các công thức con của $x_0$. Bậc xây dựng của $\mathrm{Tr}$ là $\omega + 1$. Vậy $E <_{\mathbf{L}} \mathrm{Tr}$, và ta không phải xem đến các công thức.

Bây giờ ta so sánh $E$ với tập $O$ các số lẻ. Cả hai đều mới trong $L_{\omega + 1}$. Công thức cho $E$ ở trên là *một* công thức nào đó cho $E$, còn định nghĩa đòi hỏi công thức *đầu tiên*. Công thức ở trên chỉ là một cận trên của $\varphi_E$. Để biết $E$ hay $O$ đứng trước, ta sẽ phải thử mọi mã nhỏ hơn hai cận này. Thứ tự hoàn toàn cố định, và trong hầu hết các trường hợp không ai biết câu trả lời.
:::

Ở các tầng hữu hạn nhỏ, ta tìm được các công thức đầu tiên. @exr:gchl-order-v3 làm điều này cho $V_3$, và trong Mục 3.9 một chương trình sắp thứ tự 65536 tập, với một danh sách công thức ngắn hơn.

## Thứ tự bên trong một tầng

Trong các chứng minh dưới đây, ta làm việc bên trong một tập $L_\delta$ và nói về $<_{\mathbf{L}}$ trong tập đó. Điều này được phép nếu $L_\delta$ thỏa đủ tiên đề để thực hiện phép đệ quy của @def:gchl-order.

::: proposition prop:gchl-order-absolute (Thứ tự này tuyệt đối)
Có một công thức $\vartheta(x, y)$ của lý thuyết tập hợp không có tham số và một danh sách hữu hạn các tiên đề của ZF, trừ tiên đề tập lũy thừa, sao cho điều sau đây đúng. Nếu $M$ là một lớp bắc cầu mà trong đó các tiên đề này đúng, thì với mỗi số thứ tự $\alpha \in M$, tập $<_\alpha$ thuộc $M$, và với mọi $x, y \in M$
$$ \vartheta^M(x, y) \quad \text{khi và chỉ khi} \quad x <_\alpha y \ \text{ với một số thứ tự } \alpha \in M . $$ {#eq:gchl-theta}
:::

::: proof
Cho $\vartheta(x, y)$ là công thức “có một số thứ tự $\alpha$ với $x <_\alpha y$”, trong đó $<_\alpha$ được viết đầy đủ bằng phép đệ quy của nó.

Ta kiểm tra rằng bước của phép đệ quy là tuyệt đối. Từ $\alpha$ và $<_\alpha$, bước này tạo ra $<_{\alpha + 1}$. Nó dùng tập $L_\alpha$ (@prop:cstr-l-absolute), tập các mã, quan hệ thỏa mãn trong một tập, và các số $\#x$ với $x \in V_\omega$ (tất cả đều tuyệt đối theo @prop:absm-recursive-notions). Nó dùng tập các dãy hữu hạn các phần tử của $L_\alpha$, tức là hợp của các tập $L_\alpha^n$. Các tập này được cho bằng một phép đệ quy theo $n$, nên tập các dãy hữu hạn cũng tuyệt đối. “Mã đầu tiên” và “dãy đầu tiên” được định nghĩa bằng các lượng từ chạy trên các tập này. Tại một số thứ tự giới hạn, bước này lấy một hợp. Không chỗ nào ở đây cần tiên đề tập lũy thừa: $<_{\alpha + 1}$ là một tập con của $L_{\alpha + 1} \times L_{\alpha + 1}$ và có được nhờ tiên đề tách.

Vậy theo @thm:absm-recursion, hàm $\alpha \mapsto {<_\alpha}$ là tuyệt đối với mỗi lớp bắc cầu mà trong đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng, và các giá trị của hàm này với $\alpha \in M$ thuộc $M$. Như trong @rem:absm-finite-list, chứng minh chỉ dùng hữu hạn tiên đề.
:::

*Thứ tự này và câu $\sigma$.* Câu $\sigma$ của @eq:cstr-sigma là hội của một danh sách hữu hạn $\Lambda_\sigma$ các tiên đề và của $\mathbf{V} = \mathbf{L}$. Trong Mục 2.6, ta đã đưa vào danh sách này các tiên đề mà @prop:gchl-order-absolute cần. Ta làm được như vậy, vì phép đệ quy cho thứ tự này không dùng tiên đề tập lũy thừa. Vậy mệnh đề đúng với mỗi tập bắc cầu $M$ mà trong đó $\sigma$ đúng.

Giả sử $\sigma$ đúng trong $L_\delta$. Khi đó $\delta$ là một số thứ tự giới hạn, và theo @eq:gchl-theta, công thức $\vartheta$ định nghĩa thứ tự $<_\delta$ trong $(L_\delta, \in)$, không có tham số. Đây là điều ta muốn nói khi viết rằng *thứ tự này định nghĩa được trên $L_\delta$*. Công thức là như nhau với mọi $\delta$ như vậy. Ta không cần biết công thức có bao nhiêu lượng từ. Theo @prop:cstr-l-kappa, có những $\delta$ như vậy phía trên mỗi số thứ tự, và mỗi bản số chính quy không đếm được là một trong số đó.

## Tiên đề chọn trong L

::: theorem thm:gchl-choice (Gödel: tiên đề chọn đúng trong L)
Lý thuyết ZF chứng minh:

1. công thức $\vartheta(x, y)$ định nghĩa một thứ tự tốt $<_{\mathbf{L}}$ của lớp $\mathbf{L}$, và mọi đoạn đầu thực sự của nó là các tập;
2. nếu $\mathbf{V} = \mathbf{L}$ thì có một quan hệ không có tham số sắp thứ tự tốt cả vũ trụ, và tiên đề chọn đúng.
:::

::: proof
Phần 1 là @prop:gchl-order-basic. Giả sử $\mathbf{V} = \mathbf{L}$. Khi đó $<_{\mathbf{L}}$ là một thứ tự tốt của mọi tập. Cho $F$ là một tập các tập khác rỗng. Với $u \in F$, cho $f(u)$ là phần tử nhỏ nhất của $u$ theo $<_{\mathbf{L}}$. Hàm $f$ là một tập theo tiên đề thay thế, và $f(u) \in u$ với mỗi $u \in F$. Đây là một hàm chọn, nên [[axiom-of-choice|tiên đề chọn]] đúng.
:::

@cor:cstr-v-equals-l đã cho tiên đề chọn, với một thứ tự tốt cho mỗi tập và không có liên hệ gì giữa các thứ tự đó. Định lý này nói nhiều hơn. Cùng một công thức chọn từ *mọi* tập cùng một lúc. Nếu một chứng minh với giả thiết $\mathbf{V} = \mathbf{L}$ viết “chọn một tập có tính chất này”, ta luôn có thể trả lời: lấy tập đầu tiên. Ta dùng điều này trong @sec:gchl-diamond, khi lựa chọn đầu tiên ở một tầng nhỏ phải trùng với lựa chọn đầu tiên trong thế giới lớn.

::: example ex:gchl-choices (Những lựa chọn không ai phải thực hiện)
Giả sử $\mathbf{V} = \mathbf{L}$. Phần tử đầu tiên $f(u)$ của mỗi tập khác rỗng $u$ các số thực cho một hàm trên mọi tập con khác rỗng của $\mathcal{P}(\omega)$, và hàm này có một định nghĩa. Trong ZFC, ta biết rằng có một hàm như vậy, nhưng không viết ra được hàm nào.

Các số thực có một thứ tự tốt với một định nghĩa: thu hẹp của $<_{\mathbf{L}}$. Ta có thể lấy cơ sở đầu tiên của $\mathbb{R}$ xem như không gian vectơ trên $\mathbb{Q}$, siêu lọc không chính đầu tiên trên $\omega$, và với mỗi số thứ tự đếm được $\alpha \geq \omega$, song ánh đầu tiên từ $\omega$ lên $\alpha$. Mỗi đối tượng này bây giờ là một tập hoàn toàn xác định.
:::

Nếu $\mathbf{V} \ne \mathbf{L}$ thì $<_{\mathbf{L}}$ chỉ sắp thứ tự một phần của vũ trụ. Nói chung, không có công thức không tham số nào cho một thứ tự tốt của mọi tập. Vũ trụ có một thứ tự tốt cho bởi một công thức với một tham số là số thứ tự, chỉ khi mỗi tập đều định nghĩa được từ số thứ tự (@sec:cstr-hod).

::: pitfall
Câu “có một thứ tự tốt định nghĩa được của các số thực” không phải là một định lý của ZFC, nếu ZFC phi mâu thuẫn. Câu này đúng với giả thiết $\mathbf{V} = \mathbf{L}$. Lý thuyết ZFC chứng minh rằng có một thứ tự tốt. Phương pháp forcing, từ Chương 4 trở đi, cho các mô hình của ZFC mà trong đó không có công thức không tham số nào định nghĩa một thứ tự tốt như vậy.
:::

::: check chk:gchl-order
1. Tập nào là phần tử đầu tiên của $\mathbf{L}$ theo thứ tự $<_{\mathbf{L}}$? Tập nào là phần tử thứ hai, và tập nào là phần tử thứ ba?
2. @def:gchl-order dùng việc đã biết $<_\alpha$ ở chỗ nào?
3. Cho $x$ là một tập mới trong $L_{\alpha + 1}$. Tập $\{z : z <_{\mathbf{L}} x\}$ có luôn là một phần tử của $L_{\alpha + 1}$ không? Nó có là một tập con không?
4. Công thức ngắn hơn có luôn đứng trước theo thứ tự của các mã không? Các chứng minh cần điều gì?
:::
