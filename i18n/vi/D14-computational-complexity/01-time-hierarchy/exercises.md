---
title: "Bài tập"
source: content/D14-computational-complexity/01-time-hierarchy/exercises.md
source_hash: "ffcedc33"
translator: agent
reviewed_by: ""
---

::: exercise exr:tihi-copy {level=1}
Một máy như trong @def:tihi-machine viết từ $xx$ lên băng đầu ra của nó. Mô tả một máy như vậy và đếm chính xác số bước của nó với một đầu vào có độ dài $n$. Một máy cần ít nhất bao nhiêu bước?
:::

::: exercise exr:tihi-cube {level=1}
Chỉ ra trực tiếp, không dùng @prop:tihi-constructible, rằng $n^3$ dựng được theo thời gian, với giá trị $n + 1$ khi $n \leq 1$. Nói rõ các số có bao nhiêu chữ số khi $n = 1000$.
:::

::: exercise exr:tihi-square-cube {level=1}
Chỉ ra rằng $\mathrm{DTIME}(n^2) \neq \mathrm{DTIME}(n^3)$. Bạn kiểm tra những giả thiết nào của @thm:tihi-time-hierarchy?
:::

::: exercise exr:tihi-p-closed {level=1}
Cho $A, B \in \mathrm{P}$. Dùng các máy của chương này, chỉ ra rằng phần bù của $A$ và hợp $A \cup B$ thuộc $\mathrm{P}$. Chỉ ra điều tương tự cho $\mathrm{DTIME}(T)$ với $T$ bất kỳ.
:::

::: exercise exr:tihi-composition {level=2}
Giả sử $S$ và $T$ dựng được theo thời gian. Chỉ ra rằng $T(S(n))$ dựng được theo thời gian.
:::

::: exercise exr:tihi-to-and-fro {level=2}
Một đầu đọc của $M$ luân phiên sang phải và sang trái, trong $T$ bước.

1. Chỉ ra rằng phép mô phỏng với các vùng dời $2T$ ký hiệu trên rãnh của đầu đọc này.
2. Tổng quát hơn, giả sử đầu đọc không bao giờ ở cách điểm xuất phát quá $2^q$ ô. Chỉ ra rằng các vùng sau vùng $q$ không bao giờ thay đổi, và rằng có không quá $2(q + 1)T$ ký hiệu được dời, đếm như trong @ex:tihi-zones. So sánh khoảng cách từ đầu đọc tới điểm xuất phát với các số $e_i$.
:::

::: exercise exr:tihi-p-not-fixed {level=2}
Chỉ ra rằng $\mathrm{P} \neq \mathrm{DTIME}(n^k)$ với mỗi $k \geq 1$. Vì sao điều này không nói gì về $\mathrm{P}$ và $\mathrm{NP}$?
:::

::: exercise exr:tihi-e-exp {level=2}
Chỉ ra rằng $\mathrm{E} \neq \mathrm{EXP}$.
:::

::: exercise exr:tihi-e-not-closed {level=2}
Chỉ ra rằng $\mathrm{E}$ không đóng với $\le_p$: có các tập $A \le_p B$ với $B \in \mathrm{E}$ và $A \notin \mathrm{E}$. Dùng một tập từ @exr:tihi-e-exp và phương pháp chèn thêm ký hiệu.
:::

::: exercise exr:tihi-np-e {level=2}
Chỉ ra rằng $\mathrm{NP} \neq \mathrm{E}$. Chứng minh của bạn có cho thấy lớp nào chứa một tập không thuộc lớp kia không?
:::

::: exercise exr:tihi-exp-hard {level=2}
Cho $K$ là một tập EXP-đầy đủ bất kỳ. Chỉ ra rằng $K \notin \mathrm{P}$. Sau đó chỉ ra nhiều hơn: có một số thực $a > 0$, phụ thuộc vào $K$, sao cho $K \notin \mathrm{DTIME}(2^{n^a})$.
:::

::: exercise exr:tihi-np-fixed {level=2}
Giả sử $\mathrm{NP} \subseteq \mathrm{DTIME}(n^{10})$. Chỉ ra rằng $\mathrm{P} \neq \mathrm{NP}$. Vậy một cận trên có thể tách hai lớp.
:::

::: exercise exr:tihi-one-tape-speedup {level=3}
Cho $M$ là một máy một băng của F5, với đầu vào được viết trên băng đó. Máy này quyết định $A$ trong không quá $T(n)$ bước, với $T(n) \geq n + 1$. Cho $\varepsilon > 0$. Chỉ ra rằng có một máy một băng quyết định $A$ trong không quá $\varepsilon (T(n) + n^2) + O(n)$ bước. Số hạng $n^2$ từ đâu ra, và vì sao nó không có trong @thm:tihi-speedup?
:::

