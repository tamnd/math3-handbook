---
title: "Bài tập"
source: content/D14-computational-complexity/08-quantum/exercises.md
source_hash: "03f80c11"
translator: agent
reviewed_by: ""
---

::: exercise exr:bqpc-hadamard {level=1}
Chỉ ra rằng $H H = I$, $H X H = Z$ và $H Z H = X$.
:::

::: exercise exr:bqpc-measure {level=1}
Hai qubit ở trạng thái $\frac{1}{\sqrt6} (\lvert 00 \rangle + 2 \lvert 01 \rangle - \lvert 10 \rangle)$. Đo (a) qubit thứ nhất, (b) qubit thứ hai. Cho biết các xác suất của các kết quả và các trạng thái sau đó.
:::

::: exercise exr:bqpc-product {level=1}
(a) Viết $\frac12 (\lvert 00 \rangle - \lvert 01 \rangle + \lvert 10 \rangle - \lvert 11 \rangle)$ thành một tích của hai trạng thái. (b) Chỉ ra rằng một trạng thái của hai qubit có các biên độ $a_{00}, a_{01}, a_{10}, a_{11}$ là một tích khi và chỉ khi $a_{00} a_{11} = a_{01} a_{10}$.
:::

::: exercise exr:bqpc-cnot {level=1}
*Cổng đổi dấu có điều khiển* là cổng $\lvert ab \rangle \mapsto (-1)^{ab} \lvert ab \rangle$. Hãy dựng cổng NOT có điều khiển từ cổng này và hai cổng Hadamard.
:::

::: exercise exr:bqpc-and {level=2}
Ta muốn một mạch gồm các cổng Toffoli cộng $x_1 x_2 \cdots x_n$ môđun $2$ vào một qubit $y$, giữ nguyên từ $x$, và trả mọi qubit làm việc về như cũ. Hãy tìm một mạch như vậy với

(a) $n - 2$ qubit làm việc bắt đầu bằng $0$, và $2n - 3$ cổng, với $n \geq 3$;

(b) $n - 2$ qubit làm việc bắt đầu với một từ bất kỳ, và $4 (n-2)$ cổng, với $n \geq 3$;

(c) một qubit làm việc bắt đầu với một chữ cái bất kỳ, và $8 (n - 3)$ cổng, với $n \geq 5$. Gợi ý: các qubit của $x$ và $y$ mà một phần của mạch không dùng có thể là các qubit làm việc của phần đó cho (b).
:::

::: exercise exr:bqpc-closure {level=2}
Cho $A, B \in \mathrm{BQP}$. Chỉ ra rằng (a) phần bù của $A$ và (b) $A \cap B$ thuộc $\mathrm{BQP}$. Mạch cho $A$ có thể thay đổi hai qubit bắt đầu bằng $1$.
:::

::: exercise exr:bqpc-subroutine {level=2}
Cho $B \in \mathrm{BQP}$. Chỉ ra rằng $\mathrm{BQP}^B = \mathrm{BQP}$. Do đó $\mathrm{BQP}^{\mathrm{BQP}} = \mathrm{BQP}$, trong đó vế trái là hợp của các $\mathrm{BQP}^B$ theo mọi $B \in \mathrm{BQP}$. Gợi ý: thay một câu hỏi $u$ bằng một bản sao của $u$, một lần chạy một mạch cho $B$ trên bản sao đó, một cổng NOT có điều khiển, và các bước ngược lại. Kết quả cách trạng thái sau câu hỏi bao xa?
:::

::: exercise exr:bqpc-deutsch-jozsa {level=2}
Cho $n \geq 1$. Một hàm $f : \{0, 1\}^n \to \{0, 1\}$ là hàm hằng, hoặc nhận giá trị $1$ đúng $2^{n-1}$ lần. Đây là bài toán của D. Deutsch và R. Jozsa. (a) Hãy phân biệt hai trường hợp bằng một câu hỏi đổi dấu và không có sai số. (b) Một thuật toán tất định cần nhiều nhất bao nhiêu câu hỏi, và vì sao không ít hơn? (c) Chỉ ra rằng một thuật toán ngẫu nhiên với $3$ câu hỏi có sai số không quá $\frac14$.
:::

