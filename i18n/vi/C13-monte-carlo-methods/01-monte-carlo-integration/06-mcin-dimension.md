---
title: "Lưới đối đầu với điểm ngẫu nhiên"
source: content/C13-monte-carlo-methods/01-monte-carlo-integration/06-mcin-dimension.md
source_hash: "f3943d0c"
translator: agent
reviewed_by: ""
---

Trong @sec:mcin-opening, công thức trung điểm thua Monte Carlo ở mười chiều. Công thức trung điểm là một lựa chọn kém, hay mọi lưới đều thua? Mục này chứng minh rằng mọi quy tắc tất định đều thua trên một lớp hàm tự nhiên. C1 kết thúc chương về cầu phương với cùng nhận xét này (@sec:qdr-adaptive); ở đây ta chứng minh nó.

::: definition def:mcin-worst-case-error (Sai số xấu nhất của một quy tắc) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Một *quy tắc cầu phương* với $n$ nút trên $[0, 1]^d$ là một ánh xạ $Q(f) = \sum_{i=1}^{n} w_i f(x_i)$, với các nút $x_i \in [0, 1]^d$ và các trọng số thực $w_i$. Với một lớp $F$ các hàm khả tích trên $[0, 1]^d$, **sai số xấu nhất** của $Q$ trên $F$ là

$$ e(Q, F) = \sup_{f \in F} \Big\lvert \int_{[0,1]^d} f(x) \, dx - Q(f) \Big\rvert . $$
:::

Đặt $\lVert y \rVert_\infty = \max_j \lvert y_j \rvert$, và gọi $F_d$ là lớp các hàm $f \colon [0, 1]^d \to \mathbb{R}$ thỏa $\lvert f(x) - f(y) \rvert \le \lVert x - y \rVert_\infty$ với mọi $x, y$. Đây là các hàm có hằng số Lipschitz 1 đối với chuẩn sup.

## Chặn dưới của Bakhvalov

::: theorem thm:mcin-bakhvalov-lower (Chặn dưới cho các quy tắc tất định) {lean="none: not in Mathlib"}
Cho $d, n \ge 1$, và đặt $c_d = 2^{-3 - 1/d}/(d + 1)$. Mọi quy tắc cầu phương $Q$ với $n$ nút trên $[0, 1]^d$ thỏa

$$ e(Q, F_d) \ge c_d \, n^{-1/d} . $$
:::

::: proof
*Kế hoạch.* Ta dựng $f \in F_d$ sao cho $f = 0$ tại mọi nút và tích phân của $f$ lớn. Khi đó $Q(f) = 0$, và sai số tại $f$ là tích phân của $f$. Hàm $f$ là tổng của các hàm lều trên những hình lập phương nhỏ không chứa nút nào.

*Lưới.* Gọi $k$ là số nguyên nhỏ nhất thỏa $k^d \ge 2n$, và cắt $[0, 1]^d$ thành $k^d$ hình lập phương đóng cạnh $1/k$. Phần trong của chúng rời nhau, nên mỗi nút nằm trong phần trong của nhiều nhất một hình lập phương. Gọi $J$ là tập các hình lập phương không có nút nào trong phần trong. Khi đó $\lvert J \rvert \ge k^d - n \ge k^d/2$.

*Một hàm lều.* Đặt $h = 1/(2k)$. Với một hình lập phương có tâm $c$, đặt $b_c(x) = \max(0, h - \lVert x - c \rVert_\infty)$. Theo bất đẳng thức tam giác, $x \mapsto \lVert x - c \rVert_\infty$ có hằng số Lipschitz 1, và $t \mapsto \max(0, h - t)$ cũng vậy. Do đó $b_c \in F_d$. Ngoài ra $b_c > 0$ đúng trên phần trong của hình lập phương của nó. Viết $b_c(x) = \int_0^h 1\{t < h - \lVert x - c \rVert_\infty\} \, dt$. Tập các $x$ thỏa $\lVert x - c \rVert_\infty < h - t$ là một hình lập phương cạnh $2(h - t)$. Theo định lý Tonelli (@thm:fub-tonelli),

