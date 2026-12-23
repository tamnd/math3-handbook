---
title: "Định lý ergodic cực đại"
source: content/N16-ergodic-theory/03-ergodic-theorems/04-bkh-maximal.md
source_hash: "30ab7869"
translator: agent
reviewed_by: ""
---

Sự hội tụ trong $L^2$ nói rằng $A_N f$ gần giới hạn của nó trên một tập lớn, nhưng tập này có thể thay đổi theo $N$. Muốn có giới hạn tại hầu mọi điểm, ta phải khống chế mọi $N$ cùng một lúc. Vì vậy ta hỏi tập các điểm mà tại đó có một trung bình nào đó lớn thì lớn đến đâu.

::: theorem thm:bkh-maximal (Định lý ergodic cực đại)
Cho $f \in L^1(\mu)$ là hàm thực, và cho $E = \{ x : \sup_{N \ge 1} A_N f(x) > 0 \}$. Khi đó
$$ \int_E f \, d\mu \ge 0 . $$ {#eq:bkh-maximal}
:::

Đây là **định lý ergodic cực đại**. Chứng minh là của Garsia [@garsia1965]. Nó chỉ dùng tính chất $f \mapsto f \circ T$ bảo toàn thứ tự và tích phân, nên $T$ không nhất thiết khả nghịch hay ergodic.

::: proof
Đặt $M_N = \max(S_0 f, S_1 f, \dots, S_N f)$. Hàm này khả tích, và $M_N \ge S_0 f = 0$. Đặt $E_N = \{ M_N > 0 \}$. Với $1 \le n \le N$ ta có
$$ S_n f = f + (S_{n-1} f) \circ T \le f + M_N \circ T . $$
Tại một điểm của $E_N$, giá trị lớn nhất $M_N$ là một trong các số $S_1 f, \dots, S_N f$. Vậy $M_N \le f + M_N \circ T$ trên $E_N$, và
$$ \int_{E_N} f \, d\mu \ge \int_{E_N} M_N \, d\mu - \int_{E_N} M_N \circ T \, d\mu \ge \int_X M_N \, d\mu - \int_X M_N \circ T \, d\mu = 0 . $$
Bước thứ hai dùng tính chất $M_N = 0$ bên ngoài $E_N$ và $M_N \circ T \ge 0$ khắp nơi. Bước cuối là @prop:mps-integral. Các tập $E_N$ tăng tới $E$, và $\lvert f \rvert$ là một hàm trội khả tích. Theo định lý hội tụ bị trội $\int_{E_N} f \, d\mu \to \int_E f \, d\mu$.
:::

Có một bức tranh cho định lý này. Hãy đi theo một quỹ đạo và vẽ các tổng $S_0 f(x), S_1 f(x), \dots$. Theo @eq:bkh-cocycle điểm $T^n x$ thuộc $E$ khi và chỉ khi $S_m f(x) > S_n f(x)$ với một $m > n$ nào đó: có một tổng về sau lớn hơn. @fig:bkh-maximal đánh dấu các thời điểm này. Chúng tạo thành các khối. Cho một khối các thời điểm được đánh dấu bắt đầu tại $a$, và cho $b$ là thời điểm đầu tiên sau đó không được đánh dấu. Ta khẳng định rằng $S_b f(x) > S_a f(x)$. Gọi $m$ là thời điểm cuối cùng trong $[a, b]$ mà tại đó tổng đạt giá trị lớn nhất trên khoảng này. Nếu $m < b$, thì $m$ được đánh dấu, nên có một tổng về sau lớn hơn $S_m f(x)$. Theo cách chọn $m$ tổng này đến sau $b$, và nó lớn hơn $S_b f(x)$. Khi đó $b$ sẽ được đánh dấu. Vậy $m = b$. Vì $a$ được đánh dấu, có một tổng về sau lớn hơn $S_a f(x)$. Tổng ấy nhiều nhất là $S_b f(x)$, dù nó đến trước $b$ hay sau $b$.

Vậy các giá trị của $f$ có tổng dương trên mỗi khối thời điểm đã kết thúc trong $E$. Đó là lý do khiến tích phân của nó trên $E$ không âm.

::: figure fig:bkh-maximal {fig=n16-bkh-maximal width=0.95}
Các tổng $S_n f(x)$ dọc theo một quỹ đạo. Một thời điểm $n$ được đánh dấu nếu có một tổng về sau lớn hơn. Trên mỗi khối các thời điểm được đánh dấu, tổng tăng lên.
:::

::: corollary cor:bkh-weak-bound (Cận yếu cho trung bình lớn nhất)
Cho $f \in L^1(\mu)$ và $\lambda > 0$. Khi đó
$$ \mu \Big\{ \sup_{N \ge 1} \lvert A_N f \rvert > \lambda \Big\} \le \frac{\lVert f \rVert_1}{\lambda} . $$ {#eq:bkh-weak-bound}
:::

::: proof
Vì $\lvert A_N f \rvert \le A_N \lvert f \rvert$, ta có thể coi $f \ge 0$. Áp dụng @thm:bkh-maximal cho $f - \lambda$. Ở đây $A_N(f - \lambda) = A_N f - \lambda$, nên $E = \{ \sup_N A_N f > \lambda \}$, và $0 \le \int_E (f - \lambda) \, d\mu \le \lVert f \rVert_1 - \lambda \mu(E)$.
:::

Với một $N$ cố định, đây là bất đẳng thức Markov (@prop:lint-markov). Hệ quả này cho cùng cận ấy cho mọi $N$ cùng một lúc. Nó có dạng của bất đẳng thức Hardy-Littlewood (@thm:ldiff-maximal-inequality), trong đó các trung bình được lấy trên các hình cầu và hằng số là $3^n$ thay cho $1$.

::: example ex:bkh-weak-sharp (Cận này đạt được)
Cho $T$ là bước vòng $j \mapsto j + 1$ trên $\mathbb{Z}/k$, trong đó mỗi điểm có độ đo $\frac1k$, và cho $f = 1_{\{0\}}$. Quỹ đạo của $-i$ với $0 \le i < k$ gặp $0$ lần đầu tại thời điểm $i$. Vậy trung bình lớn nhất của nó là $\frac{1}{i + 1}$. Với $\lambda < \frac1k$ tập trong @eq:bkh-weak-bound là toàn bộ không gian, và khi $\lambda \to \frac1k$ cận $\frac{1}{k \lambda}$ dần tới $1$. Hằng số $1$ không thể nhỏ hơn được.
:::

::: check chk:bkh-maximal
1. Hãy đưa ra một hệ và một $f$ có $\int_E f \, d\mu = 0$ và $\mu(E) = 1$ trong @thm:bkh-maximal, hoặc chứng minh rằng điều này không thể xảy ra.
2. Trong chứng minh, vì sao $\int_{E_N} M_N \circ T \, d\mu \le \int_X M_N \, d\mu$?
3. Với những $\lambda$ nào thì @eq:bkh-weak-bound không nói gì?
:::
