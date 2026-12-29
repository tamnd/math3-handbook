---
title: "Đổi loại này thành loại kia"
source: content/D15-randomized-algorithms/01-min-cut-contraction/03-mcut-amplify.md
source_hash: "cc13ce0c"
translator: agent
reviewed_by: ""
---

Hai loại của Mục 1.2 gần nhau. Một thuật toán Las Vegas được dừng đúng lúc trở thành một thuật toán Monte Carlo, và một thuật toán Monte Carlo mà các câu trả lời kiểm tra được trở thành một thuật toán Las Vegas. Việc lặp lại làm cho sai số của một thuật toán Monte Carlo nhỏ tùy ý. Mục này chứng minh ba điều đó, và phần còn lại của chương dùng điều thứ ba.

## Dừng sớm

::: proposition prop:mcut-stop-early (Dừng sớm một thuật toán Las Vegas) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $A$ là một thuật toán Las Vegas với $\mathbb{E}[T(x)] \le \tau(n)$ cho mỗi đầu vào $x$ có kích thước $n$, trong đó $\tau(n)$ tính được trong $O(\tau(n))$ bước. Cho $A'$ chạy $A$ và đếm các bước của nó, và cho nó dừng với câu trả lời “thất bại” khi $A$ đã thực hiện $2\tau(n)$ bước mà chưa có câu trả lời. Khi đó $A'$ là một thuật toán Monte Carlo với cận thời gian $O(\tau(n))$ và xác suất thành công ít nhất là $1/2$. Mỗi câu trả lời của $A'$ khác “thất bại” đều đúng.
:::

::: proof
Bộ đếm tốn $O(1)$ bước cho mỗi bước của $A$, nên $A'$ dừng trong vòng $O(\tau(n))$ bước. Nếu $A$ cho một câu trả lời trong vòng $2\tau(n)$ bước, thì $A'$ cho cùng câu trả lời đó, và nó đúng vì $A$ là một thuật toán Las Vegas. Vậy $A'$ chỉ thất bại nếu $T(x) > 2\tau(n)$. Biến $T(x)$ không âm, nên bất đẳng thức Markov (@thm:markov-inequality) cho
$$ \mathbb{P}(T(x) > 2\tau(n)) \le \mathbb{P}(T(x) \ge 2\tau(n)) \le \frac{\mathbb{E}[T(x)]}{2\tau(n)} \le \frac{1}{2} . $$
:::

## Kiểm tra và chạy lại

::: proposition prop:mcut-check-restart (Kiểm tra và chạy lại một thuật toán Monte Carlo) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $B$ là một thuật toán Monte Carlo với cận thời gian $t(n)$ và xác suất thành công $q(n) > 0$. Cho $C$ là một thuật toán tất định quyết định trong nhiều nhất $t'(n)$ bước xem một câu trả lời $y$ có đúng cho một đầu vào $x$ có kích thước $n$ không. Cho $B'$ lặp lại hai bước sau: chạy $B$ trên $x$ với các số ngẫu nhiên mới, rồi đưa ra câu trả lời $y$ của nó và dừng nếu $C$ chấp nhận $y$. Khi đó $B'$ là một thuật toán Las Vegas, và thời gian chạy kỳ vọng của nó nhiều nhất là $(t(n) + t'(n))/q(n)$.
:::

::: proof
Cố định $x$, viết $q = q(n)$, và gọi $N$ là số vòng mà $B'$ thực hiện, với $N = \infty$ nếu nó không bao giờ dừng. Vòng $j$ diễn ra khi và chỉ khi $N > j - 1$. Biến cố này chỉ phụ thuộc vào các số ngẫu nhiên của các vòng trước vòng $j$. Việc vòng $j$ có thất bại không chỉ phụ thuộc vào các số ngẫu nhiên của riêng nó, và nó thất bại với xác suất nhiều nhất là $1 - q$. Hai tập số này độc lập, nên
$$ \mathbb{P}(N > j) = \mathbb{P}(N > j - 1 \text{ và vòng } j \text{ thất bại}) \le (1 - q) \, \mathbb{P}(N > j - 1) . $$
Theo quy nạp, $\mathbb{P}(N > j) \le (1 - q)^j$ với mỗi $j \ge 0$. Vậy $\mathbb{P}(N = \infty) = 0$, và $B'$ dừng với xác suất 1. Nó chỉ đưa ra một câu trả lời khi $C$ chấp nhận câu trả lời đó, nên mỗi câu trả lời đều đúng, và $B'$ là một thuật toán Las Vegas.

