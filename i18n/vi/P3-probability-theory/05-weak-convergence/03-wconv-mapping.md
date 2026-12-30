---
title: Định lý ánh xạ liên tục
source: content/P3-probability-theory/05-weak-convergence/03-wconv-mapping.md
source_hash: "48935ec9"
translator: agent
reviewed_by: ""
---

Nếu $X_n \Rightarrow X$ và $h$ liên tục, thì $h(X_n) \Rightarrow h(X)$: với $f \in C_b$, hàm $f \circ h$ bị chặn và liên tục, nên $\mathbb{E}[f(h(X_n))] \to \mathbb{E}[f(h(X))]$. Điều này thường quá yếu. Hàm chỉ thị của các tập và những hàm như $x \mapsto 1/x$ không liên tục tại mọi điểm. Định lý của mục này cho phép có các điểm gián đoạn ở những chỗ mà giới hạn không đặt khối lượng nào.

## Bình phương của một số đếm chuẩn hóa

::: example ex:wconv-square (Bình phương của một số đếm chuẩn hóa)
Cho $X_n$ là số đếm nhị thức chuẩn hóa với $p = 0.3$, và $Z$ là chuẩn tắc. Khi đó $X_n^2 \Rightarrow Z^2$, và $Z^2$ có phân phối khi bình phương với một bậc tự do. Chương trình Go tính các xác suất chính xác:

| $n$ | $10$ | $100$ | $1000$ | giới hạn |
| --- | --- | --- | --- | --- |
| $\mathbb{P}(X_n^2 \le 1)$ | $0.7004$ | $0.6740$ | $0.6830$ | $0.6827$ |
| $\mathbb{P}(X_n^2 \le 3.8415)$ | $0.9244$ | $0.9372$ | $0.9509$ | $0.9500$ |

Số $3.8415 \approx 1.96^2$ là điểm mà tại đó phân phối khi bình phương có đuôi trên bằng $0.05$. Một phép kiểm định bác bỏ khi $X_n^2 > 3.8415$ có mức ý nghĩa gần $0.05$ khi $n$ lớn, và bằng $0.0756$ khi $n = 10$.
:::

@fig:wconv-mapping so sánh hàm phân phối của $X_n^2$ với hàm phân phối của phân phối khi bình phương, với $n = 10$ và $n = 100$.

::: figure fig:wconv-mapping {fig=p3-wconv-mapping width=1.0 panels=2}
Hàm phân phối của $X_n^2$ với số đếm nhị thức chuẩn hóa ứng với $p = 0.3$ (bậc thang), so với hàm phân phối của phân phối khi bình phương với một bậc tự do (nét đứt). (a) $n = 10$. (b) $n = 100$. Chú thích của mỗi hình cho khoảng cách lớn nhất theo chiều dọc.
:::

## Định lý

Với một hàm $h : S \to S'$ giữa các không gian mêtric, gọi $D_h$ là tập các điểm của $S$ mà tại đó $h$ không liên tục. Tập $D_h$ là một tập Borel, như @exr:wconv-discontinuity-set chỉ ra. **Định lý ánh xạ liên tục** cho phép $h$ có các điểm gián đoạn, miễn là phân phối giới hạn gán cho chúng khối lượng $0$.

::: theorem thm:wconv-mapping (Định lý ánh xạ liên tục)
Cho $S$ và $S'$ là các không gian mêtric, và cho $h : S \to S'$ là hàm Borel. Nếu $\mu_n \Rightarrow \mu$ trên $S$ và $\mu(D_h) = 0$, thì $\mu_n \circ h^{-1} \Rightarrow \mu \circ h^{-1}$ trên $S'$. Phát biểu theo các phần tử ngẫu nhiên: nếu $X_n \Rightarrow X$ và $\mathbb{P}(X \in D_h) = 0$, thì $h(X_n) \Rightarrow h(X)$.
:::

::: proof
Ta dùng dạng tập đóng của @thm:wconv-portmanteau. Cho $F \subseteq S'$ là tập đóng. Trước hết ta chứng minh
$$ \overline{h^{-1}(F)} \subseteq h^{-1}(F) \cup D_h . $$
Cho $x$ thuộc bao đóng của $h^{-1}(F)$, và giả sử $h$ liên tục tại $x$. Có các điểm $x_k \to x$ với $h(x_k) \in F$. Khi đó $h(x_k) \to h(x)$, và $h(x) \in F$, vì $F$ đóng. Vậy $x \in h^{-1}(F)$.