$$ \int b_c = \int_0^h \big( 2(h - t) \big)^d \, dt = \frac{2^d h^{d+1}}{d + 1} = \frac{1}{2(d + 1) k^{d+1}} . $$

*Tổng các hàm lều.* Đặt $f = \sum_{c \in J} b_c$. Tại mỗi $x$ có nhiều nhất một hàm lều dương, vì các phần trong rời nhau. Vậy $f = \max_{c \in J} b_c$. Giá trị lớn nhất của các hàm có hằng số Lipschitz 1 cũng có hằng số Lipschitz 1, vì $\lvert \max_c g_c(x) - \max_c g_c(y) \rvert \le \max_c \lvert g_c(x) - g_c(y) \rvert$. Vậy $f \in F_d$.

*Quy tắc không thấy gì.* Một hàm lều $b_c$ với $c \in J$ bằng 0 ở ngoài phần trong của hình lập phương của nó, và phần trong này không chứa nút nào. Vậy $f(x_i) = 0$ với mọi nút, và $Q(f) = 0$. Sai số tại $f$ là

$$ \int f = \frac{\lvert J \rvert}{2(d + 1) k^{d+1}} \ge \frac{k^d}{4 (d + 1) k^{d+1}} = \frac{1}{4 (d + 1) k} . $$

*Chặn $k$ theo $n$.* Theo cách chọn $k$, $(k - 1)^d < 2n$, nên $k < (2n)^{1/d} + 1 \le 2 (2n)^{1/d}$, vì $(2n)^{1/d} \ge 1$. Do đó

$$ e(Q, F_d) \ge \int f > \frac{1}{8 (d + 1) (2n)^{1/d}} = \frac{2^{-3 - 1/d}}{d + 1} \, n^{-1/d} = c_d \, n^{-1/d} . $$
:::

Chứng minh không hề dùng các trọng số hay một cách chọn chúng. Nó cũng đúng cho một quy tắc *thích nghi*, tức là quy tắc chọn mỗi nút sau khi thấy các giá trị trước đó, và trả về một hàm bất kỳ của các giá trị. Chạy quy tắc trên hàm 0 và ghi lại $n$ nút của nó. Dựng $f$ từ các nút này. Trên $f$ và trên $-f$, quy tắc chỉ thấy các số 0, nên nó chọn cùng các nút và trả về cùng một số $q$. Một trong hai số $\lvert \int f - q \rvert$ và $\lvert -\int f - q \rvert$ ít nhất bằng $\int f$.

## Các hằng số

Với $d = 1$, $2$ và $10$, các hằng số là $c_1 = 1/32 = 0.031250$, $c_2 = 0.029463$ và $c_{10} = 0.010603$. Khi $d = 1$, $k = 2n$ đúng bằng, và các hàm lều cho $\int f \ge n/(4 k^2) = 1/(16 n)$. Sai số xấu nhất thật của quy tắc tốt nhất với $n$ nút là $1/(4n)$, như @exr:mcin-one-dimension chỉ ra bằng hàm “khoảng cách tới nút gần nhất”. Vậy khi $d = 1$ các hàm lều mất một thừa số 4, nhưng chúng cho đúng bậc với mọi $d$.

Chương trình tính chặn $\lvert J \rvert / (2(d + 1) k^{d+1})$ của chứng minh với $\lvert J \rvert = k^d - n$. Hãy so với căn sai số bình phương trung bình của Monte Carlo trên $F_d$. Mỗi $f \in F_d$ nhận giá trị trong một khoảng có độ dài không quá 1, vì $\lVert x - y \rVert_\infty \le 1$ trên hình lập phương. Vậy $f$ luôn cách điểm giữa của khoảng này không quá $1/2$, và $\operatorname{Var} f \le 1/4$. Theo @prop:mcin-consistency, ước lượng thô có căn sai số bình phương trung bình không quá $1/(2\sqrt{n})$ với mọi $f \in F_d$.

