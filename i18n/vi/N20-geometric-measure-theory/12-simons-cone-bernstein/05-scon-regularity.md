---
title: "Định lý chính quy"
source: content/N20-geometric-measure-theory/12-simons-cone-bernstein/05-scon-regularity.md
source_hash: "7ddfb4a0"
translator: agent
reviewed_by: ""
---

Ta đến với định lý chính của cuốn sách này. Hai kết quả của Chương 11 đưa tính chính quy của mọi tập cực tiểu hóa về một câu hỏi về nón. Mục 12.4 trả lời câu hỏi đó.

Ta nhắc lại các nón của Chương 11. Một *nón cực tiểu hóa kỳ dị* trong $\mathbb{R}^k$ là một tập cực tiểu hóa chu vi $C$ trong $\mathbb{R}^k$ đồng thời là một nón có đỉnh $0$ và có $0 \in \operatorname{sing} C$.

::: proposition prop:scon-no-cone (Không có nón kỳ dị dưới số chiều tám) {lean="none: Mathlib has no sets of finite perimeter"}
Với $2 \le k \le 7$, không có nón cực tiểu hóa kỳ dị nào trong $\mathbb{R}^k$.
:::

::: proof
Giả sử có một nón như vậy, và gọi $k$ là số chiều nhỏ nhất có một nón cực tiểu hóa kỳ dị $C$. Theo @prop:mnsr-cones-low, ta có $k \ge 4$.

*Đỉnh là điểm kỳ dị duy nhất.* Không $\mathbb{R}^j$ nào với $2 \le j < k$ có một nón cực tiểu hóa kỳ dị. Vậy @thm:mnsr-dimension-reduction áp dụng được với $N = k$ cho tập cực tiểu hóa $C$ trong $\mathbb{R}^k$: tập $\operatorname{sing} C$ là rời rạc. Nó cũng là một nón. Nếu nó chứa một điểm $x \ne 0$, nó sẽ chứa tia đi qua $x$, và tia này không rời rạc. Vậy $\operatorname{sing} C = \{0\}$.

*Phần còn lại là phẳng.* Đặt $M = \operatorname{reg} C$, tức là biên của $C$ bỏ đi $0$. Nó khác rỗng, vì nếu không thì $1_C$ sẽ là hằng hầu khắp nơi, và biên sẽ là rỗng. Tập $\Sigma = M \cap S^{k-1}$ là compact. Pháp tuyến của $M$ tại một điểm $x$ trực giao với $x$, nên $\Sigma$ là một siêu mặt trơn của mặt cầu, và $M$ là nón trên nó. Theo @prop:scon-minimizer-stable, $M$ là một siêu mặt cực tiểu ổn định. Vì $4 \le k \le 7$, @thm:scon-stable-cones cho $M = P \setminus \{0\}$ với một siêu phẳng $P$.

*Mâu thuẫn.* Biên của $C$ là $P$. Trên mỗi phía mở trong hai phía của $P$, hàm $1_C$ là hằng hầu khắp nơi. Hai hằng số khác nhau, vì nếu không thì biên sẽ là rỗng. Vậy $C$ là một nửa không gian, sai khác một tập có độ đo không, và $0$ là một điểm chính quy. Điều này mâu thuẫn với $0 \in \operatorname{sing} C$.
:::

::: theorem thm:scon-regularity (Tính chính quy của các tập cực tiểu hóa chu vi) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $n \ge 2$, và cho $E$ là một tập cực tiểu hóa chu vi trong một tập mở $U \subset \mathbb{R}^n$. Đại diện của $E$ được chọn sao cho biên của nó là giá của $\lvert D 1_E \rvert$.

1. Nếu $n \le 7$, biên của $E$ trong $U$ là một siêu mặt thuộc lớp $C^\infty$, và $E$ nằm ở một phía của nó ở gần mỗi điểm.
2. Nếu $n = 8$, tập kỳ dị $\operatorname{sing} E$ là đóng trong $U$ và không có điểm giới hạn nào trong $U$. Vậy mỗi tập con compact của $U$ chỉ chứa hữu hạn điểm kỳ dị.
3. Nếu $n \ge 9$, số chiều Hausdorff của $\operatorname{sing} E$ không quá $n - 8$.

