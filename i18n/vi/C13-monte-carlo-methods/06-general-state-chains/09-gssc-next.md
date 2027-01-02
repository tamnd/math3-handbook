---
title: "Tính không tuần hoàn, sự hội tụ, và những gì tiếp theo"
source: content/C13-monte-carlo-methods/06-general-state-chains/09-gssc-next.md
source_hash: "3c4fe8e9"
translator: agent
reviewed_by: ""
---

Định lý ergodic của Mục 6.7 nói về các trung bình dọc theo một quỹ đạo. Định lý Doeblin trong Mục 6.8 nói về chính phân phối của $X_n$. Hai kiểu hội tụ này khác nhau, và một xích di chuyển theo vòng cho thấy sự khác biệt đó.

## Một xích trên hai đoạn

Cho $E = [0, 1] \cup [2, 3]$ với các tập Borel của nó. Từ một điểm của $[0, 1]$, xích nhảy tới một điểm đều của $[2, 3]$, và từ một điểm của $[2, 3]$, tới một điểm đều của $[0, 1]$. Cho $\pi$ là một nửa phân phối đều trên mỗi đoạn, sao cho $\pi$ có mật độ $\frac12$ trên $E$. Mỗi bước chuyển khối lượng $\frac12$ của $\pi$ trên một đoạn thành phân phối đều trên đoạn kia, nên $\pi P = \pi$.