::: exercise exr:bqpc-bernstein-vazirani {level=2}
Cho $s \in \{0, 1\}^n$ và $f(x) = s \cdot x$, như trong @eq:bqpc-hadamard-all. (a) Tìm $s$ bằng một câu hỏi đổi dấu và không có sai số. (b) Chỉ ra rằng với mỗi thuật toán ngẫu nhiên có $q \leq n$ câu hỏi, có một $s$ mà thuật toán tìm ra với xác suất không quá $2^{q-n}$.
:::

::: exercise exr:bqpc-no-message {level=2}
Alice có $k$ qubit đầu của một trạng thái, và Bob có $l$ qubit còn lại. Trạng thái có thể vướng víu. Bob đo các qubit của mình. Chỉ ra rằng các kết quả của Bob có cùng các xác suất (a) nếu Alice trước đó áp dụng một ma trận trực giao cho các qubit của cô ấy, (b) nếu trước đó cô ấy đo chúng và không cho Bob biết kết quả.
:::

::: exercise exr:bqpc-grover {level=2}
Trong thuật toán Grover, cho một trong $N = 2^n$ vị trí được đánh dấu, với $n \geq 1$, và cho $0 < \theta < \frac{\pi}{2}$ với $\sin \theta = \frac{1}{\sqrt N}$. (a) Chỉ ra rằng sau $t$ bước, vị trí được đánh dấu có xác suất $\sin^2 ((2t + 1) \theta)$. (b) Chỉ ra rằng với $t = \lfloor \frac{\pi}{4 \theta} \rfloor$, xác suất này ít nhất là $1 - \frac1N$, và $t \leq \frac{\pi}{4} \sqrt N$.
:::

::: exercise exr:bqpc-unknown {level=2}
Bây giờ $M$ trong $N = 2^n$ vị trí được đánh dấu, với $1 \leq M < N$, và ta không biết $M$. Cho $\sin \theta = \sqrt{M / N}$ với $0 < \theta < \frac{\pi}{2}$. (a) Chọn ngẫu nhiên $t \in \{0, \dots, m - 1\}$ và làm $t$ bước. Chỉ ra rằng một phép đo cho một vị trí được đánh dấu với xác suất
$$ \frac12 - \frac{\sin (4 m \theta)}{4 m \sin (2 \theta)} . $$
(b) Hãy cho một thuật toán với không quá $\sqrt N + 2$ câu hỏi tìm ra một vị trí được đánh dấu với xác suất ít nhất là $\frac14$ với mỗi $M \geq 1$.
:::

::: exercise exr:bqpc-garbage {level=2}
(a) Cho $f : \{0, 1\}^n \to \{0, 1\}^n$ nhận một giá trị hai lần. Chỉ ra rằng không ma trận trực giao nào có $\lvert x \rangle \mapsto \lvert f(x) \rangle$ với mọi $x$. (b) Trong một vòng của thuật toán Simon, thay câu hỏi bằng một cổng có $\lvert x \rangle \lvert y \rangle \lvert z \rangle \mapsto \lvert x \rangle \lvert y \oplus f(x) \rangle \lvert z \oplus x \rangle$, trong đó $z$ bắt đầu bằng $0^n$. Bây giờ các xác suất của các kết quả là bao nhiêu?
:::

::: exercise exr:bqpc-parity {level=3}
Cho $N \geq 1$. Một mạch hỏi các chữ cái của một từ $X \in \{0, 1\}^N$ bằng $T$ câu hỏi $\lvert i \rangle \lvert b \rangle \mapsto \lvert i \rangle \lvert b \oplus X_i \rangle$. (a) Chỉ ra rằng xác suất chấp nhận là một đa thức theo $X_1, \dots, X_N$ có bậc không quá $2T$, trên $\{0, 1\}^N$. (b) Cho $P$ là một đa thức có bậc nhỏ hơn $N$. Chỉ ra rằng $\sum_X (-1)^{X_1 + \dots + X_N} P(X) = 0$. (c) Giả sử với mỗi $X$, mạch tìm ra tính chẵn lẻ của $X_1 + \dots + X_N$ với xác suất ít nhất là $\frac23$. Chỉ ra rằng $T \geq \frac{N}{2}$. (d) Hãy tìm tính chẵn lẻ bằng $\lceil \frac N2 \rceil$ câu hỏi và không có sai số.
:::

