---
title: "Người chạy của Zeno"
source: content/S20-sequences-and-series/10-infinite-sums/01-inf-zeno.md
source_hash: "2de6f540"
translator: agent
reviewed_by: ""
---

Khoảng 2500 năm trước, nhà tư tưởng Hy Lạp Zeno xứ Elea đặt ra những câu hỏi về chuyển động mà đến nay vẫn còn mang tên riêng. Cuốn sách của ông đã bị thất lạc, và ta biết các câu hỏi của ông chủ yếu qua Aristotle và những người viết sau ông [@huggett2024]. Mục này phát biểu hai câu hỏi trong số đó và biến chúng thành các câu hỏi về tổng.

## Người chạy và các nửa quãng đường

Câu hỏi thứ nhất là Dichotomy, nghĩa là “cắt làm đôi”. Một người chạy muốn vượt qua một đường chạy có độ dài 1. Aristotle thuật lại lập luận theo dạng này: người chạy “phải đến được điểm giữa đường trước khi đến được đích” [@huggett2024, section 3.1]. Trước khi chạy xong nửa sau, người chạy phải chạy được một nửa của nó, tức là $\frac14$. Rồi một nửa phần còn lại, $\frac18$, và cứ thế. Vậy cuộc chạy gồm vô hạn phần:
$$ \frac12 + \frac14 + \frac18 + \frac1{16} + \dots $$
Zeno hỏi làm thế nào một người chạy có thể hoàn thành vô hạn việc trong một thời gian hữu hạn. Với ông, câu trả lời dường như là người chạy không bao giờ đến đích.

Hãy cộng các phần lần lượt từng phần một. Gọi $S_n$ là tổng của $n$ phần đầu tiên. Chương 8 đã chứng minh trong @prop:dmn-halves rằng
$$ S_n = \frac12 + \frac14 + \dots + \frac1{2^n} = 1 - \frac1{2^n}. $$

| $n$ | 1 | 2 | 3 | 4 | 10 | 20 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $S_n$ | $0.5$ | $0.75$ | $0.875$ | $0.9375$ | $0.99902\dots$ | $0.99999904\dots$ |
| khoảng cách $1 - S_n$ | $\frac12$ | $\frac14$ | $\frac18$ | $\frac1{16}$ | $\frac{1}{1024}$ | $\frac{1}{1\,048\,576}$ |

Không tổng $S_n$ nào bằng 1, vì khoảng cách $\frac1{2^n}$ không bao giờ bằng 0. Nhưng khoảng cách giảm đi một nửa ở mỗi bước. Sau 10 phần, nó nhỏ hơn một phần nghìn, và sau 20 phần, nó nhỏ hơn một phần triệu. Các tổng $S_n$ ổn định gần 1, theo nghĩa của Chương 1: với mọi dải quanh 1, dù hẹp đến đâu, các tổng đi vào dải và ở lại trong đó.

## Achilles và con rùa

Câu hỏi thứ hai có một người chạy nhanh, Achilles, và một con rùa chậm. Achilles chạy với vận tốc $10$ m/s và con rùa đi với vận tốc $1$ m/s. Con rùa xuất phát ở phía trước $10$ m. Zeno lập luận rằng Achilles không bao giờ đuổi kịp con rùa. Khi Achilles đến chỗ con rùa xuất phát, con rùa đã đi tiếp. Khi ông đến chỗ mới đó, con rùa lại đã đi tiếp, và cứ thế mãi không dừng [@huggett2024, section 3.2].

Hãy tính thời gian của mỗi chặng. Achilles chạy $10$ m đầu tiên trong $1$ s. Trong giây đó, con rùa đi được $1$ m, và Achilles chạy hết mét này trong $0.1$ s. Trong thời gian đó, con rùa đi được $0.1$ m, quãng này Achilles chạy mất $0.01$ s. Mỗi chặng mất $\frac1{10}$ thời gian của chặng trước nó. Tổng thời gian là
$$ 1 + 0.1 + 0.01 + 0.001 + \dots $$

