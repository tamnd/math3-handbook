---
title: "Giá trị lớn nhất"
source: content/C7-combinatorial-optimization/09-submodular-functions/08-subm-maximization.md
source_hash: "acd0fa51"
translator: agent
reviewed_by: ""
---

Một chuỗi cửa hàng được phép mở hai cửa hàng. Cửa hàng A sẽ phục vụ các ô phố 1 và 2, cửa hàng B phục vụ các ô phố 1 và 3, và cửa hàng C phục vụ các ô phố 2 và 4. Hai cửa hàng nào phục vụ nhiều ô phố nhất? Chuỗi lấy cửa hàng tốt nhất trước. Cả ba đều phục vụ hai ô phố, nên giả sử đó là A. Khi đó B và C mỗi cửa hàng thêm một ô phố, và kết quả là ba ô phố. Nhưng B và C cùng nhau phục vụ cả bốn. Cách chọn tham lam đạt $\tfrac34$ giá trị tối ưu.

Đây là do kém may mắn, hay còn có thể tệ hơn? Tổng quát, cho $f$ là một hàm dưới môđun đơn điệu với $f(\emptyset) = 0$, và cho $k \ge 1$ là một số nguyên. Ta tìm một tập có nhiều nhất $k$ phần tử và có giá trị lớn nhất. Số ô phố được phục vụ là một hàm như vậy, theo @ex:subm-families. Với mỗi hàm dưới môđun, ta tìm được giá trị nhỏ nhất một cách nhanh chóng. Giá trị lớn nhất lại là chuyện khác.

::: proposition prop:subm-coverage-hard (Bài toán phủ là khó) {lean="none: cần tính NP-đầy đủ của bài toán phủ đỉnh"}
Cho trước các tập hữu hạn $C_1, \dots, C_n$ và các số nguyên $k$ và $t$, có $k$ tập nào trong số đó mà hợp của chúng có ít nhất $t$ phần tử không? Bài toán quyết định này là [[np-complete|NP-đầy đủ]].
:::

::: proof
Bài toán thuộc NP, vì $k$ tập ấy là một chứng chỉ mà ta kiểm tra bằng cách đếm. Ta quy dẫn bài toán phủ đỉnh về nó, và bài toán phủ đỉnh là NP-đầy đủ theo @cor:ckl-clique-cover. Cho trước một đồ thị $G$ với các đỉnh $1, \dots, n$ và một số $k \le n$. Gọi $C_v$ là tập các cạnh có một đầu là $v$, và đặt $t = \lvert E(G) \rvert$. Khi đó $k$ tập trong số này có hợp với $t$ phần tử khi và chỉ khi mỗi cạnh có một đầu nằm trong $k$ đỉnh ấy. Điều này nói rằng $k$ đỉnh ấy tạo thành một phủ đỉnh.
:::

Vì thế ta tìm một tập mà ta chứng minh được rằng nó đạt một phần nào đó của giá trị tối ưu, như trong Mục 1.6. *Cách chọn tham lam* bắt đầu với $S_0 = \emptyset$. Ở bước $i$, nó thêm vào $S_{i-1}$ một phần tử $e \notin S_{i-1}$ có $f(S_{i-1} + e)$ lớn nhất, và gọi kết quả là $S_i$. Nó dừng sau $k$ bước, hoặc sớm hơn nếu không còn phần tử nào.

