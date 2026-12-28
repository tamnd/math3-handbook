---
title: "Mẹo của Friedman"
source: content/F13-proof-theory/07-dialectica/04-dial-friedman.md
source_hash: "238c1661"
translator: agent
reviewed_by: ""
---

Giả sử $\mathsf{PA}$ chứng minh $\exists y \, P(y)$. Theo @thm:dial-negative, $\mathsf{HA}$ chứng minh $\neg \neg \exists y \, P(y)$. Để bỏ được hai dấu phủ định, ta sẽ cần một quy tắc mà logic trực giác không có. Năm 1978, H. Friedman tìm ra một cách đi vòng qua chỗ này, và cách ấy chỉ cần một ý ngắn. Mệnh đề sai $\bot$ không có vai trò gì đặc biệt trong một chứng minh trực giác. Vì vậy ta có thể đặt một công thức bất kỳ khác vào chỗ của nó. Sao không đặt vào đó chính điều cần khẳng định?

## Một công thức ở chỗ của mệnh đề sai

::: definition def:dial-friedman-translation (Phép dịch Friedman) {lean="none: Mathlib không có số học trực giác"}
Cho $C$ là một công thức của $\mathsf{HA}$. Với mỗi công thức $A$, hãy chọn tên của các biến bị ràng buộc sao cho không biến nào của $C$ bị ràng buộc trong $A$. **Phép dịch Friedman** $A^C$ của $A$ có được từ $A$ khi ta thay mỗi đẳng thức $t = u$ bằng $(t = u) \vee C$ và mỗi $\bot$ bằng $C$.
:::

Vậy $(A \wedge B)^C$ là $A^C \wedge B^C$, và điều tương tự đúng với các phép nối khác và với các lượng từ. Nhưng $(\neg A)^C$ là $A^C \rightarrow C$. Điều kiện về các biến là cần thiết. Nếu $C$ là $\exists y \, P(x, y)$ thì $x$ tự do trong $C$. Khi đó một công thức $\forall x \, (x = x)$ phải trở thành $\forall z \, (z = z \vee C)$ chứ không phải $\forall x \, (x = x \vee C)$, vì trong công thức sau, lượng từ sẽ bắt lấy biến $x$ của $C$.

::: lemma lem:dial-friedman (Các chứng minh vẫn dùng được sau phép dịch) {lean="none: Mathlib không có số học trực giác"}

1. Ta có $C \vdash_{\mathsf{HA}} A^C$ với mỗi công thức $A$.
2. Nếu $\Gamma \vdash_{\mathsf{HA}} A$ thì $\Gamma^C \vdash_{\mathsf{HA}} A^C$.
3. Nếu $P$ không có lượng từ thì $\mathsf{HA} \vdash P^C \leftrightarrow (P \vee C)$.
:::

::: proof
*Phần 1.* Ta quy nạp theo $A$. Với các đẳng thức, hãy dùng quy tắc đưa vào $\vee$, còn với $\bot$ thì không phải làm gì. Từ $A^C$ và $B^C$, ta được $(A \wedge B)^C$. Từ một trong hai công thức ấy, ta được $(A \vee B)^C$. Từ $B^C$, ta được $(A \rightarrow B)^C$. Với các lượng từ, hãy dùng giả thiết quy nạp cho $A(x)$, trong đó $x$ không tự do trong $C$.

*Phần 2.* Ta quy nạp theo phép suy dẫn. Ta được phép đổi tên các biến thuộc về những lần áp dụng các quy tắc $\forall$I, $\exists$E và quy tắc quy nạp, sao cho các biến này không xuất hiện trong $C$. Khi đó các quy tắc cho $\wedge$, $\vee$, $\rightarrow$, $\forall$ và $\exists$ cùng với quy tắc quy nạp chuyển thành chính các quy tắc ấy. Với quy tắc cho $\bot$, ta có $C$ và cần $A^C$, và đây là phần 1. Tiên đề $s = s$ và các đẳng thức định nghĩa chuyển thành $(s = s) \vee C$ và các công thức tương tự, và chúng suy ra được nhờ quy tắc đưa vào $\vee$. Với quy tắc còn lại cho đẳng thức, ta có $(s = s') \vee C$ và $A^C(s)$. Trong trường hợp thứ nhất, $A^C(s')$ suy ra được nhờ chính quy tắc ấy, và trong trường hợp thứ hai thì nhờ phần 1. Tiên đề $S(s) = 0 \rightarrow \bot$ chuyển thành $(S(s) = 0) \vee C \rightarrow C$. Công thức này suy dẫn được, vì trường hợp thứ nhất không thể xảy ra. Tiên đề cuối cùng cũng tương tự.

