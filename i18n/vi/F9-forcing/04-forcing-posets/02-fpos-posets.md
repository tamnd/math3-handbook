---
title: "Các điều kiện"
source: content/F9-forcing/04-forcing-posets/02-fpos-posets.md
source_hash: "a922d709"
translator: agent
reviewed_by: ""
---

Phép dựng của Mục 4.1 chỉ dùng một tập các đối tượng và một quan hệ cho biết khi nào một đối tượng quyết định nhiều hơn một đối tượng khác. Mục này nghiên cứu chính những đối tượng như vậy.

## Chín mẩu

Xét trường hợp nhỏ khi $b$ là một tập con của $2 = \{0, 1\}$. Một mẩu là một hàm hữu hạn từ một tập con của $\{0, 1\}$ đến $\{0, 1\}$. Ở mỗi vị trí trong hai vị trí có ba trường hợp: giá trị 0, giá trị 1, hoặc chưa có giá trị. Vậy có $3 \cdot 3 = 9$ mẩu. Ta viết mỗi mẩu bằng hai dấu, với một dấu chấm thay cho “chưa có giá trị”. Ví dụ, $0{\cdot}$ là hàm $\{(0, 0)\}$, và $01$ là hàm $\{(0, 0), (1, 1)\}$. @fig:fpos-fn22 cho thấy cả chín mẩu.

::: figure fig:fpos-fn22 {fig=f9-fpos-fn22 width=0.8}
Chín hàm hữu hạn từ các tập con của $\{0, 1\}$ đến $\{0, 1\}$. Mỗi đoạn thẳng đi từ một hàm xuống một hàm dài hơn. Hàm ở phía dưới quyết định nhiều hơn, và trong thứ tự của chương này nó là hàm nhỏ hơn. Ba điều kiện được tô màu đôi một không tương thích, và mỗi điều kiện khác tương thích với một trong ba điều kiện đó.
:::

Hàm rỗng ở trên cùng, vì nó không quyết định gì. Bốn hàm có hai giá trị ở dưới cùng. Các mẩu $0{\cdot}$ và ${\cdot}1$ có mở rộng chung $01$, nên cả hai có thể đúng với cùng một tập $b$. Các mẩu $0{\cdot}$ và $11$ không có mở rộng chung.

## Poset forcing

::: definition def:fpos-poset (Poset forcing)
Một **poset forcing** là một bộ ba $(\mathbb{P}, \le, \mathbb{1})$. Ở đây $\mathbb{P}$ là một tập, $\le$ là một quan hệ phản xạ và bắc cầu trên $\mathbb{P}$, và $\mathbb{1} \in \mathbb{P}$ là một phần tử lớn nhất: $p \le \mathbb{1}$ với mỗi $p \in \mathbb{P}$. Các phần tử của $\mathbb{P}$ được gọi là các *điều kiện*. Nếu $p \le q$ thì $p$ *mạnh hơn* $q$, và ta cũng nói rằng $p$ *mở rộng* $q$.

Hai điều kiện $p$ và $q$ là **các điều kiện tương thích** nếu có một $r \in \mathbb{P}$ với $r \le p$ và $r \le q$. Nếu $p$ và $q$ không tương thích, ta nói chúng là các điều kiện *không tương thích*, và ta viết $p \perp q$. Một *phản xích* là một tập $A \subseteq \mathbb{P}$ mà hai điều kiện khác nhau bất kỳ trong $A$ đều không tương thích. Một poset forcing là *không có nguyên tử* nếu mỗi điều kiện có hai mở rộng không tương thích.
:::

Ta viết $\mathbb{P}$ thay cho cả bộ ba. Có ba điểm cần chú ý.

*Thứ tự nhìn xuống dưới.* Quan hệ $p \le q$ có nghĩa là $p$ mạnh hơn: $p$ quyết định nhiều hơn. Một điều kiện có nhiều thông tin hơn thì cho phép ít tập $b$ hơn, và đây là một lý do để gọi nó là nhỏ hơn.

*Hai điều kiện có thể mạnh như nhau.* Ta không đòi hỏi rằng từ $p \le q$ và $q \le p$ suy ra $p = q$. Vậy $\le$ không nhất thiết là một thứ tự bộ phận theo đúng nghĩa, mặc dù tên gọi “poset” là quen dùng. Sự tự do này có ích trong các chương sau.

*Các phản xích thưa hơn bạn có thể nghĩ.* Trong lý thuyết thứ tự, một phản xích là một tập các phần tử đôi một không so sánh được. Trong tập sách này, *phản xích* luôn có nghĩa là đôi một không tương thích, và đòi hỏi này mạnh hơn. Các điều kiện $0{\cdot}$ và ${\cdot}1$ không so sánh được nhưng tương thích, nên $\{0{\cdot}, {\cdot}1\}$ không phải là một phản xích.

