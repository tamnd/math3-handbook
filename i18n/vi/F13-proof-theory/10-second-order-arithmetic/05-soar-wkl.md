---
title: "Cây gồm các số 0 và 1"
source: content/F13-proof-theory/10-second-order-arithmetic/05-soar-wkl.md
source_hash: "a4a362ab"
translator: agent
reviewed_by: ""
---

Giữa các tập tính được và bước nhảy còn có chỗ trống. Một tiên đề nằm trong chỗ trống này là bổ đề König cho các cây 0-1. Chứng minh trong F2 hỏi ở mỗi nút xem phía nào có vô hạn nút ở trên nó, và không chương trình nào trả lời được câu hỏi này. Nhưng có nhất thiết phải như vậy không? Một chứng minh khác có thể cho ta một đường đi mà một chương trình tính được không?

Không chứng minh nào làm được điều đó. Có một cây vô hạn mà một chương trình quyết định được, nhưng cây ấy không có đường đi nào tính được. Bây giờ ta dựng cây này.

## Một cây không có đường đi tính được

Hãy nghĩ đến một bài kiểm tra có vô hạn câu hỏi, mỗi câu trả lời là 0 hoặc 1. Câu hỏi $e$ thuộc về chương trình $P_e$. Nếu $P_e$ dừng trên $e$ với đầu ra 0 thì chỉ câu trả lời 1 là đúng. Nếu nó dừng với đầu ra 1 thì chỉ 0 là đúng. Trong mọi trường hợp còn lại, cả hai câu trả lời đều đúng. Vậy một danh sách trả lời hoàn hảo khác với hàm của mỗi chương trình có các giá trị 0 và 1. Do đó không chương trình nào viết ra được một danh sách hoàn hảo. Nhưng một chương trình có thể kiểm tra xem các câu trả lời đầu tiên có đúng hay không, *trong chừng mực những gì lúc này đã thấy được*.

::: theorem thm:soar-kleene-tree (Cây Kleene) {lean="none: dự kiến làm trong mô đun Lean của chương này, và chưa được làm"}
Có một cây vô hạn tính được gồm các dãy hữu hạn các số 0 và 1 mà không có đường đi nào tính được.
:::

