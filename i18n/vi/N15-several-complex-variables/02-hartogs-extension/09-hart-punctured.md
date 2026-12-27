---
title: "Một dạng đóng mà không khớp"
source: content/N15-several-complex-variables/02-hartogs-extension/09-hart-punctured.md
source_hash: "65e0f39a"
translator: agent
reviewed_by: ""
---

Trên một đa đĩa, mỗi dạng $\bar\partial$-đóng kiểu $(0, 1)$ là $\bar\partial u$ với một $u$ nào đó. Nếu bỏ một điểm khỏi $\mathbb{C}^2$ thì khẳng định này sai. Theo @cor:hart-isolated, không hàm chỉnh hình nào nhận ra điểm này.

Viết $N = \lvert z \rvert^2 + \lvert w \rvert^2$, và đặt
$$ f = \frac{\bar z \, d\bar w - \bar w \, d\bar z}{(\lvert z \rvert^2 + \lvert w \rvert^2)^2} \qquad \text{trên } \Omega = \mathbb{C}^2 \setminus \{0\} . $$ {#eq:hart-form}

::: proposition prop:hart-punctured (Một dạng đóng mà không khớp) {lean="none: thư viện không có mệnh đề này"}
Dạng $f$ trơn trên $\Omega = \mathbb{C}^2 \setminus \{0\}$ và $\bar\partial f = 0$. Không có hàm $u$ nào thuộc lớp $C^1$ trên $\Omega$ thỏa mãn $\bar\partial u = f$. Điều này cũng đúng trên mỗi tập $B(0, \varepsilon) \setminus \{0\}$ với $\varepsilon > 0$.
:::

::: proof
*Hai đẳng thức.* Ta có $\bar\partial N = z \, d\bar z + w \, d\bar w$. Vậy trên $\Omega$
$$ \bar\partial \Bigl( \frac{\bar w}{N} \Bigr) = \frac{N \, d\bar w - \bar w (z \, d\bar z + w \, d\bar w)}{N^2} = \frac{\lvert z \rvert^2 \, d\bar w - z \bar w \, d\bar z}{N^2} = z f , $$ {#eq:hart-first}
$$ \bar\partial \Bigl( \frac{- \bar z}{N} \Bigr) = \frac{- N \, d\bar z + \bar z (z \, d\bar z + w \, d\bar w)}{N^2} = \frac{- \lvert w \rvert^2 \, d\bar z + w \bar z \, d\bar w}{N^2} = w f . $$ {#eq:hart-second}

*Dạng này đóng.* Theo @prop:hsev-dbar, ta có $z \, \bar\partial f = \bar\partial (z f) = \bar\partial\bar\partial (\bar w / N) = 0$, và tương tự $w \, \bar\partial f = 0$. Tại mỗi điểm của $\Omega$, một trong hai số $z$ và $w$ khác 0, nên $\bar\partial f = 0$.

*Dạng này không khớp.* Giả sử $u \in C^1$ và $\bar\partial u = f$ trên $B(0, \varepsilon) \setminus \{0\}$. Đặt $h = z u - \bar w / N$. Theo @eq:hart-first, $\bar\partial h = z f - z f = 0$, nên $h$ chỉnh hình trên $B(0, \varepsilon) \setminus \{0\}$. Theo @cor:hart-isolated, $h$ thác triển được lên hình cầu, nên bị chặn ở gần 0. Nhưng trên đường thẳng $z = 0$
$$ h(0, w) = - \frac{\bar w}{\lvert w \rvert^2} = - \frac1w , $$
và hàm này không bị chặn khi $w \to 0$.
:::

Với $z \ne 0$, hàm $\frac{\bar w}{zN}$ là một nghiệm, theo @eq:hart-first. Với $w \ne 0$, hàm $- \frac{\bar z}{wN}$ là một nghiệm, theo @eq:hart-second. Hai tập này phủ $\Omega$, nên phương trình có nghiệm ở gần mỗi điểm. Điều không thể làm được là dán hai nghiệm này lại với nhau.

Ví dụ tiếp theo cần đến @sec:hart-reinhardt.

::: example ex:hart-one-over-zw (Hàm đo trở ngại)
Ở nơi $zw \ne 0$, hiệu của hai nghiệm là
$$ \frac{\bar w}{zN} + \frac{\bar z}{wN} = \frac{\lvert w \rvert^2 + \lvert z \rvert^2}{zwN} = \frac{1}{zw} . $$ {#eq:hart-difference}
Để dán, ta phải cộng vào nghiệm thứ nhất một hàm $g_1$ chỉnh hình trên $\{ z \ne 0 \}$ và cộng vào nghiệm thứ hai một hàm $g_2$ chỉnh hình trên $\{ w \ne 0 \}$, sao cho $\frac{1}{zw} = g_2 - g_1$. Xét hệ số Laurent ứng với $\nu = (-1, -1)$. Với $\frac{1}{zw}$, hệ số này là 1. Miền Reinhardt $\{ z \ne 0 \}$ chứa các điểm có $w = 0$, nên theo phần 2 của @thm:hart-laurent, hệ số của $g_1$ bằng 0. Điều này cũng đúng với $g_2$. Vậy không thể dán được. Đây là chứng minh thứ hai của @prop:hart-punctured cho $\Omega$.
:::

Với $n$ biến, dạng cùng loại có kiểu $(0, n - 1)$, xem @exr:hart-bochner. Vậy phương trình trên một miền nói lên một điều gì đó về hình dạng của miền. Các Chương 5 và 6 tìm các miền mà trên đó phương trình luôn có nghiệm.

::: check chk:hart-punctured
1. Tính $f$ tại các điểm $(1, 0)$ và $(0, 1)$.
2. Dạng $z f$ có khớp trên $\Omega$ không? Dạng $z^2 w f$ có khớp không?
3. Phương trình $\bar\partial u = f$ có nghiệm trên tập $\{ (z, w) : \lvert z - 2 \rvert < 1 \}$ không? Nêu một nghiệm.
:::
