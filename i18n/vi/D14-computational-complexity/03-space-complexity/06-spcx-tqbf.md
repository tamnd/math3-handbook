---
title: "Công thức có lượng từ"
source: content/D14-computational-complexity/03-space-complexity/06-spcx-tqbf.md
source_hash: "b3d3e61d"
translator: agent
reviewed_by: ""
---

SAT hỏi một công thức có *một* phép gán tốt nào đó hay không. Trong mục này, các lượng từ có thể thay đổi: với mỗi giá trị của $x$ có một giá trị của $y$, và cứ thế tiếp tục. Bài toán mới khó ít nhất bằng mỗi bài toán trong $\mathrm{PSPACE}$.

::: definition def:spcx-tqbf (Công thức Boole có lượng từ) {lean="none: Mathlib chưa có những công thức như vậy"}
Một [[quantified-boolean-formula|**công thức Boole có lượng từ**]] là một biểu thức $Q_1 x_1 \, Q_2 x_2 \dots Q_n x_n \; \varphi$. Ở đây $\varphi$ là một công thức mệnh đề có các biến nằm trong số $x_1, \dots, x_n$, và mỗi $Q_i$ là $\forall$ hoặc $\exists$. Các biến nhận các giá trị $0$ (sai) và $1$ (đúng). Vậy $\forall x \, \psi$ đúng nếu $\psi$ đúng với $x = 0$ và với $x = 1$, còn $\exists x \, \psi$ đúng nếu $\psi$ đúng với ít nhất một trong hai giá trị đó. Tập $\mathrm{TQBF}$ gồm mọi công thức Boole có lượng từ mà có giá trị đúng, được viết thành các từ.
:::

Thứ tự của các lượng từ là quan trọng. Công thức $\forall x \, \exists y \, (x \neq y)$ đúng: lấy $y = \neg x$. Công thức $\exists y \, \forall x \, (x \neq y)$ sai, vì một giá trị của $y$ không thể khác cả hai giá trị của $x$. Ở đây $x \neq y$ là cách viết gọn của $(x \vee y) \wedge (\neg x \vee \neg y)$.

SAT là trường hợp mà mọi lượng từ đều là $\exists$.

Một tập $B$ là *PSPACE-khó* nếu $A \le_p B$ với mỗi $A \in \mathrm{PSPACE}$. Tập này là *PSPACE-đầy đủ* nếu ngoài ra $B \in \mathrm{PSPACE}$. Nếu một tập PSPACE-đầy đủ thuộc $\mathrm{P}$ thì $\mathrm{P} = \mathrm{PSPACE}$, vì hợp thành của hai hàm tính được trong thời gian đa thức cũng tính được trong thời gian đa thức.

::: theorem thm:spcx-tqbf (TQBF là PSPACE-đầy đủ) {lean="none: Mathlib chưa có các lớp không gian"}
Tập $\mathrm{TQBF}$ là PSPACE-đầy đủ.
:::

## TQBF cần ít không gian

::: proof (của khẳng định $\mathrm{TQBF} \in \mathrm{PSPACE}$)
Đầu vào là $Q_1 x_1 \dots Q_n x_n \, \varphi$. Một máy có thể tính giá trị của công thức này từ trái sang phải bằng đệ quy. Với $Q_1 x_1$, máy thử $x_1 = 0$ và tính giá trị của phần còn lại, sau đó thử $x_1 = 1$ và tính lại giá trị của phần còn lại. Máy nối hai câu trả lời bằng “và” đối với $\forall$ và bằng “hoặc” đối với $\exists$. Khi cả $n$ biến đều đã có giá trị, máy tính giá trị của $\varphi$.

*Các băng.* Một băng chứa các giá trị hiện tại của $x_1, \dots, x_n$, một bit cho mỗi biến. Băng thứ hai chứa, với mỗi biến, câu trả lời cho $x_i = 0$, ngay khi câu trả lời này đã biết. Băng thứ ba có chỗ để tính giá trị của $\varphi$: một bản sao của $\varphi$ với các giá trị thay cho các biến, trong đó máy thay các công thức con bằng giá trị của chúng.

*Phép đếm.* Hai lần tính giá trị cho $x_i = 0$ và $x_i = 1$ dùng cùng những ô đó, lần này sau lần kia. Vậy không gian là $O(N)$ với một đầu vào có độ dài $N$. Máy đi qua $2^n$ phép gán, nên máy dừng.
:::

## Một công thức ngắn cho một tính toán dài

Đối với nửa còn lại, ta cần một công thức nói rằng “máy $M$ chấp nhận $x$”. Trong chứng minh của định lý Cook-Levin, công thức có các biến cho mỗi bước của máy. Nhưng một máy với không gian đa thức có thể thực hiện một số bước cỡ hàm mũ. Ta dùng lại ý tưởng về phòng ở giữa lối đi trong phần mở đầu của chương này. Nếu công thức có một bản sao mới cho mỗi nửa thì độ dài của công thức tăng gấp đôi ở mỗi mức. Vì vậy ta dùng một bản sao chung cho cả hai nửa (@fig:spcx-tqbf).

