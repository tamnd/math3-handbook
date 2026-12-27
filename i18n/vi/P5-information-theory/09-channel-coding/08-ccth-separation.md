---
title: "Có thể tách mã nguồn và mã kênh"
source: content/P5-information-theory/09-channel-coding/08-ccth-separation.md
source_hash: "61b01302"
translator: agent
reviewed_by: ""
---

Một bên gửi trong thực tế không có các thông điệp có xác suất như nhau. Bên gửi có một văn bản, một bức ảnh hoặc một dòng các số đo. Chương 5 loại bỏ những gì thừa trong các dữ liệu như vậy, còn chương này thêm sự bảo vệ chống lại nhiễu. Làm hai việc này lần lượt, việc này sau việc kia, có khôn ngoan không? Việc thứ nhất lấy độ dư thừa ra, và việc thứ hai đưa độ dư thừa vào. Có lẽ một bộ mã hóa thông minh, nhìn thấy cả nguồn lẫn kênh, sẽ làm tốt hơn.

Cho nguồn phát ra các chữ cái $V_1, V_2, \ldots$ từ một bảng chữ cái hữu hạn $\mathcal{V}$ có ít nhất hai chữ cái. Kênh được dùng một lần cho mỗi chữ cái của nguồn.

::: definition def:ccth-source-channel (Mã nguồn-kênh) {lean="none: chưa có trong Mathlib"}
Một *mã nguồn-kênh* (source-channel code) độ dài $n$ cho kênh $W$ có một bộ mã hóa $f : \mathcal{V}^n \to \mathcal{X}^n$ và một bộ giải mã $g : \mathcal{Y}^n \to \mathcal{V}^n$. Gọi $Y^n$ là đầu ra ứng với đầu vào $f(V^n)$. *Sai số từ* (word error) là $\mathbb{P}(g(Y^n) \ne V^n)$.
:::

Một **sự tách mã nguồn và mã kênh** (source-channel separation) là một mã có dạng đặc biệt, như trong @fig:ccth-separation. Một bộ mã hóa nguồn biến từ $V^n$ thành số thứ tự $m$ của một thông điệp, và bộ này không biết gì về kênh. Một bộ mã hóa kênh biến $m$ thành một từ mã, và bộ này không biết gì về nguồn. Bên nhận làm việc theo thứ tự ngược lại.

::: figure fig:ccth-separation {fig=p5-ccth-separation width=1.0}
Hai bộ mã hóa và hai bộ giải mã nối tiếp nhau. Mã cho nguồn (gọi tắt là mã nguồn) và mã cho kênh (gọi tắt là mã kênh) chỉ gặp nhau tại số $m$. Một phương pháp chung thay hai hộp đầu bằng một hộp, và hai hộp cuối cũng vậy.
:::

::: theorem thm:ccth-separation (Sự tách nguồn và kênh) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$.