::: example ex:inf-achilles (Thời gian của cuộc đuổi)
$n$ chặng đầu tiên tạo thành một tổng của cấp số nhân với $a = 1$ và $r = \frac1{10}$. Theo @thm:gsm-sum, chúng mất
$$ S_n = 1 \cdot \frac{1 - 0.1^n}{1 - 0.1} = \frac{10}{9}\left(1 - \frac1{10^n}\right) \text{ s}. $$
Vậy $S_1 = 1$, $S_2 = 1.1$, $S_3 = 1.11$ và $S_4 = 1.111$. Khoảng cách $\frac{10}{9} - S_n = \frac{10}{9 \cdot 10^n}$ bị chia cho 10 ở mỗi chặng, nên các tổng ổn định gần $\frac{10}{9}$ s.

Đại số cho cùng thời gian đó chỉ trong một dòng. Sau $t$ giây, Achilles ở vị trí $10t$ m và con rùa ở vị trí $10 + t$ m. Họ gặp nhau khi $10t = 10 + t$, tức là tại $t = \frac{10}{9}$ s $\approx 1.11$ s, ở vị trí $\frac{100}{9}$ m $\approx 11.1$ m (@fig:inf-achilles).
:::

::: figure fig:inf-achilles {fig=s20-inf-achilles width=0.65}
Vị trí của Achilles (đường dốc) và của con rùa (đường thoải) theo thời gian. Các chấm đánh dấu điểm cuối của các chặng đầu tiên, tại các thời điểm $1$, $1.1$ và $1.11$ s. Chúng dồn về phía điểm gặp nhau tại $t = \frac{10}{9}$ s.
:::

@fig:inf-achilles cho thấy vì sao lập luận của Zeno không ngăn được Achilles. Vô hạn chặng đều xảy ra trước thời điểm $\frac{10}{9}$ s.

## Một tổng không có điểm kết thúc có nghĩa là gì?

Bây giờ ta đã gặp hai tổng không có điểm kết thúc, $\frac12 + \frac14 + \dots$ và $1 + 0.1 + 0.01 + \dots$. Ta không thể cộng tất cả các số hạng, vì không có số hạng cuối cùng. Nhưng ta có thể cộng $n$ số hạng đầu tiên với mỗi $n$, và xem xét danh sách các tổng hữu hạn này. Trong cả hai ví dụ, danh sách ổn định gần một số, và số đó là độ dài của cuộc chạy hoặc thời gian của cuộc đuổi.

Không phải mọi tổng không có điểm kết thúc đều như vậy. Tổng $1 + 1 + 1 + \dots$ lớn vượt mọi số. Tổng $1 - 1 + 1 - 1 + \dots$ cho các tổng hữu hạn $1, 0, 1, 0, \dots$, các tổng này không bao giờ ổn định. Mục tiếp theo biến ý tưởng “các tổng hữu hạn ổn định gần một số” thành một định nghĩa, và các mục sau đó nghiên cứu các trường hợp chúng không ổn định.

::: check chk:inf-zeno
1. Viết năm tổng đầu tiên $S_1, \dots, S_5$ của $\frac12 + \frac14 + \frac18 + \dots$ dưới dạng phân số.
2. Từ $n$ nào trở đi thì khoảng cách $1 - S_n$ nhỏ hơn $0.0001$?
3. Một con rùa xuất phát ở phía trước Minh $20$ m, Minh chạy với vận tốc $10$ m/s. Con rùa đi với vận tốc $1$ m/s. Viết thời gian của ba chặng đầu tiên của cuộc đuổi, và tìm thời điểm Minh đuổi kịp con rùa.
4. Viết sáu tổng hữu hạn đầu tiên của $2 - 2 + 2 - 2 + \dots$. Chúng có ổn định gần một số không?
:::