::: exercise exr:bqpc-threshold {level=3}
(a) Chỉ ra rằng với mỗi $A \in \mathrm{BQP}$, có một $g \in \mathrm{\#P}$ sao cho một máy tất định trong thời gian đa thức xác định xem $x \in A$ hay không bằng một câu hỏi duy nhất $g(x)$. (b) Thay đổi @def:bqpc-bqp: bây giờ $x \in A$ khi và chỉ khi kết quả là $1$ với xác suất lớn hơn $\frac12$. Chỉ ra rằng định nghĩa này cho lớp $\mathrm{PP}$.
:::

::: exercise exr:bqpc-space {level=4}
Một mạch trên $n$ qubit có *độ sâu* $d$ nếu nó gồm $d$ tầng, và các cổng của một tầng tác động lên những qubit khác nhau. Cho $2 \leq d \leq 2^n$. Một máy nhận mạch, một từ bắt đầu và qubit đầu ra, và nó biết rằng kết quả là $1$ với xác suất ít nhất là $\frac23$ hoặc không quá $\frac13$. Chỉ ra rằng máy xác định được trường hợp nào xảy ra trong không gian $O(n \log d)$ và trong thời gian $d^{O(n)}$. Gợi ý: cắt mạch ở giữa, như trong chứng minh của định lý Savitch. Các biên độ cần bao nhiêu bit? Đo sai số của các ma trận theo chuẩn.
:::

::: exercise exr:bqpc-random-circuit {level=2 compute=true}
Gọi $p_x$ là các xác suất của $1024$ từ sau `RandomCircuit(10, 1000, rand.New(rand.NewPCG(8, 1)))` của gói `examples/D14/quantum`. (a) Tính độ dài của trạng thái, $p_x$ lớn nhất và $\sum_x p_x^2$. (b) Một điểm ngẫu nhiên có phân phối đều $(a_1, \dots, a_N)$ của mặt cầu đơn vị là $\frac{1}{|g|} (g_1, \dots, g_N)$ với các $g_i$ độc lập có phân phối chuẩn tắc, và điểm đó độc lập với $|g|$. Tính kỳ vọng của $\sum a_i^4$ và so sánh với (a).
:::

::: exercise exr:bqpc-lean {level=3 lean=true}
Hãy chứng minh trong Lean rằng một tích của các ma trận unita là unita, và chứng minh trường hợp $r = 0$ của định lý không sao chép, với các biên độ phức. Ở đây `tens u v` là tích của hai trạng thái, và `star ψ ⬝ᵥ φ` là tích vô hướng.

```lean
import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.UnitaryGroup

open Matrix

variable {m : Type*} [Fintype m] [DecidableEq m]

/-- The product of two vectors, as a vector on pairs. -/
def tens (u v : m → ℂ) : m × m → ℂ := fun p => u p.1 * v p.2

theorem mul_unitary {U V : Matrix m m ℂ} (hU : U ∈ unitaryGroup m ℂ)
    (hV : V ∈ unitaryGroup m ℂ) : U * V ∈ unitaryGroup m ℂ := by
  sorry

theorem no_cloning {U : Matrix (m × m) (m × m) ℂ} (hU : U ∈ unitaryGroup (m × m) ℂ)
    {e ψ φ : m → ℂ} (he : star e ⬝ᵥ e = 1)
    (hψ : U *ᵥ tens ψ e = tens ψ ψ) (hφ : U *ᵥ tens φ e = tens φ φ) :
    star ψ ⬝ᵥ φ = 0 ∨ star ψ ⬝ᵥ φ = 1 := by
  sorry
```
:::
