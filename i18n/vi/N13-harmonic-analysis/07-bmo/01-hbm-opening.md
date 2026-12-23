---
title: "Lôgarit"
source: content/N13-harmonic-analysis/07-bmo/01-hbm-opening.md
source_hash: "d64bcc3e"
translator: agent
reviewed_by: ""
---

Cho $f = \log x$ trên $(0, 1)$. Vì $\int_0^1 \log x \, dx = -1$, trung bình là $-1$, và $\log x > -1$ khi và chỉ khi $x > \frac1e$. Các phần của $\log x + 1$ ở phía trên và phía dưới $0$ có cùng tích phân, nên
$$ \int_0^1 |\log x + 1| \, dx = 2 \int_0^{1/e} (-1 - \log x) \, dx = -2 \big[ x \log x \big]_0^{1/e} = \frac2e . $$ {#eq:hbm-log-oscillation}

Bây giờ lấy $(0, r)$ và đặt $x = ry$. Vì $\log(ry) = \log r + \log y$, hàm chỉ thay đổi một hằng số. Điều này dời trung bình và không làm thay đổi khoảng cách tới nó. Vậy với mọi $r > 0$
$$ \frac1r \int_0^r \Big| \log x - (\log r - 1) \Big| \, dx = \frac2e . $$ {#eq:hbm-log-scaling}
Một hàm bị chặn hoàn toàn không thể có giá trị lớn. Lôgarit có những giá trị lớn, nhưng ở mỗi tỉ lệ chúng đều hiếm, khi ta đo từ trung bình ở tỉ lệ đó.

::: example ex:hbm-log-levels (Các tập mức)
Hàm $\log x$ ở xa trung bình của nó trên $(0, 1)$ thường xuyên đến mức nào? Với $t \ge 1$ bất đẳng thức $\log x + 1 > t$ không có nghiệm $x < 1$. Vậy $|\log x + 1| > t$ có nghĩa là $\log x < -1 - t$, và
$$ |\{ x \in (0, 1) : |\log x + 1| > t \}| = e^{-1-t} \qquad (t \ge 1) . $$ {#eq:hbm-log-levels}
Mỗi bước có độ dài $1$ theo $t$ chia độ đo cho $e$. Theo @eq:hbm-log-scaling, với mỗi $r$, cùng một tỉ phần của $(0, r)$ ở xa trung bình trên $(0, r)$.
:::

Lôgarit từ đâu mà có? Cho $f = \operatorname{sgn}$, một hàm bị chặn bởi $1$. Tích phân $\frac1\pi \int \frac{\operatorname{sgn} y}{x - y} \, dy$ phân kỳ ở vô cực. Ta cắt $f$ tại $|y| = R$. Biến đổi của $1_{[a, b]}$ là $\frac1\pi \log \big| \frac{x - a}{x - b} \big|$, nên
$$ H(\operatorname{sgn} \cdot 1_{[-R, R]})(x) = \frac1\pi \log \frac{x^2}{|x^2 - R^2|} = \frac2\pi \log |x| - \frac2\pi \log R - \frac1\pi \log \Big| 1 - \frac{x^2}{R^2} \Big| . $$ {#eq:hbm-sgn}
Khi $R \to \infty$ số hạng cuối dần tới $0$, đều với $x$ bị chặn. Hằng số $\frac2\pi \log R$ dần tới $\infty$. Vậy giới hạn chỉ tồn tại nếu ta bỏ qua các hằng số, và khi đó nó là $\frac2\pi \log |x|$. Mục 7.4 làm cho điều này chính xác với mọi hàm bị chặn.

::: check chk:hbm-opening
1. Tìm khoảng cách trung bình từ $f(x) = x$ tới trung bình của nó trên $(0, r)$. Khoảng cách này có bị chặn theo $r$ không?
2. Tập trong @eq:hbm-log-levels lớn bao nhiêu với $0 < t < 1$?
3. Khoảng cách trung bình từ $3 \log x + 5$ tới trung bình của nó trên $(0, r)$ là bao nhiêu?
:::
