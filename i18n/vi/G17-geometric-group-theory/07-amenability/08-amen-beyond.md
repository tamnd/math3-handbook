---
title: "Không chỉ có các nhóm con tự do"
source: content/G17-geometric-group-theory/07-amenability/08-amen-beyond.md
source_hash: "9878eaef"
translator: agent
reviewed_by: ""
---

Một nhóm con tự do có hạng $2$ làm cho một nhóm không amenable (@cor:amen-free-subgroup). Đó có phải là lý do duy nhất không? Năm 1957, Day ghi nhận rằng điều này chưa được biết [@day1957], và ngày nay câu hỏi này được gọi là bài toán von Neumann-Day. Các kết quả của mục này được phát biểu mà không chứng minh, kèm theo nguồn của chúng.

## Các nhóm tuyến tính

Với các nhóm ma trận, câu trả lời là có.

::: theorem thm:amen-tits (Định lý Tits về hai khả năng, phát biểu mà không chứng minh)
Cho $K$ là một trường, và cho $G$ là một nhóm con của $GL(n, K)$. Giả sử $G$ hữu hạn sinh hoặc $K$ có đặc số $0$. Khi đó có đúng một trong hai điều sau xảy ra:

1. Nhóm $G$ có một nhóm con giải được có chỉ số hữu hạn;
2. Nhóm $G$ chứa một nhóm tự do có hạng $2$.
:::

Tits chứng minh điều này vào năm 1972 [@tits1972]. Druţu và Kapovich đưa ra một chứng minh cho các nhóm hữu hạn sinh trong [@drutukapovich2018, Theorem 15.3]. Họ bỏ điều kiện này khi đặc số là $0$ trong Định lý 15.23 của cuốn đó. Hai trường hợp loại trừ nhau theo @cor:amen-solvable và @cor:amen-free-subgroup. Vậy một nhóm như trong định lý là amenable khi và chỉ khi ta ở trường hợp 1. Cần phải có một điều kiện nào đó. Cho $K$ là một trường vô hạn có đặc số $p$ mà mỗi phần tử của nó nằm trong một trường con hữu hạn. Khi đó $GL(2, K)$ là một hợp của các nhóm hữu hạn như trong @thm:amen-closure, nên nó là amenable. Nhưng nó không có nhóm con giải được nào có chỉ số hữu hạn, vì nó chứa các nhóm $SL(2, k)$ với những trường hữu hạn $k$ lớn tùy ý.

## Các nhóm không có nhóm con tự do

Khi xét tất cả các nhóm, câu trả lời là không. Các ví dụ đầu tiên xuất hiện vào khoảng năm 1980.

- Olshanskii dựng các nhóm vô hạn mà mỗi nhóm con thực sự đều là cyclic, và chứng tỏ rằng một số nhóm trong đó không amenable [@olshanskii1980]. Một nhóm tự do có hạng $2$ có những nhóm con thực sự không cyclic, nên các nhóm này không chứa nhóm tự do nào như vậy.
- Adian xét các nhóm Burnside tự do $B(m, n)$, tức là các nhóm lớn nhất có $m$ phần tử sinh mà trong đó $x^n = 1$ với mọi $x$. Chúng không amenable khi $m \geq 2$ và $n \geq 665$ lẻ [@adian1983]. Mọi phần tử đều có cấp hữu hạn, nên không có nhóm con tự do nào.
- Monod tìm ra những ví dụ có thể mô tả trong vài dòng [@monod2013].

::: theorem thm:amen-monod (Monod, phát biểu mà không chứng minh)
Cho $H$ là nhóm các phép đồng phôi của $\mathbb{R}$ gồm hữu hạn mảnh $x \mapsto \frac{px + q}{rx + s}$ với các số thực $p, q, r, s$ và $ps - qr = 1$. Khi đó $H$ không amenable, và nó không có nhóm con tự do nào có hạng $2$.
:::