*Phần 3.* Ta quy nạp theo $P$. Với các đẳng thức và $\bot$, khẳng định đúng, vì $\bot \vee C$ tương đương với $C$. Nếu khẳng định đúng với $P$ và $Q$ thì ta phải so sánh:
$$ \begin{aligned} (P \vee C) \wedge (Q \vee C) \ &\text{ với } \ (P \wedge Q) \vee C , \\ (P \vee C) \vee (Q \vee C) \ &\text{ với } \ (P \vee Q) \vee C , \\ (P \vee C) \rightarrow (Q \vee C) \ &\text{ với } \ (P \rightarrow Q) \vee C . \end{aligned} $$
Bằng cách phân biệt trường hợp, ta thấy hai công thức trong mỗi cặp của hai cặp đầu tương đương với nhau. Trong cặp thứ ba, vế phải kéo theo vế trái, cũng bằng cách phân biệt trường hợp. Với chiều ngược lại, hãy dùng $P \vee \neg P$ từ @lem:dial-decidable. Nếu có $P$ thì vế trái cho $Q \vee C$, và do đó cho $(P \rightarrow Q) \vee C$. Nếu có $\neg P$ thì có $P \rightarrow Q$.
:::

Chỉ bước cuối cùng cần đến việc $P$ quyết định được. Đây cũng là lý do khiến phương pháp này có giới hạn.

## Quy tắc Markov

::: theorem thm:dial-markov-rule (Quy tắc Markov) {lean="none: Mathlib không có số học trực giác"}
Cho $P(\vec{x}, y)$ là một công thức không có lượng từ. Nếu $\mathsf{HA} \vdash \neg \neg \exists y \, P(\vec{x}, y)$ thì $\mathsf{HA} \vdash \exists y \, P(\vec{x}, y)$.
:::

::: proof
Gọi $C$ là chính công thức $\exists y \, P(\vec{x}, y)$. Biến $y$ bị ràng buộc trong $C$, nên trước hết ta viết giả thiết với một biến bị ràng buộc $z$ không xuất hiện trong $C$, dưới dạng $\neg \neg \exists z \, P(\vec{x}, z)$. Theo phần 2 của @lem:dial-friedman, $\mathsf{HA}$ chứng minh bản dịch
$$ \bigl( (\exists z \, P(\vec{x}, z))^C \rightarrow C \bigr) \rightarrow C . $$
Ta chỉ ra tiền đề $(\exists z \, P(\vec{x}, z))^C \rightarrow C$. Công thức $(\exists z \, P)^C$ là $\exists z \, P^C$, và theo phần 3, nó tương đương với $\exists z \, (P \vee C)$. Ở đây $z$ không tự do trong $C$, nên $\exists z \, (P \vee C)$ tương đương với $\exists z \, P \vee C$. Công thức $\exists z \, P$ là $C$ với một tên khác cho biến bị ràng buộc, nên ta có $C \vee C$, và công thức này kéo theo $C$. Vậy tiền đề suy dẫn được, và từ đó suy ra $C$. Các biến $\vec{x}$ luôn tự do trong suốt chứng minh. Chúng là các tham số.
:::