| | $n = 10^2$ | $n = 10^4$ | $n = 10^6$ |
| --- | --- | --- | --- |
| chặn từ hàm lều, $d = 1$ | $6.25 \cdot 10^{-4}$ | $6.25 \cdot 10^{-6}$ | $6.25 \cdot 10^{-8}$ |
| chặn từ hàm lều, $d = 2$ | $6.17 \cdot 10^{-3}$ | $5.92 \cdot 10^{-4}$ | $5.90 \cdot 10^{-5}$ |
| chặn từ hàm lều, $d = 10$ | $2.05 \cdot 10^{-2}$ | $1.26 \cdot 10^{-2}$ | $8.16 \cdot 10^{-3}$ |
| Monte Carlo, $1/(2\sqrt{n})$ | $5 \cdot 10^{-2}$ | $5 \cdot 10^{-3}$ | $5 \cdot 10^{-4}$ |

Ở $d = 10$ với một triệu nút, mọi quy tắc tất định có sai số ít nhất $8.16 \cdot 10^{-3}$ tại một $f \in F_{10}$ nào đó. Monte Carlo có căn sai số bình phương trung bình không quá $5 \cdot 10^{-4}$ tại mọi $f \in F_{10}$. Hai con số này đo những thứ khác nhau: một trường hợp xấu nhất theo $f$ và một trung bình theo các điểm ngẫu nhiên. @sec:mcin-randomized đặt các quy tắc ngẫu nhiên lên cùng một nền tảng. @fig:mcin-bumps cho thấy các hàm lều khi $d = 2$.

::: figure fig:mcin-bumps {fig=c13-mcin-bumps width=0.55}
Chứng minh của @thm:mcin-bakhvalov-lower với $d = 2$ và $n = 8$ nút ngẫu nhiên, rút với một hạt giống cố định. Ở đây $k = 4$, nên hình vuông được cắt thành 16 ô. 8 nút là các chấm đen. Mỗi ô không có nút nào bên trong mang một hàm lều, vẽ thành các hình vuông lồng nhau ở các độ cao $h/3$ và $2h/3$. Quy tắc thấy $f = 0$ tại mọi nút, nhưng $f$ có tích phân dương.
:::

## Các lưới đạt tới chặn

Chặn này có đúng bậc. Công thức trung điểm dạng tích với $k^d \le n$ nút có sai số không quá $1/(2k)$ trên $F_d$ (@exr:mcin-midpoint-lipschitz). Với $k = \lfloor n^{1/d} \rfloor$, sai số này có bậc $n^{-1/d}$. Với $f$ trơn, công thức trung điểm làm tốt hơn. Trên $[0, 1]$ với $k$ ô, sai số bằng $f''(\xi)/(24 k^2)$ với một $\xi$ nào đó, theo @exr:qdr-midpoint-kernel của C1 áp dụng trên từng ô. Với $d$ biến, đổi từng tọa độ một; khi các đạo hàm cấp hai bị chặn, điều này cho bậc $k^{-2} = n^{-2/d}$. Bakhvalov đã chứng minh rằng bậc này là tốt nhất có thể trên các hàm có đạo hàm cấp 2 bị chặn [@bakhvalov2015; @novak2016, Theorem 1].

Vậy với $n$ giá trị, một quy tắc bậc $r$ trong một biến chỉ đạt $n^{-r/d}$ trong $d$ biến, và không quy tắc tất định nào thoát được điều này trên cả lớp hàm. Để có sai số $\varepsilon$ trên $F_d$, bạn cần $n \ge (c_d/\varepsilon)^d$ nút, một số tăng theo hàm mũ của $d$. Đây là lời nguyền của số chiều: công việc cho một độ chính xác cố định tăng theo hàm mũ của số chiều. Monte Carlo phải trả bằng tốc độ chậm $n^{-1/2}$, nhưng tốc độ này không phụ thuộc vào $d$.

::: check chk:mcin-dimension

1. Trong chứng minh, vì sao $\lvert J \rvert \ge k^d/2$?
2. Với $d = 3$ và $n = 100$, hãy tìm $k$ và chặn $\lvert J \rvert/(2(d + 1)k^{d+1})$.
3. @thm:mcin-bakhvalov-lower có đúng cho các quy tắc có trọng số âm không?
:::
