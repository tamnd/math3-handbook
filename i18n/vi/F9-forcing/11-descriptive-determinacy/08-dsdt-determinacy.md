---
title: "Tính xác định cho ta điều gì"
source: content/F9-forcing/11-descriptive-determinacy/08-dsdt-determinacy.md
source_hash: "53143d3e"
translator: agent
reviewed_by: ""
---

Vì sao một người nghiên cứu các tập số thực lại quan tâm đến trò chơi? Với nhiều tính chất của một tập $A$, có một trò chơi sao cho một chiến lược thắng *chính là* một chứng minh rằng $A$ có tính chất đó. Mục này trình bày hai trò chơi như vậy. Mục này dùng ZF với tiên đề chọn đếm được cho các tập số thực.

## Trò chơi cho các tập hoàn hảo

Cho $A \subseteq \mathcal{C}$. Trong *trò chơi tập hoàn hảo*, người chơi I viết một dãy bit hữu hạn $s_0$, dãy này có thể rỗng. Người chơi II viết một bit $b_0$. Sau đó I viết một dãy hữu hạn $s_1$, và II viết một bit $b_1$, và cứ thế tiếp tục. Kết quả là

$$ x = s_0{}^\frown b_0{}^\frown s_1{}^\frown b_1{}^\frown s_2{}^\frown \cdots \in \mathcal{C} , $$ {#eq:dsdt-perfect-play}

và I thắng nếu $x \in A$. Vậy II quyết định hết lần này đến lần khác đường đi rẽ về phía nào.

::: theorem thm:dsdt-perfect-set-game (Trò chơi tập hoàn hảo)
1. Người chơi I có chiến lược thắng khi và chỉ khi $A$ có một tập con hoàn hảo.
2. Người chơi II có chiến lược thắng khi và chỉ khi $A$ đếm được.
:::

::: proof
1. Cho $\tau$ là một chiến lược thắng của I. Với mỗi $z \in \mathcal{C}$, cho II đi theo các bit của $z$, và cho $f(z)$ là kết quả. Khi đó $f(z) \in A$. Nếu $z$ và $z'$ khác nhau lần đầu ở vị trí $n$, thì hai ván trùng nhau cho đến hết $s_n$ rồi khác nhau. Vậy $f$ là đơn ánh, và $f$ liên tục. Vậy $f(\mathcal{C})$ là một tập con hoàn hảo của $A$. Ngược lại, cho $P \subseteq A$ là tập hoàn hảo. Người chơi I giữ cho sau mỗi nước đi của mình, cả hai câu trả lời $0$ và $1$ đều dẫn đến một dãy hữu hạn $p$ với $[p] \cap P \ne \emptyset$. I làm được điều này: nếu $[p] \cap P \ne \emptyset$, thì tập này có hai điểm, và I viết tiếp cho đến vị trí đầu tiên mà hai điểm đó khác nhau. Cuối cùng $x$ là giới hạn của những điểm thuộc tập đóng $P$, nên $x \in P \subseteq A$.

2. Cho $A = \{a_0, a_1, \dots\}$. Trong nước đi $b_n$, người chơi II viết bit mà $a_n$ không có ở vị trí này. Vậy $x \ne a_n$ với mọi $n$. Ngược lại, cho $\rho$ là một chiến lược thắng của II. Ta xét các thế $p$ đi theo $\rho$ mà trong đó đến lượt I đi. Ta gọi $p$ là *tốt* đối với $x$ nếu các bit đã viết trong $p$ tạo thành một đoạn đầu của $x$. Thế rỗng tốt đối với mỗi $x$. Giả sử với mỗi thế tốt đối với $x$ có một thế dài hơn, mở rộng nó thêm một vòng và cũng tốt đối với $x$. Khi đó $x$ là kết quả của một ván đi theo $\rho$, nên $x \notin A$. Vậy với mỗi $x \in A$ có một $p$ tốt đối với $x$ sao cho không có mở rộng thêm một vòng nào của $p$ tốt đối với $x$.

   Một thế $p$ như vậy cho biết hoàn toàn $x$. Cho $n$ là số bit đã viết trong $p$. Với mỗi $i \ge 0$, người chơi I có thể viết $x_n, \dots, x_{n + i - 1}$. Câu trả lời $b$ của $\rho$ khác $x_{n + i}$, vì nếu không thì thế mới tốt đối với $x$. Vậy $x_{n + i} = 1 - b$. Như vậy ta tính được lần lượt $x_n, x_{n + 1}, \dots$ từ $p$ và $\rho$. Chỉ có đếm được thế $p$, nên $A$ đếm được.
:::

## Trò chơi của Banach và Mazur

Cho $A \subseteq \mathcal{N}$. Trong **trò chơi Banach-Mazur**, hai người chơi luân phiên viết các dãy số hữu hạn *khác rỗng* $s_0, s_1, s_2, \dots$. Người chơi I đi trước. Người chơi I thắng nếu $x = s_0{}^\frown s_1{}^\frown s_2{}^\frown \cdots$ thuộc $A$. Nói cách khác: hai người chơi chọn các tập mở cơ sở, mỗi tập nằm trong tập trước, và I muốn điểm chung thuộc $A$ (@fig:dsdt-banach-mazur).

::: figure fig:dsdt-banach-mazur {fig=f9-dsdt-banach-mazur width=0.95}
Trò chơi của Banach và Mazur trên một đường thẳng. Các khoảng co lại về một điểm. Trong mỗi nước đi của mình, II tránh một tập không đâu trù mật $F_n$ (các dấu chéo), nên điểm này nằm ngoài $\bigcup_n F_n$.
:::

::: example ex:dsdt-bm-strategy (Một chiến lược cho một tập gầy)
Cho $A$ là tập các $x \in \mathcal{N}$ mà trong đó $0$ chỉ xuất hiện hữu hạn lần. Khi đó $A = \bigcup_n F_n$, trong đó $F_n$ là tập đóng gồm các $x$ sao cho $x_i \ne 0$ với mọi $i \ge n$. Mỗi tập $F_n$ là không đâu trù mật, nên $A$ là gầy. Người chơi II luôn viết dãy $(0)$. Khi đó $x$ chứa vô hạn số $0$, nên II thắng.
:::

::: theorem thm:dsdt-banach-mazur (Banach và Mazur)
1. Người chơi II có chiến lược thắng khi và chỉ khi $A$ là gầy.
2. Người chơi I có chiến lược thắng khi và chỉ khi $[s] \setminus A$ là gầy với một dãy hữu hạn $s$ nào đó.
:::

::: proof
1. Cho $A \subseteq \bigcup_n F_n$ với các tập đóng không đâu trù mật $F_n$. Trong nước đi số $n$ của mình, người chơi II mở rộng thế $p$ thành một dãy dài hơn $p'$ với $[p'] \cap F_n = \emptyset$. Vậy $x \notin A$. Ngược lại, cho $\rho$ là một chiến lược thắng của II. Như trong chứng minh trước, với mỗi $x \in A$ có một thế $p$ tốt đối với $x$ mà không có mở rộng thêm một vòng nào của $p$ tốt đối với $x$. Cho $K_p$ là tập mọi $x$ có tính chất này đối với $p$. Vậy $A \subseteq \bigcup_p K_p$, và đây là một hợp đếm được. Ta chỉ ra rằng $K_p$ là không đâu trù mật. Cho $q$ là dãy đã viết trong $p$. Khi đó $K_p \subseteq [q]$. Cho $t$ là một mở rộng thực sự bất kỳ của $q$. Nếu I viết phần còn lại của $t$, thì $\rho$ trả lời bằng một $u$ nào đó. Thế mới tốt đối với mỗi $x \in [t^\frown u]$. Vậy $[t^\frown u] \cap K_p = \emptyset$. Vậy trong mỗi tập mở khác rỗng có một tập mở khác rỗng không giao với $K_p$.