::: theorem thm:dial-pi2-conservation (Cùng các câu $\Pi_2$) {lean="none: Mathlib không có số học trực giác"}
Cho $P(\vec{x}, y)$ là một công thức không có lượng từ. Khi đó $\mathsf{PA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$ khi và chỉ khi $\mathsf{HA} \vdash \forall \vec{x} \, \exists y \, P(\vec{x}, y)$.
:::

::: proof
Một chiều đúng vì $\mathsf{HA}$ là một phần của $\mathsf{PA}$. Với chiều kia, giả sử $\mathsf{PA} \vdash \exists y \, P(\vec{x}, y)$. Theo @thm:dial-negative, $\mathsf{HA}$ chứng minh $\neg \forall y \, \neg P^N$. Trong $\mathsf{HA}$, $P^N$ tương đương với $P$, vì cả hai là các công thức không có lượng từ và tương đương theo logic cổ điển (@lem:dial-decidable). Và $\neg \forall y \, \neg P$ kéo theo $\neg \neg \exists y \, P$: nếu $\neg \exists y \, P$ thì $\neg P$ với mỗi $y$. Vậy $\mathsf{HA} \vdash \neg \neg \exists y \, P(\vec{x}, y)$. Quy tắc Markov cho ta $\mathsf{HA} \vdash \exists y \, P(\vec{x}, y)$, và ta có thể đặt các lượng từ $\forall \vec{x}$ ở phía trước.
:::

Như vậy lời hứa của @sec:hilp-relative được thực hiện. Các câu “chương trình $e$ dừng với mỗi đầu vào” có dạng $\forall x \, \exists s \, \mathrm{Run}(\bar{e}, x, s)$. Với $\mathsf{HA}$, ta dùng cụm từ *toàn phần chứng minh được* theo cùng nghĩa ấy: có một chương trình $e$ nào đó tính hàm này, và $\mathsf{HA}$ chứng minh câu ấy cho $e$. Vậy $\mathsf{PA}$ và $\mathsf{HA}$ có cùng các hàm toàn phần chứng minh được (@def:ptot-provably-total), và mọi cận của Chương 5 đều đúng cho cả hai. Mọi bước đều biến đổi các phép suy dẫn bằng những thủ tục đệ quy nguyên thủy, nên $\mathsf{PRA}$ chứng minh định lý này.

Cùng với @cor:dial-church-rule, ta đã đạt được mục tiêu thứ nhất: từ một chứng minh cổ điển của $\forall x \, \exists y \, P(x, y)$ trong $\mathsf{PA}$, ta được một chương trình tìm $y$ từ $x$. Sau đây là mẹo này trong một chứng minh cụ thể (@fig:dial-friedman).

::: example ex:dial-divisor (Một chứng minh bằng phản chứng tìm ra một ước)
Với $n \ge 2$, gọi $P(d)$ là công thức “$d \ge 2$, $d$ là ước của $n$, và không có $e$ nào với $2 \le e < d$ là ước của $d$”. Vậy $\exists d \, P(d)$ nói rằng $n$ có một ước nguyên tố. Lượng từ theo $e$ bị chặn, nên ta được phép xem $P$ như một công thức không có lượng từ. Sau đây là một chứng minh bằng phản chứng.

*Giả sử không có $d$ nào thỏa mãn $P$. Ta chỉ ra bằng quy nạp theo $k$: không có $d$ nào với $2 \le d \le k$ là ước của $n$. Với $k = 0$, không có $d$ nào như vậy. Giả sử khẳng định đúng với $k$, và giả sử $d = k + 1 \ge 2$ là ước của $n$. Theo giả thiết, $P(d)$ sai, nên có một $e$ với $2 \le e < d$ là ước của $d$. Khi đó $e$ là ước của $n$ và $e \le k$. Điều này mâu thuẫn với khẳng định cho $k$. Vậy khẳng định đúng với mọi $k$, và cũng đúng với $k = n$. Nhưng $n$ là ước của $n$. Mâu thuẫn.*

Bây giờ hãy đặt $C = \exists d \, P(d)$ vào chỗ của $\bot$. Giả thiết “không có $d$ nào thỏa mãn $P$” trở thành “với mỗi $d$, nếu $P(d)$ thì $C$”. Đây là một định lý, hoàn toàn không phải là một giả thiết. Khẳng định cho $k$ trở thành “mỗi ước $d$ của $n$ với $2 \le d \le k$ đều dẫn đến $C$”. Hãy đọc lại bước quy nạp. Nếu $d = k + 1$ là ước của $n$ thì hoặc $P(d)$ đúng và $d$ là một nhân chứng cho $C$, hoặc có một $e$, và ta dùng khẳng định cho số nhỏ hơn $e$. Dòng cuối trở thành: $n$ là ước của $n$, nên ta có $C$.

Kết quả là một chương trình đệ quy. Bắt đầu với $d = n$. Nếu $d$ có một ước $e$ với $2 \le e < d$ thì đi đến $e$. Nếu không có ước nào như vậy thì $d$ là câu trả lời. Khi mỗi lần ta đều lấy $e$ lớn nhất như thế, lần chạy cho $n = 60$ là $60, 30, 15, 5$, và câu trả lời là 5.
:::

::: figure fig:dial-friedman {fig=f13-dial-friedman width=0.95}
Chứng minh của @ex:dial-divisor trước và sau phép dịch. Ở bên trái, chứng minh kết thúc bằng mệnh đề sai. Ở bên phải, khẳng định $C$ đứng ở mỗi chỗ mà trước đó là mệnh đề sai. Giả thiết ở trên cùng đã trở thành một định lý, và chuỗi các ước kết thúc bằng một nhân chứng.
:::

## Quy tắc và nguyên lý

@thm:dial-markov-rule là một mệnh đề về các chứng minh: nếu có một chứng minh không có giả thiết của $\neg \neg \exists y \, P$ thì cũng có một chứng minh như vậy của $\exists y \, P$. Ta cũng có thể muốn có một tiên đề.

::: definition def:dial-markov-principle (Nguyên lý Markov) {lean="none: Mathlib không có số học trực giác"}
**Nguyên lý Markov** là lược đồ tiên đề
$$ \forall \vec{x} \, \bigl( \neg \neg \exists y \, P(\vec{x}, y) \rightarrow \exists y \, P(\vec{x}, y) \bigr) , \qquad P \text{ không có lượng từ} . $$
:::

Với $P(e, x, y) = \mathrm{Run}(e, x, y)$, nguyên lý này nói rằng: một chương trình không thể chạy mãi mãi thì dừng. Trường phái của A. A. Markov ở Nga chấp nhận nguyên lý này. Nếu một phép tìm kiếm không thể thất bại thì hãy bắt đầu tìm, và bạn sẽ tìm thấy một thứ gì đó. Brouwer không chấp nhận nó, vì giả thiết không cho một cận nào cho thời gian.

Mọi công thức của lược đồ này đều là định lý của $\mathsf{PA}$, và chúng hiện thực hóa được. Một vật hiện thực hóa tìm lần lượt $y = 0, 1, 2, \dots$ và dừng ở số $y$ đầu tiên có $P$. Nhưng không phải tất cả các công thức này đều là định lý của $\mathsf{HA}$ (@exr:dial-markov-modified). Vậy $\mathsf{HA}$ đóng đối với quy tắc này nhưng không chứng minh nguyên lý này. Đây không phải là một mâu thuẫn. Quy tắc bắt đầu với một chứng minh của $\neg \neg \exists y \, P$ và dựng từ đó một chứng minh mới. Nguyên lý khẳng định phép kéo theo với mỗi $\vec{x}$, kể cả khi ta không có chứng minh nào của tiền đề.

::: pitfall pit:dial-three-quantifiers (Thêm một lượng từ thì không còn nhân chứng)
Định lý dừng lại ở $\forall \exists$. Công thức $\exists s \, \forall t \, \bigl( \mathrm{Run}(e, e, t) \rightarrow \mathrm{Run}(e, e, s) \bigr)$ là một định lý của $\mathsf{PA}$ với mỗi $e$: nếu $e$ dừng trên $e$ thì lấy đúng số $s$ cần có, còn nếu không thì lấy một $s$ tùy ý. Nhưng $\mathsf{HA}$ không chứng minh $\forall e \, \exists s \, \forall t \, (\cdots)$, vì một hàm tính được biến $e$ thành $s$ như vậy sẽ quyết định bài toán dừng. Trong chứng minh ở trên, công thức đứng sau $\exists$ phải quyết định được, còn $\forall t \, (\cdots)$ thì không. @exr:dial-friedman-limit tìm ra chính xác bước không còn dùng được.
:::

::: check chk:dial-friedman

1. Viết đầy đủ $(\neg \neg (x = 0))^C$ và rút gọn nó nhờ phần 3 của @lem:dial-friedman.
2. Chạy chương trình của @ex:dial-divisor với $n = 84$, mỗi lần lấy ước lớn nhất.
3. Chứng minh của @thm:dial-markov-rule dùng việc $z$ không tự do trong $C$ ở chỗ nào?
:::