::: theorem thm:subm-greedy-max (Nemhauser, Wolsey và Fisher: cách chọn tham lam) {lean="none: không có trong Mathlib; được các phép thử Go kiểm tra"}
Cho $f$ là một hàm dưới môđun đơn điệu trên các tập con của $E$ với $f(\emptyset) = 0$ và $\lvert E \rvert = n$. Cho $1 \le k \le n$, và gọi $\operatorname{opt}$ là giá trị $f(S)$ lớn nhất với $\lvert S \rvert \le k$. Cách chọn tham lam thỏa mãn
$$ \operatorname{opt} - f(S_i) \le \Bigl( 1 - \frac1k \Bigr)^i \operatorname{opt} \qquad (0 \le i \le k) . $$ {#eq:subm-greedy-rate}
Nói riêng, $f(S_k) \ge \bigl( 1 - (1 - \tfrac1k)^k \bigr) \operatorname{opt} \ge (1 - \tfrac1e) \operatorname{opt}$. Cách chọn này hỏi nhiều nhất $kn$ câu hỏi, và với mỗi câu hỏi nó làm một số không đổi các bước khác.
:::

::: proof
Cho $O$ là một tập với $\lvert O \rvert \le k$ và $f(O) = \operatorname{opt}$. Gọi $o_1, \dots, o_m$ là các phần tử của $O \setminus S_i$, nên $m \le k$. Vì $f$ đơn điệu, $f(O) \le f(S_i \cup O)$. Thêm lần lượt các phần tử $o_1, \dots, o_m$ vào $S_i$. Theo @prop:subm-diminishing, giá trị tăng thêm của $o_j$ không vượt quá giá trị tăng thêm của nó đối với $S_i$, một tập nhỏ hơn. Với $i < k$, giá trị này không vượt quá $f(S_{i+1}) - f(S_i)$, theo cách chọn tham lam. Vậy
$$ \operatorname{opt} \le f(S_i) + \sum_{j=1}^{m} \bigl( f(S_i + o_j) - f(S_i) \bigr) \le f(S_i) + k \bigl( f(S_{i+1}) - f(S_i) \bigr) . $$ {#eq:subm-greedy-step}
Bước cuối dùng $f(S_{i+1}) - f(S_i) \ge 0$. Đặt $d_i = \operatorname{opt} - f(S_i)$. Khi đó @eq:subm-greedy-step nói rằng $d_i \le k (d_i - d_{i+1})$, nên $d_{i+1} \le (1 - \tfrac1k) d_i$. Với $d_0 = \operatorname{opt}$, điều này cho @eq:subm-greedy-rate. Từ $1 + t \le e^t$ với $t = -\tfrac1k$, ta được $(1 - \tfrac1k)^k \le e^{-1}$.

Có nhiều nhất $k$ bước, mỗi bước có nhiều nhất $n$ câu hỏi. Với mỗi câu trả lời, ta so sánh nó với câu trả lời tốt nhất cho đến lúc đó. Vậy cách chọn này dừng.
:::

Với $k = 2$, cận là $1 - \tfrac14 = \tfrac34$, và chuỗi với ba cửa hàng ở trên đạt đúng cận này. Khi $k$ tăng, cận giảm đến $1 - \tfrac1e = 0.632\dots$ @fig:subm-greedy-max cho thấy một ví dụ trong đó cách chọn tham lam tốt hơn cận của nó nhiều.

::: figure fig:subm-greedy-max {fig=c7-subm-greedy-max width=0.8}
Phần của giá trị tối ưu còn thiếu sau $i$ bước. Đường nét liền là cách chọn tham lam cho mười địa điểm của Mục 9.9 với $k = 6$. Đường nét đứt là cận $(5/6)^i$, và đường nét chấm là độ cao $1/e$.
:::

Chứng minh không cần cách chọn tham lam tìm được phần tử *tốt nhất* ở mỗi bước. Nếu mỗi bước đạt ít nhất $\alpha$ lần giá trị tăng thêm tốt nhất, thì @eq:subm-greedy-step có $k/\alpha$ ở chỗ của $k$, và kết quả là $1 - e^{-\alpha}$. Điều này có ích khi các giá trị lấy từ các ước lượng.

## Một thuật toán khác có thể làm tốt hơn không?

Ta phát biểu ba câu trả lời kèm nguồn, và không chứng minh nào của tập sách này dùng chúng.

- *Với các câu hỏi.* Nemhauser và Wolsey chứng minh năm 1978 rằng $1 - \tfrac1e$ là hệ số tốt nhất có thể đối với mọi phương pháp có số câu hỏi về $f$ bị chặn bởi một đa thức [@nemhauserwolsey1978].
- *Với các tập cho trước.* Trong một bài toán phủ, ta thấy được các tập chứ không chỉ các câu trả lời. Nhưng ở đây cũng vậy, với mỗi $\varepsilon > 0$, không có thuật toán đa thức nào đạt $1 - \tfrac1e + \varepsilon$ nếu $\mathrm{P} \neq \mathrm{NP}$. Feige chứng minh điều này năm 1998 [@feige1998].
- *Không đơn điệu.* Với các lát cắt, và với các hàm $f \ge 0$ khác không đơn điệu, tìm tập tốt nhất trong *mọi* tập con đã là một vấn đề. Một tập ngẫu nhiên lấy mỗi phần tử với xác suất $\tfrac12$ đạt trung bình ít nhất $\tfrac14$ giá trị tối ưu (@exr:subm-random-quarter). Feige, Mirrokni và Vondrák chứng minh điều này, và họ cho thấy rằng một hệ số trên $\tfrac12$ cần số câu hỏi theo hàm mũ [@feigemirrokni2011]. Chính hệ số $\tfrac12$ thì đạt được, và Buchbinder và Feldman đạt được nó mà không dùng số ngẫu nhiên [@buchbinderfeldman2018].

Bài toán khó ở Mục 1.6 cũng thuộc về đây. Bài toán phủ đỉnh yêu cầu tìm ít đỉnh chạm vào mọi cạnh, còn bài toán phủ yêu cầu chạm vào nhiều cạnh bằng ít đỉnh. Một số $k$ cố định không phải là giới hạn có ích duy nhất: nếu các phần tử có chi phí và có một ngân sách, thì chỉ cần thay đổi nhỏ là cách chọn tham lam vẫn có một hệ số không đổi (@exr:subm-costs).

::: check chk:subm-maximization
1. Cách chọn tham lam với $k = 3$ đã đạt giá trị 19. Theo định lý, giá trị tối ưu lớn nhất có thể là bao nhiêu?
2. Cho $f$ là hàm môđun với các tọa độ ít nhất bằng 0. Cách chọn tham lam tốt đến mức nào?
3. Bất đẳng thức nào trong chứng minh sai nếu $f$ không đơn điệu?
4. Cho $f$ là hàm hạng của một matroid có hạng $r$, và cho $k = r$. Cách chọn tham lam tìm được gì?
:::