Với trung bình của $N$, viết $N = \sum_{j \ge 0} [N > j]$, trong đó $[N > j]$ bằng 1 nếu $N > j$ và bằng 0 nếu không. Kỳ vọng của một tổng các số hạng không âm là tổng các kỳ vọng của chúng, nên
$$ \mathbb{E}[N] = \sum_{j \ge 0} \mathbb{P}(N > j) \le \sum_{j \ge 0} (1 - q)^j = \frac{1}{q} . $$
Mỗi vòng mất nhiều nhất $t(n) + t'(n)$ bước, nên thời gian của $B'$ nhiều nhất là $N (t(n) + t'(n))$, và trung bình của nó nhiều nhất là $(t(n) + t'(n))/q$.
:::

Cận cho thời gian của một vòng làm cho chứng minh ngắn. Thay vào đó, giả sử ta chỉ biết thời gian trung bình của một vòng nhiều nhất là $s(n)$. Các vòng chạy $B$ và $C$ trên cùng một $x$ với các số ngẫu nhiên mới, nên chúng độc lập và có cùng một phân phối. Cho $\mathcal{F}_j$ chứa các số ngẫu nhiên của các vòng từ 1 đến $j$. Khi đó $N$ là một thời điểm dừng đối với $(\mathcal{F}_j)$, và $\mathbb{E}[N] \le 1/q(n)$ theo chứng minh trên. Vậy đẳng thức Wald cho một tổng được dừng tại một thời điểm dừng (@thm:mart-wald) cho cận $s(n)/q(n)$.

::: example ex:mcut-quicksort-restart (Sắp xếp nhanh có dừng và chạy lại)
Cho $n = 1000$, và đếm các phép so sánh thay cho các bước. Theo @thm:srt-quicksort-expected, sắp xếp nhanh ngẫu nhiên hóa thực hiện trung bình $2 \cdot 1001 \, H_{1000} - 4000 \approx 10985.9$ phép so sánh trên mỗi đầu vào gồm 1000 khóa phân biệt. Cho $A'$ dừng nó với câu trả lời “thất bại” sau $21972 = 2 \cdot 10986$ phép so sánh. Theo bất đẳng thức Markov, như trong chứng minh của @prop:mcut-stop-early, $A'$ thất bại với xác suất nhiều nhất là $1/2$.