1. Cho $H$ là một số với $\frac1n \log \frac1{p(V^n)} \to H$ theo xác suất, và giả sử $H < C$. Khi đó với mỗi $n$, tồn tại một mã nguồn và một mã kênh sao cho mã kết hợp của chúng có sai số từ dần tới 0 khi $n \to \infty$.
2. Cho nguồn là một nguồn dừng với tốc độ entropy $\overline H > C$. Khi đó mỗi mã nguồn-kênh độ dài $n \ge 1$, tách rời hay không, có sai số từ ít nhất là
$$ \frac{\overline H - C}{\log |\mathcal{V}|} - \frac1{n \log |\mathcal{V}|} . $$ {#eq:ccth-separation}
:::

::: proof
*Phần 1.* Chọn $\varepsilon > 0$ và $R$ với $H + \varepsilon \le R < C$. Gọi $T$ là tập các từ $v^n$ với $p(v^n) > 0$ và $|\frac1n \log \frac1{p(v^n)} - H| \le \varepsilon$. Mỗi từ trong $T$ có xác suất ít nhất là $2^{-n (H + \varepsilon)}$, nên $T$ có nhiều nhất $2^{n (H + \varepsilon)} \le 2^{nR}$ từ. Bộ mã hóa nguồn đánh số các từ của $T$, và gửi số 1 cho mỗi từ nằm ngoài $T$. Theo @thm:ccth-coding, tồn tại các mã $(n, M_n)$ với $M_n \ge 2^{nR}$ và các sai số lớn nhất $\mu_n \to 0$. Vậy có một từ mã cho mỗi số.

Nếu $V^n$ thuộc $T$ và bộ giải mã kênh đúng thì từ nhận được là đúng. Mã kênh có sai số không vượt quá $\mu_n$ với *mỗi* số. Vậy sai số từ không vượt quá
$$ \mathbb{P}(V^n \notin T) + \mu_n . $$ {#eq:ccth-separation-error}
Số hạng thứ nhất dần tới 0 theo giả thiết về nguồn.

*Phần 2.* Đặt $X^n = f(V^n)$, $\hat V^n = g(Y^n)$, và gọi $e$ là sai số từ. Khi đó $V^n \to X^n \to Y^n$ là một bộ ba Markov. Theo @thm:mutu-data-processing và @thm:cpty-n-letters, $I(V^n; Y^n) \le I(X^n; Y^n) \le nC$. Bất đẳng thức Fano (@thm:cnvs-fano) cho $|\mathcal{V}|^n$ từ có thể cho ta $H(V^n \mid Y^n) \le 1 + e \, n \log |\mathcal{V}|$. Theo @thm:aepr-rate-exists, $H(V^n) \ge n \overline H$. Kết hợp lại,
$$ n \overline H \le H(V^n) = I(V^n; Y^n) + H(V^n \mid Y^n) \le nC + 1 + e \, n \log |\mathcal{V}| . $$ {#eq:ccth-separation-chain}
Giải bất đẳng thức này theo $e$.
:::

Phần 1 cần các mã có sai số *lớn nhất* nhỏ, và đó là lý do ta đã loại bỏ các từ mã xấu. Các từ điển hình không có xác suất đúng bằng nhau. Nếu ta chỉ biết sai số trung bình, thì nhiễu có thể làm hỏng đúng những từ có xác suất lớn hơn.

Đối với các nguồn của Chương 4, số $H$ có cùng ý nghĩa trong cả hai phần. Với các chữ cái độc lập có cùng một phân phối, đó là entropy $H(V_1)$, và $\overline H = H(V_1)$. Với một xích Markov dừng tối giản, $H = \overline H$ là tốc độ entropy theo @thm:aepr-markov-aep và @thm:aepr-markov-rate. Trong các trường hợp này, chứng minh của ta là đầy đủ. Với mọi nguồn ergodic, phần 1 đúng theo @thm:aepr-smb, một định lý mà chúng tôi đã phát biểu không kèm chứng minh. Vậy đối với các nguồn này, phép thử đơn giản $\overline H < C$ hay $\overline H > C$ là đủ để quyết định, và với các từ dài, một mã chung không làm được điều gì mà các mã tách rời không làm được.

::: example ex:ccth-markov-source (Một bóng đèn qua một đường truyền có nhiễu)
Xích của @ex:aepr-chain đi từ 0 đến 1 với xác suất 0.1 và từ 1 đến 0 với xác suất 0.4. Tốc độ entropy của xích là 0.569. Kênh nhị phân đối xứng với nhiễu 0.05 có $C = 0.714$. Vậy một lần dùng kênh cho mỗi chữ cái là đủ.

Mã nguồn phải biết xích nhớ quá khứ như thế nào. Chữ cái 1 có tỉ lệ 0.2, và $h(0.2) = 0.722$. Một mã coi các chữ cái là độc lập cần 0.722 bit cho mỗi chữ cái. Số này lớn hơn $C$, và cách làm đó thất bại.

Với nhiễu 0.1, ta có $C = 0.531$, và ở đây $\log |\mathcal{V}| = 1$. Bây giờ mỗi phương pháp có sai số từ ít nhất là $0.0384 - \frac1n$.
:::

Định lý này là lý do vì sao một tệp đã nén có thể đi qua một đường truyền vô tuyến, một sợi dây hoặc một ổ đĩa. Người lập trình viết phần nén không hỏi đó là loại nào. Hai bên thống nhất với nhau về bit.

## Cái giá của sự tách

Định lý nói về các từ dài. Với các từ ngắn, một phương pháp chung có thể thắng, và đôi khi không mã hóa gì cả lại là tốt nhất.

::: example ex:ccth-uncoded (Bit cân đối không dùng mã)
Nguồn phát ra các bit cân đối, và kênh là kênh xóa với $\alpha = \frac12$. Vậy $H = 1 > C = \frac12$, và một số bit buộc phải bị mất. Bên nhận đánh dấu các bit mà mình không biết, và tất cả các bit khác phải chắc chắn đúng. Tính trung bình, có bao nhiêu bit được đánh dấu?

*Không mã nào làm tốt hơn một nửa.* Gọi $L$ là số bit được đánh dấu trong một từ gồm $n$ bit. Khi biết đầu ra, chỉ các bit được đánh dấu là bất định, nên $H(V^n \mid Y^n) \le \mathbb{E}(L)$. Nhưng $H(V^n \mid Y^n) = n - I(V^n; Y^n) \ge n - \frac n2$. Vậy $\mathbb{E}(L) \ge \frac n2$.

*Cách không dùng mã đạt được đúng số này.* Gửi nguyên từng bit, không mã hóa. Tính trung bình, $\frac n2$ bit bị mất, với mỗi $n$, ngay cả với $n = 1$. Không có độ trễ và không có bảng.

*Các mã tách rời với $n = 2$.* Mã nguồn giữ lại $k$ trong hai bit, và mã kênh gửi các bit được giữ như một số trong 2 lần dùng kênh. Bộ giải mã của mã kênh cho cả số đó hoặc không cho gì. Với $k = 0$, hai bit bị mất. Với $k = 1$, bit được giữ chỉ bị mất nếu cả hai lần dùng đều thất bại, nên trung bình có $1 + \frac14 = 1.25$ bit bị mất. Với $k = 2$, cả hai lần dùng phải thành công, và trung bình có $2 \cdot \frac34 = 1.5$ bit bị mất. Cách tốt nhất trong ba cách này làm mất 1.25 bit, còn cách không dùng mã làm mất 1 bit.
:::

Ở đây nguồn khớp với kênh do may mắn: kênh phá hủy các bit theo đúng cách được cho phép. Chương 11 xét sự mất mát như vậy một cách tổng quát, cùng với sự tách cho các nguồn không cần đến nơi một cách chính xác.

Đối với các mạng, sự tách có thể thất bại với mọi độ dài. Chúng tôi phát biểu một ví dụ của Thomas Cover, Abbas El Gamal và Masoud Salehi [@covergamalsalehi1980]. Hai bên gửi, mỗi bên có một bit, và cặp $(U, V)$ có phân phối đều trên $(0, 0)$, $(0, 1)$, $(1, 1)$. Bên nhận nhận được tổng của hai đầu vào dưới dạng một số 0, 1 hoặc 2. Nếu mỗi bên truyền bit của mình mà không dùng mã thì tổng cho biết chính xác cặp đó. Bây giờ tách hai việc. Cặp này có $\log 3 = 1.585$ bit, và các đầu vào độc lập cho bên nhận không quá 1.5 bit. Vậy cách làm tách rời thất bại. Chương 12 có các công cụ để tìm ra số 1.5.

::: check chk:ccth-separation
1. Một nguồn gồm các chữ cái độc lập có phân phối $(\frac12, \frac14, \frac18, \frac18)$. Có thể gửi nguồn này qua những kênh nhị phân đối xứng nào với một lần dùng cho mỗi chữ cái? Qua những kênh nào với ba lần dùng?
2. Trong phần 2, cho $|\mathcal{V}| = 2$, $\overline H = 0.9$ và $C = 0.5$. Tìm cận khi $n = 5$ và khi $n \to \infty$.
3. Vì sao trong phần 1, sai số trung bình của mã kênh là chưa đủ?
4. Trong @ex:ccth-uncoded, cho $\alpha = 0.1$. So sánh cách làm với $k = 2$ và cách làm không dùng mã khi $n = 2$.
:::