::: example ex:fpos-fn22 (Mọi phản xích trong chín điều kiện)
Ta đếm các phản xích trong poset của @fig:fpos-fn22, kể cả tập rỗng và các tập một phần tử. Có 1 phản xích rỗng, và có 9 phản xích một phần tử. Bây giờ đến các cặp. Hai điều kiện không tương thích khi và chỉ khi chúng có giá trị khác nhau tại một vị trí chung. Các cặp loại này là $\{0{\cdot}, 1{\cdot}\}$ và $\{{\cdot}0, {\cdot}1\}$, 8 cặp gồm một điều kiện có một giá trị và một điều kiện có hai giá trị, và 6 cặp gồm hai điều kiện có hai giá trị. Tổng cộng là 16. Một phản xích ba phần tử là một trong bốn tập như $\{0{\cdot}, 10, 11\}$, hoặc là một trong bốn tập gồm ba điều kiện có hai giá trị. Tổng cộng là 8. Bốn điều kiện có hai giá trị tạo thành phản xích cuối cùng. Tất cả có $1 + 9 + 16 + 8 + 1 = 35$ phản xích.

Một phản xích là *tối đại* nếu nó không phải là tập con của một phản xích nào khác. Trong 35 phản xích có tám phản xích tối đại:
$$ \{\mathbb{1}\}, \quad \{0{\cdot}, 1{\cdot}\}, \quad \{{\cdot}0, {\cdot}1\}, \quad \{0{\cdot}, 10, 11\}, \quad \{1{\cdot}, 00, 01\}, \quad \{{\cdot}0, 01, 11\}, \quad \{{\cdot}1, 00, 10\}, \quad \{00, 01, 10, 11\} . $$
Số phần tử của chúng lần lượt là 1, 2, 2, 3, 3, 3, 3 và 4.
:::

## Họ chính

Những poset quan trọng nhất của tập sách này gồm các hàm bộ phận nhỏ.

::: definition def:fpos-fn (Các poset gồm các hàm bộ phận)
Cho $I$ và $J$ là các tập với $J \ne \emptyset$, và cho $\kappa$ là một bản số vô hạn. Đặt $\operatorname{Fn}(I, J, \kappa)$ là tập mọi hàm $p$ với $\operatorname{dom}(p) \subseteq I$, có giá trị trong $J$ và thỏa mãn $|p| < \kappa$. Thứ tự là $p \le q \iff p \supseteq q$, và phần tử lớn nhất là $\mathbb{1} = \emptyset$. Ta viết $\operatorname{Fn}(I, J)$ thay cho $\operatorname{Fn}(I, J, \omega)$. Vậy $\operatorname{Fn}(I, J)$ gồm các hàm bộ phận hữu hạn từ $I$ đến $J$.
:::

Các mẩu của Mục 4.1 là các điều kiện của $\operatorname{Fn}(\omega, 2)$, và chín mẩu ở trên tạo thành $\operatorname{Fn}(2, 2)$. Hai điều kiện $p, q \in \operatorname{Fn}(I, J, \kappa)$ tương thích khi và chỉ khi $p(i) = q(i)$ với mỗi $i$ thuộc cả hai miền xác định. Trong trường hợp này $p \cup q$ là một hàm có ít hơn $\kappa$ phần tử. Đây là một mở rộng chung, và $p \cup q$ là tập con của mỗi mở rộng chung khác. Vậy $p \cup q$ là mở rộng chung *lớn nhất*. Trong các poset khác, hai điều kiện tương thích không nhất thiết có mở rộng chung lớn nhất (@exr:fpos-no-meet).