Phân phối của $X_n$ không hội tụ. Từ $x \in [0, 1]$, $P^n(x, \cdot)$ là phân phối đều trên $[2, 3]$ với $n$ lẻ và trên $[0, 1]$ với $n \ge 2$ chẵn. Vậy $d_{TV}(P^n(x, \cdot), \pi) = \frac12$ với mọi $n$. Các trung bình vẫn hội tụ. Từ $x \in [0, 1]$, các trạng thái $X_2, X_4, \ldots$ là i.i.d. đều trên $[0, 1]$, và $X_1, X_3, \ldots$ là i.i.d. đều trên $[2, 3]$. Với $f \in L^1(\pi)$, luật mạnh, dùng cho mỗi nửa của quỹ đạo, cho
$$ \frac{1}{n} \sum_{k=0}^{n-1} f(X_k) \to \frac12 \int_0^1 f(y) \, dy + \frac12 \int_2^3 f(y) \, dy = \pi(f) \quad \text{hầu chắc chắn.} $$
Xích này cũng thỏa mãn các giả thiết của Mục 6.6 với $C = [0, 1]$: $P(x, \cdot)$ là phân phối đều trên $[2, 3]$ với mọi $x \in C$, và thời điểm quay lại $C$ là $2$. Không lũy thừa $P^m$ nào thỏa mãn điều kiện Doeblin, vì $P^m(x, \cdot)$ và $P^m(x', \cdot)$ nằm trên các đoạn khác nhau khi $x \in [0, 1]$ và $x' \in [2, 3]$. @fig:gssc-periodic cho thấy một quỹ đạo và trung bình chạy của nó.

::: figure fig:gssc-periodic {fig=c13-gssc-periodic width=0.95}
(a) 30 bước đầu của xích trên $[0, 1] \cup [2, 3]$ xuất phát từ $X_0 = 0.5$; quỹ đạo nhảy giữa hai dải tô bóng ở mỗi bước. (b) Trung bình chạy của $X_k$ trên 2000 bước theo $\log_{10} n$, với giới hạn $\pi(f) = \frac32$ cho $f(x) = x$.
:::

## Tính không tuần hoàn

::: definition def:gssc-aperiodic (Xích không tuần hoàn) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $P$ có một xác suất bất biến $\pi$. Hạch $P$ là *tuần hoàn* nếu tồn tại $d \ge 2$ và các tập rời nhau $E_1, \ldots, E_d \in \mathcal{E}$ với $\pi(E_1) > 0$, $P(x, E_{i+1}) = 1$ với $x \in E_i$ và $i < d$, và $P(x, E_1) = 1$ với $x \in E_d$. Nếu không, $P$ là *không tuần hoàn*.
:::

Đây là định nghĩa của Roberts và Rosenthal [@robertsrosenthal2004, Section 3.2]. Xích trên hai đoạn là tuần hoàn với $d = 2$. Một hạch thỏa mãn điều kiện Doeblin với $m = 1$ là không tuần hoàn: nếu $P(x, E_2) = 1$ với $x \in E_1$, thì $\varepsilon \nu(E_2^c) \le P(x, E_2^c) = 0$, nên $\nu(E_2) = 1$. Tính bất biến cho $\pi(E_{i+1}) \ge \pi(E_i)$, nên $E_d$ không rỗng, và cùng lập luận đó cho $E_d$ cho $\nu(E_1) = 1$. Điều này không thể xảy ra với các tập rời nhau. Với các xích tổng quát, ta phát biểu định lý hội tụ mà không chứng minh.

::: theorem thm:gssc-orey (Sự hội tụ của các phân phối) {lean="none: stated without proof; Mathlib has no recurrence theory for kernels"}
Cho σ-đại số $\mathcal{E}$ là sinh đếm được. Cho $P$ là hồi quy Harris và không tuần hoàn, với một xác suất bất biến $\pi$. Khi đó $d_{TV}(P^n(x, \cdot), \pi) \to 0$ khi $n \to \infty$, với mọi $x \in E$.
:::

Roberts và Rosenthal chứng minh giới hạn này với $\pi$-hầu mọi $x$ cho một xích φ-tối giản không tuần hoàn [@robertsrosenthal2004, Theorem 4], và họ lưu ý rằng tính hồi quy Harris cho giới hạn đó với mọi $x$. Trong sách của Meyn và Tweedie, nó là một phần của định lý ergodic không tuần hoàn [@meyntweedie1993, Theorem 13.0.1], với khái niệm chu kỳ tuần hoàn của Meyn và Tweedie. Roberts và Rosenthal lưu ý rằng định nghĩa tính không tuần hoàn của họ là đủ cho các xích φ-tối giản có một phân phối bất biến, và dẫn chiếu tới [@meyntweedie1993, Theorem 5.4.4]. Chứng minh lại dùng một phép ghép cặp hai bản sao, nhưng bây giờ chúng chỉ gặp nhau tại một thời điểm ngẫu nhiên mà phần đuôi của nó không có cận nào. Dưới các giả thiết của Mục 6.6, xích là hồi quy Harris với một xác suất bất biến, nên định lý áp dụng được khi xích không tuần hoàn.

## Những gì tiếp theo

Chương 7 đảo ngược câu hỏi. Ở đó $\pi$ được cho trước, chẳng hạn như một mật độ đã biết sai khác một hằng số, và ta dựng một hạch $P$ với $\pi P = \pi$ dễ mô phỏng: thuật toán Metropolis và bộ lấy mẫu Gibbs. Tính khả nghịch cho ngay tính bất biến. Một mật độ bị chặn dưới cho các tập nhỏ, và khi đó định lý ergodic của chương này nói rằng các trung bình của quỹ đạo mô phỏng ước lượng $\pi(f)$. Chương 8 hỏi nhanh đến mức nào. Các hàm độ trôi, như trong Mục 6.7, và các phép ghép cặp, như trong Mục 6.8, cho các tốc độ đối với phân phối của $X_n$ và một định lý giới hạn trung tâm cho các trung bình.

::: check chk:gssc-next

1. Với xích trên hai đoạn, tính $\frac12 \bigl( P^n(x, \cdot) + P^{n+1}(x, \cdot) \bigr)$. Nó có hội tụ không?
2. Chỉ ra rằng xích AR(1) với $\rho = 0.9$ là không tuần hoàn. (Gợi ý: $P(x, \cdot)$ có một mật độ dương.)
:::
