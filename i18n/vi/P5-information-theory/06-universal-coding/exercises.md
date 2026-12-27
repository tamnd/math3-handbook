---
title: "Bài tập"
source: content/P5-information-theory/06-universal-coding/exercises.md
source_hash: "0d0a88d4"
translator: agent
reviewed_by: ""
---

::: exercise exr:lziv-cut {level=1}
Tách 0001101001 thành các cụm. Viết các cặp và từ mã. Từ mã có bao nhiêu bit?
:::

::: exercise exr:lziv-decode {level=1}
1. Đọc các cặp $(0, a), (1, b), (0, b), (2, a), (4, b), (3, \cdot)$, trong đó dấu chấm có nghĩa là không có chữ cái nào theo sau.
2. Đọc từ mã 1100110000111 của một văn bản gồm 9 bit.
:::

::: exercise exr:lziv-by-hand {level=1}
Tính các xác suất của ước lượng Krichevsky-Trofimov cho các văn bản 001, 010 và 100. Độ hối tiếc của các văn bản này là bao nhiêu, và cận trên là bao nhiêu?
:::

::: exercise exr:lziv-zeros {level=1}
Dùng @eq:lziv-kt-zeros và không dùng công thức Stirling, chỉ ra rằng $\frac1{4n} \le \kappa(n, 0)^2 \le \frac1{2n + 1}$. Từ đó suy ra các cận của độ hối tiếc cho một văn bản gồm $n$ số 0. *Gợi ý:* so sánh $(2i - 1)^2$ với $4 i (i - 1)$ và so sánh $(2i)^2$ với $(2i - 1)(2i + 1)$.
:::

::: exercise exr:lziv-round {level=2}
Một mã gửi trước một xác suất đã làm tròn. Đặt $M = \lceil \sqrt n \, \rceil$ và $\theta_j = (j - \frac12)/M$ với $j = 1, \ldots, M$. Với một văn bản có $k$ số 1, mã gửi số $j$ của $\theta_j$ gần $\frac kn$ nhất, rồi mã hóa văn bản theo đồng xu $\theta_j$.

1. Chỉ ra rằng $D(p \,\Vert\, q) \le \log e \cdot \frac{(t - \theta)^2}{\theta (1 - \theta)}$ với hai đồng xu $p$ và $q$ có các xác suất $t$ và $\theta$.
2. Chỉ ra rằng việc làm tròn tốn thêm không quá $\frac{\log e}{4 \theta_j (1 - \theta_j)}$ bit cho cả văn bản. Tính chi phí này với $n = 1000$ và $k = 100$.
3. Điều gì không ổn với văn bản gồm $n$ số 0?
:::

::: exercise exr:lziv-letters {level=2}
Cho bảng chữ cái là $\{1, \ldots, m\}$. Một mã thay mỗi chữ cái bằng các câu trả lời cho các câu hỏi “có phải là 1 không?”, “có phải là 2 không?” và cứ tiếp tục như vậy cho tới $m - 1$, dừng lại ở câu trả lời “có” đầu tiên. Mỗi câu hỏi có một ước lượng Krichevsky-Trofimov riêng.

1. Chỉ ra rằng độ hối tiếc của mã này, so với tất cả các nguồn có các chữ cái độc lập, không vượt quá $(m - 1)(\frac12 \log n + 1)$.
2. Một mã khác cho chữ cái $a$ xác suất $\frac{c_a + 1/2}{n + m/2}$, trong đó $c_a$ là số đếm của $a$ trong $n$ chữ cái đã đọc. Chỉ ra rằng tích của các xác suất không phụ thuộc vào thứ tự của văn bản.
:::

::: exercise exr:lziv-rule-one {level=2}
So sánh ước lượng Krichevsky-Trofimov với quy tắc cộng 1, cho các văn bản có $k$ số 1 và $n$ lớn.

1. Độ hối tiếc của hai quy tắc là bao nhiêu khi $k = 0$?
2. Cho $\frac kn \to t$ với $0 < t < 1$. Chỉ ra rằng với $n$ đủ lớn, quy tắc cộng 1 tốt hơn nếu $t (1 - t) > \frac1{\pi^2}$, và kém hơn nếu $t (1 - t) < \frac1{\pi^2}$. Điều này xảy ra với những $t$ nào?
:::