2. Cho $\tau$ là một chiến lược thắng của I, và cho $s$ là nước đi đầu tiên của I. Từ lúc đó trở đi, II đi trước, còn I trả lời bằng $\tau$ và luôn nhận được một điểm của $A$. Vậy trong trò chơi bên trong $[s]$ mà II đi trước và muốn một điểm của $[s] \setminus A$, người chơi kia có chiến lược thắng. Theo phần 1, tập này là gầy. Ngược lại, cho $[s] \setminus A$ là gầy. Ta có thể lấy $s$ dài hơn, nên có thể giả sử $s \ne \emptyset$. Người chơi I viết $s$. Sau đó I tránh $[s] \setminus A$ bằng chiến lược của phần 1.
:::

Cả hai trò chơi đều là trò chơi trên $\omega$. Ta đánh số các dãy hữu hạn, và người chơi nêu số hiệu của dãy. Nếu II phải viết một bit, thì II nêu một số bất kỳ, và chỉ tính chẵn lẻ của số đó có vai trò. Vậy trò chơi tập hoàn hảo cho $A$ là một trò chơi $G(B)$, trong đó $B$ là nghịch ảnh của $A$ qua một ánh xạ liên tục. Điều tương tự đúng với trò chơi kia. Như vậy ta có một phương pháp:

::: corollary cor:dsdt-regularity-from-games (Từ tính xác định suy ra các tính chất chính quy)
Cho $\Gamma$ là một trong các lớp $\boldsymbol{\Sigma}^1_n$ hoặc $\boldsymbol{\Pi}^1_n$ với $n \ge 1$, hoặc là lớp mọi tập số thực. Nếu $G(B)$ là trò chơi xác định với mỗi $B \in \Gamma$, thì mỗi tập thuộc $\Gamma$ có tính chất tập hoàn hảo và tính chất Baire.
:::

::: proof
*Tập con hoàn hảo.* Với $A \subseteq \mathcal{C}$, đây là @thm:dsdt-perfect-set-game. Ta chuyển một tập $A \subseteq \mathcal{N}$ vào $\mathcal{C}$ bằng ánh xạ $e$ viết $x$ thành $x_0$ bit $1$, một bit $0$, $x_1$ bit $1$, một bit $0$, và cứ thế tiếp tục. Ánh xạ $e$ này là một phép đồng phôi từ $\mathcal{N}$ lên tập các dãy bit có vô hạn bit $0$. Theo @prop:dsdt-closure, tập $e(A)$ thuộc $\Gamma$. Một tập con hoàn hảo của $e(A)$ là compact, nên nghịch ảnh của nó qua $e$ là một tập con hoàn hảo của $A$.

*Tính chất Baire.* Cho $A \in \Gamma$, và cho $U$ là hợp của mọi $[s]$ mà $[s] \setminus A$ là gầy. Khi đó $U \setminus A$ là gầy, vì nó là một hợp đếm được. Ta chơi trò chơi Banach-Mazur cho $A \setminus U$. Nếu I có chiến lược thắng, thì $[s] \setminus (A \setminus U)$ sẽ là gầy với một $s$ nào đó. Khi đó $[s] \setminus A$ là gầy, nên $[s] \subseteq U$, và $[s] \setminus (A \setminus U) = [s]$ là gầy, và đây là điều sai. Vậy II có chiến lược thắng, và $A \setminus U$ là gầy. Vậy $A \mathbin{\triangle} U$ là gầy.
:::

::: definition def:dsdt-ad (Tiên đề xác định)
**Tiên đề xác định**, viết là $\mathsf{AD}$, nói rằng trò chơi $G(A)$ là trò chơi xác định với mỗi tập $A \subseteq \mathcal{N}$.
:::

::: theorem thm:dsdt-ad (Các hệ quả của tính xác định)
ZF cùng với $\mathsf{AD}$ chứng minh:

1. mỗi họ đếm được các tập số thực khác rỗng có một hàm chọn;
2. mỗi tập số thực có tính chất tập hoàn hảo và tính chất Baire;
3. mỗi tập $A \subseteq \mathcal{C}$ là đo được;
4. không có thứ tự tốt nào của tập mọi số thực, và do đó tiên đề chọn sai.
:::

