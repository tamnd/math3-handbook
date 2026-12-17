---
title: "Các bài toán dẫn tới phương trình bậc hai"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/04-zp-problems.md
source_hash: "52dd072a"
translator: agent
reviewed_by: ""
---

Nhiều bài toán về số, diện tích và chuyển động dẫn tới phương trình bậc hai. Phương pháp luôn như nhau. Ta đặt tên cho đại lượng chưa biết, viết các dữ kiện của bài toán thành một phương trình, và giải nó bằng cách phân tích thành nhân tử. Cuối cùng, ta quay lại bài toán: một phương trình bậc hai có thể có hai nghiệm, và bài toán có thể nhận một nghiệm, cả hai, hoặc không nghiệm nào.

## Số

::: example ex:zp-consecutive
Tích của hai số nguyên liên tiếp là 156. Tìm hai số đó.

Gọi hai số là $n$ và $n + 1$. Khi đó $n(n + 1) = 156$, nên $n^2 + n - 156 = 0$. Ta cần hai số có tích $-156$ và tổng 1. Vì $156 = 12 \cdot 13$, nên đó là 13 và $-12$:
$$ (n + 13)(n - 12) = 0. $$
Vậy $n = 12$ hoặc $n = -13$. Nếu hai số phải dương, thì chúng là 12 và 13. Nếu cho phép số âm, thì $-13$ và $-12$ là đáp số thứ hai, vì $(-13) \cdot (-12) = 156$.
:::

Hai nghiệm thuộc về bài toán, không chỉ thuộc về phương trình. Hãy đọc lại câu hỏi để quyết định nghiệm nào trả lời được câu hỏi.

## Diện tích

::: example ex:zp-frame
Một bức tranh rộng 30 cm và cao 20 cm. Một khung có cùng bề rộng ở cả bốn cạnh bao quanh nó. Bức tranh và khung cùng nhau chiếm 1200 xăng-ti-mét vuông. Khung rộng bao nhiêu?

Gọi bề rộng của khung là $x$ cm. Bức tranh cùng với khung rộng $30 + 2x$ cm và cao $20 + 2x$ cm (@fig:zp-frame), nên
$$ (30 + 2x)(20 + 2x) = 1200. $$
Khai triển vế trái: $600 + 100x + 4x^2 = 1200$. Vậy $4x^2 + 100x - 600 = 0$. Chia hai vế cho 4, một bước an toàn vì 4 là một số khác 0:
$$ x^2 + 25x - 150 = 0, \qquad (x + 30)(x - 5) = 0. $$
Vậy $x = 5$ hoặc $x = -30$. Một bề rộng là số dương, nên khung rộng 5 cm. Thử lại: $40 \cdot 30 = 1200$.
:::

::: figure fig:zp-frame {fig=s15-zp-frame width=0.6}
Một bức tranh 30 cm nhân 20 cm trong một khung rộng $x$ cm. Hình chữ nhật bên ngoài có kích thước $30 + 2x$ cm nhân $20 + 2x$ cm.
:::

::: example ex:zp-paths
Một mảnh ruộng dài 20 m và rộng 15 m. Hai lối đi thẳng có cùng bề rộng cắt ngang nó, mỗi lối song song với một cạnh. Phần còn lại của mảnh ruộng, 234 mét vuông, là cỏ. Các lối đi rộng bao nhiêu?

Gọi bề rộng của các lối đi là $x$ m. Các lối đi chia phần cỏ thành bốn mảnh. Ở hình (b) của @fig:zp-paths, ta đẩy bốn mảnh lại sát nhau. Chúng tạo thành một hình chữ nhật dài $20 - x$ m và rộng $15 - x$ m. Vậy
$$ (20 - x)(15 - x) = 234. $$
Khai triển: $300 - 35x + x^2 = 234$, nên $x^2 - 35x + 66 = 0$. Ta cần hai số có tích 66 và tổng $-35$: đó là $-2$ và $-33$. Vậy
$$ (x - 2)(x - 33) = 0, $$
và $x = 2$ hoặc $x = 33$. Một lối đi rộng 33 m thì rộng hơn cả mảnh ruộng, nên ta loại nghiệm này. Các lối đi rộng 2 m. Thử lại: $18 \cdot 13 = 234$.
:::