Trong mọi trường hợp, phần còn lại của biên trong $U$ là một siêu mặt cực tiểu ổn định thuộc lớp $C^\infty$, hoặc là rỗng.
:::

::: proof
Theo @prop:scon-no-cone, giả thiết của @thm:mnsr-dimension-reduction đúng với $N = 8$. Ba trường hợp $n < N$, $n = N$ và $n > N$ của định lý đó là ba khẳng định. Với $n \le 7$, tập kỳ dị là rỗng, nên mọi điểm biên trong $U$ là chính quy, và đây là khẳng định 1. Câu cuối cùng là @prop:scon-minimizer-stable.
:::

@fig:scon-singular cho thấy cận cho số chiều.

::: figure fig:scon-singular {fig=n20-scon-singular width=0.8}
Cận cho số chiều của tập kỳ dị của một tập cực tiểu hóa chu vi trong $\mathbb{R}^n$. Với $n \le 7$, tập này là rỗng. Từ $n = 8$ trở đi, cận là $n - 8$. Bản thân biên có số chiều $n - 1$, nên hiệu luôn là $7$.
:::

Định lý này có một danh sách tác giả dài: De Giorgi và Reifenberg cho các kết quả chính quy đầu tiên, Fleming, De Giorgi, Almgren và Simons cho các nón, và Federer cho số chiều của tập kỳ dị [@dephilippispaolini2009; @fleming1962; @degiorgi1965; @almgren1966; @simons1968; @federer1970]. Ta hãy điểm lại phần nào của chứng minh làm việc gì.

- Định lý về độ dôi nhỏ (@thm:mnsr-epsilon) nói rằng một biên gần phẳng trong một hình cầu thì trơn trong một hình cầu nhỏ hơn. Vậy một điểm kỳ dị là một điểm mà ở đó không ảnh phóng to nào trông phẳng.
- Tính đơn điệu và tính compact (@thm:mnsr-cones) biến các ảnh phóng to tại một điểm thành các nón cực tiểu hóa.
- Phép giảm số chiều loại bỏ mọi điểm kỳ dị của nón trừ đỉnh.
- Tính ổn định và đồng nhất thức Simons loại bỏ đỉnh, với $n \le 7$.

::: example ex:scon-soap (Những gì định lý không nói tới)
Ba nửa mặt phẳng gặp nhau dọc theo một đường thẳng dưới các góc $120°$ là một mô hình của màng xà phòng. Chúng kỳ dị dọc theo một đường thẳng trong $\mathbb{R}^3$. Điều này không mâu thuẫn với @thm:scon-regularity: ba nửa mặt phẳng không phải là biên của *một* tập $E$, vì ba miền gặp nhau tại đường thẳng. Định lý cũng nói về diện tích nhỏ nhất trong mọi tập, chứ không nói về các mặt chỉ là dừng. Nón trên $S^1 \times S^1$ trong $\mathbb{R}^4$ là dừng và kỳ dị.
:::

Khẳng định cho $n = 8$ mạnh hơn “số chiều không quá $0$”, vì một tập có số chiều $0$ có thể không đếm được hoặc trù mật. Mục tiếp theo cho thấy con số $8$ không thể cải thiện được.

::: check chk:scon-regularity
1. Vì sao chứng minh lấy số chiều nhỏ nhất có một nón kỳ dị?
2. Định lý nói gì về độ đo $\mathcal{H}^{n-7}(\operatorname{sing} E)$ với $n \ge 9$?
3. Cho $E$ là một tập cực tiểu hóa trong $\mathbb{R}^8$ và là một nón có đỉnh $0$. Chứng minh rằng $\operatorname{sing} E \subset \{0\}$.
:::