Bây giờ áp dụng định lý portmanteau cho tập đóng $\overline{h^{-1}(F)}$:
$$ \limsup_n \mu_n\big(h^{-1}(F)\big) \le \limsup_n \mu_n\big(\overline{h^{-1}(F)}\big) \le \mu\big(\overline{h^{-1}(F)}\big) \le \mu\big(h^{-1}(F)\big) + \mu(D_h) = \mu\big(h^{-1}(F)\big) . $$
Đây là dạng tập đóng cho các phân phối $\mu_n \circ h^{-1}$ và $\mu \circ h^{-1}$.
:::

::: lean thm:wconv-mapping
:::

Một chứng minh thứ hai qua biểu diễn Skorokhod có trong @sec:wconv-skorokhod. Các phân phối $\mu_n$ có thể gán khối lượng cho $D_h$. Chỉ giới hạn $\mu$ phải gán cho nó khối lượng $0$.

::: example ex:wconv-sign (Dấu của một số đếm chuẩn hóa)
Cho $h(x) = 1$ với $x > 0$ và $h(x) = 0$ với $x \le 0$. Khi đó $D_h = \{0\}$, và phân phối chuẩn gán cho nó khối lượng $0$. Vậy $h(X_n) \Rightarrow h(Z)$, tức là $\mathbb{P}(X_n > 0) \to \frac12$. Với $p = 0.3$, chương trình Go cho $\mathbb{P}(X_n \le 0) = 0.6080$, $0.5491$ và $0.5156$ ứng với $n = 20$, $100$ và $1000$. Với các $n$ này, số $np$ là số nguyên, nên $X_n$ có một nguyên tử tại $0$, một điểm của $D_h$. Nguyên tử này có khối lượng cỡ $1/\sqrt{n}$, và nó không gây hại gì.

Không thể bỏ điều kiện $\mu(D_h) = 0$. Cho $X_n = 1/n$ và $X = 0$. Khi đó $X_n \Rightarrow X$, nhưng $h(X_n) = 1$ và $h(X) = 0$.
:::

::: example ex:wconv-quotient (Hàm của hai tọa độ)
Cho $(X_n, Y_n) \Rightarrow (X, Y)$ trong $\mathbb{R}^2$. Khi đó $X_n + Y_n \Rightarrow X + Y$ và $X_n Y_n \Rightarrow XY$, vì tổng và tích liên tục trên $\mathbb{R}^2$. Nếu $\mathbb{P}(Y = 0) = 0$, thì cũng có $X_n / Y_n \Rightarrow X / Y$, với giá trị bất kỳ cho $x/0$: thương liên tục bên ngoài đường thẳng $\{y = 0\}$, và đường thẳng này có khối lượng $0$. Lưu ý rằng cần sự hội tụ đồng thời của các cặp. @sec:wconv-slutsky cho sự hội tụ này khi $Y_n$ tiến tới một hằng số.
:::

::: pitfall pit:wconv-marginals (Hội tụ của từng tọa độ không phải là hội tụ đồng thời)
Cho $X_n = Z$ và $Y_n = (-1)^n Z$ với một biến chuẩn tắc $Z$. Khi đó $X_n \Rightarrow Z$ và $Y_n \Rightarrow Z$, vì $-Z$ có cùng phân phối với $Z$. Nhưng $X_n + Y_n$ bằng $2Z$ khi $n$ chẵn và bằng $0$ khi $n$ lẻ, nên nó không có giới hạn theo phân phối. Định lý ánh xạ liên tục cần sự hội tụ của cặp $(X_n, Y_n)$ như một phần tử ngẫu nhiên của $\mathbb{R}^2$.
:::

::: check chk:wconv-mapping
1. Cho $X_n \Rightarrow Z$ với $Z$ chuẩn tắc. $1/X_n$ có hội tụ theo phân phối không? Tới đâu?
2. Cho $X_n \Rightarrow X$ với $X$ phân phối đều trên $\{0, 1\}$. Có suy ra được $\lfloor X_n \rfloor \Rightarrow \lfloor X \rfloor$ từ @thm:wconv-mapping không?
3. Cho $X_n \Rightarrow Z$. Chứng minh rằng $\max(X_n, 0) \Rightarrow \max(Z, 0)$.
:::