Theo @prop:amen-local, một nhóm con hữu hạn sinh nào đó của $H$ cũng không amenable. Theo @thm:amen-tits, không nhóm nào trong số này là một nhóm ma trận trên một trường có đặc số $0$.

*Nhóm Thompson $F$.* Đây là nhóm các phép đồng phôi tăng của $[0, 1]$ gồm hữu hạn đoạn tuyến tính. Các hệ số góc của chúng là lũy thừa của $2$, và các điểm gãy nằm tại những phân số $m/2^k$. Nhóm này hữu hạn sinh, nó không amenable sơ cấp [@cannonfloydparry1996, Theorem 4.10], và nó không có nhóm con tự do nào có hạng $2$ [@brinsquier1985]. Trong hơn bốn mươi năm, việc $F$ có amenable hay không là một câu hỏi mở, và đã có những khẳng định theo cả hai hướng nhưng không đứng vững. Một bản thảo của OpenAI từ tháng 9 năm 2026 khẳng định rằng $F$ không amenable [@openai2026thompson]. Kim và Lodha [@kimlodha2026] và Juschenko [@juschenko2026] viết các phiên bản ngắn hơn của lập luận này. Các văn bản này đều chưa được bình duyệt, và ta chưa kiểm tra các chứng minh.

## Một nhóm tự do di chuyển các điểm một ít

Câu hỏi có câu trả lời khẳng định nếu ta đòi hỏi ít hơn một nhóm con. Một nhóm con $F_2$ của $G$ tác động lên tập $G$ bởi $x \mapsto xg^{-1}$. Tác động này là tự do, và mỗi phần tử di chuyển mọi điểm cùng một khoảng cách bị chặn $|g|$. Whyte chứng tỏ rằng những tác động như vậy vẫn tồn tại khi không có nhóm con nào như thế [@whyte1999].

::: theorem thm:amen-whyte (Whyte, phát biểu mà không chứng minh)
Cho $G$ là một nhóm hữu hạn sinh vô hạn với một mêtric từ. Khi đó $G$ không amenable khi và chỉ khi nhóm tự do $F_2$ có một tác động tự do lên tập $G$ sao cho với mỗi $w \in F_2$, các khoảng cách $d(x, wx)$ với $x \in G$ bị chặn.
:::

Một chiều suy ra từ các định lý của ta. Giả sử $F_2$ tác động theo cách này. Chọn một điểm $x_0$ trong mỗi quỹ đạo, nên mỗi điểm của quỹ đạo là $wx_0$ với đúng một từ rút gọn $w$. Đặt $\varphi(wx_0) = w'x_0$, trong đó $w'$ là $w$ bỏ đi chữ cái đầu tiên, và $\varphi(x_0) = x_0$. Khi đó $w' = s^{-1}w$ với một chữ cái $s$, nên $\varphi$ di chuyển mỗi điểm một khoảng cách bị chặn. Ánh xạ này nhận mỗi giá trị ít nhất ba lần. Theo @thm:amen-two-to-one, $G$ không amenable. Chiều kia lại dùng bổ đề hôn nhân. Druţu và Kapovich phát biểu định lý này cho các đồ thị trong [@drutukapovich2018, Theorem 18.10]. Dạng ban đầu nói về các không gian mêtric rời rạc đều có hình học bị chặn. Một không gian như vậy không amenable khi và chỉ khi có thể chia nó thành các bản sao của cây của $F_2$, với cùng một hằng số biến dạng cho mọi bản sao.

::: check chk:amen-beyond
1. Có nhóm amenable nào có một nhóm con là một trong các nhóm của Adian không?
2. Nhóm $SL(2, \mathbb{Z})$ không amenable. Trường hợp nào của @thm:amen-tits đúng với nhóm tất cả các ma trận tam giác trên trong $GL(n, \mathbb{R})$?
3. Với $G = \mathbb{Z}$, hãy chứng tỏ trực tiếp rằng một tác động như trong @thm:amen-whyte không tồn tại.
:::