::: exercise exr:tihi-not-constructible {level=3}
Cho $t$ là hàm mà @thm:tihi-gap cho với $r(m) = m \, 2^m$. Chỉ ra rằng $t$ tính được và không dựng được theo thời gian. Dùng @eq:tihi-gap-classes.
:::

::: exercise exr:tihi-cook-padding {level=3 source=cook1973a}
Chứng minh $\mathrm{NTIME}(n^2) \neq \mathrm{NTIME}(n^3)$ bằng phương pháp của Cook, không dùng @thm:tihi-ntime-hierarchy. Giả sử hai lớp này bằng nhau. Cho $D_0$ là tập mọi từ $x$ sao cho máy không tất định $N_x$ không chấp nhận $x$ trên nhánh nào có không quá $|x|^3$ bước.

1. Chỉ ra rằng một máy tất định quyết định $D_0$ trong thời gian $2^{O(n^3)}$.
2. Với các từ $\alpha$ và $x$, gọi $z(\alpha, x, N)$ là từ $\langle \langle \alpha, x \rangle, 1^j \rangle$ có độ dài $N$. Cho $R$ là máy làm như sau trên $z(\alpha, x, N)$. Nếu $N \geq 2^{|x|^4}$, máy quyết định, không dùng phép đoán, xem có $x \in D_0$ hay không. Nếu không, máy mô phỏng $N_\alpha$ trên $z(\alpha, x, 2N)$. Tất cả có một đồng hồ cho $N^3$ bước. Chỉ ra rằng $R$ quyết định một tập $B \in \mathrm{NTIME}(n^3)$. Độ dài được nhân đôi nhiều nhất bao nhiêu lần trước khi gặp trường hợp thứ nhất?
3. Theo giả thiết, có một máy $N_\beta$ quyết định $B$ trong thời gian $O(n^2)$. Chỉ ra rằng $x \in D_0$ khi và chỉ khi $z(\beta, x, N) \in B$, với mọi $x$ đủ dài và mọi $N$. Suy ra rằng $D_0 \in \mathrm{NTIME}(n^2)$, và tìm ra mâu thuẫn.
:::

::: exercise exr:tihi-crossing {level=4 source=hartmanis1968}
Chứng minh @thm:tihi-regular. Cho $M$ là một máy một băng có $q$ trạng thái quyết định $A$ trong thời gian $T(n) = o(n \log n)$.

1. Cho $w = w_1 w_2 w_3$ với $w_1, w_2 \neq \varepsilon$, và giả sử các dãy vượt qua trên $w$ tại hai đầu của $w_2$ bằng nhau. Chỉ ra rằng $M$ cho cùng câu trả lời trên $w_1 w_3$, và rằng mọi ranh giới khác ở bên ngoài $w_2$ giữ nguyên dãy vượt qua của chúng.
2. Giả sử có những từ với dãy vượt qua dài tùy ý. Với mỗi số $K$, lấy một từ ngắn nhất $w$ mà trên đó có một dãy vượt qua có độ dài ít nhất là $K$. Chỉ ra rằng mỗi dãy vượt qua xuất hiện nhiều nhất hai lần tại $n$ ranh giới ở bên phải các chữ cái của $w$. Suy ra một mâu thuẫn với $T(n) = o(n \log n)$.
3. Vậy mọi dãy vượt qua có độ dài không quá $K$ với một $K$ nào đó. Với một từ $u$, xét tập mọi từ $v$ sao cho $uv \in A$. Chỉ ra rằng chỉ có hữu hạn tập khác nhau như vậy, và rằng $A$ là chính quy.
:::

::: exercise exr:tihi-random-walk {level=2 compute=true}
Giả sử đầu đọc của $M$ sang trái hoặc sang phải, mỗi hướng với xác suất $\frac12$, ngẫu nhiên và độc lập trong mỗi vòng. Dùng gói `examples/D14/zones` để đếm số ký hiệu được dời trung bình mỗi vòng với $2^{10}$, $2^{13}$, $2^{16}$ và $2^{19}$ vòng. So sánh kết quả với $m + 2$ ký hiệu mỗi vòng mà một đầu đọc cần khi đi theo một hướng trong $2^m$ vòng. Giải thích vì sao trung bình này không tăng theo số vòng.
:::

::: exercise exr:tihi-lean {level=2 lean=true}
Cho $e(0), e(1), e(2), \dots$ là một danh sách các tập số quyết định được, cho bởi một hàm tính được hai biến. Chứng minh trong Lean, bằng một lập luận đường chéo, rằng có một tập quyết định được không nằm trong danh sách.

```lean
import Mathlib.Computability.Partrec

theorem diagonal (e : ℕ → ℕ → Bool) (he : Computable₂ e) :
    ∃ d : ℕ → Bool, Computable d ∧ ∀ i, d ≠ e i := by
  sorry
```
:::
