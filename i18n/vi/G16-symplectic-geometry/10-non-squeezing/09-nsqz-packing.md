---
title: "Thêm về các hình cầu"
source: content/G16-symplectic-geometry/10-non-squeezing/09-nsqz-packing.md
source_hash: "591c9d8e"
translator: agent
reviewed_by: ""
---

Định lý không nén được là định lý đầu tiên trong nhiều định lý về các phép nhúng hình cầu. Mục này phát biểu một vài định lý trong số đó mà không chứng minh. Trong bốn chiều, các câu trả lời chứa những con số mà không ai có thể đoán được từ thể tích.

## Hai hình cầu trong một hình cầu

::: definition def:nsqz-packing (Phép xếp hình cầu) {lean="none: Mathlib has no symplectic embeddings"}
Cho $(M, \omega)$ là một đa tạp symplectic có số chiều $2n$. Một **phép xếp hình cầu symplectic** của $M$ là một họ hữu hạn các phép nhúng symplectic $\varphi_i \colon B^{2n}(r_i) \to M$ có các ảnh rời nhau. Với $M = B^{2n}(R)$, *tỉ lệ* của nó là $\sum_ir_i^{2n}/R^{2n}$. Một *phép xếp đầy bởi $k$ hình cầu bằng nhau* tồn tại nếu cận trên đúng của các tỉ lệ với $k$ hình cầu bằng nhau là $1$.
:::

Tỉ lệ là phần thể tích mà các ảnh lấp đầy, vì các ánh xạ symplectic giữ nguyên thể tích. Vậy nó nhiều nhất là $1$. Đây là *cận theo thể tích*.

::: theorem thm:nsqz-two-balls (Hai hình cầu, được phát biểu) {lean="none: Mathlib has no symplectic embeddings"}
Nếu có một phép xếp symplectic của $B^{2n}(R)$ bởi hai hình cầu có các bán kính $r_1$ và $r_2$, thì $r_1^2 + r_2^2 \le R^2$.
:::

Định lý này là của Gromov [@gromov1985]. Với $n = 1$, nó là cận theo thể tích. Với $n \ge 2$, nó mạnh hơn nhiều. Hai hình cầu bằng nhau thỏa mãn $r^2 \le \frac12R^2$, nên tỉ lệ của chúng nhiều nhất là $2 \cdot 2^{-n} = 2^{1 - n}$. Trong số chiều $4$, chúng lấp đầy nhiều nhất một nửa thể tích.

## Các con số trong bốn chiều

::: theorem thm:nsqz-packing-numbers (Các hình cầu bằng nhau trong $B^4$, được phát biểu) {lean="none: Mathlib has no symplectic embeddings"}
Bảng sau cho cận trên đúng của các tỉ lệ của $B^4(1)$ mà $k$ hình cầu bằng nhau lấp đầy. Với mỗi $k \ge 9$, cận trên đúng này là $1$.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| tỉ lệ | $1$ | $\frac12$ | $\frac34$ | $1$ | $\frac45$ | $\frac{24}{25}$ | $\frac{63}{64}$ | $\frac{288}{289}$ | $1$ |
| cận trên đúng của $r^2$ | $1$ | $\frac12$ | $\frac12$ | $\frac12$ | $\frac25$ | $\frac25$ | $\frac38$ | $\frac6{17}$ | $\frac13$ |
:::

McDuff và Polterovich tìm ra các con số với $k \le 9$ vào năm 1994, và Biran chứng minh câu cuối vào năm 1997 [@mcduffpolterovich1994; @biran1997]. Một bài tổng quan của Hutchings có bảng này [@hutchings2011b]. Các chứng minh biến các hình cầu thành các điểm của một mặt phức, và các mặt cầu chỉnh hình đi qua các điểm này cho các cận. @fig:nsqz-packing cho thấy một hình cầu dưới dạng một tam giác, và các tỉ lệ.

::: example ex:nsqz-packing-check (Hai cận giải thích được gì)
Với $k$ hình cầu bằng nhau bán kính $r$ trong $B^4(1)$, tỉ lệ là $kr^4$. Với $k = 7$, bảng cho $7 \cdot \frac9{64} = \frac{63}{64}$, và với $k = 8$, bảng cho $8 \cdot \frac{36}{289} = \frac{288}{289}$. Định lý hai hình cầu cho $r^2 \le \frac12$ với $k \ge 2$, nên tỉ lệ nhiều nhất là $\frac k4$. Điều này giải thích vì sao các số trong bảng không lớn hơn với $k = 2, 3, 4$. Với $k = 5$, cận $\frac54$ yếu hơn cận theo thể tích, và giá trị đúng $\frac45$ nằm dưới cả hai. Vậy năm hình cầu biết một hạn chế mà không hai hình cầu nào trong số đó thấy được.
:::

