---
title: Đáp án bài kiểm tra cột mốc
source: content/G1-topology/99-back/03-g1-milestone-answers.md
source_hash: "2a25fb37"
translator: agent
reviewed_by: ""
---

Đây là đáp án của @sec:g1-milestone-check. Sau mỗi đáp án, phần trong ngoặc nêu tên các mục cần đọc lại. Một chứng minh đúng khác cũng được chấp nhận.

## Không gian, ánh xạ và các phép dựng

1. Có. Các tập của $\mathcal{T}$ tạo thành một xích, nên mỗi hợp và mỗi giao của chúng là một trong chúng, và $\emptyset$ cùng $X$ thuộc $\mathcal{T}$. Các tập đóng là các phần bù $X$, $\{ b, c \}$, $\{ c \}$ và $\emptyset$. Bao đóng của $\{ b \}$ là tập đóng nhỏ nhất chứa $b$, tức là $\{ b, c \}$. Phần trong của $\{ a, c \}$ là tập mở lớn nhất nằm trong nó, tức là $\{ a \}$. (@sec:tsp-axioms và @sec:tsp-closed.)
2. Các khoảng $[x, x + 1)$ phủ $\mathbb{R}$. Giao của $[a, b)$ và $[c, d)$ là rỗng hoặc là khoảng $[\max(a, c), \min(b, d))$, nên tiêu chuẩn cơ sở được thỏa. Mỗi khoảng mở $(a, b)$ là hợp của các khoảng $[x, b)$ với $a < x < b$, nên tôpô Sorgenfrey mịn hơn. Ánh xạ $x \mapsto -x$ không liên tục: nghịch ảnh của tập mở $[0, 1)$ là $(-1, 0]$, và không có khoảng $[0, \varepsilon)$ nào nằm trong $(-1, 0]$. (@sec:tsp-bases và @sec:tmap-continuity.)
3. Ánh xạ $f$ liên tục và là toàn ánh, và $f(s) = f(t)$ với $s \ne t$ chỉ xảy ra khi $\{ s, t \} = \{ 0, 1 \}$. Không gian $[0, 1]$ compact và $S^1$ là một không gian Hausdorff, nên $f$ là một ánh xạ đóng, do đó là một ánh xạ thương. Theo tính chất phổ dụng của thương, $f$ cho một song ánh liên tục từ $[0, 1]/{\sim}$ lên $S^1$. Thương là compact, nên song ánh này là một phép đồng phôi. (@sec:spq-quotients và @sec:tcpt-hausdorff.)
4. Trong tôpô tích thì có: một dãy hội tụ khi và chỉ khi mỗi tọa độ hội tụ, và mỗi tọa độ $1/n$ dần tới $0$. Trong tôpô hộp thì không: hộp $\prod_k (-1/k, 1/k)$ là một lân cận của $0$, và $x_n$ không nằm trong nó, vì tọa độ thứ $n$ của nó là $1/n$. (@sec:spq-products và @sec:tych-statement.)

## Các tính chất của không gian

5. Cho $h \colon [0, 1) \to (0, 1)$ là một phép đồng phôi. Nó thu hẹp thành một phép đồng phôi từ $(0, 1)$ lên $(0, 1) \setminus \{ h(0) \}$. Không gian thứ nhất liên thông. Không gian thứ hai là hợp của hai khoảng mở khác rỗng rời nhau, nên nó không liên thông. Đây là một mâu thuẫn. (@sec:tcon-connected và @sec:tcon-invariants.)
6. Cho $f \colon X \to Y$ là một song ánh như vậy, và cho $F \subseteq X$ là tập đóng. Khi đó $F$ compact, $f(F)$ compact, và một tập con compact của một không gian Hausdorff là tập đóng. Vậy $f$ là một ánh xạ đóng, và ánh xạ ngược của nó liên tục. Ánh xạ đồng nhất từ $[0, 1]$ với tôpô thông thường lên $[0, 1]$ với tôpô thô là liên tục và song ánh, và nó không phải là một phép đồng phôi. (@sec:tcpt-hausdorff.)
7. Đó là $\mathbb{N} \cup \{ \infty \}$, trong đó các tập mở chứa $\infty$ là các tập có phần bù hữu hạn. Ánh xạ $n \mapsto 1/n$, $\infty \mapsto 0$ là một phép đồng phôi lên $\{ 1/n : n \ge 1 \} \cup \{ 0 \}$. Với $\mathbb{Q}$, một lân cận của $\infty$ có dạng $\mathbb{Q}^* \setminus K$ với $K$ compact. Một lân cận $U$ của $0$ rời với lân cận đó thì nằm trong $K$. Một tập con compact của $\mathbb{Q}$ có phần trong rỗng, nên không có $U$ như vậy, và $0$ và $\infty$ không có các lân cận rời nhau. (@sec:tcpt-local.)
8. Mặt phẳng là khả li, vì $\mathbb{Q}^2$ trù mật, và đường chéo phụ $\{ (x, -x) \}$ của nó là tập đóng với tôpô không gian con rời rạc, có $\mathfrak{c}$ điểm. Bổ đề Jones nói rằng trong một không gian chuẩn tắc khả li, một tập như vậy có ít hơn $\mathfrak{c}$ điểm. Vậy mặt phẳng không chuẩn tắc, và tích của hai không gian chuẩn tắc có thể không chuẩn tắc. (@sec:sax-normal và @sec:sax-products.)
9. Trong một không gian chuẩn tắc, với hai tập đóng rời nhau $A$ và $B$, có một ánh xạ liên tục $f \colon X \to [0, 1]$ với $f = 0$ trên $A$ và $f = 1$ trên $B$. Các tập $f^{-1}([0, 1/3])$ và $f^{-1}([2/3, 1])$ đóng và rời nhau. Chúng chứa các tập mở $f^{-1}([0, 1/3))$ và $f^{-1}((2/3, 1])$, và hai tập mở này chứa $A$ và $B$. (@sec:ury-lemma.)