::: exercise exr:lziv-one-letter {level=2}
1. Chỉ ra rằng một văn bản gồm $n$ số 0 có $\big\lceil \frac{\sqrt{8n + 1} - 1}2 \big\rceil$ cụm, và không có văn bản nào độ dài $n$ mà có ít cụm hơn.
2. Tìm một cận trên dần tới 0 cho chi phí của văn bản này, tính trên mỗi chữ cái.
:::

::: exercise exr:lziv-period {level=2}
Một nguồn gửi $0101 \ldots$ hoặc $1010 \ldots$, mỗi dãy với xác suất $\frac12$.

1. Chỉ ra rằng một văn bản gồm $n$ chữ cái có ít hơn $2 \sqrt n + 1$ cụm. Giới hạn của chi phí cho mỗi chữ cái là bao nhiêu?
2. Chi phí của ước lượng không có ngữ cảnh là bao nhiêu?
:::

::: exercise exr:lziv-clock {level=2}
1. Một người đi trên 12 giờ của một mặt đồng hồ. Mỗi bước, người ấy tiến một giờ với xác suất $p$ và lùi một giờ với xác suất $1 - p$, trong đó $0 < p < 1$. Thời gian trung bình cho tới khi người ấy quay lại điểm xuất phát là bao nhiêu?
2. Tính $\mathbb{E}(R \mid X_1 = 0)$ cho xích của @ex:lziv-kac từ phân phối của $R$, và so sánh với bổ đề Kac.
:::

::: exercise exr:lziv-integers {level=2}
1. Viết $k \ge 1$ thành $E(d)$, theo sau là các chữ số của $k$ trừ chữ số đầu tiên, trong đó $d$ là số chữ số của $k$. Tìm một cận trên của độ dài.
2. Chỉ ra rằng không mã giải mã được duy nhất nào cho các số nguyên có nhiều nhất $\log k + c$ bit với mỗi $k$, trong đó $c$ là một hằng số.
3. Chỉ ra điều tương tự với $\log k + \log \log k + c$ và $k \ge 2$.
:::

::: exercise exr:lziv-betting {level=2}
Một người chơi bắt đầu với 1 đồng và đặt cược vào từng bit của một văn bản. Trước mỗi bit, người ấy đặt phần $t$ của số tiền vào 1 và phần còn lại vào 0. Phần đặt đúng bit được nhân đôi, còn phần kia thì mất.

1. Chỉ ra rằng số tiền của người ấy sau $n$ bit là $2^n q(x^n)$ với một phân phối $q$ nào đó. Vậy $\log$ của số tiền là $n$ trừ đi chi phí của văn bản.
2. Người ấy đặt cược theo ước lượng Krichevsky-Trofimov trên một văn bản gồm 1000 bit có 100 số 1. Tính ra, số tiền được nhân đôi bao nhiêu lần?
:::

::: exercise exr:lziv-orders {level=3}
Với $j \ge 0$, gọi $q_j$ là phân phối trên $\{0, 1\}^n$ của ước lượng với các ngữ cảnh có độ dài $j$, trong đó $j$ chữ cái đầu tiên có xác suất $\frac12$. Đặt $q = \sum_{j \ge 0} 2^{-j-1} q_j$.

1. Chỉ ra rằng với mỗi $j$, chi phí của mỗi văn bản theo $q$ không vượt quá chi phí của nó theo $q_j$ cộng thêm $j + 1$ bit.
2. Chỉ ra rằng mã số học cho $q$ phổ dụng cho tất cả các nguồn dừng gồm các bit.
3. Bộ mã hóa tìm xác suất của bit tiếp theo từ các phân phối $q_j$ như thế nào?
:::

::: exercise exr:lziv-return {level=3}
Cho $X_1, X_2, \ldots$ độc lập và có cùng phân phối $p$ trên một bảng chữ cái hữu hạn, và giả sử $H = H(p) > 0$. Gọi $R_n$ là số $r \ge 1$ nhỏ nhất sao cho $X_{r+1} \ldots X_{r+n} = X_1 \ldots X_n$.

