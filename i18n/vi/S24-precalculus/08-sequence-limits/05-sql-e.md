---
title: "Các số e và pi như những giới hạn"
source: content/S24-precalculus/08-sequence-limits/05-sql-e.md
source_hash: "2c425758"
translator: agent
reviewed_by: ""
---

Trong S18 ta đã gặp số $e$ như số duy nhất nằm trong mọi đoạn giữa $a_n = \left(1 + \frac1n\right)^n$ và $b_n = \left(1 + \frac1n\right)^{n+1}$. Trong S19 ta đã gặp $\pi$ như một nửa độ dài của đường tròn đơn vị. Bây giờ ta có thể phát biểu cả hai điều này bằng ngôn ngữ giới hạn, đo xem các dãy tiến về giới hạn của chúng nhanh đến đâu, và chứng minh rằng $e$ không phải là một phân số.

## Giới hạn định nghĩa e

::: proposition prop:sql-e-limit (Lãi kép dần tới e)
$$ \lim_{n \to \infty} \left(1 + \frac1n\right)^n = e \qquad \text{và} \qquad \lim_{n \to \infty} \left(1 + \frac1n\right)^{n+1} = e. $$
:::

::: proof
Theo @def:enum-e, $a_n \le e \le b_n$ với mọi $n$. Ngoài ra $b_n - a_n = a_n\left(1 + \frac1n - 1\right) = \frac{a_n}{n}$, và $a_n < 3$ theo @prop:enum-between. Vậy
$$ 0 \le e - a_n \le b_n - a_n < \frac{3}{n}, \qquad 0 \le b_n - e \le b_n - a_n < \frac3n. $$
Cả hai cận đều dần tới 0, và định lý kẹp @thm:sql-squeeze cho hai giới hạn.
:::

Cũng các đoạn ấy cho một giới hạn có dấu trừ. Với $n \ge 2$, đặt $m = n - 1$. Khi đó
$$ \left(1 - \frac1n\right)^n = \left(\frac{n - 1}{n}\right)^n = \frac{1}{\left(\frac{m + 1}{m}\right)^{m+1}} = \frac{1}{b_m}. $$
Khi $n$ tăng thì $m$ cũng tăng, và $b_m \to e$. Theo quy tắc thương, $\left(1 - \frac1n\right)^n \to \frac1e = 0.367\,879\ldots$ Một khoản vay mất đi một phần $\frac1n$ giá trị của nó $n$ lần thì còn giữ khoảng 37 % giá trị khi $n$ lớn.

::: pitfall pit:sql-one-power (Một mũ vô cực)
“Cơ số $1 + \frac1n$ dần tới 1, và mọi lũy thừa của 1 đều bằng 1, nên $\left(1 + \frac1n\right)^n \to 1$.” Điều này sai, vì số mũ tăng lên cùng lúc cơ số co về 1. Các quy tắc của @thm:sql-rules xử lý tích của một số cố định thừa số, còn ở đây số thừa số tăng theo $n$. Máy tính cũng có thể mắc cùng sai lầm. Với $n = 10^{16}$, nó lưu $1 + 10^{-16}$ thành 1, và nó hiện $\left(1 + \frac1n\right)^n = 1$.
:::

## Nhanh đến đâu

Cận $e - a_n < \frac3n$ phản ánh đúng tốc độ: sai số của $a_n$ co lại như $\frac1n$, và không nhanh hơn.

| $n$ | 1 | 10 | 100 | 1000 |
|---|---|---|---|---|
| $a_n$ | 2 | 2.593\,742 | 2.704\,814 | 2.716\,924 |
| $e - a_n$ | 0.718 | 0.124\,5 | 0.013\,47 | 0.001\,358 |
| $n(e - a_n)$ | 0.718 | 1.245 | 1.347 | 1.358 |

Hàng cuối có vẻ tiến về $1.359 = \frac{e}{2}$, nên $e - a_n$ xấp xỉ $\frac{e}{2n}$. Mỗi chữ số đúng mới cần số lần ghép lãi nhiều gấp mười. Các tổng của S18 tốt hơn nhiều. Đặt $s_n = 1 + 1 + \frac{1}{2!} + \dots + \frac{1}{n!}$. Theo @thm:enum-series,
$$ 0 < e - s_n \le \frac{1}{n! \cdot n}, $$
nên $s_n \to e$ theo định lý kẹp, với sai số co lại nhanh hơn $b^{-n}$ với mọi $b > 1$, theo @prop:sql-ladder. Ngay $s_{10} = 2.718\,281\,801$ đã có bảy chữ số thập phân đúng. @fig:sql-e-speed so sánh hai sai số.

::: figure fig:sql-e-speed {fig=s24-sql-e-speed width=0.9}
Các sai số $e - \left(1 + \frac1n\right)^n$ và $e - s_n$ trên thang lôgarit. Sai số thứ nhất giảm chậm, như $\frac{e}{2n}$. Sai số thứ hai giảm nhanh hơn mọi cấp số nhân và nhỏ hơn $10^{-9}$ tại $n = 12$.
:::