::: proof
Phần 1 là @exr:dsdt-ad-choice. Vậy khi có $\mathsf{AD}$, ta có tiên đề chọn đếm được mà mục này dùng, và phần 2 là @cor:dsdt-regularity-from-games. Phần 3 là @exr:dsdt-covering-game: ở đó I cố gắng tạo ra một điểm của $A$, còn II phủ các điểm bằng những tập mở có độ đo nhỏ. Với phần 4, giả sử các số thực có một thứ tự tốt. Khi đó phép đệ quy trong chứng minh của @prop:dsdt-undetermined thực hiện được, vì các chiến lược được mã hóa bằng số thực và mỗi lần chọn có thể lấy ván nhỏ nhất. Vậy có một trò chơi không là trò chơi xác định. Lập luận trực tiếp là @exr:dsdt-ad-no-wellorder.
:::

Phần 2 có một hệ quả cho các bản số. Khi có $\mathsf{AD}$, không có đơn ánh nào từ $\omega_1$ vào các số thực: ảnh của nó sẽ không đếm được, nên ảnh này sẽ có một tập con hoàn hảo, và khi đó mọi số thực sẽ có một thứ tự tốt. Vậy $\omega_1$ và $2^\omega$ là hai bản số không đếm được mà không bản số nào nhỏ hơn hoặc bằng bản số kia.

Vậy $\mathsf{AD}$ có phải là một tiên đề tốt không? Nếu là một tiên đề cho mọi tập, thì cái giá của nó là tiên đề chọn, và đó là một giá cao. Vì vậy đề nghị của Mycielski và Steinhaus [@mycielskisteinhaus1962] ngày nay được dùng theo một cách khác. Ta giữ ZFC cho vũ trụ, và ta chỉ đòi hỏi tính xác định cho các tập số thực *định nghĩa được*. Với các tập xạ ảnh, ta hiểu tính xác định trong $\mathbf{V}$. Ta cũng hỏi liệu $\mathsf{AD}$ có đúng trong mô hình trong $\mathbf{L}(\mathbb{R})$ không (@def:cstr-relative). Mô hình này chứa mọi số thực và mọi tập mà ta có thể xây dựng từ chúng. Nếu $\mathsf{AD}$ đúng ở đó, thì mô hình này không chứa một thứ tự tốt nào của các số thực.

## Mô hình của Solovay

Ta có thể có các tính chất chính quy cho mọi tập số thực mà không cần trò chơi. Forcing cho ta một mô hình như vậy.

::: theorem thm:dsdt-solovay (Solovay)
Giả sử ZFC có một mô hình bắc cầu đếm được với một bản số không đạt tới được. Khi đó:

1. có một mô hình bắc cầu đếm được của ZFC mà trong đó mỗi tập số thực xạ ảnh là đo được, có tính chất Baire và có tính chất tập hoàn hảo;
2. có một mô hình bắc cầu đếm được của ZF với tiên đề chọn phụ thuộc mà trong đó *mỗi* tập số thực có ba tính chất này.
:::

Ta chỉ phát biểu định lý này [@solovay1970]. Mô hình thứ nhất là một mở rộng generic bằng một poset làm cho mọi số thứ tự nhỏ hơn bản số không đạt tới được trở thành đếm được, như trong Mục 7.7. Mô hình thứ hai là một mô hình trong của mô hình thứ nhất. Không thể bỏ bản số không đạt tới được: từ một mô hình của ZF và tiên đề chọn phụ thuộc mà trong đó mỗi tập số thực là đo được, ta nhận được một mô hình của ZFC với một bản số không đạt tới được. Nhưng với tính chất Baire thì không cần bản số lớn nào. Cả hai kết quả là của Saharon Shelah [@shelah1984].

::: check chk:dsdt-determinacy
1. Trong trò chơi tập hoàn hảo cho $A = \mathcal{C}$, hãy mô tả mọi chiến lược thắng của I.
2. Trong trò chơi Banach-Mazur, vì sao các dãy phải khác rỗng?
3. Cho $A$ là một tập mà trò chơi Banach-Mazur cho nó không là trò chơi xác định. Bạn biết gì về tính chất Baire của $A$?
4. $\mathsf{AD}$ có nói rằng $G_X(A)$ là trò chơi xác định với mỗi tập $X$ không? Hãy nêu một tập $X$ sao cho một trò chơi trên $X$ là một phát biểu về sự chọn.
:::
