---
title: "Một mẫu có thể dạy ta điều gì"
source: content/P8-high-dimensional-probability/09-vc-dimension/08-vcu-learning.md
source_hash: "7065c850"
translator: agent
reviewed_by: ""
---

Cho mỗi $f \in \mathcal{F}$ là chi phí của một quyết định có thể có. Ta muốn một quyết định có chi phí trung bình $Pf$ nhỏ, nhưng ta chỉ biết mẫu. Quy tắc tự nhiên là chọn một quyết định tốt nhất trên mẫu. Luật đều cho biết quy tắc này tốt đến mức nào.

::: proposition prop:vcu-learning (Quyết định tốt nhất trên mẫu) {lean="none: Mathlib không có luật đều cho một lớp hàm số"}
Cho $\mathcal{F}$ thỏa mãn quy tắc về cận trên đúng, cho $\eta \ge 0$, và cho $\hat f \in \mathcal{F}$ phụ thuộc vào mẫu sao cho $P_N \hat f \le \inf_{f \in \mathcal{F}} P_N f + \eta$. Khi đó với mọi mẫu
$$ P \hat f \le \inf_{f \in \mathcal{F}} Pf + 2 \sup_{f \in \mathcal{F}} \lvert P_N f - Pf \rvert + \eta . $$ {#eq:vcu-learning}
Nếu $P \hat f$ là một biến ngẫu nhiên thì $\mathbb{E} \, P\hat f \le \inf_{f \in \mathcal{F}} Pf + 2R_N(\mathcal{F}) + \eta$.
:::

Trong $P \hat f$, kỳ vọng lấy theo một điểm mới, với hàm mà mẫu này đã chọn. Một hàm tốt nhất có thể không tồn tại, trên mẫu cũng như đối với $P$, nên mệnh đề cho phép một sai số $\eta$. Với $\eta > 0$, có một cách chọn đo được: lấy hàm đủ tốt đầu tiên trong một danh sách của lớp con đếm được.

::: proof
Cho $\Delta$ là cận trên đúng trong @eq:vcu-learning. Với mỗi $f \in \mathcal{F}$
$$ P \hat f \le P_N \hat f + \Delta \le P_N f + \eta + \Delta \le Pf + \eta + 2 \Delta , $$
và lấy cận dưới đúng theo $f$, ta được khẳng định thứ nhất. Với khẳng định thứ hai, ta dùng $P \hat f \le P_N \hat f + \sup_g (Pg - P_N g) \le P_N f + \eta + \sup_g (Pg - P_N g)$ rồi lấy kỳ vọng. Ở đây $\mathbb{E} P_N f = Pf$, và kỳ vọng của cận trên đúng không vượt quá $2R_N(\mathcal{F})$ theo @thm:vcu-symmetrization cho lớp các hàm $-g$, vì các dấu $-\varepsilon_i$ có cùng phân phối với các dấu $\varepsilon_i$.
:::

::: example ex:vcu-rule (Nửa mặt phẳng tốt nhất)
Dữ liệu là các cặp độc lập $(X_i, Y_i)$ có phân phối $P$ trên $\mathbb{R}^2 \times \{0, 1\}$, trong đó $X_i$ có hàm mật độ. Một tập $A$ là một quy tắc: quy tắc này trả lời $1$ trên $A$ và trả lời $0$ ở ngoài $A$. Chi phí của quy tắc là $f_A(x, y) = 1$ nếu $\mathbf{1}_A(x) \ne y$, và $0$ nếu không, nên $P f_A$ là xác suất sai của quy tắc. Với một mẫu cố định, vectơ các chi phí $f_A(X_i, Y_i)$ được xác định khi biết $(\mathbf{1}_A(X_i))_i$. Vậy với tất cả các nửa mặt phẳng, có nhiều nhất $c(N)$ vectơ, trong đó $c(N)$ lấy từ @eq:vcu-count. Như trong @eq:vcu-one-sided, nửa mặt phẳng tốt nhất trên $N = 10000$ điểm có xác suất sai mà, tính trung bình, lớn hơn xác suất sai của nửa mặt phẳng tốt nhất đối với $P$ nhiều nhất là $2 \sqrt{2 \log c(N)/N} < 0.122$. Điều này đúng với mọi phân phối $P$ như vậy.
:::

Với một lớp có số chiều vô cực, lập luận này không cho một cận nào đúng với mọi phân phối, theo @thm:vcu-characterization. C12 (Toán học của học máy) nghiên cứu câu hỏi về những gì có thể học được.

## Một tập hữu hạn cắt mọi tập lớn

Với một tập có $P(A) \ge \varepsilon$, một mẫu gồm $N$ điểm không cắt tập này, nghĩa là không có điểm nào thuộc tập này, với xác suất không vượt quá $(1 - \varepsilon)^N \le e^{-\varepsilon N}$. Với cả một lớp, cái giá phải trả là một lôgarit.

::: proposition prop:vcu-net (Các điểm trong mọi tập lớn) {lean="none: Mathlib không có số chiều VC của một lớp vô hạn"}
Cho $\mathcal{A}$ thỏa mãn quy tắc về cận trên đúng và có số chiều VC hữu hạn $d \ge 1$. Cho $P$ là một phân phối trên $S$, $0 < \varepsilon \le 1$ và
$$ N \ge \frac{80 \, d}{\varepsilon} \log \frac2\varepsilon . $$ {#eq:vcu-net-size}
Khi đó, ngoại trừ một biến cố có xác suất không vượt quá $\frac12$, một mẫu gồm $N$ điểm cắt mọi $A \in \mathcal{A}$ có $P(A) \ge \varepsilon$. Nói riêng, có một tập gồm nhiều nhất $N$ điểm cắt tất cả các tập này.
:::

Một tập như vậy được gọi là một $\varepsilon$-lưới của lớp. Tập này không phải là một lưới theo nghĩa của @def:rmn-covering, trong đó các hình cầu quanh các điểm phủ một không gian mêtric. Số điểm không phụ thuộc vào độ lớn của $S$ hay của $\mathcal{A}$. Với $\varepsilon = 0.01$ và các hình chữ nhật trong mặt phẳng ($d = 4$), @eq:vcu-net-size đòi hỏi $169547$ điểm, và hằng số $80$ còn xa mới là tốt nhất.

Nếu dùng luật đều, ta cần một sai số nhỏ hơn $\varepsilon$, tức là cần khoảng $\varepsilon^{-2}$ điểm. Chứng minh (@exr:vcu-net) lại dùng một mẫu thứ hai. Nếu mẫu thứ nhất không cắt $A$ và mẫu thứ hai có $h$ điểm trong $A$ thì việc đổi chỗ theo các dấu ngẫu nhiên đưa cả $h$ điểm vào mẫu thứ hai với xác suất chỉ là $2^{-h}$.

::: check chk:vcu-learning
1. Cho $\mathcal{F}$ gồm các chi phí của $M$ quy tắc, với $0 \le f \le 1$. Hãy chặn $\mathbb{E} \, P \hat f - \min_f Pf$ khi $\eta = 0$.
2. Cho $\mathcal{A}$ gồm mọi tập con hữu hạn của $[0, 1]$, được dùng làm các quy tắc, cho $X_i$ có phân phối đều trên $[0, 1]$, và luôn có $Y_i = 1$. Quy tắc nào tốt nhất trên mẫu, và xác suất sai của quy tắc đó là bao nhiêu?
3. Với các đoạn $[a, b]$ trong $[0, 1]$ và phân phối đều, hãy cho một tập gồm nhiều nhất $1/\varepsilon$ điểm cắt mọi đoạn có độ dài ít nhất là $\varepsilon$.
:::