## Sự hội tụ và cột mốc

10. Một dãy $(\alpha_n)$ các số thứ tự đếm được có cận trên đúng đếm được $\alpha < \omega_1$. Khi đó $(\alpha, \omega_1]$ là một lân cận của $\omega_1$ không chứa số hạng nào của dãy. Thứ tự của $[0, \omega_1)$ làm nó thành một tập định hướng, và lưới $x_\alpha = \alpha$ hội tụ tới $\omega_1$: mỗi lân cận chứa một khoảng $(\beta, \omega_1]$, và $x_\alpha$ nằm trong khoảng đó với mọi $\alpha > \beta$. (@sec:fil-sequences và @sec:fil-nets.)
11. Một không gian compact khi và chỉ khi mỗi siêu lọc trên nó hội tụ. Cho $\mathcal{U}$ là một siêu lọc trên $\prod_i X_i$ với mỗi $X_i$ compact. Mỗi ảnh $p_i(\mathcal{U})$ là một siêu lọc trên $X_i$, nên nó hội tụ tới một $x_i$ nào đó. Một bộ lọc trên một tích hội tụ tới $x$ khi và chỉ khi mỗi ảnh của nó hội tụ tới $x_i$. Vậy $\mathcal{U}$ hội tụ tới $x = (x_i)$, và tích là compact. Chứng minh dùng ảnh của các siêu lọc và sự hội tụ trong một tích. (@sec:fil-ultrafilters, @sec:tych-statement và @sec:tych-proof.)
12. Tiêu chuẩn của Câu 11 dùng bổ đề siêu lọc, rằng mỗi bộ lọc nằm trong một siêu lọc, và bổ đề này suy ra từ bổ đề Zorn. Chứng minh cũng chọn một giới hạn $x_i$ trong mỗi nhân tử. Định lý Kelley nói rằng định lý Tychonoff kéo theo tiên đề chọn. Với các không gian Hausdorff compact, giới hạn là duy nhất, nên chứng minh không phải chọn giới hạn, và trường hợp đó tương đương với bổ đề siêu lọc, một nguyên lý yếu hơn tiên đề chọn. (@sec:tych-choice.)

## Mêtric và không gian các ánh xạ

13. Một không gian khả mêtric khả li thì thỏa tiên đề đếm được thứ hai. Đường thẳng Sorgenfrey khả li và không thỏa tiên đề đếm được thứ hai, nên nó không khả mêtric. Vậy trong định lý mêtric hóa Urysohn, giả thiết “thỏa tiên đề đếm được thứ hai” không thể thay bằng “thỏa tiên đề đếm được thứ nhất và khả li”, kể cả với một không gian chính quy. (@sec:metz-question, @sec:metz-urysohn và @sec:sax-countability.)
14. Các số vô tỉ là giao của các tập mở $\mathbb{R} \setminus \{ q \}$ với $q \in \mathbb{Q}$, một tập $G_\delta$ của không gian đầy đủ $\mathbb{R}$, nên chúng khả mêtric đầy đủ. Nếu $\mathbb{Q} = \bigcap_n U_n$ với $U_n$ mở, thì mỗi $U_n$ trù mật. Cùng với các tập mở trù mật $\mathbb{R} \setminus \{ q \}$, chúng tạo thành một họ đếm được các tập mở trù mật có giao rỗng, trái với định lý Baire. (@sec:cplt-gdelta và @sec:cplt-baire.)
15. Với $f, g \in C(X, \mathbb{R}^n)$, ánh xạ $H(x, t) = (1 - t) f(x) + t g(x)$ là một đồng luân, nên $t \mapsto H_t$ là một đường đi từ $f$ tới $g$. Có: họ này bị chặn từng điểm bởi $1$, và $|\sin(y + c) - \sin(x + c)| \le |y - x|$, nên nó đồng liên tục, và định lý Ascoli cho một bao đóng compact. (@sec:fsp-evaluation và @sec:fsp-ascoli.)
