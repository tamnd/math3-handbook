---
title: Giải bất phương trình
source: content/S11-expressions-and-equations/10-inequalities/03-solving-inequalities.md
source_hash: "05480129"
translator: agent
reviewed_by: ""
---

Hãy nghĩ một số. Nhân nó với $3$ rồi trừ đi $4$. Kết quả nhỏ hơn $11$. Bạn có thể đã nghĩ những số nào? Viết bằng ký hiệu, câu hỏi là $3x - 4 < 11$. Số $2$ được, vì $3 \cdot 2 - 4 = 2 < 11$. Số $6$ thì không, vì $3 \cdot 6 - 4 = 14$. Để tìm tất cả các số, ta dùng các bước biến đổi của @sec:moves-that-keep-the-order.

::: definition def:ine-linear (Bất phương trình bậc nhất)
**Bất phương trình bậc nhất** ẩn $x$ là một bất phương trình có hai vế là các [[linear-expression|biểu thức bậc nhất]] của $x$. Giải một bất phương trình bậc nhất là tìm [[solution-set]] của nó.
:::

::: lean def:ine-linear
:::

Vậy $3x - 4 < 11$, $-2x + 1 \ge 7$ và $5 - x \ge 2x + 8$ là các bất phương trình bậc nhất. Ta giải chúng như giải phương trình bậc nhất, thêm một quy tắc: khi ta nhân hoặc chia hai vế cho một số âm, dấu bị đảo.

::: example ex:ine-solve-1 (Giải $3x - 4 < 11$)
Bước 1. Cộng $4$ vào hai vế: $3x < 15$.

Bước 2. Chia hai vế cho $3$. Số $3$ dương, nên dấu giữ nguyên: $x < 5$.

Bước 3. Vẽ tập nghiệm. Đó là tia bên trái $5$, với chấm rỗng tại $5$, vì $5 < 5$ sai.

Bước 4. Thử lại với một số ở trong và một số ở ngoài. Với $x = 2$: $3 \cdot 2 - 4 = 2$ và $2 < 11$ đúng. Với $x = 6$: $3 \cdot 6 - 4 = 14$ và $14 < 11$ sai.
:::

@fig:ine-solve-1 cho thấy kết quả. Tam giác tô đậm đánh dấu một số thử cho câu đúng. Tam giác trắng đánh dấu một số thử cho câu sai.

::: figure fig:ine-solve-1 {fig=s11-ine-solve-1 width=0.75}
Tập nghiệm của $3x - 4 < 11$ là tia $x < 5$. Số thử $2$ nằm trong tia và làm câu đúng. Số thử $6$ nằm ngoài tia và làm câu sai.
:::

::: example ex:ine-solve-2 (Giải $-2x + 1 \ge 7$)
Bước 1. Trừ $1$ ở hai vế: $-2x \ge 6$.

Bước 2. Chia hai vế cho $-2$. Số $-2$ âm, nên đảo dấu: $x \le -3$.

Bước 3. Vẽ tia bên trái $-3$, với chấm đặc tại $-3$, như trong @fig:ine-solve-2.

Bước 4. Thử lại. Với $x = -5$: $-2 \cdot (-5) + 1 = 11$ và $11 \ge 7$ đúng. Với $x = 0$: $-2 \cdot 0 + 1 = 1$ và $1 \ge 7$ sai. Với số ở đầu mút $x = -3$: $-2 \cdot (-3) + 1 = 7$ và $7 \ge 7$ đúng, nên chấm là chấm đặc.
:::

::: figure fig:ine-solve-2 {fig=s11-ine-solve-2 width=0.75}
Tập nghiệm của $-2x + 1 \ge 7$ là tia $x \le -3$. Số thử $-5$ nằm trong tia, còn số thử $0$ nằm ngoài tia.
:::

Khi $x$ có ở cả hai vế, trước hết hãy gom các hạng tử chứa $x$ về một vế. Gom chúng về vế mà hệ số của $x$ vẫn dương. Như thế bạn không phải chia cho một số âm.

::: example ex:ine-solve-3 (Giải $5 - x \ge 2x + 8$)
Bước 1. Cộng $x$ vào hai vế: $5 \ge 3x + 8$.

Bước 2. Trừ $8$ ở hai vế: $-3 \ge 3x$.

Bước 3. Chia hai vế cho $3$: $-1 \ge x$. Đọc từ chữ: $x \le -1$.

Bước 4. Thử lại. Với $x = -2$: vế trái là $7$, vế phải là $4$, và $7 \ge 4$ đúng. Với $x = 0$: vế trái là $5$, vế phải là $8$, và $5 \ge 8$ sai.
:::

Tập nghiệm của một bất phương trình bậc nhất thường là một tia. Bất phương trình $x^2 < 4$ không phải là bất phương trình bậc nhất, vì $x^2$ không phải là biểu thức bậc nhất. Các nghiệm của nó là các số nằm giữa $-2$ và $2$, như $-1.5$, $0$ và $1.9$. Các số $-3$ và $3$ không phải là nghiệm, vì $9 < 4$ sai. Vậy tập nghiệm của nó không phải là một tia, và các bước biến đổi của mục này không tìm ra nó.

::: pitfall pit:ine-boundary-only (Chỉ thử số ở đầu mút)
Với $3x - 4 < 11$, số ở đầu mút là $5$. Thử tại $5$ cho $11 < 11$, câu này sai. Điều đó cho bạn biết chấm là chấm rỗng, nhưng không cho biết tia đi theo hướng nào. Cả hai đáp số $x < 5$ và $x > 5$ đều có chấm rỗng tại $5$. Để tìm hướng, hãy thử một số ở trong tia và một số ở ngoài tia.
:::

::: check chk:ine-solve
1. Giải $4x + 3 \le 19$ và vẽ tập nghiệm.
2. Giải $7 - 3x > 1$.
3. Giải $2x - 5 \ge 4x + 1$.
4. Với $3x - 4 < 11$, $4.9$ có phải là nghiệm không?
:::
