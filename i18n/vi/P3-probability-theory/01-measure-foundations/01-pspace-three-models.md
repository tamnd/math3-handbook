---
title: Ba mô hình của một đồng xu
source: content/P3-probability-theory/01-measure-foundations/01-pspace-three-models.md
source_hash: "8690fe21"
translator: agent
reviewed_by: ""
---

Một đồng xu cân đối được tung hết lần này đến lần khác. P1 đã nhiều lần dùng những dãy như vậy, nhưng chỉ làm việc với $n$ lần tung đầu tiên, một không gian hữu hạn gồm $2^n$ kết quả. Có những câu hỏi cần đến tất cả các lần tung cùng một lúc. “Có bao giờ xuất hiện mặt ngửa không?” và “Tần suất mặt ngửa có tiến tới $\frac12$ không?” là hai câu hỏi như vậy. Với những câu hỏi đó, ta cần một không gian xác suất mang cả dãy. Mục này dựng ba không gian như vậy, và chứng tỏ rằng chúng khớp nhau.

## Mô hình tích

Viết $1$ cho mặt ngửa và $0$ cho mặt sấp. Một kết quả là một dãy $\omega = (\omega_1, \omega_2, \ldots)$ gồm các số không và số một, nên không gian mẫu là $\Omega_A = \{0, 1\}^{\mathbb{N}}$. Lần tung thứ $n$ là tọa độ $\xi_n(\omega) = \omega_n$. Với $a_1, \ldots, a_n \in \{0, 1\}$, tập
$$ C(a_1, \ldots, a_n) = \{ \omega \in \Omega_A : \omega_1 = a_1, \ldots, \omega_n = a_n \} $$ {#eq:pspace-cylinder}
là một *tập trụ* có độ dài $n$. Nó cố định $n$ lần tung đầu tiên và để các lần còn lại tự do. σ-đại số $\mathcal{F}_A$ của mô hình là σ-đại số sinh bởi các tập trụ, tức là σ-đại số tích của đếm được bản sao của $\{0, 1\}$. Một đồng xu cân đối phải cho mỗi tập trụ độ dài $n$ xác suất $2^{-n}$, nên ta tìm một xác suất $\mathbb{P}_A$ trên $\mathcal{F}_A$ thỏa
$$ \mathbb{P}_A \big( C(a_1, \ldots, a_n) \big) = 2^{-n} \quad \text{với mọi } n \text{ và mọi } a_1, \ldots, a_n . $$ {#eq:pspace-fair}
Cây trong @fig:pspace-opening (a) vẽ $\Omega_A$: một nhánh là một kết quả, và nút ở độ sâu $n$ trên nhánh là tập trụ ứng với $n$ lần tung đầu tiên của nhánh đó. Một tập trụ trong đó vài lần tung ở giữa được để tự do là một hợp hữu hạn của các tập trụ dạng @eq:pspace-cylinder. @fig:pspace-cylinders cho thấy tập “mặt ngửa ở lần thứ nhất và mặt sấp ở lần thứ ba”, tức là $C(1, 0, 0) \cup C(1, 1, 0)$, có xác suất $\frac14$.

::: figure fig:pspace-cylinders {fig=p3-pspace-cylinders width=0.9}
Tập “mặt ngửa ở lần thứ nhất và mặt sấp ở lần thứ ba” trong hai mô hình. Ở trên, nó là hợp của các lá $100$ và $110$ của cây ba lần tung, mỗi lá có xác suất $\frac18$. Ở dưới, mỗi lá $d_1 d_2 d_3$ nằm phía trên khoảng gồm các điểm có các chữ số nhị phân bắt đầu bằng $d_1 d_2 d_3$, và tập đó là $[\frac12, \frac58) \cup [\frac34, \frac78)$, có độ dài $\frac14$.
:::

Các tập trụ ở mọi độ dài, cùng với tập rỗng, tạo thành một π-hệ: hai tập trụ hoặc rời nhau, hoặc tập này chứa tập kia. Chúng sinh ra $\mathcal{F}_A$. Vì vậy định lý π-λ cho biết có nhiều nhất một xác suất thỏa @eq:pspace-fair (@thm:pspace-law-unique). Việc xác suất đó tồn tại là một định lý về tích của đếm được các xác suất (N6, Mục 7.7). Mô hình tiếp theo cho một con đường ngắn đến kết quả đó.

## Mô hình chữ số nhị phân

Cho $\Omega_B = [0, 1)$ với các tập Borel và độ đo Lebesgue $\lambda$, tức là xác suất đều của P1, @thm:uniform-interval-exists. Mỗi $x \in [0, 1)$ có một khai triển nhị phân $x = \sum_{n \ge 1} d_n(x) 2^{-n}$ với các chữ số $d_n(x) \in \{0, 1\}$, cho bởi $d_n(x) = \lfloor 2^n x \rfloor - 2 \lfloor 2^{n-1} x \rfloor$. Công thức này chọn khai triển không kết thúc bằng toàn số một, nên $\frac12 = 0.1000\ldots$ chứ không phải $0.0111\ldots$ trong cơ số $2$. Lần tung thứ $n$ là chữ số $d_n$.

Biến cố “$n$ chữ số đầu tiên là $a_1, \ldots, a_n$” là một khoảng:
$$ \{ x : d_1(x) = a_1, \ldots, d_n(x) = a_n \} = \big[ k 2^{-n}, (k + 1) 2^{-n} \big), \qquad k = \sum_{i=1}^n a_i 2^{n-i} . $$ {#eq:pspace-dyadic}
Nó có độ dài $2^{-n}$, đúng giá trị mà @eq:pspace-fair đòi hỏi. Đây là nội dung của định lý về chữ số nhị phân trong N6 (@thm:fub-binary-digits): các chữ số của một điểm có phân phối đều là các lần tung đồng xu cân đối độc lập. Trong @fig:pspace-cylinders, mỗi lá của cây nằm phía trên khoảng của nó.

## Mô hình chương trình

Mô hình thứ ba là một chương trình. Bộ sinh `PCG` của Go với một hạt giống cố định cho ra một dòng các từ 64 bit, và mỗi bit là một lần tung. Các hàm của gói `examples/P3/laws` rút $n$ lần tung bằng `Toss(rng, n)`. Mô hình này hoàn toàn không phải là một không gian xác suất, vì chương trình là một ánh xạ tất định từ hạt giống tới các bit. Nó hữu ích vì các tần suất của nó hành xử giống như các xác suất của hai mô hình kia, như các bài kiểm thử của P1, Chương 13 đã cho thấy với những bộ sinh như vậy. Và nó chỉ có thể cho ra một đoạn đầu hữu hạn của dãy.

## Một câu hỏi trong ba mô hình

::: example ex:pspace-first-head-even (Mặt ngửa đầu tiên ở một vị trí chẵn)
Gọi $E$ là biến cố “mặt ngửa đầu tiên xuất hiện ở một vị trí chẵn”. Trong mô hình tích, mặt ngửa đầu tiên ở vị trí $k$ trên tập trụ $C(0, \ldots, 0, 1)$ gồm $k - 1$ số không, và tập trụ này có xác suất $2^{-k}$. Các tập trụ này rời nhau, và $E$ là hợp của chúng trên các $k$ chẵn. Vậy $E \in \mathcal{F}_A$, và
$$ \mathbb{P}_A(E) = \sum_{j \ge 1} 2^{-2j} = \frac{1/4}{1 - 1/4} = \frac13 . $$
Trong mô hình chữ số nhị phân, chữ số $1$ đầu tiên của $x$ ở vị trí $k$ khi $2^{-k} \le x < 2^{-k+1}$. Vậy $E$ là hợp của các khoảng $[2^{-k}, 2^{-k+1})$ trên các $k$ chẵn, như trong @fig:pspace-opening (b), với tổng độ dài $\frac14 + \frac1{16} + \cdots = \frac13$. Điểm $x = 0$ không có chữ số $1$ nào và không nằm trong khoảng nào; trong mô hình tích, dãy toàn số không không nằm trong tập trụ nào của hợp đó. Cả hai tập này đều có xác suất $0$.

Bài kiểm thử `TestThreeModels` của gói chạy $n = 100\,000$ dãy gồm $64$ lần tung với hạt giống $1$. Mặt ngửa đầu tiên xuất hiện ở một vị trí chẵn trong một tỉ lệ $0.33109$ số dãy, so với $\frac13 = 0.33333$. Tập của @fig:pspace-cylinders xuất hiện trong một tỉ lệ $0.25128$ số dãy, so với $0.25$. Sai số chuẩn của một tần suất gần $\frac13$ là $\sqrt{(1/3)(2/3)/n} = 0.0015$, và tần suất thu được cách $\frac13$ một khoảng $1.5$ sai số chuẩn.
:::

Sự khớp nhau trong @ex:pspace-first-head-even không phải là tình cờ. Ánh xạ mỗi điểm $x$ tới dãy chữ số của nó, $D(x) = (d_1(x), d_2(x), \ldots)$. Khi đó lần tung $\xi_n$ của mô hình tích, lấy tại $D(x)$, chính là chữ số $d_n(x)$. Kết quả tiếp theo nói rằng $D$ chuyển xác suất đều thành xác suất tích.

::: proposition prop:pspace-three-models (Các chữ số chuyển phân phối đều thành phân phối tích)
Ánh xạ $D \colon [0, 1) \to \{0, 1\}^{\mathbb{N}}$ đo được từ các tập Borel tới $\mathcal{F}_A$. Công thức $\mathbb{P}_A(A) = \lambda(D^{-1}(A))$ với $A \in \mathcal{F}_A$ xác định một xác suất trên $\mathcal{F}_A$ thỏa @eq:pspace-fair, và đó là xác suất duy nhất như vậy.
:::

::: proof
Theo @eq:pspace-dyadic, $D^{-1}(C(a_1, \ldots, a_n))$ là một khoảng, nên là một tập Borel. Các tập trụ sinh ra $\mathcal{F}_A$, nên $D$ đo được theo @prop:pspace-measurable-generator. Hàm tập $A \mapsto \lambda(D^{-1}(A))$ là một xác suất: nghịch ảnh bảo toàn phần bù và hợp rời nhau, và $\lambda$ cộng tính đếm được. Trên một tập trụ độ dài $n$, nó cho độ dài $2^{-n}$ của khoảng trong @eq:pspace-dyadic, tức là @eq:pspace-fair. Tính duy nhất là @thm:pspace-law-unique, vì các tập trụ cùng với $\emptyset$ tạo thành một π-hệ sinh ra $\mathcal{F}_A$.
:::

Vậy mô hình tích tồn tại, và mô hình chữ số nhị phân chính là mô hình tích được nhìn qua ánh xạ $D$. Theo ngôn ngữ của @sec:pspace-laws, dãy các chữ số là một phần tử ngẫu nhiên của $\{0, 1\}^{\mathbb{N}}$, và phân phối của nó là $\mathbb{P}_A$. Mỗi câu hỏi về các lần tung là một câu hỏi về phân phối này, và hai mô hình cho nó cùng một câu trả lời.

## Các biến cố của cả dãy

Một đoạn đầu hữu hạn quyết định những biến cố như “mặt ngửa ở lần thứ nhất và mặt sấp ở lần thứ ba”. Nhiều biến cố đáng quan tâm không được đoạn đầu nào quyết định. Gọi $S_n = \xi_1 + \cdots + \xi_n$ là số mặt ngửa trong $n$ lần tung đầu tiên. Biến cố “tần suất mặt ngửa tiến tới $\frac12$” là
$$ \Big\{ \frac{S_n}{n} \to \frac12 \Big\} = \bigcap_{k \ge 1} \bigcup_{N \ge 1} \bigcap_{n \ge N} \Big\{ \Big| \frac{S_n}{n} - \frac12 \Big| < \frac1k \Big\} . $$ {#eq:pspace-frequency-event}
Hãy đọc từ trong ra: với mỗi $k$, kể từ một $N$ nào đó trở đi, tần suất nằm cách $\frac12$ không quá $\frac1k$. Mỗi tập $\{ |S_n/n - \frac12| < \frac1k \}$ phụ thuộc vào $n$ lần tung đầu tiên, nên nó là một hợp hữu hạn của các tập trụ. Các phép hợp và giao đếm được giữ ta ở lại trong $\mathcal{F}_A$. Vậy biến cố đó nằm trong $\mathcal{F}_A$, và nó có một xác suất. Năm 1909, Borel đã chứng tỏ rằng xác suất này bằng $1$ [@borel1909], và P1, Mục 10.4 đã chứng minh điều đó bằng mômen bậc bốn. Trong mô hình chữ số nhị phân, biến cố đó là tập các $x$ mà trong đó chữ số $1$ có tần suất $\frac12$.

Chương trình không thể quyết định biến cố này. Nó cho ra một đoạn đầu dài bao nhiêu tùy ý, và tần suất trong đoạn đầu không cho ta biết điều gì chắc chắn về giới hạn. Chính hai mô hình kia làm cho biến cố trở nên chính xác. Sau đó chương trình minh họa điều mà các định lý nói, như trong @fig:pspace-opening (c). Đây là sự phân công trong cuốn sách: các định lý sống trong một không gian xác suất, và các chương trình kiểm tra chúng trên các đoạn đầu.

::: pitfall pit:pspace-two-expansions (Hai khai triển của một số)
Một số hữu tỉ nhị phân như $\frac12$ có hai khai triển nhị phân, $0.1000\ldots$ và $0.0111\ldots$. Ánh xạ $D$ dùng khai triển thứ nhất, nên các dãy kết thúc bằng toàn số một không phải là giá trị của $D$. Điều này không gây hại gì. Có đếm được dãy như vậy, mỗi dãy là giao của một dãy giảm các tập trụ có xác suất $2^{-n} \to 0$, nên tập các dãy đó có $\mathbb{P}_A$-xác suất $0$. Mặt khác, nếu quên việc chọn khai triển thì $d_n$ trở thành một hàm không được định nghĩa đúng đắn.
:::

::: check chk:pspace-three-models
1. Tìm khoảng gồm các điểm của $[0, 1)$ có các chữ số nhị phân bắt đầu bằng $1, 0, 1$, và độ dài của khoảng đó.
2. Viết biến cố “lần tung thứ hai ra mặt ngửa” thành một hợp các tập trụ độ dài $2$, và thành một hợp các khoảng trong mô hình chữ số nhị phân.
3. Tìm xác suất để mặt ngửa đầu tiên xuất hiện ở một vị trí chia hết cho $3$.
:::