Nếu $|I| \ge \kappa$ và $J$ có ít nhất hai phần tử thì $\operatorname{Fn}(I, J, \kappa)$ không có nguyên tử: một điều kiện $p$ có ít hơn $\kappa$ vị trí, nên có một $i \in I \setminus \operatorname{dom}(p)$, và hai điều kiện $p \cup \{(i, j)\}$ và $p \cup \{(i, j')\}$ không tương thích với $j \ne j'$. Poset $\operatorname{Fn}(2, 2)$ không có tính chất này: điều kiện $01$ không có mở rộng nào khác ngoài chính nó.

::: example ex:fpos-tree (Một cây lộn ngược)
Đặt $2^{<\omega}$ là tập mọi dãy hữu hạn các số không và số một. Với $s, t \in 2^{<\omega}$, ta đặt $s \le t$ nếu $t$ là một đoạn đầu của $s$. Dãy rỗng là phần tử lớn nhất. Ta vẽ cây với gốc ở trên cùng, và cây mọc xuống dưới, như @fig:fpos-dense cho thấy.

Một dãy hữu hạn có độ dài $n$ là một hàm từ $n = \{0, \dots, n - 1\}$ đến $2$. Vậy các điều kiện của $2^{<\omega}$ là những điều kiện của $\operatorname{Fn}(\omega, 2)$ quyết định về các số theo đúng thứ tự, không bỏ sót số nào ở giữa. Trong cây này, hai dãy tương thích khi và chỉ khi một dãy là đoạn đầu của dãy kia. Theo cùng cách đó, mỗi tập khác rỗng $T$ các dãy hữu hạn, sao cho $T$ chứa mọi đoạn đầu của các phần tử của nó, là một poset forcing. Ví dụ, $\omega^{<\omega}$ là poset gồm mọi dãy hữu hạn các số tự nhiên.
:::

::: example ex:fpos-infinite-sets (Các tập vô hạn các số tự nhiên)
Đặt $[\omega]^\omega$ là tập mọi tập con vô hạn của $\omega$, với $a \le b$ nếu $a \subseteq b$. Phần tử lớn nhất là $\omega$. Một điều kiện $a$ hứa rằng một điều gì đó, mà ta chưa gọi tên, xảy ra bên trong $a$. Một tập nhỏ hơn là một lời hứa mạnh hơn.

Hai điều kiện $a$ và $b$ tương thích khi và chỉ khi $a \cap b$ vô hạn. Tập các số chẵn và tập các số lẻ tạo thành một phản xích tối đại, vì mỗi tập vô hạn có giao vô hạn với một trong hai tập này. Tập các số chẵn và tập các số nguyên tố cũng không tương thích, mặc dù 2 thuộc cả hai. Poset này không có nguyên tử, vì mỗi tập vô hạn tách được thành hai tập vô hạn.
:::

Trên cùng tập này có một thứ tự tự nhiên thứ hai: $a \le^* b$ nếu $a \setminus b$ hữu hạn. Các cặp tương thích vẫn như cũ. Nhưng bây giờ $\omega$ và $\omega \setminus \{0\}$ mạnh như nhau.

## Các tập trù mật

Một yêu cầu ở Mục 4.1 là một tập các mẩu sao cho từ mỗi mẩu ta đều đi được vào tập đó.

::: definition def:fpos-dense (Các tập trù mật, mở trù mật và tiền trù mật)
Cho $\mathbb{P}$ là một poset forcing. Một **tập con trù mật của poset** $\mathbb{P}$ là một tập $D \subseteq \mathbb{P}$ sao cho với mỗi $p \in \mathbb{P}$ có một $d \in D$ với $d \le p$.

- Tập $D$ là *mở* nếu từ $q \le p$ và $p \in D$ suy ra $q \in D$. Một tập *mở trù mật* là một tập vừa mở vừa trù mật.
- Tập $D$ là *tiền trù mật* nếu mỗi $p \in \mathbb{P}$ tương thích với một $d \in D$ nào đó.
- Cho $p \in \mathbb{P}$. Tập $D$ là *trù mật dưới* $p$ nếu với mỗi $q \le p$ có một $d \in D$ với $d \le q$.
:::

Một tập là trù mật nếu bạn có thể đi vào tập đó từ mọi nơi, và là mở nếu bạn không thể ra khỏi tập đó khi đi tiếp. Một tập trù mật là tiền trù mật, vì $d \le p$ cho thấy $d$ và $p$ tương thích.

::: example ex:fpos-dense (Trù mật hay không)
Ta xét năm tập điều kiện trong $\operatorname{Fn}(\omega, 2)$.

- Tập $\{p : n \in \operatorname{dom}(p)\}$, với một $n$ cố định, là mở trù mật. Nếu $p$ không có giá trị tại $n$, ta thêm một giá trị.
- Tập $\{p : p(k) \ne a(k) \text{ với một } k \in \operatorname{dom}(p)\}$, với một hàm $a: \omega \to 2$ cố định, là mở trù mật. Đây là yêu cầu phải khác $a$.
- Tập $\{p : |p| \text{ chẵn}\}$ là trù mật nhưng không mở (@exr:fpos-even-size).
- Tập $\{p : |p| = 1\}$ là tiền trù mật nhưng không trù mật. Một điều kiện có hai phần tử không có mở rộng nào thuộc tập này, nhưng nó tương thích với một điều kiện có một phần tử.
- Tập $\{p : p(0) = 1\}$ là mở nhưng không tiền trù mật, vì điều kiện $\{(0, 0)\}$ không tương thích với bất kỳ phần tử nào của tập này. Tập này trù mật dưới $\{(0, 1)\}$.
:::

::: figure fig:fpos-dense {fig=f9-fpos-dense width=0.98}
Hai tập đỉnh trong cây $2^{<\omega}$, được tô màu. Bên trái: các dãy có một số 0 với một số 1 đứng ngay sau. Từ mỗi đỉnh có một đường đi xuống vào trong tập này, nên tập này trù mật. Bên phải: các dãy có một số 1 ở một trong hai vị trí đầu. Đỉnh $00$, có vòng tròn, không có mở rộng nào thuộc tập này, nên tập này không trù mật.
:::

Nếu một tập không mở, ta có thể làm cho nó mở mà không thay đổi gì đáng kể. Với $D \subseteq \mathbb{P}$, đặt $\mathord{\downarrow} D = \{q \in \mathbb{P} : q \le d \text{ với một } d \in D\}$ là *bao đóng xuống dưới* của $D$. Tập này mở. Tập này trù mật khi và chỉ khi $D$ tiền trù mật: phát biểu “$p$ tương thích với một $d \in D$” nói đúng rằng có một mở rộng của $p$ nằm dưới một $d \in D$.

Bổ đề sau nối các tập trù mật với các phản xích.

::: lemma lem:fpos-maximal-antichain (Các phản xích tối đại)
Cho $\mathbb{P}$ là một poset forcing.

1. Mỗi phản xích là tập con của một phản xích tối đại.
2. Một phản xích là tối đại khi và chỉ khi nó tiền trù mật.
3. Trong mỗi tập trù mật $D$ có một tập con $A \subseteq D$ là một phản xích tối đại của $\mathbb{P}$.
:::

::: proof
*Phần 1.* Cho $A$ là một phản xích. Ta sắp thứ tự các phản xích nhận $A$ làm tập con theo quan hệ bao hàm. Nếu $\mathcal{K}$ là một xích khác rỗng gồm các phản xích như vậy, thì $\bigcup \mathcal{K}$ là một phản xích, vì hai phần tử bất kỳ của nó nằm trong cùng một tập của xích. Theo bổ đề Zorn (@thm:cho-zorn), có một phản xích tối đại trong số đó.

*Phần 2.* Cho $A$ là một phản xích. Nếu một điều kiện $p$ không tương thích với bất kỳ $a \in A$ nào, thì $p \notin A$, vì $p$ tương thích với chính nó. Vậy $A \cup \{p\}$ là một phản xích lớn hơn. Nếu không có $p$ nào như vậy thì không thể thêm một điều kiện nào vào $A$.

*Phần 3.* Như trong phần 1, có một tập $A$ tối đại trong số các phản xích nằm trong $D$. Ta chỉ ra rằng $A$ tiền trù mật. Cho $p \in \mathbb{P}$, và lấy $d \in D$ với $d \le p$. Nếu $d$ không tương thích với bất kỳ $a \in A$ nào, thì $A \cup \{d\} \subseteq D$ là một phản xích lớn hơn, mâu thuẫn. Vậy có một $r$ thỏa mãn $r \le d$ và $r \le a$ với một $a \in A$. Khi đó $r \le p$, nên $p$ tương thích với $a$.
:::

Chứng minh này dùng tiên đề chọn. Với một poset đếm được, ta không cần đến tiên đề này: ta đi qua một danh sách các điều kiện, và lấy mỗi điều kiện không tương thích với bất kỳ điều kiện nào đã lấy trước đó.

::: pitfall
Đừng hiểu “trù mật” là “có số lượng lớn”. Trong $2^{<\omega}$, các dãy có một triệu số một liên tiếp tạo thành một tập trù mật, mặc dù không có dãy nào trong đó là ngắn. Các dãy không bắt đầu bằng 00 chiếm ba phần tư số dãy có độ dài 100, nhưng chúng không tạo thành một tập trù mật.
:::

::: check chk:fpos-posets
1. Trong $\operatorname{Fn}(\omega, 2)$, đặt $p = \{(0, 1), (3, 0)\}$, $q = \{(3, 0), (5, 1)\}$ và $r = \{(5, 0)\}$. Trong ba cặp, những cặp nào tương thích? Hãy cho các mở rộng chung lớn nhất.
2. Tập $\{p \in \operatorname{Fn}(\omega, 2) : |p| = 3\}$ có trù mật không? Có tiền trù mật không? Bao đóng xuống dưới của tập này là gì?
3. Chỉ ra rằng các dãy $1, 01, 001, 0001, \dots$ tạo thành một phản xích tối đại trong $2^{<\omega}$.
4. Cho $X \subseteq \omega$. Chỉ ra rằng các tập vô hạn $a$ thỏa mãn $a \subseteq X$ hoặc $a \cap X = \emptyset$ tạo thành một tập mở trù mật trong $[\omega]^\omega$.
:::