## Số e là số vô tỉ

Chuỗi hội tụ nhanh không chỉ dùng để tính $e$. Sai số của nó nhỏ đến mức $e$ không thể là một phân số.

::: theorem thm:sql-e-irrational (e là số vô tỉ)
Số $e$ không phải là thương $\frac{p}{q}$ của hai số tự nhiên.
:::

::: proof
Giả sử $e = \frac{p}{q}$ với các số tự nhiên $p$ và $q \ge 1$. Vì $2 < e < 3$, $e$ không phải là số tự nhiên, nên $q \ge 2$. Lấy $j = q$ trong @thm:enum-series:
$$ s_q < e \le s_q + \frac{1}{q! \cdot q}. $$
Nhân với $q!$. Số $M = q!\,s_q = q! + q! + \frac{q!}{2!} + \dots + \frac{q!}{q!}$ là số tự nhiên, vì mỗi $\frac{q!}{k!}$ với $k \le q$ là số tự nhiên. Số $q!\,e = (q - 1)!\,p$ cũng là số tự nhiên. Nhưng
$$ M < q!\,e \le M + \frac{1}{q} \le M + \frac12, $$
và không có số tự nhiên nào lớn hơn hẳn $M$ mà lại không vượt quá $M + \frac12$. Vậy $e$ không phải là một phân số.
:::

Chứng minh này thành công vì chuỗi hội tụ nhanh. Với dãy chậm $a_n$, cùng ý tưởng ấy thất bại: sai số $\frac{e}{2n}$ của nó quá lớn để kẹp được một số tự nhiên.

## Pi như giới hạn của các đa giác

Archimedes tính $\pi$ từ các đa giác đều nội tiếp và ngoại tiếp một đường tròn. Bên trong đường tròn đơn vị, một đa giác đều $n$ cạnh có $n$ cạnh bằng nhau, và mỗi cạnh chắn góc $\frac{2\pi}{n}$ ở tâm. Nửa một cạnh như vậy là $\sin\frac{\pi}{n}$, nên nửa chu vi là
$$ p_n = n\sin\frac{\pi}{n}. $$
Lục giác cho $p_6 = 6 \cdot \frac12 = 3$, và đa giác 12 cạnh cho $p_{12} = 3.105\,8\ldots$ (@fig:sql-polygon).

::: figure fig:sql-polygon {fig=s24-sql-polygon width=0.8}
Các đa giác đều 6 cạnh và 12 cạnh nội tiếp đường tròn đơn vị. Nửa chu vi là $p_n = n\sin\frac{\pi}{n}$, và các đa giác lấp đầy hình tròn ngày càng sát hơn.
:::

::: proposition prop:sql-pi (Các đa giác dần tới đường tròn)
Với mọi số tự nhiên $n \ge 3$,
$$ \pi - \frac{\pi^3}{2n^2} \le n\sin\frac{\pi}{n} < \pi, \qquad \text{nên} \qquad \lim_{n \to \infty} n\sin\frac{\pi}{n} = \pi. $$
:::

::: proof
Đặt $x = \frac{\pi}{n}$, khi đó $0 < x < \frac{\pi}{2}$. Theo @thm:nfo-sinc, $\cos x < \frac{\sin x}{x} < 1$. Nhân với $\pi = nx$: $\pi\cos x < n\sin x < \pi$. Theo công thức góc nhân đôi và $|\sin u| \le |u|$,
$$ 1 - \cos x = 2\sin^2\frac{x}{2} \le 2 \cdot \frac{x^2}{4} = \frac{x^2}{2}. $$
Vậy $\pi\cos x \ge \pi - \frac{\pi x^2}{2} = \pi - \frac{\pi^3}{2n^2}$. Cả hai cận đều dần tới $\pi$, và định lý kẹp cho giới hạn.
:::

Archimedes nhân đôi số cạnh từ 6 lên 12, 24, 48 và 96. Đa giác nội tiếp 96 cạnh cho $p_{96} = 3.141\,03\ldots$, và đa giác ngoại tiếp cho ông cận trên. Ông tìm ra rằng $\pi$ nằm giữa $3\frac{10}{71}$ và $3\frac17$. Cận của mệnh đề cho thấy vì sao nhân đôi lại có ích: mỗi lần nhân đôi chia cận sai số cho 4.

::: check chk:sql-e
1. Tìm $\lim_{n \to \infty} \left(1 + \frac{1}{2n}\right)^{2n}$ và $\lim_{n \to \infty} \left(1 + \frac1n\right)^{n+5}$.
2. Dùng bảng để ước lượng $n$ phải lớn đến đâu để $\left(1 + \frac1n\right)^n$ cho $e$ chính xác đến bốn chữ số thập phân.
3. Cần bao nhiêu số hạng $s_n$ của chuỗi để cận sai số $\frac{1}{n! \cdot n}$ nhỏ hơn $10^{-6}$?
4. Tính $p_4 = 4\sin\frac{\pi}{4}$ và $p_8$, rồi kiểm tra chúng với cận của @prop:sql-pi.
:::
