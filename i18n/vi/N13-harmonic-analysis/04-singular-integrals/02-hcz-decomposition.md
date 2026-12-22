---
title: "Cắt một hàm"
source: content/N13-harmonic-analysis/04-singular-integrals/02-hcz-decomposition.md
source_hash: "3d90b164"
translator: agent
reviewed_by: ""
---

Trong Chương 2 ta cắt $f$ ở một độ cao $\alpha$: một phần là $f$ ở nơi $|f| \le \alpha$, và phần kia là phần còn lại. Với một toán tử có sự triệt tiêu, điều này chưa đủ, vì phần có giá trị lớn tự nó không có sự triệt tiêu nào. Ta muốn thay nó bằng một hàm có tích phân $0$ trên mỗi mảnh của giá của nó. Các mảnh nên là các hình lập phương, và chúng không được chồng lên nhau. Các hình lập phương dừng của @sec:hmx-dyadic có những tính chất này.

::: theorem thm:hcz-decomposition (Phân tích Calderón-Zygmund) {lean="none: new; Mathlib has no dyadic cubes and no decomposition of this kind"}
Cho $f \in L^1(\mathbb{R}^n)$ và $\alpha > 0$. Gọi $Q_1, Q_2, \dots$ là các hình lập phương nhị phân lớn nhất mà trên đó trung bình của $|f|$ lớn hơn $\alpha$. Chúng rời nhau, và số các hình này có thể hữu hạn hoặc bằng $0$. Khi đó
$$ f = g + b , \qquad b = \sum_k b_k , $$ {#eq:hcz-decomposition}
ở đó $g$ và các $b_k$ có những tính chất sau.

1. Ta có $|g| \le 2^n \alpha$ hầu khắp nơi, $\lVert g \rVert_1 \le \lVert f \rVert_1$ và $\lVert g \rVert_2^2 \le 2^n \alpha \, \lVert f \rVert_1$.
2. Ta có $b_k = 0$ ngoài $Q_k$, $\int b_k \, dx = 0$, và $\lVert b_k \rVert_1 \le 2 \int_{Q_k} |f| \, dx \le 2^{n+1} \alpha \, |Q_k|$.
3. Ta có $\sum_k |Q_k| \le \frac1\alpha \lVert f \rVert_1$.
4. Nếu cũng có $f \in L^p(\mathbb{R}^n)$, với $1 \le p < \infty$, thì $\lVert g \rVert_p \le \lVert f \rVert_p$, $\lVert b_k \rVert_p \le 2 \lVert f 1_{Q_k} \rVert_p$, và $\sum_k b_k$ hội tụ trong $L^p$.
:::

::: proof
Trung bình của $|f|$ trên một hình lập phương $Q$ không quá $\lVert f \rVert_1 / |Q|$. Vậy các hình lập phương nhị phân có trung bình lớn hơn $\alpha$ có cạnh bị chặn. Theo @prop:hmx-dyadic-cubes mỗi hình nằm trong một hình lớn nhất, và các hình lớn nhất rời nhau. Theo @eq:hmx-stopping và @eq:hmx-stopping-outside,
$$ \alpha < \frac{1}{|Q_k|} \int_{Q_k} |f| \, dx \le 2^n \alpha , \qquad |f| \le \alpha \ \text{ hầu khắp nơi ngoài } \bigcup_k Q_k . $$ {#eq:hcz-stopping}
Bất đẳng thức bên trái nói rằng $|Q_k| < \frac1\alpha \int_{Q_k} |f| \, dx$. Tổng theo $k$ cho phần 3.

Gọi $m_k$ là trung bình của $f$ trên $Q_k$. Đặt $g = m_k$ trên $Q_k$ với mỗi $k$ và $g = f$ ngoài các hình lập phương, và cho $b_k = (f - m_k) 1_{Q_k}$. Khi đó $f = g + \sum_k b_k$ tại mỗi điểm, vì có không quá một số hạng của tổng khác $0$, và $\int b_k \, dx = 0$. Trên $Q_k$ ta có $|g| = |m_k| \le 2^n \alpha$ theo @eq:hcz-stopping.

Với $1 \le p < \infty$ bất đẳng thức Hölder cho $|m_k|^p |Q_k| \le \int_{Q_k} |f|^p \, dx$. Ngoài các hình lập phương $g = f$, nên $\lVert g \rVert_p \le \lVert f \rVert_p$. Ta cũng có $\lVert b_k \rVert_p \le \lVert f 1_{Q_k} \rVert_p + |m_k| |Q_k|^{1/p} \le 2 \lVert f 1_{Q_k} \rVert_p$. Với $p = 1$ đây là các khẳng định còn lại của phần 1 và phần 2, cùng với $\int |g|^2 \, dx \le 2^n \alpha \int |g| \, dx$. Các $b_k$ chỉ khác không trên những tập rời nhau, nên
$$ \Big\lVert \sum_{k > N} b_k \Big\rVert_p^p = \sum_{k > N} \lVert b_k \rVert_p^p \le 2^p \sum_{k > N} \int_{Q_k} |f|^p \, dx . $$
Tổng này tiến tới $0$ khi $N \to \infty$ nếu $f \in L^p$. Vậy chuỗi hội tụ trong $L^p$.
:::

Đây là **phân tích Calderón-Zygmund** của $f$ ở độ cao $\alpha$. Ta gọi $g$ là phần tốt và các $b_k$ là các phần xấu. Hợp của các hình lập phương là tập $\{M_d f > \alpha\}$ của @thm:hmx-dyadic.

::: example ex:hcz-one-cube (Một hình lập phương)
Trên đường thẳng cho $f = 8 \cdot 1_{[0, 1/8)}$, nên $\lVert f \rVert_1 = 1$, và cho $\alpha = 1$. Các trung bình trên $[0, \frac18)$, $[0, \frac14)$, $[0, \frac12)$ và $[0, 1)$ là $8$, $4$, $2$ và $1$. Số cuối không lớn hơn $\alpha$, nên hình lập phương dừng duy nhất là $Q_1 = [0, \frac12)$. Phần tốt là $g = 2 \cdot 1_{[0, 1/2)}$, và nó đạt giá trị lớn nhất được phép là $2^n \alpha = 2$. Phần xấu $b_1$ bằng $6$ trên $[0, \frac18)$ và $-2$ trên $[\frac18, \frac12)$, với tích phân $\frac68 - \frac68 = 0$. Trong phần 3 hai vế là $\frac12$ và $1$.
:::

Trong @fig:hcz-good-bad ta vẽ ba hàm này cho một $f$ khác, với hai hình lập phương có cỡ khác nhau. Trong @fig:hcz-cubes một hình vuông lớn phủ đỉnh nhọn của $f$, và một hình khác phủ phần lớn ngọn đồi. Các hình vuông nhỏ nằm dọc theo mép của tập mà trên đó $f$ lớn hơn độ cao.

::: figure fig:hcz-good-bad {fig=n13-hcz-good-bad width=0.95}
Một hàm bậc thang $f$ trên $[0, 8)$, phần tốt $g$ và phần xấu $b$ của nó, với độ cao $\alpha = 1$ (nét đứt). Hai khoảng dừng $[0, 2)$ và $[4, 8)$ được tô bóng. Trên mỗi khoảng $g$ là trung bình của $f$, bằng $\frac32$ và $\frac98$, và tích phân của $b$ là $0$. Ngoài chúng $g = f$ và $b = 0$.
:::

::: figure fig:hcz-cubes {fig=n13-hcz-cubes width=0.95}
Trái: một hàm $f$ trên hình vuông đơn vị, không đổi trên $1024$ hình vuông nhỏ và đậm hơn ở chỗ nó lớn hơn, cùng $21$ hình vuông dừng của nó ở độ cao $\alpha = 1$. Trung bình của $f$ trên mỗi hình lớn hơn $1$ và không quá $4$. Phải: phần tốt $g$ với cùng thang xám. Nó có giá trị không đổi, là trung bình, trên mỗi hình vuông dừng, và nó là $f$ ở ngoài.
:::

Cận $|g| \le 2^n \alpha$ dùng việc ta dừng ở hình lập phương lớn nhất, mà cha của nó có trung bình không quá $\alpha$. Trung bình trên một hình lập phương nhỏ bất kỳ có thể lớn tùy ý.

::: check chk:hcz-decomposition
1. Tìm phân tích của $f = 8 \cdot 1_{[0, 1/8)}$ ở các độ cao $\alpha = 3$ và $\alpha = 9$.
2. Phân tích là gì nếu $|f| \le \alpha$ hầu khắp nơi?
3. Cho $f \ge 0$. Có phải $g \ge 0$ không? Có phải $|b| \le f$ không?
:::
