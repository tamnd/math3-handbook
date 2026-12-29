---
title: "Hai câu trả lời tại một điểm yên ngựa"
source: content/C17-convex-analysis/06-variational-analysis/01-vrnl-opening.md
source_hash: "b0ca83a5"
translator: agent
reviewed_by: ""
---

Cho $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ trên $\mathbb{R}^2$. Hàm này Lipschitz với hằng số $\sqrt2$, và $f(0, t) = -\lvert t \rvert$, nên $f$ giảm từ $0$ theo các hướng $(0, 1)$ và $(0, -1)$. Điểm $0$ không là điểm cực tiểu địa phương. Một tiêu chuẩn cho điểm cực tiểu tại $0$ phải thấy được điều này. Ta so sánh hai tập thay cho gradient tại một điểm mà $f$ không có đạo hàm (@fig:vrnl-saddle).

## Giới hạn của các gradient

Ngoài hai trục, $f$ khả vi, với $\nabla f(x) = (\operatorname{sign} x_1, -\operatorname{sign} x_2)$. Khi $x \to 0$, các gradient này có bốn giới hạn $(\pm 1, \pm 1)$. Bao lồi của chúng là hình vuông $[-1, 1]^2$, và nó chứa $0$. @sec:vrnl-clarke chứng tỏ rằng hình vuông này là dưới vi phân Clarke $\partial_C f(0)$, và rằng $0 \in \partial_C f(x)$ tại mỗi điểm cực tiểu địa phương $x$. Vậy tiêu chuẩn thứ nhất không loại trừ $0$.

## Độ dốc từ phía dưới

Một vectơ $v$ là một dưới gradient Fréchet của $f$ tại $x$ nếu $f(u) \ge f(x) + \langle v, u - x \rangle - o(\lVert u - x \rVert)$ khi $u \to x$ (@def:vrnl-limiting-subdifferential). Tại $0$ không có vectơ nào như vậy. Dọc theo $u = (0, t)$, bất đẳng thức trở thành $-\lvert t \rvert \ge v_2 t - o(\lvert t \rvert)$. Với $t > 0$ nó cho $v_2 \le -1$, và với $t < 0$ nó cho $v_2 \ge 1$.

Gần $0$, các dưới gradient Fréchet như sau.

- Nếu $x_1 \ne 0$ và $x_2 \ne 0$, thì $f$ khả vi tại $x$, và dưới gradient duy nhất là $(\operatorname{sign} x_1, -\operatorname{sign} x_2)$.
- Nếu $x_1 = 0$ và $x_2 \ne 0$, thì $f(u) = \lvert u_1 \rvert - (\operatorname{sign} x_2) u_2$ gần $x$. Các dưới gradient Fréchet lập thành $[-1, 1] \times \{ -\operatorname{sign} x_2 \}$.
- Nếu $x_2 = 0$, thì phần $-\lvert u_2 \rvert$ loại trừ mọi $v$, theo phép tính tại $0$ áp dụng cho tọa độ thứ hai.

Các giới hạn của những vectơ này tại các điểm $x_k \to 0$ tạo thành tập
$$ \partial_L f(0) = [-1, 1] \times \{ -1, 1 \} , $$
gồm hai đoạn không chứa $0$. @sec:vrnl-normals chứng tỏ rằng $0 \in \partial_L f(x)$ tại mỗi điểm cực tiểu địa phương, nên tiêu chuẩn thứ hai loại trừ $0$.

## Cái giá phải trả

Tập giới hạn thấy được sự giảm của hàm, còn bao lồi thì đánh mất nó. Nhưng $\partial_L f(0)$ không lồi, và nó không là tập độ dốc của một hàm dưới tuyến tính. Vậy lý thuyết đối ngẫu của Chương 2 và 3 không áp dụng được cho nó, và các quy tắc của nó cần một công cụ mới, phương pháp phạt của @sec:vrnl-extremal. Ngoài ra $\partial_L(-f)(0) = \{ -1, 1 \} \times [-1, 1]$, và tập này khác $-\partial_L f(0)$, trong khi @exr:vrnl-clarke-minus chứng tỏ rằng $\partial_C(-f) = -\partial_C f$. Chương này xây dựng cả hai tập, chứng minh các quy tắc của chúng, rồi dùng chúng cho tính chính quy mêtric, cho giới hạn của các hàm và cho các phương pháp giảm.

::: check chk:vrnl-opening
1. Tìm mọi dưới gradient Fréchet của $f$ tại $(0, 2)$ và tại $(3, 0)$.
2. Cho $g(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$. Tìm các giới hạn của gradient của nó tại $0$ và tập các dưới gradient Fréchet của nó tại $0$.
3. Chứng tỏ rằng $\partial_L(-f)(0) = \{ -1, 1 \} \times [-1, 1]$.
:::