::: figure fig:spcx-tqbf {fig=d14-spcx-tqbf width=0.95}
Hai cách để nói rằng $D$ theo sau $C$ trong không quá $2^i$ bước. Bên trái, công thức có một bản sao của công thức cho $2^{i-1}$ với mỗi nửa, nên sau ba mức có tám bản sao. Bên phải, cặp $(U, W)$ có thể là nửa này hoặc nửa kia, và một bản sao nói về $(U, W)$.
:::

::: proof (của khẳng định rằng $\mathrm{TQBF}$ là PSPACE-khó)
Cho $M$ là một máy tất định quyết định $A$ trong không gian $p(n)$, với một đa thức $p$ thỏa mãn $p(n) \geq n + 2$. Ta có thể giả sử rằng trước khi chấp nhận, $M$ xóa các băng làm việc và đưa mọi đầu đọc trở về chỗ xuất phát. Vậy $M$ chỉ có đúng một cấu hình chấp nhận. Cho $x$ là một đầu vào có độ dài $n$. Ta dựng một công thức có độ dài đa thức, đúng khi và chỉ khi $M$ chấp nhận $x$.

*Cấu hình dưới dạng các bit.* Các đầu đọc của $M$ ở lại trên $O(p(n))$ ô của mỗi băng làm việc. Ta cho một cấu hình bằng các bit sau đây. Với mỗi trạng thái có bit “$M$ ở trạng thái này”. Với mỗi $i = 0, \dots, n + 1$ có bit “đầu đọc trên băng đầu vào ở ô $i$”. Với mỗi ô và mỗi ký hiệu có bit “ô này có ký hiệu này”, và với mỗi ô có bit “đầu đọc ở đây”. Tổng cộng có $m = O(p(n))$ bit. Ta viết $C$, $D$, $E, \dots$ cho các khối gồm $m$ biến, và viết $C = D$ cho công thức $\bigwedge_{l} (C_l \leftrightarrow D_l)$ có $O(m)$ ký hiệu.

*Một bước.* Ta cần một công thức $\operatorname{step}(C, D)$ như sau: nếu $C$ là một cấu hình trong lần chạy của $M$ trên $x$ thì $\operatorname{step}(C, D)$ đúng khi và chỉ khi $D = C$ hoặc $D$ là cấu hình tiếp theo. Lấy một trạng thái $q$ không dừng, một chữ cái $a_0$, và một ký hiệu $a_j$ cho mỗi băng làm việc $j$. Số các lựa chọn như vậy là một hằng số. Một công thức thứ nhất có $O(m)$ ký hiệu nói rằng $C$ có trạng thái $q$ và đầu đọc trên băng đầu vào ở một trong các vị trí $i$ với $x_i = a_0$. Công thức này cũng nói rằng với mỗi $j$, một ô của băng $j$ có đầu đọc và có ký hiệu $a_j$. Bảng của $M$ cho trạng thái tiếp theo, các ký hiệu mới và các di chuyển ứng với lựa chọn này. Vậy một công thức thứ hai có $O(m)$ ký hiệu nói rằng $D$ là kết quả. Công thức này có một số không đổi điều kiện cho mỗi ô: các bit của đầu đọc di chuyển nhiều nhất là một vị trí, ô có đầu đọc nhận ký hiệu mới, và mọi ô khác giữ nguyên ký hiệu của mình. Khi đó $\operatorname{step}(C, D)$ là tuyển của $C = D$ và của các hội của hai công thức này, lấy trên mọi lựa chọn. Công thức $\operatorname{step}(C, D)$ có $O(m)$ ký hiệu.