1. Cho $\varepsilon > 0$. Chỉ ra rằng $\mathbb{P}\big( \log R_n > \log \frac1{p(X^n)} + n \varepsilon \big) \le 2^{-n \varepsilon}$.
2. Chỉ ra rằng với mỗi $r \ge 1$ mà $r < n$, xác suất để $X_{r+1} \ldots X_{r+n} = X_1 \ldots X_n$ không vượt quá $\lambda^n$, trong đó $\lambda < 1$ là xác suất lớn nhất của một chữ cái.
3. Chỉ ra rằng $\frac1n \log R_n \to H$ theo xác suất.
:::

::: exercise exr:lziv-long {level=3}
Cho văn bản $x$ gồm tất cả các từ một bit, rồi tất cả các từ hai bit, và cứ tiếp tục như vậy cho tới $k$ bit, mỗi lần theo thứ tự của các số nhị phân.

1. Chỉ ra rằng các từ này là các cụm của $x$. Tính $n$ và $c$.
2. Chỉ ra rằng $c \log c > n$ với $k \ge 2$, và rằng $\frac{c \log c}n \to 1$.
3. Cho $\varepsilon > 0$. Từ đó suy ra rằng trong @prop:lziv-individual, không thể thay số $\eta_0(n)$ bằng $\frac{2 - \varepsilon}{\log n}$ cho tất cả các $n$ đủ lớn cùng một lúc.
:::

::: exercise exr:lziv-best-law {level=4 source=xiebarron2000}
Đặt $S_n = \sum_{k=0}^n \binom nk 2^{-n h(k/n)}$.

1. Tìm phân phối $q$ trên $\{0, 1\}^n$ sao cho độ hối tiếc lớn nhất của nó, so với tất cả các đồng xu, là nhỏ nhất có thể. Chỉ ra rằng độ hối tiếc này là $\log S_n$.
2. Chỉ ra rằng $\log S_n = \frac12 \log \frac{\pi n}2 + o(1)$. *Gợi ý:* dùng @thm:stirling và tích phân của $\frac1{\sqrt{t (1 - t)}}$.
3. Tính $\log S_n$ với $n = 2$ và so sánh với độ hối tiếc lớn nhất của ước lượng Krichevsky-Trofimov.
:::

::: exercise exr:lziv-files {level=2 compute=true}
Tạo ba tệp:

- các số từ 1 đến 20000, mỗi dòng một số;
- 100000 chữ cái 0 và 1 từ xích của @ex:aepr-chain;
- các dòng “i x j = p” của bảng nhân với $i, j \le 100$.

Với mỗi tệp, tìm số bit trên mỗi byte của

1. mã Lempel-Ziv với $m = 256$;
2. ước lượng với 256 chữ cái và các ngữ cảnh gồm 0, 1, 2 và 3 byte, trong đó mỗi số đếm bắt đầu với $\frac12$, rồi với $\frac1{32}$.

Giải thích các khác biệt.
:::

::: exercise exr:lziv-lean-order {level=2 lean=true}
Chứng minh trong Lean rằng tích của các xác suất của ước lượng Krichevsky-Trofimov không phụ thuộc vào thứ tự của các bit.

```lean
import Mathlib.Data.List.Perm.Basic
import Mathlib.Tactic

def kt : ℕ → ℕ → List Bool → ℚ
  | _, _, [] => 1
  | a, b, false :: x => (a + 1 / 2) / (a + b + 1) * kt (a + 1) b x
  | a, b, true :: x => (b + 1 / 2) / (a + b + 1) * kt a (b + 1) x

theorem kt_perm {x y : List Bool} (h : x.Perm y) (a b : ℕ) :
    kt a b x = kt a b y := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Để bạn cùng lớp viết 30 chữ cái của một văn bản có nhiều chỗ lặp lại. Cùng nhau tách văn bản thành các cụm, và vẽ cây.
- **Thảo luận.** Hai tệp gồm 1000 bit, mỗi tệp có 100 số 1. Một tệp có các số 1 ở những vị trí ngẫu nhiên, còn tệp kia có các số 1 ở đầu. Những mã nào của chương này thấy được sự khác biệt?
- **Dự án.** Sửa chương trình của mã Lempel-Ziv để nó mã hóa các con trỏ và các chữ cái bằng những ước lượng biết học. Các tệp của chính bạn ngắn đi bao nhiêu?