::: figure fig:nsqz-packing {fig=g16-nsqz-packing width=0.95}
(a) Hình cầu $B^4(1)$ dưới dạng tam giác $x_1 + x_2 < 1$ với $x_j = |z_j|^2$. Diện tích trong tam giác tỉ lệ với thể tích. Bốn tam giác có kích thước của ảnh của một hình cầu với $r^2 = \frac12$. (b) Các tỉ lệ với $k = 1$ đến $9$. Đường nét đứt là cận theo thể tích, và các đoạn ngắn là cận $\frac k4$.
:::

@fig:nsqz-packing (b) cho thấy rằng các hạn chế trở nên yếu khi có nhiều hình cầu và không còn nữa từ $k = 9$ trở đi. Trong số chiều $2n \ge 6$, trong một thời gian dài người ta biết ít hơn. Một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố một câu trả lời đầy đủ [@openai2026cc]. Cho trước các hình cầu đóng có các bán kính $r_i$. Bản thảo nói rằng chúng có các phép nhúng symplectic rời nhau vào hình cầu mở $B^{2n}(R)$ khi và chỉ khi $\sum r_i^{2n} < R^{2n}$ và $r_i^2 + r_j^2 < R^2$ với $i \ne j$. Như vậy hai cận của mục này sẽ là những cận duy nhất. Bản thảo chưa được bình duyệt khi ta viết những dòng này.

## Di chuyển một hình cầu

Cho $n \ge 2$ và $R > 0$. *Bức tường có lỗ* là siêu phẳng $\{ q_n = 0 \}$ trong $\mathbb{R}^{2n}$ bỏ đi hình cầu mở của nó bán kính $R$ quanh $0$. Bức tường không chia tách $\mathbb{R}^{2n}$.

::: theorem thm:nsqz-camel (Con lạc đà symplectic, được phát biểu) {lean="none: Mathlib has no symplectic isotopies"}
Cho $\varphi_t$ với $0 \le t \le 1$ là một đường trơn các vi phôi symplectic của $\mathbb{R}^{2n}$, và cho $B$ là một hình cầu đóng bán kính $r$. Giả sử không $\varphi_t(B)$ nào cắt bức tường, $\varphi_0(B)$ nằm trong $\{ q_n < 0 \}$, và $\varphi_1(B)$ nằm trong $\{ q_n > 0 \}$. Khi đó $r \le R$.
:::

Tên gọi đến từ câu ngạn ngữ về con lạc đà và lỗ kim. Định lý thường được cho là của Eliashberg và Gromov [@eliashberggromov1991], và Viterbo đưa ra một chứng minh khác [@viterbo1992]. Ta lấy phát biểu từ một bài báo của Allais [@allais2018]. Một đường các ánh xạ chỉ giữ nguyên thể tích có thể đưa một hình cầu có kích thước bất kỳ qua lỗ.

::: theorem thm:nsqz-ball-isotopy (Các phép nhúng của một hình cầu trong bốn chiều, được phát biểu) {lean="none: Mathlib has no symplectic embeddings"}
Cho $r < R$. Hai phép nhúng symplectic bất kỳ của hình cầu đóng bán kính $r$ vào $B^4(R)$ có thể nối với nhau bằng một đường liên tục gồm các phép nhúng như vậy.
:::

Đây là một định lý của McDuff [@mcduff1991b]. Vậy không có hình cầu nào bị thắt nút trong một hình cầu bốn chiều. @cor:hflw-ball-isotopy là một phát biểu tương tự trong mỗi số chiều, nhưng ở đó các hình cầu có thể di chuyển qua toàn bộ $\mathbb{R}^{2n}$.

## Ba loại câu trả lời

Bảng sau so sánh ba loại ánh xạ: các phép nhúng trơn, các phép nhúng giữ nguyên thể tích, và các phép nhúng symplectic. Cho $n \ge 2$. Mỗi ô là một điều kiện cần đối với các bán kính. Trong ba hàng đầu, nó cũng là điều kiện đủ.

| Bài toán | Trơn | Thể tích | Symplectic |
|---|---|---|---|
| $B^{2n}(r)$ vào $B^{2n}(R)$ | không có | $r \le R$ | $r \le R$ |
| $B^{2n}(r)$ vào $Z(R)$ | không có | không có | $r \le R$ |
| $B^{2n}(r)$ vào $\{ q_1^2 + q_2^2 < R^2 \}$ | không có | không có | không có |
| hai hình cầu vào $B^{2n}(R)$ | không có | $r_1^{2n} + r_2^{2n} \le R^{2n}$ | $r_1^2 + r_2^2 \le R^2$ |

Hàng thứ hai là chủ đề của chương này. Hàng thứ ba là @prop:nsqz-flexible. Trong Chương 11, các ellipsoid thay chỗ các hình cầu, và ở đó các câu trả lời có nhiều cấu trúc hơn.

::: check chk:nsqz-packing
1. Có thể xếp hai hình cầu bán kính $.8$ và $.7$ vào $B^4(1)$ hay không? Cận theo thể tích có loại trừ điều đó không?
2. Tính tỉ lệ thể tích với $k = 6$ từ giá trị lớn nhất của $r^2$ trong bảng.
3. Định lý hai hình cầu nói gì về hai hình cầu bằng nhau trong $B^{2n}(1)$ khi $n$ lớn?
:::