*Nhiều bước.* Đặt $\operatorname{reach}_0 = \operatorname{step}$, và với $i \geq 1$
$$ \operatorname{reach}_i(C, D) = \exists E \; \forall U \; \forall W \; \Bigl( \bigl( (U = C \wedge W = E) \vee (U = E \wedge W = D) \bigr) \to \operatorname{reach}_{i-1}(U, W) \Bigr) . $$ {#eq:spcx-reach}
Một lượng từ cho một khối thay cho $m$ lượng từ. Công thức bên trong phải đúng với các cặp $(C, E)$ và $(E, D)$, còn với mọi cặp $(U, W)$ khác, công thức không nói gì. Vậy công thức này nói rằng có một $E$ theo sau $C$ trong không quá $2^{i-1}$ bước, và $D$ theo sau $E$ trong không quá $2^{i-1}$ bước. Bằng quy nạp theo $i$: nếu $C$ là một cấu hình trong lần chạy của $M$ trên $x$ thì $\operatorname{reach}_i(C, D)$ đúng khi và chỉ khi $D$ là một cấu hình xuất hiện muộn hơn không quá $2^i$ bước trong lần chạy đó.

*Công thức cho $x$.* Gọi $C_0$ là các bit của cấu hình đầu trên $x$, và gọi $C_{\mathrm{acc}}$ là các bit của cấu hình chấp nhận. Đây là các hằng số. Ta đặt chúng vào công thức $\operatorname{reach}_m(C_0, C_{\mathrm{acc}})$ rồi loại bỏ chúng bằng những quy tắc như $(1 \leftrightarrow y) \equiv y$. Lần chạy của $M$ không bao giờ lặp lại một cấu hình, và các cấu hình khác nhau là các từ khác nhau gồm $m$ bit. Vậy lần chạy có ít hơn $2^m$ bước, và công thức đúng khi và chỉ khi $M$ chấp nhận $x$.

*Kích thước.* Theo @eq:spcx-reach, công thức $\operatorname{reach}_i$ có nhiều hơn $\operatorname{reach}_{i-1}$ một số lượng $O(m)$ ký hiệu. Vậy $\operatorname{reach}_m$ có $O(m) + m \cdot O(m) = O(m^2)$ ký hiệu. Mỗi mức cần những tên riêng cho các biến trong $E$, $U$ và $W$. Như vậy có $3m^2$ tên, mỗi tên có $O(\log m)$ chữ cái, và một từ có độ dài $O(m^2 \log m)$. Một máy viết từ này trong thời gian đa thức, lần lượt từng mức.

*Đưa mọi lượng từ lên trước.* Trong một công thức Boole có lượng từ, mọi lượng từ đứng ở bên trái. Trong $\operatorname{reach}_i$, các lượng từ của $\operatorname{reach}_{i-1}$ đứng ở vế phải của một phép kéo theo. Nếu biến $y$ không xuất hiện trong $\alpha$ thì $\alpha \to \exists y \, \beta$ tương đương với $\exists y \, (\alpha \to \beta)$, và điều tương tự đúng với $\forall$. Mọi tên đều khác nhau, nên ta có thể đưa tất cả các lượng từ lên trước, theo đúng thứ tự của chúng. Độ dài không thay đổi.
:::

## Một dạng chuẩn

Đối với các phép quy dẫn, các công thức có dạng đơn giản là thuận tiện.

::: corollary cor:spcx-tqbf-cnf (Các mệnh đề tuyển có ba literal) {lean="none: Mathlib chưa có các lớp không gian"}
Tập các công thức đúng có dạng
$$ \exists x_1 \, \forall x_2 \, \exists x_3 \dots \forall x_{n-1} \, \exists x_n \; \varphi , \qquad n \text{ lẻ} , $$
trong đó $\varphi$ là hội của các mệnh đề tuyển có một, hai hoặc ba literal, là PSPACE-đầy đủ.
:::

::: proof
Tập này thuộc $\mathrm{PSPACE}$ theo @thm:spcx-tqbf. Để chứng minh tính khó, cho $Q_1 x_1 \dots Q_k x_k \, \varphi$ là một công thức Boole có lượng từ bất kỳ. Phép biến đổi Tseitin (@prop:bool-tseitin) cho một hội $T(\varphi)$ của các mệnh đề tuyển có không quá ba literal, với các biến mới $y_1, \dots, y_r$. Mỗi phép gán thỏa mãn $\varphi$ mở rộng được thành một phép gán thỏa mãn $T(\varphi)$, và mỗi phép gán thỏa mãn $T(\varphi)$ cũng thỏa mãn $\varphi$. Vậy $\varphi$ tương đương với $\exists y_1 \dots \exists y_r \, T(\varphi)$, và ta đặt các lượng từ này sau $Q_k x_k$.

Nếu hai lượng từ đứng cạnh nhau trong dãy bằng nhau, ta đặt giữa chúng một lượng từ thuộc loại kia, với một biến mới không xuất hiện trong mệnh đề tuyển nào. Bằng cách tương tự, ta bảo đảm rằng lượng từ đầu tiên và lượng từ cuối cùng là $\exists$. Việc này không làm thay đổi giá trị, và độ dài của công thức chỉ tăng theo một thừa số hằng và theo độ dài của các tên.
:::

::: check chk:spcx-tqbf
1. Tìm giá trị của $\forall x \, \exists y \, \forall z \, \bigl( (x \vee y) \wedge (\neg y \vee z) \bigr)$ và của $\forall x \, \exists y \, \forall z \, \bigl( (x \vee y \vee z) \wedge (\neg x \vee \neg y \vee z) \bigr)$.
2. Trong @eq:spcx-reach, hãy thay $\forall U \, \forall W$ bằng $\exists U \, \exists W$. Bây giờ công thức nói gì?
3. Một máy dùng $m = 100$ bit cho một cấu hình. Công thức $\operatorname{reach}_m$ trong chứng minh có bao nhiêu lượng từ?
:::
