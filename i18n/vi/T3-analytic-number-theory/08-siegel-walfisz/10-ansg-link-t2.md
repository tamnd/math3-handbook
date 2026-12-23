---
title: "Liên kết: Công thức số lớp"
source: content/T3-analytic-number-theory/08-siegel-walfisz/10-ansg-link-t2.md
source_hash: "6c365364"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của T2. Các chương sau không cần mục này.

## Định lý Siegel và các trường bậc hai {#sec:ansg-t2-link link=T2}

*Một trường.* Cho $D$ là một biệt thức cơ bản và $K = \mathbb{Q}(\sqrt D)$. Hàm zeta của $K$ là $\zeta_K(s) = \zeta(s) L(s, \chi_D)$ (@prop:dzet-quadratic-factorization). Công thức số lớp của T2 cho thặng dư của nó tại $s = 1$, và thặng dư này là $L(1, \chi_D)$. Với $D < 0$, kết quả là $L(1, \chi_D) = \frac{2 \pi h}{w \sqrt{|D|}}$, công thức mà Mục 8.7 trích dẫn. Ở đây $h$ là số các lớp iđêan của $K$, và iđêan với cơ sở $a$, $\frac{-b + \sqrt D}{2}$ ứng với dạng rút gọn $(a, b, c)$. T2 còn biến công thức này thành một tổng hữu hạn (@thm:dzet-finite-formula).

*Hai trường.* Cho $D_1 \neq D_2$ là hai biệt thức cơ bản nguyên tố cùng nhau và $M = \mathbb{Q}(\sqrt{D_1}, \sqrt{D_2})$, một trường bậc $4$. Khi đó tích của bốn hàm trong @lem:ansg-four-factors là hàm zeta của $M$. Vậy $b(n)$ là số các iđêan có chuẩn $n$ trong $M$, và điều này một lần nữa cho thấy $b(n) \ge 0$. Với $D_1 = -3$ và $D_2 = -4$, trường này là $\mathbb{Q}(e^{2 \pi i / 12})$. Một số nguyên tố $p \equiv 1 \pmod{12}$ phân rã thành bốn iđêan có chuẩn $p$, và $b(p) = 4$.

*Các trường thực.* Với $D > 0$, công thức là $L(1, \chi_D) = \frac{2 h \log \varepsilon_D}{\sqrt D}$, trong đó $\varepsilon_D > 1$ là phần tử khả nghịch cơ bản. Khi đó định lý Siegel chỉ cho một cận dưới của tích $h \log \varepsilon_D$. Có hay không vô hạn trường bậc hai thực với $h = 1$ là một bài toán mở.
