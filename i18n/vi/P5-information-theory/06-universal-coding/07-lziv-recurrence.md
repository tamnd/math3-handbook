---
title: "Thời gian cho tới khi một từ quay lại"
source: content/P5-information-theory/06-universal-coding/07-lziv-recurrence.md
source_hash: "22d09bdc"
translator: agent
reviewed_by: ""
---

Phương pháp năm 1977 không có danh sách các cụm [@zivlempel1977]. Phương pháp này tìm từ tiếp theo trong phần văn bản đã có, và gửi khoảng cách tới vị trí tìm thấy từ này. Ta phải nhìn lại bao xa? Một từ hiếm thì ở xa và một từ thường gặp thì ở gần. Vậy khoảng cách cho ta biết xác suất, mà không cần đếm.

## Bổ đề Kac

Trước hết ta theo dõi một chữ cái riêng lẻ. Cho $X_1, X_2, \ldots$ là một nguồn dừng, và gọi $R$ là số $r \ge 1$ nhỏ nhất sao cho $X_{1 + r} = X_1$, hoặc $\infty$ nếu không có số nào như vậy.

::: theorem thm:lziv-kac (Bổ đề Kac) {lean="none: chưa có trong Mathlib ở dạng này"}
Cho $X_1, X_2, \ldots$ là một nguồn dừng, và giả sử $\mathbb{P}(X_1 = a) > 0$. Khi đó $\mathbb{P}(R = \infty \mid X_1 = a) = 0$, và
$$ \mathbb{P}(X_1 = a) \, \mathbb{E}(R \mid X_1 = a) = \mathbb{P}(X_i = a \text{ với một số } i \ge 1) \le 1 . $$ {#eq:lziv-kac}
Nếu nguồn ergodic, thì $\mathbb{E}(R \mid X_1 = a) = \frac1{\mathbb{P}(X_1 = a)}$.
:::

::: proof
Đặt $u_0 = 1$, và gọi $u_k$ là xác suất để không chữ cái nào trong $k$ chữ cái đầu tiên là $a$. Với $k \ge 0$, biến cố $X_1 = a$ và $R > k$ nói rằng $X_1 = a$ và rằng $k$ chữ cái tiếp theo đều khác $a$. Khi không có điều kiện về $X_1$, biến cố về $k$ chữ cái tiếp theo có xác suất $u_k$, vì nguồn là nguồn dừng. Hãy bỏ đi trường hợp $X_1 \ne a$, có xác suất $u_{k+1}$. Vậy
$$ \mathbb{P}(X_1 = a, \, R > k) = u_k - u_{k+1} . $$ {#eq:lziv-kac-step}
Các số $u_k$ giảm tới một giới hạn $u$, nên vế phải dần tới 0. Từ đó $\mathbb{P}(X_1 = a, R = \infty) = 0$. Kỳ vọng của một số nguyên $R \ge 1$ là tổng các xác suất đuôi của nó (@prop:tail-formula). Tổng theo $k$ của các vế phải là $u_0 - u = 1 - u$, và $u$ là xác suất để $a$ không bao giờ xuất hiện. Trong một nguồn ergodic, $a$ có tần suất dương với xác suất một, nên $u = 0$.
:::

Bổ đề này là của Kac [@kac1947]. Bổ đề không đòi hỏi tính độc lập và không đòi hỏi nguồn là một xích. Chỉ riêng kỳ vọng mới đơn giản như vậy. Phân phối của $R$ phụ thuộc vào cách nguồn nhớ các chữ cái trước.

::: example ex:lziv-kac (Xích có hai trạng thái)
Lấy xích của @ex:aepr-chain với $\pi(1) = 0.2$. Thời gian trung bình từ một số 1 đến số 1 tiếp theo là 5. Chữ cái tiếp theo là 1 với xác suất 0.6, nên $\mathbb{P}(R = 1) = 0.6$. Nếu chữ cái tiếp theo là 0, thì xích chờ ở trạng thái 0, và $\mathbb{P}(R = r) = 0.4 \cdot 0.9^{r - 2} \cdot 0.1$ với $r \ge 2$. Kỳ vọng là $0.6 + 0.4 \cdot (1 + 10) = 5$. Với các chữ cái độc lập có xác suất 0.2, kỳ vọng cũng là 5, nhưng khi đó $\mathbb{P}(R = 1) = 0.2$. Trong một văn bản gồm một triệu chữ cái của xích, trung bình của 199963 khoảng thời gian là 5.001. Khoảng dài nhất là 115.
:::

## Một mã cho các số nguyên

Để gửi một khoảng cách, ta cần một mã cho mọi số nguyên $k \ge 1$, dù lớn hay nhỏ. Giả sử $k$ có $d$ chữ số nhị phân, và $d$ có $e$ chữ số nhị phân. Từ $E(k)$ gồm $e - 1$ số 0, tiếp theo là các chữ số của $d$, rồi đến các chữ số của $k$ trừ chữ số đầu tiên, vốn luôn là 1. Ví dụ, $1000 = 1111101000_2$ có mười chữ số, và $10 = 1010_2$ có bốn chữ số. Vậy $E(1000)$ là 000, 1010, 111101000, tổng cộng 16 bit.

::: proposition prop:lziv-integers (Mã Elias) {lean="none: chưa có trong Mathlib"}
Các từ $E(1), E(2), \ldots$ lập thành một mã tiền tố, và với mỗi $k \ge 1$, độ dài của $E(k)$ là
$$ \lfloor \log k \rfloor + 2 \lfloor \log (\lfloor \log k \rfloor + 1) \rfloor + 1 \le \log k + 2 \log(1 + \log k) + 1 . $$ {#eq:lziv-integers}
:::

::: proof
Bên đọc đếm các số 0 cho tới số 1 đầu tiên. Khi đó bên đọc biết $e$, đọc $d$, rồi đọc $d - 1$ chữ số. Vậy bên đọc biết từ kết thúc ở đâu, và không từ nào là đoạn đầu của một từ khác. Ta có $d = \lfloor \log k \rfloor + 1$ và $e = \lfloor \log d \rfloor + 1$. Độ dài là $(e - 1) + e + (d - 1)$.
:::

Đây là một trong các mã của [@elias1975]. Các bit đầu tiên cho biết phần còn lại dài bao nhiêu, nên $E(k)$ có thể đứng trước bất kỳ từ nào khác. Trong chương trình, cả mã này chỉ là bốn dòng.

```go file=examples/P5/universal/universal.go region=integer
// Integer returns the code word of the integer k >= 1.
func Integer(k int) string {
    digits := func(v int) string { return new(big.Int).SetInt64(int64(v)).Text(2) }
    d := digits(k)
    e := digits(len(d))
    return strings.Repeat("0", len(e)-1) + e + d[1:]
}
```

@exr:lziv-integers chỉ ra rằng không thể có một mã với $\log k + c$ bit cho mọi $k$.

## Con trỏ chỉ về quá khứ

Bộ mã hóa và bên đọc có chung một cửa sổ gồm $N$ chữ cái, $X_1, \ldots, X_N$. Từ tiếp theo là $W = X_{N+1} \ldots X_{N+n}$. Gọi $R$ là số $r$ nhỏ nhất với $1 \le r \le N$ sao cho $W$ cũng đứng ở vị trí sớm hơn $r$ chữ cái, tức là $X_{i - r} = X_i$ với $i = N + 1, \ldots, N + n$. Hai vị trí có thể chồng lên nhau: bên đọc chép từng chữ cái một, và mỗi chữ cái cần chép đều đã có sẵn đúng lúc. Nếu không có $r$ nào như vậy, đặt $R = N + 1$.

Từ mã là $E(R)$. Nếu $R = N + 1$, thì theo sau là $n$ chữ cái, viết bằng $\lceil n \log m \rceil$ bit.

::: theorem thm:lziv-past (Mã với một cửa sổ) {lean="none: chưa có trong Mathlib"}
Giả sử nguồn là nguồn dừng với tốc độ entropy $\overline H$ và $m \ge 2$ chữ cái. Với mọi $n, N \ge 1$, độ dài trung bình $L$ của mã này thỏa mãn
$$ n \overline H \le L \le H(X^n) + 2 \log \big( 1 + H(X^n) \big) + 1 + \frac{m^n \lceil n \log m \rceil}{N + 1} . $$ {#eq:lziv-past}
Vậy $\frac Ln \to \overline H$ nếu trước hết $N \to \infty$ và sau đó $n \to \infty$.
:::

::: proof
*Cận trên.* Cố định một từ $w$ gồm $n$ chữ cái với $p(w) = \mathbb{P}(X^n = w) > 0$. Các khối gồm $n$ chữ cái bắt đầu tại các vị trí $1, 2, \ldots$ lập thành một nguồn dừng. Gọi $u_k$ là xác suất để $w$ không bắt đầu tại vị trí nào trong $k$ vị trí đầu tiên. Ta đọc thời gian theo chiều ngược. Với $0 \le k \le N$, biến cố $W = w$, $R > k$ nói rằng $w$ bắt đầu tại vị trí $N + 1$ và không bắt đầu tại $k$ vị trí ngay trước đó. Như trong @eq:lziv-kac-step,
$$ \mathbb{P}(W = w, \, R > k) = u_k - u_{k+1} . $$
Cộng các đẳng thức này với $k = 0, \ldots, N$. Tổng không vượt quá 1, nên $p(w) \, \mathbb{E}(R \mid W = w) \le 1$. Hàm lôgarit là hàm lõm, nên theo @thm:jensen,
$$ \mathbb{E}(\log R \mid W = w) \le \log \mathbb{E}(R \mid W = w) \le \log \frac1{p(w)} . $$ {#eq:lziv-log-return}
Lấy trung bình theo $w$, ta được $\mathbb{E} \log R \le H(X^n)$. Hàm $t + 2 \log (1 + t) + 1$ tăng và lõm với $t \ge 0$. Vậy theo @eq:lziv-integers và bất đẳng thức Jensen, độ dài trung bình của $E(R)$ không vượt quá $H(X^n) + 2 \log(1 + H(X^n)) + 1$.

Các số $u_k - u_{k+1}$ không tăng theo $k$, vì các biến cố $R > k$ nhỏ dần. Tổng của các số này không vượt quá 1, nên số cuối cùng, $\mathbb{P}(W = w, R > N)$, không vượt quá $\frac1{N+1}$. Cộng các số cuối cùng này theo nhiều nhất $m^n$ từ. Vậy các chữ cái được gửi với xác suất không vượt quá $\frac{m^n}{N + 1}$.

*Cận dưới.* Với mỗi giá trị của cửa sổ, các từ mã là một mã tiền tố cho $W$. Áp dụng @thm:srcd-entropy-bound cho mỗi giá trị của cửa sổ, rồi áp dụng @thm:entr-chain-rule, ta được $L \ge H(W \mid X^N) = \sum_{i=1}^n H(X_{N+i} \mid X^{N+i-1})$. Theo @thm:aepr-rate-exists, mỗi số hạng ít nhất bằng $\overline H$.

Khi $N \to \infty$, số hạng cuối cùng của @eq:lziv-past dần tới 0. Chia cho $n$, và dùng $\frac1n H(X^n) \to \overline H$.
:::

Ở đây nguồn không nhất thiết phải ergodic. Cửa sổ trong chứng minh có khoảng $m^n$ chữ cái. Với một từ điển hình, $\log R$ gần với $n \overline H$, nên một cửa sổ có nhiều hơn $2^{n \overline H}$ chữ cái tìm được hầu hết các từ. Với các nguồn ergodic ta có nhiều hơn thế. Gọi $R_n$ là thời gian cho tới khi $n$ chữ cái đầu tiên của văn bản quay lại. Khi đó $\frac1n \log R_n$ dần tới $\overline H$ theo xác suất [@wynerziv1989] và với xác suất một [@ornsteinweiss1993]. @exr:lziv-return chứng minh khẳng định thứ nhất cho các chữ cái độc lập. Một phép thử với đồng xu có trong @fig:lziv-return.

::: figure fig:lziv-return {fig=p5-lziv-return panels=2 width=1.0}
Bên trái: phân phối của thời gian từ một số 1 đến số 1 tiếp theo trong xích của @ex:lziv-kac (các cột), và các tần suất tương đối trong một văn bản gồm một triệu chữ cái (các điểm). Bên phải: một đồng xu có xác suất 0.1 và một cửa sổ gồm 100000 chữ cái. Các điểm: trung bình của $\frac1n \log R$ trên 2000 từ độ dài $n$. Các vòng tròn: số bit của mã cho mỗi chữ cái. Đường nét đứt là entropy 0.469.
:::

Với $n = 16$, trung bình của $\frac1n \log R$ là 0.418, nhỏ hơn entropy, và cả mã có 0.741 bit cho mỗi chữ cái. Sự chênh lệch này có hai lý do. Từ $E(R)$ dài hơn $\log R$, và 38 trong số 2000 từ không được tìm thấy. Một chương trình thực tế còn gửi cả độ dài của đoạn trùng, và dùng đoạn trùng dài nhất thay cho một $n$ cố định.

::: check chk:lziv-recurrence
1. Một nguồn dừng và ergodic có chữ cái $a$ với xác suất 0.01. Thời gian trung bình từ một chữ cái $a$ đến chữ cái $a$ tiếp theo là bao nhiêu?
2. Viết các từ mã $E(1)$, $E(2)$, $E(3)$ và $E(4)$.
3. Cửa sổ là 0000 và từ tiếp theo là 0000. Số $R$ bằng bao nhiêu, và bên đọc giải mã nó như thế nào?
:::