::: proof
Đây là một mệnh đề về $\mathbb{N}$, và ta lập luận ở bên ngoài các lý thuyết. Nhắc lại từ F5 các tập
$$ A = \{ e : P_e \text{ dừng trên } e \text{ với đầu ra } 0 \} , \qquad B = \{ e : P_e \text{ dừng trên } e \text{ với đầu ra } 1 \} . $$
Gọi $A_s$ và $B_s$ là tập các $e$ mà điều ấy xảy ra trong vòng $s$ bước. Cho $T$ là tập mọi dãy $\sigma$ gồm các số 0 và 1 sao cho, với $n$ là độ dài của $\sigma$ và với mọi $e < n$,
$$ e \in A_n \rightarrow \sigma(e) = 1 \qquad \text{và} \qquad e \in B_n \rightarrow \sigma(e) = 0 . $$ {#eq:soar-kleene-tree}

1. *Tập $T$ là một cây, và có một chương trình quyết định nó.* Chương trình ấy cho $n$ chương trình chạy $n$ bước. Nếu $\sigma \in T$ có độ dài $n$ và $\rho$ là đoạn đầu có độ dài $m$ của nó thì $A_m \subseteq A_n$ và $B_m \subseteq B_n$. Vậy $\rho$ có ít điều kiện hơn $\sigma$, và $\rho \in T$.
2. *Cây $T$ vô hạn.* Các tập $A$ và $B$ không có phần tử chung. Với mỗi $n$, dãy với $\sigma(e) = 1$ khi $e \in A$ và $\sigma(e) = 0$ đối với mọi $e < n$ còn lại là một nút.
3. *Không đường đi nào tính được.* Cho $P$ là một đường đi, và đặt $C = \{ e : P(e) = 1 \}$. Nếu $e \in A$ thì $e \in A_n$ với một $n > e$ nào đó, và do đó $P(e) = 1$. Nếu $e \in B$ thì $P(e) = 0$ theo cùng cách ấy. Vậy $A \subseteq C$, và $C$ không có phần tử nào của $B$. Theo @thm:cenum-inseparable, không tập quyết định được nào có tính chất này. Vậy $P$ không tính được.
:::

::: example ex:soar-level-five (Tám nút trên mức 5)
Lấy các chương trình của @ex:soar-eight-programs. Chương trình 2 dừng sau 2 bước với đầu ra 0, và chương trình 0 dừng sau 3 bước với đầu ra 1. Vậy trên mức 5, tức là khi $n = 5$, chữ số ở vị trí 0 phải là 0 và chữ số ở vị trí 2 phải là 1. Các chương trình 1, 3 và 4 chưa dừng trong vòng 5 bước, và các chữ số của chúng được tự do. Điều này cho ta tám nút:

$$ 00100 , \quad 00101 , \quad 00110 , \quad 00111 , \quad 01100 , \quad 01101 , \quad 01110 , \quad 01111 . $$

Những nút nào trong số đó nằm trên một đường đi? Sau 7 bước, chương trình 3 dừng với đầu ra 0, và do đó chữ số ở vị trí 3 phải là 1. Bốn nút với $\sigma(3) = 0$ có con trên mức 6 và không có gì trên mức 7. Chúng là các ngõ cụt. Nhưng trên mức 5 không có gì cho thấy điều ấy, và mức 6 cũng không cho thấy. Chương trình 5 dừng với đầu ra 4. Nó không đặt điều kiện nào lên chữ số của nó.

Bốn nút còn lại nằm trên các đường đi, nếu không chương trình nào sau chương trình số 7 dừng với đầu ra 0 hoặc 1. Các mức từ 0 đến 8 có 1, 2, 4, 2, 4, 8, 16, 16 và 32 nút. Từ một mức đến mức kế tiếp, số nút tăng gấp đôi, trừ khi có một chương trình với đầu ra 0 hoặc 1 vừa dừng và cố định một chữ số. Điều này xảy ra ở mức 3 đối với các chương trình 0 và 2, và ở mức 7 đối với chương trình 3 (@fig:soar-kleene-tree).
:::

::: figure fig:soar-kleene-tree {fig=f13-soar-kleene-tree width=1.0}
Cây của tám chương trình cho đến mức 7. Trên đường đến mức 3, hai chương trình dừng, và hai trong bốn nút của mức 2 mất hết các con. Trên mức 7, chữ số của chương trình 3 được cố định, và ta thấy mỗi nút có chữ số kia là một ngõ cụt.
:::

Chỉ từ một mức cao hơn ta mới thấy được một ngõ cụt, và không chương trình nào nói trước được là cao hơn bao nhiêu. Đó là sự khác nhau giữa “cây tính được” và “đường đi tính được”.

## Bổ đề König yếu

::: definition def:soar-wkl (Lý thuyết WKL₀) {lean="none: Mathlib không có các lý thuyết về số và tập hợp với hai loại biến"}
Một *cây 0-1* là một cây gồm các dãy hữu hạn các số 0 và 1. **Bổ đề König yếu** là câu: mỗi cây 0-1 vô hạn có một đường đi. Lý thuyết $\mathsf{WKL}_0$ là $\mathsf{RCA}_0$ cùng với tiên đề này.
:::

Một cây 0-1 là vô hạn khi và chỉ khi nó có một nút trên mỗi mức, vì mức $n$ có nhiều nhất $2^n$ nút. Lý thuyết $\mathsf{RCA}_0$ chứng minh điều này. Công thức “có một nút trên mức $n$” bị chặn theo $n$ và $2^n$, nên “$T$ vô hạn” là $\Pi^0_1$, và “$T$ hữu hạn” là $\Sigma^0_1$.

Bổ đề König yếu là một trường hợp đặc biệt của mệnh đề thứ tư trong @thm:soar-aca. Vậy $\mathsf{ACA}_0$ chứng minh mỗi định lý của $\mathsf{WKL}_0$. Theo @thm:soar-kleene-tree, họ $\mathrm{REC}$ không phải là một mô hình của $\mathsf{WKL}_0$: nó chứa cây ấy và không chứa đường đi nào. Vậy $\mathsf{RCA}_0$ không chứng minh bổ đề König yếu. Mục tiếp theo cho thấy $\mathsf{WKL}_0$ yếu hơn $\mathsf{ACA}_0$.

## Phủ một đoạn

Định lý nào của giải tích cần tiên đề này? Hãy nghĩ đến đoạn $[0, 1]$ và đến vô hạn khoảng mở cùng nhau phủ nó. Định lý Heine và Borel nói rằng hữu hạn khoảng trong số đó là đủ. Trong $\mathcal{L}_2$, một *phủ* là một dãy các khoảng mở $(a_i, b_i)$ với các đầu mút hữu tỉ sao cho với mỗi số thực $x$ mà $0 \le x \le 1$ có một $i$ với $a_i < x < b_i$.

::: theorem thm:soar-heine-borel (Heine và Borel) {lean="none: Mathlib có chính định lý này, nhưng không có các lý thuyết về số và tập hợp với hai loại biến"}
Trên $\mathsf{RCA}_0$, các mệnh đề sau tương đương.

1. Bổ đề König yếu.
2. Với mỗi phủ của $[0, 1]$ có một $n$ sao cho $n$ khoảng đầu tiên của nó phủ $[0, 1]$.
:::

*Từ cây đến phủ.* Ta cắt đôi $[0, 1]$ hết lần này đến lần khác. Một dãy $\sigma$ gồm các số 0 và 1 có độ dài $k$ ứng với một đoạn $I_\sigma$ có độ dài $2^{-k}$: chữ số 0 lấy nửa bên trái, và chữ số 1 lấy nửa bên phải. Chẳng hạn, $I_{01} = [\frac{1}{4}, \frac{1}{2}]$.

::: proof {of=thm:soar-heine-borel}
*Từ 1 đến 2.* Ta làm việc trong $\mathsf{WKL}_0$. Cho trước một phủ $(a_0, b_0), (a_1, b_1), \dots$. Cho $T$ là tập mọi $\sigma$ sao cho $I_\sigma$ *không* nằm trọn trong một khoảng $(a_i, b_i)$ nào với $i$ nhỏ hơn độ dài của $\sigma$. Đây là một phép so sánh hữu hạn phân số, nên $T$ tồn tại. Nếu $\rho$ là một đoạn đầu của $\sigma \in T$ thì $I_\sigma \subseteq I_\rho$, và $\rho$ có ít khoảng phải thử hơn. Vậy $\rho \in T$, và $T$ là một cây.

Giả sử $T$ vô hạn. Khi đó nó có một đường đi $P$. Các đầu mút trái của các đoạn $I_{P(0) \dots P(k - 1)}$, với $k = 0, 1, 2, \dots$, tạo thành một số thực $x$ nằm trong tất cả các đoạn này. Vì ta có một phủ, $a_i < x < b_i$ với một $i$ nào đó. Các bất đẳng thức là ngặt, nên $(a_i, b_i)$ chứa mỗi đoạn đủ ngắn có chứa $x$. Vậy nó chứa $I_{P(0) \dots P(k - 1)}$ với một $k > i$ nào đó. Điều này mâu thuẫn với việc $P(0) \dots P(k - 1)$ thuộc $T$.

Vậy $T$ hữu hạn, và một mức $n$ nào đó của $T$ là rỗng. Khi đó mỗi $I_\sigma$ với $\sigma$ có độ dài $n$ nằm trọn trong một trong $n$ khoảng đầu tiên của phủ. Các đoạn $I_\sigma$ của mức $n$ lấp đầy $[0, 1]$, nên $n$ khoảng đầu tiên phủ nó.
:::

*Từ phủ đến cây.* Bây giờ ta muốn điều ngược lại. Cho trước một cây 0-1 $T$ không có đường đi, ta phải chỉ ra rằng nó hữu hạn. Vì vậy, từ $T$ ta tạo ra một phủ của $[0, 1]$ sao cho một phần hữu hạn của phủ chỉ có thể đủ cho một cây hữu hạn.

Các nửa đoạn không thích hợp cho việc này, vì điểm $\frac{1}{2}$ thuộc cả $I_0$ lẫn $I_1$. Vì vậy ta cắt thành ba phần bằng nhau và dùng hai phần ở phía ngoài. Với một dãy $\sigma$ có độ dài $k$, gọi $J_\sigma$ là đoạn có độ dài $3^{-k}$ mà trong đó 0 lấy phần thứ nhất, ở bên trái, và 1 lấy phần thứ ba, ở bên phải. Vậy $J_0 = [0, \frac{1}{3}]$, $J_1 = [\frac{2}{3}, 1]$ và $J_{10} = [\frac{2}{3}, \frac{7}{9}]$. Phần thứ hai, ở giữa $J_\sigma$, lấy làm khoảng mở, là *khe hở* của $\sigma$. Hai đoạn khác nhau $J_\sigma$, $J_\rho$ có cùng độ dài $3^{-k}$ thì cách nhau ít nhất $3^{-k}$, vì có một khe hở ở giữa chúng.

Ta lấy một dãy có các phần tử sau.

- *Các khe hở*: khe hở của $\sigma$, với mỗi $\sigma$ tùy ý.
- *Các khoảng ngoài*: khoảng mở $U_\tau$, với mỗi $\tau$ không thuộc $T$ mà mỗi đoạn đầu ngắn hơn của $\tau$ đều thuộc $T$. Khoảng ấy là $J_\tau$ được nối dài ở mỗi phía thêm một phần ba độ dài của nó.

::: example ex:soar-small-cover (Phủ của một cây nhỏ)
Cho $T$ có hai nút là $\emptyset$ (dãy rỗng) và $1$. Cây này hữu hạn, nên nó không có đường đi. Các dãy ngay bên ngoài cây là 0, 10 và 11. Các khe hở của mọi dãy khác $\emptyset$ và $1$ cũng thuộc phủ, nhưng ta không cần đến chúng. Tính theo đơn vị một phần 27, năm phần tử còn lại là

| đến từ | khe hở của $\emptyset$ | khe hở của $1$ | $U_0$ | $U_{10}$ | $U_{11}$ |
| --- | --- | --- | --- | --- | --- |
| khoảng | $\left( \frac{9}{27}, \frac{18}{27} \right)$ | $\left( \frac{21}{27}, \frac{24}{27} \right)$ | $\left( -\frac{3}{27}, \frac{12}{27} \right)$ | $\left( \frac{17}{27}, \frac{22}{27} \right)$ | $\left( \frac{23}{27}, \frac{28}{27} \right)$ |

Năm khoảng này phủ $[0, 1]$ (@fig:soar-heine-borel). Đầu mút trái của $J_1$ là $\frac{18}{27}$. Chỉ $U_{10}$ chứa điểm này. Nếu ta bỏ đi các khoảng của mọi dãy có độ dài lớn hơn 1, điểm $\frac{18}{27}$ không được phủ, và điều này cho thấy $T$ có một nút có độ dài 1.
:::

::: figure fig:soar-heine-borel {fig=f13-soar-heine-borel width=0.95}
Phủ của cây nhỏ. Ở trên là các đoạn $J_\sigma$ của các nút. Ở dưới là hai khe hở và ba khoảng ngoài, các khoảng này vượt một chút qua các đầu mút của những phần ba của chúng. Mọi số đều tính theo đơn vị $\frac{1}{27}$.
:::

::: proof {of=thm:soar-heine-borel}
*Từ 2 đến 1.* Ta làm việc trong $\mathsf{RCA}_0$ cùng với mệnh đề 2. Cho $T$ là một cây 0-1 không có đường đi. Ta chỉ ra rằng $T$ hữu hạn.

*Bước 1: các khe hở và các khoảng ngoài phủ $[0, 1]$.* Cho $x$ là một số thực thuộc $[0, 1]$, được cho bởi các phân số $q_0, q_1, \dots$. Giả sử $x$ không thuộc khe hở nào. Ta theo dõi $x$ qua các phần ba và định nghĩa $P(0), P(1), \dots$ bằng đệ quy. Đặt $\sigma = P(0) \dots P(k - 1)$, và gọi $z$ là điểm giữa của $J_\sigma$. Lấy phân số $q$ của $x$ với sai số nhiều nhất $3^{-k - 2}$. Đặt $P(k) = 0$ nếu $q < z$, và $P(k) = 1$ trong trường hợp còn lại. Việc này chỉ đòi hỏi một phép so sánh các phân số, nên @lem:soar-recursion cho ta $P$.

Ta khẳng định rằng $x \in J_{P(0) \dots P(k - 1)}$ với mỗi $k$. Khẳng định này là một công thức $\Pi^0_1$, và @thm:frag-induction-least cho phép quy nạp cho nó. Với $k = 0$, nó nói rằng $0 \le x \le 1$. Cho $x \in J_\sigma$ với $\sigma$ như trên, và cho $q < z$. Khe hở có độ dài $3^{-k - 1}$, nên đầu mút phải của nó cách $z$ một khoảng cách lớn hơn $3^{-k - 2}$. Vậy $x$ ở bên trái đầu mút phải của khe hở. Vì $x$ không thuộc khe hở, $x$ nằm trong phần ba bên trái, và đó là $J_{\sigma 0}$. Trường hợp $q \ge z$ cũng như vậy, với trái và phải đổi chỗ cho nhau.

Vì $T$ không có đường đi, có một $k$ đầu tiên sao cho $\tau = P(0) \dots P(k - 1)$ không thuộc $T$. Khi đó $U_\tau$ là một khoảng ngoài, và $x \in J_\tau \subseteq U_\tau$.

*Bước 2: một phần hữu hạn là phủ.* Theo mệnh đề 2, hữu hạn khoảng trong số này phủ $[0, 1]$. Lấy $m$ lớn hơn độ dài của mọi $\sigma$ và $\tau$ sinh ra các khoảng này.

*Bước 3: cây $T$ không có nút nào trên mức $m$.* Giả sử $\sigma \in T$ có độ dài $m$. Gọi $l$ là đầu mút trái của $J_\sigma$. Ta chỉ ra rằng không khoảng nào trong hữu hạn khoảng ấy chứa $l$.

- Lấy khe hở của một $\rho$ có độ dài $k < m$. Nếu $\sigma$ bắt đầu bằng $\rho$ thì $J_\sigma$ nằm trong một phần ba ở phía ngoài của $J_\rho$. Nếu không bắt đầu như vậy thì $J_\sigma$ nằm trong một đoạn khác của mức $k$, và đoạn này rời với $J_\rho$. Trong cả hai trường hợp, $l$ không thuộc khe hở.
- Cho $U_\tau$ là một khoảng ngoài với $\tau$ có độ dài $k < m$. Đoạn đầu $\rho$ có độ dài $k$ của $\sigma$ thuộc $T$, còn $\tau$ thì không. Vậy $\rho \ne \tau$, và $J_\rho$ cách $J_\tau$ ít nhất $3^{-k}$. Nhưng $U_\tau$ chỉ vượt ra ngoài $J_\tau$ một khoảng cách $3^{-k - 1}$. Vậy $l \in J_\rho$ không thuộc $U_\tau$.

Đây là một mâu thuẫn. Vậy $T$ không có nút nào trên mức $m$, và $T$ hữu hạn.
:::

Trong bước 1, ta đã tránh được một cái bẫy. Một chương trình không quyết định được liệu $x \le \frac{1}{2}$ hay không, vì đây là một câu hỏi $\Pi^0_1$. Nhưng nó luôn chọn được một mệnh đề đúng trong hai mệnh đề chồng lên nhau, ở đây là “$x$ ở bên trái đầu mút phải của khe hở” và “$x$ ở bên phải đầu mút trái của khe hở”. Thủ thuật này xuất hiện hết lần này đến lần khác trong các chứng minh trong $\mathsf{RCA}_0$.

Nhiều định lý tương đương với bổ đề König yếu. Trong số đó có định lý nói rằng một hàm liên tục trên $[0, 1]$ có một giá trị lớn nhất. Cả hai chiều đều có trong @exr:soar-maximum. Điểm chung của các định lý này là ta phải chọn vô hạn lần giữa hai phía, và mỗi lựa chọn sai đều lộ ra sau một thời gian hữu hạn, nhưng ta không biết là khi nào.

::: check chk:soar-wkl

1. Cây của @ex:soar-level-five có bao nhiêu nút trên mức 9, nếu chương trình 8 dừng sau 4 bước với đầu ra 1?
2. Trong nửa đầu của chứng minh của @thm:soar-heine-borel, vì sao ta cần $k > i$?
3. Với cây có các nút $\emptyset$, 0 và 1, có những khoảng ngoài nào?
4. Định lý Heine và Borel cho các số *hữu tỉ* thuộc $[0, 1]$ là sai. Bạn sẽ để những số thực nào không được phủ?
:::
