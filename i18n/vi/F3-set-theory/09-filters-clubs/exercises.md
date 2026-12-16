---
title: Bài tập
source: content/F3-set-theory/09-filters-clubs/exercises.md
source_hash: "061189c9"
translator: agent
reviewed_by: ""
---

::: exercise exr:club-which-filters {level=1}
Họ nào sau đây các tập con của $\omega$ là bộ lọc, họ nào là iđêan, và họ nào không là cả hai? Với mỗi bộ lọc, hãy cho biết nó có phải là bộ lọc chính không.

1. Các tập chứa $3$.
2. Các tập hữu hạn.
3. Các tập chứa mỗi bội của $10$.
4. Các tập có ít nhất hai phần tử.
5. Các tập có phần bù có nhiều nhất ba phần tử.
:::

::: exercise exr:club-three-point {level=1}
Cho $S = \{a, b, c\}$.

1. Hãy liệt kê các siêu lọc trên $S$. Mỗi siêu lọc có bao nhiêu phần tử, và những siêu lọc nào chứa $\{a, b\}$?
2. Hãy chỉ ra rằng $\{\{a, b\}, \{a, c\}, \{b, c\}, \{a, b, c\}\}$ không phải là một bộ lọc. Tính chất nào của @def:club-filter không thỏa?
3. Có bao nhiêu bộ lọc trên $S$ chứa $\{a, b\}$?
:::

::: exercise exr:club-clubs-omega1 {level=1}
Tập nào sau đây là tập club trong $\omega_1$? Hãy nêu lý do cho mỗi câu trả lời.

1. $\{\alpha : \omega^\omega \le \alpha < \omega_1\}$.
2. $\{\omega \cdot \alpha + 1 : \alpha < \omega_1\}$.
3. Các số thứ tự giới hạn đếm được không phải là giới hạn của các số thứ tự giới hạn.
4. Các số epsilon nhỏ hơn $\omega_1$.
5. $\{\omega \cdot n : n \in \omega\} \cup \{\omega^2\}$.
:::

::: exercise exr:club-ultrafilter-char {level=2}
Cho $U$ là một bộ lọc trên $S$.

1. Hãy chứng minh rằng $U$ là một siêu lọc khi và chỉ khi, với mỗi phân hoạch của $S$ thành hữu hạn tập rời nhau $A_1, \dots, A_k$, có đúng một $A_i$ thuộc $U$.
2. Hãy suy ra phần 3 của @prop:club-ultrafilter-char từ phần 1.
3. Hãy chứng minh rằng nếu $U$ là một siêu lọc và $A \in U$ thì $\{B \cap A : B \in U\}$ là một siêu lọc trên $A$.
:::

::: exercise exr:club-finite-principal {level=2}
1. Hãy chứng minh rằng một bộ lọc $F$ là bộ lọc chính khi và chỉ khi giao của mọi phần tử của nó thuộc $F$.
2. Hãy tìm một bộ lọc không chính trên $\omega$ không phải là siêu lọc và không phải là bộ lọc Fréchet.
3. Hãy chứng minh rằng một siêu lọc không chính trên $S$ chứa mỗi tập con có phần bù hữu hạn của $S$.
:::

::: exercise exr:club-two-clubs {level=2}
1. Hãy chứng minh, không dùng @thm:club-club-filter, rằng giao của hai tập club $C$ và $D$ trong $\omega_1$ là một tập club. Hãy chọn các điểm $c_0 < d_0 < c_1 < d_1 < \dots$ lần lượt từ $C$ và $D$.
2. Cho $C$ là một tập club trong $\omega_1$. Hãy chứng minh rằng tập $C'$ các số thứ tự giới hạn $\alpha < \omega_1$ có $\sup(C \cap \alpha) = \alpha$ là một tập club, và rằng $C' \subseteq C$.
:::

::: exercise exr:club-stationary-unbounded {level=2}
Cho $\kappa$ là một bản số chính quy không đếm được.

1. Hãy chứng minh rằng mỗi tập con dừng của $\kappa$ không bị chặn.
2. Hãy chứng minh rằng các số thứ tự có độ đồng cuối $\omega_1$ tạo thành một tập dừng trong $\omega_2$.
3. Hãy suy ra rằng bộ lọc club trên $\omega_2$ không phải là một siêu lọc.
:::

::: exercise exr:club-ultralimit {level=2}
Cho $U$ là một siêu lọc trên $\omega$, và cho $(x_n)$ và $(y_n)$ là các dãy số thực bị chặn.

1. Hãy chứng minh rằng $\lim_U (x_n + y_n) = \lim_U x_n + \lim_U y_n$ và $\lim_U (x_n y_n) = \lim_U x_n \cdot \lim_U y_n$.
2. Hãy chứng minh rằng nếu $x_n \le y_n$ với mỗi $n$ thì $\lim_U x_n \le \lim_U y_n$.
3. Cho $U$ không chính. Hãy chứng minh rằng $\lim_U x_n = L$ mỗi khi $x_n \to L$ theo nghĩa thông thường, và tìm một dãy bị chặn có giới hạn theo $U$ phụ thuộc vào $U$.
:::