Bây giờ cho $B'$ chạy lại $A'$ với các số ngẫu nhiên mới cho đến khi nó không thất bại. Phép kiểm tra của @prop:mcut-check-restart chỉ hỏi câu trả lời có phải là “thất bại” không. Chứng minh của mệnh đề đó cho $\mathbb{P}(N > j) \le 2^{-j}$ với số vòng $N$. Mỗi vòng thực hiện nhiều nhất 21972 phép so sánh, nên $B'$ chỉ thực hiện nhiều hơn $20 \cdot 21972 = 439440$ phép so sánh nếu $N > 20$. Do đó
$$ \mathbb{P}(B' \text{ thực hiện nhiều hơn } 439440 \text{ phép so sánh}) \le 2^{-20} < 10^{-6} . $$
Với sắp xếp nhanh thông thường, bất đẳng thức Markov chỉ chặn cùng biến cố đó bởi $10985.9/439440 \approx 0.025$. Trung bình của $B'$ nhiều nhất là $2 \cdot 21972 = 43944$ phép so sánh, khoảng bốn lần trung bình của sắp xếp nhanh. Đây là cái giá của một đuôi ngắn.
:::

Với lát cắt nhỏ nhất, phép kiểm tra duy nhất mà chương này có là phương pháp luồng của Mục 1.2. Nó chậm hơn thuật toán co cạnh, nên thuật toán co cạnh vẫn là một thuật toán Monte Carlo, và ta làm cho sai số của nó nhỏ đi theo một cách khác.

## Lặp lại

Chạy một thuật toán Monte Carlo có sai số một phía $k$ lần, với các số ngẫu nhiên độc lập, rồi kết hợp các câu trả lời sao cho kết quả chỉ sai khi mọi lần chạy đều sai, là **khuếch đại bằng lặp lại**. Với một câu hỏi có các câu trả lời có và không, trong đó câu trả lời có luôn đúng, ta trả lời có nếu một lần chạy nào đó nói có. Với lát cắt nhỏ nhất, ta giữ lát cắt nhỏ nhất trong $k$ lát cắt. Với sai số hai phía, việc lấy ý kiến đa số của các lần chạy giữ vai trò này, và với một ước lượng bằng số thì trung vị của các lần chạy giữ vai trò đó. Chương 2 chứng minh mẹo trung vị này, và D14 gọi phương pháp này là giảm sai số.

::: proposition prop:mcut-amplify (Khuếch đại bằng lặp lại) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $A$ là một thuật toán Monte Carlo có sai số một phía và xác suất thành công $q = q(n)$. Khi đó $k$ lần chạy độc lập, được kết hợp theo cách khuếch đại bằng lặp lại, cho một câu trả lời sai với xác suất nhiều nhất là
$$ (1 - q)^k \le e^{-qk} . $$
Vậy $k \ge \ln(1/\delta)/q$ lần chạy cho một câu trả lời sai với xác suất nhiều nhất là $\delta$, với mỗi $0 < \delta < 1$.
:::

::: proof
Câu trả lời kết hợp chỉ sai nếu mỗi lần chạy trong $k$ lần chạy đều cho một câu trả lời sai. Khi câu trả lời có luôn đúng, một câu trả lời cuối cùng là không mà sai nghĩa là câu trả lời thật là có và mỗi lần chạy đều nói không. Với lát cắt nhỏ nhất, lát cắt nhỏ nhất trong $k$ lát cắt là một lát cắt nhỏ nhất của đồ thị ngay khi một trong số chúng là như vậy. Các lần chạy dùng các số ngẫu nhiên độc lập, và mỗi lần chạy sai với xác suất nhiều nhất là $1 - q$. Vậy cả $k$ lần đều sai với xác suất nhiều nhất là $(1 - q)^k$.

Với bất đẳng thức thứ hai, ta chỉ ra $1 - y \le e^{-y}$ với mỗi số thực $y$. Hàm $f(y) = e^{-y} - 1 + y$ có $f(0) = 0$ và $f'(y) = 1 - e^{-y}$, âm với $y < 0$ và dương với $y > 0$. Vậy $f$ có giá trị nhỏ nhất bằng 0 tại $y = 0$. Với $y = q$ và $1 - q \ge 0$, ta được $(1 - q)^k \le (e^{-q})^k = e^{-qk}$. Cuối cùng, $e^{-qk} \le \delta$ đúng khi và chỉ khi $qk \ge \ln(1/\delta)$.
:::

Một phép thử với $q = 1/2$ cần $k \ge 2 \ln 10^6 \approx 27.6$ lần chạy cho $\delta = 10^{-6}$ theo cận $e^{-qk}$. Dạng chính xác $(1/2)^k \le 10^{-6}$ chỉ cần $k \ge 20$, vì $2^{20} > 10^6$. Cận $e^{-qk}$ hao hụt rất ít khi $q$ nhỏ, và đó là trường hợp của thuật toán co cạnh.

::: check chk:mcut-amplify

1. Một thuật toán Las Vegas có thời gian trung bình nhiều nhất là 100 bước trên mỗi đầu vào. Hãy chặn xác suất để nó cần nhiều hơn 1000 bước.
2. Một thuật toán Monte Carlo có sai số một phía có $q = 1/3$. Theo @prop:mcut-amplify, bao nhiêu lần chạy cho sai số nhiều nhất là $10^{-3}$? Theo dạng chính xác $(2/3)^k$ thì cần bao nhiêu lần?
3. Trong @prop:mcut-check-restart, cho $q = 1/4$, $t = 10$ và $t' = 5$. Hãy chặn thời gian trung bình của $B'$.
:::