::: figure fig:zp-paths {fig=s15-zp-paths width=0.75}
(a) Hai lối đi rộng $x$ m cắt ngang một mảnh ruộng 20 m nhân 15 m. (b) Bốn mảnh cỏ, khi đẩy lại sát nhau, tạo thành một hình chữ nhật $20 - x$ m nhân $15 - x$ m.
:::

Trong ví dụ này, cả hai nghiệm đều dương, nhưng vẫn chỉ một nghiệm trả lời được bài toán. Phương trình không biết rằng lối đi nằm trong mảnh ruộng. Ta phải đưa sự kiện này trở lại ở cuối.

## Chuyển động

Khi bạn ném một quả bóng thẳng lên trên, nó đi lên, chậm dần, dừng lại trong chốc lát ở điểm cao nhất, rồi rơi trở xuống. Các sách vật lý cho độ cao của nó bằng một đa thức bậc hai theo thời gian. Với một quả bóng rời tay với vận tốc 20 mét mỗi giây, một mô hình đơn giản cho độ cao sau $t$ giây là
$$ h = 20t - 5t^2 $$
mét phía trên bàn tay. Số 5 là một nửa của 10, một giá trị làm tròn của gia tốc của một vật rơi gần bề mặt Trái Đất. Giá trị thật gần bằng 9.8 mét mỗi giây mỗi giây, và ta dùng 10 để các số được nhỏ.

::: example ex:zp-throw
Khi nào quả bóng của mô hình ở độ cao 15 m phía trên bàn tay? Khi nào nó trở lại bàn tay?

Với câu hỏi thứ nhất, $20t - 5t^2 = 15$. Chuyển mọi hạng tử sang vế phải, để hệ số của $t^2$ dương: $5t^2 - 20t + 15 = 0$. Chia cho 5:
$$ t^2 - 4t + 3 = 0, \qquad (t - 1)(t - 3) = 0. $$
Vậy $t = 1$ hoặc $t = 3$ (@fig:zp-throw). Cả hai nghiệm đều trả lời câu hỏi: quả bóng ở độ cao 15 m sau 1 giây, trên đường đi lên, và một lần nữa sau 3 giây, trên đường rơi xuống.

Với câu hỏi thứ hai, $h = 0$, nên $20t - 5t^2 = 0$, và $5t(4 - t) = 0$. Vậy $t = 0$ hoặc $t = 4$. Nghiệm 0 là thời điểm quả bóng rời tay, và nghiệm 4 là thời điểm nó trở lại.
:::

::: figure fig:zp-throw {fig=s15-zp-throw width=0.55}
Độ cao $h = 20t - 5t^2$ của quả bóng. Nó bằng 15 m tại $t = 1$ và $t = 3$, cao nhất tại $t = 2$, và trở lại bàn tay tại $t = 4$.
:::

@fig:zp-throw biểu diễn hai câu hỏi. Đường thẳng $h = 15$ gặp đường cong hai lần. Đỉnh của đường cong ở $t = 2$, chính giữa 1 và 3. Đây không phải là ngẫu nhiên: theo @eq:zp-sum-of-roots, hai nghiệm có tổng $-\frac{b}{a} = 4$, và Chương 9 chỉ ra rằng đỉnh luôn nằm chính giữa chúng.

::: pitfall pit:zp-forget-problem (Quay lại bài toán)
Các nghiệm của phương trình chưa phải là đáp số. Với mỗi nghiệm, hãy hỏi xem nó có phù hợp với bài toán không: độ dài và thời gian là số dương, và một lối đi không rộng hơn mảnh ruộng của nó. Sau đó viết đáp số bằng lời, kèm theo đơn vị.
:::

::: check chk:zp-problems
1. Một hình chữ nhật có diện tích 40 mét vuông, và chiều dài của nó hơn chiều rộng 3 m. Tìm các cạnh của nó.
2. Tổng của một số và bình phương của nó là 42. Tìm mọi số như vậy.
3. Trong mô hình $h = 20t - 5t^2$, khi nào quả bóng ở độ cao 20 m phía trên bàn tay?
:::