::: exercise exr:club-count-filters {level=2 compute=true}
Hãy dùng gói `examples/F3/filter`.

1. Hãy chạy @alg:club-filters và @alg:club-ultrafilters với $n \le 4$, và kiểm tra các số đếm $2^n - 1$ và $n$.
2. Hãy bỏ phép thử về giao khỏi @alg:club-filters. Bây giờ chương trình tìm được bao nhiêu họ với $n = 0, 1, 2, 3, 4$?
3. Hãy giải thích số đếm trong phần 2 với $n = 2$ bằng một danh sách các họ.
:::

::: exercise exr:club-ultrafilter-exists {level=3}
Hãy chứng minh lại @thm:club-ultrafilter-exists, dùng bổ đề Tukey (@prop:cho-tukey) thay cho bổ đề Zorn. Gọi $\mathcal{T}$ là tập các họ $\mathcal{B} \subseteq \mathcal{P}(S)$ sao cho $F \cup \mathcal{B}$ có tính chất giao hữu hạn. Hãy chỉ ra rằng $\mathcal{T}$ có đặc trưng hữu hạn, và rằng một phần tử tối đại $\mathcal{B}$ của $\mathcal{T}$ là một siêu lọc chứa $F$.
:::

::: exercise exr:club-ramsey {level=3}
1. Hãy chứng minh @thm:club-ramsey không dùng tiên đề chọn. Hãy dựng các tập vô hạn $X_0 \supseteq X_1 \supseteq \dots$ và các điểm $h_k = \min X_k$, trong đó $X_{k+1}$ là một tập vô hạn các $m \in X_k$ với $m > h_k$ trên đó $c(h_k, m)$ là hằng. Sau đó hãy dùng các màu của các $h_k$.
2. Hãy chứng minh định lý cho các phép tô màu với $r$ màu, với mỗi $r \ge 2$.
3. Hãy suy ra rằng mỗi dãy các số thực đôi một khác nhau có một dãy con đơn điệu.
:::

::: exercise exr:club-fodor {level=3}
Cho $\kappa$ là một bản số chính quy không đếm được, và cho $S \subseteq \kappa$ không phải là tập dừng. Hãy chứng minh rằng có một hàm lùi $f$ trên $S$ sao cho $\{\alpha \in S : f(\alpha) = \gamma\}$ bị chặn với mỗi $\gamma$. Vậy chiều ngược lại của @thm:club-fodor đúng. Hãy dùng một tập club $C$ rời với $S$, và đặt $f(\alpha) = \sup(C \cap \alpha)$.
:::

::: exercise exr:club-ulam {level=3}
Cho $\lambda$ là một bản số vô hạn. Hãy chứng minh rằng không có siêu lọc không chính nào trên $\lambda^+$ chứa giao của mỗi họ gồm nhiều nhất $\lambda$ phần tử của nó. Hãy làm theo chứng minh của @thm:club-ulam, với các đơn ánh $f_\beta : \beta \to \lambda$ với $\beta < \lambda^+$.
:::

::: exercise exr:club-tarski {level=4 source=tarski1930}
Bài báo năm 1930 của Tarski có tên “A contribution to the theory of measure” [@tarski1930]. Nó chứa chứng minh đầu tiên của bổ đề siêu lọc. Hãy tìm phát biểu tương ứng với @thm:club-ultrafilter-exists, và viết nó bằng ngôn ngữ của chương này. Chứng minh dùng dạng nào của tiên đề chọn, và nó so sánh thế nào với chứng minh bằng bổ đề Zorn?
:::

::: exercise exr:club-fodor-paper {level=4 source=fodor1956}
Hãy đọc ghi chú năm 1956 của Fodor về các hàm lùi [@fodor1956]. Hãy viết định lý chính của ông bằng ngôn ngữ của chương này. Giả thiết của ông về tập so sánh thế nào với “tập dừng”, và chứng minh của ông so sánh thế nào với chứng minh của @thm:club-fodor bằng giao chéo?
:::

::: exercise exr:club-ulam-paper {level=4 source=ulam1930}
Hãy đọc bài báo năm 1930 của Ulam về độ đo trong lý thuyết tập hợp tổng quát [@ulam1930]. Hãy tìm ma trận của @thm:club-ulam, và kết luận mà ông rút ra cho các tập có lực lượng $\aleph_1$. Ông đặt những giả thiết nào lên độ đo, và ông có xét các độ đo nhận giá trị khác $0$ và $1$ không?
:::

::: exercise exr:club-ramsey-paper {level=4 source=ramsey1930}
Hãy đọc bổ đề về phép tô màu trong bài báo “On a problem of formal logic” của Ramsey [@ramsey1930]. Hãy phát biểu dạng vô hạn và dạng hữu hạn của nó. Dạng vô hạn khác @thm:club-ramsey thế nào, và vì sao Ramsey cần định lý này cho một câu hỏi trong logic?
:::
